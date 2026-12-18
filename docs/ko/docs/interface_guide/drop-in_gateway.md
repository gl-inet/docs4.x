# Drop-in Gateway {#drop-in-gateway}

웹 관리 패널 왼쪽에서 **NETWORK** -> **Drop-in Gateway**로 이동하세요.

Drop-in Gateway는 기존 기본 라우터를 교체하거나 재구성하지 않고 기능을 확장할 수 있는 기능입니다. GL.iNet 라우터를 이더넷 케이블로 기본 라우터에 연결하면 기존 네트워크 인프라에 다음과 같은 고급 네트워크 기능을 추가할 수 있습니다.

- AdGuard Home으로 광고 필터링
- VPN 클라이언트 활성화
- 암호화된 DNS 사용

메모리가 충분한 고성능 라우터 또는 보안 게이트웨이(예: GL-MT2500, GL-MT5000)를 사용하고, 필요에 따라 추가 트래픽 포워딩 및 제어 도구를 설치하는 것이 좋습니다.

## 네트워크 토폴로지 {#network-topology}

Drop-in Gateway는 중간 네트워크 시스템으로 작동하며, 클라이언트 기기의 데이터 트래픽을 GL.iNet 라우터로 전달하여 처리한 후 기본 라우터를 통해 전송합니다. 이 과정에서 기존 네트워크 설정(예: SSID 및 비밀번호)을 유지하여 연결된 모든 기기의 연결이 중단되지 않도록 하며, 필요에 따라 모든 클라이언트 기기 또는 특정 클라이언트 기기의 네트워크 트래픽을 관리할 수 있습니다.

![Drop-in Gateway 모드 토폴로지](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/drop-in_gateway_mode_topology.svg){class="glboxshadow gl-60-desktop"}

위 다이어그램에는 회색 선과 3개의 화살표로 표시된 녹색 선, 두 가지 유형의 선이 있으며 각각 해당 번호가 표시되어 있습니다.

1. **회색 선**은 물리적 연결 토폴로지를 나타냅니다. 클라이언트 기기(예: 컴퓨터, 노트북)가 기본 라우터에 연결되고, 기본 라우터의 LAN 포트가 이더넷 케이블을 통해 Drop-in Gateway가 활성화된 GL.iNet 라우터의 WAN 포트에 연결됩니다.

2. **녹색 선**은 Drop-in Gateway가 활성화되었을 때의 순차적인 데이터 전송 경로를 나타내며, 번호가 매겨진 화살표는 트래픽 흐름 순서를 나타냅니다.

    1. 클라이언트 기기의 트래픽이 먼저 기본 라우터로 라우팅됩니다.
    
    2. 기본 라우터가 처리를 위해 트래픽을 GL.iNet 라우터로 전달합니다(예: 광고 필터링, VPN 암호화).
    
    3. 처리 후 트래픽이 기본 라우터로 다시 전송되며, 기본 라우터는 최종 데이터를 원래 클라이언트 기기에 전달하거나 인터넷으로 라우팅합니다.

## 설정 {#setup}

애플리케이션 시나리오에 따라 두 가지 배포 모드가 있습니다. 모든 클라이언트 기기를 Drop-in Gateway를 통해 네트워크에 연결하거나, 특정 클라이언트 기기만 Drop-in Gateway를 통해 네트워크에 연결할 수 있습니다.

다음 예시에서 기본 라우터의 게이트웨이 주소는 `192.168.1.1`입니다.

### 모든 기기를 Drop-in Gateway를 통해 네트워크에 연결 {#all-devices-managed-by-the-drop-in-gateway}

1. 이더넷 케이블로 기본 라우터의 LAN 포트를 GL.iNet 라우터의 WAN 포트에 연결하세요.

2. GL.iNet 라우터의 웹 관리 패널에 로그인하고 Drop-in Gateway를 활성화하세요. 시스템이 해당 구성 매개변수를 자동으로 생성합니다.

    ![Drop-in Gateway 생성 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/drop-in_gateway_all_device_enabled.png){class="glboxshadow"}

    - **IP Address**는 기본 라우터가 동적으로 할당한 GL.iNet 라우터의 WAN IP 주소입니다. 이 WAN IP는 [INTERNET](internet_ethernet.md) 페이지의 Ethernet 섹션에서 확인할 수 있습니다. 
    
    - **Gateway** 및 **DNS Server 1** 필드는 기본적으로 기본 라우터의 IP 주소로 자동 입력됩니다. 이러한 매개변수가 잘못 구성된 경우 필요에 따라 수동으로 조정할 수 있습니다.

    여기에 표시된 IP 주소를 적어 두세요. 다음 단계에서 사용합니다.

    첫 번째 구성 방법을 선택하고 **Apply**를 클릭하세요.

3. 기본 라우터의 웹 관리 패널에 로그인하세요.

    ??? "GL.iNet"

        기본 라우터가 GL.iNet이고 펌웨어 v4.2 이상을 실행하는 경우 다음 단계를 따르세요.

        웹 관리 패널에 로그인 -> NETWORK -> LAN -> DHCP Server -> Advanced

        ![GL.iNet LAN 고급 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/glinet/lan_advanced.png){class="glboxshadow"}

        DHCP Gateway에 2단계의 IP 주소(예: `192.168.1.23`)를 입력한 다음 **Apply**를 클릭하세요.

        ![GL.iNet LAN DHCP 게이트웨이](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/glinet/tips_dhcp_gateway.png){class="glboxshadow"}

        ![GL.iNet LAN DHCP 게이트웨이](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/glinet/lan_dhcp_gateway.png){class="glboxshadow"}

    ??? "TP-Link"

        기본 라우터가 TP-Link인 경우 다음 단계를 따르세요(TP-LINK Archer C3150을 예로 사용).

        TP-Link 관리자 페이지에 로그인하고 **Advanced** -> **Network** -> **DHCP Server**로 이동한 다음 **DHCP**를 비활성화하세요.

        ![TP-Link 관리자 DHCP 비활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/tplink/tplink_disable_dhcp_1.png){class="glboxshadow"}

        그런 다음 **Save**를 클릭하세요.

        ![TP-Link 관리자 DHCP 비활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/tplink/tplink_disable_dhcp_2.png){class="glboxshadow"}

    ??? "Linksys"

        기본 라우터가 Linksys인 경우 다음 단계를 따르세요(Linksys WHW01을 예로 사용).

        Linksys 관리자 페이지에 로그인하고 **Router Settings** -> **Connectivity**로 이동하세요.

        ![Linksys 관리자 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/linksys/linksys_connectivity.png){class="glboxshadow"}

        **Local Network** 탭을 클릭하고 **DHCP Server**를 비활성화한 다음 **OK**를 클릭하세요.

        ![Linksys 관리자 로컬 네트워크 DHCP 비활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/linksys/linksys_disable_dhcp.png){class="glboxshadow"}

        경고가 표시됩니다. **OK**를 클릭하세요.

        ![Linksys 관리자 변경 사항 적용](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/linksys/linksys_apply_changes.png){class="glboxshadow"}

    ??? "기타"

        기본 라우터의 관리자 패널에 로그인하여 DHCP 서버를 비활성화하세요. 해당 제조업체의 사용 설명서를 참조하거나 지원 센터에 문의할 수 있습니다.

4. GL.iNet 라우터로 돌아가 [AdGuard Home](adguardhome.md), [암호화된 DNS](dns.md), [WireGuard Client](wireguard_client.md) 및 [OpenVPN Client](openvpn_client.md)와 같은 기능을 설정하세요.

### 특정 기기를 Drop-in Gateway를 통해 네트워크에 연결 {#some-devices-managed-by-the-drop-in-gateway}

1. 이더넷 케이블로 기본 라우터의 LAN 포트를 GL.iNet 라우터의 WAN 포트에 연결하세요.

2. GL.iNet 라우터의 웹 관리 패널에 로그인하고 Drop-in Gateway를 활성화하세요. 시스템이 해당 구성 매개변수를 자동으로 생성합니다.

    ![Drop-in Gateway 생성 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/drop-in_gateway_some_device_enabled.png){class="glboxshadow"}

    - **IP Address**는 기본 라우터가 동적으로 할당한 GL.iNet 라우터의 WAN IP 주소입니다. 이 WAN IP는 [INTERNET](internet_ethernet.md) 페이지의 Ethernet 섹션에서 확인할 수 있습니다. 
    
    - **Gateway** 및 **DNS Server 1** 필드는 기본적으로 기본 라우터의 IP 주소로 자동 입력됩니다. 이러한 매개변수가 잘못 구성된 경우 필요에 따라 수동으로 조정할 수 있습니다.

    여기에 표시된 IP 주소를 적어 두세요. 다음 단계에서 사용합니다.

    두 번째 구성 방법을 선택하고 **Apply**를 클릭하세요.

3. Drop-in Gateway 페이지에 표시된 IP 주소를 Drop-in Gateway 기능을 사용할 기기의 게이트웨이 및 DNS로 설정하세요.

    ??? "Windows"

        Windows 11을 예로 들며 Windows 10도 비슷합니다. PC가 기본 라우터에 연결되어 있는지 확인하세요. 여기서는 컴퓨터가 네트워크 케이블로 기본 라우터에 연결되어 있다고 가정하며, Wi-Fi로 연결하는 경우에도 설정 방법은 비슷합니다.

        1. Settings를 여세요.

        2. **Network & Internet**을 클릭하세요.

        3. **Ethernet** 탭을 클릭하세요.

            ![Windows 11 이더넷](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/windows/windwos11_ethernet.png){class="glboxshadow"}

        4. 이 PC의 IP 주소를 확인할 수 있습니다. "IP assignment" 섹션에서 **Edit** 버튼을 클릭하세요.

            ![Windows 11 이더넷 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/windows/windwos11_ethernet_ip_assignment_edit.png){class="glboxshadow"}

        5. **Manual** 옵션을 선택하세요. **IPv4** 토글 스위치를 켜세요.

        6. **IP address**는 4단계에서 확인한 IP 주소로 설정하고, **Subnet mask**는 `255.255.255.0`으로 설정하세요. **Gateway**와 **Preferred DNS**는 Drop-in Gateway 페이지의 IP 주소로 설정하세요.

            ![Windows 11 이더넷 IP 설정 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/windows/windwos11_ethernet_edit_ip_settings.png){class="glboxshadow"}

        7. **Save** 버튼을 클릭하세요.

    ??? "Android"

        Samsung S21을 예로 듭니다. 스마트폰이 기본 라우터에 연결되어 있는지 확인하세요.

        1. Settings를 열고 Connections를 클릭하세요.

            ![설정 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/android/settings_connections.jpg){class="glboxshadow"}

        2. Wi-Fi를 클릭하세요.

            ![연결 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/android/connections_wifi.jpg){class="glboxshadow"}

        3. 현재 SSID의 톱니바퀴 아이콘을 클릭하세요.

            ![Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/android/wifi_cog.jpg){class="glboxshadow"}

        4. **View more**를 클릭하세요.

            ![Wi-Fi 설정 추가 보기](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/android/wifi_view_more.jpg){class="glboxshadow"}

        5. **IP settings**를 클릭하고 **Static**을 선택하세요.

            ![IP 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/android/wifi_ip_settings.jpg){class="glboxshadow"}

            ![IP 설정 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/android/ip_settings_static.jpg){class="glboxshadow"}

        6. **Gateway** 및 **DNS 1**을 Drop-in Gateway 페이지의 IP 주소로 설정한 다음 **Save**를 클릭하세요.

            ![게이트웨이 및 DNS IP 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/android/set_gateway.jpg){class="glboxshadow"}

    ??? "iOS"

        iPhone 8의 iOS 16.3을 예로 듭니다. 스마트폰이 기본 라우터에 연결되어 있는지 확인하세요.

        1. Settings를 열고 Wi-Fi를 클릭하세요.

            ![설정 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/iphone/setting_wifi.jpg){class="glboxshadow gl-60-desktop"}

        2. SSID를 클릭하세요.

            ![설정 Wi-Fi 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/iphone/wifi_list.jpg){class="glboxshadow gl-60-desktop"}

        3. 아래로 스크롤하면 **Configure IP**가 **Automatic**으로 설정되어 있습니다. 다음 단계에서 사용할 **IP Address**와 **Subnet Mask**를 적어 두세요.

            ![Wi-Fi IPv4](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/iphone/ipv4.jpg){class="glboxshadow gl-60-desktop"}

        4. **Configure IP**를 **Manual**로 변경하고, **IP Address**와 **Subnet Mask**를 이전 단계에서 확인한 값으로 설정하세요. **Router**는 Drop-in Gateway 페이지에 표시된 IP 주소로 설정한 다음 **Save**를 클릭하세요.

            ![Wi-Fi IPv4 수동](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/iphone/set_ipv4.jpg){class="glboxshadow gl-60-desktop"}

        5. **Configure DNS**를 클릭하고 **Manual**로 변경하세요. **Add Server**를 클릭하고 DNS 서버 IP 주소를 Drop-in Gateway 페이지에 표시된 IP 주소로 설정한 다음 **Save**를 클릭하세요.

            ![Wi-Fi DNS](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/iphone/dns.jpg){class="glboxshadow gl-60-desktop"}

            ![Wi-Fi DNS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/drop-in_gateway/iphone/set_dns.jpg){class="glboxshadow gl-60-desktop"}

4. GL.iNet 라우터의 웹 관리 패널로 돌아가 [AdGuard Home](adguardhome.md), [암호화된 DNS](dns.md), [WireGuard Client](wireguard_client.md) 및 [OpenVPN Client](openvpn_client.md)와 같이 필요한 기능을 설정하세요.

## 주의 사항 {#cautions}

1. Drop-in Gateway를 활성화하면 네트워크 지연 시간이 증가합니다.

2. Drop-in Gateway가 활성화되면 선택한 LAN 기기 간의 데이터 전송도 Drop-in Gateway를 통해 라우팅됩니다. 따라서 기본 라우터와 Drop-in Gateway 사이의 대역폭이 전체 LAN 대역폭에 영향을 줍니다.

---

관련 문서:

- [GL.iNet 라우터에서 Drop-in Gateway를 설정하는 방법](../tutorials/how_to_set_up_drop_in_gateway.md)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
