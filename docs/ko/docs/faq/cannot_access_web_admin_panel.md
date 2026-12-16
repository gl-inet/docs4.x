# 웹 관리 패널에 액세스할 수 없음 {#cannot-access-web-admin-panel}

간혹 [http://192.168.8.1](http://192.168.8.1)에 액세스할 수 없어 웹 관리 패널에 로그인하지 못할 수 있습니다. 여기에는 여러 가지 원인이 있을 수 있습니다.

![관리 패널에 액세스할 수 없음](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/cantaccessadmin.jpg){class="glboxshadow"}

## 가능한 원인 {#the-possible-causes}

* 컴퓨터 또는 휴대폰이 라우터에 연결되어 있지 않습니다.
* `192.168.8.1`은 라우터의 기본 IP 주소입니다. 이 IP 주소를 변경했을 수 있습니다.
* 브라우저의 캐시 또는 확장 프로그램으로 인해 관리 패널에 액세스할 수 없을 수 있습니다.
* VPN 또는 프록시 소프트웨어가 트래픽을 처리하여 관리 패널에 액세스할 수 없을 수 있습니다.
* 라우터가 작동하지 않는 상태가 되었습니다.

## 웹 관리 패널에 액세스하는 일반적인 단계 확인 {#check-the-general-steps-to-access-web-admin-panel}

1. 어떤 장치도 연결하지 않은 상태에서 라우터의 전원을 켜세요.
2. 휴대폰 또는 노트북을 라우터의 Wi-Fi에 연결하고 라우터 라벨에 표시된 Wi-Fi 키를 입력하세요.
3. 2단계가 실패하면 컴퓨터 또는 노트북에서 Wi-Fi를 끄세요. 이더넷 케이블을 사용하여 라우터의 LAN 포트에 연결하세요.
4. 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력한 다음 Enter를 누르세요. GL.iNet 웹 관리 패널에 액세스할 수 있어야 합니다.

또는 [앱](mobile_app.md)을 사용하여 라우터에 액세스할 수 있습니다.

## 이 문제를 해결하는 다른 단계 {#other-steps-to-fix-this-issue}

1. [연결 확인](#check-the-connection)
2. [라우터의 IP 주소 확인](#check-routers-ip-address)
3. [라우터의 IP 주소에 액세스](#access-the-routers-ip-address)

---

### 연결 확인 {#check-the-connection}

이더넷 케이블로 연결한 경우 라우터의 WAN/LAN 포트 연결이 올바른지 확인하세요.

- WAN 포트는 모뎀 또는 기본 라우터와 같은 인터넷 소스에 연결합니다.
- LAN 포트는 노트북과 같은 단말 장치에 연결합니다.

Wi-Fi로 연결한 경우 장치에서 올바른 SSID를 선택하여 연결했는지, 올바른 비밀번호를 입력했는지 확인하세요.

### 라우터의 IP 주소 확인 {#check-routers-ip-address}

아래 단계에 따라 라우터의 IP 주소를 확인하세요.

=== "Windows 10 / Windows 11"

    Control Panel에 액세스하고 오른쪽 위의 View by가 Large icons 또는 Small icons인지 확인하세요.

    ![Control Panel 보기 기준](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/control_panel_view_by.png){class="glboxshadow"}

    Control Panel -> Network and Sharing Center -> 연결을 클릭하세요. 여러 연결이 표시될 수 있으므로 확인하려는 라우터에 해당하는 연결을 선택하세요.

    ![Network and Sharing Center의 연결](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/network_and_sharing_center_connections.png){class="glboxshadow"}

    연결 상태 대화 상자가 나타납니다. Details 버튼을 클릭하세요.

    ![Network and Sharing Center의 연결 상태](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/network_and_sharing_center_connections_status.png){class="glboxshadow"}

    네트워크 연결 상세 정보 대화 상자가 나타납니다. 라우터의 IP 주소는 **IPv4 Default Gateway**입니다.

    ![Network and Sharing Center의 연결 상태 상세 정보](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/network_and_sharing_center_connections_status_detail.png){class="glboxshadow"}

=== "Windows 7"

    Control Panel -> Network and Internet -> Network and Sharing Center -> Change adapter settings

    네트워크를 마우스 오른쪽 버튼으로 클릭하고 **Status** -> **Details**를 선택하세요.

    라우터의 IP 주소는 **IPv4 Default Gateway**입니다.

    ![Windows 7의 네트워크 속성](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/property_of_network_win7.jpg){class="glboxshadow"}

=== "macOS"

    1. System Preferences -> Network

    2. 왼쪽 열에서 네트워크 연결을 클릭하세요. 이더넷 연결의 경우 라우터 IP 주소가 표시됩니다.

    ![macOS 이더넷의 라우터 IP](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/router_ip_of_ethernet_on_mac_os.jpg){class="glboxshadow"}

    Wi-Fi 연결의 경우 **Advanced...** 버튼을 클릭한 다음 창 상단의 **TCP/IP** 탭을 클릭하세요. 라우터 IP 주소가 표시됩니다.

    ![macOS Wi-Fi의 라우터 IP](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/router_ip_of_wifi_on_mac_os.jpg){class="glboxshadow"}

=== "iOS"

    1. Settings -> Wi-Fi
    2. 현재 연결된 Wi-Fi의 정보 아이콘(원 안의 파란색 i)을 탭하세요. 라우터 IP 주소가 표시됩니다.

    ![iPhone의 라우터 IP 주소](https://static.gl-inet.com/docs/router/en/4/faq/cannot_access_web_admin_panel/router_ip_address_on_iphone.jpg){class="glboxshadow"}

=== "Android"

    Android 장치마다 다를 수 있습니다.

    1. Settings -> Network & internet
    2. Wi-Fi를 탭하고 연결된 네트워크를 찾은 다음 설정 아이콘을 클릭하여 설정을 관리하세요.
    3. Advanced 드롭다운을 탭하세요. Static 또는 Dynamic IP 옵션이 표시되면 Static을 선택하세요.
    4. 어느 경우든 Gateway에서 라우터의 IP를 확인할 수 있습니다.

### 라우터의 IP 주소에 액세스 {#access-the-routers-ip-address}

1. 호환성을 높이려면 Chrome/Edge/Safari를 사용하여 라우터의 관리 패널에 액세스하세요.

2. 브라우저 캐시 및 확장 프로그램으로 인해 발생하는 문제를 방지하려면 시크릿 창을 연 다음 라우터의 IP 주소에 다시 액세스하세요.

3. Tailscale 및 ZeroTier를 포함한 VPN 또는 프록시 소프트웨어를 비활성화하세요.

4. 휴대폰을 사용하는 경우 모바일 데이터를 끄세요.

    일부 스마트폰은 라우터에 인터넷이 연결되지 않은 것을 감지하면 라우터의 Wi-Fi 연결을 끊고 대신 모바일 데이터를 사용할 수 있습니다. 그러나 라우터 연결이 끊기면 웹 관리 패널에 액세스할 수 없습니다.

5. 위 단계로 문제가 해결되지 않으면 [라우터를 공장 설정으로 초기화](repair_network_or_reset_firmware.md#factory-reset)해 보세요.

6. 초기화해도 문제가 해결되지 않으면 [U-Boot를 사용하여 라우터 복구](debrick.md)를 시도해 보세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
