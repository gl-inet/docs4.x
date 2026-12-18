# USB 테더링으로 인터넷에 연결하기 {#connect-to-the-internet-via-usb-tethering}

USB 케이블을 사용하여 스마트폰의 네트워크 연결을 라우터와 공유하는 것을 테더링이라고 합니다. 호스트리스 모뎀도 모뎀 설정 시 테더링 방식으로 작동합니다.

**참고:**

- 일부 이동통신사는 테더링을 제한하거나 추가 요금을 부과합니다. 이동통신사에 확인하는 것이 좋습니다.
- USB 동글(별매)을 사용하여 라우터를 인터넷에 연결하는 경우, 호스트리스 동글은 **INTERNET** -> **Tethering**으로, 표준 USB 모뎀 모드의 동글은 **INTERNET** -> **Cellular**로 이동하세요. 설정 방법은 [USB 동글 설정 안내](./internet_cellular_v4.10.md#non-cellular-routers)를 참조하세요.
- 라우터에 전원 어댑터가 포함되어 있다면 해당 어댑터를 사용하세요. 그렇지 않은 경우 라우터에 지정된 입력 전압과 일치하고 필요한 정격 전류 이상의 전류를 공급하는 어댑터를 사용하세요. DC 배럴 커넥터의 경우 플러그의 크기와 극성도 일치해야 합니다. 그렇지 않으면 라우터가 USB 포트를 통해 충분한 전원을 공급하지 못하여 USB 테더링에 실패하거나 연결이 끊길 수 있습니다.

## 설정 {#setup}

아래에서 운영 체제에 해당하는 안내를 선택하세요.

=== "iPhone"

    1. USB 케이블로 iPhone을 라우터의 USB 포트에 연결하세요. 기기를 신뢰할지 묻는 시스템 대화 상자가 나타납니다. **Trust**를 탭하여 계속하세요.

        ![iOS 기기 신뢰](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/iphone_trust_this_computer.png){class="glboxshadow"}

    2. iPhone의 **Settings** -> **Personal Hotspot**으로 이동하세요. **Allow Others to Join**을 활성화하세요.

        ![iOS 다른 사람의 연결 허용](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/iphone_hotspot_allow_others_to_join.png){class="glboxshadow" width=400}

    3. 컴퓨터나 다른 휴대폰을 라우터에 연결한 다음 라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Tethering** 영역으로 이동하여 **Connect**를 클릭하세요.

        ![iOS 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_connect.png){class="glboxshadow"}

        TTL, HL, MTU 등의 고급 설정이 필요한 경우 **Advanced**를 클릭하여 설정을 사용자 지정한 다음 **Connect**를 클릭하세요.

        ![iOS 고급 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_advanced.png){class="glboxshadow"}

        연결을 시작합니다.

        ![iOS 연결 중](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_connecting.png){class="glboxshadow"}

    4. 연결되면 휴대폰 화면 상단의 상태 표시줄에 연결된 기기 수 등의 개인용 핫스팟 상태가 표시됩니다.

        ![개인용 핫스팟 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/iphone_hotspot_1_connection.png){class="glboxshadow" width=400}

        웹 관리 패널에도 테더링 연결 상태가 표시됩니다.

        ![iOS 테더링 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_connected.png){class="glboxshadow"}

=== "Android"

    1. USB 케이블로 Android 휴대폰을 라우터의 USB 포트에 연결하세요. USB 환경설정을 묻는 시스템 대화 상자가 나타날 수 있습니다. 메시지가 표시되면 **USB Tethering** 또는 **File Transfer**를 선택하세요.

        ![Android USB 용도](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_usb_preference.png){class="glboxshadow" width=400}

    2. 휴대폰의 **Settings** -> **Network & Internet** -> **Personal Hotspot**으로 이동하세요. **Personal Hotspot** 또는 **USB Tethering**을 활성화하세요.

        (USB 테더링을 활성화하는 단계는 브랜드에 따라 다릅니다. 기기 설정에서 정확한 위치를 확인하고, 필요한 경우 제조업체 지원팀에 문의하세요.)

        ![Android 개인용 핫스팟](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_personal_hotspot.png){class="glboxshadow"}

    3. 컴퓨터나 다른 휴대폰을 라우터에 연결한 다음 라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Tethering** 영역으로 이동하여 **Connect**를 클릭하세요.

        ![Android 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_connect.png){class="glboxshadow"}

        TTL, HL, MTU 등의 고급 설정이 필요한 경우 **Advanced**를 클릭하여 설정을 사용자 지정한 다음 **Connect**를 클릭하세요.

        ![Android 고급 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_advanced.png){class="glboxshadow"}

        연결을 시작합니다.

        ![Android 연결 중](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_connecting.png){class="glboxshadow"}

    4. 연결되면 휴대폰 화면 상단의 상태 표시줄에 연결된 기기 수 등의 개인용 핫스팟 상태가 표시됩니다.

        웹 관리 패널에도 테더링 연결 상태가 표시됩니다.

        ![Android 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_connected.png){class="glboxshadow"}

    Android 공식 문서는 [Android에서 핫스팟 또는 테더링으로 모바일 연결 공유하기](https://support.google.com/android/answer/9059108?hl=en#zippy=%2Ctether-by-usb-cable){target="_blank"}를 참조하세요.

## 문제 해결 {#troubleshooting}

"The interface is connected, but the Internet can't be accessed"라는 메시지가 표시되면 기기를 확인하고 스마트폰이 인터넷에 연결되어 있는지 확인하세요.

연결에 실패하면 다음 문제 해결 방법을 따르세요.

- 라우터에 전원 어댑터가 포함되어 있다면 해당 어댑터를 사용하세요.
    다른 어댑터를 사용하는 경우 라우터에 지정된 입력 전압과 일치하고 필요한 정격 전류 이상의 전류를 공급하는지 확인하세요. DC 배럴 커넥터의 경우 플러그의 크기와 극성도 일치해야 합니다. 그렇지 않으면 라우터가 USB 포트를 통해 충분한 전원을 공급하지 못하여 USB 테더링에 실패하거나 연결이 끊길 수 있습니다.
- USB 케이블을 분리했다가 다시 연결한 후 재시도하세요.
- 다른 USB 케이블을 사용하세요. 충전만 가능한 케이블이 아니라 데이터 전송을 지원하는지 확인하세요.
- Android 휴대폰에서는 "USB Tethering"을 몇 차례 껐다가 다시 켜세요.
- iPhone에서는 "Allow Others to Join"을 몇 차례 껐다가 다시 켜세요.
- 스마트폰을 다시 시작하고 재시도하세요.

---

관련 문서

- [인터넷 페이지](internet.md)
- [각 인터넷 연결 방식의 우선순위를 설정하는 방법](multi-wan.md)
- [여러 인터넷 연결 방식을 동시에 사용할 때 부하 분산을 설정하는 방법](multi-wan.md)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
