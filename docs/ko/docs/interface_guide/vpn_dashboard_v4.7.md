# VPN 대시보드(펌웨어 v4.7 이하) {#vpn-dashboard-firmware-v47-and-earlier}

이 페이지의 내용은 펌웨어 v4.7 이하에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중이라면 아래 선택 메뉴에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.7 이하" markdown="1">

- [펌웨어 v4.8](vpn_dashboard_v4.8.md)
- [펌웨어 v4.9 이상](vpn_dashboard.md)

</div>

웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요.

VPN 대시보드 페이지에는 서버 주소, 트래픽 통계, 클라이언트 가상 IP, 연결 로그 등의 VPN 연결 정보가 표시됩니다. 또한 VPN 킬 스위치, VPN 정책, IP 마스커레이딩, MTU, VPN 캐스케이딩 등의 고급 설정을 구성할 수 있습니다.

이 페이지는 [VPN 클라이언트](#vpn-client)와 [VPN 서버](#vpn-server)의 두 영역으로 나뉩니다.

![VPN 대시보드](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpn_dashboard_initial.png){class="glboxshadow"}

## VPN 클라이언트 {#vpn-client}

이 페이지에 처음 접속했을 때 OpenVPN과 WireGuard 구성 파일이 없다면 다음과 같이 표시됩니다. **Set Up Now**를 클릭하면 [OpenVPN 클라이언트](openvpn_client.md) 또는 [WireGuard 클라이언트](wireguard_client.md) 페이지로 이동하여 VPN 구성 파일을 업로드할 수 있습니다.

![VPN 클라이언트 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_setup.png){class="glboxshadow"}

업로드한 구성은 **Configuration File** 열에 표시됩니다. 구성 파일을 여러 개 업로드했다면 상자를 클릭하여 파일을 전환할 수 있습니다.

![구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_config.png){class="glboxshadow"}

### 클라이언트 옵션 {#client-options}

오른쪽의 톱니바퀴 아이콘을 클릭하여 OpenVPN 또는 WireGuard 클라이언트 옵션을 여세요.

![VPN 클라이언트 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_options.png){class="glboxshadow"}

OpenVPN 클라이언트 옵션은 다음과 같이 표시됩니다.

![OpenVPN 클라이언트 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_options_ovpn.png){class="glboxshadow"}

WireGuard 클라이언트 옵션은 다음과 같이 표시됩니다.

![WireGuard 클라이언트 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_options_wg.png){class="glboxshadow"}

- **Remote Access LAN**: 활성화하면 VPN을 통해 이 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다. VPN 서버에서 이 라우터의 LAN 서브넷으로 향하는 경로를 알려야 합니다.

    예를 들어 아래 다이어그램에서는 GL.iNet 라우터가 VPN 클라이언트로 작동하며 VPN 터널을 통해 VPN 서버에 연결됩니다. 이 옵션을 활성화하면 VPN 서버 측 장치(예: NAS)에서 GL.iNet 라우터와 LAN 측 장치에 모두 액세스할 수 있습니다. 이를 위해 VPN 서버에 GL.iNet 라우터의 LAN 서브넷으로 향하는 라우팅 규칙을 추가해야 합니다.

    ![LAN 원격 액세스 허용](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/allow_remote_access_lan_diagram.png){class="glboxshadow gl-80-desktop"}

- **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소를 라우터의 VPN 터널 IP로 다시 씁니다. 원격 피어가 로컬 LAN 서브넷을 알고 있는 사이트 간 연결(site-to-site) 구성에서만 이 옵션을 비활성화하세요.

    아래와 같이 IP 마스커레이딩이 활성화된 상태에서 여행지 LAN의 노트북(192.168.10.200)이 터널을 통해 집의 NAS(192.168.8.100)로 트래픽을 보내면, 여행용 라우터는 출발지 IP를 `192.168.10.200`에서 VPN 클라이언트의 터널 주소인 `10.1.0.2`로 다시 씁니다. 따라서 서버 측에서는 이 트래픽이 클라이언트의 로컬 LAN이 아니라 클라이언트에서 시작된 것으로 인식합니다.

    ![IP 마스커레이딩](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/ip_masquerading.png){class="glboxshadow"}

- **MTU**: Maximum Transmission Unit(최대 전송 단위)의 약자입니다. 이 선택적 설정으로 VPN 터널의 MTU를 지정할 수 있으며, 여기서 지정한 값은 구성 파일에 정의된 값보다 우선 적용됩니다.

### 프록시 모드 {#proxy-mode}

VPN 연결의 기본 프록시 모드는 **Global Proxy**입니다. 오른쪽 위의 상자를 클릭하여 다른 프록시 모드로 전환할 수 있습니다.

![VPN 프록시](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_proxy.png){class="glboxshadow"}

**Global Proxy**, **Policy Mode**, **Route Mode**의 세 가지 프록시 모드를 사용할 수 있습니다.

1. Global Proxy

    이 모드에서는 모든 트래픽이 VPN을 통해 라우팅됩니다. VPN 클라이언트 인스턴스는 하나만 활성화할 수 있습니다.

2. Policy Mode

    이 모드는 다음 세 가지 정책으로 나뉩니다.

    - 대상 도메인 또는 IP 기준.

        이 모드에서는 IP 주소 또는 도메인 이름으로 식별되는 특정 웹사이트의 트래픽만 VPN을 통해 라우팅됩니다. VPN 클라이언트 인스턴스는 하나만 활성화할 수 있습니다.

    - 클라이언트 장치 기준.

        이 모드에서는 MAC 주소로 식별되는 특정 LAN 장치의 트래픽만 VPN을 통해 라우팅됩니다. VPN 클라이언트 인스턴스는 하나만 활성화할 수 있습니다.

    - VLAN 기준.

        이 모드에서는 특정 VLAN의 트래픽만 VPN을 통해 라우팅됩니다. VPN 클라이언트 인스턴스는 하나만 활성화할 수 있습니다.

3. Route Mode

    - Auto Detect

        각 VPN 클라이언트 구성 파일에 정의되었거나 VPN 서버에서 전달한 라우팅 규칙을 사용합니다.

    - Customize Routing Rules

        각 VPN 클라이언트 인스턴스의 라우팅 규칙을 수동으로 구성할 수 있습니다.

### 전역 옵션 {#global-options}

오른쪽 위의 **Global Options**를 클릭하여 VPN 클라이언트의 고급 설정을 구성하세요.

![VPN 클라이언트 전역 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_global_options_1.png){class="glboxshadow"}

![전역 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnclient_global_options_2.png){class="glboxshadow"}

- **Block Non-VPN Traffic**: 활성화하면 모든 인터넷 트래픽이 반드시 VPN 터널만 통과하며, 로컬 ISP의 WAN 등 다른 인터페이스를 통해 라우팅될 수 없습니다. VPN 연결이 예기치 않게 끊어지면 일반 WAN으로 전환되지 않도록 모든 인터넷 트래픽을 완전히 차단합니다. 이를 통해 VPN 장애, 잘못된 클라이언트 DNS 설정 등으로 인한 VPN 누출을 방지합니다.

    이 기능은 [VPN 킬 스위치](https://cybernews.com/what-is-vpn/vpn-kill-switch/){target="_blank"}라고도 하며, 사용자 데이터가 온라인에 노출되는 것을 방지합니다. 일반적인 킬 스위치는 VPN 연결이 끊어지면 인터넷 액세스를 자동으로 차단합니다. GL.iNet 라우터의 Block Non-VPN Traffic 기능은 더 폭넓은 누출 방지 기능을 제공하며 다음 상황에 대응합니다.

    1. DNS 누출

    2. IPv6 누출

    3. WebRTC 누출

    4. VPN 연결 끊김

    5. VPN 연결이 설정되기 전에 실행된 애플리케이션

    6. 애플리케이션별 트래픽 누출

- **Allow Access WAN**: 활성화하면 VPN이 활성화된 동안에도 로컬 클라이언트 장치에서 WAN 측 서비스(예: 업스트림 서브넷의 프린터, NAS 및 기타 장치)에 액세스할 수 있습니다.

    ![VPN 클라이언트의 WAN 액세스 허용](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/allow_access_wan_diagram.jpg){class="glboxshadow gl-90-desktop"}

    위 다이어그램과 같이 이 기능을 활성화하면 로컬 장치에서 프린터와 NAS 등 업스트림 서브넷의 호스트에 연결할 수 있습니다.

    이 옵션은 주로 클라이언트가 업스트림 서브넷 내 장치에 액세스할 수 있도록 하기 위한 기능입니다. 그러나 라우터는 업스트림 서브넷 트래픽과 일반 인터넷 트래픽을 구분할 수 없습니다. 클라이언트 장치가 공인 IP를 통해 리소스에 직접 액세스하면 트래픽이 누출될 위험이 있습니다. 따라서 **Allow Access WAN**과 **Block Non-VPN Traffic**은 상호 배타적이며 동시에 활성화할 수 없습니다.

- **Services From GL.iNet Use VPN**: 활성화하면 GoodCloud, DDNS, rtty 서비스가 VPN 터널을 통해 패킷을 전송합니다. 이러한 서비스가 정상적으로 작동하려면 일반적으로 장치의 실제 IP 주소가 필요하므로 이 옵션은 기본적으로 비활성화되어 있습니다.

## VPN 서버 {#vpn-server}

라우터를 OpenVPN 또는 WireGuard 서버로 구성한 적이 없다면 페이지가 아래와 같이 표시됩니다. **Set Up Now**를 클릭하면 **OpenVPN Server** 또는 **WireGuard Server** 페이지로 이동하여 VPN 서버를 초기 설정할 수 있습니다.

![VPN 서버](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_setup.png){class="glboxshadow"}

OpenVPN 서버 또는 WireGuard 서버를 활성화하면 페이지에 다음과 같이 서버 상태가 표시됩니다.

![활성화된 VPN 서버](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_connected.png){class="glboxshadow"}

### 서버 옵션 {#server-options}

오른쪽의 톱니바퀴 아이콘을 클릭하여 OpenVPN 또는 WireGuard 서버 옵션을 여세요.

![VPN 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_options.png){class="glboxshadow"}

OpenVPN 서버 옵션은 다음과 같이 표시됩니다.

![OpenVPN 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_options_ovpn.png){class="glboxshadow"}

WireGuard 서버 옵션은 다음과 같이 표시됩니다.

![WireGuard 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_options_wg.png){class="glboxshadow"}

* **Remote Access LAN**: 활성화하면 VPN 터널을 통해 서버의 LAN 서브넷 내 리소스에 액세스할 수 있습니다.

* **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소를 라우터의 VPN 터널 IP로 다시 씁니다. 원격 피어가 로컬 LAN 서브넷을 알고 있는 사이트 간 연결(site-to-site) 구성에서만 이 옵션을 비활성화하세요.

    아래와 같이 IP 마스커레이딩이 활성화된 상태에서 집 LAN의 NAS(192.168.8.100)가 터널을 통해 여행지의 노트북(192.168.10.200)으로 트래픽을 보내면, 집의 라우터는 출발지 IP를 `192.168.8.100`에서 VPN 서버의 터널 주소인 `10.1.0.1`로 다시 씁니다. 따라서 원격 측에서는 이 트래픽이 서버의 로컬 LAN이 아니라 서버에서 시작된 것으로 인식합니다.

    ![IP 마스커레이딩](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/ip_masquerading.png){class="glboxshadow"}

* **MTU**: Maximum Transmission Unit(최대 전송 단위)의 약자입니다. 터널에 설정한 MTU 값은 구성 파일의 MTU 설정보다 우선 적용됩니다.

* **Client to Client**: 활성화하면 이 서버에 연결된 VPN 클라이언트끼리 VPN 터널 IP를 통해 서로 액세스할 수 있습니다. 클라이언트가 서로의 LAN 서브넷에도 액세스하도록 하려면 VPN 서버에 해당 원격 LAN 서브넷을 알리는 라우팅 규칙을 추가해야 합니다.

### 서버 라우팅 규칙 {#server-route-rule}

오른쪽의 경로 아이콘을 클릭하여 필요에 따라 OpenVPN 또는 WireGuard 라우팅 규칙을 지정하세요.

![서버 라우팅 규칙](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_route_rule.png){class="glboxshadow"}

OpenVPN 서버 라우팅 규칙은 다음과 같이 표시됩니다. **Add Route Rule**을 클릭하고 **Target Address**와 **Gateway**를 입력한 다음, 녹색 체크 아이콘을 클릭하여 적용하세요.

![OpenVPN 서버 라우팅 규칙](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_route_rule_ovpn.png){class="glboxshadow"}

WireGuard 서버 라우팅 규칙은 다음과 같이 표시됩니다. **Add Route Rule**을 클릭하고 **Target Address**와 **Gateway**를 입력한 다음, 녹색 체크 아이콘을 클릭하여 적용하세요.

![WireGuard 서버 라우팅 규칙](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_route_rule_wg.png){class="glboxshadow"}

**참고**: 서버 라우팅 규칙을 사용하면 각 규칙의 대상 주소, 게이트웨이 및 기타 매개변수를 지정하여 VPN 서버에 사용자 지정 라우팅 항목을 정의할 수 있습니다. 수동으로 구성한 항목은 VPN 구성 파일의 기본 라우팅 설정보다 우선 적용되며, 어떤 클라이언트 트래픽을 암호화된 터널을 통해 라우팅할지 결정합니다.

### 전역 옵션 {#global-options_1}

오른쪽 위의 **Global Options**를 클릭하여 VPN 서버의 고급 설정을 구성하세요.

![VPN 서버 전역 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_global_options_1.png){class="glboxshadow"}

![VPN 서버 전역 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.7/vpnserver_global_options_2.png){class="glboxshadow"}

- **VPN Cascading**: 활성화하면 이 라우터가 VPN 서버와 VPN 클라이언트로 동시에 작동할 때, 이 라우터의 VPN 서버에 연결된 원격 VPN 클라이언트의 트래픽이 라우터가 VPN 클라이언트로 사용하는 업스트림 VPN 터널을 통해 라우팅됩니다. [VPN 캐스케이딩 자세히 알아보기](../tutorials/how_to_use_vpn_cascading_on_glinet_routers.md).

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
