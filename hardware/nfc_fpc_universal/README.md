# 全版本通用 NFC 天线 FPC **v3**（零交叉圆角宽距 · 单片 & 12 拼版 · `3.98epd` / `2.13epd` 共用）

本目录提供一套同时兼容 **`3.98epd SlimBadge C6`** 与 **`2.13epd Open E-Badge`** 的 **13.56 MHz 纯无源双层通用 NFC 天线软板（v3 零交叉修正版）**，支持 **`3 × 4 = 12` 拼版**（整版 **`98.8 × 98.8 mm < 100×100 mm`**），按 5 片计共 60 颗（按 ¥240 估算仅 **¥4/颗**）。

| 12 拼版分层真值图 (`98.8 × 98.8 mm`) | 单片分层真值图 (`29.6 × 19.5 mm`) |
| :---: | :---: |
| <img src="renders/nfc_universal_panel_12up_layers.png" width="420" alt="通用 NFC v3 12 拼版分层图"> | <img src="renders/nfc_universal_layers.png" width="420" alt="通用 NFC v3 单片分层图"> |

<p align="center"><img src="renders/nfc_universal_crossover_zoom.png" width="840" alt="通用 NFC v3 底部换匝区红蓝分层放大图（零交叉验证）"></p>

## 1. v3 关键修复（关于 v2 反面搭线问题的说明）
- **明确说明**：v2 中 `B.Cu`（以及 `F.Cu`）末匝水平线搭在一起是**非有意为之的拓扑 Bug**——由于所有匝线同属 `NFC_LOOP` 网络，KiCad DRC **不会**将同网络自短路报错。
- **v3 彻底修复**：改为“**内窗无铜区引回 + 单调顺时针阶梯**”拓扑：
  - `F.Cu`（红，`t = 0 → 3` 外到内）：从左引线顺时针单调右移阶梯至 `via_in`，与 `via_out` 净距充足。
  - `B.Cu`（蓝，`t = 3 → 0` 内到外，同为顺时针绕向叠加磁通）：从内窗 `via_in` 水平横跨完全无铜的中心空白区回到第 3 匝左侧起点，再顺时针单调右移阶梯至 `via_out`。
- **`shapely` 几何与单链证明**：
  - `B.Cu`：**`comps=1`、`deg_hist={1:2, 2:120}`、`crossings=0`、过孔最小铜边距 `0.325 mm`**。
  - `F.Cu`：过孔最小铜边距 `0.325 mm`，仅金手指并焊处存在 2 处有意的 `AC0/AC1` T 节点。
  - **线宽/线距**：保持 **`0.35 mm` / `0.40 mm`**（节距 `0.75 mm`），全匝同心圆角 **`R = 2.50 → 0.75 mm`**。
  - *(附注：审计同步复核了仓内既有 `2.13` 独立 `nfc_antenna_213`——其 `crossings=0` 无短路，`B.Cu` 间隙充足 `0.418 mm`，但 `F.Cu` 尾部折角处铜边距较紧仅约 `0.048 mm`，日常打样优先推荐通用版 v3。)*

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
