# 3.98-EPD (SlimBadge C6) Rev 2.2 + V3.2 硬件改版规格与核对清单 (`PCB_TODO`)

> **当前状态**：✅ **PCB / NFC FPC / EasyEDA Pro 导入包 / BOM 与固件引脚映射全部验证全绿（2026-12-16）**。`pcb_pro`、`pcb_lite` 与 `nfc_fpc` 均达成 **`DRC Violations=0 / Parity=0 / Unconnected=0 / ERC Errors=0`**；V3.2 外壳已全部重算通过（9 个水密即打 STL + `SlimBadge_C6_MultiPart.3mf`）。仅剩实物打样装机后的人工测试项。
> **最新验证快照**：`pcb_pro`（`49 行 / 120 颗`, `CPL 119`）、`pcb_lite`（`36 行 / 83 颗`, `CPL 83`）各产出 14 文件 Gerber 与 KiCad-8 清洗兼容 EasyEDA Pro 导入包（`SCH ERC=0, DRC Unconn=0, Errors=0`）；`nfc_fpc`（0 SMT，干净 10 文件 Gerber，`L≈2.54µH / f0≈13.59MHz @ 54pF`）实测 **`Errors=0, Warnings=0, Unconn=0`**。

---

> **说明**：第 1~3 节为早期 Rev 2.2 改版记录（其中 `FSV8023`、`SK-3390A-L0`、`GSC4317YA`、`U_KEY` 随后已在第 4 节最终替换为 `NT3H2111W0FHKH`、`MSK12C02`、`MLT-5020` 与无源单线圈 FPC，请以第 4 节为准）。

## 1. 早期封装重构、电路连线与外壳联动核对（✅ 已完成并由第 4 节迭代定稿）

| 位号 | 改版选型 | 实际落地参数与验证记录 | 状态 |
| :--- | :--- | :--- | :---: |
| **`J_TF1`** | `Molex 503398-1892` → **`JBL-102316832`** (`C53190331`, 金比莱 Push-Push) | 已按 `TF027-001` 重建封装与网表，放置于 `(55.0, 7.65, 180°)`，本体净空禁过孔/裸铜；中框同步扩大槽位并加 Push-Push 弹出倒角（锁卡 `1.57mm` / 解锁弹出 `4.97mm`）。 | ✅ |
| **`U10`** | `ST25DV04K` → **`FSV8023`** (`C19192099`, 福芯微 DFN-8-EP `2×2mm`) | 已重建符号、封装与 `RF1/RF2 / Vout / FD(LP_IO2) / I2C(0x55)` 走线，置 `(65.0, 10.6)`，旁配 **`C_NFC = 22pF` (`C1555`)** 匹配谐振。 | ✅ |
| **`U7`** | `SHT40` → **`CHT40MEMS`** (`C54305346`, 西博臣 DFN-4 `1.5×1.5mm`) | 已按图 8 规范将 `B.Cu` 焊盘置于 `(-1.2, 52.0)`，中心禁铜留空并对准前框光窗。 | ✅ |
| **`SW2` / `SW3`** | `B3U-3000P` → 双 **`TSC4A 160gf-WZ 016`** (`C2906284`, 首韩无柱侧按) | `SW2` 置于 `(13.5, 1.65)`、`SW3` 置于 `(41.8, 1.65)`，避让周边阻容；外壳同步更新紧凑倒角按键帽 `button_cap_sw2.stl` / `button_cap_sw3.stl`。 | ✅ |

---

## 2. Pin-to-Pin 替代器件、3D STEP 模型与渲染同步（✅ 全部完成）

- [x] `U12`：`GD25Q128ESIGR` (`C2928891`, `SOP8-208mil`) 已从左上角迁至 `U1 / J_TF1` 附近 `(77.4, 11.4)` 并补 `R_FL_CS` `10kΩ` 上拉
- [x] `U9` / `Y1`：`BM8563EHA` (`C21390375`, `71.8, 10.6`) + `3K32.768XQ` (`C19723454`, `67.8, 5.4`) + `C_RTC1` (`22pF`)
- [x] `U2` / `Q*`：`USBLC6-2SC6` (`C2687116`)、UMW `AO3400A` (`C347475`) & `AO3401A` (`C347476`)
- [x] 自建 17 颗器件 3D STEP 模型（含 `C393939`、`JBL-102316832`、`SK-3390A-L0`、`TSC4A`、`GT-TC024S`、`GSC4317YA`、`CHT40MEMS`、`FSV8023`、`AW9523BTQR` 等）全部纳入渲染与 FreeCAD 实测干涉检查；丝印清除旧 `STD` 字样并生成 [`renders/`](renders/) 全部 12 张正反/空板/等轴渲染图

---

## 3. 结构、电源、外设与软件引脚核对项（✅ 全部完成）

1. **`J1` Type-C 统一改为常规板上卧贴 (`C393939`)**：✅ 已改用 `USB_C_Receptacle_GSwitch_C393939` (`26.0, 2.4`)，取消 PCB 顶边沉板缺口，恢复平直外形，同步调整 V3.2 中框开口与内侧压槽。
2. **补全测试点丝印与 `UART0` 焊盘 (`TP1~TP8`)**：✅ 修复丝印避让逻辑后，`TP1~TP6` 与新增 **`TP7 (TX0)` / `TP8 (RX0)`**、正反面引脚编号及 `U1/J_EPD1` 等丝印全部清晰无碰撞（Silkscreen Warnings = 0）。
3. **4 层覆铜与规则收严**：✅ 完成 `F.Cu / In1.Cu(GND) / In2.Cu(PWR) / B.Cu` 全层覆铜与缝合过孔（统一 `0.50/0.30 mm` 过孔，板边保留 `>=0.42 mm` native keepout）；FreeRouting 后 Pro / Lite 均达 0 错 0 未连线。
4. **`SW1` 改用 `1.0mm` 短柄开关 (`SK-3390A-L0` `C692483`)**：✅ 已更新封装并置于 `(74.0, 1.8)`，V3.2 `switch_cap_slim.stl` 尺寸同步收紧至 `6.60 × 2.85 × 4.29 mm` 并加防脱落倒角。
5. **常供 `VDD_RTC` 电源轨**：✅ 新增共阴极双硅开关管 `D_RTC (BAV70` `C68978`) 在 `BAT_RAW` 与 `VCC_3V3` 间自动切换为 `U9 (BM8563EHA)` 与 `C31` 常供电（关机 `SW1=OFF` 仍走时）；`R2/R3/R21` I2C 上拉留于 `VCC_3V3` 侧防倒灌。
6. **四色辅助灯 (`LED2~LED5`) 迁至 C 口旁 + PMIC 自动充电灯控**：✅ 保留正面 `LED1 (SK6805)`，将 `LED2(红)/LED3(绿)/LED4(白)/LED5(蓝 NCD0603B1)` 统一迁至 `J1` 旁水平排列 `(34.0..38.2, 3.8)`；关机 `SW1=OFF` 由 `VBUS + SY6970 STAT` 全自动控红/绿充电指示，开机可由 `AW9523 P0_3 (CHG_LED_OFF)` 关闭；同步升级一体 4 柱 `light_pipe_rear_leds.stl`。
7. **V3.2 外壳全向倒角与紧凑推钮/键帽**：✅ 前框/中框/后盖外棱增加 `0.55 mm` 防刮手倒角，`SW1/SW2/SW3` 键帽均大幅收窄并做倒角精修。
8. **硬件复位、声震微提醒、扩展器与门控补齐**：✅
   - 硬件复位：`SW4 GT-TC024S-H0060-L1` (`C963197`, `7.1, 60.0`) + 后框背侧复位小孔；
   - 蜂鸣器 & 马达：`BZ1 GSC4317YA` (`C255307`, `3.2, 56.2`, `GPIO6 PWM`) + 背面 3 声孔；`M1 LCM0720A3134F` (`C2895081`) 由 `AW9523 P0_2` 控；
   - `AW9523BTQR` (`U11`, `0x5B`, `19.0, 12.2`) 统一接管 `LED4/LED5` 调光、充电灯静音、`MOT_EN` 及 `VCC_EPD / VCC_SD / RGB_VDD` 深睡 `P-MOS` 断电门控；
   - `SY6970` `R13` 改 `1kΩ` 关机安全限流，并留可选 `TH1` `0402` NTC 焊盘。
9. **挂绳位改为右侧居中隐藏沙漏式锁销 (`lanyard_pin.stl`)**：✅ 拆除旧左侧 `X=-51.5` 双孔，迁至右侧壁中心 `(Case_X=+51.5, Y=0.0)` 对向 EPD 排线，内部对齐 `2.13epd` 沙漏锁销结构，与 `U1` 天线悬出窗、电池仓零干涉。
10. **核心高频/天线布局修正**：✅ `U12` Flash 已紧邻 `U1/J_TF1`；`U1` 东侧天线端净空对齐中框内嵌天线槽；`LED2~5` 已远离天线区。
11. **后壳新增带定位条 MagSafe 磁吸内槽 (`case_back_slim.stl`)**：✅ 按 `45/53mm` 公版环形磁铁（内槽 `ID=44.6mm, OD=53.6mm @ (-22.30, 0.00)`）+ 下方 `4.0mm` 间距竖向 `16.4×6.4mm` 定位条（`@ (+16.20, 0.00)`）设计，深 **`0.55mm`** 保留 **`0.45mm`（`≤0.50mm`）** 外壁，`U7/U8` 顶边朝手机上方留边 `2.40mm`（`≤3.0mm`）避让摄像头模组；4 颗 N52 磁铁沉孔已外移避开环区。
12. **`LP_IO` 唤醒、引脚解耦与固件映射同步**：✅ `SW2` (`GPIO9 BOOT`) 通过 `D2` 与 `I2C_SCL (GPIO14)` 解耦，全唤醒中断迁移至 `LP_IO0..5`，**[`src/c6/src/pins.rs`](../src/c6/src/pins.rs) 已完整同步至 Rev 2.2**。

---

## 4. 2026-12-14 本轮新改版与收尾核对（实时进度 TODO）

### 已完成 (`[x]`)
- [x] **`M1` 震动马达 3D 模型与贴装渲染**：`build_3d_components_398.py` 新增 `make_motor_lcm0720()` 导出 `Motor_LCM0720_C2895081.step/.wrl` 并挂载到 `M1`，渲染图已直观可见银白币型马达。
- [x] **`SW1` 拨动开关还原 `MSK12C02` (`C431540`) + `1.0–1.5mm` 外壳公差适配**：原理图/PCB/BOM 均已改回现货 `MSK12C02`（`Pin1=VCC_SYS_IN` 右 OFF/ON 丝印已对齐），`switch_cap_slim.stl` 与中/后壳槽位同步适配 `1.0mm–1.5mm` 拨柄公差。
- [x] **测试点迁往背面 (`B.Cu`) 并清零背面丝印压铜**：`TP1..TP8` 已迁至 `B.Cu` (`2×4` 网格)，`B.SilkS` 说明文字表已避让过孔与 `J1.SH1/SH2`、`PAD_BAT2`，`silk_over_copper` 从 `3` 降为 **`0`**。
- [x] **绿色阻焊渲染与外部评审工程加固**：修复 `pcbplotparams` 与 `--preset follow_plot_settings` 输出绿色阻焊 3D 渲染；完成 `U1` 天线 4 层禁铜/走线、铺铜内缩 `>=0.30mm`（至 `x=91.20`）、`U7` 4 层隔热禁铺铜、`C19`/`C24` 升级 `25V (C96446)`、`J1.SH3/SH4` 缩边至 `1.45mm`、`SY6970 (U4)` 加宽走线与过孔盖油 (`tenting yes`)。
- [x] **FreeRouting 内层锁定与双电源层孤岛缝合**：使用 `(circuit (use_layer F.Cu B.Cu))` 替代全板 `wire_keepout` 矩形，实测 **`GND_Plane=0, PWR_Plane=0`** 且允许自由打通孔换层；修复 KiCad 10 `GetTracks()` SWIG 多次迭代崩溃；新增 `VCC_3V3` 到 `In2.Cu` 自动补孔与角落 `GND` 孤岛（`0.48mm` 边距）缝合，**当前全板 `GND` 与 `VCC_3V3` 已达 0 未连线**；`J_EPD1` 奇偶引脚全部改向西侧宽敞区扇出、`LED2..5` 间距放宽并加逃逸引线。
- [x] **FreeCAD V3.2 外壳联合升级与 3D 零干涉验证**：前壳更新为 **`U8` 贴合遮光槽 + `LED1` 独立贴合光窗 + `U7` 朝南错位透气槽（`错位凹槽`）**；后盖更新为 **`LED2~5` 四路独立 `0.62mm` 遮光隔墙凹槽（配分离式 `light_pipe_rear_leds.stl` 适配滴胶密封防串光）** + MagSafe 内环中置 **`27×27×0.50mm` 内置廉价 NFC 贴片槽**；左上角 N52 磁铁迁至 `(+16.2, 13.5)` 避开 NFC 凹槽；全 9 件 STL `watertight=True` 且 **28 个实体零 3D 碰撞**（已核查 `comprehensive_v3_audit.png`）。

### 全部已完成 (`[x]`)
- [x] **振动马达 `M1` 维持 `LCM0720A3134F` (`C2895081`) 并贴装于 `J2` 旁 + 移除 `PAD_BAT` + 外壳压紧突起联动改造**：已完成 `sch_builder_398.py`、`fp_lib_398.py`、`build_398epd_pcbs.py`（`M1` 保留进 `BOM_JLCSMT`、剔除出 `CPL_JLCSMT`）、`build_clean_enclosure_freecad.py`（后盖加 `m1_boss` 压紧突起）并通过 FreeCAD 29 实体零干涉与 STL 水密性验证。
- [x] **蜂鸣器 `BZ1` 替换为爆款低价无源电磁式 `MLT-5020` (`C94598`, 江苏华能)**：已核原厂 PDF，完成原理图、PCB 封装与 `Buzzer_MLT5020_C94598.step/.wrl` 3D 模型生成与对齐，更新全套 BOM。
- [x] **NFC 芯片 `U10` 替换为 `NT3H2111W0FHKH` (`C710403`, NXP) + 取消 `U_KEY` (`NTAG216/213`) 线圈并重调 NFC FPC**：已核 NXP `NT3H2111_2211.pdf` Rev 3.6（`XQFN-8`, `0x55`, `Ci=50pF`, 中心块禁焊），取消 `C_NFC` 与旧 `U_KEY`；`nfc_antenna_fpc` 重构为 `B.Cu` 5T `56×32mm`（`L≈2.54µH, f0≈13.59MHz @ 54pF`, 0 SMT），已清理旧版 `Paste`/`Fab` 残留文件并实测 `Errors=0, Warnings=0, Unconn=0`（10 文件干净 Gerber）。
- [x] **芯片级原厂 PDF 终检与关键修复**：
  - `SY6970QCC` (`C5357542`)：核准固定地址 **`0x6A`** 与全部 QFN-24 引脚（`2/3/12/24=NC`, `R13=1kΩ`, `C18` 旋转 `270°` 就近接 `PMID`, `C22=0.1µF`, **`TH1` 须保持 DNP**）。
  - `QMI8658A` (`C3021082`)：修正为 QST 原厂 4+3+4+3 **`Bosch_LGA-14_3x2.5mm_P0.5mm`** 与 3D 模型，`SA0=GND → 0x6B`，`Pin 10=VCC_3V3`, `Pin 11=NC`。
  - `R5` 由 `1kΩ` 改为 **`100kΩ (C25741)`** 以消除深睡关闭 `Q_SD` 时 TF 卡 `DAT0` 寄生漏电；同步修正 `src/c6/src/{pins.rs,power/sy6970.rs,main.rs,bsp.rs}` 地址与注释。
- [x] **FreeRouting（6 线程）收敛 + `Pro` / `Lite` 双板全绿**：`epd_c6_slimbadge_pro.kicad_pcb` 与克隆布线后的 `epd_c6_slimbadge_lite.kicad_pcb` 均实测 **`DRC Violations=0 / Parity=0 / Unconnected=0 / ERC Errors=0`**，`M+`/`M-` 与 `TP1..TP8` 丝印清晰无碰撞，各生成 14 文件 Gerber。
- [x] **全工况网表级电气逻辑仿真**：解析 `pro`/`lite` `.kicad_pcb` 全网表，确认 7 颗 I²C 器件地址唯一零冲突（`0x29/0x44/0x51/0x55/0x5B/0x6A/0x6B`）、`Q_CHG_EN/INV/DIS/STAT_INV` 关机充/满与开机静音逻辑、`D_RTC` `VDD_RTC` 切换、`D2` 唤醒隔离、`D_BZ`/`D_MOT` 续流极性、`U11` `P1_0..P1_5` 与 `pins.rs` 1:1 对齐、USB CC `5.1kΩ` 下拉及 `TH1` DNP 约束全部通过。
- [x] **EasyEDA Pro KiCad-8 导入包、BOM/CPL 与全套文档同步**：已更新 `eda_pro/` 下 3 个导入包（`pro`/`lite`/`nfc_fpc`，全部 `ERC=0 / DRC Unconn=0, Errors=0`）、对齐 `BOM_SZLCSC` / `BOM_JLCSMT` / `CPL`（`Pro: 49/120, CPL 119`；`Lite: 36/83, CPL 83`；`NFC FPC: 0 SMT`）并更新 README/BOM/PRICE_REFERENCE。

---

## 5. 实物打样与装机后待人工验证项（实物收到后执行）

- [ ] **3D 打印装机公差**：实测 V3.2 `case_front/middle/back` 0.55mm 倒角握持手感、`0.7mm` 玻璃嵌入、`MSK12C02`（`1.0–1.5mm` 拨柄公差）推钮行程、`TSC4A` 侧键回弹、`MLT-5020` 背面声孔对齐与右侧 `lanyard_pin` 锁紧强度。
- [ ] **MagSafe 磁吸与 NFC 抗金属调谐**：实装 `45×53×0.5mm` 磁环 + `16×6mm` 定位条测试吸附手机摄像头避让，以及在 NFC FPC 背面贴 `0.10mm` 铁氧体吸波片后 `13.56MHz` 读卡谐振与灵敏度。
- [ ] **实板电气测验**：检查 `SW1=OFF` 下 `SY6970` 充电电流与红/绿指示自动切换、`BAV70` 关机 `VDD_RTC` 漏电流、`AW9523B` 关断外设后的整机深睡静态功耗、`BZ1` 蜂鸣音量及 4 色墨水屏刷新显示。
