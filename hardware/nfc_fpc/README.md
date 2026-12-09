# 3.98" NFC 天线柔性软板 (`hardware/nfc_fpc`)

本目录存放 **3.98-EPD SlimBadge C6** 使用的独立 2 层聚酰亚胺（Polyimide）NFC 天线软板工程与贴片生产文件，兼容 **Pro** 与 **Std** 主板上的 `J_NFC1` 接口（Lite 版已裁剪 NFC 相关电路）。

---

## 📐 关键规格

- **尺寸**：`62.0 × 44.0 mm`
- **层数与厚度**：2 层 FPC（`F.Cu` / `B.Cu`），基材厚 **`0.12 mm`**，金手指端背面带 **`0.20 mm`** PI 补强（`Stiffener`）
- **接口**：`J_COIL` — `0.5 mm` 间距 4-Pin 金手指排线尾（接入主板 `J_NFC1`）
- **板载芯片**：`U_KEY` — **NTAG216** (`DFN-2 1.2×0.8mm`；**注意**：立创通用 SMT 库无直配 2-Pin DFN 封装，原 `C2836262` 为误填 IMU 料号已从 BOM 清除，打样 SMT 时请勿贴或自备对应 DFN-2 芯片)，用于手机贴近碰一碰快速识别与扩展双天线功能

---

## 📁 文件清单

| 文件 / 目录 | 说明 |
| :--- | :--- |
| [`nfc_antenna_fpc.kicad_pcb`](nfc_antenna_fpc.kicad_pcb) / [`.kicad_pro`](nfc_antenna_fpc.kicad_pro) | KiCad 10 (`20260206`) FPC 工程文件（`Polyimide` 基材） |
| [`nfc_antenna_fpc.epro2`](nfc_antenna_fpc.epro2) | **嘉立创 EDA 专业版工程（推荐直接打开用于领券下单）**：已将补强迁移至官方 `Top Stiffener Layer (layer 58, 0.20mm Polyimide)`、修正 `Polyimide` 叠层并移出 `J_COIL` 金手指 BOM 占用 |
| [`BOM_JLCSMT_NFC_FPC.csv`](BOM_JLCSMT_NFC_FPC.csv) | 嘉立创 SMT 物料清单（含 `U_KEY` NTAG216） |
| [`CPL_JLCSMT_NFC_FPC.csv`](CPL_JLCSMT_NFC_FPC.csv) | 嘉立创 SMT 元件贴片坐标 |
| [`Gerber_NFC_FPC.zip`](Gerber_NFC_FPC.zip) / [`gerber/`](gerber/) | 嘉立创 FPC 下单用 Gerber、钻孔与 PI 补强层 |
| [`nfc_antenna_fpc.zip`](nfc_antenna_fpc.zip) | KiCad / 嘉立创 EDA 专业版完整工程打包（含 Gerber 与工程文件） |

---

## 🏭 嘉立创 FPC 下单建议

1. **省钱避坑**：务必使用嘉立创 EDA 专业版打开 [`nfc_antenna_fpc.epro2`](nfc_antenna_fpc.epro2) 下单（直接传 KiCad Gerber 会被拒用券），并将**数量选为 `5片`**以叠加 **`FPC 1-2层 5片 0元体验券 / 免费券`**（实测选 `20片` 会失去免费券资格并产生 ¥105 喷镀费 + 板费共 ¥144.74）。
2. 工艺选择 **FPC 软板**，层数 **2 层**，基材 **Polyimide**，成品板厚 **`0.12 mm`**，铜厚 **`1/3 oz`**，覆盖膜建议黄色 (`Amber`) 或黑色 (`Black`) PI。
3. 补强选择：**仅金手指区域添加 `0.20 mm` PI 补强**（`J_COIL` 位于 Bottom 层，`.epro2` 已内置在 `Top Stiffener Layer` `2.50 × 3.50 mm` 区域，压合总厚约 `0.32 mm` 刚好锁紧 0.5mm 翻盖座）。
4. 表面处理：**沉金（ENIG）**；如选 SMT，仅 `U_KEY`（NTAG216）需贴装（立创库暂无该 DFN-2 芯片时可取消贴片并手焊）。
