# GL-S10 사용 가이드 {#gl-s10-user-guide}

## 하드웨어 정보 {#hardware-info}

[GL-S10 사양](https://www.gl-inet.com/products/gl-s10/#specs){target="_blank"}

## GPIO 목록 {#gpio-list}

| ESP32-WROOM-32U GPIO 표기 | 신호        | 기능                                                     |
| ----------------------------- | ------------- | ------------------------------------------------------------ |
| GPIO0                         | GPIO0         | 다운로드 버튼 제어. 기본 상태는 High이며, 시작 시 Low이면 다운로드 모드로 진입합니다. |
| GPIO1                         | UART_TX0      | 디버깅용 직렬 포트 출력에 사용합니다.                        |
| GPIO2                         | TP3           | JTAG 테스트 포인트용으로 예약되어 있습니다.                                  |
| GPIO3                         | UART_RX0      | 디버깅용 직렬 포트 입력에 사용합니다.                         |
| GPIO4                         | GPIO4         | NC                                                           |
| GPIO5                         | PHY_RESET     | MAC PHY 리셋 제어                                        |
| GPIO6                         | PSRAM_CLK     | PSRAM 클록 신호                                           |
| GPIO7                         | PSRAM SDO/SD0 | PSRAM 데이터 신호 SDO/SD0                                    |
| GPIO8                         | PSRAM SDI/SD1 | PSRAM 데이터 신호 SDI/SD1                                    |
| GPIO9                         | PSRAM SHD/SD2 | PSRAM 데이터 신호 SHD/SD2                                    |
| GPIO10                        | PSRAM SWP/SD3 | PSRAM 데이터 신호 SWP/SD3                                    |
| GPIO11                        | GPIO11        | NC                                                           |
| GPIO12                        | BT LED        | BLE LED 제어. Low로 내리면 켜집니다.                       |
| GPIO13                        | I2C_CLK       | I2C 클록 신호                                             |
| GPIO14                        | POWER_LED     | 전원 LED 제어                                            |
| GPIO15                        | I2C_DATA      | I2C 데이터 신호                                              |
| GPIO16                        | PSRAM_CE      | PSRAM 제어 신호                                         |
| GPIO17                        | PHY_CLK       | PHY 칩 클록 신호                                        |
| GPIO18                        | MDIO          | PHY 칩 제어 신호 MDIO                                 |
| GPIO19                        | RMII_TXD0     | RMII 인터페이스 송신 데이터 TXD0                                  |
| GPIO21                        | RMII_TXEN     | RMII 인터페이스 송신 활성화 TXEN                                |
| GPIO22                        | RMII_TXD1     | RMII 인터페이스 송신 데이터 TXD1                                  |
| GPIO23                        | MDC           | PHY 칩 제어 신호 MDC                                  |
| GPIO25                        | RMII_RXD0     | RMII 인터페이스 수신 데이터 RXD0                                  |
| GPIO26                        | RMII_RXD1     | RMII 인터페이스 수신 데이터 RXD1                                  |
| GPIO27                        | RMII_CS_DV    | RMII 인터페이스 충돌 감지 신호 CS_DV              |
| GPIO32                        | NETWORK LED   | 네트워크 LED 제어                                          |
| GPIO33                        | BUTTON        | 버튼 입력                                                 |
| GPIO34                        | GPIO34        | NC                                                           |
| GPIO35                        | GPIO35        | NC                                                           |
| GPIO36                        | GPIO36        | NC                                                           |
| GPIO39                        | GPIO39        | NC                                                           |

## PCB 핀 배치 {#pcb-pinout}

<div class="gl-lightbox" itemscope itemtype="http://schema.org/ImageGallery">
  <figure itemprop="associatedMedia" itemscope itemtype="http://schema.org/ImageObject">
    <a href="https://static.gl-inet.com/docs/router/en/4/user_guide/gl-s10/hardware_info/gl-s10-pinout.jpg" itemprop="contentUrl" data-size="3167x2480">
      <img src="https://static.gl-inet.com/docs/router/en/4/user_guide/gl-s10/hardware_info/gl-s10-pinout.jpg" itemprop="thumbnail" alt="gl-s10 핀 배치" loading="lazy" />
    </a>
  </figure>
</div>

---

## 최초 설정 {#first-time-setup}

IoT 문서의 [GL-S10](https://docs.gl-inet.com/iot/en/ble_proxy/gl-s10/){target="_blank"}을 참조하세요.

---

## 사용 설명서 {#user-manual}

IoT 문서의 [사용 설명서](https://docs.gl-inet.com/iot/en/ble_proxy/gl-s10/user_manual/){target="_blank"}를 참조하세요.

---

## 펌웨어 컴파일 가이드 {#firmware-compilation-guide}

IoT 문서의 [펌웨어 컴파일 가이드](https://docs.gl-inet.com/iot/en/ble_proxy/gl-s10/firmware_compilation_guide/){target="_blank"}를 참조하세요.
