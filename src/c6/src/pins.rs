// src/pins.rs — Project SlimBadge C6 Unified Hardware Pin Mapping (Rev 2.2)
// Target MCU: ESP32-C6-MINI-1-H8 (8MB Flash) + AW9523BTQR I2C IO/LED Expander

pub mod spi2 {
    pub const SCK: u8 = 22;      // Shared SPI2 Clock (J_EPD1 + U12 Flash + J_TF1 SD; Pin 28)
    pub const MOSI: u8 = 23;     // Shared SPI2 MOSI (Pin 29)
    pub const MISO: u8 = 7;      // Shared SPI2 MISO (U12 Flash + J_TF1 SD; Pin 16)
}

pub mod epd {
    pub const SCK: u8 = super::spi2::SCK;
    pub const MOSI: u8 = super::spi2::MOSI;
    pub const CS: u8 = 21;       // Chip Select (Active Low; Pin 27)
    pub const DC: u8 = 20;       // Data/Command (0=CMD, 1=DATA; Pin 26)
    // RST -> AW9523 P1_4 (active low, boots HIGH)
    // BUSY -> AW9523 P0_0 (input)
    // PWR_EN -> AW9523 P1_3 (P-MOS gate, boots HIGH=OFF)
}

pub mod i2c_bus {
    pub const SDA: u8 = 8;       // Shared I2C Data (400kHz, 4.7k pull-up; Pin 22)
    pub const SCL: u8 = 14;      // Shared I2C Clock (decoupled from GPIO9 BOOT; Pin 19)

    // 7-Bit I2C Slave Addresses:
    pub const ADDR_SY6970: u8 = 0x6A;   // 15W Buck Fast Charger & Power Path (fixed 0x6A)
    pub const ADDR_QMI8658: u8 = 0x6B;  // 6-Axis IMU (SA0=GND -> 0x6B)
    pub const ADDR_CHT40: u8 = 0x44;    // CHT40MEMS Temp & Humidity Sensor
    pub const ADDR_LTR303: u8 = 0x29;   // LTR-303ALS-01 Ambient Light Sensor
    pub const ADDR_BM8563: u8 = 0x51;   // BM8563EHA RTC (VDD_RTC battery-backed)
    pub const ADDR_NT3H2111: u8 = 0x55; // NT3H2111W0FHKH Dual-Interface NFC Tag (ISO14443A + I2C)
    pub const ADDR_FSV8023: u8 = ADDR_NT3H2111;
    pub const ADDR_AW9523: u8 = 0x5B;   // AW9523BTQR IO & LED Expander (AD1=AD0=VCC)
    pub const ADDR_SHT40: u8 = ADDR_CHT40;
    pub const ADDR_PCF8563: u8 = ADDR_BM8563;
    pub const ADDR_ST25DV: u8 = ADDR_NT3H2111;
}

pub mod sd_card {
    pub const CS: u8 = 19;       // TF Card SPI Chip Select (Pin 25)
    pub const MOSI: u8 = super::spi2::MOSI;
    pub const SCK: u8 = super::spi2::SCK;
    pub const MISO: u8 = super::spi2::MISO;
    // CD -> AW9523 P0_1 (active low, pulled up to gated VCC_SD)
    // PWR_EN -> AW9523 P1_2 (P-MOS gate, boots HIGH=OFF)
}

pub mod ext_flash {
    pub const CS: u8 = 18;       // Optional 16MB NOR Flash CS (10k pull-up; Pin 24)
    pub const MOSI: u8 = super::spi2::MOSI;
    pub const SCK: u8 = super::spi2::SCK;
    pub const MISO: u8 = super::spi2::MISO;
}

pub mod ui {
    pub const RGB_LED: u8 = 15;     // SK6805-EC15 Single-Wire Data (Pin 20; VCC gated via AW9523 P1_5)
    pub const BUZZER_PWM: u8 = 6;   // MLT-5020 Passive Buzzer PWM (4kHz N-MOS driver; Pin 15)
    pub const BTN_BOOT: u8 = 9;     // SW2 Tactile BOOT / Menu Read (10k PU; Pin 23)
    pub const BTN_BOOT_WAKE: u8 = 3;// SW2 Deep-Sleep Wake via D2 BAT54WS (LP_IO3; Pin 6)
    pub const BTN_FUNC: u8 = 4;     // SW3 User Function Tactile Button (LP_IO4; Pin 9)
}

pub mod interrupts {
    pub const RTC_INT: u8 = 0;   // BM8563EHA Wakeup Alarm (LP_IO0; Pin 12)
    pub const IMU_INT: u8 = 1;   // QMI8658A Motion/Tap Wakeup (LP_IO1; Pin 13)
    pub const NFC_GPO: u8 = 2;   // NT3H2111W0FHKH RF Field Detect Wakeup (LP_IO2; Pin 5)
    pub const CHG_INT: u8 = 5;   // SY6970 STAT Interrupt via D_CHRG (LP_IO5; Pin 10)
}

pub mod aw9523_pins {
    pub const LED_W_K: u8 = 0x10;      // P1_0: Aux White LED cathode (low-dropout sink)
    pub const LED_B_K: u8 = 0x11;      // P1_1: Aux Blue LED cathode (low-dropout sink)
    pub const SD_PWR_EN: u8 = 0x12;    // P1_2: P-MOS VCC_SD gate (active low; POR=1 OFF)
    pub const EPD_PWR_EN: u8 = 0x13;   // P1_3: P-MOS VCC_EPD gate (active low; POR=1 OFF)
    pub const EPD_RST: u8 = 0x14;      // P1_4: EPD Hardware Reset (active low; POR=1)
    pub const RGB_PWR_EN: u8 = 0x15;   // P1_5: P-MOS RGB_VDD gate (active low; POR=1 OFF)
    pub const EPD_BUSY: u8 = 0x00;     // P0_0: EPD Busy Input (POR=Hi-Z)
    pub const SD_CD: u8 = 0x01;        // P0_1: MicroSD Card Detect Input (POR=Hi-Z)
    pub const MOT_EN: u8 = 0x02;       // P0_2: Coin Motor N-MOS Enable (100k PD; POR=Hi-Z OFF)
    pub const CHG_LED_OFF: u8 = 0x03;  // P0_3: Mute VBUS Charging Red/Green LEDs (100k PD; POR=Hi-Z OFF)
}

pub mod usb {
    pub const D_MINUS: u8 = 12;  // Native USB 2.0 Full-Speed D- (Pin 17)
    pub const D_PLUS: u8 = 13;   // Native USB 2.0 Full-Speed D+ (Pin 18)
    pub const UART0_TX: u8 = 16; // Debug / Recovery TXD0 -> TP7 (Pin 31)
    pub const UART0_RX: u8 = 17; // Debug / Recovery RXD0 -> TP8 (Pin 30)
}
