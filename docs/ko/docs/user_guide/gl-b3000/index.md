# Marble (GL-B3000) 사용자 가이드 {#marble-gl-b3000-user-guide}

## 제품 개요 {#product-overview}

Marble (GL-B3000) 라우터는 그 자체로 하나의 예술 작품으로, 좋아하는 작품을 담아 생활 공간을 돋보이게 하는 액자 형태로 설계되었습니다. 시각적인 즐거움뿐 아니라 Wi-Fi 6와 VPN 기능을 지원하여 뛰어난 성능도 제공합니다.

![gl-b3000 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/hardware_info/b3000_interface.png){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

- Marble (GL-B3000) 1개
- 사용자 설명서 1개
- 감사 카드 1개
- 이더넷 케이블 1개
- 벽면 장착 키트 1개
- 접착 패드 1개
- 라우터 받침대 1개
- 액자 1개(선택 사항)
- 전원 어댑터 1개
- 변환기 1개(배송 국가에 따라 제공)

![패키지 구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/first_time_setup/b3000_unboxing.jpg){class="glboxshadow"}

## Marble 설정 방법 {#how-to-set-up-marble}

설치 및 설정 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/AiIC_HdJfws" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<iframe width="560" height="315" src="https://www.youtube.com/embed/-U2WTVYRkPU" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. 라우터에 연결한 다음 콘센트에 꽂으세요. 라우터가 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷 케이블을 사용하여 컴퓨터, 노트북, 스마트폰 등의 장치를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치에서 Settings -> WLAN으로 이동하고 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾은 다음 비밀번호를 입력하세요. 기본 네트워크 이름과 비밀번호는 라우터 라벨에서 확인할 수 있습니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인하세요. 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 설정하는 경우에 적용됩니다. GL.iNet 앱을 사용하려면 [앱을 다운로드하고](https://www.gl-inet.com/app/){target="_blank"} 화면의 지침을 따르세요.

이더넷과 리피터 중 지원되는 인터넷 연결 방법 하나를 사용하여 Marble을 설정하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 인터넷 연결을 두 개 설정하세요.

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/internet/b3000_ethernet.jpg){class="glboxshadow"}

    라우터의 WAN 포트와 업스트림 장치(예: 모뎀)를 이더넷 케이블로 연결하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Ethernet 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [이더넷 케이블을 통해 인터넷에 연결](../../interface_guide/internet_ethernet.md) 문서를 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/internet/b3000_repeater.jpg){class="glboxshadow"}

    1. 웹 관리 패널의 INTERNET 페이지에서 Repeater 섹션을 찾고 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi 네트워크를 선택하세요.
    3. 네트워크 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Repeater 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [기존 Wi-Fi 네트워크를 통해 인터넷에 연결](../../interface_guide/internet_repeater.md) 문서를 참조하세요.

---

다음 섹션에서는 Marble 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 2가지 인터넷 액세스 방식(Ethernet, Repeater)을 구성할 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 5 GHz 및 2.4 GHz Wi-Fi 네트워크의 설정을 구성할 수 있습니다. Wi-Fi 활성화/비활성화, 송신 출력 설정, Wi-Fi 이름(SSID) 지정, Wi-Fi 보안 모드 선택, Wi-Fi 비밀번호 설정, SSID 표시 여부 구성, Wi-Fi 모드·대역폭·채널 선택이 포함됩니다.

무선 설정을 구성하려면 [무선](../../interface_guide/wireless_v4.8.md)을 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치 정보가 표시됩니다. 각 클라이언트의 장치 이름, 연결 유형(이더넷 또는 Wi-Fi), IP 및 MAC 주소, 다운로드 및 업로드 속도, 전체 트래픽을 확인할 수 있으며 클라이언트 차단 등의 작업을 수행할 수 있습니다.

클라이언트를 설정하려면 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

## VPN {#vpn}

웹 관리 패널 왼쪽에서 **VPN** 메뉴로 이동하세요.

VPN(가상 사설망)은 장치와 VPN 서버 사이에 안전한 암호화 터널을 생성합니다. VPN 클라이언트의 개인정보 보호와 보안을 강화하고 VPN 서버 측의 원격 네트워크에 액세스할 수 있도록 합니다.

OpenVPN은 가상 사설망 기술을 사용하여 안전한 사이트 간 연결(site-to-site) 또는 지점 간 연결(point-to-point)을 설정하는 오픈 소스 VPN 프로토콜입니다.

WireGuard®는 최신 암호화 기술을 사용하는 간단하고 빠른 현대적인 VPN입니다. IPSec보다 빠르고 간단하며 가볍고 유용하면서도 복잡한 설정의 부담을 줄이는 것을 목표로 합니다.

아래 탭을 클릭하여 GL.iNet 라우터의 VPN 기능을 확인하세요.

=== "VPN Dashboard"

    VPN Dashboard에는 라우팅 규칙, 연결된 서버, 트래픽 통계, 클라이언트 가상 IP, 연결 로그 등 VPN 연결 세부 정보가 표시됩니다. 또한 VPN 킬 스위치, IP 마스커레이딩, MTU 등의 고급 설정을 구성할 수 있습니다. 자세한 내용은 [VPN Dashboard](../../interface_guide/vpn_dashboard.md)를 참조하세요.

=== "OpenVPN Client"

    OpenVPN Client 페이지에서는 통합된 VPN 서비스인 NordVPN에 로그인하고 VPN 연결에 사용할 프로필을 간편하게 다운로드할 수 있습니다. 다른 VPN 서비스에 가입한 경우 구성 파일을 수동으로 업로드할 수도 있습니다. 자세한 내용은 [OpenVPN 클라이언트](../../interface_guide/openvpn_client.md)를 참조하세요.

=== "OpenVPN Server"

    OpenVPN Server 페이지에서는 라우터를 OpenVPN 서버로 설정할 수 있습니다. 터널 IP, 전송 프로토콜, 수신 대기 포트, 인증 방법 등의 매개변수를 변경하려면 클라이언트 연결에 사용할 구성 파일을 내보내기 전에 이 페이지에서 직접 설정할 수 있습니다. 자세한 내용은 [OpenVPN 서버](../../interface_guide/openvpn_server.md)를 참조하세요.

=== "WireGuard Client"

    WireGuard Client 페이지에서는 일부 통합 VPN 서비스에 로그인하고 VPN 연결에 사용할 프로필을 간편하게 다운로드할 수 있습니다. 다른 VPN 서비스에 가입한 경우 구성 파일을 수동으로 업로드할 수도 있습니다. 자세한 내용은 [WireGuard 클라이언트](../../interface_guide/wireguard_client.md)를 참조하세요.

=== "WireGuard Server"

    WireGuard Server 페이지에서는 라우터를 WireGuard 서버로 설정할 수 있습니다. Tunnel IP, Listen Port, PrivateKey&PublicKey 등의 매개변수를 변경하려면 클라이언트 연결에 사용할 구성 파일을 내보내기 전에 이 페이지에서 직접 설정할 수 있습니다. 자세한 내용은 [WireGuard 서버](../../interface_guide/wireguard_server.md)를 참조하세요.

=== "Tor"

    Tor는 익명으로 인터넷에 액세스할 수 있도록 하는 개인정보 보호 중심 서비스입니다. Tor를 설정하려면 다음 튜토리얼을 따르세요.

    * [Tor 설정 방법](../../interface_guide/tor.md)

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 라우터의 기능을 확장하는 추가 기능입니다. 플러그인을 설정하려면 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 원격으로 네트워크에 액세스할 수 있습니다. 동적 DNS를 설정하려면 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} 서비스는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 쉽고 간편한 방법을 제공합니다.

    GoodCloud를 설정하려면 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

=== "AdGuard Home"

    AdGuard Home은 광고와 추적을 차단하여 사용자를 보호하는 타사 도구입니다.

    AdGuard Home을 활성화하는 방법은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

<br>

=== "자녀 보호"

    자녀 보호 기능은 자녀의 장치를 관리하고 제어하도록 설계된 설정 모음입니다. 화면 사용 시간 제한과 특정 콘텐츠에 대한 액세스 제한이 포함됩니다. Marble은 자녀 보호 기능으로 GL.iNet이 개발한 로컬 버전과 자녀 보호 앱인 Bark의 통합 버전, 두 가지 옵션을 제공합니다.

    자녀 보호 기능을 설정하려면 [자녀 보호](../../interface_guide/parental_control.md)를 참조하세요.

=== "ZeroTier"

    ZeroTier는 장치를 가상 네트워크에 연결할 수 있도록 하는 VPN 서비스입니다. ZeroTier를 설정하려면 [ZeroTier](../../interface_guide/zerotier.md)를 참조하세요.

=== "Tailscale"

    Tailscale은 어디서나 장치와 애플리케이션에 액세스할 수 있도록 하는 VPN 서비스입니다. Tailscale을 설정하려면 [Tailscale](../../interface_guide/tailscale.md)를 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK** 메뉴로 이동하세요.

=== "방화벽"

    Firewall 페이지에서는 네트워크에 필요한 보안 강화 기능을 제공합니다. Port Forwarding, Open Ports, DMZ 등의 기능이 포함됩니다. 이러한 도구를 사용하면 네트워크 트래픽 흐름을 관리하고 사용자 지정하여 보안을 강화할 수 있습니다.

    * Port Forwarding: 인터넷의 특정 트래픽을 네트워크 내 지정된 장치로 리디렉션하여 게임 서버나 웹 서버 등의 서비스에 액세스할 수 있도록 합니다.
    * Open Ports: 라우터에서 열려 있는 포트를 모니터링하고 제어하여 무단 액세스와 잠재적인 보안 위협을 방지하는 데 도움이 됩니다.
    * DMZ(비무장 지대): 모든 인바운드 트래픽을 한 장치로 전달하여 해당 장치를 인터넷에 노출합니다.

    자세한 내용은 [방화벽](../../interface_guide/firewall.md) 문서를 참조하세요.

=== "Multi-WAN"

    Multi-WAN은 이더넷과 리피터 등 여러 인터넷 연결을 라우터에 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 다른 인터넷 연결로 자동 전환합니다. 이를 통해 원활하고 중단 없는 인터넷 액세스를 보장합니다.

    Multi-WAN을 설정하려면 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN 페이지에서는 라우터의 로컬 영역 네트워크 설정을 관리하고 구성할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Router IP Address: 네트워크 구성에 더 적합하도록 라우터의 IP 주소를 변경합니다.
    * Netmask: 네트워크 크기와 IP 주소 범위를 결정하는 서브넷 마스크를 설정합니다.
    * DHCP: 네트워크의 장치에 IP 주소를 자동 할당하는 DHCP(Dynamic Host Configuration Protocol)를 활성화하거나 구성합니다.
    * Address Reservation: 특정 장치가 DHCP 서버에서 항상 같은 IP 주소를 받도록 해당 장치에 특정 IP 주소를 예약합니다.

    자세한 내용은 [LAN](../../interface_guide/lan.md) 문서를 참조하세요.

=== "게스트 네트워크"

    Guest Network 페이지에서는 방문자를 위한 별도의 네트워크를 만들고 관리할 수 있으며, 메인 네트워크의 보안을 유지하면서 방문자에게 인터넷 액세스를 제공합니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * Gateway: 게스트 네트워크의 게이트웨이 IP 주소를 설정합니다.
    * DHCP: 게스트 네트워크에 연결되는 장치에 IP 주소를 자동 할당하도록 DHCP(Dynamic Host Configuration Protocol)를 구성합니다.

    게스트 네트워크는 방문자에게 인터넷 액세스를 제공하고 게스트 트래픽을 메인 네트워크에서 격리하여 메인 네트워크의 보안과 성능에 미칠 수 있는 영향을 줄입니다. 자세한 내용은 [게스트 네트워크](../../interface_guide/guest_network.md) 문서를 참조하세요.

<br>

=== "DNS"

    DNS 페이지에서는 라우터의 도메인 이름 시스템 설정을 사용자 지정하여 보안과 성능을 모두 향상할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Encrypted DNS: 웹 탐색 데이터의 감시나 변조를 방지하도록 암호화된 DNS를 구성하여 개인정보 보호와 보안을 확보합니다.
    * Manual DNS: 원하는 DNS 서버를 수동으로 설정하여 DNS 쿼리를 사용자 지정 방식으로 제어하고 이름 확인 시간을 단축할 수 있습니다.
    * DNS Proxy: 장치의 DNS 요청을 지정된 DNS 서버를 통해 라우팅하도록 DNS 프록시를 활성화하여 DNS 트래픽을 한층 더 세밀하게 제어합니다.

    이러한 설정을 통해 특정 요구 사항에 맞게 네트워크의 DNS 성능과 보안을 최적화할 수 있습니다. 자세한 내용은 [DNS](../../interface_guide/dns.md) 문서를 참조하세요.

=== "네트워크 모드"

    Network Mode 페이지에서는 라우터가 여러 모드로 작동하도록 구성하여 다양한 네트워킹 요구에 유연하게 대응할 수 있습니다. 사용할 수 있는 모드는 다음과 같습니다.

    * Router: 표준 라우터로 작동하여 로컬 네트워크와 인터넷 사이의 트래픽을 관리하고 NAT, 방화벽, DHCP 등의 기능을 제공합니다.
    * Access Point: 트래픽을 라우팅하지 않고 무선 연결을 제공하여 기존 유선 네트워크를 확장하는 액세스 포인트로 작동합니다.
    * Extender: 기존 무선 네트워크의 신호를 증폭하여 더 넓은 영역을 커버하고 음영 지역을 없애는 범위 확장기로 작동합니다.
    * WDS(Wireless Distribution System): Extender와 비슷하며, 메인 라우터가 WDS 모드를 지원하는 경우 WDS를 선택하세요.

    자세한 내용은 [네트워크 모드](../../interface_guide/network_mode.md) 문서를 참조하세요.

=== "IPv6"

    IPv6 페이지에서는 네트워크의 IPv6 설정을 구성하여 최신 인터넷 프로토콜을 지원할 수 있습니다. 이 페이지에서 IPv6을 활성화하고 네트워크 요구 사항에 맞게 네 가지 모드 중 하나를 선택할 수 있습니다.

    * Native: ISP에서 IPv6 주소를 직접 받아 간편하고 효율적인 네이티브 IPv6 연결을 제공합니다.
    * Passthrough: 라우터가 직접 IPv6 라우팅을 처리하지 않고 IPv6 트래픽이 라우터를 통과하여 네트워크의 장치에 도달하도록 하여 사실상 연결을 브리지합니다.
    * NAT6: IPv6용 네트워크 주소 변환(NAT6)을 사용하여 IPv4의 NAT와 유사하게 내부 및 외부 IPv6 주소를 변환합니다.
    * Static IPv6: 라우터의 고정 IPv6 주소를 수동으로 구성하여 일관된 연결과 네트워크 서비스의 간편한 관리를 위한 고정 주소를 제공합니다.

    이러한 모드는 다양한 네트워크 환경에 맞는 유연한 IPv6 구성 옵션을 제공합니다. 자세한 내용은 [IPv6](../../interface_guide/ipv6.md) 문서를 참조하세요.

=== "MAC 주소"

    MAC Address 페이지에서는 라우터와 연결된 MAC(Media Access Control) 주소를 확인하고 관리할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Factory Default: 라우터의 Ethernet 및 Repeater 모드 기본 MAC 주소를 표시하여 원래 하드웨어 설정의 기준으로 사용할 수 있습니다.
    * Clone: 특정 클라이언트 장치의 MAC 주소를 복제합니다. 네트워크 액세스가 특정 장치로 제한된 경우에 특히 유용합니다.
    * Manual: 라우터의 사용자 지정 MAC 주소를 수동으로 지정합니다. 또한 Random 버튼을 사용하여 무작위 MAC 주소를 생성할 수 있어 유연성과 개인정보 보호가 향상됩니다.

    이러한 기능으로 라우터의 MAC 주소를 효과적으로 관리하여 다양한 네트워크 환경에서 호환성과 유연성을 확보할 수 있습니다. 자세한 내용은 [MAC 주소](../../interface_guide/mac_address.md) 문서를 참조하세요.

<br>

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 AdGuard Home, 암호화된 DNS 및 VPN 등 메인 라우터에 없을 수 있는 기능을 추가하여 메인 라우터의 기능을 확장합니다. 드롭인 게이트웨이를 설정하려면 [드롭인 게이트웨이 설정 방법](../../tutorials/how_to_set_up_drop_in_gateway.md)을 참조하세요.

=== "IGMP 스누핑"

    IGMP Snooping 페이지에서는 네트워크 내 멀티캐스트 트래픽 관리를 최적화하는 설정을 구성할 수 있습니다. IGMP 스누핑은 IGMP 프로토콜 패킷을 수신하고 정보를 추출하여 계층 2 멀티캐스트 포워딩 테이블을 생성하고 유지합니다. 이를 통해 멀티캐스트 그룹 데이터가 해당 그룹에 가입한 호스트에만 전달되므로 원치 않는 멀티캐스트 트래픽이 다른 호스트에 도달하지 않도록 합니다.

    이러한 설정은 특히 비디오 스트리밍이나 온라인 게임처럼 멀티캐스트 트래픽이 많은 환경에서 네트워크 성능과 효율성을 최적화하는 데 도움이 됩니다. 자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md) 문서를 참조하세요.

=== "네트워크 가속"

    Network Acceleration 페이지에서는 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높이는 기능을 활성화하여 전반적인 네트워크 성능을 향상할 수 있습니다. 다만 네트워크 가속을 활성화하면 특정 기능과 충돌할 수 있습니다. 자세한 내용은 [네트워크 가속](../../interface_guide/network_acceleration.md) 문서를 참조하세요.

=== "NAT 설정"

    NAT Settings 페이지에서는 네트워크 주소 변환(NAT) 설정을 구성하여 특정 애플리케이션을 최적화하고 네트워크 성능을 개선할 수 있습니다. 자세한 내용은 [NAT Settings](../../interface_guide/nat_settings.md) 문서를 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서 다음 항목을 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악합니다.
    * Memory Usage: 사용 중인 라우터 메모리 용량을 확인하여 리소스를 관리합니다.
    * Flash Usage: 라우터 플래시 저장 공간의 사용량을 확인하여 펌웨어와 구성 데이터를 저장할 공간이 충분한지 확인합니다.
    * System Info: 펌웨어 버전, 가동 시간 및 네트워크 상태 등 라우터 시스템의 상세 정보를 확인합니다.
    * LED Control: 라우터 LED를 켜거나 꺼서 장치 표시등을 사용자 지정합니다.

    이러한 기능은 라우터 작동을 효과적으로 관리하고 모니터링하는 데 필요한 정보와 제어 기능을 제공합니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md) 문서를 참조하세요.

=== "업그레이드"

    Upgrade 페이지에서는 라우터 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 향상하고 새로운 기능을 사용할 수 있습니다. 이 페이지에서는 두 가지 업그레이드 옵션을 제공합니다.

    * Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 사용할 수 있으면 최신 버전을 설치할 수 있습니다.
    * Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하므로 업그레이드 버전과 시기를 직접 제어할 수 있습니다.

    이러한 옵션을 통해 최신 개선 사항과 수정 사항을 적용하여 라우터를 최신 상태로 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 라우터 LED를 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄입니다.
    * Schedule Reboot: 지정한 간격으로 라우터가 자동으로 재부팅되도록 구성하여 최적의 성능과 안정성을 유지합니다.
    * 5GHz Wi-Fi Status Schedule: 특정 시간에 5GHz Wi-Fi 대역을 활성화하거나 비활성화하는 일정을 만들어 네트워크 사용과 에너지 효율을 최적화합니다.
    * 2.4GHz Wi-Fi Status Schedule: 2.4GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 사용 가능 여부와 전력 소비를 더욱 효과적으로 관리합니다.

    이러한 일정 옵션을 통해 라우터 작동을 더욱 세밀하게 제어하고 특정 요구 사항과 선호에 맞게 조정할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md) 문서를 참조하세요.

=== "시간대"

    Time Zone 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간에 따른 정확한 타임스탬프가 표시되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성을 올바르게 실행하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

<br>

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 액세스하여 문제를 해결하고 성능을 모니터링할 수 있습니다. 이 페이지에는 다음이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널 작업 및 이벤트와 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류를 기록하여 중요한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터에서 사용하는 경우 Nginx 웹 서버의 로그로, 웹 트래픽과 서버 작업을 자세히 기록합니다.

    또한 이 페이지에는 수집된 모든 로그를 기술 지원 분석용으로 내보낼 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "보안"

    Security 페이지에서는 네트워크와 라우터를 무단 액세스로부터 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 포함됩니다.

    * Admin Password: 권한이 있는 사용자만 설정을 수정할 수 있도록 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경합니다.
    * Local Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스에 액세스하는 것을 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서 라우터 인터페이스에 액세스하는 것을 구성하고 제한하여 외부 위협에 대한 보안을 강화합니다.

    이러한 설정은 라우터와 연결된 장치를 모두 보호하고 안전한 네트워크 환경을 유지하는 데 도움이 됩니다. 자세한 내용은 [보안](../../interface_guide/security.md) 문서를 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 재설정하여 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정에서 현재 설치된 펌웨어 버전의 기본 설정으로 복원됩니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md) 문서를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터 설정과 기능을 세밀하게 조정할 수 있으며, 상세한 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정 기능이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md) 문서를 참조하세요.
