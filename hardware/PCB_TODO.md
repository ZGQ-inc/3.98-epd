# 3.98-EPD (SlimBadge C6) 硬件改版规格与待办清单 (`PCB_TODO`)

> **当前进度**：已删除 `hardware/pcb_std/`、4 张 `std` 渲染图及全部文档中的 `Std` 档位；`pcb_pro` 与 `pcb_lite` 的 `BOM_JLCSMT_*.csv` / `BOM_SZLCSC_*.csv` 已更新为纯国产低成本方案（保留 `U1 ESP32-C6-MINI-1-H8/H4`、`U6 QMI8658A`、`U8 LTR-303ALS-01`）。  
> **下周任务**：按以下经原厂 PDF 实测核验的精确尺寸更新 `scripts/sch_builder_398.py`、`scripts/fp_lib_398.py`、`scripts/build_398epd_pcbs.py`、`scripts/build_3d_components_398.py`、`scripts/build_clean_enclosure_freecad.py`，重编 `pcb_pro` / `pcb_lite` PCB、Gerber、STL、`.epro2` 与渲染图并跑通 KiCad ERC/DRC 全绿验证。

---

## 1. 需要重画 PCB 封装 / 改电路布线与外壳结构的位号

| 位号 | 现料号 → 新料号 | 封装 / 引脚 / 外围精确规格（已核原厂规格书） | PCB & 外壳联动改动点 |
| :--- | :--- | :--- | :--- |
| **`J_TF1`** | `Molex 503398-1892` → **`JBL-102316832`** (`C53190331`, 金比莱, Push-Push) | **图纸 `TF027-001` (`TOP VIEW`)**：以 `B-CL` 为 `X=0`，卡口边（对齐 PCB 顶边 `Y=0`）向内 `+Y`：**8 信号盘在 `Y=+14.15mm`**（长 `0.70` × 宽 `0.64mm`，pitch `1.10mm`），**从左到右严格为 `8, 7, 6, 5, 4, 3, 2, 1`**（**`Pin 8 DAT1` @ `-5.31mm`，`Pin 1 DAT2` @ `+2.39mm`**，与卡缺口同侧）；**检测脚 `DSW1` (GND) / `DSW2` (`SD_CD`)** 位于后端 `Y=+14.38~14.90mm`；**7 固定地脚 `GND1~GND7`** 总外跨 `13.94mm`、主体 `15.33×13.40×1.25mm`；锁卡伸出 `1.57mm`，按 `1.00mm` 解锁弹出至 `4.97mm`；本体下 `RESTRICTED AREA` 禁过孔与裸铜 | 重写 `J_TF1` (`X=55.0`) 焊盘与 `GND1..7`/`DSW1..2` 网表，避让 `R23 (62.5, 11.2)` 并确保底部无过孔冲突；在 `build_clean_enclosure_freecad.py` 放大 `case_middle_L_frame` TF 槽宽（`13.94mm` vs 原 `13.60mm`）、槽深（`15.33mm`）与 Push-Push 拇指扣位（`1.57mm / 4.97mm`） |
| **`U10`** | `ST25DV04K` → **`FSV8023`** (`C19192099`, 福芯微) | **`DFN-8-EP (2.0×2.0×0.55mm)`**，`P=0.50mm`，行距 `1.50mm`，EP `1.20×0.60mm`（左下 Pin1 逆时针：`1=VCC, 2=SCL, 3=SDA, 4=FD, 5=GND, 6=Vout, 7=RF1, 8=RF2`）；`I2C=0x55`；`C_TUN=23.5pF` typ | 重建符号与 `2×2` 封装并重拉 `RF1/RF2 (7/8)`、`Vout (6 -> C32)`、`FD (4 -> NFC_GPO)`、`SCL/SDA (2/3)`；在 `NFC_AC0—NFC_AC1` 旁新增 **`C_NFC = 22pF` (`C1555`, 0402 C0G)** 使 3.03uH 单层线圈谐振 ~13.55MHz |
| **`U7`** | `SHT40` → **`CHT40MEMS`** (`C54305346`, 西博臣) | `DFN-4 (1.5×1.5×0.54mm)`，Pin1~4 同序 (`1=SDA, 2=SCL, 3=VDD, 4=VSS`)，`I2C=0x44`；**图 8 推荐焊盘**：4 角盘 **`0.50×0.30mm`**，纵向中心距 **`0.80mm`**，左右总外跨 **`1.40mm`**（内距 `0.40mm` / 横向中心距 `0.90mm`），中心 `1.00×0.40mm` 裸露区无铜盘 | 在 `fp_lib_398.py` 按图 8 收紧 `U7` (`64.5, 4.8` B.Cu) 横向盘距至 `±0.45mm`（原 `±0.65mm`），中心留空禁走线并阻焊覆盖 |
| **`SW2`** | `B3U-3000P` → **`TSC4A 160gf-WZ 016`** (`C2906284`, 首韩) | **无柱 4-SMD 侧按**，`3.5×3.0×1.50mm`（比原厚 `1.60mm` 更薄），总宽含脚 **`4.65mm`**，按柄宽 **`1.65mm`**、高 `1.0mm`、自中心向 `-Y` 探出 **`2.15mm`**；**Pad**: `1,2` 短接、`3,4` 短接，`1.225×0.90mm`，外跨 **`5.05×2.40mm`**（中心 `(±1.9125, ±0.75)`） | 调整 `SW2 (13.5, 1.7)` 焊盘、Y 坐标与相邻 `C16 (16.0, 3.5)` 避让（`Pad2/4` 右缘达 `16.025mm`），同步复查 `build_clean_enclosure_freecad.py` 中 `sw2_flange_p` / `button_cap_sw2.stl` 侧槽贴合 |

---

## 2. 直接 Pin-to-Pin 复用原封装的位号（仅更新原理图料号、丝印与 `.epro2` / `STL`）

- `U12`: `GD25Q128ESIGR` (`C2928891`, 兆易创新 `SOP8-208mil`)
- `U9`: `BM8563EHA` (`C21390375`, 捷茂微 `TSSOP-8`)
- `U2`: `USBLC6-2SC6` (`C2687116`, UMW `SOT-23-6`)
- `Q1`: `AO3400A` (`C347475`, UMW `SOT-23`)
- `Y1`: `3K32.768XQ` (`C19723454`, 华昕 `3215 12.5pF`)
- 自建 `.step/.wrl` 3D 模型补齐：`JBL-102316832`、`FSV8023`、`CHT40MEMS`、`TSC4A`；丝印移除 `STD` 描述并更新芯片型号文本；重编后统一用 `kicad-cli` 跑 ERC/DRC 全绿并重导 `.epro2`、Gerber、ZIP 与新渲染图。
