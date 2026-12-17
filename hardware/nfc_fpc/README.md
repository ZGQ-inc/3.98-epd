# 3.98" NFC 天线柔性软板 (`hardware/nfc_fpc` · **可选 / 非必要**)

> [!NOTE]
> **非必要 / 可选大面积增强版**：当前主线已提供低成本全版本通用的 **[`../nfc_fpc_universal/`（v3 零交叉 12 拼版，约 ¥4/颗）](../nfc_fpc_universal/README.md)**，无需额外打本专用板即可完成装配与读卡（且对角线 `35.4 mm` 可直接藏进 `MagSafe` 磁环内）。本目录仅在以下场景按需选用：① 手头有嘉立创 **FPC 5 片免费体验券**直接打开 `.epro2` 下单；② 实测通用版读卡距离偏短时，换用本板 `56×32 mm`（约 3.9× 面积）单面 `5T` 线圈增强耦合。

本目录存放 **3.98-EPD SlimBadge C6** 使用的独立 2 层聚酰亚胺（Polyimide）13.56 MHz 无源 NFC 天线软板工程与打板文件，接入 **Pro** 主板上的 `J_NFC1`（`F0504-H-04-10G-R`, `C510961`, 0.5 mm 4P 下接翻盖座），配合主板 **`U10` (`NT3H2111W0FHKH`, `C710403`, 内置 `Ci = 50 pF`)** 工作；Lite 版已裁剪 NFC 相关电路。

> **架构说明（Rev 2.7）**：`NT3H2111W0FHKH` 原生支持关机状态 ISO 14443-A（NFC Forum Type 2）无源直读，**已彻底取消旧版外置 `U_KEY`（NTAG216/213）芯片及第二层钥匙线圈**；本软板为 **0 贴片物料（纯无源线圈）**。

---

## 📐 关键规格

- **尺寸**：主体 **`62.0 × 38.0 mm`**（含底部 `6.0 mm` 插接排线尾总高 `44.0 mm`，颈部 `R1.0` 防撕裂圆角）
- **线圈参数**：`B.Cu` 单面 5 匝平面矩形螺旋（`56.0 × 32.0 mm`，线宽 `0.40 mm` / 线距 `0.40 mm` / 节距 `0.80 mm`）+ `F.Cu` 回流跨接（2 颗过孔 `0.60 / 0.30 mm`）
- **电感与谐振估算**：Mohan 含 `0.10 mm` 铁氧体背衬估算 **`L ≈ 2.54 µH`**（不含铁氧体约 `2.27 µH`；电流片模型约 `2.86 µH`）；按 `50 pF + 4 pF 寄生 = 54 pF` 计算 **`f0 ≈ 13.59 MHz`**（装机贴合铁氧体后建议用 VNA 复测谐振点）
- **层数与厚度**：2 层 FPC（`F.Cu` / `B.Cu`），基材 **`0.12 mm` Polyimide**，尾部金手指背面（`F.Cu` 侧）带 **`0.20 mm` PI 补强**（`2.50 × 3.50 mm`）
- **接口**：`J_COIL` — `0.5 mm` 间距 4-Pin `B.Cu` ENIG 金手指（`Pin 1-2: AC0`、`Pin 3-4: AC1`）
- **DRC 状态**：`kicad-cli pcb drc --severity-all` 实测 **`Errors = 0 / Warnings = 0 / Unconn = 0`**

---

## 📁 文件清单

| 文件 / 目录 | 说明 |
| :--- | :--- |
| [`nfc_antenna_fpc.kicad_pcb`](nfc_antenna_fpc.kicad_pcb) / [`.kicad_pro`](nfc_antenna_fpc.kicad_pro) | KiCad 10 (`20260206`) FPC 工程文件（`Polyimide` 基材） |
| [`../eda_pro/nfc_antenna_fpc_EasyEDA_Pro_Import.zip`](../eda_pro/nfc_antenna_fpc_EasyEDA_Pro_Import.zip) | **嘉立创 EDA 专业版 KiCad-8 导入包（领免费券推荐）**：`DRC Unconn=0, Errors=0`；导入后请把 `User.1` 尾部 `2.50 × 3.50 mm` 补强设为 `Top Stiffener Layer (0.20mm PI)` 并确认 `Polyimide 0.12mm` |
| [`nfc_antenna_fpc.epro2`](nfc_antenna_fpc.epro2) | ✅ **最新直开工程（2026-12-16）**：已配置 `0.12 mm` Polyimide 双层与 **`Top Stiffener Layer` `0.20 mm PI` 补强**（与 `B.Cu` 金手指异面），可直接打开领券下单 |
| [`BOM_JLCSMT_NFC_FPC.csv`](BOM_JLCSMT_NFC_FPC.csv) / [`CPL_JLCSMT_NFC_FPC.csv`](CPL_JLCSMT_NFC_FPC.csv) | 空表头（**0 SMT 贴片物料**，纯无源天线） |
| [`Gerber_NFC_FPC.zip`](Gerber_NFC_FPC.zip) / [`gerber/`](gerber/) | 纯净 10 文件下单 Gerber、钻孔与 PI 补强层（已清理旧版 `Paste`/`Fab` 残留） |

---

## 🏭 嘉立创 FPC 下单建议

1. **领券下单**：直接上传 KiCad Gerber 会提示 `-27 非 EDA 文件` 无法用券。请用嘉立创 EDA 专业版导入 [`../eda_pro/nfc_antenna_fpc_EasyEDA_Pro_Import.zip`](../eda_pro/nfc_antenna_fpc_EasyEDA_Pro_Import.zip)，确认 **`0.20 mm` PI 补强放在 `Top Stiffener Layer`（与 `B.Cu` 金手指异面）**、基材设为 **`Polyimide 0.12 mm`**，并将**数量选为 `5 片`**以叠加 **`FPC 1-2 层 5 片免费 / 0 元体验券`**。
2. **工艺参数**：**FPC 软板 · 2 层 · Polyimide · `0.12 mm` · 铜厚 `1/3 oz` · 覆盖膜黄色（Amber）或黑色 PI · 表面处理沉金（ENIG）**。
3. **贴片选项**：**无需 SMT 贴片**（纯无源线圈）。
4. **装机抗金属处理**：因后壳带 MagSafe 磁环，务必在 FPC 背面（`B.Cu` 线圈面）贴合 **`0.10 mm` 铁氧体吸波磁片**。
