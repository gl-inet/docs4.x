# GL-S20 사용 가이드 {#gl-s20-user-guide}

## 하드웨어 정보 {#hardware-info}

[GL-S20 사양](https://www.gl-inet.com/products/gl-s20/#specs){target="_blank"}

## GPIO 목록 {#gpio-list}

| ESP32-WROOM-32U GPIO 표기 | 신호         | 기능                                                     |
| ----------------------------- | -------------- | ------------------------------------------------------------ |
| GPIO0                         | GPIO0          | 장치가 다운로드 모드로 진입하도록 ch340c의 DTR 핀에 연결됩니다. |
| GPIO1                         | BUTTON         | 버튼 입력. 리셋에 사용합니다.                                 |
| GPIO2                         | GPIO2          | h2 리셋 IO 제어에 사용합니다.                                 |
| GPIO3                         | GPIO3          | h2 부팅 IO 제어에 사용합니다.                                  |
| GPIO4                         | PHY_SPI_INT    | SPI 이더넷 모듈의 인터럽트 GPIO 번호                    |
| GPIO5                         | PHY_RESET      | SPI 이더넷 모듈의 PHY 리셋 GPIO 번호                 |
| GPIO6                         | NETWORK_LED    | 네트워크 LED 제어 (녹색)                                  |
| GPIO7                         | NETWORK_LED    | 네트워크 LED 제어 (빨간색)                                    |
| GPIO8                         | UART1 RX	     | h2 uart0 tx에 연결하는 데 사용합니다.                              |
| GPIO9                         | POWER_LED      | 전원 LED 제어 (녹색)                                    |
| GPIO10                        | PHY_SPI_CSN    | SPI 이더넷 모듈의 SPI CS GPIO 번호                   |
| GPIO11                        | PHY_SPI_MOSI   | SPI 이더넷 모듈의 SPI MOSI GPIO 번호                 |
| GPIO12                        | PHY_SPI_CK     | SPI 이더넷 모듈의 SPI SCLK GPIO 번호                 |
| GPIO13                        | PHY_SPI_MISO   | SPI 이더넷 모듈의 SPI MISO GPIO 번호                 |
| GPIO14                        | POWER_LED      | 전원 LED 제어 (빨간색)                                      |
| GPIO15                        | NETWORK_LED    | 네트워크 LED 제어 (노란색)                                 |
| GPIO16                        | BUTTON         | 버튼 입력. IoT 기능 제어에 사용합니다.                  |
| GPIO17                        | IOT_LED        | IoT LED 제어 (녹색)                                      |
| GPIO18                        | IOT_LED        | IoT LED 제어 (빨간색)                                        |
| GPIO19                        | IOT_LED        | IoT LED 제어 (노란색)                                     |
| GPIO20                        | POWER_LED	     | 전원 LED 제어 (노란색)                                   |
| GPIO21                        | UART1 RTS      | h2 uart0 cts에 연결하는 데 사용합니다.                             |
| GPIO35                        | GPIO35         | NC                                                           |
| GPIO36                        | GPIO36         | NC                                                           |
| GPIO37                        | GPIO37         | NC                                                           |
| GPIO38                        | GPIO38         | NC                                                           |
| GPIO39                        | GPIO39         | NC                                                           |
| GPIO40                        | PTA_REQUEST    | PTA에 사용합니다.                                                 |
| GPIO41                        | PTA_PRIORITY   | PTA에 사용합니다.                                                 |
| GPIO42                        | PTA_GRANT      | PTA에 사용합니다.                                                 |
| GPIO43                        | UART0 TX       | 디버깅용 직렬 포트 출력에 사용합니다.                        |
| GPIO44                        | UART0 RX       | 디버깅용 직렬 포트 입력에 사용합니다.                        |
| GPIO45                        | PTA_TX_LINE    | PTA에 사용합니다.                                                 |
| GPIO46                        | GPIO46         | NC                                                           |
| GPIO47                        | UART1 CTS      | h2 uart0 rts에 연결하는 데 사용합니다.                             |
| GPIO48                        | UART1 TX       | h2 uart0 rx에 연결하는 데 사용합니다.                              |

## PCB 핀 배치 {#pcb-pinout}

<div class="gl-lightbox" itemscope itemtype="http://schema.org/ImageGallery">
  <figure itemprop="associatedMedia" itemscope itemtype="http://schema.org/ImageObject">
    <a href="https://static.gl-inet.com/docs/router/en/4/user_guide/gl-s20/hardware_info/gl-s20_pinout_1.jpg" itemprop="contentUrl" data-size="3167x2480">
      <img src="https://static.gl-inet.com/docs/router/en/4/user_guide/gl-s20/hardware_info/gl-s20_pinout_1.jpg" itemprop="thumbnail" alt="gl-s20 핀 배치" loading="lazy" />
    </a>
  </figure>
</div>

---

## 최초 설정 {#first-time-setup}

IoT 문서의 [GL-S20](https://docs.gl-inet.com/iot/en/thread_board_router/gl-s20/){target="_blank"}을 참조하세요.

---

## 사용 설명서 {#user-manual}

IoT 문서의 [사용 설명서](https://docs.gl-inet.com/iot/en/thread_board_router/gl-s20/user_manual/){target="_blank"}를 참조하세요.

---

## 펌웨어 컴파일 가이드 {#firmware-compilation-guide}

IoT 문서의 [펌웨어 컴파일 가이드](https://docs.gl-inet.com/iot/en/thread_board_router/gl-s20/user_manual/gl-s20-tbr_firmware_compilation_guide/){target="_blank"}를 참조하세요.
