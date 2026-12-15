# SlimBadge-C6 Pro 纯国产全功能旗舰版 (Rev 2.2)

## 1. 版本定位
- **定位**：旗舰版，保留 **`ESP32-C6-MINI-1-H8`** (`8MB Flash / -40~105℃`, `C42403058`) 与完整全传感器配置，并将侧按、自弹 TF 卡座、蜂鸣器、NFC、Flash、RTC、晶振、ESD、MOS、I/O 扩展与辅助灯全面升级为**低成本现货方案**。
- **BOM 器件数**：立创配单 **`BOM_SZLCSC` 为 49 行 / 120 颗**（含飞线手焊 `M1` 震动马达）；嘉立创 SMT **`BOM_JLCSMT` 为 49 行 / 120 颗**，**`CPL` 为 119 颗**（排除飞线手焊 `M1`，贴片项 119:119 精确对齐）。

## 2. Rev 2.2 关键硬件特性（已定稿并全绿验证）
1. **直驱 USB Type-C 板上卧贴 (`J1 → C393939`)**：
   - 取消 CH224K 诱骗芯片与 PCB 沉板缺口，恢复完整平直顶边；`5V` 直供 **`SY6970QCC`** (`U4`, I²C **`0x6A`**)，配 `R13 = 1kΩ` 关机安全限流与 `C18/C19/C24 = 10µF 25V (C96446)`。
   - **可选 `TH1` 说明**：默认 `R_TS_PU=10kΩ` + `R14=10kΩ`（`50.0% VREGN` 常温窗）；**`TH1` 须保持 DNP**（若焊接 `10k` NTC 需同步更换 `R_TS_PU=5.1kΩ` / `R14=30kΩ`）。
   - `C22` 自举电容复用 `0.1µF (C1525)`（较典型 `47nF` 兼容且精简一行 BOM）。
2. **`LP_IO` 全唤醒重映射、双侧键解耦与开关还原 (`SW1 → MSK12C02`)**：
   - 侧按功能键为双 **`TSC4A 160gf-WZ 016`** (`C2906284`)，通过 `D2 (BAT54WS)` 将 `SW2` (`GPIO9 BOOT`) 与 `I2C_SCL` (`GPIO14`) 解耦；全部唤醒源 (`RTC_INT / IMU_INT / NFC_GPO / SW2_WAKE / SW3 / CHG_INT`) 位于 `LP_IO0..5`（已与 [`src/c6/src/pins.rs`](../../src/c6/src/pins.rs) 同步）。
   - `SW1` 还原现货 **`MSK12C02`** (`C431540`)，外壳滑帽与槽位适配 `1.0–1.5 mm` 拨柄公差；左上翼保留 **`GT-TC024S-H0060-L1`** (`C963197`) 硬件复位按键 (`SW4`)。
3. **`AW9523BTQR` (`U11`, `0x5B`, `C148077`) 扩展与独立四色辅助灯 (`LED2~LED5`)**：
   - 红 (`LED2 GL0603UR01`) / 绿 (`LED3 NCD0603G1`) / 白 (`LED4 NCD0603W1`) / 蓝 (`LED5 NCD0603B1`, `C84266`) 置于 `J1` Type-C 口旁；`SW1=OFF` 时由 `VBUS + SY6970 STAT` 自动控红/绿充电指示，开机可经 `AW9523 P0_3` 静音并控制蓝/白灯、马达及 `EPD/SD/RGB` 独立 `P-MOS` 门控。
4. **声震微提醒、常供 `VDD_RTC`、原厂规格书复核封装**：
   - 无源电磁蜂鸣器 **`BZ1 MLT-5020`** (`C94598`, `5.0×5.0×2.0 mm`, `4kHz / 12Ω`, `GPIO6 PWM`) + 币型震动马达焊盘 **`M1 LCM0720A3134F`** (`C2895081`, 贴装于 `J2` 旁，已移除 `PAD_BAT`)；
   - **`U10 NT3H2111W0FHKH`** (`C710403`, `XQFN-8 1.6×1.6 mm`, `0x55`, 内置 `Ci=50pF`，中心块禁焊，取消 `C_NFC` 与旧 `U_KEY`)；
   - **`U6 QMI8658A`** (`C3021082`, 实测 QST 原厂 4+3+4+3 **`Bosch_LGA-14_3x2.5mm_P0.5mm`**, `SA0=GND → 0x6B`)；
   - **`R5` 改为 `100kΩ (C25741)`** 以切断深睡关闭 `Q_SD` 时经 `DAT0` 的 TF 卡寄生漏电；
   - `U9 BM8563EHA` (`C21390375`, `0x51`) + `3K32.768XQ` (`C19723454`) 经 `D_RTC (BAV70 C68978)` 接常供 **`VDD_RTC`**；`U7 CHT40MEMS` (`C54305346`, `0x44`)、`U8 LTR-303ALS-01` (`C364577`, `0x29`)、`U12 GD25Q128ESIGR` (`C2928891`)、`J_TF1 JBL-102316832` (`C53190331`) 与背面 `TP1~TP8`（含 `UART0 TX0/RX0`）。
   - **I²C 地址表（零冲突）**：`0x29` LTR-303 · `0x44` CHT40MEMS · `0x51` BM8563 · `0x55` NT3H2111 · `0x5B` AW9523B · `0x6A` SY6970 · `0x6B` QMI8658A。
   - **验证结果**：KiCad 10 + FreeRouting 实测 **`DRC Violations=0 / Parity=0 / Unconnected=0 / ERC Errors=0`**（仅保留内嵌库差异 Warning）。

## 3. 生产文件
- KiCad 10 工程: [`epd_c6_slimbadge_pro.kicad_pcb`](epd_c6_slimbadge_pro.kicad_pcb) · [`epd_c6_slimbadge_pro.kicad_sch`](epd_c6_slimbadge_pro.kicad_sch) · [`epd_c6_slimbadge_pro.kicad_pro`](epd_c6_slimbadge_pro.kicad_pro)
- Gerber 生产包: [`Gerber_PCB_pro.zip`](Gerber_PCB_pro.zip)（14 文件完整 Gerber + 钻孔）
- EasyEDA Pro 直开工程: [`epd_c6_slimbadge_pro.epro2`](epd_c6_slimbadge_pro.epro2)（2026-12-16 新版：已同步最新背面丝印并完成 4 层铺铜重建，天线禁布区零侵入，可直接领券下单）；KiCad-8 兼容导入包见 [`../eda_pro/epd_c6_slimbadge_pro_EasyEDA_Pro_Import.zip`](../eda_pro/epd_c6_slimbadge_pro_EasyEDA_Pro_Import.zip)（**`SCH ERC=0 / DRC Unconn=0, Errors=0`**）
- SMT BOM (嘉立创 SMT): [`BOM_JLCSMT_SlimBadge_C6_pro.csv`](BOM_JLCSMT_SlimBadge_C6_pro.csv)（49 行 / 120 颗，下单时请跳过手焊 `M1`）
- SZLCSC BOM (立创配单 / 手焊采购): [`BOM_SZLCSC_SlimBadge_C6_pro.csv`](BOM_SZLCSC_SlimBadge_C6_pro.csv)（UTF-8 with BOM 编码）
- CPL: [`CPL_JLCSMT_SlimBadge_C6_pro.csv`](CPL_JLCSMT_SlimBadge_C6_pro.csv)（119 颗贴片坐标）
