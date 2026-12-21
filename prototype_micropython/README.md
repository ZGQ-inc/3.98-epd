# 3.98" BWRY 墨水屏 MicroPython 原型验证 Demo (Prototype)

本目录包含了项目初期用于验证 3.98 英寸四色墨水屏（`SE0398NZ07-FNG-A0/A1`，私有 OTP 四色 BWRY 协议，768×552 分辨率）硬件管脚、SPI 通信、微粒抖动算法与刷新加速/局部窗口的核心 MicroPython 驱动与测试例程。

---

## 📁 文件清单

- **`epd3in98.py`**:
  - 3.98 英寸 4 色电子墨水屏 (`SE0398NZ07-FNG-A0/A1`) 的 MicroPython 底层驱动库（飞线推荐 `8 MHz` SPI，实测 `20 MHz` 飞线会出现边沿锯齿）。
  - 支持 **`0x30` PLL 提速档位**（`quality` ~15.3s / `balanced` ~11.7s / `fast` ~10.1s 默认 / `turbo` ~8.9s / `draft` ~7.6s / `max` ~6.4s）及 **`0x83` 2D 硬件窗口局部刷新** `display_partial(x, y, w, h, speed=...)`（框外不动不闪，框内仍走 OTP 闪烁波形）。
  - *(注：实测未发现公开自定义 LUT 绕过 OTP 入口；`0x20` 带参数写入会锁死 `BUSY` 直至 `RST`。)*
- **`demo_partial.py`**:
  - 2D 局部窗口单色演示：依次在独立窗口刷新 **黑白 (`fast`) / 黄白 (`balanced`) / 红白 (`quality`)**，对比发色与耗时。
- **`demo_dither_partial.py`**:
  - 复刻并对比前端 [dither.js](../cf_pages/js/dither.js) 与 [canvas.js](../cf_pages/js/canvas.js) 预设调色板（增加灰阶锁与纯粉禁黄锁修复泛黄/泛橙问题），在非对称三栏（宽 `220 / 276 / 208`）`0x83` 局部窗口内呈现 `14` 修复预设色 + `24` 精确比例无接缝混色 + `OLD dither.js vs FIXED` 对比。
- **`demo.py`**:
  - 基础硬件与图像测试脚本。
  - 演示了四色基础几何图形绘制、文字排版题字以及将 RAW 二进制图像推送至墨水屏物理刷新的完整流程。
- **`convert_image.py`**:
  - PC 端图片格式转换与 4 色 Floyd-Steinberg 误差扩散抖动算法脚本。
  - 可将任意格式的 JPG/PNG 图片缩放为 768×552 并转换为黑/白/红/黄 4 色 2bpp 原始显存二进制文件（`.raw`）。
- **`avatar.raw`**:
  - 预生成的 768×552 4 色测试图片二进制数据样本（可直接由 `demo.py` 读取刷屏）。
- **`SE0398NZ07_MicroPython.zip`**:
  - 原始完整备份压缩包（含厂家技术参考、引脚对照图与初期测试工程）。

---

## 🚀 快速测试方法 (MicroPython)

1. 在开发板（如 ESP32-C3）上刷入标准 MicroPython 固件；
2. 使用 Thonny IDE 或 `mpremote` / `ampy` 将 `epd3in98.py`、`demo.py` 和 `avatar.raw` 上传到开发板根目录；
3. 根据硬件接线修改 `demo.py` 中的 GPIO 引脚分配（SCK, MOSI, CS, DC, RST, BUSY）；
4. 运行 `demo.py`，墨水屏即可完成物理颗粒沉淀全彩刷新。
