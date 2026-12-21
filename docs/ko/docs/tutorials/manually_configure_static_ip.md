# 클라이언트 장치에서 고정 IP를 수동으로 설정하는 방법 {#how-to-manually-configure-static-ip-on-the-client-devices}

=== "Windows 11"

    Windows 11에서는 무선 및 유선 어댑터에 고정 IP 주소를 설정할 수 있습니다.

    **Wi-Fi 어댑터에 고정 IP 주소 설정**

    1. Windows 11 PC에서 **Settings** -> **Network & internet** -> **Wi-Fi**로 이동하고 현재 Wi-Fi 연결을 선택하세요.

    2. **IP assignment**를 찾아 **Edit** 버튼을 클릭하세요.

        ![Windows 11 IP 주소 편집](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/Windows_11_edit_IP_address.png){class="glboxshadow"}

    3. 팝업 창에서 **Manual**을 선택하고 **IPv4**를 활성화하세요.

        ![수동 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/manual.jpg){class="glboxshadow"}

    4. 아래 단계에 따라 IP 설정을 편집하세요.

        ![설정 앱에서 고정 IP 주소 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/Settings_app_set_static_IP_address.png){class="glboxshadow"}

        - IP address: 고정 IP 주소를 설정하세요. 예: `10.1.4.119`.

        - Subnet mask: 서브넷 마스크를 지정하세요. 예: `255.255.255.0`.

        - Gateway: 게이트웨이 주소를 입력하세요. 일반적으로 동일한 서브넷에 있는 라우터의 LAN IP 주소입니다. 예를 들어 IP 주소가 `10.1.4.119`이면 게이트웨이는 보통 `10.1.4.1`입니다.

        - Preferred DNS: 기본 DNS 주소를 지정하세요(필수). Google의 DNS 서버 `8.8.8.8`과 같은 공용 DNS 서버를 입력할 수 있습니다.

        - Alternate DNS: 보조 DNS 주소를 지정하세요(선택 사항).

        - DNS over HTTPS: "Off"를 선택하세요. 다음 세 가지 옵션이 있습니다.

            - Off: 모든 DNS 트래픽을 암호화하지 않고 전송합니다.

            - On (automatic template): 모든 DNS 트래픽을 암호화하여 전송합니다.

            - On (manual template): 특정 템플릿을 지정할 수 있습니다. DNS 서비스가 자동으로 작동하지 않거나 예상대로 작동하는 템플릿이 있는 경우에만 필요합니다.

        - DNS over HTTPS를 활성화하는 경우 "Fallback to plaintext" 토글 스위치를 끄세요.

            **팁**: 이 기능을 활성화하면 시스템은 DNS 트래픽을 암호화하지만, 암호화하지 않은 쿼리 전송도 허용합니다.

    5. **Save**를 클릭하여 설정을 적용하세요.

        위 단계를 완료하면 고정 네트워크 구성이 컴퓨터에 적용됩니다. 웹 브라우저를 열고 웹사이트에 접속하여 새 설정을 테스트할 수 있습니다.

    ---

    **이더넷 어댑터에 고정 IP 주소 설정**

    1. Windows 11 PC에서 **Settings** -> **Network & internet** -> **Ethernet**으로 이동하세요.

    2. **IP assignment**를 찾아 **Edit** 버튼을 클릭하세요.

        ![이더넷 TCP/IP 설정 편집](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/Edit_TCP_IP_Ethernet_settings.png){class="glboxshadow"}

    3. 팝업 창에서 **Manual**을 선택하고 **IPv4**를 활성화하세요.

        ![수동 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/manual.jpg){class="glboxshadow"}

    4. 아래 단계에 따라 IP 설정을 편집하세요.

        ![설정 앱에서 고정 IP 주소 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/Settings_app_set_static_IP_address.png){class="glboxshadow"}

        - IP address: 고정 IP 주소를 설정하세요. 예: `10.1.4.119`.

        - Subnet mask: 서브넷 마스크를 지정하세요. 예: `255.255.255.0`.

        - Gateway: 게이트웨이 주소를 입력하세요. 일반적으로 동일한 서브넷에 있는 라우터의 LAN IP 주소입니다. 예를 들어 IP 주소가 `10.1.4.119`이면 게이트웨이는 보통 `10.1.4.1`입니다.

        - Preferred DNS: 기본 DNS 주소를 지정하세요(필수). Google의 DNS 서버 `8.8.8.8`과 같은 공용 DNS 서버를 입력할 수 있습니다.

        - Alternate DNS: 보조 DNS 주소를 지정하세요(선택 사항).

        - DNS over HTTPS: "Off"를 선택하세요. 다음 세 가지 옵션이 있습니다.

            - Off: 모든 DNS 트래픽을 암호화하지 않고 전송합니다.

            - On (automatic template): 모든 DNS 트래픽을 암호화하여 전송합니다.

            - On (manual template): 특정 템플릿을 지정할 수 있습니다. DNS 서비스가 자동으로 작동하지 않거나 예상대로 작동하는 템플릿이 있는 경우에만 필요합니다.

        - DNS over HTTPS를 활성화하는 경우 "Fallback to plaintext" 토글 스위치를 끄세요.

            **팁**: 이 기능을 활성화하면 시스템은 DNS 트래픽을 암호화하지만, 암호화하지 않은 쿼리 전송도 허용합니다.

    5. **Save**를 클릭하여 설정을 적용하세요.

        위 단계를 완료하면 고정 네트워크 구성이 컴퓨터에 적용됩니다. 웹 브라우저를 열고 웹사이트에 접속하여 새 설정을 테스트할 수 있습니다.

=== "macOS"

    macOS에서 고정 IP 주소를 설정하는 방법은 다음과 같습니다.

    Apple 메뉴에서 **System Preferences**를 선택하세요.

    **Network**를 선택하면 다음 페이지가 표시됩니다. 사이드바에서 **Wi-Fi**와 같이 사용 중인 네트워크 인터페이스를 선택하세요.

    ![Mac 네트워크 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/Mac_network_settings.png){class="glboxshadow"}

    현재 Mac에 할당된 IP 주소를 기록해 두세요. 나열된 사설 IP 주소 범위 내에서 새 IP 주소를 선택해야 합니다.

    오른쪽 아래에 있는 **Advanced**를 클릭하세요.

    그런 다음 **TCP/IP**를 선택하면 다음 페이지가 표시됩니다.

    ![Mac Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/Mac_Wi-Fi_settings.png){class="glboxshadow"}

    - Configure IPv4: "Manually"를 선택하세요.

    - IPv4 Address: 고정 IP 주소를 입력하세요. 현재 IP 주소의 처음 세 옥텟은 그대로 유지하고 마지막 옥텟을 사용하지 않는 값으로 변경하세요. 예를 들어 `192.168.7.0/24` 네트워크에서는 `192.168.7.2`부터 `192.168.7.254`까지의 주소 중 사용 중이 아닌 주소를 선택하세요(라우터 주소인 `.1`은 피하세요). `192.168.7.0`이나 `192.168.7.255`는 사용하지 마세요.

    - Subnet Mask: `255.255.255.0` 또는 네트워크 관리자가 제공한 서브넷 마스크를 입력하세요.

    - Router: 라우터의 LAN IP 주소를 입력하세요. 예: `192.168.7.1`.

    **OK**를 클릭한 다음 **Apply**를 클릭하세요.

=== "iOS"

    iOS 버전에 따라 단계가 다를 수 있습니다. 다음 단계는 iOS 버전 26.2.2를 기준으로 합니다.

    1. **Settings** -> **WLAN**으로 이동하세요. 현재 연결된 Wi-Fi 네트워크 옆에 있는 파란색 정보 아이콘(i)을 탭하세요.

        ![iOS 고정 IP 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/ios1.png){class="glboxshadow" width="360"}

    2. 아래로 스크롤하여 **IPv4 Address**를 찾고 **Configure IP**를 **Manual**로 설정하세요.

        ![iOS 고정 IP 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/ios2.png){class="glboxshadow" width="360"}

    3. iPhone/iPad에서 사용할 **IP Address**, **Subnet Mask**, **Router IP**를 지정한 다음 오른쪽 위의 **Save**를 탭하세요.

        ![iOS 고정 IP 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/ios3.png){class="glboxshadow" width="360"}

=== "Android"

    Android 버전에 따라 단계가 다를 수 있습니다. 다음 단계는 Android 버전 11을 기준으로 합니다.

    1. **Settings** -> **Network & Internet** -> **Wi-Fi**로 이동하세요. 현재 연결된 네트워크를 탭하여 설정 메뉴를 여세요.

        ![사용 가능한 네트워크 목록](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/list_available_networks.png){class="gl-50-desktop"}
        {class="glboxshadow"}

    2. 오른쪽 위에 있는 연필 아이콘을 탭하여 네트워크 설정으로 이동하세요.

        ![연필 아이콘](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/pencil_icon.png){class="gl-50-desktop"}
        {class="glboxshadow"}

    3. **Advanced options**를 탭하세요.

        ![고급 옵션](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/advanced_options.png){class="gl-50-desktop"}
        {class="glboxshadow"}

    4. **IP Settings**를 탭하고 **Static**을 선택하세요.

        ![DHCP에서 고정 IP로 변경](https://static.gl-inet.com/docs/router/en/4/tutorials/manually_configure_static_ip/DHCP_to_Static.png){class="gl-50-desktop"}
        {class="glboxshadow"}

    5. **IP address**를 입력하면 해당 IP 주소를 기준으로 **Gateway**가 자동으로 입력됩니다. 자동으로 입력되지 않으면 네트워크 게이트웨이를 입력하세요. 게이트웨이는 일반적으로 동일한 서브넷에 있는 라우터의 LAN IP 주소입니다.

        **팁**: 가정용 네트워크를 비롯한 사설 네트워크에서 고정 IP 주소를 사용할 때는 현재 네트워크 서브넷 내에서 사용하지 않는 호스트 주소를 선택하세요. 표준 사설 IP 주소 범위는 다음과 같습니다.

        ```
        10.0.0.0 ~ 10.255.255.255
        172.16.0.0 ~ 172.31.255.255
        192.168.0.0 ~ 192.168.255.255
        ```

    6. **Save**를 탭하고 네트워크에 다시 연결될 때까지 기다리세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의해 주세요](https://www.gl-inet.com/contacts/){target="_blank"}.
