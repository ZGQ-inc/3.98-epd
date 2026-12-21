# 3.98英寸 4色墨水屏 MicroPython 驱动 (优化版)
# 适用型号: SE0398NZ07-FNG-A0 / SE0398NZ07-FNG-A1
# 分辨率: 768 x 552 (4-Color BWRY: 黑 / 白 / 黄 / 红)
# 驱动架构: 交错式物理扫描线映射 (0x83 2D 窗口 + 0x10 + 0x30 PLL 加速)
# Note: 经实测 8MHz 杜邦线零锯齿（20MHz 飞线会出现边沿毛刺）；短走线 PCB 可按需尝试更高波特率
# By ZGQ Inc.

import framebuf
import time

# 4色像素编码 (2-bit per pixel, 对应 MicroPython framebuf.GS2_HMSB 规范):
# 0b00 (0): 黑色 BLACK
# 0b01 (1): 白色 WHITE
# 0b10 (2): 黄色 YELLOW
# 0b11 (3): 红色 RED
BLACK  = 0
WHITE  = 1
YELLOW = 2
RED    = 3

# 0x30 PLL 时钟提速档位 (仅低 4 位 0x02..0x07 有效；实测 OTP 波形未开放自定义 LUT 绕过)
SPEED_QUALITY  = "quality"   # 0x02: ~15.3s (原厂默认，四色最饱满)
SPEED_BALANCED = "balanced"  # 0x03: ~11.7s (1.30x，红黄均衡)
SPEED_FAST     = "fast"      # 0x04: ~10.1s (1.52x，默认快刷，8MHz 实测零锯齿)
SPEED_TURBO    = "turbo"     # 0x05: ~8.9s  (1.71x，红黄略暗)
SPEED_DRAFT    = "draft"     # 0x06: ~7.6s  (2.01x，草稿/纯黑白预览)
SPEED_MAX      = "max"       # 0x07: ~6.4s  (2.39x，极限速度，红黄明显偏暗)

_SPEED_PLL = {
    SPEED_QUALITY:  0x02,
    SPEED_BALANCED: 0x03,
    SPEED_FAST:     0x04,
    SPEED_TURBO:    0x05,
    SPEED_DRAFT:    0x06,
    SPEED_MAX:      0x07,
}

# 2-bit 像素位置重排对齐查找表 (MicroPython GS2_HMSB 与 SPI 硬件传输 MSB 顺序双向自反映射)
_LUT_REV = bytes(((b & 0x03) << 6) | ((b & 0x0C) << 2) | ((b & 0x30) >> 2) | ((b & 0xC0) >> 6) for b in range(256))


@micropython.viper
def _lut_transform(buf_ptr: ptr8, n: int, lut_ptr: ptr8):
    for i in range(n):
        buf_ptr[i] = lut_ptr[buf_ptr[i]]


class EPD_3in98:
    BLACK  = BLACK
    WHITE  = WHITE
    YELLOW = YELLOW
    RED    = RED

    WIDTH  = 768
    HEIGHT = 552

    SPEED_QUALITY  = SPEED_QUALITY
    SPEED_BALANCED = SPEED_BALANCED
    SPEED_FAST     = SPEED_FAST
    SPEED_TURBO    = SPEED_TURBO
    SPEED_DRAFT    = SPEED_DRAFT
    SPEED_MAX      = SPEED_MAX

    def __init__(self, spi, cs, dc, rst, busy, rotation=0, panel_version='A0', speed=SPEED_FAST):
        """
        初始化 3.98 英寸 4 色墨水屏驱动
        :param spi: machine.SPI 实例 (飞线/杜邦线推荐 baudrate=8000000, polarity=0, phase=0)
        :param cs: machine.Pin (片选, 低电平使能)
        :param dc: machine.Pin (数据/指令选择, 0=CMD, 1=DATA)
        :param rst: machine.Pin (硬件复位引脚, 低电平复位)
        :param busy: machine.Pin (忙碌状态检测, 低电平=忙碌, 高电平=就绪)
        :param rotation: 旋转方向 (0=正常横屏 768x552, 2=翻转 180 度横屏)
        :param panel_version: 屏幕版本 ('A0' 或 'A1')
        :param speed: 默认 0x30 提速档位 ("quality"/"balanced"/"fast"/"turbo"/"draft"/"max")
        """
        self.spi = spi
        self.cs = cs
        self.dc = dc
        self.rst = rst
        self.busy = busy
        self.panel_version = panel_version.upper()
        self.rotation = rotation
        self.speed = self._resolve_speed(speed)[0]

        self.width = self.WIDTH
        self.height = self.HEIGHT

        # 物理显存分配: 768 * 552 // 4 = 105,984 字节 (~103.5 KB)
        self.buffer = bytearray(self.width * self.height // 4)
        self.fb = framebuf.FrameBuffer(self.buffer, self.width, self.height, framebuf.GS2_HMSB)

        # 预分配固定 SPI 缓冲，消除 552 行循环内重复申请内存
        self._cmd_buf = bytearray(1)
        self._data_buf = bytearray(1)
        self._area_buf = bytearray([0x00, 0x00, 0x02, 0xFF, 0, 0, 0, 0, 0x01])
        self._full_area = bytes([0x00, 0x00, 0x02, 0xFF, 0x00, 0x00, 0x02, 0x57, 0x01])
        self._power_on = False

        self.init_hw()

    @staticmethod
    def _resolve_speed(speed):
        if isinstance(speed, int):
            if 0x02 <= speed <= 0x07:
                for k, v in _SPEED_PLL.items():
                    if v == speed:
                        return k, v
            raise ValueError(f"Unsupported PLL value {speed!r}, expected 0x02..0x07")
        key = str(speed).strip().lower()
        if key not in _SPEED_PLL:
            raise ValueError(f"Unsupported speed {speed!r}, expected one of {tuple(_SPEED_PLL)}")
        return key, _SPEED_PLL[key]

    def set_speed(self, speed):
        """切换默认 0x30 PLL 刷新速度档位"""
        name, pll = self._resolve_speed(speed)
        self.speed = name
        self._send_cmd(0x30)
        self._send_data(pll)

    # FrameBuffer 标准绘图 API 穿透封装
    def fill(self, c): self.fb.fill(c)
    def pixel(self, x, y, c=None):
        if c is None: return self.fb.pixel(x, y)
        self.fb.pixel(x, y, c)
    def text(self, s, x, y, c=1): self.fb.text(s, x, y, c)
    def rect(self, x, y, w, h, c): self.fb.rect(x, y, w, h, c)
    def fill_rect(self, x, y, w, h, c): self.fb.fill_rect(x, y, w, h, c)
    def line(self, x1, y1, x2, y2, c): self.fb.line(x1, y1, x2, y2, c)
    def hline(self, x, y, w, c): self.fb.hline(x, y, w, c)
    def vline(self, x, y, h, c): self.fb.vline(x, y, h, c)
    def blit(self, fbuf, x, y, key=-1): self.fb.blit(fbuf, x, y, key)
    def show(self): self.display()

    def draw_text(self, s, x, y, color=0, scale=2, bold=True):
        """绘制大字号 ASCII 文本 (支持 scale 放大倍数与加粗描边)"""
        if scale <= 1 and not bold:
            self.fb.text(s, x, y, color)
            return
        w = len(s) * 8
        h = 8
        tmp_buf = bytearray(w * h // 8)
        tfb = framebuf.FrameBuffer(tmp_buf, w, h, framebuf.MONO_HLSB)
        tfb.text(s, 0, 0, 1)
        b_ext = 1 if bold else 0
        for py in range(8):
            y_pos = y + py * scale
            for px in range(w):
                if tfb.pixel(px, py):
                    x_pos = x + px * scale
                    self.fb.fill_rect(x_pos, y_pos, scale + b_ext, scale, color)

    def blit_raw_2bpp(self, file_path, x, y, w, h):
        """将 2-bit 原生点阵图片 (GS2_HMSB 格式) 流式载入显存"""
        row_bytes = w // 4
        x_byte = x // 4
        mv = memoryview(self.buffer)
        stride = self.width // 4
        with open(file_path, 'rb') as f:
            for r in range(h):
                start = (y + r) * stride + x_byte
                f.readinto(mv[start : start + row_bytes])

    def _send_cmd(self, cmd):
        self._cmd_buf[0] = cmd
        self.dc.value(0)
        self.cs.value(0)
        self.spi.write(self._cmd_buf)
        self.cs.value(1)

    def _send_data(self, data):
        self.dc.value(1)
        self.cs.value(0)
        if isinstance(data, int):
            self._data_buf[0] = data
            self.spi.write(self._data_buf)
        else:
            self.spi.write(data)
        self.cs.value(1)

    def _wait_busy(self, timeout_ms=35000):
        """等待 BUSY 引脚变高（空闲）"""
        t0 = time.ticks_ms()
        time.sleep_ms(10)
        while self.busy.value() == 0:
            if time.ticks_diff(time.ticks_ms(), t0) > timeout_ms:
                print("[WARN] EPD BUSY wait timeout (%d ms)!" % timeout_ms)
                break
            time.sleep_ms(20)

    def _map_s2_to_y(self, s2):
        if self.panel_version == 'A1':
            return (s2 * 2) - 599 if s2 <= 299 else (s2 * 2)
        return (s2 * 2) if s2 <= 275 else (1103 - 2 * s2)

    def _set_ptlw(self, x0, x1, y0, y1):
        area = self._area_buf
        area[0] = (x0 >> 8) & 0xFF
        area[1] = x0 & 0xFF
        area[2] = (x1 >> 8) & 0xFF
        area[3] = x1 & 0xFF
        area[4] = (y0 >> 8) & 0xFF
        area[5] = y0 & 0xFF
        area[6] = (y1 >> 8) & 0xFF
        area[7] = y1 & 0xFF
        self._send_cmd(0x83)
        self._send_data(area)

    def init_hw(self, speed=None):
        """执行硬件复位、基础配置、0x30 PLL 设定与高压上电"""
        _, pll = self._resolve_speed(self.speed if speed is None else speed)
        self.rst.value(0)
        time.sleep_ms(20)
        self.rst.value(1)
        time.sleep_ms(20)
        self._wait_busy(2000)

        self._send_cmd(0x00)
        self._send_data(0x0B)
        self._send_cmd(0x61)
        self._send_data(b'\x03\x00\x02\x58')
        self._send_cmd(0x30)
        self._send_data(pll)
        self._send_cmd(0x04)
        self._wait_busy(2000)
        self._power_on = True

    def power_off(self):
        """关断升压回路，防止屏幕过充损耗"""
        if self._power_on:
            self._send_cmd(0x02)
            self._send_data(0x00)
            self._wait_busy(5000)
            self._power_on = False

    def display(self, speed=None, keep_power=False):
        """全屏刷新，可通过 speed 覆盖默认档位 ("quality" ~15.3s / "balanced" ~11.7s / "fast" ~10.1s 等)"""
        _, pll = self._resolve_speed(self.speed if speed is None else speed)
        if not self._power_on:
            self.init_hw(speed=pll)
        else:
            self._send_cmd(0x30)
            self._send_data(pll)

        _lut_transform(self.buffer, len(self.buffer), _LUT_REV)
        buf_mv = memoryview(self.buffer)
        flip_180 = (self.rotation == 2)

        try:
            for s2 in range(552):
                row = (551 - s2) if flip_180 else s2
                y = self._map_s2_to_y(s2)
                self._set_ptlw(0, 767, y, y)
                self._send_cmd(0x10)
                self._send_data(buf_mv[row * 192 : (row + 1) * 192])

            self._send_cmd(0x83)
            self._send_data(self._full_area)

            self._send_cmd(0x12)
            self._send_data(0x01)
            self._wait_busy(timeout_ms=35000)

            if not keep_power:
                self.power_off()
        finally:
            _lut_transform(self.buffer, len(self.buffer), _LUT_REV)

    def display_partial(self, x, y, w, h, speed=None, keep_power=False):
        """2D 硬件窗口局部刷新 (0x83 PTLW)。
        窗口外保持原样不动不闪；窗口内仍走 OTP 波形闪烁刷新并彻底清除黑底残影。
        注：因 A0/A1 栅极交错扫描，若 Y 区间不关于中心 (275.5) 对称，窗口内仍保留对侧行原 SRAM 数据。
        """
        if w <= 0 or h <= 0:
            return
        x0 = max(0, (int(x) // 4) * 4)
        x1 = min(self.width - 1, ((int(x + w) + 3) // 4) * 4 - 1)
        r0 = max(0, int(y))
        r1 = min(self.height - 1, int(y + h - 1))
        if x1 < x0 or r1 < r0:
            return

        _, pll = self._resolve_speed(self.speed if speed is None else speed)
        if not self._power_on:
            self.init_hw(speed=pll)
        else:
            self._send_cmd(0x30)
            self._send_data(pll)

        _lut_transform(self.buffer, len(self.buffer), _LUT_REV)
        buf_mv = memoryview(self.buffer)
        bx0 = x0 >> 2
        bx1 = (x1 >> 2) + 1
        flip_180 = (self.rotation == 2)

        try:
            # 实测 SE0398NZ07-A0 (0x00=0x0B): 0x83 的 X 窗口地址相对于 0x10 行内左->右像素顺序镜像
            if flip_180:
                hw_x0, hw_x1 = x0, x1
            else:
                hw_x0 = (self.width - 1) - x1
                hw_x1 = (self.width - 1) - x0
            y_min = 600
            y_max = -1
            for row in range(r0, r1 + 1):
                s2 = (551 - row) if flip_180 else row
                py = self._map_s2_to_y(s2)
                if py < y_min: y_min = py
                if py > y_max: y_max = py
                self._set_ptlw(hw_x0, hw_x1, py, py)
                self._send_cmd(0x10)
                start = row * 192
                self._send_data(buf_mv[start + bx0 : start + bx1])

            self._set_ptlw(hw_x0, hw_x1, y_min, y_max)
            self._send_cmd(0x12)
            self._send_data(0x01)
            self._wait_busy(timeout_ms=35000)

            if not keep_power:
                self.power_off()
        finally:
            _lut_transform(self.buffer, len(self.buffer), _LUT_REV)

    def clear(self, color=WHITE, speed=None):
        """以指定颜色清屏"""
        self.fill(color)
        self.display(speed=speed)

    def sleep(self):
        """关断高压并使屏幕主控进入超低功耗休眠模式"""
        self.power_off()
        self._send_cmd(0x07)
        self._send_data(0xA5)
        time.sleep_ms(100)
