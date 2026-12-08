# 3.98" BWRY 电子墨水屏随身伴侣 · 硬件物料清单 (BOM)

> **当前主线版本**: **SlimBadge-C6 v2 (`pcb_pro` / `pcb_std` / `pcb_lite` + V2.8 超薄三明治外壳)**  
> **历史 v1 参考**: 分体式 ESP32-C3 SuperMini + TP4056 + 45° 转接板方案已归档至 [`3d_models/v1_legacy/BOM_v1.md`](3d_models/v1_legacy/BOM_v1.md)

---

## 🖥️ 核心模块与结构件清单

| 类别 | 物料名称 | 推荐规格型号 | 数量 | 说明 |
| :--- | :--- | :--- | :---: | :--- |
| **墨水屏面板** | 3.98" 四色 BWRY 电子纸 | **`SE0398NZ07-FNG-A0` / `A1`** (`768×552`, `SSD1683`, 24P 0.8mm / 转接后 0.5mm) | 1 片 | 支持裸屏正面嵌入前框，带 `0.7mm` 玻璃视窗保护 |
| **主控 PCB** | SlimBadge-C6 4 层沉金主板 | **Pro / Std / Lite** 三选一（`99.1 × 62.1 × 0.8 mm` ENIG） | 1 块 | 集成 ESP32-C6、四色高压驱动升压电路、Type-C、拨动开关与功能键 |
| **NFC 软板** | 3.98" NFC 双面线圈 FPC | `nfc_antenna_fpc`（`62.0 × 44.0 × 0.12 mm` + `0.20mm` PI 补强 + `U_KEY` NTAG216） | 1 块 | 仅 Pro / Std 版需要，接入主板 `J_NFC1` |
| **电池** | 3.7V 聚合物锂电池 | 带保护板超薄电芯（适配 v2 中框 `81.25 × 50.85 × 3.50 mm` 电池仓，带 `SH1.0 2P` 插头） | 1 块 | 请勿超过 `3.2~3.5 mm` 厚度，确保合盖无挤压 |
| **视窗玻璃** | 超薄钢化保护玻璃 | **`85.0 × 63.0 × 0.7 mm`**（四角 `R4.5`） | 1 片 | 嵌入 [`hardware/stl/case_front_0.7glass.stl`](stl/case_front_0.7glass.stl) 正面凹槽 |
| **紧固件** | 热熔铜螺母 & 机械螺丝 | **M2** 滚花铜螺母（×8：前盖 4 + 中框 4） + **M2** 沉头螺丝 ×4 | 1 套 | 四角 `X = ±46.80, Y = ±32.30 mm` 三明治锁紧 |
| **吸附磁铁** | N52 圆形强磁 | **Ø6.0 × 0.8~1.0 mm** | 4 颗 | 装入 [`case_back_slim.stl`](stl/case_back_slim.stl) 内壁 4 处避让沉孔 |
| **导光柱** | 透明 PETG 卡扣导光件 | [`light_pipe_front_led1.stl`](stl/light_pipe_front_led1.stl) + [`light_pipe_rear_leds.stl`](stl/light_pipe_rear_leds.stl) | 各 1 个 | **仅导光柱使用透明 PETG 打印**，卡入前后盖指示灯孔 |
| **3D 打印外壳** | 前框 / 中框 / 后盖 / 按键 | 见 [`hardware/stl/`](stl/) 共 7 个即打 STL | 1 套 | 含 `button_cap_sw2.stl`、`switch_cap_slim.stl` |

---

## 🧩 三个 PCB 版本器件差异与贴片 BOM 索引

详细单颗阻容、LCSC 编号及贴片坐标请以各版本目录下的嘉立创 SMT CSV 为准（对应 EasyEDA Pro 压缩包内也已附带）：

| 版本 | 核心方案差异 | 完整 SMT BOM (JLCSMT / SZLCSC) | 贴片坐标 (CPL) |
| :--- | :--- | :--- | :--- |
| **Pro 旗舰版** [`pcb_pro/`](pcb_pro/README.md) | 进口高规格全套（Molex `503398-1892` Push-Push 自弹 TF `C428492`、`W25Q128JVSIQ` Flash、`PCF8563TS` TSSOP-8、`ME6211C33M5G-N` `C82942`、全传感 `QMI8658C`+`SHT40`+`OPT3001`+`ST25DV04K`） | [`BOM_JLCSMT_SlimBadge_C6_pro.csv`](pcb_pro/BOM_JLCSMT_SlimBadge_C6_pro.csv) · [`BOM_SZLCSC_SlimBadge_C6_pro.csv`](pcb_pro/BOM_SZLCSC_SlimBadge_C6_pro.csv) | [`CPL_JLCSMT_SlimBadge_C6_pro.csv`](pcb_pro/CPL_JLCSMT_SlimBadge_C6_pro.csv) |
| **Std 标准版** [`pcb_std/`](pcb_std/README.md) | 保留全部功能，同盘封装下采用国产平替芯片（Molex `503398-1892` Push-Push 自弹 TF `C428492`、`XT25F128BSSIGU` SOP-8 `C558845`、`BM8563` TSSOP-8 `C194063`、`GXHT40AD` DFN-4 `C48887140` 等），性价比最高 | [`BOM_JLCSMT_SlimBadge_C6_std.csv`](pcb_std/BOM_JLCSMT_SlimBadge_C6_std.csv) · [`BOM_SZLCSC_SlimBadge_C6_std.csv`](pcb_std/BOM_SZLCSC_SlimBadge_C6_std.csv) | [`CPL_JLCSMT_SlimBadge_C6_std.csv`](pcb_std/CPL_JLCSMT_SlimBadge_C6_std.csv) |
| **Lite 精简版** [`pcb_lite/`](pcb_lite/README.md) | 裁剪 IMU (`QMI8658C`)、温湿度 (`GXHT40AD`/`SHT40`)、光照 (`OPT3001`)、RTC (`PCF8563`)、NFC (`ST25DV04K` / `J_NFC1`)、TF 卡槽 (`J_TF1`) 与外置 Flash (`U12`)，保留完整墨水屏高压升压与 SY6970 快充电源链路 | [`BOM_JLCSMT_SlimBadge_C6_lite.csv`](pcb_lite/BOM_JLCSMT_SlimBadge_C6_lite.csv) · [`BOM_SZLCSC_SlimBadge_C6_lite.csv`](pcb_lite/BOM_SZLCSC_SlimBadge_C6_lite.csv) | [`CPL_JLCSMT_SlimBadge_C6_lite.csv`](pcb_lite/CPL_JLCSMT_SlimBadge_C6_lite.csv) |
| **NFC FPC** [`nfc_fpc/`](nfc_fpc/README.md) | 2 层柔性双螺旋天线，板载 `U_KEY` (`NTAG216` DFN-2 `1.2×0.8mm`；需自行核实 RFID 芯片供货或手工焊，LCSC 列留空防错贴) | [`BOM_JLCSMT_NFC_FPC.csv`](nfc_fpc/BOM_JLCSMT_NFC_FPC.csv) | [`CPL_JLCSMT_NFC_FPC.csv`](nfc_fpc/CPL_JLCSMT_NFC_FPC.csv) |

---

## ⚠️ 选型关键提醒

1. **四色电泳高压电路**：3.98" BWRY 墨水屏需要约 `+22V / -20V` 驱动电压，本仓库 `SlimBadge-C6` 主板已内置完整升压电感（`L1 68uH`）与高压电容网络；如使用 v1 分体式开发板方案，请务必配合对应高压转接板使用（详见 [`3d_models/v1_legacy/BOM_v1.md`](3d_models/v1_legacy/BOM_v1.md)）。
2. **光照度传感器 (`OPT3001`) 与 RGB (`LED1`)**：V2.8 前盖仅在 `LED1` 与后盖三颗状态灯处安装透明 PETG 导光柱；`OPT3001` 光照开孔为纯下沉广角斜坡窗口，**切勿加装导光柱遮挡芯片受光面**。
