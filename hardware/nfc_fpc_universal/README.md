# 全版本通用 NFC 天线 FPC **v2**（圆角宽距 · 单片 & 12 拼版 · `3.98epd` / `2.13epd` 共用）

本目录提供一套同时兼容 **`3.98epd SlimBadge C6`** 与 **`2.13epd Open E-Badge`** 的 **13.56 MHz 纯无源双层通用 NFC 天线软板（v2 圆角宽距优化版）**，支持 **`3 × 4 = 12` 拼版**（整版 **`98.8 × 98.8 mm < 100×100 mm`**），按 5 片计共 60 颗（按 ¥240 估算仅 **¥4/颗**）。

| 12 拼版分层真值图 (`98.8 × 98.8 mm`) | 单片分层真值图 (`29.6 × 19.5 mm`) |
| :---: | :---: |
| <img src="renders/nfc_universal_panel_12up_layers.png" width="420" alt="通用 NFC v2 12 拼版分层图"> | <img src="renders/nfc_universal_layers.png" width="420" alt="通用 NFC v2 单片分层图"> |

## 1. v2 关键优化
- **加宽线距防桥连**：从 `0.45 / 0.30 mm` 调整为 **`0.35 mm` 线宽 / `0.40 mm` 线距**（节距 `0.75 mm`，间隙加宽 33%），蚀刻更稳、视觉更通透。
- **全同心 `R` 圆角防折断**：`F.Cu` 与 `B.Cu` **全部 4 匝所有转角**均为同心光滑圆角（外匝 **`R = 2.50 mm`** 递减至内匝 **`R ≥ 0.75 mm`**），彻底消除 FPC 软板 90° 尖角弯折应力裂纹。
- **红蓝换匝桥大幅错开**：`F.Cu`（红）与 `B.Cu`（蓝）换匝斜桥分别布置于 `tx_c + 1.45..2.20` 与 `tx_c + 5.60..6.35`（水平拉开 **`3.4 mm`**），正反叠看也不再拥挤。

## 2. 通用性与物理参数
- **双面感应 + 翻面通配**：裸线圈磁场前后对称，正反均可感应；两主板 `J_NFC1` / `J4` 同为 **`F0504-H-04-10G-R` (`C510961`, 0.5mm 4P 双面接触)**，`AC0 (1-2) / AC1 (3-4)` 无极性，整片翻面即通配 `3.98` 与 `2.13`；贴金属/电池/MagSafe 侧时**仅单面贴 `0.10 mm` 13.56MHz 烧结铁氧体吸波片**（优选 `80µ` 或强磁旁 `120µ`）。
- **核心估算（`NT3H2111` `50pF + ~4pF`）**：`2×4T`（`29.60 × 19.50 mm` 对角线 `35.4 mm < 44.6 mm` 可藏进 `3.98` MagSafe 内环），**`L ≈ 2.57 µH`、`f0 ≈ 13.50 MHz`**（回板贴吸波片后建议用 VNA 复测微调）。
- **KiCad 10 DRC（`--severity-all`）**：单片与 12 拼版均 **`errors=0 / viols=0 / unconn=0`**。

## 3. 嘉立创 FPC 下单参数
| 参数 | 推荐选项 |
| :--- | :--- |
| **生产包** | [`Gerber_NFC_Universal_12up_Panel.zip`](Gerber_NFC_Universal_12up_Panel.zip)（推荐） / [`Gerber_NFC_Universal_1pc.zip`](Gerber_NFC_Universal_1pc.zip) / [`nfc_antenna_universal_12up_panel_EasyEDA_Pro_Import.zip`](nfc_antenna_universal_12up_panel_EasyEDA_Pro_Import.zip) |
| **规格** | **FPC 软板 · 2 层 · Polyimide `0.12 mm` · `1/3 oz` · 黄膜 · 沉金 ENIG · 无需 SMT** |
| **补强（关键）** | **底层 `PI` 补强 `0.20 mm` · 金手指总厚选 `0.3 mm`**（与 `F.Cu` 金手指**异面**；EDA 导入后手动设为底层 `PI 0.20mm`，弹“覆盖板框/去挖空”时选**继续导出**） |
| **分板** | 无 V-CUT，保留 **`0.80 mm` 无铜 PI 断裂桥**，到货剪断即分 |
