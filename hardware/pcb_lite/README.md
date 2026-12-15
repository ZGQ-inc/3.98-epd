# SlimBadge-C6 Lite 极简版 (Rev 2.2 高性价比)

## 1. 版本定位
- **定位**：低成本、极简硬件架构，保留核心墨水屏显示、`ESP32-C6` Wi-Fi 6 / BLE 无线控制、基础锂电快充、`AW9523B` 扩展与五指示灯（`LED1~LED5`），裁剪环境/运动/RTC/NFC/TF 等高阶传感与声震外设。
- **BOM 器件数**：**36 行物料 / 83 颗贴片器件**（`CPL` 83 颗 1:1 对齐）。

## 2. Rev 2.2 关键硬件变更说明
1. **移除 CH224K PD 诱骗芯片并统一板上 Type-C (`J1 → C393939`)**：
   - 标配 USB Type-C `5.1k` CC 下拉电阻与完整平直 PCB 顶边，兼容常规 5V 电源；搭配 `SY6970QCC`（`0x6A`）+ `R13=1kΩ` 关机安全限流、`C18/C19/C24 = 10µF 25V (C96446)`、`R5=100kΩ (C25741)` 与独立 `P-MOS`（`VCC_EPD` / `RGB_VDD`）深睡断电控制。
2. **双侧按微动 (`SW2 / SW3 → TSC4A`) + 现货拨动开关 (`SW1 → MSK12C02`) + 硬件复位 (`SW4`)**：
   - `SW2` (`GPIO9 BOOT`) 通过 `D2` (`BAT54WS`) 与 `I2C_SCL` 解耦并接 `LP_IO3`；新增 `SW3` (`LP_IO4`) 与左上角超薄硬件复位键 `SW4` (`GT-TC024S-H0060-L1` `C963197`)；`SW1` 还原现货 **`MSK12C02` (`C431540`)**（外壳公差适配 `1.0–1.5 mm` 拨柄）。
3. **8 位背面镀金调试测试焊盘矩阵 (`TP1 ~ TP8`)**：
   - 背面 `B.Cu` 提供 `TP1(VBUS)`、`TP2(GND)`、`TP3(3V3)`、`TP4(GND)`、`TP5(BAT)`、`TP6(BOOT / GPIO9)` 以及 `TP7(UART0_TX / GPIO16)`、`TP8(UART0_RX / GPIO17)`。
4. **主控与精简配置**：
   - `U1` 主控模组选用宽温版 **`ESP32-C6-MINI-1-H4`** (`4MB / -40~105℃`, `C6553337`)；
   - 保留 `AW9523BTQR` (`0x5B`, `C148077`)、`LED1~LED5`（含 C 口旁白/蓝/红/绿辅助灯与关机充电红绿灯）；裁剪 `U6~U10`、`U12`、`Y1`、`J_NFC1`、`J_TF1`、`BZ1`、`M1` 与 `D_RTC`。
   - **验证结果**：与 `Pro` 版共用经 KiCad 10 + FreeRouting 校验通过的 4 层布线，实测 **`DRC Violations=0 / Parity=0 / Unconnected=0 / ERC Errors=0`**（仅含内嵌库差异 Warning）。

## 3. 生产文件
- KiCad 10 工程: [`epd_c6_slimbadge_lite.kicad_pcb`](epd_c6_slimbadge_lite.kicad_pcb) · [`epd_c6_slimbadge_lite.kicad_sch`](epd_c6_slimbadge_lite.kicad_sch) · [`epd_c6_slimbadge_lite.kicad_pro`](epd_c6_slimbadge_lite.kicad_pro)
- Gerber 生产包: [`Gerber_PCB_lite.zip`](Gerber_PCB_lite.zip)（14 文件完整 Gerber + 钻孔）
- EasyEDA Pro 导入包: [`../eda_pro/epd_c6_slimbadge_lite_EasyEDA_Pro_Import.zip`](../eda_pro/epd_c6_slimbadge_lite_EasyEDA_Pro_Import.zip)（KiCad 8 清洗兼容包，立创导入 **`SCH ERC=0 / DRC Unconn=0, Errors=0`**）
- SMT BOM (嘉立创 SMT): [`BOM_JLCSMT_SlimBadge_C6_lite.csv`](BOM_JLCSMT_SlimBadge_C6_lite.csv)
- SZLCSC BOM (立创配单 / 手焊采购): [`BOM_SZLCSC_SlimBadge_C6_lite.csv`](BOM_SZLCSC_SlimBadge_C6_lite.csv)（UTF-8 with BOM 编码）
- CPL: [`CPL_JLCSMT_SlimBadge_C6_lite.csv`](CPL_JLCSMT_SlimBadge_C6_lite.csv)
