# USB-C OTG란 무엇이며 USB-C OTG로 네트워크를 공유하는 방법 {#what-is-usb-c-otg-and-how-to-share-your-network-via-usb-c-otg}

## USB OTG {#usb-otg}
**USB OTG** (On-The-Go)는 라우터와 같은 호환 장치가 **호스트**와 **장치** 역할을 전환할 수 있도록 하는 USB 표준입니다. 별도의 호스트 장치 없이 장치 간 직접 데이터 전송과 전원 공급이 가능합니다.

**USB OTG**를 통해 다음 두 가지 모드로 전환할 수 있습니다.

- USB OTG를 통해 **호스트 모드**로 전환하면 해당 장치는 USB 호스트로 작동하여 데이터 전송을 시작하고, 전원을 공급하며, 연결된 두 장치 사이의 모든 읽기 및 쓰기 작업을 제어합니다.

- **장치 모드**로 작동할 때는 주변 장치 역할을 하며, 호스트에서 전원을 공급받고 호스트의 명령에 수동적으로 응답합니다. 스스로 통신을 시작할 수는 없습니다.

## Mudi 7에서 USB‑C OTG로 네트워크 공유 {#network-sharing-via-usbc-otg-on-mudi-7}

Mudi 7의 OTG 지원 USB‑C 포트는 **장치** 또는 **호스트** 모드로 작동하여 외부 장치와 유연하게 네트워크를 공유할 수 있습니다. 구체적인 사용 사례는 다음과 같습니다.

### 컴퓨터에 연결 {#connect-to-a-computer}

대부분의 컴퓨터는 호스트로만 작동하며 OTG를 지원하지 않습니다. 컴퓨터를 USB로 라우터에 연결하면 라우터에 모드 선택 창이 표시됩니다. 어떤 모드든 선택할 수 있습니다. Mudi 7은 연결된 장치의 시스템 및 드라이버 지원 여부에 따라 역할 자동 협상을 시도합니다. 역할 협상이 성공하면 컴퓨터는 Mudi 7을 인터넷 액세스용 USB 네트워크 어댑터로 인식합니다. 대부분의 경우 추가 드라이버가 필요하지 않습니다.

### 스마트폰에 연결 {#connect-to-a-smartphone}

- **Device Mode**: Mudi 7이 USB 장치로 작동하여 자신의 네트워크를 휴대폰과 공유합니다.

- **Host Mode**: 휴대폰에서 USB 테더링을 활성화하면 USB를 통해 휴대폰의 셀룰러 네트워크를 Mudi 7과 공유할 수 있습니다. 이 USB 링크는 독립적인 WAN 인터페이스로 작동하여 Multi-WAN 연결을 지원합니다.

!!! Note

    1. 휴대폰의 OTG 기능으로 연결할 때는 휴대폰이 OTG를 지원하는지 확인하고 데이터 전송이 가능한 USB 케이블을 사용하세요. 충전 전용 케이블로는 네트워크 신호를 전송할 수 없습니다.

    2. Device Mode를 활성화해도 휴대폰에 네트워크 연결 알림이 표시되지 않을 수 있습니다. 정상 작동 여부를 확인하려면 휴대폰 설정에서 네트워크 상태를 확인하거나 연결 테스트를 실행하세요.

        예를 들어, **Device Mode**를 통해 Mudi 7의 네트워크를 휴대폰(예: iPhone 17 Pro)과 공유하는 경우 아래 단계에 따라 Device Mode가 활성화되어 있는지 확인하세요.

        1. OTG를 지원하는 USB 케이블을 사용하여 Mudi 7의 USB 3.1 포트를 iPhone 17 Pro에 연결하세요.

        2. Mudi 7에서 **Device Mode**를 선택하세요.

            ![USB 모드 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_share_your_Network_via_USB-C_OTG/e5800_usb_mode_selection.png){class="glboxshadow" width="250"}

        3. 아래 스크린샷과 같이 휴대폰 설정에서 Mudi 7이 휴대폰에 네트워크 액세스를 제공하고 있음을 확인할 수 있습니다.

            ![USB 장치 모드](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_share_your_Network_via_USB-C_OTG/e5800_usb_device_mode.png){class="glboxshadow" width="600"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의해 주세요](https://www.gl-inet.com/contacts/){target="_blank"}.
