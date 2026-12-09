# SlimBadge-C6 Pro 旗舰版 (极致性能与工业级选料)

## 1. 版本定位与成本
- **定位**：旗舰版，采用工业级低温漂器件、顶级传感器配置、高耐久开关与高容量 SPI Flash。
- **BOM 器件数**：40 项 (主板) + 1 项 (FPC NFC 天线)。
- **单套预估成本**：约 ¥125.53。

## 2. 关键硬件变更说明
1. **移除 CH224K PD 诱骗芯片**：
   - 全系统一取消诱骗升压，USB Type-C 标准 5V 输入直供系统，同步降压充电机效率提升至 94%+，发热降低 60% 以上。
2. **新增侧按微动轻触按键 (SW2)**：
   - 采用标准超薄侧按轻触开关 `SW_SPST_B3U-3000P`（LCSC: `C963349`），放置于板边顶部 ($X=13.5, Y=1.7$)。
   - 按键轴心向外侧水平延伸 0.25mm，实现真正的**侧边按压（侧按）**，适配外壳侧键装配。
   - 信号连通 `GPIO9`，支持 Bootloader 恢复与功能交互。
3. **新增 6 位镀金调试测试焊盘矩阵 (TP1 ~ TP6)**：
   - 布局 6 个 1.2mm 镀金测试点：`VBUS`、`3V3`、`BAT`、`BOOT` 及双 `GND`。
4. **板载 SPI Flash (U12) 3D 模型渲染**：
   - 绑定物理 SOIC-8 3D 模型，元器件实体在全角度 3D 图中均完整渲染。
5. **环境光传感全面切换 `LTR-303ALS-01` (`C364577`, I2C `0x29`)**：
   - `U8` 环境光强采用光宝 **`LTR-303ALS-01`**（`C364577`, DFN-6 `2×2mm`, I2C `0x29`, `9,153` 现货 / MOQ=1 / ~¥3.34），PCB 已同步采用 `0.65×0.30` `roundrect` 焊盘并悬空 Pin 2 `NC`。

## 3. 生产文件
- PCB: `epd_c6_slimbadge_pro.kicad_pcb`
- SCH: `epd_c6_slimbadge_pro.kicad_sch`
- EasyEDA Pro 工程: [`epd_c6_slimbadge_pro.epro2`](epd_c6_slimbadge_pro.epro2)（已补齐 `SW1 MSK12C02` 两颗 `0.85 mm` NPTH 定位孔、全板 `0.30 mm` 免费过孔并排除裸铜测试/直焊盘进 BOM，可直接在嘉立创 EDA 专业版打开领券下单）
- SMT BOM (嘉立创 SMT): [`BOM_JLCSMT_SlimBadge_C6_pro.csv`](BOM_JLCSMT_SlimBadge_C6_pro.csv)（已升级 **`ESP32-C6-MINI-1-H8` `C42403058`**，传感器含现货 `SHT40-AD1B-R3 C2848306` + `LTR-303ALS-01 C364577`，基础库 `W25Q128JVSIQ C97521` 与 `2.2Ω C2907006`）
- SZLCSC BOM (立创配单 / 手焊采购): [`BOM_SZLCSC_SlimBadge_C6_pro.csv`](BOM_SZLCSC_SlimBadge_C6_pro.csv)（UTF-8 BOM 编码，可直接上传立创 BOM 工具零报错全匹配）
- CPL: [`CPL_JLCSMT_SlimBadge_C6_pro.csv`](CPL_JLCSMT_SlimBadge_C6_pro.csv)
