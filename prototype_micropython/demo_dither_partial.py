# 3.98英寸 4色墨水屏：前端 dither.js 色域/偏色修复对比 + 38 色 BWRY 四面体调色板 (0x83 局刷)
# 说明:
#   实测证明 0x83 非对称 2D 局刷坐标已 100% 精准对齐（L:220 / C:276 / R:208 零锯齿零偏移）。
#   但直接套用前端 dither.js 的 RGB 欧氏距离会因黄(244,196,48)/红(211,47,47)离中灰比黑白更近，
#   导致灰阶变黄/橙/红、粉色变橙桃色。本 demo 通过：
#     1) 低饱和度灰阶锁 (只用 黑+白)
#     2) 纯粉/品红锁 (g≈b 时禁黄，只用 白+红)
#     3) 8x8 Microsoft/Bayer 均匀点阵 + 全尺寸无接缝误差扩散
#   在 3 个对称 0x83 局刷窗口内展示 38 种无偏色过渡色彩，并在右栏直对比 OLD dither.js vs FIXED！
# By ZGQ Inc.

import framebuf
from machine import Pin, SPI
import time
from epd3in98 import EPD_3in98, BLACK, WHITE, YELLOW, RED

_PALETTE = (
    (0, 0, 0),        # 0: Black  #000000
    (255, 255, 255),  # 1: White  #ffffff
    (244, 196, 48),   # 2: Yellow #f4c430
    (211, 47, 47),    # 3: Red    #d32f2f
)

# 与 cf_pages/js/dither.js 一致的 8x8 Microsoft GDI 阈值矩阵 (0..63)
_MS8 = (
    (0,  32, 8,  40, 2,  34, 10, 42),
    (48, 16, 56, 24, 50, 18, 58, 26),
    (12, 44, 4,  36, 14, 46, 6,  38),
    (60, 28, 52, 20, 62, 30, 54, 22),
    (3,  35, 11, 43, 1,  33, 9,  41),
    (51, 19, 59, 27, 49, 17, 57, 25),
    (15, 47, 7,  39, 13, 45, 5,  37),
    (63, 31, 55, 23, 61, 29, 53, 21),
)


@micropython.native
def _nearest_bwry(r, g, b, chroma_safe=True):
    """chroma_safe=False 还原原版 dither.js；True 加入灰阶锁与纯粉禁黄锁。"""
    cr = 0 if r < 0 else (255 if r > 255 else r)
    cg = 0 if g < 0 else (255 if g > 255 else g)
    cb = 0 if b < 0 else (255 if b > 255 else b)

    if chroma_safe:
        cmax = cr if cr > cg else cg
        if cb > cmax: cmax = cb
        cmin = cr if cr < cg else cg
        if cb < cmin: cmin = cb
        sat = cmax - cmin
        if sat < 20:
            # 灰阶锁定：只允许黑/白，彻底杜绝灰阶泛黄/橙/红
            lum = (cr * 77 + cg * 150 + cb * 29) >> 8
            return 0 if lum < 128 else 1

        # 纯粉/玫瑰红 (r > g ≈ b)：禁止黄颜料混入
        gd = cg - cb
        if gd < 0: gd = -gd
        skip_yel = (cr > cg + 16 and gd < 28)
        # 偏绿橄榄色 (g ≈ r >> b)：禁止红颜料混入
        rd = cr - cg
        if rd < 0: rd = -rd
        skip_red = (cb < 90 and cg > 50 and rd < 24)
    else:
        skip_yel = False
        skip_red = False

    skip_blk = (cr > 50 and cr * 4 > cg * 5 and cr * 4 > cb * 5) or (
        cr > 70 and cg > 65 and cb * 5 < (cr if cr < cg else cg) * 4
    )

    best_d = 0x7FFFFFFF
    best_i = 1
    if not skip_blk:
        d = cr * cr * 77 + cg * cg * 150 + cb * cb * 29
        if d < best_d:
            best_d = d; best_i = 0
    dr = cr - 255; dg = cg - 255; db = cb - 255
    d = dr * dr * 77 + dg * dg * 150 + db * db * 29
    if d < best_d:
        best_d = d; best_i = 1
    if not skip_yel:
        dr = cr - 244; dg = cg - 196; db = cb - 48
        d = dr * dr * 77 + dg * dg * 150 + db * db * 29
        if d < best_d:
            best_d = d; best_i = 2
    if not skip_red:
        dr = cr - 211; dg = cg - 47; db = cb - 47
        d = dr * dr * 77 + dg * dg * 150 + db * db * 29
        if d < best_d:
            best_i = 3
    return best_i


def _fill_ms8_mix(epd, x0, y0, w, h, weights):
    """用 8x8 Microsoft GDI 有序点阵精确按颜料比例混色（无 16px 接缝、零误差累积、超快）。
    weights: ((color, count_out_of_64), ...)，总和必须为 64。
    """
    # 预生成 64 档阈值映射表
    lut = bytearray(64)
    pos = 0
    for col, cnt in weights:
        for _ in range(cnt):
            lut[pos] = col
            pos += 1
    if pos != 64:
        raise ValueError(f"weights sum={pos}, expected 64")

    # 构建 8 行 x 2 字节 (8 px) 的 GS2_HMSB 模板，按 4px 对齐快速平铺
    row_bytes_w = w >> 2
    reps = (row_bytes_w + 1) >> 1
    tmp = bytearray(2)
    tfb = framebuf.FrameBuffer(tmp, 8, 1, framebuf.GS2_HMSB)
    exp_rows = []
    for ry in range(8):
        mrow = _MS8[ry]
        for px in range(8):
            tfb.pixel(px, 0, lut[mrow[px]])
        exp_rows.append((bytes(tmp) * reps)[:row_bytes_w])

    mv = memoryview(epd.buffer)
    stride = epd.width >> 2
    xb = x0 >> 2
    for dy in range(h):
        start = (y0 + dy) * stride + xb
        mv[start : start + row_bytes_w] = exp_rows[dy & 7]


def _draw_mix_swatch(epd, x, y, w, h, label, weights):
    sh = h - 14
    _fill_ms8_mix(epd, x, y, w, sh, weights)
    epd.fill_rect(x, y + sh, w, 14, WHITE)
    epd.rect(x, y, w, h, BLACK)
    epd.hline(x, y + sh, w, BLACK)
    tx = x + max(2, (w - len(label) * 8) // 2)
    epd.text(label, tx, y + sh + 3, BLACK)


def _build_grad_rgb(w):
    # 白 -> 浅灰 -> 深灰 -> 黑? 不，专门包含最能暴露 bug 的段: 灰阶 | 粉红 | 鲜红 | 橙 | 黄 | 橄榄 | 黑
    stops = (
        (255, 255, 255),
        (140, 140, 140),  # 50% 纯灰 (OLD 会变黄/橙，FIXED 保持中性灰!)
        (255, 255, 255),
        (255, 165, 165),  # 樱花粉 (OLD 会变橙黄，FIXED 保持白+红粉!)
        (211, 47,  47),   # 鲜红
        (255, 140, 0),    # 活力橙
        (244, 196, 48),   # 明黄
        (102, 102, 0),    # 橄榄绿
        (0,   0,   0),    # 纯黑
    )
    n = len(stops) - 1
    out = []
    for dx in range(w):
        pos = (dx * n) / (w - 1)
        idx = int(pos)
        if idx >= n:
            out.append(stops[-1])
        else:
            f = pos - idx
            a, b = stops[idx], stops[idx + 1]
            out.append((
                int(a[0] + (b[0] - a[0]) * f + 0.5),
                int(a[1] + (b[1] - a[1]) * f + 0.5),
                int(a[2] + (b[2] - a[2]) * f + 0.5),
            ))
    return out


@micropython.native
def _render_grad(epd, x0, y0, w, h, base_rgb, algo, chroma_safe=True):
    fb_px = epd.fb.pixel
    pal = _PALETTE
    rh = h >> 1
    if algo == "microsoft":
        for dy in range(rh):
            mrow = _MS8[dy & 7]
            yy = y0 + dy * 2
            for dx in range(w):
                br, bg, bb = base_rgb[dx]
                thr = (mrow[dx & 7] - 32) * 2
                ci = _nearest_bwry(br + thr, bg + thr, bb + thr, chroma_safe)
                fb_px(x0 + dx, yy, ci)
                fb_px(x0 + dx, yy + 1, ci)
        return

    er0 = [0] * (w * 3)
    er1 = [0] * (w * 3)
    er2 = [0] * (w * 3)
    serp = (algo == "floyd")
    for dy in range(rh):
        odd = serp and ((dy & 1) == 1)
        d = -1 if odd else 1
        dx = (w - 1) if odd else 0
        end = -1 if odd else w
        yy = y0 + dy * 2
        while dx != end:
            bi = dx * 3
            br, bg, bb = base_rgb[dx]
            r = br + (er0[bi] >> 5)
            g = bg + (er0[bi + 1] >> 5)
            b = bb + (er0[bi + 2] >> 5)
            ci = _nearest_bwry(r, g, b, chroma_safe)
            fb_px(x0 + dx, yy, ci)
            fb_px(x0 + dx, yy + 1, ci)

            cr = 0 if r < 0 else (255 if r > 255 else r)
            cg = 0 if g < 0 else (255 if g > 255 else g)
            cb = 0 if b < 0 else (255 if b > 255 else b)
            pr, pg, pb = pal[ci]
            de_r = cr - pr; de_g = cg - pg; de_b = cb - pb
            if de_r > 128: de_r = 128
            elif de_r < -128: de_r = -128
            if de_g > 128: de_g = 128
            elif de_g < -128: de_g = -128
            if de_b > 128: de_b = 128
            elif de_b < -128: de_b = -128

            if algo == "floyd":
                nx = dx + d
                if 0 <= nx < w:
                    ni = nx * 3; er0[ni] += de_r * 14; er0[ni+1] += de_g * 14; er0[ni+2] += de_b * 14
                nx = dx - d
                if 0 <= nx < w:
                    ni = nx * 3; er1[ni] += de_r * 6; er1[ni+1] += de_g * 6; er1[ni+2] += de_b * 6
                er1[bi] += de_r * 10; er1[bi+1] += de_g * 10; er1[bi+2] += de_b * 10
                nx = dx + d
                if 0 <= nx < w:
                    ni = nx * 3; er1[ni] += de_r * 2; er1[ni+1] += de_g * 2; er1[ni+2] += de_b * 2
            else:  # atkinson (1/8 = 4/32)
                nx = dx + d
                if 0 <= nx < w:
                    ni = nx * 3; er0[ni] += de_r * 4; er0[ni+1] += de_g * 4; er0[ni+2] += de_b * 4
                nx = dx + 2 * d
                if 0 <= nx < w:
                    ni = nx * 3; er0[ni] += de_r * 4; er0[ni+1] += de_g * 4; er0[ni+2] += de_b * 4
                nx = dx - d
                if 0 <= nx < w:
                    ni = nx * 3; er1[ni] += de_r * 4; er1[ni+1] += de_g * 4; er1[ni+2] += de_b * 4
                er1[bi] += de_r * 4; er1[bi+1] += de_g * 4; er1[bi+2] += de_b * 4
                nx = dx + d
                if 0 <= nx < w:
                    ni = nx * 3; er1[ni] += de_r * 4; er1[ni+1] += de_g * 4; er1[ni+2] += de_b * 4
                er2[bi] += de_r * 4; er2[bi+1] += de_g * 4; er2[bi+2] += de_b * 4
            dx += d
        er0, er1, er2 = er1, er2, er0
        for i in range(w * 3):
            er2[i] = 0


def main(panel_version="A0"):
    spi = SPI(1, baudrate=8000000, polarity=0, phase=0, sck=Pin(4), mosi=Pin(6))
    epd = EPD_3in98(
        spi, Pin(7, Pin.OUT, value=1), Pin(1, Pin.OUT, value=0),
        Pin(2, Pin.OUT, value=1), Pin(10, Pin.IN),
        rotation=0, panel_version=panel_version, speed=EPD_3in98.SPEED_FAST,
    )

    w1 = (16,  64, 220, 424, "L:PRESETS(FIXED)")
    w2 = (252, 64, 276, 424, "C:24 EXACT MIX(MS8)")
    w3 = (544, 64, 208, 424, "R:OLD vs FIXED")

    try:
        # 1. 全屏白底预画三栏占位框
        epd.fill(WHITE)
        epd.rect(4, 4, epd.width - 8, epd.height - 8, BLACK)
        epd.draw_text("3.98 BWRY 38-COLOR (CHROMA FIXED)", 116, 20, BLACK, scale=2, bold=True)
        epd.draw_text("NO YELLOW GRAY  |  TRUE PINK  |  8MHz", 88, 512, BLACK, scale=2, bold=True)
        for wx, wy, ww, wh, title in (w1, w2, w3):
            epd.rect(wx, wy, ww, wh, BLACK)
            epd.text(title, wx + 8, wy + wh // 2, RED)

        t0 = time.ticks_ms()
        epd.display(speed="fast", keep_power=True)
        print("Base frame (fast):", time.ticks_diff(time.ticks_ms(), t0), "ms")

        # 2. 左栏 (x=16, w=220): canvas.js 14 种原版预设色（精确比例无偏色、无 16px 接缝）
        t_ren = time.ticks_ms()
        wx, wy, ww, wh, title = w1
        epd.fill_rect(wx, wy, ww, wh, WHITE)
        epd.rect(wx, wy, ww, wh, BLACK)
        epd.fill_rect(wx + 2, wy + 2, ww - 4, 18, BLACK)
        epd.text(title, wx + 10, wy + 7, WHITE)

        presets = (
            (((BLACK, 64),),                         "BLACK"),
            (((RED, 64),),                           "RED"),
            (((YELLOW, 64),),                        "YELLOW"),
            (((WHITE, 64),),                         "WHITE"),
            (((YELLOW, 32), (RED, 32)),              "ORANGE"),
            (((WHITE, 40), (RED, 24)),               "PINK"),
            (((RED, 32), (BLACK, 32)),               "MAROON"),
            (((WHITE, 48), (YELLOW, 16)),            "BEIGE"),
            (((YELLOW, 32), (BLACK, 32)),            "OLIVE"),
            (((YELLOW, 16), (RED, 24), (BLACK, 24)), "BROWN"),
            (((WHITE, 56), (BLACK, 8)),              "G10%"),
            (((WHITE, 48), (BLACK, 16)),             "G25%"),
            (((WHITE, 32), (BLACK, 32)),             "G50%"),
            (((WHITE, 16), (BLACK, 48)),             "G75%"),
        )
        for idx, (wts, lbl) in enumerate(presets):
            cx = wx + 8 + (idx & 1) * 104
            cy = wy + 24 + (idx >> 1) * 56
            _draw_mix_swatch(epd, cx, cy, 100, 52, lbl, wts)
        print("  render L:", time.ticks_diff(time.ticks_ms(), t_ren), "ms")
        t0 = time.ticks_ms()
        epd.display_partial(wx, wy, ww, wh, speed="balanced", keep_power=True)
        print("Partial L:PRESETS (balanced):", time.ticks_diff(time.ticks_ms(), t0), "ms")

        # 3. 中栏 (x=252, w=276): 24 种严格单调过渡 BWRY 四面体混色色卡 (4x6, 8x8 无接缝点阵)
        t_ren = time.ticks_ms()
        wx, wy, ww, wh, title = w2
        epd.fill_rect(wx, wy, ww, wh, WHITE)
        epd.rect(wx, wy, ww, wh, BLACK)
        epd.fill_rect(wx + 2, wy + 2, ww - 4, 18, BLACK)
        epd.text(title, wx + 12, wy + 7, WHITE)

        ext24 = (
            # W -> R 粉红阶 (禁黄)
            (((WHITE, 56), (RED, 8)),    "BLSH"),  (((WHITE, 44), (RED, 20)),   "SAKRA"),
            (((WHITE, 32), (RED, 32)),   "ROSE"),  (((WHITE, 16), (RED, 48)),   "CORAL"),
            # W -> Y 奶黄阶 (禁红)
            (((WHITE, 52), (YELLOW, 12)),"IVORY"), (((WHITE, 40), (YELLOW, 24)),"CREAM"),
            (((WHITE, 24), (YELLOW, 40)),"LEMON"), (((WHITE, 12), (YELLOW, 52)),"BUTTR"),
            # Y -> R 橙红阶
            (((YELLOW, 52), (RED, 12)),  "GOLD"),  (((YELLOW, 40), (RED, 24)),  "AMBR"),
            (((YELLOW, 24), (RED, 40)),  "TANG"),  (((YELLOW, 12), (RED, 52)),  "VERM"),
            # R -> B 暗红阶
            (((RED, 52), (BLACK, 12)),   "CRIM"),  (((RED, 40), (BLACK, 24)),   "BRICK"),
            (((RED, 24), (BLACK, 40)),   "WINE"),  (((RED, 12), (BLACK, 52)),   "PLUM"),
            # Y -> B 橄榄阶 (禁红)
            (((YELLOW, 52), (BLACK, 12)),"LIME"),  (((YELLOW, 40), (BLACK, 24)),"MOSS"),
            (((YELLOW, 24), (BLACK, 40)),"DKOLV"), (((YELLOW, 12), (BLACK, 52)),"PINE"),
            # 三色肤色/大地棕
            (((WHITE, 24), (YELLOW, 24), (RED, 16)),                "PEACH"),
            (((WHITE, 16), (YELLOW, 24), (RED, 12), (BLACK, 12)),   "TAN"),
            (((YELLOW, 20), (RED, 24), (BLACK, 20)),                "RUST"),
            (((YELLOW, 12), (RED, 16), (BLACK, 36)),                "CHOC"),
        )
        for idx, (wts, lbl) in enumerate(ext24):
            cx = wx + 12 + (idx & 3) * 64
            cy = wy + 24 + (idx >> 2) * 66
            _draw_mix_swatch(epd, cx, cy, 60, 62, lbl, wts)
        print("  render C:", time.ticks_diff(time.ticks_ms(), t_ren), "ms")
        t0 = time.ticks_ms()
        epd.display_partial(wx, wy, ww, wh, speed="quality", keep_power=True)
        print("Partial C:24 EXACT MIX (quality):", time.ticks_diff(time.ticks_ms(), t0), "ms")

        # 4. 右栏 (x=544, w=208): 直观对比 OLD dither.js (泛黄灰/泛橙粉) vs FIXED 三种算法
        t_ren = time.ticks_ms()
        wx, wy, ww, wh, title = w3
        epd.fill_rect(wx, wy, ww, wh, WHITE)
        epd.rect(wx, wy, ww, wh, BLACK)
        epd.fill_rect(wx + 2, wy + 2, ww - 4, 18, BLACK)
        epd.text(title, wx + 20, wy + 7, WHITE)

        base_rgb = _build_grad_rgb(192)
        rows = (
            ("floyd",     False, "OLD DITHER.JS"),
            ("floyd",     True,  "FIXED FLOYD"),
            ("atkinson",  True,  "FIXED ATKINSON"),
            ("microsoft", True,  "FIXED MS 8x8"),
        )
        for idx, (aid, csafe, label) in enumerate(rows):
            ay = wy + 26 + idx * 98
            _render_grad(epd, wx + 8, ay, 192, 74, base_rgb, aid, chroma_safe=csafe)
            epd.fill_rect(wx + 8, ay + 74, 192, 16, WHITE)
            epd.rect(wx + 8, ay, 192, 90, BLACK)
            epd.hline(wx + 8, ay + 74, 192, BLACK)
            epd.text(label, wx + 8 + max(4, (192 - len(label) * 8) // 2), ay + 78, BLACK)
        print("  render R:", time.ticks_diff(time.ticks_ms(), t_ren), "ms")
        t0 = time.ticks_ms()
        epd.display_partial(wx, wy, ww, wh, speed="quality", keep_power=True)
        print("Partial R:OLD vs FIXED (quality):", time.ticks_diff(time.ticks_ms(), t0), "ms")
    finally:
        epd.sleep()
    print("38-COLOR FIXED DEMO DONE")


if __name__ == "__main__":
    main()
