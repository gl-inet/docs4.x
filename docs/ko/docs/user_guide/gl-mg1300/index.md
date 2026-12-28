# Mango 2 (GL-MG1300) 사용자 가이드 {#mango-2-gl-mg1300-user-guide}

## 제품 개요 {#product-overview}

Mango 2 (GL-MG1300)는 매우 얇고 휴대하기 편리한 디자인을 갖춘 GL.iNet 최초의 듀얼 밴드 Wi-Fi 5 미니 여행용 라우터입니다. 2×2 MIMO 구성으로 400 Mbps(2.4 GHz) 및 866 Mbps(5 GHz)의 이론상 듀얼 밴드 속도를 제공합니다. 또한 OpenVPN과 WireGuard가 사전 설치되어 있으며, VPN 클라이언트가 활성화된 경우 네트워크 트래픽을 암호화할 수 있는 30+ VPN 서비스를 지원하고 GoodCloud를 통한 원격 관리를 제공하여 성능, 실용성 및 보안의 균형을 갖추고 있습니다.

![mg1300 제품 구성도](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/mg1300_overview.jpg){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

- Mango 2 (GL-MG1300) 1개
- 사용자 설명서 1개
- USB-C to USB-C 전원 케이블 1개
- 감사 카드 1개

![패키지 구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/unboxing.png){class="glboxshadow"}

아래에서 Mango 2의 개봉 동영상을 확인하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/xwHgLdWPwPc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Mango 2 설정 방법 {#how-to-set-up-mango-2}

설정 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/-dct81JynMY" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. 전원 켜기 {#1-power-on}

USB Type-C 전원 케이블을 라우터의 전원 포트에 연결한 다음 다른 쪽 끝을 5V/2A 전원 어댑터(별도 구매)에 연결하고 콘센트에 꽂으세요.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 통해 컴퓨터, 노트북, 스마트폰 등의 장치를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치에서 Settings -> WLAN으로 이동하고 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾은 다음 비밀번호를 입력하세요. 기본 네트워크 이름과 비밀번호는 라우터 하단 라벨에서 확인할 수 있습니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인하세요. 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

Wi-Fi 정보를 변경하면 업데이트된 자격 증명을 사용하여 장치를 라우터의 Wi-Fi에 다시 연결해야 합니다.

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 설정하는 경우에 적용됩니다. GL.iNet 앱을 사용하려면 [앱을 다운로드하고](https://www.gl-inet.com/app/){target="_blank"} 화면의 지침을 따르세요.

이더넷, 리피터, 테더링, 셀룰러 중 지원되는 인터넷 연결 방법 하나를 사용하여 Mango 2를 설정하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 인터넷 연결을 둘 이상 설정하세요.

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_ethernet.png){class="glboxshadow"}

    이더넷 케이블을 사용하여 Mango 2의 WAN 포트를 업스트림 장치(예: 모뎀)에 연결하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Ethernet 섹션에 녹색 점이 표시됩니다.

    자세한 지침은 [이더넷 케이블을 통해 인터넷에 연결](../../interface_guide/internet_ethernet.md)을 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_repeater.png){class="glboxshadow"}

    1. 웹 관리 패널의 INTERNET 페이지에서 Repeater 섹션을 찾고 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi 네트워크를 선택하세요.
    3. 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Repeater 섹션에 녹색 점이 표시됩니다.

    자세한 지침은 [기존 Wi-Fi 네트워크를 통해 인터넷에 연결](../../interface_guide/internet_repeater.md)을 참조하세요.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_tethering.png){class="glboxshadow"}

    1. USB 케이블을 사용하여 스마트폰 또는 USB 동글 등의 모바일 장치를 라우터의 USB 포트에 연결하세요.
    2. 모바일 장치에서 Settings로 이동하여 **USB Tethering** 또는 **Personal Hotspot**을 활성화하세요. iPhone에서는 메시지가 표시되면 **Trust This Device**를 탭하세요.
    3. 웹 관리 패널의 INTERNET 페이지에서 Tethering 섹션의 **Connect**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Tethering 섹션에 녹색 점이 표시됩니다.

    자세한 지침은 [USB 테더링을 통해 인터넷에 연결](../../interface_guide/internet_tethering.md)을 참조하세요.

=== "셀룰러"

    ![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_cellular.png){class="glboxshadow"}

    Mango 2에는 USB-C 모뎀을 직접 연결하거나 USB-C to USB-A 어댑터를 사용하여 USB-A 모뎀을 연결할 수 있습니다.

    셀룰러 USB 모뎀을 Mango 2의 USB 포트에 연결하세요. USB 모뎀의 인터넷을 연결된 모든 장치와 공유할 때 유용합니다.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Cellular 섹션에 녹색 점이 표시됩니다.

    자세한 지침은 [셀룰러를 통해 인터넷에 연결](../../interface_guide/internet_cellular.md)을 참조하세요.

---

다음 섹션에서는 Mango 2 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정에 대한 안내를 받을 수 있습니다. 자세한 내용은 [인터넷](../../interface_guide/internet.md) 문서를 참조하세요.

## DNS {#dns}

웹 관리 패널 왼쪽에서 **DNS** 메뉴로 이동하세요.

라우터의 DNS 설정은 도메인 이름이 IP 주소로 변환되는 방식을 제어합니다. 이 페이지에서는 업스트림 장치에서 자동으로 가져온 DNS 서버를 사용하거나 사용자 지정 서버를 설정할 수 있습니다. DNS 옵션을 구성하고 정적 호스트 규칙을 편집할 수도 있습니다. 자세한 내용은 [DNS](../../interface_guide/dns_v4.11.md) 문서를 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 Main Network, Guest Network 및 IoT Network를 포함한 Mango 2의 Wi-Fi 네트워크를 구성할 수 있습니다. 각 네트워크는 2.4 GHz 및 5 GHz 대역을 지원하며 대역별로 구성할 수 있습니다. 자세한 내용은 [무선](../../interface_guide/wireless.md) 문서를 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치 정보가 표시됩니다. 각 클라이언트의 이름, IP 및 MAC 주소, 다운로드 및 업로드 속도, 전체 트래픽을 확인할 수 있으며 클라이언트 차단 등의 작업을 수행할 수 있습니다. 자세한 내용은 [클라이언트](../../interface_guide/clients.md) 문서를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** 메뉴로 이동하세요.

=== "GL.iNet 계정"

    GL.iNet Account를 사용하면 장치와 클라우드 서비스를 연결하고 관리할 수 있습니다. GoodCloud와 glinet App에 모두 원활하게 액세스할 수 있어 안전하고 향상된 사용 환경을 제공합니다. 이를 통해 언제 어디서나 네트워크를 더욱 편리하게 관리할 수 있습니다. 자세한 내용은 [GL.iNet 계정](../../interface_guide/glinet_account.md) 문서를 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 쉽고 간편한 방법을 제공합니다. 자세한 내용은 [GoodCloud](../../interface_guide/cloud.md) 문서를 참조하세요.

=== "GoodPAS"

    GoodPAS는 원활한 원격 액세스와 장치 관리를 위한 네트워크 기능입니다. 트래픽 난독화 기능이 있는 AmneziaWG 프로토콜을 사용하여 VPN 연결이 탐지되거나 가로채질 가능성을 줄입니다. GoodPAS를 사용하면 Main Node와 하나 이상의 Client Node 사이에 안전한 연결을 설정할 수 있습니다. Mango 2 라우터는 Client Node로 작동하여 Main Node에 연결할 수 있습니다. 홈 네트워크에 Main Node를 설정하면 Mango 2에 연결된 장치가 홈 네트워크에 원격으로 액세스하고 인터넷 트래픽을 해당 네트워크를 통해 라우팅할 수 있습니다. 자세한 내용은 [GoodPAS](../../interface_guide/goodpas_4.11.md) 문서를 참조하세요.

## VPN {#vpn}

웹 관리 패널 왼쪽에서 **VPN** 메뉴로 이동하세요.

VPN(가상 사설망)은 장치와 VPN 서버 사이에 안전하고 암호화된 터널을 생성합니다. VPN 클라이언트에 추가적인 개인정보 보호와 보안을 제공하고 VPN 서버 측의 원격 네트워크에 액세스할 수 있도록 합니다.

아래 탭을 클릭하여 GL.iNet 라우터의 VPN 기능을 알아보세요.

=== "VPN Dashboard"

    VPN 대시보드에는 라우팅 규칙, 연결된 서버, 트래픽 통계, 클라이언트 가상 IP 및 연결 로그 등의 VPN 연결 정보가 표시됩니다. 또한 VPN 킬 스위치, IP 마스커레이딩 및 MTU 등의 고급 설정을 구성할 수 있습니다. 자세한 내용은 [VPN 대시보드](../../interface_guide/vpn_dashboard.md)를 참조하세요.

=== "VPN Client Profile"

    VPN Client Profile 페이지에서는 VPN 클라이언트 연결을 더 간편하게 관리할 수 있습니다. 일부 통합 VPN 서비스에 로그인하여 연결용 프로필을 쉽게 다운로드하거나 다른 VPN 제공업체 웹사이트에서 내보낸 구성 파일을 수동으로 업로드할 수 있습니다. 자세한 내용은 [VPN 클라이언트 프로필](../../interface_guide/vpn_client_profile.md)을 참조하세요.

    - 라우터를 OpenVPN 클라이언트로 설정하려면 [OpenVPN Client](../../interface_guide/openvpn_client.md)를 참조하세요.
    - 라우터를 WireGuard 클라이언트로 설정하려면 [WireGuard Client](../../interface_guide/wireguard_client.md)를 참조하세요.

=== "OpenVPN Server"

    OpenVPN은 가상 사설망 기술을 사용하여 안전한 사이트 간 연결 또는 지점 간 연결을 설정하는 오픈 소스 VPN 프로토콜입니다.

    Mango 2 및 기타 GL.iNet 라우터는 OpenVPN 프로토콜을 지원하며 OpenVPN 서버로 설정할 수 있습니다. 자세한 내용은 [OpenVPN 서버](../../interface_guide/openvpn_server.md)를 참조하세요.

=== "WireGuard Server"

    WireGuard®는 최신 암호화 기술을 사용하는 매우 단순하면서도 빠르고 현대적인 VPN입니다. IPSec보다 더 빠르고, 단순하고, 가볍고, 유용하면서 복잡한 설정 부담을 줄이는 것을 목표로 합니다.

    Mango 2 및 기타 GL.iNet 라우터는 WireGuard 프로토콜을 지원하며 WireGuard 서버로 설정할 수 있습니다. 자세한 내용은 [WireGuard 서버](../../interface_guide/wireguard_server.md)를 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK** 메뉴로 이동하세요.

=== "Multi-WAN"

    Multi-WAN은 셀룰러, 리피터, 이더넷 등 여러 인터넷 연결을 라우터에 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 다른 인터넷 연결로 자동 전환합니다. 이를 통해 원활하고 중단 없는 인터넷 액세스를 보장합니다. 자세한 내용은 [Multi-WAN](../../interface_guide/multi-wan.md) 문서를 참조하세요.

=== "LAN"

    LAN 페이지에서는 Main Network, Guest Network, IoT Network 및 사용자 지정 VLAN 네트워크를 중앙에서 구성하고 관리할 수 있습니다. 다양한 유형의 장치 또는 트래픽을 격리하기 위해 여러 서브넷을 만들고 관리할 수 있습니다. 자세한 내용은 [LAN](../../interface_guide/lan_4.11.md) 문서를 참조하세요.

=== "이더넷 포트"

    Ethernet Port 페이지에서는 각 포트의 연결 상태를 확인하고, 이더넷 포트 역할(WAN/LAN)을 관리하고, MAC 주소와 협상된 속도 등의 정보를 확인할 수 있습니다. 물리적 포트를 생성한 서브넷에 할당할 수도 있습니다. 자세한 내용은 [이더넷 포트](../../interface_guide/ethernet_port_v4.10.md) 문서를 참조하세요.

<br>

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 Internet Protocol 버전입니다. 훨씬 더 큰 주소 공간을 제공하여 사실상 무제한에 가까운 고유 IP 주소를 사용할 수 있으므로 인터넷에 연결되는 장치 수 증가에 대응하는 데 필수적입니다. 자세한 내용은 [IPv6](../../interface_guide/ipv6.md) 문서를 참조하세요.

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 네트워크 최적화 기술입니다. 자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md) 문서를 참조하세요.

=== "네트워크 모드"

    Network Mode 페이지에서는 다양한 네트워크 배포 요구에 맞게 라우터의 작동 역할을 구성할 수 있습니다. 홈 Wi-Fi 범위 확장부터 엔터프라이즈급 다중 링크 네트워킹까지 다양한 상황에 맞는 모드를 선택할 수 있으며, 각 모드는 성능 최적화를 위해 특정 라우터 기능을 활성화하거나 비활성화합니다. 자세한 내용은 [네트워크 모드](../../interface_guide/network_mode.md) 문서를 참조하세요.

=== "네트워크 가속"

    네트워크 가속은 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높일 수 있습니다. 자세한 내용은 [네트워크 가속](../../interface_guide/network_acceleration.md) 문서를 참조하세요.

## 트래픽 제어 {#flow-control}

웹 관리 패널 왼쪽에서 **FLOW CONTROL** 메뉴로 이동하세요. 여기에서 Parental Control을 활성화할 수 있습니다.

자녀가 자주 사용하는 스마트폰이나 태블릿 등의 장치에 인터넷 차단 시간을 설정하고 부적절한 앱과 웹사이트를 차단하여 자녀의 수면의 질과 온라인 환경을 보호할 수 있습니다. 자세한 내용은 [자녀 보호](../../interface_guide/parental_control_v4.9.md) 문서를 참조하세요.

## 보안 {#security}

웹 관리 패널 왼쪽에서 **SECURITY** 메뉴로 이동하세요.

=== "포트 포워딩"

    포트 포워딩을 사용하면 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있습니다. 자세한 내용은 [포트 포워딩](../../interface_guide/port_forwarding.md) 문서를 참조하세요.

=== "관리자 액세스"

    Admin Access를 사용하면 네트워크와 라우터를 무단 액세스로부터 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 자세한 내용은 [관리자 액세스](../../interface_guide/admin_access.md) 문서를 참조하세요.

=== "NAT 모드"

    NAT Mode 페이지에서는 Full Cone NAT 및 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다. 자세한 내용은 [NAT 모드](../../interface_guide/nat_settings.md) 문서를 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하여 기능을 사용자 지정하고 확장하는 소프트웨어 구성 요소입니다. 자세한 내용은 [플러그인](../../interface_guide/plugins.md) 문서를 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 원격으로 네트워크에 액세스할 수 있습니다. 자세한 내용은 [동적 DNS](../../interface_guide/ddns.md) 문서를 참조하세요.

=== "네트워크 저장소"

    네트워크 저장소는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 파일을 공유할 수 있도록 하는 중앙 집중식 데이터 저장 솔루션입니다. 자세한 내용은 [네트워크 저장소](../../interface_guide/network_storage.md) 문서를 참조하세요.

=== "Tailscale"

    Tailscale은 어디서나 장치와 애플리케이션에 액세스할 수 있도록 하는 VPN 서비스입니다. 자세한 내용은 [Tailscale](../../interface_guide/tailscale.md) 문서를 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서 다음 항목을 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악합니다.
    * Memory Usage: 사용 중인 라우터 메모리 용량을 확인하여 리소스를 관리합니다.
    * LED Control: 라우터 LED를 켜거나 꺼서 장치 표시등을 사용자 지정합니다.
    * Flash: 라우터 플래시 저장 공간의 사용량을 확인하여 펌웨어와 구성 데이터를 저장할 공간이 충분한지 확인합니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N 등 라우터 시스템의 상세 정보를 확인합니다.
    * External Storage: USB 드라이브 또는 TF 카드와 같이 라우터에 연결된 외부 저장 장치의 상태를 확인합니다.

    이러한 기능은 라우터 작동을 효과적으로 관리하고 모니터링하는 데 필요한 정보와 제어 기능을 제공합니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md) 문서를 참조하세요.

=== "관리자 비밀번호"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경할 수 있습니다. 비밀번호는 다음 요구 사항을 충족해야 합니다.

    * 최소 10자, 최대 63자여야 합니다.
    * 영문자(대소문자 구분), 숫자 및 기호 `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ `` 를 사용할 수 있습니다.
    * 영문 대문자, 영문 소문자, 숫자, 기호 중 두 가지 이상을 포함해야 합니다.

    자세한 내용은 [Admin Password](../../interface_guide/admin_password.md) 문서를 참조하세요.

=== "업그레이드"

    Upgrade 페이지에서는 라우터 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 향상하고 새로운 기능을 사용할 수 있습니다. 이 페이지에서는 두 가지 업그레이드 옵션을 제공합니다.

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 사용할 수 있으면 최신 버전을 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하므로 업그레이드 버전과 시기를 직접 제어할 수 있습니다.

    이러한 옵션을 통해 최신 개선 사항과 수정 사항을 적용하여 라우터를 최신 상태로 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

<br>

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LED Control: 라우터 LED를 켜거나 꺼서 장치 표시등을 사용자 지정합니다.
    * Schedule Reboot: 지정한 간격으로 라우터가 자동으로 재부팅되도록 구성하여 최적의 성능과 안정성을 유지합니다.
    * Wi-Fi Status Schedule: 5GHz / 2.4GHz 대역을 제어하는 일정을 설정하여 네트워크 사용 가능 여부와 전력 소비를 더욱 효과적으로 관리합니다.

    이러한 일정 옵션을 통해 라우터 작동을 더욱 세밀하게 제어하고 특정 요구 사항과 기본 설정에 맞게 조정할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md) 문서를 참조하세요.

=== "시간대"

    Time Zone 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간에 따른 정확한 타임스탬프가 표시되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성을 올바르게 실행하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

=== "토글 버튼 설정"

    Toggle Button Settings 페이지에서는 라우터의 물리적 토글 버튼을 구성하고 빠른 액세스와 제어를 위해 버튼에 특정 기능을 할당할 수 있습니다. 이 기능은 자주 사용하는 작업과 설정에 편리한 바로 가기를 제공하여 사용자 경험을 향상하고 라우터 관리를 간소화합니다. 자세한 내용은 [토글 버튼 설정](../../interface_guide/toggle_button_settings.md) 문서를 참조하세요.

---

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 재설정하여 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정에서 현재 설치된 펌웨어 버전의 기본 설정으로 복원됩니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md) 문서를 참조하세요.

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 액세스하여 문제를 해결하고 성능을 모니터링할 수 있습니다. 이 페이지에는 다음이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널 작업 및 이벤트와 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류를 기록하여 중요한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터에서 사용하는 경우 Nginx 웹 서버의 로그로, 웹 트래픽과 서버 작업을 자세히 기록합니다.

    또한 이 페이지에는 수집된 모든 로그를 기술 지원 분석용으로 내보낼 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터 설정과 기능을 세밀하게 조정할 수 있으며, 상세한 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정 기능이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md) 문서를 참조하세요.
