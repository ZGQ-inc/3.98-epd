# 3.98英寸 4色墨水屏：2D 局部窗口刷新演示（黑白 / 黄白 / 红白）
# 使用验证零锯齿的 8MHz SPI + 0x30 PLL 提速档位
# By ZGQ Inc.

from machine import Pin, SPI
import time
from epd3in98 import EPD_3in98, BLACK, WHITE, YELLOW, RED


def main(panel_version="A0"):
    spi = SPI(1, baudrate=8000000, polarity=0, phase=0, sck=Pin(4), mosi=Pin(6))
    epd = EPD_3in98(
        spi, Pin(7, Pin.OUT, value=1), Pin(1, Pin.OUT, value=0),
        Pin(2, Pin.OUT, value=1), Pin(10, Pin.IN),
        rotation=0, panel_version=panel_version, speed=EPD_3in98.SPEED_FAST,
    )

    # 1. 全白底 + 细黑框（0x30=0x04 快刷 ~11.3s）
    epd.fill(WHITE)
    epd.rect(8, 8, epd.width - 16, epd.height - 16, BLACK)
    epd.draw_text("3.98 PTLW DEMO (8MHz)", 180, 24, BLACK, scale=2, bold=True)
    t0 = time.ticks_ms()
    epd.display(speed="fast", keep_power=True)
    print("Base full (fast):", time.ticks_diff(time.ticks_ms(), t0), "ms")

    # 2. 三个关于中心 Y=275.5 对称的 2D 局部窗口（零对侧行泄漏）
    #    依次独立演示：黑白 (fast ~10.1s) -> 黄白 (balanced ~11.7s) -> 红白 (quality ~15.3s)
    boxes = [
        (32,  64, 192, 424, BLACK,  "B / W", "fast"),
        (288, 64, 192, 424, YELLOW, "Y / W", "balanced"),
        (544, 64, 192, 424, RED,    "R / W", "quality"),
    ]
    for x, y, w, h, col, label, spd in boxes:
        epd.fill_rect(x, y, w, h, WHITE)
        epd.fill_rect(x, y + h // 2, w, h // 2, col)
        epd.rect(x, y, w, h, BLACK)
        epd.draw_text(label, x + 48, y + 90, BLACK, scale=2, bold=True)
        epd.draw_text(spd.upper(), x + 28, y + h // 2 + 90, WHITE if col != YELLOW else BLACK, scale=2, bold=True)
        t0 = time.ticks_ms()
        epd.display_partial(x, y, w, h, speed=spd, keep_power=True)
        print(f"Partial {label} ({spd}):", time.ticks_diff(time.ticks_ms(), t0), "ms")

    epd.sleep()
    print("DEMO PARTIAL DONE")


if __name__ == "__main__":
    main()
