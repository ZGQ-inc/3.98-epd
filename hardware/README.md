# 3D 打印外壳与硬件结构设计指南 (Hardware & Enclosure)

本目录包含 **3.98 英寸四色电子墨水屏随身伴侣 (`SlimBadge-C6`)** 的全部 PCB/FPC KiCad 工程、生产用 Gerber/BOM/CPL、V2.8 即用型 3D 打印外壳 STL (`stl/`)、CAD 源码与历史 v1 归档 (`3d_models/`)。

---

## 📁 目录结构说明

```text
hardware/
├── README.md                   # 本指南（目录索引、3D 打印参数、历史 v1 接线及组装）
├── BOM.md                      # v2 硬件物料清单与 Pro / Std / Lite 差异对照
├── pcb_pro/                    # SlimBadge-C6 Pro 旗舰顶配版 (4 层主板 + .epro2 + Gerber_PCB_pro.zip)
├── pcb_std/                    # SlimBadge-C6 Standard 标准版 (国产平替全功能 + Gerber_PCB_std.zip)
├── pcb_lite/                   # SlimBadge-C6 Lite 极致精简版 (裁剪传感/TF/NFC + Gerber_PCB_lite.zip)
├── nfc_fpc/                    # 独立 2 层 NFC 天线 FPC 软板 (62.0 × 44.0 × 0.12mm + .epro2 + U_KEY NTAG216)
├── stl/                        # 🎯 独立即打 V2.8 水密 STL (平放 Z>=0，共 7 个零件)
│   ├── case_front_0.7glass.stl # 0.7mm 强化玻璃视窗专用窄边前框 (带下沉传感器光窗与 LED1 导光孔)
│   ├── case_middle_L_frame.stl # 一体 L 形中框主体 (侧边隐藏挂绳孔、双 Type-C/TF 开口)
│   ├── case_back_slim.stl      # 超薄磁吸后盖 (4 沉头磁铁避让位 + 后盖导光安装位)
│   ├── button_cap_sw2.stl      # 圆润弧顶 SW2 功能按键帽
│   ├── switch_cap_slim.stl     # 圆润微型防脱落电源滑动推钮
│   ├── light_pipe_front_led1.stl # 正面 LED1 (SK6805) 透明 PETG 导光柱
│   └── light_pipe_rear_leds.stl  # 背面三颗状态灯透明 PETG 一体三柱导光柱
├── 3d_models/                  # V2.8 MultiPart 3MF / OpenSCAD 源码 / 预览模型 / v1 历史归档
│   ├── SlimBadge_C6_MultiPart.3mf
│   ├── epd_case_v2.scad
│   ├── assembly/               # 装配坐标对齐参考 STL
│   ├── preview/                # 整机/爆炸预览 STL
│   └── v1_legacy/              # v1 分体开发板方案旧版 STL、3MF、SCAD 与 BOM_v1.md
├── renders/                    # 高清 PCB / NFC FPC 3D 硬件渲染图
└── fpc_adapter/                # 屏幕供应商 0.8mm 转 0.5mm 45° 辅助转接板归档资料 (含 EasyEDA Pro 导入包)
```

> ⚠️ **关于转接板作废归档说明**：  
> 原自制 45° FPC 转接排线工程仅完成物理引脚间距转换（0.8mm 转 0.5mm），而 3.98" 四色屏（`SE0398NZ07`）需要高达 +22V / -20V / +15V 物理驱动偏压，普通驱动板无法正常工作。因此自制转接板已归档至 [`fpc_adapter/`](fpc_adapter/)，新版整机推荐使用自带完整高压升压电路的 [`pcb_pro/`](pcb_pro/README.md) / [`pcb_std/`](pcb_std/README.md) / [`pcb_lite/`](pcb_lite/README.md)，分体手焊方案可参考立创开源硬件平台 [@flamj0 的墨水屏 FPC 转接板](https://oshwhub.com/flamj0/mo-shui-ping-fpc-zhuan-jie-ban)。

---

## 🖨️ V2.8 主线外壳 3D 打印参数推荐 ([`hardware/stl/`](stl/))

| 打印部件 | 尺寸 (`X × Y × Z mm`) | 推荐层高 | 填充率 | 支撑设置 | 推荐材料与打印方向 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| [`case_front_0.7glass.stl`](stl/case_front_0.7glass.stl) | `103.0 × 74.0 × 1.6` | 0.12 - 0.16 mm | 100% | 无需支撑 | PETG / PLA+ / 树脂；正面朝下贴紧纹理 PEI 板 |
| [`case_middle_L_frame.stl`](stl/case_middle_L_frame.stl) | `103.0 × 74.0 × 4.0` | 0.12 - 0.16 mm | 100% | 局部轻支撑 | PETG / ABS / 树脂；底面平放，顶部开孔少量树状支撑 |
| [`case_back_slim.stl`](stl/case_back_slim.stl) | `103.0 × 74.0 × 2.95` | 0.12 - 0.16 mm | 100% | 无需支撑 | PETG / PLA+ / 树脂；外背面朝下平放 |
| [`switch_cap_slim.stl`](stl/switch_cap_slim.stl) / [`button_cap_sw2.stl`](stl/button_cap_sw2.stl) | `9.8×3.05×5.14` / `9.9×2.87×3.35` | 0.08 - 0.12 mm | 100% | 无需支撑 | PETG / 高韧性树脂；直接按预设平放方向打印 |
| [`light_pipe_front_led1.stl`](stl/light_pipe_front_led1.stl) / [`light_pipe_rear_leds.stl`](stl/light_pipe_rear_leds.stl) | `3.2×3.2×1.53` / `4.4×10.8×2.78` | 0.08 - 0.12 mm | 100% (无气隙) | 无需支撑 | **须使用透明 PETG** 打印，卡入对应指示灯位；`LTR-303ALS-01` 光照窗口为纯下沉斜坡不装导光柱 |

> 若打印 **v1 历史分体方案外壳**（`3d_models/v1_legacy/case_front.stl` 等，尺寸 103×74×11mm 搭配 1.5mm 亚克力视窗），可同样采用外表面朝下、0.12–0.16 mm 层高与 100% 填充，按下方 v1 飞线及组装步骤制作。

---

## 🏭 嘉立创 PCB / FPC 打样与省钱下单指南 (JLCPCB / JLCEDA Ordering Guide)

> [!TIP]
> **用 `.epro2` 领 EDA 优惠券 vs 直接传 Gerber ZIP**
>
> 直接上传第三方 KiCad `Gerber_PCB_*.zip` 到嘉立创下单会提示 **`-27（非 EDA 设计文件）`**，无法使用 EDA 免费打样券 / FPC 0 元体验券。目前 **`pcb_pro`** ([`epd_c6_slimbadge_pro.epro2`](pcb_pro/epd_c6_slimbadge_pro.epro2)) 与 **`nfc_fpc`** ([`nfc_antenna_fpc.epro2`](nfc_fpc/nfc_antenna_fpc.epro2)) 已在嘉立创 EDA 专业版工程中完成全量审计与修复，可直接打开并一键领券下单；**`pcb_std` / `pcb_lite`** 可上传 `Gerber_PCB_*.zip` 打样或从各自目录的 KiCad `.zip` 导入。

### 1. 4 层主控板下单参数（`pcb_pro` / `pcb_std` / `pcb_lite`）

| 参数项 | 推荐选项 | 说明 / 省钱避坑 |
| :--- | :--- | :--- |
| **EDA 工程 / Gerber** | [`epd_c6_slimbadge_pro.epro2`](pcb_pro/epd_c6_slimbadge_pro.epro2) 或 `Gerber_PCB_{pro,std,lite}.zip` | Pro 版 `.epro2` 已补齐 `SW1 (MSK12C02)` 两颗 `0.85 mm` NPTH 定位孔，并将 `TP1..TP6`、`PAD_BAT1..2`、`J_EPD1` 裸焊盘移出 BOM |
| **板子层数 / 尺寸** | **4 层**（`99.0 × 62.0 mm`） | 满足 `< 100×100 mm` 4 层免费券尺寸上限；层序 `F.Cu / In1.Cu(GND) / In2.Cu(PWR) / B.Cu` |
| **层压顺序 / 结构** | **我的文件中已有层压顺序** · **`JLC04081H-7628 (免费)`** | 免费 `0.8 mm` 板厚阻抗层压结构 |
| **成品板厚** | **`0.8 mm`** | ⚠️ 必须选 `0.8 mm` 以匹配 V2.8 超薄中框装配公差 |
| **最小孔径 / 外径** | **`0.3mm (免费) (外径 0.4/0.45)`** | V2.8 全系列 (`Pro/Std/Lite`) 过孔已统一升级为 `0.30 mm` 钻孔（`0.55 mm` 外径）；⚠️ **切勿误选 `0.25mm`**，否则系统会强制加收高难度工艺费与「四线低阻全部测试」费 |
| **焊盘喷镀** | **`无铅 OSP (免费)`** / **`有铅喷锡 (免费)`** / **`沉金 (ENIG)`** | `无铅 OSP (免费)` 最省钱；因主板边缘带 `J_EPD1` 0.8mm 24P 屏幕焊接金手指，若配合 `.epro2` + EDA 沉金优惠券则推荐 `沉金 (ENIG)`（防氧化、更易平整回流焊） |
| **SMT 贴片** | 对应版本 `BOM_JLCSMT_*.csv` + `CPL_JLCSMT_*.csv` | 推荐使用 `Pro` 或国产高性价比 `Std`（含全部功能且物料更便宜） |

### 2. 2 层 NFC 天线 FPC 下单参数（`nfc_fpc/nfc_antenna_fpc.epro2`）

| 参数项 | 推荐选项 | 说明 / 省钱避坑 |
| :--- | :--- | :--- |
| **EDA 工程** | [`nfc_antenna_fpc.epro2`](nfc_fpc/nfc_antenna_fpc.epro2) | 已将原本误放在普通图层 `77` 的尾部补强迁移至官方 **`Top Stiffener Layer` (Layer 58, `0.20mm Polyimide`)**（对应 `J_COIL` 金手指位于 Bottom 层）、将基材从 `FR4` 更正为 **`Polyimide` (`0.12 mm`)** 并排除 `J_COIL` 金手指进 BOM |
| **工艺 / 层数 / 数量** | **FPC 软板 · 2 层 · `5 片`** | ⚠️ **务必选 `5 片`**：实测选 `20 片` 会失去体验券资格并叠加 `喷镀费 ¥105.46 + 板费 ¥39.28 = ¥144.74`；打开 `.epro2` 选 `5 片` 可叠加 **`FPC 1-2 层 5 片 0 元体验券 / 免费券`** |
| **基材 / 板厚 / 铜厚** | **Polyimide · `0.12 mm` · `1/3 oz`** | `.epro2` 叠层 `0.018 + 0.084 + 0.018 = 0.120 mm`；`1/3 oz` 为免费常规铜厚 |
| **覆盖膜颜色** | **黄色 (Amber)** 或黑色 PI | 仅开窗露出 Bottom 侧 4P 金手指与 Top 侧 `U_KEY` 双焊盘 |
| **补强（关键）** | **仅金手指处 `0.20 mm` PI 聚酰亚胺补强** | 补强尺寸 `2.50 × 3.50 mm` 已设置于 `Top Stiffener Layer`，压合后尾部总厚约 `0.32 mm` 刚好锁紧主板 `J_NFC1` 0.5mm 翻盖座 |
| **表面处理 / SMT** | **`ENIG 沉金`** · 手工自焊 `U_KEY` | 立创基础库暂无 `NTAG216` (`DFN-2 1.2×0.8mm`)，贴片下单时建议取消 `U_KEY` 或仅空板打样后自行焊接 |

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

