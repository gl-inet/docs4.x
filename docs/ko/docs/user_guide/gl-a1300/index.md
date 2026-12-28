# Slate Plus (GL-A1300) 사용자 가이드 {#slate-plus-gl-a1300-user-guide}

## 제품 개요 {#product-overview}

Slate Plus (GL-A1300)는 네트워크 안정성과 효율적인 VPN 암호화 처리를 위해 최적화된 강력한 CPU를 탑재한 포켓형 여행용 라우터입니다. 최신 보안 기능을 포함하며 최신 OpenWrt 운영 체제로 작동합니다. VPN 네트워크 사용량이 많고 여행을 자주 하는 사용자를 위해 설계되었습니다.

![GL-A1300 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/hardware_info/gl-a1300_interface.jpg){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

패키지에 포함된 어댑터는 배송 국가에 따라 다릅니다.

패키지에는 다음 구성품이 포함되어 있습니다.

- 사용자 설명서 1개
- Slate Plus (GL-A1300) 1개
- 이더넷 케이블 1개
- 감사 카드 1개
- 전원 어댑터 1개
- 변환기 1개(배송 국가에 따라 제공)

![gl-a1300 개봉](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/first_time_setup/gl-a1300_unboxing.png){class="glboxshadow"}

## Slate Plus 설정 방법 {#how-to-set-up-slate-plus}

설정 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/zhY7AqmKJAc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

자세한 내용은 [최초 설정](../../faq/first_time_setup.md)을 참조하세요.

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. 라우터에 연결한 다음 콘센트에 꽂으세요. 라우터가 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 통해 컴퓨터, 노트북, 스마트폰 등의 장치를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치에서 Settings -> WLAN으로 이동하고 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾은 다음 비밀번호를 입력하세요. 기본 네트워크 이름과 비밀번호는 라우터 하단 라벨에서 확인할 수 있습니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인하세요. 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

Wi-Fi 정보를 확인하면서, 정보를 변경한 경우에는 업데이트된 인증 정보를 사용하여 장치를 라우터의 Wi-Fi에 다시 연결해야 한다는 점에 유의하세요.

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 설정하는 경우에 적용됩니다. GL.iNet 앱을 사용하려면 [앱을 다운로드하고](https://www.gl-inet.com/app/){target="_blank"} 화면의 지침을 따르세요.

이더넷, 리피터, 테더링, 셀룰러 중 지원되는 인터넷 연결 방법 하나를 사용하여 Slate Plus를 설정하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 인터넷 연결을 둘 이상 설정하세요.

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_ethernet.png){class="glboxshadow"}

    라우터의 WAN 포트와 업스트림 장치(예: 모뎀)를 이더넷 케이블로 연결하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Ethernet 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [이더넷 케이블을 통해 인터넷에 연결](../../interface_guide/internet_ethernet.md)을 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_repeater.png){class="glboxshadow"}

    1. 웹 관리 패널의 INTERNET 페이지에서 Repeater 섹션을 찾고 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi 네트워크를 선택하세요.
    3. 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Repeater 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [기존 Wi-Fi 네트워크를 통해 인터넷에 연결](../../interface_guide/internet_repeater.md)을 참조하세요.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_tethering.png){class="glboxshadow"}

    1. USB 케이블을 사용하여 스마트폰 또는 USB 동글 등의 모바일 장치를 라우터의 USB 포트에 연결하세요.
    2. 모바일 장치에서 Settings로 이동하여 USB Tethering을 활성화하세요.
    3. 웹 관리 패널의 INTERNET 페이지에서 Tethering 섹션의 **Connect**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Tethering 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [USB 테더링을 통해 인터넷에 연결](../../interface_guide/internet_tethering.md)을 참조하세요.

=== "셀룰러"

    ![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_cellular.png){class="glboxshadow"}

    셀룰러 USB 모뎀을 라우터의 USB 포트에 연결하세요. USB 모뎀의 인터넷을 연결된 모든 장치와 공유할 때 유용합니다.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Cellular 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [셀룰러를 통해 인터넷에 연결](../../interface_guide/internet_cellular.md)을 참조하세요.

---

다음 섹션에서는 Slate Plus 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다. 자세한 내용은 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 5 GHz 및 2.4 GHz Wi-Fi 네트워크의 설정을 구성할 수 있습니다. Wi-Fi 활성화, 송신 출력 설정, Wi-Fi 이름(SSID) 지정, Wi-Fi 보안 모드 및 비밀번호 선택, SSID 표시 여부 구성, Wi-Fi 모드·대역폭·채널 선택이 포함됩니다. 자세한 내용은 [무선](../../interface_guide/wireless_v4.8.md)을 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치 정보가 표시됩니다. 각 클라이언트의 이름, IP 및 MAC 주소, 다운로드 및 업로드 속도, 전체 트래픽을 확인할 수 있으며 클라이언트 차단 등의 작업을 수행할 수 있습니다. 자세한 내용은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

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

    Tor는 The Onion Router의 약자로, 인터넷에서 익명 통신을 지원하는 개인정보 보호 중심 네트워크입니다. 자원봉사자가 운영하는 여러 서버(노드)를 통해 인터넷 트래픽을 라우팅하여 사용자의 위치와 인터넷 이용 활동을 숨기고 온라인 활동을 추적하기 어렵게 합니다. 자세한 내용은 [Tor 설정 방법](../../interface_guide/tor.md)을 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하여 기능을 사용자 지정하고 확장하는 소프트웨어 구성 요소입니다. 자세한 내용은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 원격으로 네트워크에 액세스할 수 있습니다. 자세한 내용은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} 클라우드 관리 서비스는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 쉽고 간편한 방법을 제공합니다. 자세한 내용은 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

=== "네트워크 저장소"

    네트워크 저장소는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 파일을 공유할 수 있도록 하는 중앙 집중식 데이터 저장 솔루션입니다. 자세한 내용은 [네트워크 저장소](../../interface_guide/network_storage.md)를 참조하세요.

<br>

=== "AdGuard Home"

    AdGuard Home은 DNS 서버로 작동하여 홈 네트워크에 연결된 모든 장치에서 원치 않는 콘텐츠를 필터링하는 네트워크 전체 광고 및 추적기 차단 솔루션입니다. 자세한 내용은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

=== "자녀 보호"

    자녀 보호 기능은 자녀의 장치를 관리하고 제어하도록 설계되었습니다. 화면 사용 시간을 제한하고 특정 콘텐츠에 대한 액세스를 제한할 수 있습니다. 자세한 내용은 [자녀 보호](../../interface_guide/parental_control.md)를 참조하세요.

=== "ZeroTier"

    ZeroTier는 인터넷을 통해 안전한 가상 네트워크를 만들고 장치를 같은 로컬 네트워크에 있는 것처럼 연결할 수 있는 소프트웨어 정의 네트워킹 솔루션입니다. 자세한 내용은 [ZeroTier](../../interface_guide/zerotier.md)를 참조하세요.

=== "Tailscale"

    Tailscale은 어디서나 장치와 애플리케이션에 액세스할 수 있도록 하는 VPN 서비스입니다. 자세한 내용은 [Tailscale](../../interface_guide/tailscale.md)을 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK** 메뉴로 이동하세요.

=== "방화벽"

    Firewall 페이지에서는 네트워크에 필요한 보안 강화 기능을 제공합니다. Port Forwarding, Open Ports, DMZ 등의 기능이 포함됩니다. 이러한 도구를 사용하면 네트워크 트래픽 흐름을 관리하고 사용자 지정하여 보안을 강화할 수 있습니다.

    * Port Forwarding: 인터넷의 특정 트래픽을 네트워크 내 지정된 장치로 리디렉션하여 게임 서버나 웹 서버 등의 서비스에 액세스할 수 있도록 합니다.
    * Open Ports: 라우터에서 열려 있는 포트를 모니터링하고 제어하여 무단 액세스와 잠재적인 보안 위협을 방지하는 데 도움이 됩니다.
    * DMZ(비무장 지대): 모든 인바운드 트래픽을 한 장치로 전달하여 해당 장치를 인터넷에 노출합니다.

    자세한 내용은 [방화벽](../../interface_guide/firewall.md)을 참조하세요.

=== "Multi-WAN"

    Multi-WAN은 이더넷, 리피터, 테더링 등 여러 인터넷 연결을 라우터에 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 다른 인터넷 연결로 자동 전환합니다. 이를 통해 원활하고 중단 없는 인터넷 액세스를 보장합니다. 자세한 내용은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN(로컬 영역 네트워크)은 집이나 사무실과 같이 제한된 지리적 영역 내의 컴퓨터와 장치를 연결하는 네트워크입니다. 고속 데이터 전송과 리소스 공유를 지원하여 장치가 서로 효율적으로 통신할 수 있도록 합니다. 자세한 내용은 [LAN](../../interface_guide/lan.md)을 참조하세요.

=== "게스트 네트워크"

    IPv4 사설 주소 범위인 192.168.0.0/16, 172.16.0.0/12 또는 10.0.0.0/8 내에서 서브넷을 설정하고, 게이트웨이 및 넷마스크 IP 주소를 지정하며, 게스트 네트워크의 AP 격리와 같은 보안 설정을 구성할 수 있습니다. 자세한 내용은 [게스트 네트워크](../../interface_guide/guest_network.md)를 참조하세요.

<br>

=== "DNS"

    DNS 페이지에서는 사용자 지정 DNS 서버 설정, DNS 리바인딩 공격 보호 활성화, 모든 클라이언트의 DNS 설정 재정의, 사용자 지정 DNS가 VPN DNS를 재정의하도록 허용하는 설정을 구성할 수 있습니다. 업스트림 장치에서 자동으로 가져온 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 수동으로 지정할 수 있습니다. 자세한 내용은 [DNS](../../interface_guide/dns.md)를 참조하세요.

=== "네트워크 모드"

    네트워크 모드는 장치가 네트워크에 연결하고 다른 장치와 통신하는 방식을 결정하는 구성 설정입니다. 자세한 내용은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 Internet Protocol 버전입니다. 훨씬 더 큰 주소 공간을 제공하여 사실상 무제한에 가까운 고유 IP 주소를 사용할 수 있으므로 인터넷에 연결되는 장치 수 증가에 대응하는 데 필수적입니다. 자세한 내용은 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

=== "MAC 주소"

    MAC Address 페이지에서는 라우터와 연결된 MAC(Media Access Control) 주소를 확인하고 관리할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Factory Default: 라우터의 Ethernet 및 Repeater 모드 기본 MAC 주소를 표시하여 원래 하드웨어 설정의 기준으로 사용할 수 있습니다.
    * Clone: 특정 클라이언트 장치의 MAC 주소를 복제합니다. 네트워크 액세스가 특정 장치로 제한된 경우에 특히 유용합니다.
    * Manual: 라우터의 사용자 지정 MAC 주소를 수동으로 지정합니다. 또한 Random 버튼을 사용하여 무작위 MAC 주소를 생성할 수 있어 유연성과 개인정보 보호가 향상됩니다.

    이러한 기능으로 라우터의 MAC 주소를 효과적으로 관리하여 다양한 네트워크 환경에서 호환성과 유연성을 확보할 수 있습니다. 자세한 내용은 [MAC 주소](../../interface_guide/mac_address.md)를 참조하세요.

<br>

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 AdGuard Home, 암호화된 DNS 및 VPN 클라이언트를 포함하여 메인 라우터의 기능을 확장합니다. 자세한 내용은 [드롭인 게이트웨이](../../interface_guide/drop-in_gateway.md)를 참조하세요.

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 네트워크 최적화 기술입니다. 자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

=== "NAT 설정"

    NAT Settings 페이지에서는 Full Cone NAT 및 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다. 자세한 내용은 [NAT 설정](../../interface_guide/nat_settings.md)을 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서 다음 항목을 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악합니다.
    * Memory Usage: 사용 중인 라우터 메모리 용량을 확인하여 리소스를 관리합니다.
    * LED Control: 라우터 LED를 켜거나 꺼서 장치 표시등을 사용자 지정합니다.
    * Flash Usage: 라우터 플래시 저장 공간의 사용량을 확인하여 펌웨어와 구성 데이터를 저장할 공간이 충분한지 확인합니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N 등 라우터 시스템의 상세 정보를 확인합니다.
    * External Storage: USB 드라이브 또는 TF 카드와 같이 라우터에 연결된 외부 저장 장치의 상태를 확인합니다.

    이러한 기능은 라우터 작동을 효과적으로 관리하고 모니터링하는 데 필요한 정보와 제어 기능을 제공합니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md)를 참조하세요.

=== "업그레이드"

    Upgrade 페이지에서는 라우터 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 향상하고 새로운 기능을 사용할 수 있습니다. 이 페이지에서는 두 가지 업그레이드 옵션을 제공합니다.

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 사용할 수 있으면 최신 버전을 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하므로 업그레이드 버전과 시기를 직접 제어할 수 있습니다.

    이러한 옵션을 통해 최신 개선 사항과 수정 사항을 적용하여 라우터를 최신 상태로 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md)를 참조하세요.

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 라우터 LED를 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄입니다.
    * Schedule Reboot: 지정한 간격으로 라우터가 자동으로 재부팅되도록 구성하여 최적의 성능과 안정성을 유지합니다.
    * Wi-Fi Status Schedule: 5GHz / 2.4GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 사용 가능 여부와 전력 소비를 더욱 효과적으로 관리합니다.

    이러한 일정 옵션을 통해 라우터 작동을 더욱 세밀하게 제어하고 특정 요구 사항과 기본 설정에 맞게 조정할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md)을 참조하세요.

<br>

=== "시간대"

    Time Zone 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간에 따른 정확한 타임스탬프가 표시되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성을 올바르게 실행하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md)를 참조하세요.

=== "토글 버튼 설정"

    Toggle Button Settings 페이지에서는 라우터의 물리적 토글 버튼을 구성하고 빠른 액세스와 제어를 위해 버튼에 특정 기능을 할당할 수 있습니다. 이 기능은 자주 사용하는 작업과 설정에 편리한 바로 가기를 제공하여 사용자 경험을 향상하고 라우터 관리를 간소화합니다. 자세한 내용은 [토글 버튼 설정](../../interface_guide/toggle_button_settings.md)을 참조하세요.

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 액세스하여 문제를 해결하고 성능을 모니터링할 수 있습니다. 이 페이지에는 다음이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널 작업 및 이벤트와 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류를 기록하여 중요한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터에서 사용하는 경우 Nginx 웹 서버의 로그로, 웹 트래픽과 서버 작업을 자세히 기록합니다.

    또한 이 페이지에는 수집된 모든 로그를 기술 지원 분석용으로 내보낼 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md)를 참조하세요.

<br>

=== "보안"

    **참고**: 이 기능은 v4.5부터 사용할 수 있습니다.

    Security 페이지에서는 네트워크와 라우터를 무단 액세스로부터 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 포함됩니다.

    * Admin Password: 권한이 있는 사용자만 설정을 수정할 수 있도록 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경합니다.
    * Local Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스에 액세스하는 것을 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서 라우터 인터페이스에 액세스하는 것을 구성하고 제한하여 외부 위협에 대한 보안을 강화합니다.

    이러한 설정은 라우터와 연결된 장치를 모두 보호하고 안전한 네트워크 환경을 유지하는 데 도움이 됩니다. 자세한 내용은 [보안](../../interface_guide/security.md)을 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 재설정하여 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정에서 현재 설치된 펌웨어 버전의 기본 설정으로 복원됩니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md)를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터 설정과 기능을 세밀하게 조정할 수 있으며, 상세한 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정 기능이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md)을 참조하세요.
