# 全版本通用 NFC 天线 FPC（单片 & 12 拼版 · `3.98epd` / `2.13epd` 共用）

本目录提供一套同时兼容 **`3.98epd SlimBadge C6`** 与 **`2.13epd Open E-Badge`** 的 **13.56 MHz 纯无源双层通用 NFC 天线软板**，支持 **`3 × 4 = 12` 拼版**（整版 **`98.8 × 98.8 mm < 100×100 mm`**），按 5 片计约 60 颗天线（按 ¥240 估算仅 **¥4/颗**）。

| 12 拼版分层真值图 (`98.8 × 98.8 mm`) | 单片分层真值图 (`29.6 × 19.5 mm`) |
| :---: | :---: |
| <img src="renders/nfc_universal_panel_12up_layers.png" width="420" alt="通用 NFC 12 拼版分层图"> | <img src="renders/nfc_universal_layers.png" width="420" alt="通用 NFC 单片分层图"> |

## 1. 关键物理问题：单独拿出来正反都能感应吗？
- **可以！** 裸 LC 线圈在空间产生前后对称的 13.56 MHz 交变磁场，**正反两面感应能力完全一致**。
- **装机时请注意单面隔磁**：贴近墨水屏金属背板、锂电池或 MagSafe 磁环时，**必须仅在朝向金属/电池那一面**贴 **`0.10 mm` 13.56MHz 烧结铁氧体吸波片**（优选 `80µ` 或强磁旁 `120µ`，切勿误买无线充纳米晶），既屏蔽金属涡流又增强向外辐射。
- **无极性翻面通配**：两块主板的 NFC 翻盖座（`3.98` `J_NFC1` / `2.13` `J4`）同为 **`XFCN F0504-H-04-10G-R` (`C510961`, 0.5mm 4P 双面接触)**；`Pin 1-2 = AC0`、`Pin 3-4 = AC1` 属交流谐振无极性，整片翻面插入仅对调 `AC0↔AC1`，**电气完全等价**。

## 2. 核心参数与验证结果
- **单片外形**：主体 **`29.60 × 19.50 mm`**（对角线 **`35.4 mm < 44.6 mm`**，在 `3.98` 上可完整藏进 MagSafe 圆环内避开磁铁！）+ **`5.80 mm`** 错位排线尾（`R0.80mm` 防撕裂凹圆角）。
- **线圈参数**：`F.Cu` 顺时针 4 匝 + `B.Cu` 同向串联 4 匝（**`2×4T` 共 8 匝**），线宽 `0.45 mm` / 线距 `0.30 mm`（节距 `0.75 mm`），`1/3 oz` 铜厚。
- **谐振估算（配合 `NT3H2111W0FHKH` 内置 `Ci=50pF` + ~`4pF` 寄生）**：`L ≈ 2.57 µH`、`f0 ≈ 13.52 MHz`、`R_dc ≈ 2.0 Ω`、`Q ≈ 108`（回板贴铁氧体后建议用 VNA 复测微调）。
- **12 拼版结构**：`3 列 × 4 行` 头尾互锁排版（错位排线尾互错 `4.70 mm` 净距），外框 **`98.8 × 98.8 mm`**；单元之间采用 **`0.80 mm` 无铜 PI 断裂桥**（FPC **不支持 V-CUT**，剪断时用斜口钳/美工刀轻切即可，不伤铜线）。
- **KiCad 10 DRC（`--severity-all`）**：
  - 单片 `nfc_antenna_universal.kicad_pcb`：**`errors=0 / viols=0 / unconn=0`**
  - 12 拼版 `nfc_antenna_universal_12up_panel.kicad_pcb`：**`errors=0 / viols=0 / unconn=0`**

## 3. 嘉立创 FPC 下单参数与补强提示
| 参数 | 推荐选项 | 说明 |
| :--- | :--- | :--- |
| **生产包** | [`Gerber_NFC_Universal_12up_Panel.zip`](Gerber_NFC_Universal_12up_Panel.zip)（省钱首选）或 [`Gerber_NFC_Universal_1pc.zip`](Gerber_NFC_Universal_1pc.zip) | 另有 KiCad-8 兼容导入包 [`nfc_antenna_universal_12up_panel_EasyEDA_Pro_Import.zip`](nfc_antenna_universal_12up_panel_EasyEDA_Pro_Import.zip) |
| **层数 / 基材 / 铜厚** | **FPC 软板 · 2 层 · Polyimide `0.12 mm` · `1/3 oz`** | 黄膜白字、沉金 ENIG、**无需 SMT 贴片** |
| **补强（关键）** | **底层 `PI` 补强 `0.20 mm` · 金手指总厚选 `0.3 mm`** | 必须与 `F.Cu` 金手指**异面**；若走 EDA 导入包，须手动将 `User.1` 12 块矩形用【放置 → FPC补强板】设为底层 `PI 0.20mm`（边缘齐平弹“去挖空”时选**继续导出**） |
| **分板方式** | **自拼无铜 PI 桥连（无 V-CUT）** | 备注：按 Gerber 内部 `Edge.Cuts` 激光切槽保留 `0.80mm` 断裂桥 |

> **预览说明**：KiCad 3D 渲染器会把 `User.1` 实心矩形盖白、并对带外框断裂桥的拼版做 even-odd 反向填充，因此请以本页顶部的精确分层真值图（`renders/*_layers.png`）与 Gerber 查看器预览为准。
