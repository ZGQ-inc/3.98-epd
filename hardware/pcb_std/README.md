# SlimBadge-C6 Standard 标准版 (全功能平衡)

## 1. 版本定位与成本
- **定位**：全功能平衡版，支持 NFC 交互、RTC 极低功耗待机、IMU 计步/姿态唤醒、MicroSD/TF 卡扩展与电量精确监控。
- **BOM 器件数**：40 项 (主板) + 1 项 (FPC NFC 天线)。
- **单套预估成本**：约 ¥84.19。

## 2. 关键硬件变更说明
1. **移除 CH224K PD 诱骗芯片**：
   - 采用标准 5.1k CC 下拉，直接从 USB Type-C 端口安全取电 5V，彻底消除 9V 降压带来的发热与电容耐压隐患。
2. **新增侧按微动轻触按键 (SW2)**：
   - 采用标准超薄侧按轻触开关 `SW_SPST_B3U-3000P`（LCSC: `C963349`），放置于板边顶部 ($X=13.5, Y=1.7$)。
   - 按键轴心沿 PCB 水平外沿突出 0.25mm，适配外壳侧壁开孔，实现真正的**侧边按压（侧按）**。
   - 信号直连 `GPIO9`，支持一键刷机下载与用户自定义功能（切页/休眠/背光）。
3. **新增 6 位镀金调试测试焊盘矩阵 (TP1 ~ TP6)**：
   - 利用原 CH224K 区域布局 6 个 1.2mm 镀金测试点：`VBUS`、`3V3`、`BAT`、`BOOT` 及双 `GND`，外围标注清晰丝印，便于出厂测试与探针测试。
4. **主控与国产 Pin-to-Pin 优化选型（已核对立创实时现货与数据手册引脚定义）**：
   - `U1` 主控模组：`ESP32-C6-MINI-1-H4`（`4MB Flash / -40~105℃`，`C6553337`，Pin-to-Pin 兼容 85℃ 版 `-N4` `C5736265`）
   - `U12` Flash：`GD25Q128ESIGR`（兆易创新 `SOP-8-208mil`，`C2928891`，替代已停售 `XT25F128BSSIGU`）
   - `U9` RTC：`BM8563EHA`（捷茂微 `TSSOP-8`，`C21390375`，修正原无效编码 `C194063`）
   - `U7` 温湿度：`GXHT40AD`（中科银河芯 `DFN-4`，`C48887140`）
   - `U8` 环境光强：`LTR-303ALS-01`（LITEON 光宝 `DFN-6 2×2mm`，`C364577`，I2C `0x29`）
   - `U2` USB ESD：`USBLC6-2SC6`（UMW 友台 `SOT-23-6`，`C2687116`，已核对 `Pin2=GND, Pin5=VBUS` 完全兼容）
   - `R12` 采样电阻：`FRC0603F2R20TS`（富捷 `0603 2.2Ω`，`C2907006`）

## 3. 生产文件
- PCB: [`epd_c6_slimbadge_std.kicad_pcb`](epd_c6_slimbadge_std.kicad_pcb)
- SCH: [`epd_c6_slimbadge_std.kicad_sch`](epd_c6_slimbadge_std.kicad_sch)
- SMT BOM (嘉立创 SMT): [`BOM_JLCSMT_SlimBadge_C6_std.csv`](BOM_JLCSMT_SlimBadge_C6_std.csv)
- SZLCSC BOM (立创配单 / 手焊采购): [`BOM_SZLCSC_SlimBadge_C6_std.csv`](BOM_SZLCSC_SlimBadge_C6_std.csv)（UTF-8 BOM 编码）
- CPL: [`CPL_JLCSMT_SlimBadge_C6_std.csv`](CPL_JLCSMT_SlimBadge_C6_std.csv)
