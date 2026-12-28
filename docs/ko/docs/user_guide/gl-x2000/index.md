# Spitz Plus (GL-X2000) 사용 가이드 {#spitz-plus-gl-x2000-user-guide}

## 제품 개요 {#product-overview}

Spitz Plus (GL-X2000)는 특히 원격 지역과 도로 여행 중 빠르고 안정적인 연결을 제공하도록 설계된 듀얼 SIM 4G LTE Wi-Fi 6 셀룰러 게이트웨이입니다. 3반송파 집성(3CA)을 지원하여 집성된 반송파 대역폭과 이동통신사 및 현지 기지국의 LTE 3CA 지원 여부에 따라 Cat 4 단일 반송파 연결의 이론상 채널 대역폭을 최대 3배까지 제공할 수 있습니다. 셀룰러(SIM 카드), 이더넷, 리피터, 테더링의 네 가지 인터넷 액세스 방식을 제공합니다. Multi-WAN(장애 조치 및 부하 분산), VPN(OpenVPN 및 WireGuard), 자녀 보호, AdGuard Home, 포트 포워딩, Tailscale 등을 지원합니다.

![gl-x2000 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x2000/hardware_info/x2000_interface.jpg){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

- Spitz Plus (GL-X2000) 1개
- 사용 설명서 1개
- 외부 안테나 4개
- 감사 카드 1개
- RJ45 이더넷 케이블 1개
- 벽면 마운트 키트 1개
- 접착 패드 1개
- 전원 어댑터 1개
- 변환기 1개(배송 국가 기준)

![패키지 구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x2000/first_time_setup/x2000_package.png){class="glboxshadow"}

## LED 표시등 {#led-indicators}

다음은 이벤트별 LED 상태입니다. 각 LED의 모든 상태는 [GL-X2000 LED 표시등 상태](../../faq/led.md#gl-x2000){target="_blank"}를 참조하세요.

| 장치 상태 | 전원 | 인터넷 | 2.4GHz | 5GHz | 셀룰러 |
| --- | --- | --- | --- | --- | --- |
| 인터넷 연결됨 | 녹색 | 녹색 | 녹색 | 녹색 | 녹색 |
| 인터넷 없음 | 녹색 | 꺼짐 | 녹색 | 녹색 | 녹색 |
| 펌웨어 업데이트 중 | 녹색 | 0.5초마다 깜박임 | 0.5초마다 깜박임 | 0.5초마다 깜박임 | 녹색 |
| 네트워크 초기화(reset을 5초 동안 누름) | 1초마다 깜박임 | 녹색 | 녹색 | 녹색 | 녹색 |
| 공장 초기화(reset을 10초 동안 누름) | 0.25초마다 빠르게 깜박임 | 녹색 | 녹색 | 녹색 | 녹색 |

## Spitz Plus 설정 방법 {#how-to-set-up-spitz-plus}

Spitz Plus를 설정하려면 지원되는 네 가지 인터넷 연결 방식 중 하나를 사용하세요: 셀룰러(SIM 필요), 이더넷, 리피터, 테더링. 설정 동영상을 보거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/-_K3xuAj4UA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(이 동영상은 Spitz Plus의 셀룰러 설정을 보여 줍니다. 다른 인터넷 연결 방식으로 Spitz Plus를 구성하려면 아래 단계를 참조하세요.)</small>

!!! note "시작하기 전에 다음 단계를 따르세요(셀룰러 방식으로 연결하는 경우):"

    셀룰러 방식으로 인터넷에 연결하려면 nano SIM 카드가 하나 이상 필요합니다. nano SIM 카드가 준비되었다면 다음 단계를 따르세요.

    1. SIM 카드 통신사에서 요구하는 경우 SIM 카드를 활성화하세요.
    2. 라우터의 전원을 끄세요.
    3. 다음과 같이 SIM 카드를 삽입하세요. 금속 접점이 라우터 위쪽을 향하고 모서리의 홈이 오른쪽 위를 향하도록 카드 방향을 맞추세요. 카드를 수평으로 유지하면서 슬롯에 잠길 때까지 조심스럽게 밀어 넣으세요. (**참고:** 한 번에 하나의 SIM 카드만 활성화할 수 있습니다. 다른 카드는 백업으로 사용됩니다.)

        ![SIM 카드 삽입](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x2000/insert-sim-card.png){class="glboxshadow"}

        SIM 카드를 제거하려면 카드를 다시 안쪽으로 눌렀다가 놓으세요. 카드가 약간 튀어나오면 당겨서 꺼내세요.

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. 라우터에 연결한 다음 콘센트에 꽂으세요. 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 사용하여 컴퓨터, 노트북, 스마트폰 등의 장치를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치에서 **Settings** -> **WLAN**으로 이동하고 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾은 다음 비밀번호를 입력하세요. 기본 네트워크 이름과 비밀번호는 라우터 라벨에서 확인할 수 있습니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하면 GL.iNet 웹 관리 패널로 이동합니다. 언어와 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 구성하는 경우에 적용됩니다. GL.iNet 앱을 사용하려면 [앱을 다운로드하고](https://www.gl-inet.com/app/){target="_blank"} 화면의 지침을 따르세요.

셀룰러, 이더넷, 리피터, 테더링 중 지원되는 연결 방식으로 Spitz Plus를 구성하세요. [Multi-WAN](../../interface_guide/multi-wan.md)을 사용하려면 인터넷 연결을 둘 이상 설정하세요.

=== "셀룰러"

    ![셀룰러](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x2000/internet/x2000_cellular.jpg){class="glboxshadow"}

    라우터에 SIM 카드를 삽입했다면 인터넷에 자동으로 연결될 것으로 예상됩니다. 이 경우 **Cellular** 섹션에 SIM 카드의 이동통신사 이름과 녹색 점이 표시될 것으로 예상됩니다.

    표시되지 않으면 라우터의 전원을 끄고 SIM 카드를 다시 삽입한 다음 전원을 켜세요. 자세한 내용은 [셀룰러를 통해 인터넷에 연결](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models) 문서를 참조하세요.

    **참고:** Spitz Plus의 eSIM 기능은 펌웨어 v4.7 이상에서 사용할 수 있습니다. GL.iNet 라우터에서 물리형 eSIM 카드를 사용하는 방법은 [여기](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md)를 참조하세요.

    문제가 발생하면 [셀룰러 네트워크 문제 해결 가이드](../../faq/cellular_network_troubleshooting_guide.md)를 참조하세요.

=== "이더넷"

    ![이더넷](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x2000/internet/x2000_ethernet.jpg){class="glboxshadow"}

    이더넷 케이블로 Spitz Plus의 WAN 포트를 업스트림 장치(예: 모뎀)에 연결하세요.

    인터넷에 연결되면 **INTERNET** 페이지의 **Ethernet** 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [이더넷 케이블을 통해 인터넷에 연결](../../interface_guide/internet_ethernet.md) 문서를 참조하세요.

=== "리피터"

    ![리피터](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x2000/internet/x2000_repeater.jpg){class="glboxshadow"}

    1. 관리 패널의 **INTERNET** 페이지에서 **Repeater** 섹션을 찾아 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi 네트워크를 선택하세요.
    3. 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 연결되면 **INTERNET** 페이지의 **Repeater** 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [기존 Wi-Fi 네트워크를 통해 인터넷에 연결](../../interface_guide/internet_repeater.md) 문서를 참조하세요.

=== "테더링"

    ![테더링](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x2000/internet/x2000_tethering.jpg){class="glboxshadow"}

    1. USB 케이블로 스마트폰 또는 USB 동글 등의 모바일 장치를 라우터의 USB 포트에 연결하세요.
    2. 모바일 장치에서 **Settings**로 이동하여 **USB Tethering**을 활성화하세요.
    3. 웹 관리 패널의 **INTERNET** 화면에서 **Tethering** 섹션의 **Connect**를 클릭하세요.

    인터넷에 연결되면 **INTERNET** 페이지의 **Tethering** 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [USB 테더링을 통해 인터넷에 연결](../../interface_guide/internet_tethering.md) 문서를 참조하세요.

---

다음 섹션에서는 Spitz Plus 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정에 대한 안내를 받을 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

**Wireless** 페이지에서는 5GHz 및 2.4GHz Wi-Fi 네트워크의 활성화/비활성화, 송신 전력 설정, Wi-Fi 이름(SSID) 지정, 무작위 BSSID 활성화/비활성화, Wi-Fi 보안 모드 선택, Wi-Fi 비밀번호 설정, SSID 표시 여부, Wi-Fi 모드, 대역폭 및 채널을 구성할 수 있습니다.

자세한 내용은 [무선](../../interface_guide/wireless_v4.8.md) 문서를 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

**Clients** 페이지에는 연결된 장치 정보가 표시됩니다. 장치 이름, 연결 유형(이더넷 또는 Wi-Fi), IP 및 MAC 주소, 다운로드 및 업로드 속도, 전체 트래픽을 확인하고 IP 예약, 클라이언트 차단 등의 작업을 수행할 수 있습니다.

자세한 내용은 [클라이언트](../../interface_guide/clients.md) 문서를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** 메뉴로 이동하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 쉽고 간편한 방법을 제공합니다. 자세한 내용은 [GoodCloud](../../interface_guide/cloud.md) 문서를 참조하세요.

=== "AstroWarp"

    AstroWarp는 원활한 원격 네트워킹과 원격 장치 관리를 제공하도록 설계된 고급 네트워킹 플랫폼입니다. GL.iNet 라우터 통합을 위해 제작되었으며 전체 네트워크에서 포괄적인 장치 관리를 지원하고 상위 및 하위 장치를 모두 제어할 수 있습니다. 네트워크 전체 관리와 향후 하드웨어 수준 제어 지원을 중심으로 장치를 관리하고 안전하고 안정적인 네트워크를 유지하기 위한 더욱 강력하고 신뢰할 수 있는 솔루션을 제공합니다. 자세한 내용은 [AstroWarp](../../interface_guide/astrowarp.md) 문서를 참조하세요.

    **참고:** AstroWarp를 사용하려면 Spitz Plus를 펌웨어 v4.8 이상으로 업그레이드하세요.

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

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 기존 프로그램에 특정 기능을 추가하여 기능을 사용자 지정하고 확장하는 소프트웨어 구성 요소입니다. 자세한 내용은 [플러그인](../../interface_guide/plugins.md) 문서를 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 원격으로 네트워크에 액세스할 수 있습니다. 자세한 내용은 [동적 DNS](../../interface_guide/ddns.md) 문서를 참조하세요.

=== "네트워크 저장소"

    네트워크 저장소는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 공유할 수 있는 중앙 집중식 데이터 저장 솔루션입니다. 자세한 내용은 [네트워크 저장소](../../interface_guide/network_storage.md) 문서를 참조하세요.

<br>

=== "AdGuard Home"

    AdGuard Home은 광고와 추적을 차단하여 사용자를 보호하는 타사 도구입니다. 활성화 방법은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

=== "자녀 보호"

    자녀 보호는 자녀의 장치를 관리하고 제어하는 설정 모음입니다. 화면 사용 시간을 제한하고 특정 콘텐츠에 대한 액세스를 제한할 수 있습니다. 자세한 내용은 [자녀 보호](../../interface_guide/parental_control.md) 문서를 참조하세요.

=== "Tailscale"

    Spitz Plus는 펌웨어 v4.7 이상에서 Tailscale을 지원합니다.

    Tailscale은 어디서나 장치와 애플리케이션에 액세스할 수 있도록 하는 VPN 서비스입니다. 자세한 내용은 [Tailscale](../../interface_guide/tailscale.md) 문서를 참조하세요.

=== "eSIM Management"

    eSIM Management에서는 물리 eSIM 카드 상태를 확인하고 eSIM 프로필을 관리할 수 있습니다. Current eSIM Status와 eSIM Profile List의 두 부분으로 구성됩니다. 자세한 내용은 [eSIM Management](../../interface_guide/esim_management.md) 문서를 참조하세요.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK** 메뉴로 이동하세요.

=== "포트 포워딩"

    포트 포워딩을 사용하면 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있습니다. 설정 방법은 [포트 포워딩](../../interface_guide/port_forwarding.md)을 참조하세요.

=== "Multi-WAN"

    Multi-WAN은 셀룰러, 리피터, 이더넷 등 여러 인터넷 연결을 동시에 설정할 수 있는 기능입니다. 현재 연결에 장애가 발생하면 라우터가 다른 연결로 자동 전환하여 원활하고 중단 없는 인터넷 액세스를 보장합니다. 자세한 내용은 [Multi-WAN](../../interface_guide/multi-wan.md) 문서를 참조하세요.

=== "LAN"

    LAN(Local Area Network, 근거리 통신망)은 제한된 지리적 영역(예: 가정이나 사무실) 안에서 컴퓨터와 장치를 연결하는 네트워크입니다. 고속 데이터 전송과 리소스 공유를 제공하여 장치가 효율적으로 통신하도록 합니다. 자세한 내용은 [LAN 튜토리얼](../../interface_guide/lan.md) 문서를 참조하세요.

=== "게스트 네트워크"

    IPv4 사설 주소 범위 192.168.0.0/16, 172.16.0.0/12 또는 10.0.0.0/8 내에서 서브넷을 설정하고 게이트웨이 및 넷마스크 IP 주소를 지정하며 AP 격리와 같은 게스트 네트워크 보안 설정을 구성할 수 있습니다. 자세한 내용은 [게스트 네트워크](../../interface_guide/guest_network.md) 문서를 참조하세요.

<br>

=== "DNS"

    **DNS** 페이지에서는 사용자 지정 DNS 서버 설정, DNS 리바인딩 공격 보호 활성화, 모든 클라이언트의 DNS 설정 재정의, 사용자 지정 DNS가 VPN DNS를 재정의하도록 허용하는 설정을 구성할 수 있습니다. 업스트림 장치에서 자동으로 가져온 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 수동으로 지정할 수 있습니다.

    자세한 내용은 [DNS](../../interface_guide/dns.md) 문서를 참조하세요.

=== "포트 관리"

    **Port Management** 페이지에서는 WAN 및 LAN 포트를 구성하고, WAN/LAN 인터페이스를 **Ethernet**으로 설정하고, WAN 인터페이스의 MAC 모드와 MAC 주소를 지정하고, 협상된 네트워크 포트 속도를 표시할 수 있습니다.

    이더넷 포트를 관리하려면 [포트 관리](../../interface_guide/ethernet_port.md)를 참조하세요.

=== "네트워크 모드"

    네트워크 모드는 장치가 네트워크에 연결되고 다른 장치와 통신하는 방식을 결정하는 구성 설정입니다. 자세한 내용은 [네트워크 모드](../../interface_guide/network_mode.md) 문서를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 Internet Protocol 버전입니다. 훨씬 더 큰 주소 공간을 제공하여 고유 IP 주소를 거의 무제한으로 사용할 수 있으며, 이는 인터넷에 연결되는 장치 수의 증가에 대응하는 데 필수적입니다. 자세한 내용은 [IPv6](../../interface_guide/ipv6.md) 문서를 참조하세요.

<br>

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 AdGuard Home, 암호화된 DNS, VPN 등 기본 라우터에 없을 수 있는 기능을 추가합니다. 자세한 내용은 [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) 문서를 참조하세요.

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 네트워크 최적화 기술입니다. 자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md) 문서를 참조하세요.

=== "네트워크 가속"

    하드웨어 가속은 범용 CPU보다 특정 작업을 효율적으로 수행하도록 특수 하드웨어 구성 요소를 사용하는 방식입니다. 자세한 내용은 [네트워크 가속](../../interface_guide/network_acceleration.md) 문서를 참조하세요.

=== "NAT 설정"

    **NAT Settings** 페이지에서는 Full Cone NAT 및 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다.

    자세한 내용은 [NAT 설정](../../interface_guide/nat_settings.md) 문서를 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    **Overview** 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서 다음 항목을 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악할 수 있습니다.
    * Memory Usage: 라우터의 메모리 사용량을 확인하여 리소스를 관리할 수 있습니다.
    * LED Control: 라우터의 LED를 켜거나 꺼서 장치의 시각적 표시등을 원하는 대로 설정할 수 있습니다.
    * Flash Usage: 라우터의 플래시 저장소 사용량을 확인하여 펌웨어와 구성 데이터를 위한 공간이 충분한지 확인할 수 있습니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N 등 라우터 시스템의 세부 정보를 확인할 수 있습니다.
    * External Storage: USB 드라이브나 TF 카드 등 라우터에 연결된 외부 저장 장치의 상태를 확인할 수 있습니다.

    이러한 기능은 필수 정보와 제어 수단을 제공하여 라우터의 작동을 효과적으로 관리하고 모니터링하는 데 도움이 됩니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md){target="_blank"} 문서를 참조하세요.

=== "업그레이드"

    **Upgrade** 페이지에서는 라우터 펌웨어를 최신 버전으로 업데이트하여 향상된 성능과 보안, 새로운 기능을 사용할 수 있습니다. 이 페이지에서는 다음 네 가지 업그레이드 옵션을 제공합니다.

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인하며, 온라인에서 사용할 수 있으면 최신 버전을 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 업그레이드 버전과 시기를 직접 제어할 수 있습니다.
    * Module Online Upgrade: 제조업체 서버에서 최신 4G/5G 모듈 버전을 자동으로 확인하며, 온라인에서 사용할 수 있으면 최신 버전을 설치할 수 있습니다.
    * Module Local Upgrade: 컴퓨터에서 모듈 파일을 수동으로 업로드하여 4G/5G 모듈을 업데이트할 수 있습니다.

    이러한 옵션을 통해 최신 개선 사항과 수정 사항을 적용하여 라우터를 최신 상태로 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md){target="_blank"} 문서를 참조하세요.

=== "예약 작업"

    **Scheduled Tasks** 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 라우터의 LED를 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄일 수 있습니다.
    * Schedule Reboot: 지정된 간격으로 라우터가 자동으로 재부팅되도록 구성하여 최적의 성능과 안정성을 유지하는 데 도움이 됩니다.
    * Wi-Fi Status Schedule: 5GHz / 2.4GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 더 효과적으로 관리할 수 있습니다.

    이러한 예약 옵션을 통해 라우터의 작동을 더욱 세밀하게 제어하여 특정 요구 사항과 선호도에 맞게 설정할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md){target="_blank"} 문서를 참조하세요.

=== "시간대"

    **Time Zone** 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간 기준의 정확한 타임스탬프가 표시되도록 합니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성이 올바르게 실행되도록 하는 데 중요합니다.

    자세한 내용은 [시간대](../../interface_guide/time_zone.md){target="_blank"} 문서를 참조하세요.

<br>

=== "로그"

    **Log** 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그를 확인하여 문제를 해결하고 성능을 모니터링할 수 있습니다. 이 페이지에는 다음 항목이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널의 작동 및 이벤트와 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류에 대한 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터에서 Nginx 웹 서버를 사용하는 경우, 웹 트래픽과 서버 작동을 상세히 기록하는 로그입니다.

    또한 이 페이지의 **Export Log** 버튼을 사용하면 수집된 모든 로그를 기술 지원 분석용으로 내보낼 수 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md){target="_blank"} 문서를 참조하세요.

=== "보안"

    **Security** 페이지에서는 다양한 보안 설정을 구성하여 네트워크와 라우터를 무단 액세스로부터 보호할 수 있습니다. 이 페이지에서는 다음 옵션을 제공합니다.

    * Admin Password: 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경하여 권한이 있는 사용자만 설정을 수정할 수 있도록 합니다.
    * Local Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스에 액세스하는 것을 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통해 원격 위치에서 라우터 인터페이스에 액세스하는 것을 구성하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열려 있는 포트를 제어하여 잠재적인 취약점과 무단 액세스를 줄입니다.

    이러한 설정은 안전한 네트워크 환경을 유지하고 라우터와 연결된 장치를 모두 보호하는 데 도움이 됩니다. 자세한 내용은 [보안](../../interface_guide/security.md) 문서를 참조하세요.

=== "펌웨어 초기화"

    **Reset Firmware** 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 재설정하여 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정에서 라우터는 현재 설치된 펌웨어 버전의 기본 설정으로 복원됩니다. 지속적으로 발생하는 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용합니다.

    자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md){target="_blank"} 문서를 참조하세요.

=== "고급 설정"

    **Advanced Settings** 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스를 넘어 네트워크, 방화벽 및 기타 시스템 설정을 세밀하게 조정할 수 있습니다.

    자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md){target="_blank"} 문서를 참조하세요.
