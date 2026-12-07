# 嘉立创 EDA 专业版 (EasyEDA Pro) 一键导入工程包

本目录存放从本仓库 KiCad 原始工程导出的 **KiCad 8 (`version 20240108`)** 兼容工程压缩包，已针对 **嘉立创 EDA 专业版 (EasyEDA Pro)** 做好版本降级与兼容字段清理，并同步打包对应版本的立创/嘉立创 SMT 物料表（BOM）与坐标文件（CPL）。

---

## 📦 导入包清单

| 目标板卡 | 嘉立创 EDA 专业版导入包 | 工艺规格 | 对应直接打样 Gerber |
| :--- | :--- | :--- | :--- |
| **3.98" SlimBadge C6 Pro 旗舰版** | [`epd398_c6_pro_EasyEDA_Pro_Import.zip`](epd398_c6_pro_EasyEDA_Pro_Import.zip) | 4 层 0.8mm ENIG 沉金 (`99.1 × 62.1 mm`) | [`../pcb_pro/Gerber_PCB_pro.zip`](../pcb_pro/Gerber_PCB_pro.zip) |
| **3.98" SlimBadge C6 Standard 标准版** | [`epd398_c6_std_EasyEDA_Pro_Import.zip`](epd398_c6_std_EasyEDA_Pro_Import.zip) | 4 层 0.8mm ENIG 沉金 (`99.1 × 62.1 mm`) | [`../pcb_std/Gerber_PCB_std.zip`](../pcb_std/Gerber_PCB_std.zip) |
| **3.98" SlimBadge C6 Lite 精简版** | [`epd398_c6_lite_EasyEDA_Pro_Import.zip`](epd398_c6_lite_EasyEDA_Pro_Import.zip) | 4 层 0.8mm ENIG 沉金 (`99.1 × 62.1 mm`) | [`../pcb_lite/Gerber_PCB_lite.zip`](../pcb_lite/Gerber_PCB_lite.zip) |
| **3.98" NFC 双面螺旋天线 FPC** | [`nfc_antenna_398_EasyEDA_Pro_Import.zip`](nfc_antenna_398_EasyEDA_Pro_Import.zip) | 2 层 0.12mm PI FPC + 0.20mm 补强 (`62.0 × 44.0 mm`) | [`../nfc_fpc/Gerber_NFC_FPC.zip`](../nfc_fpc/Gerber_NFC_FPC.zip) |
| **v1 屏幕 0.8mm→0.5mm 45° 转接板（归档）** | [`../fpc_adapter/0.8_0.5_fpc_45degree_EasyEDA_Pro_Import.zip`](../fpc_adapter/0.8_0.5_fpc_45degree_EasyEDA_Pro_Import.zip) | 2 层 PI FPC（v1 分体式转接板参考） | [`../fpc_adapter/gerber/`](../fpc_adapter/gerber/) |

> 每个主板导入包内除 `.kicad_pcb` 与 `.kicad_pro` 外，还包含对应版本的 `BOM_JLCSMT_SlimBadge_C6.csv`、`BOM_SZLCSC_SlimBadge_C6.csv`、`CPL_JLCSMT_SlimBadge_C6.csv` 与 `EasyEDA_Pro_Import_Guide.txt`；NFC FPC 导入包内附带 `BOM_JLCSMT_NFC_FPC.csv`、`CPL_JLCSMT_NFC_FPC.csv`（对应板载 `U_KEY` `NTAG216`）与导入说明。

---

## 🛠️ 导入步骤

1. 打开 **嘉立创 EDA 专业版**（网页版 `https://pro.lceda.cn/editor` 或桌面客户端）。
2. 点击顶部菜单：**【文件】→【导入】→【KiCad...】**。
3. 直接选择目标 `*_EasyEDA_Pro_Import.zip`（或解压后选取其中的 `.kicad_pcb`）。
4. 在弹窗中勾选 **【导入网络】** 与 **【保留原始板框】**，点击确定。
5. **关键步骤**：打开 4 层主板 PCB 后，按 **`Shift + B`**（或 **【工具】→【重建所有铺铜】**），按照专业版规则重算 `GND_Plane` / `PWR_Plane` 与表层铺铜热焊盘，然后 **【文件 → 另存为工程 (.epro)】** 即可二次编辑或直接一键下单 PCB/SMT。

---

## 🔍 格式兼容与检查说明

- **为什么降级为 KiCad 8 (`20240108`)**：原始仓库中的 3 个 SlimBadge C6 主板均由 KiCad 10 (`20260206`) 保存，包含 `embedded_fonts`、焊盘阻焊属性与区段缓存等高版本语法；本目录导出包已移除仅高版本字段并清除 `filled_polygon` 缓存，使嘉立创 EDA 专业版无报错解析并在 `Shift + B` 后重新灌铜。
- **KiCad CLI 解析验证**：所有 4 个导出包均已通过 `kicad-cli pcb drc --refill-zones` 与 Gerber 导出加载验证，未引入任何新的语法警告或网络丢失。**注意**：SlimBadge C6 v2.5 原始主板保留既有布线与默认规则，使用默认约束运行 KiCad DRC `--refill-zones` 时会报出既有规则/短路提示（Pro / Std / Lite 约 922–926 项，及重铺后 1 处表层孤岛），与原始 KiCad 10 文件一致；NFC FPC 仅保留 10 项板边 `0.30–0.325 mm` 线圈走线间距提示（0 未连接网络）。如需无修改直接下单，请根据自身工艺需求核对或直接使用各主板目录下的 `Gerber_PCB_*.zip`。
