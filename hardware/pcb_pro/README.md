# SlimBadge-C6 Pro 纯国产全功能旗舰版

## 1. 版本定位
- **定位**：旗舰版，保留 **`ESP32-C6-MINI-1-H8`** (8MB/-40~105℃) 与完整全传感器配置，并将传感器、自弹 TF 卡槽、NFC、Flash、RTC、晶振、ESD、MOS 与侧按开关全面升级为**低成本纯国产现货方案**。
- **BOM 器件数**：41 项 (主板) + 1 项 (FPC NFC 天线)。

## 2. 关键硬件变更说明
1. **移除 CH224K PD 诱骗芯片**：
   - 全系统一取消诱骗升压，USB Type-C 标准 5V 输入直供系统，同步降压充电机效率提升至 94%+，发热降低 60% 以上。
2. **侧按微动轻触按键 (SW2 → 首韩 `TSC4A` `C2906284`)**：
   - 将原 `B3U-3000P` (`C963349`) 切换为国产无柱侧按 **`TSC4A 160gf-WZ 016`** (`C2906284`)，待下周同步重画封装并避让 `C16`。
3. **新增 6 位镀金调试测试焊盘矩阵 (TP1 ~ TP6)**：
   - 布局 6 个 1.2mm 镀金测试点：`VBUS`、`3V3`、`BAT`、`BOOT` 及双 `GND`。
4. **核心纯国产选型切换（BOM 已更新，PCB 待下周同步）**：
   - `J_TF1` 自弹 Push-Push 卡槽：`503398-1892` → 金比莱 **`JBL-102316832`** (`C53190331`, `H=1.25mm`)；
   - `U10` NFC：`ST25DV04K` → 福芯微 **`FSV8023`** (`C19192099`, 配 `C_NFC 22pF` `C1555`)；
   - `U7` 温湿度：`SHT40` → 西博臣 **`CHT40MEMS`** (`C54305346`)；`U8` 环境光：`LTR-303ALS-01` (`C364577`)；`U12`：`GD25Q128ESIGR` (`C2928891`)；`U9/Y1`：`BM8563EHA` (`C21390375`) + `3K32.768XQ` (`C19723454`)；`U2/Q1`：`UMW USBLC6/AO3400A`；具体封装改版见 [`../PCB_TODO.md`](../PCB_TODO.md)。

## 3. 生产文件
- PCB: `epd_c6_slimbadge_pro.kicad_pcb`
- SCH: `epd_c6_slimbadge_pro.kicad_sch`
- EasyEDA Pro 工程: [`epd_c6_slimbadge_pro.epro2`](epd_c6_slimbadge_pro.epro2)（下周按 [`../PCB_TODO.md`](../PCB_TODO.md) 完成 PCB 新封装改版后再导出同步，暂勿直接用于旧版打样）
- SMT BOM (嘉立创 SMT): [`BOM_JLCSMT_SlimBadge_C6_pro.csv`](BOM_JLCSMT_SlimBadge_C6_pro.csv)（已切换 **`JBL-102316832` `C53190331`**、**`FSV8023` `C19192099`**、**`CHT40MEMS` `C54305346`**、**`TSC4A` `C2906284`**、**`GD25Q128ESIGR` `C2928891`** 等全纯国产现货；保留 `ESP32-C6-MINI-1-H8` `C42403058`）
- SZLCSC BOM (立创配单 / 手焊采购): [`BOM_SZLCSC_SlimBadge_C6_pro.csv`](BOM_SZLCSC_SlimBadge_C6_pro.csv)（UTF-8 BOM 编码，可直接上传立创 BOM 工具零报错全匹配）
- CPL: [`CPL_JLCSMT_SlimBadge_C6_pro.csv`](CPL_JLCSMT_SlimBadge_C6_pro.csv)
