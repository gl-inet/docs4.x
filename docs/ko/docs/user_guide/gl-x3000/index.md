# Spitz AX (GL-X3000) 사용 가이드 {#spitz-ax-gl-x3000-user-guide}

## 제품 개요 {#product-overview}

Spitz AX (GL-X3000)는 특히 외진 지역이나 자동차 여행 중 빠르고 안정적인 연결을 제공하도록 설계된 듀얼 SIM Wi-Fi 6 셀룰러 게이트웨이입니다. 셀룰러(SIM 카드), 이더넷, 리피터, 테더링의 네 가지 인터넷 연결 방식을 제공합니다. Multi-WAN(장애 조치 및 부하 분산), VPN(OpenVPN 및 WireGuard), 자녀 보호, AdGuard Home, 포트 포워딩, Tailscale 등을 지원합니다.

![x3000 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/hardware_info/gl-x3000_interface.jpg){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

- Spitz AX (GL-X3000) 1개
- 사용 설명서 1개
- 감사 카드 1개
- 이더넷 케이블 1개
- 벽면 마운트 키트 1개
- 전원 어댑터 1개
- 변환기 4개

![패키지 구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/first_time_setup/x3000_unboxing.jpg){class="glboxshadow"}

## LED 표시등 {#led-indicators}

다음은 상황별 LED 상태입니다. 각 LED의 모든 상태는 [GL-X3000 LED 표시등 상태](../../faq/led.md#gl-x3000){target="_blank"}를 참조하세요.

| 장치 상태 | 전원 | 인터넷 | 2.4GHz | 5GHz | 셀룰러 |
| --- | --- | --- | --- | --- | --- |
| 인터넷 연결됨(셀룰러 활성) | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 |
| 인터넷 연결됨(셀룰러 비활성) | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 | 꺼짐 |
| 인터넷 연결 없음 | 녹색 켜짐 | 꺼짐 | 녹색 켜짐 | 녹색 켜짐 | 꺼짐 |
| 펌웨어 업데이트 중 | 녹색 켜짐 | 0.5초마다 깜박임 | 0.5초마다 깜박임 | 0.5초마다 깜박임 | 녹색 켜짐 |
| 네트워크 초기화(reset을 5초 동안 누름) | 1초마다 깜박임 | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 |
| 공장 초기화(reset을 10초 동안 누름) | 0.25초마다 깜박임 | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 | 녹색 켜짐 |

**팁**: 인터넷에 연결된 상태에서 2.4GHz 또는 5GHz LED가 깜박이면 Wi-Fi 장치가 연결되어 데이터를 전송하고 있다는 뜻입니다.

## Spitz AX 설정 방법 {#how-to-set-up-spitz-ax}

설정 동영상을 보거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/64C7dqHG2EI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

!!! note "시작하기 전에 다음 단계를 따르세요(셀룰러로 연결하는 경우)"

    셀룰러 방식으로 인터넷에 연결하려면 nano SIM 카드가 하나 이상 필요합니다. nano SIM 카드가 준비되었다면 다음 단계를 따르세요.

    1. SIM 카드 통신사에서 요구하는 경우 SIM 카드를 활성화하세요.

    2. 라우터의 전원을 끄세요.

    3. 다음과 같이 SIM 카드를 삽입하세요. 금속 접점이 라우터 위쪽을 향하고 잘린 모서리가 오른쪽 위에 오도록 카드 방향을 맞추세요. 카드를 수평으로 유지하면서 고정되는 느낌이 들 때까지 슬롯에 조심스럽게 밀어 넣으세요. (**참고:** 한 번에 하나의 SIM 카드만 활성 상태로 사용할 수 있습니다. 다른 카드는 백업으로 사용됩니다.)

        SIM 카드를 제거하려면 카드를 다시 안쪽으로 눌렀다가 놓으세요. 카드가 약간 튀어나오면 당겨서 꺼낼 수 있습니다.

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. 라우터에 연결한 다음 콘센트에 꽂으세요. 라우터가 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 사용하여 컴퓨터, 노트북, 스마트폰 등의 장치를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치에서 Settings -> WLAN으로 이동하고, 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾은 다음 비밀번호를 입력하세요. 기본 네트워크 이름과 비밀번호는 라우터 라벨에서 확인할 수 있습니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인하세요. 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

Wi-Fi 세부 정보를 확인할 때 Wi-Fi 정보를 변경한 경우에는 업데이트된 인증 정보를 사용하여 장치를 라우터의 Wi-Fi에 다시 연결해야 합니다.

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 구성하는 경우에 적용됩니다. GL.iNet 앱을 사용하려면 [앱을 다운로드하고](https://www.gl-inet.com/app/){target="_blank"} 화면의 지침을 따르세요.

셀룰러, 이더넷, 리피터, 테더링 중 지원되는 인터넷 연결 방식으로 Spitz AX를 구성하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 인터넷 연결을 둘 이상 설정하세요.

=== "셀룰러"

    ![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_cellular.jpg){class="glboxshadow"}

    라우터에 SIM 카드를 이미 삽입했다면 인터넷에 자동으로 연결됩니다. (Cellular 섹션에 SIM 카드 통신사 이름과 녹색 점이 표시되어야 합니다.)

    연결되지 않으면 **Auto Setup** 옵션이 표시되는 경우 해당 옵션을 클릭하세요. 자세한 내용은 [셀룰러로 인터넷에 연결](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models) 문서를 참조하세요.

    GL.iNet 라우터에서 eSIM 물리 카드를 사용하는 방법은 [여기](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md)에서 확인하세요.

    문제가 발생하면 [셀룰러 네트워크 문제 해결 가이드](../../faq/cellular_network_troubleshooting_guide.md)를 참조하세요.

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_ethernet.jpg){class="glboxshadow"}

    이더넷 케이블로 라우터의 WAN 포트와 모뎀 등의 업스트림 장치를 연결하세요.

    인터넷에 연결되면 INTERNET 페이지의 Ethernet 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [이더넷 케이블로 인터넷에 연결](../../interface_guide/internet_ethernet.md) 문서를 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_repeater.jpg){class="glboxshadow"}

    1. 웹 관리 패널의 INTERNET 페이지에서 Repeater 섹션을 찾아 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi 네트워크를 선택하세요.
    3. 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 연결되면 INTERNET 페이지의 Repeater 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [기존 Wi-Fi 네트워크로 인터넷에 연결](../../interface_guide/internet_repeater.md) 문서를 참조하세요.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_tethering.jpg){class="glboxshadow"}

    1. USB 케이블을 사용하여 스마트폰이나 USB 동글 등의 모바일 장치를 라우터의 USB 포트에 연결하세요.
    2. 모바일 장치에서 Settings로 이동하여 USB Tethering을 활성화하세요.
    3. 웹 관리 패널의 INTERNET 페이지에서 Tethering 섹션의 **Connect**를 클릭하세요.

    인터넷에 연결되면 INTERNET 페이지의 Tethering 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [USB 테더링으로 인터넷에 연결](../../interface_guide/internet_tethering.md) 문서를 참조하세요.

---

다음 섹션에서는 Spitz AX 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정에 대한 안내를 받을 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 5 GHz 및 2.4 GHz Wi-Fi 네트워크의 설정을 구성할 수 있습니다. Wi-Fi 활성화, 송신 전력 설정, Wi-Fi 이름(SSID) 지정, BSSID 무작위화 활성화, Wi-Fi 보안 모드 및 비밀번호 선택, SSID 표시 여부 설정, Wi-Fi 모드, 대역폭 및 채널 선택이 포함됩니다.

무선 설정 방법은 [무선](../../interface_guide/wireless_v4.8.md)을 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치의 정보가 표시됩니다. 각 클라이언트의 이름, IP 주소와 MAC 주소, 다운로드 및 업로드 속도, 총 트래픽을 확인하고, 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다.

클라이언트 설정 방법은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** 메뉴로 이동하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} 서비스는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 쉽고 간단한 방법을 제공합니다.

    GoodCloud 설정 방법은 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

=== "AstroWarp"

    AstroWarp는 원활한 원격 네트워크 연결과 원격 장치 관리를 제공하도록 설계된 고급 네트워킹 플랫폼입니다. GL.iNet 라우터와의 통합을 위해 특별히 개발된 AstroWarp는 네트워크 전체의 포괄적인 장치 관리를 지원하며 상위 및 하위 장치를 모두 제어할 수 있습니다. 네트워크 전체 관리와 향후 하드웨어 수준 제어 지원에 중점을 둔 AstroWarp는 장치를 관리하고 안전하고 안정적인 네트워크를 유지하기 위한 더욱 강력하고 신뢰할 수 있는 솔루션을 제공합니다.

    AstroWarp 설정 방법은 [AstroWarp](../../interface_guide/astrowarp.md)를 참조하세요.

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

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하는 소프트웨어 구성 요소로, 프로그램의 기능을 사용자 요구에 맞게 조정하고 확장할 수 있게 합니다.

    플러그인 설정 방법은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인에 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 네트워크에 원격으로 액세스할 수 있습니다.

    동적 DNS 설정 방법은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "네트워크 스토리지"

    네트워크 스토리지는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 공유할 수 있는 중앙 집중식 데이터 저장 솔루션입니다.

    네트워크 스토리지 설정 방법은 [네트워크 스토리지](../../interface_guide/network_storage.md)를 참조하세요.

=== "AdGuard Home"

    AdGuard Home은 DNS 서버로 작동하는 네트워크 전체 광고 및 추적기 차단 솔루션으로, 홈 네트워크에 연결된 모든 장치에서 원치 않는 콘텐츠를 필터링합니다.

    AdGuard Home 설정 방법은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

<br>

=== "자녀 보호"

    자녀 보호는 자녀의 장치를 관리하고 제어하는 데 도움이 되도록 설계된 설정 모음입니다. 화면 사용 시간을 제한하고 특정 콘텐츠에 대한 액세스를 제한하는 기능이 포함됩니다.

    자녀 보호 설정 방법은 [자녀 보호](../../interface_guide/parental_control.md)를 참조하세요.

=== "ZeroTier"

    ZeroTier는 인터넷을 통해 안전한 가상 네트워크를 만들고, 장치를 동일한 로컬 네트워크에 있는 것처럼 연결할 수 있는 소프트웨어 정의 네트워킹 솔루션입니다.

    ZeroTier 설정 방법은 [ZeroTier](../../interface_guide/zerotier.md)를 참조하세요.

=== "Tailscale"

    Tailscale은 어디서나 장치와 애플리케이션에 액세스할 수 있는 VPN 서비스입니다.

    Tailscale 설정 방법은 [Tailscale](../../interface_guide/tailscale.md)을 참조하세요.

=== "eSIM Management"

    eSIM Management에서는 물리 eSIM 카드 상태를 확인하고 eSIM 프로필을 관리할 수 있습니다. Current eSIM Status와 eSIM Profile List의 두 부분으로 구성됩니다. 자세한 내용은 [eSIM Management](../../interface_guide/esim_management.md) 문서를 참조하세요.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 네트워크 설정 {#network-settings}

웹 관리 패널 왼쪽에서 **NETWORK SETTINGS** 메뉴로 이동하세요.

=== "포트 포워딩"

    포트 포워딩을 사용하면 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있습니다. 포트 포워딩 설정 방법은 [포트 포워딩](../../interface_guide/port_forwarding.md)을 참조하세요.

=== "Multi-WAN"

    Multi-WAN은 라우터에 셀룰러, 리피터, 이더넷 등 여러 인터넷 연결을 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 통해 원활하고 중단 없는 인터넷 액세스를 유지할 수 있습니다.

    Multi-WAN 설정 방법은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN(근거리 통신망)은 가정이나 사무실과 같이 제한된 지리적 영역 내의 컴퓨터와 장치를 연결하는 네트워크입니다. 고속 데이터 전송과 리소스 공유를 지원하여 장치 간에 효율적으로 통신할 수 있게 합니다.

    LAN 설정 방법은 [LAN 튜토리얼](../../interface_guide/lan.md)을 참조하세요.

=== "게스트 네트워크"

    IPv4 사설 주소 범위 192.168.0.0/16, 172.16.0.0/12 또는 10.0.0.0/8 내에서 서브넷을 설정하고, 게이트웨이 및 서브넷 마스크 IP 주소를 지정하며, 게스트 네트워크의 AP 격리와 같은 보안 설정을 구성할 수 있습니다.

    게스트 네트워크 설정 방법은 [게스트 네트워크](../../interface_guide/guest_network.md)를 참조하세요.

<br>

=== "DNS"

    DNS 페이지에서는 사용자 지정 DNS 서버를 설정하고, DNS 리바인딩 공격 방지를 활성화하고, 모든 클라이언트의 DNS 설정을 재정의하고, 사용자 지정 DNS가 VPN DNS를 재정의하도록 허용할 수 있습니다. 업스트림 장치에서 자동으로 받은 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 수동으로 지정할 수 있습니다.

    DNS 설정 방법은 [DNS](../../interface_guide/dns.md)를 참조하세요.

=== "이더넷 포트"

    Ethernet Port 페이지에서는 WAN 및 LAN 포트를 구성하고, WAN/LAN 인터페이스를 이더넷으로 설정하고, WAN 인터페이스의 MAC 모드와 MAC 주소를 지정하며, 네트워크 포트의 협상된 속도를 확인할 수 있습니다.

    이더넷 포트 관리 방법은 [이더넷 포트](../../interface_guide/ethernet_port.md)를 참조하세요.

=== "네트워크 모드"

    네트워크 모드는 장치가 네트워크에 연결되고 다른 장치와 통신하는 방식을 결정하는 구성 설정입니다.

    네트워크 모드 설정 방법은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜 버전입니다. 훨씬 더 넓은 주소 공간을 제공하므로 사실상 무제한에 가까운 수의 고유 IP 주소를 사용할 수 있으며, 이는 계속 늘어나는 인터넷 연결 장치를 수용하는 데 필수적입니다.

    IPv6 설정 방법은 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

<br>

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 AdGuard Home, 암호화된 DNS, VPN 등 기본 라우터에 없을 수 있는 기능을 추가하여 기본 라우터의 기능을 확장합니다. 자세한 내용은 [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) 문서를 참조하세요.

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 데 사용하는 네트워크 최적화 기술입니다.

    IGMP 스누핑 설정 방법은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

=== "네트워크 가속"

    하드웨어 가속은 특정 작업을 범용 CPU보다 효율적으로 수행하기 위해 전용 하드웨어 구성 요소를 사용하는 것을 의미합니다.

    네트워크 가속 설정 방법은 [네트워크 가속](../../interface_guide/network_acceleration.md)을 참조하세요.

=== "NAT 설정"

    NAT Settings 페이지에서는 Full Cone NAT 및 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다.

    NAT 설정 방법은 [NAT 설정](../../interface_guide/nat_settings.md)을 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지는 라우터의 현재 상태와 성능 지표를 종합적으로 보여 줍니다. 이 페이지에서 다음 항목을 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악할 수 있습니다.
    * Memory Usage: 라우터의 메모리 사용량을 확인하여 리소스 관리에 활용할 수 있습니다.
    * LED Control: 라우터의 LED를 켜거나 꺼서 장치의 시각적 표시를 조정할 수 있습니다.
    * Flash Usage: 라우터의 플래시 스토리지 사용량을 확인하여 펌웨어와 구성 데이터를 위한 공간이 충분한지 확인할 수 있습니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N을 비롯한 라우터 시스템의 상세 정보에 액세스할 수 있습니다.
    * External Storage: USB 드라이브나 TF 카드 등 라우터에 연결된 외부 저장 장치의 상태를 확인할 수 있습니다.

    이러한 기능은 필수적인 정보와 제어 수단을 제공하여 라우터의 작동을 효과적으로 관리하고 모니터링하는 데 도움이 됩니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md) 문서를 참조하세요.

=== "업그레이드"

    Upgrade 페이지에서는 라우터의 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 향상하고 새로운 기능을 사용할 수 있습니다. 이 페이지는 다음 네 가지 업그레이드 옵션을 제공합니다.

    * Firmware Online Upgrade: 제조사 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인으로 제공되는 최신 버전이 있으면 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트합니다. 업그레이드 버전과 시점을 직접 결정할 수 있습니다.
    * Module Online Upgrade: 제조사 서버에서 최신 4G/5G 모듈 버전을 자동으로 확인합니다. 온라인으로 제공되는 최신 버전이 있으면 설치할 수 있습니다.
    * Module Local Upgrade: 컴퓨터에서 모듈 파일을 수동으로 업로드하여 4G/5G 모듈을 업데이트합니다.

    이러한 옵션을 통해 최신 개선 사항과 수정 사항을 적용하여 라우터를 최신 상태로 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 라우터의 LED를 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄일 수 있습니다.
    * Schedule Reboot: 지정한 간격으로 라우터가 자동으로 재부팅되도록 설정하여 최적의 성능과 안정성을 유지하는 데 도움이 됩니다.
    * 5GHz Wi-Fi Status Schedule: 5GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 더욱 효율적으로 관리할 수 있습니다.
    * 2.4GHz Wi-Fi Status Schedule: 2.4GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 더욱 효율적으로 관리할 수 있습니다.

    이러한 예약 옵션을 통해 라우터의 작동을 더욱 세밀하게 제어하고 구체적인 요구 사항과 선호에 맞게 조정할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md) 문서를 참조하세요.

=== "시간대"

    Time Zone 페이지에서는 라우터의 시간대를 올바르게 설정하여 모든 예약 작업, 로그, 시스템 이벤트에 현지 시간을 기준으로 정확한 타임스탬프가 기록되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성이 올바르게 실행되도록 하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

<br>

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 액세스하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 이 페이지에는 다음 항목이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널의 작동과 이벤트에 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동의 로그입니다.
    * Nginx Log: 라우터에서 Nginx 웹 서버를 사용하는 경우 웹 트래픽과 서버 작동의 상세 정보를 제공하는 로그입니다.

    또한 이 페이지의 Export Log 버튼을 사용하면 수집된 모든 로그를 내보내 기술 지원팀의 분석에 활용할 수 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 도움을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "보안"

    Security 페이지에서는 다양한 보안 설정을 구성하여 무단 액세스로부터 네트워크와 라우터를 보호할 수 있습니다. 이 페이지에는 다음 옵션이 포함됩니다.

    * Admin Password: 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경하여 권한이 있는 사용자만 설정을 수정할 수 있도록 합니다.
    * Local Access Control: 로컬 네트워크에 연결된 장치의 라우터 인터페이스 액세스를 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서의 라우터 인터페이스 액세스를 구성하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열려 있는 포트를 제어하여 잠재적인 취약점과 무단 액세스를 줄입니다.

    이러한 설정은 안전한 네트워크 환경을 유지하고 라우터와 연결된 장치를 모두 보호하는 데 도움이 됩니다. 자세한 내용은 [보안](../../interface_guide/security.md) 문서를 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 초기화하고 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정은 라우터를 현재 설치된 펌웨어 버전의 기본 설정으로 복원합니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용합니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md) 문서를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션의 범위를 넘어 라우터 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 상세 네트워크 구성, 방화벽 설정, 기타 고급 시스템 사용자 지정이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md) 문서를 참조하세요.
