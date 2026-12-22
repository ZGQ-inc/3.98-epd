# 3D 打印外壳与硬件结构设计指南 (Hardware & Enclosure)

本目录包含 **3.98 英寸四色电子墨水屏随身伴侣 (`SlimBadge-C6 Rev 2.2`)** 的全部 PCB/FPC KiCad 工程、2026-12-16 最新 `.epro2` 直开工程与 EasyEDA Pro 导入包、生产 Gerber/BOM/CPL、**`build123d` 参数化水密外壳 STL (`stl/`)**、产品级渲染图 (`renders/`) 与历史 v1 归档 (`3d_models/`)。

> 📘 **深入阅读电路与结构巧思**：详见 **[`DESIGN.md`](DESIGN.md)**（涵盖 L 型双耳布局、`SY6970` NVDC 旁路供电与弃用 `CH224K` 效率取舍、`SW1` 逻辑硬断电、`D2` 唤醒解耦、`AW9523B` POR 防误触、`R5=100kΩ` 防漏电、`NT3H2111` 单线圈调谐、MagSafe 凹槽与光学隔光坝、以及已知局限）。  
> 🧩 **跨版本通用附件**：**[通用 NFC 天线 FPC v3 & 12 拼版 (`nfc_fpc_universal/`)](nfc_fpc_universal/README.md)**（零交叉 `0.35/0.40mm` 全同心 `R` 圆角、`98.8×98.8mm` 12 拼） · **[通用超薄磁吸配重底座 v3 (`universal_v_stand/`)](universal_v_stand/README.md)**（`64×35×9.95mm ≤1cm`、适配 `Fe5×2+Fe10` 汽车铁块、独立侧暗线隧道、`4×N52` 墙面磁吸、`4×Ø6×0.5mm` 脚垫）。

## 🖼️ 最新硬件与外壳渲染画廊

| `pro_v2` 主板正面 (`F.Cu`) | `pro_v2` 主板背面 (`B.Cu`) | `pro_v2` 等轴测 (`ISO`) | 阴阳 2 拼版 (`panel_pro_2up`) |
| :---: | :---: | :---: | :---: |
| <img src="pcb_pro_v2/renders/pro_v2_top.png" width="210" alt="3.98 Pro v2 Top"> | <img src="pcb_pro_v2/renders/pro_v2_bottom.png" width="210" alt="3.98 Pro v2 Bottom"> | <img src="pcb_pro_v2/renders/pro_v2_iso.png" width="210" alt="3.98 Pro v2 ISO"> | <img src="panel_pro_2up/renders/panel_pro_2up_top.png" width="210" alt="3.98 2-UP Panel"> |

| `pro_v2` 裸板正面 (`bare`) | `pro_v2` 裸板背面 (`bare`) | `pro_v2` 裸板等轴测 (`bare`) | NFC FPC 等轴测 |
| :---: | :---: | :---: | :---: |
| <img src="pcb_pro_v2/renders/pro_v2_bare_top.png" width="210" alt="3.98 Pro v2 Bare Top"> | <img src="pcb_pro_v2/renders/pro_v2_bare_bottom.png" width="210" alt="3.98 Pro v2 Bare Bottom"> | <img src="pcb_pro_v2/renders/pro_v2_bare_iso.png" width="210" alt="3.98 Pro v2 Bare ISO"> | <img src="renders/nfc_antenna_fpc_iso.png" width="210" alt="3.98 NFC ISO"> |

| Lite 主板正面 (`F.Cu`) | Lite 主板背面 (`B.Cu`) | NFC FPC 背面线圈 | 内部结构与巧思特写 |
| :---: | :---: | :---: | :---: |
| <img src="renders/slimbadge_c6_lite_top.png" width="210" alt="3.98 Lite Top"> | <img src="renders/slimbadge_c6_lite_bottom.png" width="210" alt="3.98 Lite Bottom"> | <img src="renders/nfc_antenna_fpc_bottom_3d.png" width="210" alt="3.98 NFC Bottom"> | <img src="renders/enclosure_b123d_interior.png" width="210" alt="3.98 Interior"> |

| X-Ray 装配透视 | 精确剖面图 | 参数总览与三视图 | — |
| :---: | :---: | :---: | :---: |
| <img src="renders/enclosure_b123d_xray.png" width="210" alt="3.98 X-Ray"> | <img src="renders/enclosure_b123d_sections.png" width="210" alt="3.98 Sections"> | <img src="renders/product_spec_sheet.png" width="210" alt="3.98 Spec Sheet"> | — |

---

## 📁 目录结构说明

```text
hardware/
├── README.md                   # 本指南（目录索引、3D 打印参数、打样下单及历史 v1 接线说明）
├── BOM.md                      # Rev 2.2 硬件物料清单与 Pro / Lite 差异对照（已移除 Std 档位）
├── PRICE_REFERENCE.md          # 顶配 (Pro) 硬件成本基准与 Rev 2.2 新增物料说明
├── PCB_TODO.md                 # Rev 2.2 PCB/原理图 & V3.2 外壳改版规格与完成核对清单
├── pcb_pro/                    # [基线保留] SlimBadge-C6 Pro Rev 2.2 (4 层主板 + .epro2 + Gerber_PCB_pro.zip)
├── pcb_pro_v2/                 # 🎯 [当前主线 Rev 2.3] CW2217(含C_FG_VDD) + OTG_EN + 330Ω ILIM + PPTC/J_EXT (DRC 0/0/0)
│   ├── README.md
│   ├── epd_c6_slimbadge_pro_v2.kicad_{pcb,pro,prl}
│   ├── epd_c6_slimbadge_pro_v2.zip # 3 文件 KiCad 工程包
│   ├── BOM_SZLCSC_SlimBadge_C6_pro_v2.csv / BOM_JLCSMT_SlimBadge_C6_pro_v2.csv  # 57 行 / 134 颗
│   ├── CPL_JLCSMT_SlimBadge_C6_pro_v2.csv # 133 颗贴片坐标
│   └── Gerber_PCB_pro_v2.zip   # 一键下单 Gerber 压缩包 (13 文件)
├── pcb_lite/                   # SlimBadge-C6 Lite 精简版 (4 层主板 + Gerber_PCB_lite.zip)
├── panel_pro_2up/              # 🎯 Pro v2 单设计 180° 阴阳 2 拼版 (99.0×80.0mm, DRC 0/0/0)
│   ├── epd_panel_pro_2up.kicad_{pcb,pro,prl}
│   ├── epd_panel_pro_2up.zip   # 3 文件 KiCad 工程包 (.kicad_pcb / .kicad_prl / .kicad_pro)
│   ├── Gerber_Panel_Pro_2UP.zip # 一键下单 Gerber 压缩包 (13 文件)
│   └── renders/                # 拼板正反面与等轴测 3D 渲染图
├── nfc_fpc/                    # [非必要/可选增强] 3.98 专用 2 层无源 NFC 天线 FPC (62×38mm, 体验券/大面积保底)
├── nfc_fpc_universal/          # 🎯 [推荐主方案] 通用 2 层 NFC 天线 FPC v3 (29.6×19.5mm + 12 拼版, 98.8×98.8mm, 共用 2.13)
├── eda_pro/                    # KiCad 8 清洗 EasyEDA Pro 导入包 (pro_v2 / panel_pro_2up 均 DRC=0/0/0，不含新 .epro2)
├── stl/                        # 🎯 独立即打 V3.2 水密 STL (平放 Z>=0，共 9 个零件)
│   ├── case_front_0.7glass.stl # 0.7mm 强化玻璃视窗前框 (0.55mm 防刮手整体倒角 + 光窗 + LED1 导光孔)
│   ├── case_middle_L_frame.stl # 一体 L 形中框 (板上卧贴 Type-C 口 / Push-Push TF 槽 / U1 天线让位 / 右侧挂绳槽 / SW4 复位孔 / BZ1 声孔)
│   ├── case_back_slim.stl      # V3.2 超薄磁吸后盖 (内置 0.55mm MagSafe 磁环+定位条凹槽、N52 避让孔、4柱导光条位)
│   ├── button_cap_sw2.stl      # V3.2 紧凑倒角 SW2 (BOOT) 侧按帽
│   ├── button_cap_sw3.stl      # V3.2 紧凑倒角 SW3 (功能键) 侧按帽
│   ├── switch_cap_slim.stl     # V3.2 紧凑倒角 MSK12C02 (1.0–1.5mm 柄公差适配) 防脱落电源推钮
│   ├── lanyard_pin.stl         # 右侧壁居中隐藏式沙漏型挂绳锁销 (对齐 2.13epd 结构)
│   ├── light_pipe_front_led1.stl # 正面 LED1 (WS2812B-1313-V6) 透明 PETG 导光柱
│   └── light_pipe_rear_leds.stl  # C 口旁 LED2~LED5 四色辅助灯透明 PETG 一体 4 柱导光条
├── 3d_models_v2/               # FreeCAD 1.1 生成目录 (装配坐标 STL、print_ready/ 平放 STL 及 SlimBadge_C6_MultiPart.3mf)
├── 3d_models/                  # 同步版 MultiPart 3MF / OpenSCAD 参考 / 装配与预览 STL / v1_legacy/ 归档
├── renders/                    # 高清 PCB / NFC FPC 3D 硬件渲染图
└── fpc_adapter/                # 屏幕供应商 0.8mm 转 0.5mm 45° 辅助转接板归档资料 (含 EasyEDA Pro 导入包)
```

> ⚠️ **关于转接板作废归档说明**：  
> 原自制 45° FPC 转接排线工程仅完成物理引脚间距转换（0.8mm 转 0.5mm），而 3.98" 四色屏（`SE0398NZ07`）需要高达 +22V / -20V / +15V 物理驱动偏压，普通驱动板无法正常工作。因此自制转接板已归档至 [`fpc_adapter/`](fpc_adapter/)，新版整机推荐使用自带完整高压升压电路的 [`pcb_pro/`](pcb_pro/README.md) / [`pcb_lite/`](pcb_lite/README.md)，分体手焊方案可参考立创开源硬件平台 [@flamj0 的墨水屏 FPC 转接板](https://oshwhub.com/flamj0/mo-shui-ping-fpc-zhuan-jie-ban)。

---

## 🖨️ V3.2 主线外壳 3D 打印参数推荐 ([`hardware/stl/`](stl/) · 共 9 件)

> 整机装配总尺寸 **`103.0 × 74.0 × 7.45 mm`**（前框 `1.60` + 中框 `4.85` + 后盖 `1.00 mm`，由 [`scripts/build_enclosure_398_b123d.py`](scripts/build_enclosure_398_b123d.py) 直接读取 `.kicad_pcb` 参数化生成）；全 9 份水密 STL 与 STEP 经 `325` 个真实 KiCad PCB 实体 + `M1` + 电池 + 玻璃实测 **0 碰撞**（成品/透视/剖面/爆炸图见 [`renders/enclosure_b123d_*.png`](renders/)）。

| 打印部件 | 平放实测尺寸 (`X × Y × Z mm`) | 推荐层高 | 填充率 | 支撑设置 | 推荐材料与打印方向 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| [`case_front_0.7glass.stl`](stl/case_front_0.7glass.stl) | `103.00 × 74.00 × 3.80` | 0.12 - 0.16 mm | 100% | 无需支撑 | PETG / PLA+ / 树脂；正面朝下贴紧纹理 PEI 板（含向下 M2 支柱） |
| [`case_middle_L_frame.stl`](stl/case_middle_L_frame.stl) | `103.00 × 74.00 × 5.27` | 0.12 - 0.16 mm | 100% | 局部轻支撑 | PETG / ABS / 树脂；底面平放，侧口适量轻支撑（含 0.45mm 企口止口） |
| [`case_back_slim.stl`](stl/case_back_slim.stl) | `103.00 × 74.00 × 3.41` | 0.12 - 0.16 mm | 100% | 无需支撑 | PETG / PLA+ / 树脂；外背面朝下平放（含内凹 `0.55 mm` MagSafe 槽与 4 腔隔光坝） |
| [`switch_cap_slim.stl`](stl/switch_cap_slim.stl) | `5.60 × 3.10 × 4.45` | 0.08 - 0.12 mm | 100% | 无需支撑 | PETG / 高韧性树脂；垂直开口 U 型槽，适配 `1.0–1.5mm` 拨柄 |
| [`button_cap_sw2.stl`](stl/button_cap_sw2.stl) / [`button_cap_sw3.stl`](stl/button_cap_sw3.stl) | `6.40 × 2.79 × 3.27` | 0.08 - 0.12 mm | 100% | 无需支撑 | PETG / 高韧性树脂；直接按预设平放方向打印 |
| [`lanyard_pin.stl`](stl/lanyard_pin.stl) | `2.48 × 6.56 × 2.64` | 0.08 - 0.12 mm | 100% | 无需支撑 | PETG / 尼龙 / 高韧性树脂；卡入中框右侧壁挂绳槽 |
| [`light_pipe_front_led1.stl`](stl/light_pipe_front_led1.stl) / [`light_pipe_rear_leds.stl`](stl/light_pipe_rear_leds.stl) | `2.86×2.86×1.36` / `5.82×1.90×3.37` | 0.08 - 0.12 mm | 100% (无气隙) | 无需支撑 | **须使用透明 PETG** 打印；后盖一体 4 柱条对应 C 口旁 `LED2~LED5`；光窗不装导光柱 |

> 若打印 **v1 历史分体方案外壳**（`3d_models/v1_legacy/case_front.stl` 等，尺寸 103×74×11mm 搭配 1.5mm 亚克力视窗），可同样采用外表面朝下、0.12–0.16 mm 层高与 100% 填充，按下方 v1 飞线及组装步骤制作。

---

## 🏭 嘉立创 PCB / FPC 拼版与最低成本下单工艺指南 (JLCPCB / JLCEDA Ordering Guide)

> [!TIP]
> **用 `.epro2` / 导入包领 EDA 优惠券 vs 直接传 Gerber ZIP**
>
> 直接上传第三方 KiCad `Gerber_*.zip` 到嘉立创下单会提示 **`-27（非 EDA 设计文件）`**，无法使用 EDA 免费打样券 / FPC 0 元体验券。若要使用优惠券，请导入 [`eda_pro/`](eda_pro/) 或对应 `.epro2` / 3 文件 KiCad 工程包；按标准最低成本打样时可直接上传 `Gerber_*.zip`。

### 0. 拼版方案总览（均满足 `< 100×100 mm`）

| 拼版类型 | 目录与生产包 | 尺寸与排列 | 验证与分板提示 |
| :--- | :--- | :--- | :--- |
| **3.98 Pro v2 阴阳 2 拼版 (`panel_pro_2up`)** | [`panel_pro_2up/epd_panel_pro_2up.zip`](panel_pro_2up/epd_panel_pro_2up.zip) / [`Gerber_Panel_Pro_2UP.zip`](panel_pro_2up/Gerber_Panel_Pro_2UP.zip) | **`99.00 × 80.00 mm`**；2× **完全相同** `epd_c6_slimbadge_pro_v2` 180° 阴阳咬合（`B1:0°` / `B2:180°`），`2.0 mm` 内间隙、2 处 `5.0 mm` 邮票孔连筋 + 两侧 `1.6 mm` 工艺边（每桥居中 `1×Ø0.55 mm` NPTH，5 片 = 10 块板） | **`loops=6, bad_deg=0`、`DRC 0/0/0`**、两端天线 4 层 0 漏铜；导入包 [`eda_pro/epd_panel_pro_2up_EasyEDA_Pro_Import.zip`](eda_pro/epd_panel_pro_2up_EasyEDA_Pro_Import.zip)；**建议先剪开分板再焊接 `U1`**，分板用斜口钳剪断连筋而非手掰 |
| **通用 NFC 天线 12 拼版 (`nfc_fpc_universal`)** | [`nfc_fpc_universal/Gerber_NFC_Universal_12up_Panel.zip`](nfc_fpc_universal/Gerber_NFC_Universal_12up_Panel.zip) / [`nfc_antenna_universal_12up_panel_EasyEDA_Pro_Import.zip`](nfc_fpc_universal/nfc_antenna_universal_12up_panel_EasyEDA_Pro_Import.zip) | **`98.8 × 98.8 mm`**；`3×4 = 12` 颗通用零交叉 v3 线圈（`29.6 × 19.5 mm`），`0.80 mm` 无铜 PI 断裂桥（5 片 = 60 颗），`3.98` / `2.13` 双平台通用 | **`DRC 0/0/0`**、全匝同心圆角、无 V-CUT，到货剪断 PI 桥即分 |

### 1. 4 层 0.8 mm PCB 推荐下单工艺（最低成本 + 免费项全勾）

以下为当前成本最低且已勾选全部免费项的嘉立创实测参数（适用于 `pcb_pro`、`pcb_lite`、`panel_pro_2up`）：

| 工艺项 | 推荐选项 | 工艺项 | 推荐选项 |
| :--- | :--- | :--- | :--- |
| **板材类型** | `FR-4` | **产品类型** | `工业/消费/其他类电子产品` |
| **板子层数** | `4` | **成品板厚** | `0.8mm` |
| **层压结构** | `JLC04081H-7628(通用/成品板厚0.77±0.10mm)` | **确认生产稿** | `不需要` |
| **阻焊颜色** | `绿色` | **字符颜色** | `白色` |
| **是否为半孔板** | `否` | **半孔边数量** | `0` |
| **金属包边** | `不需要` | **阻焊覆盖** | `过孔开窗（gerber文件按文件过孔属性生产）` |
| **焊盘喷镀** | `无铅OSP` | **线路测试** | `全部测试` |
| **是否需要SMT贴片** | `不需要` | **金手指斜边** | `不需要` |
| **外层铜厚** | `1盎司` | **内层铜厚** | `0.5盎司` |
| **是否需要收据和送货单和宣传单** | `不需要` | **需要阻抗** | `JLC04081H-7628(通用/成品板厚0.77±0.10mm)结构` |
| **阻抗管控** | `+/-20%（免费）` | **最小过孔** | `0.30 mm` 钻孔（外径 `0.50 mm`） |

> [!NOTE]
> - **`无铅OSP` 防氧化提醒**：`无铅OSP` 成本最低，焊接 `J_EPD1` 0.8 mm 24P 屏幕裸焊指前请**密封防潮保存并尽快完成回流焊**；若有免费沉金券可优先改选沉金（ENIG）。
> - **`过孔开窗（gerber文件按文件过孔属性生产）`**：板厂按 Gerber 自身过孔属性生产，原设计盖油过孔仍保持盖油。
> - **阻抗与免费结构**：`JLC04081H-7628` + `+/-20%（免费）` 对应 `0.8 mm` 叠层，满足射频线宽要求且不触发额外收费。

### 2. 2 层 0.11 mm NFC 天线 FPC 推荐下单工艺（最低成本 + 免费项全勾）

以下为当前成本最低且已勾选全部免费项的嘉立创实测参数（适用于 `nfc_fpc_universal` 12 拼版与 `nfc_fpc` 单片）：

| 工艺项 | 推荐选项 | 工艺项 | 推荐选项 |
| :--- | :--- | :--- | :--- |
| **板材类型** | `FPC柔性板` | **产品类型** | `工业/消费/其他类电子产品` |
| **板子层数** | `2` | **成品板厚** | `0.11mm` |
| **确认生产稿** | `不需要` | **焊盘喷镀** | `沉金` |
| **字符颜色** | `白色` | **半孔管控** | `不需要` |
| **线路测试** | `全部测试` | **是否需要SMT贴片** | `不需要` |
| **FPC设计软件** | `嘉立创EDA专业版设计` | **外层铜厚** | `1/3盎司` |
| **补强方式** | `PI补强` | **插件孔补强避让** | `不需要避让（无插件孔）` |
| **插拔金手指** | `有` | **特殊基材** | `常规FPC` |
| **沉金厚度** | `1u"` | **成型方式** | `激光切割` |
| **3M胶型号** | `不需要` | **FR4补强厚度** | `不需要` |
| **钢片补强厚度** | `不需要` | **PI补强厚度** | `0.20mm` |
| **覆盖膜颜色** | `黄色` | **电磁屏蔽膜** | `不需要` |
| **覆盖膜厚度** | `PI:12.5um/AD:15um` | **铜箔类型** | `无胶电解铜箔` |
| **pi颜色** | `无要求` | **钢片工艺** | `无要求` |
| **电阻要求** | `无要求` | **阻抗管控** | `无要求` |

> [!NOTE]
> - **补强与插拔厚度**：`0.11 mm` 基材 + `0.20 mm` PI 补强 = **`0.31 mm`**，恰好匹配主板 `J_NFC1`（`F0504-H-04-10G-R` 0.30 mm 标称 ZIF 座）；导入专业版后确认补强在金手指**异面**（弹“覆盖板框/去挖空”提示选**继续导出**）。
> - **成本要点**：`1/3盎司` + `无胶电解铜箔` + `1u"` 沉金 + `激光切割` + `不需要 3M胶` 为最低成本组合；`nfc_fpc_universal` 12 拼版按 5 片（60 颗）下单最划算，旧 `nfc_fpc` 仅作可选方案。

---

## 🔌 v1 分体手焊电气接线指南 (Legacy Wiring & Soldering Guide, 见 [`3d_models/v1_legacy/`](3d_models/v1_legacy/))

整机电气系统由 **3.98" 四色墨水屏**、**高压转接驱动板**、**ESP32-C3 SuperMini 核心板**、**TP4056 充电保护板**、**3.7V 聚合物锂电池** 以及 **微型滑动开关** 组成。

---

### 1. 墨水屏 24-Pin 0.8mm FPC 焊接工艺与避坑指南 ⚠️

华为拆机四色墨水屏（`SE0398NZ07`）排线为 **24-Pin、0.8mm 间距** 的裸铜金手指，需贴焊至驱动板对应焊盘：

* **焊接工艺要求**：
  * **必须采用表面贴装回流焊**：推荐在驱动板排线焊盘上均匀涂抹微量中低温锡膏（如 Sn42Bi58 或 Sn63Pb37），排线金手指精确对准 24 个引脚后，使用**恒温加热台**（推荐温度 200℃~230℃）平放加温熔锡，或使用**热风枪**（风量调小，300℃ 悬空 5cm 环形微风扫吹）均匀受热贴焊。
  * **严禁普通电烙铁大面积暴力拖焊**：0.8mm 间距极为密集，烙铁手工拖焊极易导致引脚间微细锡桥短路；且烙铁头长时间高温接触极易烫坏 FPC 柔性聚酰亚胺薄膜基底，造成排线起泡变形或焊盘剥离报废。
* **💡 新手极力推荐方案 —— 嘉立创 JLC SMT 贴片加工**：
  * 如果你不擅长密脚手工焊接，或者手头没有恒温加热台/热风枪等回流焊工具，**强烈建议在嘉立创（JLC）打样驱动板 PCB 时，直接勾选 JLC SMT 贴片加工服务**，由工厂自动化高精度贴片机代焊，免去手焊烦恼，焊点饱满平整，一次点亮良品率高！

---

### 2. ESP32-C3 SuperMini 与高压驱动板连线对照表 (8 线 SPI)

驱动板与 ESP32-C3 SuperMini 之间通过 8 根细跳线（推荐 30AWG 或 32AWG 耐高温硅胶线 / OK线）连接，引脚定义与底层硬件 SPI/GPIO 配置严格对应：

```mermaid
flowchart LR
    subgraph ESP32["ESP32-C3 SuperMini (主控开发板)"]
        direction TB
        E1["3.3 (3.3V 电源输出)"]
        E2["G (GND 系统总地)"]
        E3["6 (GPIO 6 / MOSI)"]
        E4["4 (GPIO 4 / SCK)"]
        E5["7 (GPIO 7 / CS)"]
        E6["1 (GPIO 1 / DC)"]
        E7["2 (GPIO 2 / RST)"]
        E8["10 (GPIO 10 / BUSY)"]
    end

    subgraph DRIVER["高压驱动板 (flamj0 转接驱动)"]
        direction TB
        D1["VCC (3.3V 逻辑/升压)"]
        D2["GND (参考总地)"]
        D3["DIN (SPI 数据接收)"]
        D4["SCK (SPI 时钟同步)"]
        D5["CS (片选低有效)"]
        D6["DC (数据/命令寄存器)"]
        D7["RST (外部复位)"]
        D8["BSY (Busy 状态输出)"]
    end

    E1 ==>|"3.3V 逻辑供电"| D1
    E2 ==>|"系统公共地"| D2
    E3 -->|"MOSI (数据传输)"| D3
    E4 -->|"SCK (8MHz 时钟)"| D4
    E5 -->|"CS (片选使能)"| D5
    E6 -->|"DC (数据/命令)"| D6
    E7 -->|"RST (硬件复位)"| D7
    E8 ---|"BUSY (状态检测回读)"| D8
```

| ESP32-C3 SuperMini 引脚 | 驱动板 (Driver Board) 引脚 | 信号名称 / 作用 | 信号流向 | 底层驱动与硬件逻辑说明 |
| :---: | :---: | :--- | :---: | :--- |
| **`3.3`** | **`VCC`** | 3.3V 逻辑与高压升压供电 | ESP32 → 驱动板 | 主控板载 3.3V LDO 稳压输出，为驱动板控制逻辑和升压储能电感供电 |
| **`G`** | **`GND`** | 系统参考地 | 共通 | 必须与系统总地回路保持极低阻抗连接 |
| **`6`** (GPIO 6) | **`DIN`** | SPI MOSI 数据输出 | ESP32 → 驱动板 | ESP32-C3 硬件 SPI2 (FSPI) 主机数据输出，传输寄存器命令与图片显存 |
| **`4`** (GPIO 4) | **`SCK`** | SPI SCLK 串行时钟 | ESP32 → 驱动板 | 硬件 SPI 串行时钟线 (固件配置为 8MHz 高速传输) |
| **`7`** (GPIO 7) | **`CS`** | 片选使能 (Chip Select) | ESP32 → 驱动板 | 低电平有效，选中屏幕驱动 IC 允许进行 SPI 通信 |
| **`1`** (GPIO 1) | **`DC`** | 数据/命令选择 (Data/Command)| ESP32 → 驱动板 | 低电平 = 传输命令寄存器地址；高电平 = 传输参数或显示显存 |
| **`2`** (GPIO 2) | **`RST`** | 硬件复位引脚 (Reset) | ESP32 → 驱动板 | 低电平产生硬件复位脉冲，唤醒或重置驱动 IC 初始状态 |
| **`10`** (GPIO 10) | **`BSY`** | 状态忙检测 (BUSY) | 驱动板 → ESP32 | 输入引脚 (内部弱上拉)；高电平 = 空闲就绪；低电平 = 升压或物理刷新中 |

> 📌 **飞线工艺建议**：跳线长度裁剪至 35~45mm 最佳，走线尽量平整贴合槽底。焊接完毕后建议使用少量 UV 绝缘绿油固化，或贴上耐高温 Kapton 绝缘胶带加固，防止外壳震动产生引脚短路。

---

### 3. TP4056 充电板、锂电池、滑动开关与主控供电回路

整机电源管理架构采用“独立充电管理 + 机械硬切断 + LDO 二次稳压”闭环设计：

```mermaid
flowchart TD
    subgraph BATT_MOD["🔋 电池端"]
        BAT["3.7V 聚合物锂电池<br>(带充放电保护板)"]
    end

    subgraph TP_MOD["⚡ 充电与管理板 (TP4056)"]
        TP_USB["侧面 Type-C 接口<br>(5V 充电源输入)"]
        TP_BP["B+ (电池正极)"]
        TP_BM["B- (电池负极)"]
        TP_OUTP["OUT+ (输出正极)"]
        TP_OUTM["OUT- (总地输出)"]
    end

    subgraph SW_MOD["🔘 机械硬切断开关"]
        SW["微型滑动开关<br>(SS12D00 / SS12F15)"]
    end

    subgraph MCU_MOD["💻 主控与核心系统 (ESP32-C3)"]
        MCU_VIN["5V / VIN (电源输入端)"]
        MCU_LDO["板载 3.3V LDO 降压"]
        MCU_GND["G (GND 系统总地)"]
        MCU_3V3["3.3V (系统主供电轨)"]
    end

    BAT -->|"红线 (+)"| TP_BP
    BAT -->|"黑线 (-)"| TP_BM
    TP_USB -.->|"插入充电器"| TP_MOD

    TP_OUTP -->|"3.7V~4.2V"| SW
    SW -->|"拨至 ON 闭合导通"| MCU_VIN
    MCU_VIN --> MCU_LDO
    MCU_LDO --> MCU_3V3

    TP_OUTM ==>|"系统总接地"| MCU_GND
```

#### 详细接线步骤：
1. **锂电池接入 TP4056**：
   - 锂电池红线（正极 `+`）焊接至 TP4056 的 **`B+`** 焊盘；
   - 锂电池黑线（负极 `-`）焊接至 TP4056 的 **`B-`** 焊盘。
2. **系统总接地**：
   - 将 TP4056 的 **`OUT-`** 焊盘直接焊接至 ESP32-C3 SuperMini 的 **`G` (GND)** 引脚。
3. **总电源开关控制**：
   - 从 TP4056 的 **`OUT+`** 焊盘引出一根细线，焊接至微型滑动开关（SS12D00 / SS12F15）的**中心公共引脚**（Pin 2）；
   - 从滑动开关的**常开引脚**（拨向 `|` 侧导通的引脚，Pin 1 或 Pin 3）引出一根细线，焊接至 ESP32-C3 SuperMini 的 **`5V` (VBUS/VIN)** 引脚。
4. **工作逻辑与安全性**：
   - **机械硬切断**：开关拨至 `O`（断开）时，主控与墨水屏驱动芯片彻底断电，静态待机电流为纯物理 **0 μA**，即便长期闲置数年也不会亏电损坏电池。
   - **独立充电逻辑**：当插入侧边 TP4056 Type-C 充电线时，无论电源开关处于开（ON）还是关（OFF）状态，TP4056 都会安全地为锂电池进行恒流-恒压充电，红灯常亮表示充电中，蓝灯/绿灯常亮表示已充满。
   - **双 Type-C 职责分明**：
     * **侧面 Type-C (TP4056)**：日常充电源接口，支持 5V/1A 安全充电；
     * **顶部 Type-C (ESP32-C3)**：开发固件烧录、串口日志调试与 WebUSB 直连接口。

---

### 4. ⚡ 上电前检测与防翻车清单 (Checklist)

在拧紧螺丝盖上后盖之前，**务必执行以下电气检查**：
1. **万用表蜂鸣档测短路**：
   - 测量 ESP32-C3 的 `3.3` 与 `G` 之间是否短路（阻值应 > 1kΩ，蜂鸣器不应长鸣）；
   - 测量 ESP32-C3 的 `5V` 与 `G` 之间是否短路；
   - 测量电池 `B+` 与 `B-` 是否有反接或虚焊。
2. **首次通电测试**：
   - 拨动滑动开关至 `|` (ON)，观察 ESP32-C3 板载蓝色/红色电源指示灯是否点亮；
   - 此时 ESP32-C3 启动并发射 `EPD-Display` Wi-Fi AP 与蓝牙广播，屏幕会执行一次出厂/上电初始化刷新。若屏幕能正常完成黑白红黄全刷且无花屏条纹，说明 24-Pin FPC 与 8 线 SPI 接线 100% 正确！
3. **绝缘隔离**：
   - 在电池表面贴一层耐高温 Kapton 绝缘胶带，防止电池金属铝塑壳与 ESP32-C3 或驱动板背面的凸出焊点摩擦刺破短路。

---

## 🔧 v1 分体手焊装配步骤示意 (`3d_models/v1_legacy/`)

1. **热熔螺母安装**:
   - 取 8 颗 M2 铜螺母（外径 3.2mm，高 3.0~3.5mm），使用电烙铁压头（温度 260~280℃）分别垂直压入 `3d_models/v1_legacy/case_front.stl` 背面的 4 个定位孔与 `3d_models/v1_legacy/case_middle.stl` 背面的 4 个沉孔座，轻压热熔至与塑料表面平齐。
2. **安装保护视窗与墨水屏**:
   - 依据 `3d_models/v1_legacy/acrylic_template.stl` 切割好 91.0×64.0×1.5mm 的透明亚克力板，嵌入口框内；
   - 按照前文工艺完成墨水屏 24-Pin FPC 与高压驱动板的贴片焊接；
   - 将 3.98" 墨水屏正面四周贴好 0.3mm 超薄双面胶（9448A 或 VHB），滑入中框开槽，居中粘合在中框正面；
   - 将驱动板 FPC 背面贴好双面胶粘合在限位槽内。
3. **电气焊接与中框组件安装**:
   - 参照【电气接线与焊接工艺指南】，用细飞线完成 ESP32-C3、驱动板、TP4056、微型滑动开关与锂电池的全部焊线；
   - 将微型滑动开关卡入中框顶部开关位，同时将 3D 打印推钮 `3d_models/v1_legacy/switch_cap.stl` 套在开关手柄上；
   - 固定 ESP32-C3 SuperMini 与 TP4056 充电板，背面贴好薄双面胶卡入限位槽并粘合，确保两个 Type-C 接口分别居中露出；
   - 用万用表排查短路后，拨开开关完成首次上电亮屏测试。
4. **NFC 贴片与磁铁装配**:
   - 中框正面中心凹槽粘贴第 1 枚 NTAG216 NFC 贴片；
   - 后盖排线侧半边中心凹槽粘贴第 2 枚抗金属 NTAG216 NFC 贴片；
   - 后盖内侧 4 个沉孔内分别压入 4 颗 N52 强力磁铁（6.0×1.2mm），可用少量 UV 胶或瞬干胶固定。
5. **合盖紧固**:
   - 将后盖对齐中框，确保滑动推钮防脱卡块嵌入后盖限位槽内；
   - 从中框正面拧入 4 颗 M2×6mm 螺丝固定前盖与中框；
   - 从后盖正面沉孔拧入 4 颗 M2×8~10mm 沉头机械螺丝锁紧中框完成总装。

