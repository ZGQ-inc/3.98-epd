# 3.98" BWRY 电子墨水屏随身伴侣 · 硬件物料清单 (BOM)

> **当前主线版本**: **SlimBadge-C6 v2 (`pcb_pro` / `pcb_lite` + V2.8 超薄三明治外壳 · 已移除 `Std` 档位)**<br>
> **历史 v1 参考**: 分体式 ESP32-C3 SuperMini + TP4056 + 45° 转接板方案已归档至 [`3d_models/v1_legacy/BOM_v1.md`](3d_models/v1_legacy/BOM_v1.md)<br>
> 💰 **成本参考**：顶配 (`Pro`) 单套/整单采购价格与 MOQ 明细详见 [`PRICE_REFERENCE.md`](PRICE_REFERENCE.md)。<br>
> ⚠️ **进度提示**：`BOM_JLCSMT_*.csv` 与 `BOM_SZLCSC_*.csv` 已更新为纯国产低成本料号；下周将按 [`PCB_TODO.md`](PCB_TODO.md) 同步重构 PCB 新封装 (`JBL-102316832`、`FSV8023`、`CHT40MEMS`、`TSC4A`) 及中框 TF/按键开口。

---

## 🖥️ 核心模块与结构件清单

| 类别 | 物料名称 | 推荐规格型号 | 数量 | 说明 |
| :--- | :--- | :--- | :---: | :--- |
| **墨水屏面板** | 3.98" 四色 BWRY 电子纸 | **`SE0398NZ07-FNG-A0` / `A1`** (`768×552`, `SSD1683`, 24P 0.8mm / 转接后 0.5mm) | 1 片 | 支持裸屏正面嵌入前框，带 `0.7mm` 玻璃视窗保护 |
| **主控 PCB** | SlimBadge-C6 4 层沉金主板 | **Pro / Lite** 二选一（`99.1 × 62.1 × 0.8 mm` ENIG） | 1 块 | 集成 ESP32-C6、四色高压驱动升压电路、Type-C、拨动开关与功能键 |
| **NFC 软板** | 3.98" NFC 双面线圈 FPC | `nfc_antenna_fpc`（`62.0 × 44.0 × 0.12 mm` + `0.20mm` PI 补强 + `U_KEY` NTAG216） | 1 块 | 仅 Pro 版需要，接入主板 `J_NFC1` |
| **电池** | 3.7V 聚合物锂电池 | 带保护板超薄电芯（适配 v2 中框 `81.25 × 50.85 × 3.50 mm` 电池仓，带 `SH1.0 2P` 插头） | 1 块 | 请勿超过 `3.2~3.5 mm` 厚度，确保合盖无挤压 |
| **视窗玻璃** | 超薄钢化保护玻璃 | **`85.0 × 63.0 × 0.7 mm`**（四角 `R4.5`） | 1 片 | 嵌入 [`hardware/stl/case_front_0.7glass.stl`](stl/case_front_0.7glass.stl) 正面凹槽 |
| **紧固件** | 热熔铜螺母 & 机械螺丝 | **M2** 滚花铜螺母（×8：前盖 4 + 中框 4） + **M2** 沉头螺丝 ×4 | 1 套 | 四角 `X = ±46.80, Y = ±32.30 mm` 三明治锁紧 |
| **吸附磁铁** | N52 圆形强磁 | **Ø6.0 × 0.8~1.0 mm** | 4 颗 | 装入 [`case_back_slim.stl`](stl/case_back_slim.stl) 内壁 4 处避让沉孔 |
| **导光柱** | 透明 PETG 卡扣导光件 | [`light_pipe_front_led1.stl`](stl/light_pipe_front_led1.stl) + [`light_pipe_rear_leds.stl`](stl/light_pipe_rear_leds.stl) | 各 1 个 | **仅导光柱使用透明 PETG 打印**，卡入前后盖指示灯孔 |
| **3D 打印外壳** | 前框 / 中框 / 后盖 / 按键 | 见 [`hardware/stl/`](stl/) 共 7 个即打 STL | 1 套 | 含 `button_cap_sw2.stl`、`switch_cap_slim.stl` |

---

## 🧩 两个 PCB 版本器件差异与贴片 BOM 索引

详细单颗阻容、LCSC 编号及贴片坐标请以各版本目录下的嘉立创 SMT CSV 为准（对应 EasyEDA Pro 压缩包内也已附带）：

| 版本 | 核心方案差异 | 完整 SMT BOM (JLCSMT / SZLCSC) | 贴片坐标 (CPL) |
| :--- | :--- | :--- | :--- |
| **Pro 纯国产旗舰版** [`pcb_pro/`](pcb_pro/README.md) | 保留最高规格 **`ESP32-C6-MINI-1-H8`** (`8MB / -40~105℃`, `C42403058`)，其余功能器件全面切换低成本纯国产现货：金比莱 `JBL-102316832` 自弹 Push-Push TF 卡座 (`C53190331`, 省 ¥36/5片)、福芯微 `FSV8023` NFC (`C19192099`, 配 `C_NFC 22pF` `C1555`)、兆易创新 `GD25Q128ESIGR` Flash (`C2928891`)、捷茂微 `BM8563EHA` RTC (`C21390375`) + 华昕 `3K32.768XQ` (`C19723454`)、上海矽睿 `QMI8658A` (`C3021082`)、西博臣 `CHT40MEMS` (`C54305346`)、光宝 `LTR-303ALS-01` (`C364577`)、友台 `USBLC6-2SC6` (`C2687116`)、友台 `AO3400A` (`C347475`)、首韩 `TSC4A` 无柱侧按 (`C2906284`) | [`BOM_JLCSMT_SlimBadge_C6_pro.csv`](pcb_pro/BOM_JLCSMT_SlimBadge_C6_pro.csv) · [`BOM_SZLCSC_SlimBadge_C6_pro.csv`](pcb_pro/BOM_SZLCSC_SlimBadge_C6_pro.csv) | [`CPL_JLCSMT_SlimBadge_C6_pro.csv`](pcb_pro/CPL_JLCSMT_SlimBadge_C6_pro.csv) |
| **Lite 精简版** [`pcb_lite/`](pcb_lite/README.md) | 采用 `ESP32-C6-MINI-1-H4` (`4MB / -40~105℃`, `C6553337`)，裁剪 IMU (`QMI8658A`)、温湿度 (`CHT40MEMS`)、光照 (`LTR-303ALS-01`)、RTC (`BM8563EHA`)、NFC (`FSV8023` / `J_NFC1`)、TF 卡槽 (`J_TF1`) 与外置 Flash (`U12`)，保留 SY6970 快充、高压升压与国产化分立器件（`TSC4A` `C2906284`、`UMW USBLC6` `C2687116`、`UMW AO3400A` `C347475`、`R12 2.2Ω` `C2907006`） | [`BOM_JLCSMT_SlimBadge_C6_lite.csv`](pcb_lite/BOM_JLCSMT_SlimBadge_C6_lite.csv) · [`BOM_SZLCSC_SlimBadge_C6_lite.csv`](pcb_lite/BOM_SZLCSC_SlimBadge_C6_lite.csv) | [`CPL_JLCSMT_SlimBadge_C6_lite.csv`](pcb_lite/CPL_JLCSMT_SlimBadge_C6_lite.csv) |
| **NFC FPC** [`nfc_fpc/`](nfc_fpc/README.md) | 2 层柔性双螺旋天线，板载 `U_KEY` (`NTAG216` DFN-2 `1.2×0.8mm`；需自行核实 RFID 芯片供货或手工焊，LCSC 列留空防错贴) | [`BOM_JLCSMT_NFC_FPC.csv`](nfc_fpc/BOM_JLCSMT_NFC_FPC.csv) | [`CPL_JLCSMT_NFC_FPC.csv`](nfc_fpc/CPL_JLCSMT_NFC_FPC.csv) |

---

## ⚠️ 选型关键提醒

1. **四色电泳高压电路**：3.98" BWRY 墨水屏需要约 `+22V / -20V` 驱动电压，本仓库 `SlimBadge-C6` 主板已内置完整升压电感（`L1 68uH`）与高压电容网络；如使用 v1 分体式开发板方案，请务必配合对应高压转接板使用（详见 [`3d_models/v1_legacy/BOM_v1.md`](3d_models/v1_legacy/BOM_v1.md)）。
2. **光照度传感器 (`LTR-303ALS-01`) 与 RGB (`LED1`)**：V2.8 前盖仅在 `LED1` 与后盖三颗状态灯处安装透明 PETG 导光柱；`LTR-303ALS-01`（I2C `0x29`, DFN-6 `2×2mm`, LCSC `C364577`, 现货 9,000+ / MOQ=1, ~¥3.34）光照开孔为纯下沉广角斜坡窗口，**切勿加装导光柱遮挡芯片受光面**；极简测试时也可留空 `U8` 不影响其余系统功能。
3. **立创 BOM 配单与 SMT 贴片库提示**：
   - 全系列 `BOM_SZLCSC_*.csv` 已统一采用 **UTF-8 with BOM (`utf-8-sig`)** 编码并对齐立创商城在售型号，直接导入 [`bom.szlcsc.com`](https://bom.szlcsc.com/bom.html) 即可正常识别中文表头、零待确认匹配（手焊采买建议传 `BOM_SZLCSC_*`）。
   - `R12 (2.2Ω 0603)` 统一改为立创与嘉立创均有百万级现货的富捷 `FRC0603F2R20TS` (`C2907006`)；若仅做嘉立创全托管 SMT 且需要省去扩展库换料费，`0603WAF220KT5E` (`C22939`, SMT 基础库) 在嘉立创工厂仍有余料可替换。
   - **BOM CSV 已完成纯国产化切换**；请注意新封装（`JBL-102316832`、`FSV8023`、`CHT40MEMS`、`TSC4A`）须待下周按 [`PCB_TODO.md`](PCB_TODO.md) 同步重建 KiCad PCB/Gerber 与中框 STL 后再下单生产。`U12`（兆易创新 `GD25Q128ESIGR` `C2928891`）如需进一步降本，手焊测试亦可选经济型管装 `ZD25Q128CSIGT` (`C19626875`)。
