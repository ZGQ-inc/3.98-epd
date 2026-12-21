# 3.98" BWRY 电子墨水屏随身伴侣 · 硬件物料清单 (BOM)

> **当前主线版本**: **SlimBadge-C6 Rev 2.2 (`pcb_pro` / `pcb_lite` + V3.2 倒角 MagSafe 超薄三明治外壳 · 已移除 `Std` 档位)**<br>
> **历史 v1 参考**: 分体式 ESP32-C3 SuperMini + TP4056 + 45° 转接板方案已归档至 [`3d_models/v1_legacy/BOM_v1.md`](3d_models/v1_legacy/BOM_v1.md)<br>
> 💰 **成本参考**：顶配 (`Pro`) 单套参考价格与 Rev 2.2 新增物料说明详见 [`PRICE_REFERENCE.md`](PRICE_REFERENCE.md)。<br>
> ✅ **同步状态**：KiCad PCB/SCH、Gerber、EasyEDA Pro KiCad-8 导入包（[`eda_pro/`](eda_pro/)）、NFC FPC 及 V3.2 外壳（9 个 STL / MultiPart 3MF）已全部重编并验证通过（Pro / Lite / NFC FPC 均为 **DRC Violations=0 / Unconnected=0 / Parity=0 / ERC Errors=0**）。

---

## 🖥️ 核心模块与结构件清单

| 类别 | 物料名称 | 推荐规格型号 | 数量 | 说明 |
| :--- | :--- | :--- | :---: | :--- |
| **墨水屏面板** | 3.98" 四色 BWRY 电子纸 | **`SE0398NZ07-FNG-A0` / `A1`** (`768×552`, `SSD1683`, 24P 0.8mm 裸铜排线) | 1 片 | 直焊主板 `J_EPD1` (`0.8mm 24P` 裸铜焊盘，无需额外 FPC 座)，正面带 `0.7mm` 玻璃视窗保护 |
| **主控 PCB** | SlimBadge-C6 4 层主板 | **Pro / Lite** 二选一（`99.0 × 62.0 × 0.8 mm` ENIG / 无铅 OSP） | 1 块 | Rev 2.2 集成 `ESP32-C6`、高压升压、板上卧贴 `C393939` Type-C、`AW9523B`、现货 `MSK12C02` 开关与双侧按开关 |
| **NFC 软板** | **通用 `nfc_fpc_universal` v3** *(推荐)* / 3.98 专用 *(非必要)* | **首选 [`nfc_fpc_universal/`](nfc_fpc_universal/README.md)**（`29.6×19.5 mm`, `2×4T`, 12 拼约 ¥4/颗，可藏入 MagSafe 内环）；专用 `nfc_antenna_fpc`（`62.0×38.0 mm`, 单面 `5T`, **可选大面积增强版**） | 1 块 | 仅 Pro 版需要，接入主板 `J_NFC1` 配合 `NT3H2111`；背贴 `0.10mm` 铁氧体抗金属吸波片（领 5 片免费体验券时也可选专用版） |
| **电池** | 3.7V 聚合物锂电池 | 带保护板超薄电芯（适配 V3.2 中框电池仓，带 `SH1.0 2P` 插头） | 1 块 | 请勿超过 `3.2~3.5 mm` 厚度，确保合盖与内凹 MagSafe 槽无挤压 |
| **视窗玻璃** | 超薄钢化保护玻璃 | **`85.0 × 63.0 × 0.7 mm`**（四角 `R4.5`） | 1 片 | 嵌入 [`hardware/stl/case_front_0.7glass.stl`](stl/case_front_0.7glass.stl) 正面凹槽 |
| **紧固件** | 热熔铜螺母 & 机械螺丝 | **M2** 滚花铜螺母（×8：前盖 4 + 中框 4） + **M2** 沉头螺丝 ×4 | 1 套 | 四角 `X = ±47.00, Y = ±34.25 mm` 锁紧（整机 `103.0 × 74.0 × 7.00 mm`） |
| **磁吸组件** | MagSafe 磁吸环 + 定位条 *(可选)* / N52 圆形强磁 | **MagSafe `45×53×0.5mm` 圆环 + `16×6×0.5mm` 定位条**；**Ø6.0 × 0.8~1.0 mm** N52 ×4 | 1 套 / 4 颗 | V3.2 后盖内侧已建深 `0.55mm` MagSafe + 定位槽（外留 `0.45mm` 壁厚，顶边距 `2.40mm` 避让手机摄像头）；N52 圆形磁铁已外移避开环区 |
| **导光柱** | 透明 PETG 卡扣导光件 | [`light_pipe_front_led1.stl`](stl/light_pipe_front_led1.stl) + [`light_pipe_rear_leds.stl`](stl/light_pipe_rear_leds.stl) | 各 1 个 | **须使用透明 PETG 打印**；后盖升级为 **4 柱水平一体式**导光条，对应 C 口旁 `LED2~LED5`（红/绿/白/蓝） |
| **3D 打印外壳** | 前框 / 中框 / 后盖 / 键帽 / 挂绳销 | 见 [`hardware/stl/`](stl/) **共 9 个**水密即打 STL | 1 套 | 含 `button_cap_sw2.stl`、`button_cap_sw3.stl`、`switch_cap_slim.stl`、`lanyard_pin.stl`（右侧隐藏沙漏销） |

---

## 🧩 两个 PCB 版本器件差异与贴片 BOM 索引

详细单颗阻容、LCSC 编号及贴片坐标请以各版本目录下的嘉立创 SMT CSV 为准（对应 EasyEDA Pro 导入包见 [`eda_pro/`](eda_pro/)）：

| 版本 | 核心方案差异 | 完整 SMT BOM (JLCSMT / SZLCSC) | 贴片坐标 (CPL) |
| :--- | :--- | :--- | :--- |
| **Pro 纯国产旗舰版** [`pcb_pro/`](pcb_pro/README.md) · **49 行 / 120 颗（CPL 119）** | 保留 **`ESP32-C6-MINI-1-H8`** (`8MB / -40~105℃`, `C42403058`)，统一 **`J1 C393939`** 板上卧贴、`SW1 MSK12C02` (`C431540`)、双侧按 `SW2/SW3` (`TSC4A`, `C2906284`)、复位键 `SW4` (`GT-TC024S-H0060-L1`, `C963197`)、`SY6970QCC` (`0x6A`, `C5357542`, `R13=1kΩ`, `C18/19/24=10µF 25V`)、`AW9523BTQR` (`0x5B`, `C148077`)、`BZ1 MLT-5020` 蜂鸣器 (`C94598`)、`M1 LCM0720A3134F` 震动马达焊盘 (`C2895081`, 手焊/不进 CPL)、四色辅助灯 `LED2~5`（含蓝灯 `NCD0603B1` `C84266`）、`BAV70` 常供 `VDD_RTC` (`C68978`)、`JBL-102316832` Push-Push TF (`C53190331`, `R5=100kΩ` 防漏电)、`U10 NT3H2111W0FHKH` NFC (`0x55`, `C710403`, 无需 `C_NFC`)、`GD25Q128ESIGR` Flash (`C2928891`)、`BM8563EHA` RTC (`0x51`, `C21390375`) + `3K32.768XQ` (`C19723454`)、`QMI8658A` (`0x6B`, `Bosch_LGA-14_3x2.5mm_P0.5mm`, `C3021082`)、`CHT40MEMS` (`0x44`, `C54305346`)、`LTR-303ALS-01` (`0x29`, `C364577`)、`UMW USBLC6/AO3400A/AO3401A`、`TH1` DNP 预留焊盘与背面 `TP1~TP8` | [`BOM_JLCSMT_SlimBadge_C6_pro.csv`](pcb_pro/BOM_JLCSMT_SlimBadge_C6_pro.csv) · [`BOM_SZLCSC_SlimBadge_C6_pro.csv`](pcb_pro/BOM_SZLCSC_SlimBadge_C6_pro.csv) | [`CPL_JLCSMT_SlimBadge_C6_pro.csv`](pcb_pro/CPL_JLCSMT_SlimBadge_C6_pro.csv) |
| **Pro v2（Rev 2.3，当前主线）** [`pcb_pro_v2/`](pcb_pro_v2/README.md) · **57 行 / 134 颗（CPL 133）** | 在 `pcb_pro` 基础上于正面 `F.Cu`（避开 `M1`）新增 **`CW2217BAAD`** (`U3`, `0x64`, `C5203993`) + `R_SNS 10mΩ` (`C51934131`) + `R_FG1/2 100Ω` (`C25076`) + `C_FG/C_FG_VDD 1µF` (`C5137499`×2) + `TH_FG 10k NTC` (`C209959`) + `R_FG_ALRT 10k` (`C25744`)；并完成 `U4.8 (OTG_EN)` 接 `U11.16 (P1_6)` + `R_OTG_PD 100kΩ` (`C25741`)、`R13 → 330Ω` (`C25104`)、`U4` `EP` 4 颗散热地过孔、`R2/R3 2.2kΩ` (`C25879`)、`F_BAT` (`SL0805200`, `C70158`)、`F_EXT` (`0603L050/6AR`, `C7472536`)、`D_VBUS/D_EXT_SDA/D_EXT_SCL` (`PESD5V0S1BL`, `C84374`×3)、背面齐平 4P `J_EXT` 及加宽 `BAT_NEG`/电源走线（**DRC `0/0/0`**） | [`BOM_JLCSMT_SlimBadge_C6_pro_v2.csv`](pcb_pro_v2/BOM_JLCSMT_SlimBadge_C6_pro_v2.csv) · [`BOM_SZLCSC_SlimBadge_C6_pro_v2.csv`](pcb_pro_v2/BOM_SZLCSC_SlimBadge_C6_pro_v2.csv) | [`CPL_JLCSMT_SlimBadge_C6_pro_v2.csv`](pcb_pro_v2/CPL_JLCSMT_SlimBadge_C6_pro_v2.csv) |
| **Lite 精简版** [`pcb_lite/`](pcb_lite/README.md) · **36 行 / 83 颗** | 采用 **`ESP32-C6-MINI-1-H4`** (`4MB / -40~105℃`, `C6553337`)，保留 `SY6970QCC` 快充、`AW9523BTQR`、`C393939` Type-C、`MSK12C02`、`SW2/SW3/SW4`、高压升压、`LED1~LED5` 指示灯组、`R5=100kΩ` 与 `TP1~TP8`；裁剪 IMU (`QMI8658A`)、温湿度 (`CHT40MEMS`)、光照 (`LTR-303ALS-01`)、RTC (`BM8563EHA`/`BAV70`)、NFC (`NT3H2111` / `J_NFC1`)、TF 卡座 (`J_TF1`)、Flash (`U12`)、蜂鸣器 (`BZ1`) 与马达 (`M1`) | [`BOM_JLCSMT_SlimBadge_C6_lite.csv`](pcb_lite/BOM_JLCSMT_SlimBadge_C6_lite.csv) · [`BOM_SZLCSC_SlimBadge_C6_lite.csv`](pcb_lite/BOM_SZLCSC_SlimBadge_C6_lite.csv) | [`CPL_JLCSMT_SlimBadge_C6_lite.csv`](pcb_lite/CPL_JLCSMT_SlimBadge_C6_lite.csv) |
| **NFC FPC（非必要/可选增强）** [`nfc_fpc/`](nfc_fpc/README.md) | 仅作领 5 片免费体验券或大面积射频保底（默认请用 [`nfc_fpc_universal/`](nfc_fpc_universal/README.md) v3）；2 层无源单线圈（`5T 56×32mm`, **0 SMT 贴片**） | [`BOM_JLCSMT_NFC_FPC.csv`](nfc_fpc/BOM_JLCSMT_NFC_FPC.csv) *(空)* | [`CPL_JLCSMT_NFC_FPC.csv`](nfc_fpc/CPL_JLCSMT_NFC_FPC.csv) *(空)* |

---

## ⚠️ 选型关键提醒

1. **四色电泳高压电路与直焊排线**：3.98" BWRY 墨水屏需要约 `+22V / -20V` 驱动电压，本仓库 `SlimBadge-C6` 主板已内置完整升压电感（`L1 68uH`）与高压电容网络，`J_EPD1` 采用板边 `0.8mm 24P` 裸铜焊盘直接对位回流焊屏幕排线，不占用 BOM 贴片连接器。
2. **光照度传感器 (`LTR-303ALS-01`) 与导光柱**：V3.2 前盖仅在 `LED1 (WS2812B-1313-V6)` 与后盖 C 口旁 `LED2~LED5` 安装透明 PETG 导光柱；`LTR-303ALS-01`（I2C `0x29`, DFN-6 `2×2mm`, `C364577`）开孔为下沉广角斜坡窗口，**切勿加装导光柱遮挡芯片受光面**。
3. **可选外设与立创 BOM 配单提示**：
   - 全系列 `BOM_SZLCSC_*.csv` 采用 **UTF-8 with BOM (`utf-8-sig`)** 编码并对齐立创商城在售型号，直接导入 [`bom.szlcsc.com`](https://bom.szlcsc.com/bom.html) 即可零报错匹配；
   - **可选 `TH1` (NTC 焊盘)**：默认 `R_TS_PU=10kΩ` + `R14=10kΩ` 提供 `50.0% VREGN` 正常 JEITA 窗口，**`TH1` 必须保持 DNP**（若直接并焊 `10k` NTC 会跌至 `33.3%` 误报过温；启用 NTC 时须同时更换 `R_TS_PU=5.1kΩ` 与 `R14=30kΩ`）；
   - **`C22` 自举电容与 `R5` 防漏电**：`C22` 复用 `0.1µF (C1525)`（较 `SY6970` 典型 `47nF` 兼容）；`R5` 已改为 `100kΩ (C25741)` 以减小 `Q_SD` 关断时 TF 卡 `DAT0` 寄生漏电；
   - **可选 `M1` 币型震动马达** (`LCM0720A3134F`, `C2895081`)：为两脚飞线焊盘 (`Coin_Motor_2Pad`)，手工焊或不需要震动功能时可留空不贴；
   - `R12 (2.2Ω 0603)` 统一使用富捷 `FRC0603F2R20TS` (`C2907006`)；`U12`（兆易创新 `GD25Q128ESIGR` `C2928891`）手焊测试亦可选经济型管装 `ZD25Q128CSIGT` (`C19626875`)。
