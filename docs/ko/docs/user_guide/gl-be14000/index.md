# Flint 4 (GL-BE14000) 사용자 가이드 {#flint-4-gl-be14000-user-guide}

## 제품 개요 {#product-overview}

Flint 4 (GL-BE14000)는 홈 라우터의 가능성을 새롭게 정의합니다. MLO를 지원하는 트라이밴드 Wi-Fi 7을 탑재하여 688 Mbps (2.4 GHz) + 4323 Mbps (5 GHz) + 8646 Mbps (6 GHz)의 최고 속도를 제공합니다. 유선 연결을 위해 10G SFP+ WAN/LAN 포트 1개, 10GE WAN/LAN 포트 1개, 2.5GE WAN/LAN 포트 1개, 2.5GE LAN 포트 3개, 1GE LAN 포트 4개로 구성된 멀티기가비트 유선 백본을 갖추고 있습니다. 고성능 VPN을 지원하며 WireGuard®와 OpenVPN DCO 모두에서 최대 1.5 Gbps의 처리량을 제공합니다. 또한 2.4인치 터치스크린 디스플레이를 탑재하여 네트워크 상태를 실시간으로 모니터링하고 장치에서 직접 주요 네트워크 지표를 확인할 수 있습니다.

![be14000 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/hardware/be14000_interfaces.png){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

- 1 x Flint 4 (GL-BE14000)
- 1 x 전원 어댑터
- 1 x 이더넷 케이블
- 1 x 사용 설명서
- 1 x 감사 카드
- 1 x 변환기(배송 국가에 따라 제공)

아래에서 Flint 4의 개봉 동영상을 확인하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/x48iKZaLaN0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 터치스크린 {#touchscreen}

| 화면 표시                    | 설명         |
| :-------------------------------- | :------------------ |
| ![부팅 중](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/power_on.png){width="500"} | 시작 중 |
| ![관리자 비밀번호 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/set_admin.png){width="400"} | 관리자 비밀번호 설정 |
| ![Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/set-wifi.png){width="400"} | Wi-Fi 설정 |
| ![홈](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/home.png){width="400"} | 홈 화면<br>**왼쪽**: 시스템 시간, 네트워크 속도, Wi-Fi, Clients, DPI, VPN 및 기타 기능의 바로가기.<br>**오른쪽**: 네 가지 연결 모드: Ethernet, Repeater, Tethering, Cellular. |
| ![인터넷](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/internet.png){width="400"} | 네트워크 상태<br>**파란색**: 활성 상태 / 인터넷에 연결됨.<br>**노란색**: 연결 중 / 네트워크 장애.<br>**흰색**: 비활성 연결. |

## Flint 4 설정 방법 {#how-to-set-up-flint-4}

이 설정 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/N3zw02XGFSU" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. 어댑터를 라우터에 연결하고 콘센트에 꽂으세요. 라우터가 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 사용하여 장치(예: 컴퓨터, 노트북 또는 스마트폰)를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블로 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치의 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾고 비밀번호를 입력하여 네트워크에 연결하세요. 기본 네트워크 이름(SSID)과 비밀번호는 라우터 라벨에 인쇄되어 있습니다.

### 3. 웹 관리 패널 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인하세요. 관리자 비밀번호와 Wi-Fi 정보를 설정한 다음 **Apply**를 클릭하세요.

### 4. 인터넷 설정 {#4-internet-setup}

지원되는 인터넷 연결 방식인 이더넷(SFP+), 이더넷(RJ45), 리피터, 테더링, 셀룰러 중 하나를 사용하여 Flint 4를 설정하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 인터넷 연결을 두 개 이상 설정하세요.

=== "이더넷(SFP+)"

    ![이더넷 SFP+](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_10g-sfp.png){class="glboxshadow"}
    
    Flint 4에는 광 업링크, 고속 스위치 백홀, 고성능 네트워크 확장을 위해 설계된 10G SFP+ WAN/LAN 포트가 있습니다. 이 포트는 기본적으로 WAN으로 설정되어 있으며 필요에 따라 LAN으로 전환할 수 있습니다.

    아래는 광 트랜시버와 광 케이블을 사용하여 Flint 4의 10G SFP+ 포트를 ISP 광 업링크에 연결하고 인터넷에 액세스하는 예시입니다. 다른 연결 방법은 [Flint 4의 10G SFP+ 포트 연결](../../faq/connecting_10g_sfp_plus_port_on_flint4.md)을 참고하세요.

    1. 호환되는 10G SFP+ 트랜시버를 Flint 4의 SFP+ 포트에 삽입한 다음 ISP 광 업링크에 연결하세요.
    2. Flint 4는 DHCP를 통해 네트워크 매개변수(IP 주소, 게이트웨이, DNS)를 자동으로 가져오려고 시도합니다. ISP에서 PPPoE 또는 고정 IP 주소 설정을 요구하는 경우 웹 관리 패널에서 WAN 연결 설정을 그에 맞게 조정하세요.
    3. 인터넷에 연결되면 터치스크린 홈 화면의 Ethernet 영역이 파란색(활성 상태)으로 바뀝니다. 터치스크린에서 Ethernet을 탭하거나 웹 관리 패널에 로그인하여 연결 세부 정보를 확인할 수 있습니다.

=== "이더넷(RJ45)"

    ![이더넷](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_ethernet.png){class="glboxshadow"}
    
    1. 이더넷 케이블로 Flint 4의 WAN 포트를 업스트림 장치(예: ISP 모뎀, 네트워크 스위치 또는 벽면 이더넷 단자)에 연결하세요.
    2. Flint 4는 DHCP를 통해 네트워크 매개변수(IP 주소, 게이트웨이, DNS)를 자동으로 가져오려고 시도합니다. ISP에서 PPPoE 또는 고정 IP 주소 설정을 요구하는 경우 웹 관리 패널에서 WAN 연결 설정을 그에 맞게 조정하세요.
    3. 인터넷에 연결되면 터치스크린 홈 화면의 Ethernet 영역이 파란색(활성 상태)으로 바뀝니다. 터치스크린에서 Ethernet을 탭하거나 웹 관리 패널에 로그인하여 연결 세부 정보를 확인할 수 있습니다.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_repeater.png){class="glboxshadow"}

    1. 터치스크린에서 **Repeater**를 탭하세요. 사용 가능한 Wi-Fi 네트워크 검색이 시작됩니다.
    2. Flint 4로 확장할 Wi-Fi 네트워크를 선택하세요.
    3. 비밀번호를 입력하고 **Apply**를 탭하세요.
    4. 인터넷에 연결되면 터치스크린 홈 화면의 Repeater 영역이 파란색(활성 상태)으로 바뀝니다. 터치스크린에서 Repeater를 탭하거나 웹 관리 패널에 로그인하여 연결 세부 정보를 확인할 수 있습니다.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_tethering.png){class="glboxshadow"}

    1. USB 데이터 케이블로 모바일 장치(예: 스마트폰)를 Flint 4의 USB-A 또는 USB-C 포트에 연결하세요.
    2. 모바일 장치에서 Settings로 이동하여 **USB Tethering** 또는 **Personal Hotspot**을 활성화하세요. iPhone에서는 메시지가 표시되면 **Trust This Device**를 탭하세요.
    3. Flint 4의 터치스크린에서 **Tethering**을 선택하고 **Connect**를 탭하세요. 그러면 모바일 장치에 연결됩니다.
    4. 인터넷에 연결되면 터치스크린 홈 화면의 Tethering 영역이 파란색(활성 상태)으로 바뀝니다. 터치스크린에서 **Tethering**을 탭하거나 웹 관리 패널에 로그인하여 연결 세부 정보를 확인할 수 있습니다.

    **참고**: 연결에 실패하면 12V/4A 전원 어댑터를 사용하고 있는지 확인하세요. 전력이 부족하면 USB 포트가 연결된 장치에 전원을 제대로 공급하지 못할 수 있습니다. 그런 다음 위 단계를 반복하거나 웹 관리 패널에 로그인하여 Tethering 연결 상태를 확인하세요.

=== "셀룰러"

    ![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_cellular.png){class="glboxshadow"}

    1. Flint 4의 USB 포트에 셀룰러 모뎀 또는 USB 동글을 꽂으세요. 이 방법은 USB 모뎀의 인터넷 연결을 연결된 모든 장치와 공유하는 데 유용합니다.
    2. 인터넷에 연결되면 터치스크린 홈 화면의 Cellular 영역이 파란색(활성 상태)으로 바뀝니다. 터치스크린에서 Cellular를 탭하거나 웹 관리 패널에 로그인하여 연결 세부 정보를 확인할 수 있습니다.

---

다음 섹션에서는 Flint 4 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정에 대한 안내를 받을 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 MLO Wi-Fi, Main Network, Guest Network, IoT Network 등 Flint 4의 다양한 Wi-Fi 네트워크를 설정할 수 있습니다. 자세한 내용은 [무선](../../interface_guide/wireless.md) 문서를 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치의 정보가 표시됩니다. 각 클라이언트의 이름, IP 주소와 MAC 주소, 다운로드 및 업로드 속도, 총 트래픽이 표시되며, 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다. 자세한 내용은 [클라이언트](../../interface_guide/clients.md) 문서를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** 메뉴로 이동하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}를 사용하면 GL.iNet 라우터에 쉽고 간편하게 원격으로 액세스하고 관리할 수 있습니다. 자세한 내용은 [GoodCloud](../../interface_guide/cloud.md) 문서를 참조하세요.

=== "AstroWarp"

    AstroWarp는 GL.iNet 라우터에 통합된 고급 네트워킹 기능입니다. 가입이나 로그인 없이 홈 네트워크에 원활하게 원격으로 액세스할 수 있습니다. 트래픽 난독화 기능이 내장된 AmneziaWG 프로토콜을 사용하여 안정적이고 안전한 연결을 유지하므로, 어디서든 신뢰할 수 있는 원격 액세스에 적합합니다. GL.iNet 라우터 관리 패널에서 직접 AstroWarp 네트워크를 설정할 수 있습니다. 액세스 코드로 라우터를 페어링하기만 하면 몇 초 만에 여행용 라우터를 홈 네트워크에 안전하게 연결할 수 있습니다. 자세한 내용은 [AstroWarp](../../interface_guide/astrowarp.md) 문서를 참조하세요.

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

    Multi-WAN은 라우터에서 여러 인터넷 연결(예: 셀룰러, 리피터, 이더넷)을 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 통해 원활하고 끊김 없는 인터넷 액세스를 유지할 수 있습니다. 자세한 내용은 [Multi-WAN](../../interface_guide/multi-wan.md) 문서를 참조하세요.

=== "서브넷"

    Subnet 페이지에서는 Main Network, Guest Network, IoT Network 및 사용자 지정 VLAN 네트워크를 한곳에서 설정하고 관리할 수 있습니다. 여러 서브넷을 생성하고 관리하여 서로 다른 유형의 장치나 트래픽을 격리할 수 있습니다. 자세한 내용은 [서브넷](../../interface_guide/subnet.md) 문서를 참조하세요.

=== "이더넷 포트"

    Ethernet Port 페이지에서는 이더넷 포트 역할(WAN/LAN)과 VLAN 분할을 관리하고, MAC 주소와 협상된 속도 등의 포트 세부 정보를 확인할 수 있습니다. 자세한 내용은 [이더넷 포트](../../interface_guide/ethernet_port_v4.10.md) 문서를 참조하세요.

<br>

=== "DNS"

    DNS 페이지에서는 사용자 지정 DNS 서버를 설정하고, DNS 리바인딩 공격 방어를 활성화하고, 모든 클라이언트의 DNS 설정을 재정의하며, 사용자 지정 DNS가 VPN DNS보다 우선하도록 설정할 수 있습니다. 업스트림 장치에서 자동으로 받은 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 수동으로 지정할 수 있습니다. 자세한 내용은 [DNS](../../interface_guide/dns.md) 문서를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜 버전입니다. 훨씬 넓은 주소 공간을 제공하여 사실상 무제한에 가까운 수의 고유 IP 주소를 사용할 수 있으며, 이는 인터넷에 연결되는 장치 수의 증가에 대응하는 데 필수적입니다. 자세한 내용은 [IPV6](../../interface_guide/ipv6.md) 문서를 참조하세요.

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 데 사용하는 네트워크 최적화 기술입니다. 자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md) 문서를 참조하세요.

<br>

=== "네트워크 모드"

    네트워크 모드는 다양한 네트워크 구축 요구 사항에 맞춰 라우터가 수행할 수 있는 여러 동작 역할과 기능을 의미합니다. 일반적인 라우터 네트워크 모드에는 라우터 모드, 확장기 모드, 액세스 포인트 모드가 있습니다. 자세한 내용은 [네트워크 모드](../../interface_guide/network_mode.md) 문서를 참조하세요.

=== "드롭인 게이트웨이"

    Drop-in Gateway는 기존 메인 라우터를 교체하거나 재설정하지 않고도 기능을 확장할 수 있는 유연한 기능입니다. GL.iNet 라우터를 Drop-in Gateway로 설정하면 기존 네트워크 인프라에 AdGuard Home, VPN, 암호화된 DNS 등의 고급 기능을 추가할 수 있습니다. 자세한 내용은 [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) 문서를 참조하세요.

=== "네트워크 가속"

    네트워크 가속은 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높일 수 있습니다. 자세한 내용은 [네트워크 가속](../../interface_guide/network_acceleration.md) 문서를 참조하세요.

## 트래픽 제어 {#flow-control}

웹 관리 패널 왼쪽에서 **FLOW CONTROL** 메뉴로 이동하세요.

=== "DPI 엔진"

    DPI(Deep Packet Inspection, 심층 패킷 검사)는 지능형 네트워크 관리의 핵심 기능입니다. 출발지 또는 목적지 주소만 식별하는 기존 라우터의 한계를 넘어 데이터 패킷의 페이로드를 심층 분석하고, 특성 라이브러리와 비교하여 사용자가 액세스하는 애플리케이션과 웹사이트를 정확하게 식별함으로써 세밀한 트래픽 분류와 제어를 지원합니다.
    
    [Netify](https://www.netify.ai/){target="_blank"}와 통합된 GL.iNet DPI 기능은 효율적으로 배포할 수 있도록 경량 임베디드 플러그인을 사용합니다. 온라인으로 업데이트되는 Netify 시그니처 데이터베이스를 통해 신뢰할 수 있는 관리를 지원하며, 네트워크 제어의 정확성과 효율성을 높입니다. 자세한 내용은 [DPI 엔진](../../interface_guide/dpi_engine.md) 문서를 참조하세요.

=== "데이터 통계"

    Data Statistics는 애플리케이션별로 네트워크 사용량을 분류하고 시각화하는 지능형 트래픽 분석 대시보드를 제공합니다. 실시간 및 과거 트래픽을 모니터링하여 네트워크 상태를 더 잘 파악하고 제어할 수 있습니다. 자세한 내용은 [데이터 통계](../../interface_guide/data_statistics.md) 문서를 참조하세요.

=== "콘텐츠 필터"

    Content Filter는 DPI 기반 분류를 활용한 지능형 온라인 보호 기능을 제공합니다. 유해하거나 악성인 웹사이트를 자동으로 차단하여 네트워크를 깨끗하고 안전하게 유지합니다. 자세한 내용은 [콘텐츠 필터](../../interface_guide/content_filter.md) 문서를 참조하세요.

<br>

=== "QoS"

    QoS(Quality of Service, 서비스 품질)는 네트워크가 혼잡할 때 중요한 활동(예: 영상 통화, 게임)에 우선순위를 부여하여 대역폭 할당을 최적화하고, 지연 시간을 줄이며, 전반적인 네트워크 성능을 향상합니다. 이 기능은 로컬 클라이언트 트래픽과 VPN 클라이언트 터널 트래픽에 적용되지만, 라우터가 VPN 서버로 동작할 때 수신하는 트래픽에는 적용되지 않습니다. 자세한 내용은 [QoS](../../interface_guide/qos.md) 문서를 참조하세요.

=== "SQM"

    SQM(Smart Queue Management, 스마트 대기열 관리)은 라우터의 네트워크 트래픽을 지능적으로 관리하여 지연 시간과 "버퍼블로트"를 최소화하고, 더욱 원활한 게임과 음성 통화를 지원합니다. 자세한 내용은 [SQM](../../interface_guide/sqm.md) 문서를 참조하세요.

=== "자녀 보호"

    자녀 보호 기능은 유연한 일정과 콘텐츠 제한을 통해 자녀의 온라인 활동을 관리하도록 설계되었습니다. 부적절한 앱과 웹사이트를 한 번의 클릭으로 차단하거나 필요에 따라 도메인을 직접 입력할 수 있습니다. 자세한 내용은 [자녀 보호](../../interface_guide/parental_control_v4.9.md) 문서를 참조하세요.

## 보안 {#security}

웹 관리 패널 왼쪽에서 **SECURITY** 메뉴로 이동하세요.

=== "포트 포워딩"

    포트 포워딩을 사용하면 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있습니다. 자세한 내용은 [포트 포워딩](../../interface_guide/port_forwarding.md) 문서를 참조하세요.

=== "ACL"

    ACL(Access Control List, 액세스 제어 목록)에서는 연결 프로토콜, 장치 주소, 포트에 따라 네트워크 트래픽을 관리하는 규칙을 만들 수 있습니다. 네트워크 액세스의 허용 또는 차단 여부를 제어합니다. 여러 ACL 규칙이 충돌하면 시스템은 우선순위가 더 높은 규칙을 적용합니다. 자세한 내용은 [ACL](../../interface_guide/acl.md) 문서를 참조하세요.

=== "관리자 액세스"

    Admin Access에서는 무단 액세스로부터 네트워크와 라우터를 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 포함되어 있습니다.

    * Local Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스에 액세스하는 것을 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통해 원격 위치에서 라우터 인터페이스에 액세스하는 것을 설정하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열려 있는 포트를 제어하여 잠재적인 취약점과 무단 액세스를 줄입니다.

    자세한 내용은 [관리자 액세스](../../interface_guide/admin_access.md) 문서를 참조하세요.

=== "NAT 모드"

    NAT Mode 페이지에서는 Full Cone NAT 및 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다. 자세한 내용은 [NAT 모드](../../interface_guide/nat_settings.md) 문서를 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하는 소프트웨어 구성 요소로, 프로그램을 사용자에 맞게 조정하고 기능을 확장할 수 있게 합니다. 자세한 내용은 [플러그인](../../interface_guide/plugins.md) 문서를 참조하세요.

=== "동적 DNS"

    Dynamic DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 네트워크에 원격으로 액세스할 수 있습니다. 자세한 내용은 [동적 DNS](../../interface_guide/ddns.md) 문서를 참조하세요.

=== "네트워크 스토리지"

    네트워크 스토리지는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 공유할 수 있는 중앙 집중식 데이터 저장 솔루션을 의미합니다. 자세한 내용은 [네트워크 스토리지](../../interface_guide/network_storage.md) 문서를 참조하세요.

<br>

=== "AdGuard Home"

    AdGuard Home은 네트워크 전체의 광고와 추적기를 차단하는 솔루션입니다. DNS 서버로 작동하여 홈 네트워크에 연결된 모든 장치에서 원치 않는 콘텐츠를 필터링합니다. 자세한 내용은 [AdGuard Home](../../interface_guide/adguardhome.md) 문서를 참조하세요.

=== "Bark"

    Flint 4에 통합된 Bark 서비스는 자녀의 디지털 환경을 보호하고 포괄적인 온라인 보호 기능을 제공하는 데 도움이 됩니다. 일반적으로 유료 구독이 필요합니다. 다만 GL.iNet은 Bark와의 파트너십을 통해 Flint 4를 포함한 일부 라우터 모델에서 Bark Home 요금제를 무료로 제공하므로, 추가 비용 없이 고급 모니터링과 알림 기능을 사용할 수 있습니다. 자세한 내용은 [Bark](../../interface_guide/bark.md) 문서를 참조하세요.

=== "Tailscale"

    Tailscale은 어디서든 장치와 애플리케이션에 액세스할 수 있는 VPN 서비스입니다. 자세한 내용은 [Tailscale](../../interface_guide/tailscale.md) 문서를 참조하세요.

=== "ZeroTier"

    ZeroTier는 인터넷을 통해 안전한 가상 네트워크를 만들고, 장치가 동일한 로컬 네트워크에 있는 것처럼 연결할 수 있는 소프트웨어 정의 네트워킹 솔루션입니다. 자세한 내용은 [ZeroTier](../../interface_guide/zerotier.md) 문서를 참조하세요.

=== "Tor"

    Tor는 The Onion Router의 약자로, 인터넷에서 익명 통신을 지원하는 개인정보 보호 중심의 네트워크입니다. 자원봉사자가 운영하는 여러 서버(노드)를 거쳐 인터넷 트래픽을 라우팅하여 사용자의 위치와 사용 내역을 숨기고 온라인 활동을 추적하기 어렵게 만듭니다. 자세한 내용은 [Tor](../../interface_guide/tor.md) 문서를 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 파악할 수 있습니다. 이 페이지에서 다음 항목을 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악할 수 있습니다.
    * Memory Usage: 라우터의 메모리 사용량을 확인하여 리소스를 관리할 수 있습니다.
    * Flash Usage: 라우터의 플래시 스토리지 사용량을 확인하여 펌웨어와 설정 데이터를 저장할 공간이 충분한지 확인할 수 있습니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 주소, 장치 S/N 등 라우터 시스템의 상세 정보를 확인할 수 있습니다.
    * External Storage: USB 드라이브나 TF 카드 등 라우터에 연결된 외부 저장 장치의 상태를 확인할 수 있습니다.
    
    이러한 기능은 라우터 동작을 효과적으로 관리하고 모니터링하는 데 필요한 핵심 정보와 제어 기능을 제공합니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md) 문서를 참조하세요.

=== "관리자 비밀번호"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 관리하여 권한이 있는 사용자만 설정을 변경하도록 제한할 수 있습니다. 자세한 내용은 [관리자 비밀번호](../../interface_guide/admin_password.md) 문서를 참조하세요.

=== "업그레이드"

    Upgrade 페이지는 라우터 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 개선하고 새로운 기능을 사용할 수 있도록 하는 페이지입니다. 이 페이지에서는 두 가지 업그레이드 방법을 제공합니다.

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 최신 버전을 사용할 수 있으면 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트합니다. 업그레이드 버전과 시점을 직접 선택할 수 있습니다.

    자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

<br>

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LCD Display Schedule: 라우터의 LCD 디스플레이가 자동으로 켜지거나 꺼지는 일정을 설정하여 특정 시간대의 빛 공해를 줄입니다.
    * Schedule Reboot: 지정된 간격으로 라우터를 자동 재부팅하도록 설정하여 최적의 성능과 안정성을 유지할 수 있습니다.
    * Wi-Fi Status Schedule: 6GHz / 5GHz / 2.4GHz / MLO Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 사용 가능 시간을 관리하고 전력 소비를 줄입니다.
    
    이러한 일정 설정 옵션으로 라우터 동작을 더욱 세밀하게 제어하여 필요와 선호에 맞게 조정할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md) 문서를 참조하세요.
    
=== "디스플레이 관리"

    Display Management 페이지에서는 터치스크린 디스플레이와 관련 설정을 관리하는 다양한 기능을 제공합니다.

    ‒ Wallpaper: 배경 화면과 화면이 켜질 때의 표시 스타일을 사용자에 맞게 설정합니다.
    ‒ Brightness: 터치스크린 밝기를 조절합니다. 슬라이더를 사용하거나 특정 백분율을 입력하여 주변 조명 환경에 맞게 조절하세요.
    ‒ Auto Lock: 아무런 조작이 없을 때 화면이 자동으로 잠기기까지의 대기 시간을 설정합니다. 설정 범위는 1분에서 30분까지입니다.
    ‒ Screen Always On: 이 옵션을 전환하여 터치스크린을 계속 켜 둘지, 일정 시간 조작이 없으면 끌지 선택합니다.
    ‒ Enable Screen Passcode: 터치스크린에 암호를 설정하여 보안을 한층 강화합니다.

    자세한 내용은 [디스플레이 관리](../../interface_guide/display_management.md) 문서를 참조하세요.

=== "시간대"

    Time Zone 페이지에서는 라우터에 올바른 시간대를 설정하여 모든 예약 작업, 로그, 시스템 이벤트에 현지 시간 기준의 정확한 타임스탬프가 기록되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 설정이 올바르게 실행되도록 하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

<br>

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 모든 사용자 지정 설정을 삭제하고 라우터의 현재 펌웨어 버전을 기본 설정으로 초기화할 수 있습니다. 이 과정은 라우터를 현재 설치된 펌웨어 버전의 기본 설정으로 복원합니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 설정으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md) 문서를 참조하세요.

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트가 기록된 다양한 로그에 액세스하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 이 페이지에는 다음 항목이 포함되어 있습니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널 동작 및 이벤트와 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터가 Nginx 웹 서버를 사용하는 경우, 웹 트래픽과 서버 동작에 관한 상세 정보가 기록된 Nginx 웹 서버 로그입니다.
    
    또한 이 페이지에는 수집된 모든 로그를 내보내 기술 지원 분석에 제공할 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 설정 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스에서 제공하는 옵션을 넘어 라우터의 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 세부 네트워크 설정, 방화벽 설정, 기타 고급 시스템 사용자 지정 설정이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md) 문서를 참조하세요.
