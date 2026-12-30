# `pcb_398`（原 `pcb_pro_v2`, Rev 2.3）— 3.98" 主体 PCB（`CW2217BAAD` + `U4` 散热过孔 + `J_EXT`）

基于 [`../old/pcb_pro/`](../old/pcb_pro/) 迭代优化的当前唯一主线主板（旧 `pcb_pro/`、`pcb_lite/`、`pcb_std/`、`panel_pro_2up/` 已全部归档至 [`../old/`](../old/README.md)）：

- **`U7 (CHT40MEMS, C54305346)` 封装与走线修复（2026-12-30 / 12-31 刷新渲染）**：对照官方 PDF 图 7/8，将 4 颗焊盘由 `X=±0.45 mm` 外移至 **`X=±0.70, Y=±0.40 mm`**（`0.50×0.30 mm`，无中心 `EP` 铜焊盘，与芯片底部 `0.40×1.00 mm` `EP` 留出 `K=0.250 mm` 间隙），并清除芯片下方 `B.Cu` 全部穿行铜线（`0` 条），已刷新全套 6 张裸板/贴片渲染。
- **结构与器件修订（2026-12-31）**：
  - **`J2` 防碰撞旋转**：`J2`（`GT-A1002WRS-102SBT01`）由 `(4.50, 7.00) rot=0°`（插口朝下顶撞 `R_SNS`）调整至 **`(3.85, 6.80) rot=270°`**（正面俯视朝左 / 背面视角朝右；`rot=90°` 会正顶右侧 `M1` `Ø7 mm` 马达圆圈 `X=7.3`），重新连通 `BAT_FUSED` / `BAT_NEG` / `GND` 并避开背面 `TP1`。
  - **`LED1` 换回 `SK6805-EC15`（`C2890035`）**：规避 `WS2812B-1313-V6` 缺货；保持 4 焊盘中心坐标不变（`1=DIN, 2=VDD, 3=DOUT, 4=GND`，尺寸 `0.44×0.44 mm` 以保留 `≥0.10 mm` 现有铜皮/过孔净距），同步更新 `B.SilkS` 1 脚三角、`BOM/CPL/iBOM` 及 3D 模型（注：`SK6805-EC15` 规格书 `VDD` 为 `3.5–5.5 V`，略高于 `VCC_3V3=3.3 V`，打样后请实测点亮稳定性）。
  - **`J_NFC1` 确认无多余凹槽**：底部 `Edge.Cuts` 为完整连续 `Y=16.0 mm` 直线。

- **新增库仑计（100% 正面 `F.Cu`，完全避开 `M1` `Ø7 mm` 震动马达圆圈）**：
  - `U3`：`CW2217BAAD`（`C5203993`, `DFN-12 2.5×4.0mm`, I²C `0x64`, **EP Pad 13 悬空 NC**）— `(24.50, 14.05)`
  - `R_SNS`：`10 mΩ ±1% 0805`（`C51934131`）— `(4.95, 11.10)`（紧邻 `J2.2`）
  - `R_FG1 / R_FG2`：`100 Ω 0402`（`C25076`）×2 — `(4.50, 12.80)` / `(4.50, 13.90)`
  - `C_FG`：`1 µF 0402`（`C5137499`）— `(4.50, 15.00)`
  - `TH_FG`：`10 kΩ B3435 0402 NTC`（`C209959`）— `(16.95, 14.95)`
  - `R_FG_ALRT`：`10 kΩ 0402`（`C25744`）— `(20.10, 14.95)` `rot=180°`
  - `J2.2`（`BAT-`）已从 `GND` 剥离为独立 `BAT_NEG` 网络；`FG_ALRT` 接入 `AW9523BTQR` **`U11.13 (P0_7)`**。
- **本轮深审优化**：
  - **`U4 (SY6970)` `EP (Pad 25)` 散热地过孔**：在 `(37.30, 8.90)`、`(38.50, 9.70)`、`(38.50, 10.70)`、`(37.70, 10.50)` 新增 4 颗 `0.50/0.30 mm` `GND` 热过孔直通内层地平面（避开 `B.Cu` `I2C_SDA`/`CHG_INT` 与 `PWR_Plane` `BAT_RAW`/`REGN_CHG`）。
  - `R2, R3`（I²C 上拉）由 `4.7 kΩ` 升级至 **`2.2 kΩ`（`0402WGF2201TCE`, `C25879`）**。
  - 新增 `D_VBUS`（`PESD5V0S1BL,315`, `DFN1006`, `C84374`, `F.Cu (20.50, 6.00)` `rot=90°`）于 `J1` 旁提供 `5V VBUS` 双向 ESD 防护。
  - 新增背面 `B.Cu` 齐平 4P `1.27 mm` 裸焊盘扩展口 **`J_EXT`**（`(53.50, 10.75)`，`1=EXT_5V, 2=GND, 3=I2C_SDA, 4=I2C_SCL`，丝印 `5V G D C`，无锡膏、不进 BOM/CPL、不改外壳；右侧 `U6–U9` 背面丝印列整体右移 `3.5 mm` 并在底部分隔线留窗避让）；`J1` `CC1/CC2` 保持标准 `5.1 kΩ Rd`、`SBU` 悬空。
  - **PPTC 与 OTG 保护**：
    - `F_BAT`（`SL0805200`, `2.0A/4.0A 6V 0805`, `C70158`, `F.Cu (4.15, 2.45)`）：串于 `J2.1 (BAT_FUSED)` 与 `BAT_RAW` 之间（`4–45 mΩ`）。
    - `F_EXT`（`0603L050/6AR`, `0.5A 6V 0603`, `C7472536`, `F.Cu (67.00, 12.50)`）：串于 `VBUS` 与 `J_EXT.1 (EXT_5V)` 之间，隔离外接 OTG 模块短路。
    - `D_EXT_SDA` / `D_EXT_SCL`（`PESD5V0S1BL,315`, `DFN1006`, 复用 `C84374`，`F.Cu (41.60, 14.90)` / `(41.90, 14.00)`）：`J_EXT` I²C 线双向 ESD 防护。
  - **投板前关键缺陷修复**：
    - **`SY6970` `Pin 8 (OTG)` 改接可控使能 `OTG_EN`**：从 `GND` 断开，连至 `U11.16 (P1_6)` 并新增下拉电阻 `R_OTG_PD`（`100 kΩ 0402`, `C25741`, `F.Cu (42.60, 1.42) rot=90°`）至 `GND`（使能需同时拉高 `OTG_EN` 与置位 `REG03[5]=1`）。
    - **补齐 `CW2217` `VDD` 去耦电容 `C_FG_VDD`**：`1 µF 0402`（`C5137499`, `F.Cu (30.60, 13.80) rot=90°`），接 `CW_VDD (U3.3, R_FG1.2)` ↔ `BAT_NEG`。
    - **`R13` 限流阻值修正**：由 `1 kΩ (C2906864)` 改为 **`330 Ω`（`0402WGF3300TCE`, `C25104`, `F.Cu (35.60, 13.40)`）**，将硬件输入限流上限由 `~355 mA` 提升至 `~1.07 A`。
  - **量产 DFM 与载流加固（复审轮）**：
    - **焊盘内过孔清减**：有锡膏 SMD 焊盘内 `0.30 mm` 过孔由 **16 处降至 9 处**（已消灭 `J_EPD1.10`, `D_VBUS.1`, `F_EXT.2`, `U4.8`, `C_FG.1`, `R_FG1.1`, `R_VEN2.2`；剩余 9 处 `C25.1`, `F_EXT.1`, `C_FG_VDD.1`, `Q_STAT_INV.1`, `U11.6/8/15`, `R_FG_ALRT.1`, `U4.13` 位于 `U11/CW2217/SY6970` 极密核心区，回流焊建议重点目检）。
    - **散热地过孔与残线清理**：`U11.25`（`AW9523B` `EP`）增至 `2` 颗 `GND` 过孔；删除 `11` 段 `<0.005 mm` 零长度残线。
    - **电源主干分段加宽（总计 `+140.30 mm`）**：`EXT_5V`（`F_EXT.2→J_EXT.1`）`247.3 → 82.0 mΩ`（**-67%**）、`VBUS`（`J1.A4→F_EXT.1`）`551.1 → 282.0 mΩ`（**-49%**）、`BAT_RAW`（`F_BAT.2→U4.13`）`494.4 → 378.9 mΩ`（**-23%**）、`BAT_FUSED` `9.7 → 3.2 mΩ`、`BAT_NEG` `24.5 → 14.1 mΩ`。
- **生产与导入交付**：
  - DRC：`kicad-cli pcb drc --severity-error` **`errors=0, unconnected=0`**（见 [`drc_pro_v2.json`](drc_pro_v2.json)）。
  - BOM / CPL：[`BOM_SZLCSC_SlimBadge_C6_pro_v2.csv`](BOM_SZLCSC_SlimBadge_C6_pro_v2.csv) · [`BOM_JLCSMT_SlimBadge_C6_pro_v2.csv`](BOM_JLCSMT_SlimBadge_C6_pro_v2.csv)（**56 行 / 134 颗**，含 `LED1=SK6805-EC15 / C2890035`；`BOM - PCB = []`）· [`CPL_JLCSMT_SlimBadge_C6_pro_v2.csv`](CPL_JLCSMT_SlimBadge_C6_pro_v2.csv)（**133 颗**贴片，排除 `M1`/`J_EPD1`/`J_EXT`/`TH1`/`TP*`）· [`epd_c6_slimbadge_pro_v2_ibom.html`](epd_c6_slimbadge_pro_v2_ibom.html)。
  - Gerber / KiCad 3 文件包：[`Gerber_PCB_pro_v2.zip`](Gerber_PCB_pro_v2.zip)（25 文件）· [`epd_c6_slimbadge_pro_v2.zip`](epd_c6_slimbadge_pro_v2.zip)。
  - EasyEDA Pro 导入包（⚠️ 2026-12-30 前历史快照，未含本轮 12-31 `J2`/`SK6805` 修订）：[`../eda_pro/epd_c6_slimbadge_pro_v2_EasyEDA_Pro_Import.zip`](../eda_pro/epd_c6_slimbadge_pro_v2_EasyEDA_Pro_Import.zip)（历史 2 拼板未同步 `CHT40MEMS` 修复，见 [`../old/panel_pro_2up/`](../old/panel_pro_2up/)）。
  - 渲染图（`3168×2166` 高清大图 + 无元件裸板，含 `CHT40MEMS` 修复与本轮更新）：[`renders/pro_v2_top.png`](renders/pro_v2_top.png)、[`renders/pro_v2_bottom.png`](renders/pro_v2_bottom.png)、[`renders/pro_v2_iso.png`](renders/pro_v2_iso.png)、[`renders/pro_v2_bare_top.png`](renders/pro_v2_bare_top.png)、[`renders/pro_v2_bare_bottom.png`](renders/pro_v2_bare_bottom.png)、[`renders/pro_v2_bare_iso.png`](renders/pro_v2_bare_iso.png)。

## 正式投板前说明

1. 原理图（`.kicad_sch`）与固件未在本轮同步，导入包仅包含已验证零错误的 PCB 与 BOM/CPL；`.epro2` 由用户在 EasyEDA Pro 导入后自行保存。
2. 全部新增器件均在正面 `F.Cu` 且低于 `J1/J2/J_TF1`，背面 `J_EXT` 为齐平裸焊盘，现有 V3.2 外壳无需改动。
3. `J1` `CC1/CC2` 仍为标准 `5.1 kΩ Rd`、`SBU` 与 `SY6970` `D+/D-` / `QON#` 悬空：支持 `J_EXT` 与无源 `C-to-A / A-to-C` OTG，不支持 `C-to-C` 直连手机/平板反向协商（DRP）。
4. **`BAT_RAW` 仍受 `PWR_Plane` 局部 `0.10 mm` 段制约（`378.9 mΩ`）**：建议固件将 `SY6970` 快充电流限制在 **`≤500–600 mA`**（亦匹配 `300–600 mAh` 超薄电芯），降低压降与温升；`C17` 距 `U4.1` 偏远（`13.8 mm`），首版请实测快充与 OTG 纹波。
5. **剩余 9 处极密区焊盘内过孔**（`C25.1`, `F_EXT.1`, `C_FG_VDD.1`, `Q_STAT_INV.1 [d=0.07]`, `U11.6`, `U11.8 [d=0.13]`, `U11.15`, `R_FG_ALRT.1`, `U4.13`）位于非 POFV 4 层板开窗焊盘内；量产高良率优先可在 SMT 后重点检查虚焊/立碑，或后续小改版升至 `0.20 mm` 钻孔 / 局部拉松布局。
6. `CW2217BAAD`（`U3.13` `EP`）保持悬空 NC（避免误接 `GND` 短接 `R_SNS` `10 mΩ`）；`U12.9` 为 100% 满开钢网，回流焊后留意芯片共面性。
