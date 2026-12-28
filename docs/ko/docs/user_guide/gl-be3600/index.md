# Slate 7 (GL-BE3600) 사용자 가이드 {#slate-7-gl-be3600-user-guide}

## 제품 개요 {#product-overview}

Slate 7 (GL-BE3600)은 Multi-Link Operation과 4K QAM을 비롯한 핵심 Wi-Fi 7 기술을 탑재한 GL.iNet 최초의 듀얼 밴드 Wi-Fi 7 휴대용 여행 라우터입니다. 이론상 688Mbps (2.4GHz) 및 2882Mbps (5GHz)의 듀얼 밴드 속도를 제공하여 원활한 8K 스트리밍과 모바일 게임을 지원합니다. 터치스크린으로 네트워크 상태를 한눈에 확인하고 기본 기능을 직관적으로 조작할 수 있습니다.

2× 2.5G 이더넷 포트(1 WAN + 1 LAN)와 1× USB 3.0 포트를 갖추어 고속 유선 연결과 유연한 저장 공간 확장 요구를 충족합니다. Type-C PD 전원 공급(5V/3A, 9V/3A, 12V/2.5A)도 지원하며, 작고 가벼운 디자인으로 휴대하기 편리합니다. AdGuard Home이 사전 설치되어 있고 30개 이상의 VPN 서비스와 호환되어 네트워크에 강력한 보안을 제공합니다. 이동 중의 편의성과 전문가 수준의 성능을 결합한 Slate 7은 원격 근무와 이동 중 네트워크 공유에 적합한 제품입니다.

![gl-be3600 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/hardware_info/be3600_interface.jpg){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

- Slate 7 (GL-BE3600) 1개
- 사용자 설명서 1개
- 감사 카드 1개
- 이더넷 케이블 1개
- 전원 케이블 1개
- 미국형 전원 어댑터 1개
- 변환기 3개(EU, UK, AU 플러그)

![패키지 구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/first_time_setup/be3600_unboxing.jpg){class="glboxshadow"}

아래에서 Slate 7의 개봉 동영상을 확인하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/bEuwGm0hQ5k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


## 터치스크린 {#touchscreen}

| 화면 표시 | 설명 |
| :-------------------------------- | :------------------ |
| ![부팅](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/booting.png){width="400"} | 시작 중 |
| ![네트워크](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/network.png){width="400"} | 네트워크 연결 유형 및 상태<br>**녹색**: 활성 / 연결됨<br>**노란색**: 연결 중 / 비정상<br>**흰색**: 비활성 연결 |
| ![Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/wifi-details.png){width="400"} | SSID, 비밀번호, QR 코드, 켜기/끄기 버튼을 포함한 Wi-Fi 세부 정보 |
| ![VPN](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/vpn_client.png){width="400"} | VPN 상태. 웹 관리 패널에서 초기 설정이 필요합니다 |
| ![AdGuard Home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/adguard_home.png){width="400"} | AdGuard Home |
| ![Tor](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/tor.png){width="400"} | Tor |
| ![트래픽 통계](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/traffic_statistics.png){width="400"} | 트래픽 통계<br>라우터를 통과하는 모든 트래픽의 평균 속도를 나타내며, 3초마다 계산됩니다 |
| ![시스템 사용량](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/overview.png){width="400"} | 시스템 사용량 |
| ![시간대](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/time.png){width="400"} | 시간대 |
| ![시스템 메뉴](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/system_settings.png){width="400"} | 시스템 메뉴<br>위에서 아래로 밀어 시스템 메뉴를 여세요 |
| ![잠금 해제](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-unlock.png){width="400"} | 화면을 탭하여 켠 다음 왼쪽에서 오른쪽으로 밀어 잠금을 해제하세요 |
| ![재부팅](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-reboot.png){width="400"} | "Reboot"를 클릭한 다음 왼쪽에서 오른쪽으로 밀어 확인하세요 |

## Slate 7 설정 방법 {#how-to-set-up-slate-7}

설정 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/YMHQK8wSQGM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(이 동영상에서는 Slate 7을 Repeater로 설정하는 과정을 설명합니다. 다른 인터넷 연결 방법으로 Slate 7을 설정하려면 아래 단계를 참조하세요.)</small>

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. 라우터에 연결한 다음 콘센트에 꽂으세요. 라우터가 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 사용하여 컴퓨터, 노트북, 스마트폰 등의 장치를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치의 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾고 비밀번호를 입력하여 네트워크에 연결하세요. 기본 네트워크 이름과 비밀번호는 라우터 라벨에 인쇄되어 있습니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인하세요. 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 설정하는 경우에 적용됩니다. GL.iNet 앱을 사용하려면 [앱을 다운로드하고](https://www.gl-inet.com/app/){target="_blank"} 화면의 지침을 따르세요.

이더넷, 리피터, 테더링, 셀룰러 중 지원되는 인터넷 연결 방법 하나를 사용하여 Slate 7을 설정하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 인터넷 연결을 둘 이상 설정하세요.

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_ethernet.jpg){class="glboxshadow"}

    이더넷 케이블로 Slate 7의 WAN 포트를 업스트림 장치(예: 모뎀)에 연결하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Ethernet 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [이더넷 케이블을 통해 인터넷에 연결](../../interface_guide/internet_ethernet.md) 문서를 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_repeater.jpg){class="glboxshadow"}

    1. 웹 관리 패널의 INTERNET 화면에서 Repeater 섹션을 찾고 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi 네트워크를 선택하세요.
    3. 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Repeater 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [기존 Wi-Fi 네트워크를 통해 인터넷에 연결](../../interface_guide/internet_repeater.md) 문서를 참조하세요.

=== "테더링"

     ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_tethering.jpg){class="glboxshadow"}

    1. USB 케이블을 사용하여 모바일 장치(예: 스마트폰 또는 USB 동글)를 라우터의 USB 포트에 연결하세요.
    2. 모바일 장치에서 Settings로 이동하여 USB Tethering을 활성화하세요.
    3. 웹 관리 패널의 INTERNET 화면에서 Tethering 섹션의 **Connect**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Tethering 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [USB 테더링을 통해 인터넷에 연결](../../interface_guide/internet_tethering.md) 문서를 참조하세요.

    **참고**: 연결에 실패하면 9V/3A 또는 12V/2.5A를 지원하는 USB PD 어댑터를 사용하고 있는지 확인하세요. 전원이 부족하면 USB 포트가 연결된 장치에 전원을 제대로 공급하지 못할 수 있습니다. 그런 다음 위 단계를 반복하거나 웹 관리 패널에 로그인하여 Tethering 연결 상태를 확인하세요.

=== "셀룰러"

    ![셀룰러](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_cellular.jpg){class="glboxshadow"}

    셀룰러 USB 모뎀을 Slate 7의 USB 포트에 꽂으세요. USB 모뎀의 인터넷 연결을 연결된 모든 장치와 공유할 때 유용합니다.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Cellular 섹션에 녹색 점이 표시됩니다. 자세한 내용은 [셀룰러를 통해 인터넷에 연결](../../interface_guide/internet_cellular.md) 문서를 참조하세요.

---

다음 섹션에서는 Slate 7 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정에 대한 안내를 받을 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 MLO Wi-Fi, Main Network, Guest Network 및 IoT Network를 구성할 수 있습니다. MLO Wi-Fi 네트워크를 만들 때 2.4 GHz와 5 GHz를 모두 선택하세요. Main, Guest 및 IoT 네트워크는 각 대역을 별도로 구성할 수 있습니다.

무선 설정 방법은 [무선](../../interface_guide/wireless.md)을 참조하세요.

## 메시 {#mesh}

웹 관리 패널 왼쪽에서 **MESH** 메뉴로 이동하세요.

메시는 Wi-Fi EasyMesh™ 표준을 기반으로 집 전체의 Wi-Fi 커버리지를 확장하고 원활한 로밍을 지원하는 기능입니다. GL.iNet 라우터가 여러 대 있다면 한 대를 주 라우터로, 나머지를 메시 노드로 설정하여 집 안에서 원활한 Wi-Fi 로밍을 사용할 수 있습니다.

메시 설정 방법은 [메시](../../interface_guide/mesh.md)를 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치의 정보가 표시됩니다. 각 클라이언트의 이름, IP 주소 및 MAC 주소, 다운로드 및 업로드 속도, 총 트래픽이 표시되며, 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다.

클라이언트 설정 방법은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** 메뉴로 이동하세요.

=== "GL.iNet 계정"

    GL.iNet Account를 사용하면 장치와 클라우드 서비스를 연결하고 관리할 수 있습니다. GoodCloud와 glinet App에 모두 원활하게 액세스하여 더 안전하고 개선된 사용 환경을 누릴 수 있습니다. 이를 통해 언제 어디서나 네트워크를 더 편리하게 관리할 수 있습니다.

    GL.iNet 계정 설정 방법은 [GL.iNet 계정](../../interface_guide/glinet_account.md)을 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} 서비스는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 간단하고 편리한 방법을 제공합니다.

    GoodCloud 설정 방법은 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

=== "GoodPAS"

    GoodPAS는 원활한 원격 액세스와 장치 관리를 위한 네트워크 기능입니다. 트래픽 난독화 기능이 있는 AmneziaWG 프로토콜을 사용하여 VPN 연결이 탐지되거나 가로채질 가능성을 줄입니다. GoodPAS를 사용하면 Main Node와 하나 이상의 Client Nodes 사이에 안전한 연결을 설정할 수 있습니다. Slate 7 라우터는 Client Node로 작동하여 Main Node에 연결할 수 있습니다. 홈 네트워크에 Main Node를 설정하면 Slate 7에 연결된 장치가 홈 네트워크에 원격으로 액세스하고 인터넷 트래픽을 해당 네트워크를 통해 라우팅할 수 있습니다. 자세한 내용은 [GoodPAS](../../interface_guide/goodpas.md) 문서를 참조하세요.

## VPN {#vpn}

웹 관리 패널 왼쪽에서 **VPN** 메뉴로 이동하세요.

VPN(가상 사설망)은 장치와 VPN 서버 사이에 안전하고 암호화된 트래픽 터널을 생성합니다. VPN 클라이언트에 추가적인 개인정보 보호와 보안을 제공하고 VPN 서버 측의 원격 네트워크에 액세스할 수 있도록 합니다.

아래 탭을 클릭하여 GL.iNet 라우터의 VPN 기능을 알아보세요.

=== "VPN Dashboard"

    VPN 대시보드에는 라우팅 규칙, 연결된 서버, 트래픽 통계, 클라이언트 가상 IP 및 연결 로그 등의 VPN 연결 정보가 표시됩니다. 또한 VPN 킬 스위치, IP 마스커레이딩 및 MTU 등의 고급 설정을 구성할 수 있습니다. 자세한 내용은 [VPN 대시보드](../../interface_guide/vpn_dashboard.md)를 참조하세요.

=== "VPN Client Profile"

    VPN Client Profile 페이지에서는 VPN 클라이언트 연결을 더 간편하게 관리할 수 있습니다. 일부 통합 VPN 서비스에 로그인하여 연결용 프로필을 쉽게 다운로드하거나 다른 VPN 제공업체 웹사이트에서 내보낸 구성 파일을 수동으로 업로드할 수 있습니다. 자세한 내용은 [VPN 클라이언트 프로필](../../interface_guide/vpn_client_profile.md)을 참조하세요.

    - 라우터를 OpenVPN 클라이언트로 설정하려면 [OpenVPN Client](../../interface_guide/openvpn_client.md)를 참조하세요.
    - 라우터를 WireGuard 클라이언트로 설정하려면 [WireGuard Client](../../interface_guide/wireguard_client.md)를 참조하세요.

=== "OpenVPN Server"

    OpenVPN은 가상 사설망 기술을 사용하여 안전한 사이트 간 연결 또는 지점 간 연결을 설정하는 오픈 소스 VPN 프로토콜입니다. 라우터를 OpenVPN 서버로 설정할 수 있습니다. 자세한 내용은 [OpenVPN Server](../../interface_guide/openvpn_server.md) 문서를 참조하세요.

=== "WireGuard Server"

    WireGuard®는 최신 암호화 기술을 사용하는 매우 단순하면서도 빠르고 현대적인 VPN입니다. IPSec보다 더 빠르고, 단순하고, 가볍고, 유용하면서 복잡한 설정 부담을 줄이는 것을 목표로 합니다. 라우터를 WireGuard 서버로 설정할 수 있습니다. 자세한 내용은 [WireGuard Server](../../interface_guide/wireguard_server.md) 문서를 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK** 메뉴로 이동하세요.

=== "Multi-WAN"

    Multi-WAN은 라우터에 여러 인터넷 연결(예: 셀룰러, 리피터, 이더넷)을 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 통해 원활하고 중단 없는 인터넷 액세스를 제공합니다.

    Multi-WAN 설정 방법은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "서브넷"

    Subnet 페이지에서는 Main Network, Guest Network, IoT Network 및 사용자 지정 VLAN 네트워크를 한곳에서 설정하고 관리할 수 있습니다. 여러 서브넷을 생성하고 관리하여 서로 다른 유형의 장치나 트래픽을 격리할 수 있습니다.

    서브넷 설정 방법은 [서브넷](../../interface_guide/subnet.md)을 참조하세요.

=== "이더넷 포트"

    Ethernet Port 페이지에서는 각 포트의 연결 상태를 확인하고, 이더넷 포트 역할(WAN/LAN)을 관리하고, MAC 주소와 협상된 속도 등의 정보를 확인할 수 있습니다. 물리적 포트를 생성한 서브넷에 할당할 수도 있습니다.

    이더넷 포트 설정 방법은 [이더넷 포트](../../interface_guide/ethernet_port_v4.10.md)를 참조하세요.

<br>

=== "DNS"

    DNS 페이지에서는 사용자 지정 DNS 서버를 설정하고, DNS 리바인딩 공격 방지를 활성화하고, 모든 클라이언트의 DNS 설정을 재정의하고, 사용자 지정 DNS가 VPN DNS를 재정의하도록 허용할 수 있습니다. 업스트림 장치에서 자동으로 받은 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 수동으로 지정할 수 있습니다.

    DNS 설정 방법은 [DNS](../../interface_guide/dns.md)를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜 버전입니다. 훨씬 더 큰 주소 공간을 제공하여 사실상 무제한의 고유 IP 주소를 사용할 수 있으며, 이는 인터넷에 연결되는 장치 수의 증가를 수용하는 데 필수적입니다.

    IPv6 설정 방법은 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 데 사용하는 네트워크 최적화 기술입니다.

    IGMP 스누핑 설정 방법은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

<br>

=== "네트워크 모드"

    Network Mode 페이지에서는 다양한 네트워크 구축 요구에 맞게 라우터의 동작 역할을 설정할 수 있습니다. 가정의 Wi-Fi 커버리지부터 기업 수준의 멀티링크 네트워킹까지 다양한 환경에 맞는 모드를 선택할 수 있으며, 각 모드는 특정 라우터 기능을 활성화하거나 비활성화하여 성능을 최적화합니다.

    네트워크 모드 설정 방법은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 AdGuard Home, 암호화된 DNS, VPN 클라이언트 등 주 라우터의 기능을 확장합니다. 자세한 내용은 [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) 문서를 참조하세요.

=== "네트워크 가속"

    네트워크 가속은 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높일 수 있습니다.

    네트워크 가속 설정 방법은 [네트워크 가속](../../interface_guide/network_acceleration.md)을 참조하세요.

## 트래픽 제어 {#flow-control}

웹 관리 패널 왼쪽에서 **FLOW CONTROL** 메뉴로 이동하세요.

=== "DPI 엔진"

    DPI(심층 패킷 검사)는 지능형 네트워크 관리의 핵심 기능입니다. 출발지 또는 목적지 주소만 식별하는 기존 라우터의 한계를 넘어 데이터 패킷의 페이로드를 심층 분석하고, 특성 라이브러리와 비교하여 사용자가 액세스하는 애플리케이션과 웹사이트를 정확히 식별함으로써 세밀한 트래픽 분류와 제어를 가능하게 합니다.

    [Netify](https://www.netify.ai/){target="_blank"}와 통합된 GL.iNet DPI 기능은 경량 임베디드 플러그인을 채택하여 효율적으로 배포할 수 있습니다. 온라인으로 업데이트되는 Netify 시그니처 데이터베이스를 통해 신뢰할 수 있는 관리를 지원하고 네트워크 제어의 정확성과 효율성을 높입니다. 자세한 내용은 [DPI 엔진](../../interface_guide/dpi_engine.md) 문서를 참조하세요.

=== "데이터 통계"

    Data Statistics는 네트워크 사용량을 애플리케이션별로 분류하고 시각화하는 지능형 트래픽 분석 대시보드를 제공합니다. 실시간 트래픽과 과거 트래픽을 모니터링하여 네트워크를 더 잘 파악하고 제어할 수 있습니다. 자세한 내용은 [데이터 통계](../../interface_guide/data_statistics.md) 문서를 참조하세요.

=== "콘텐츠 필터"

    Content Filter는 DPI 기반 분류를 활용한 지능형 온라인 보호 기능으로, 유해하거나 악성인 웹사이트를 자동으로 차단하여 네트워크를 깨끗하고 안전하게 유지합니다. 자세한 내용은 [콘텐츠 필터](../../interface_guide/content_filter.md) 문서를 참조하세요.

<br>

=== "QoS"

    QoS(서비스 품질)는 네트워크가 혼잡할 때 화상 통화, 게임 등 중요한 활동에 우선순위를 부여하여 대역폭 할당을 최적화하고 지연 시간을 줄이며 전반적인 네트워크 성능을 개선합니다. 이는 로컬 클라이언트 트래픽과 VPN 클라이언트 터널 트래픽에 적용되지만, 라우터가 VPN 서버로 작동할 때 수신하는 트래픽에는 적용되지 않습니다. 자세한 내용은 [QoS](../../interface_guide/qos.md) 문서를 참조하세요.

=== "SQM"

    SQM(스마트 큐 관리)은 라우터의 네트워크 트래픽을 지능적으로 관리하여 지연 시간과 "버퍼블로트"를 최소화하고 게임과 음성 통화를 더 원활하게 합니다. 자세한 내용은 [SQM](../../interface_guide/sqm.md) 문서를 참조하세요.

=== "자녀 보호"

    자녀 보호 기능은 유연한 일정과 콘텐츠 제한을 통해 자녀의 온라인 활동을 관리하도록 설계되었습니다. 부적절한 앱과 웹사이트를 한 번의 클릭으로 차단하거나 필요에 따라 도메인을 직접 입력할 수 있습니다.

    자녀 보호 설정 방법은 [자녀 보호](../../interface_guide/parental_control_v4.9.md)를 참조하세요.

## 보안 {#security}

웹 관리 패널 왼쪽에서 **SECURITY** 메뉴로 이동하세요.

=== "포트 포워딩"

    포트 포워딩은 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있도록 합니다.

    포트 포워딩 설정 방법은 [포트 포워딩](../../interface_guide/port_forwarding.md)을 참조하세요.

=== "ACL"

    ACL(Access Control List, 액세스 제어 목록)을 사용하면 연결 프로토콜, 장치 주소 및 포트를 기준으로 네트워크 트래픽을 관리하는 규칙을 만들 수 있습니다. 네트워크 액세스의 허용 또는 차단 여부를 제어합니다. 여러 ACL 규칙이 충돌하면 시스템은 우선순위가 더 높은 규칙을 적용합니다. 자세한 내용은 [ACL](../../interface_guide/acl.md) 문서를 참조하세요.

=== "관리자 액세스"

    Admin Access에서는 무단 액세스로부터 네트워크와 라우터를 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 포함됩니다.

    * Local Access Control: 로컬 네트워크에 연결된 장치의 라우터 인터페이스 액세스를 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서의 라우터 인터페이스 액세스를 설정하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열려 있는 포트를 제어하여 잠재적 취약점과 무단 액세스를 제한합니다.

    자세한 내용은 [관리자 액세스](../../interface_guide/admin_access.md) 문서를 참조하세요.

=== "NAT 모드"

    NAT Mode 페이지에서는 Full Cone NAT 및 SIP ALG 기능을 활성화하거나 비활성화할 수 있습니다.

    NAT 설정 방법은 [NAT 모드](../../interface_guide/nat_settings.md)를 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하여 기능을 사용자 지정하고 확장할 수 있게 하는 소프트웨어 구성 요소입니다.

    플러그인 설정 방법은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인에 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 네트워크에 원격으로 액세스할 수 있습니다.

    동적 DNS 설정 방법은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "네트워크 저장소"

    네트워크 저장소는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 공유할 수 있는 중앙 집중식 데이터 저장 솔루션입니다.

    네트워크 저장소 설정 방법은 [네트워크 저장소](../../interface_guide/network_storage.md)를 참조하세요.

<br>

=== "AdGuard Home"

    AdGuard Home은 DNS 서버로 작동하여 홈 네트워크에 연결된 모든 장치에서 원치 않는 콘텐츠를 필터링하는 네트워크 전체 광고 및 추적기 차단 솔루션입니다.

    AdGuard Home 설정 방법은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

=== "Tailscale"

    Tailscale은 어디서나 장치와 애플리케이션에 액세스할 수 있게 하는 VPN 서비스입니다.

    Tailscale 설정 방법은 [Tailscale](../../interface_guide/tailscale.md)을 참조하세요.

=== "ZeroTier"

    ZeroTier는 인터넷을 통해 안전한 가상 네트워크를 생성하고, 장치가 동일한 로컬 네트워크에 있는 것처럼 연결할 수 있게 하는 소프트웨어 정의 네트워킹 솔루션입니다.

    ZeroTier 설정 방법은 [ZeroTier](../../interface_guide/zerotier.md)를 참조하세요.

=== "Tor"

    Tor는 The Onion Router의 약자로, 인터넷에서 익명 통신을 가능하게 하는 개인 정보 보호 중심의 네트워크입니다. 자원봉사자가 운영하는 일련의 서버(노드)를 통해 인터넷 트래픽을 전달하여 사용자의 위치와 사용 내역을 숨기고 온라인 활동을 추적하기 어렵게 합니다. 자세한 내용은 [Tor](../../interface_guide/tor.md) 문서를 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서 확인할 수 있는 항목은 다음과 같습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악하는 데 도움을 줍니다.
    * Memory Usage: 라우터 메모리가 얼마나 사용되고 있는지 확인하여 리소스 관리에 도움을 줍니다.
    * LED Control: 라우터의 LED 표시등을 켜거나 꺼서 장치의 시각적 표시를 사용자 지정할 수 있습니다.
    * Flash Usage: 라우터의 플래시 저장 공간 사용량을 확인하여 펌웨어와 설정 데이터를 저장할 공간이 충분한지 확인합니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N을 포함한 라우터 시스템의 세부 정보를 확인합니다.
    * External Storage: USB 드라이브나 TF 카드 등 라우터에 연결된 외부 저장 장치의 상태를 확인합니다.

    이러한 기능은 필수 정보와 제어 수단을 제공하여 라우터의 동작을 효과적으로 관리하고 모니터링하도록 도와줍니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md) 문서를 참조하세요.

=== "관리자 비밀번호"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 관리하여 권한이 있는 사용자만 설정을 변경할 수 있도록 합니다. 자세한 내용은 [관리자 비밀번호](../../interface_guide/admin_password.md) 문서를 참조하세요.

=== "업그레이드"

    Upgrade 페이지는 라우터의 펌웨어를 최신 버전으로 업데이트하여 향상된 성능과 보안, 새로운 기능을 제공하는 데 사용됩니다. 이 페이지에서는 두 가지 업그레이드 옵션을 제공합니다.

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인으로 최신 버전을 사용할 수 있으면 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하므로 업그레이드 버전과 시점을 직접 선택할 수 있습니다.

    이러한 옵션을 통해 최신 개선 사항과 수정 사항이 적용된 상태로 라우터를 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

<br>

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 라우터의 LED 표시등을 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄입니다.
    * Schedule Reboot: 지정된 간격으로 라우터가 자동 재부팅되도록 설정하여 최적의 성능과 안정성을 유지하는 데 도움을 줍니다.
    * Wi-Fi Status Schedule: 5GHz / 2.4GHz / MLO Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 더 효과적으로 관리할 수 있습니다.

    이러한 예약 옵션을 통해 라우터의 동작을 더 세밀하게 제어하고 구체적인 요구와 선호에 맞게 조정할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md) 문서를 참조하세요.

=== "디스플레이 관리"

    Display Management 페이지에서는 터치스크린 디스플레이와 관련 설정을 관리하는 다양한 기능을 제공합니다.

    - Function Management: 터치스크린에 표시할 기능을 관리하여 필요에 맞게 화면을 구성합니다.
    - Lock Screen: 잠금 화면 설정을 사용자 지정합니다. 배경 화면과 화면 깨우기 설정을 지정할 수 있습니다.
    - Brightness: 터치스크린 밝기를 조절합니다. 다양한 조명 조건에 맞게 슬라이더를 사용하거나 특정 밝기 수준(1~10)을 입력하세요.
    - Auto Lock: 활동이 없을 때 화면이 자동으로 잠길 때까지의 대기 시간을 설정합니다. 범위는 1~30분입니다.
    - Screen Always On: 터치스크린을 계속 켜 둘지, 일정 시간 활동이 없으면 끌지 선택하는 옵션입니다.
    - Enable Screen Passcode: 터치스크린의 암호를 활성화하여 보안을 한층 강화합니다.

    자세한 내용은 [디스플레이 관리](../../interface_guide/display_management.md) 문서를 참조하세요.

=== "시간대"

    Time Zone 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간에 따른 정확한 타임스탬프가 기록되도록 합니다. 이 설정은 정확한 기록을 유지하고 시간 기반 설정을 올바르게 실행하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

<br>

=== "토글 버튼 설정"

    Toggle Button Settings 페이지에서는 라우터의 물리적 토글 버튼에 특정 기능을 할당하여 빠르게 액세스하고 제어할 수 있도록 설정할 수 있습니다. 자주 사용하는 작업과 설정의 편리한 바로가기를 제공하여 사용 편의성을 높이고 라우터 관리를 간소화합니다. 자세한 내용은 [토글 버튼 설정](../../interface_guide/toggle_button_settings.md) 문서를 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 모든 사용자 지정 설정을 지우고 라우터의 현재 펌웨어 버전을 기본 설정으로 초기화할 수 있습니다. 이 과정은 현재 설치된 펌웨어 버전의 기본 설정으로 라우터를 복원합니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 설정으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md) 문서를 참조하세요.

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록한 다양한 로그에 액세스하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 이 페이지에는 다음 항목이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널의 동작과 이벤트에 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류에 대한 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터와 통합된 GoodCloud 서비스에 관련된 상호 작용과 활동 로그입니다.
    * Nginx Log: 라우터에서 Nginx 웹 서버를 사용하는 경우, 웹 트래픽과 서버 동작을 상세히 기록한 Nginx 로그입니다.

    또한 이 페이지에는 수집된 모든 로그를 내보내 기술 지원 분석에 활용할 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 설정 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스에서 제공하는 옵션을 넘어 라우터의 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 상세한 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md) 문서를 참조하세요.
