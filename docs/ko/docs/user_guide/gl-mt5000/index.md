# Brume 3 (GL-MT5000) 사용자 가이드 {#brume-3-gl-mt5000-user-guide}

## 제품 개요 {#product-overview}

Brume 3 (GL-MT5000)는 OpenWrt v21.02를 실행하는 고성능 보안 게이트웨이로, MediaTek 쿼드 코어 Cortex-A53 CPU, 1GB RAM, 플러그인 확장을 위한 8GB eMMC 스토리지를 갖추고 있습니다. 컴팩트한 설계로 공간이 제한된 환경에 적합하며, 홈 VPN 호스팅, 사이트 간 연결 SD-WAN 및 30개 이상의 VPN 서비스를 지원하여 서로 다른 위치 간에 안전하게 연결할 수 있습니다. 또한 GL.iNet의 DPI 기능, 자녀 보호 및 AdGuard Home을 제공하여 기술 애호가와 비즈니스 사용자의 다양한 요구를 충족합니다.

![gl-mt5000 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/hardware_info/mt5000_interface.png){class="glboxshadow"}

## 구성품 {#package-contents}

- 1 x Brume 3 (GL-MT5000)
- 1 x 전원 어댑터
- 1 x 이더넷 케이블
- 1 x 사용 설명서
- 1 x 감사 카드
- 1 x 변환기(배송 국가에 따라 제공됨)

![구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/unboxing.png){class="glboxshadow"}

아래에서 Brume 3 개봉 동영상을 확인하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/PupxjK_u8O8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Brume 3 설정 방법 {#how-to-set-up-brume-3}

설정 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/RwbdUy79WHI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. Brume 3에 연결하고 콘센트에 꽂으세요. 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

이더넷 케이블을 사용하여 컴퓨터나 노트북 등의 유선 장치를 Brume 3의 LAN 포트에 연결하세요.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 구성하는 사용자에게 적용됩니다.

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력한 후 로그인하세요. 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

### 4. 인터넷 설정 {#4-internet-setup}

지원되는 인터넷 연결 방법인 이더넷, 테더링 및 셀룰러(선택 사항) 중 하나를 사용하여 Brume 3를 구성하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 둘 이상의 인터넷 연결을 설정하세요.

=== "이더넷"
    
    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/internet/mt5000_ethernet.png){class="glboxshadow"}

    이더넷 케이블을 사용하여 Brume 3의 WAN 포트를 모뎀 등의 업스트림 장치에 연결하세요.
    
    Brume 3가 인터넷에 성공적으로 연결되면 웹 관리 패널의 INTERNET 페이지에서 "Ethernet" 옆에 녹색 점이 표시되고 Brume 3의 물리적 LED가 흰색으로 고정됩니다. 자세한 내용은 [이더넷 케이블로 인터넷에 연결](../../interface_guide/internet_ethernet.md) 문서를 참조하세요.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/internet/mt5000_tethering.png){class="glboxshadow"}

    1. USB 3.0 데이터 케이블을 사용하여 모바일 장치를 Brume 3의 USB Type-C 포트에 연결하세요.
    2. 모바일 장치의 설정에서 USB 테더링을 활성화하세요.
    3. 웹 관리 패널의 INTERNET 페이지에서 "Tethering" 섹션의 **Connect**를 클릭하세요.
    
    Brume 3가 인터넷에 성공적으로 연결되면 웹 관리 패널의 INTERNET 페이지에서 "Tethering" 옆에 녹색 점이 표시되고 Brume 3의 물리적 LED가 흰색으로 고정됩니다. 자세한 내용은 [USB 테더링으로 인터넷에 연결](../../interface_guide/internet_tethering.md) 문서를 참조하세요.

=== "셀룰러"

    이 연결 방법에는 별도의 USB-C to USB-A 어댑터 케이블이 필요합니다.
    
    별도의 USB-C to USB-A 어댑터 케이블을 사용하여 셀룰러 USB 모뎀을 Brume 3의 USB Type-C 포트에 연결하세요. USB 모뎀의 인터넷 연결을 연결된 모든 클라이언트 장치와 공유할 때 유용합니다.

    Brume 3가 인터넷에 성공적으로 연결되면 웹 관리 패널의 INTERNET 페이지에서 "Cellular" 옆에 녹색 점이 표시되고 Brume 3의 물리적 LED가 흰색으로 고정됩니다. 자세한 내용은 [셀룰러로 인터넷에 연결](../../interface_guide/internet_cellular.md) 문서를 참조하세요.

---

다음 섹션에서는 Brume 3 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태와 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 3가지 인터넷 액세스 방식(Ethernet, Tethering, Cellular)을 구성할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정에 대한 안내를 받을 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치의 정보가 표시됩니다. 각 클라이언트의 이름, IP 및 MAC 주소, 다운로드 및 업로드 속도, 총 트래픽을 확인할 수 있으며, 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다.

클라이언트 설정 방법은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** 메뉴로 이동하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} 클라우드 관리 서비스는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 쉽고 간단한 방법을 제공합니다.
    
    GoodCloud 설정 방법은 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

=== "AstroWarp"

    AstroWarp는 원활한 원격 네트워킹과 원격 장치 관리를 위한 네트워크 기능입니다. GL.iNet 라우터와의 통합을 위해 특별히 구축되었으며, 상위 및 하위 장치 제어를 포함하여 전체 네트워크의 포괄적인 장치 관리를 지원합니다. 네트워크 전체 관리와 향후 하드웨어 수준 제어 지원에 중점을 둔 AstroWarp는 장치를 관리하고 안전하고 안정적인 네트워크를 유지하기 위한 더욱 강력하고 신뢰할 수 있는 솔루션을 제공합니다.
    
    AstroWarp 설정 방법은 [AstroWarp](../../interface_guide/astrowarp.md)를 참조하세요.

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

    Multi-WAN은 이더넷, 테더링 및 셀룰러 등의 여러 인터넷 연결을 라우터에 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 통해 원활하고 끊김 없는 인터넷 액세스를 유지합니다.

    Multi-WAN 설정 방법은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN(Local Area Network, 근거리 통신망)은 집이나 사무실처럼 제한된 지리적 영역 내의 컴퓨터와 장치를 연결하는 네트워크입니다. 고속 데이터 전송과 리소스 공유를 지원하여 장치 간에 효율적으로 통신할 수 있습니다.
    
    LAN 설정 방법은 [LAN](../../interface_guide/lan.md)을 참조하세요.

=== "DNS"

    DNS 페이지에서는 사용자 지정 DNS 서버를 설정하고, DNS 리바인딩 공격 방지를 활성화하고, 모든 클라이언트의 DNS 설정을 재정의하고, 사용자 지정 DNS가 VPN DNS보다 우선하도록 설정할 수 있습니다. 업스트림 장치에서 자동으로 가져온 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 수동으로 지정할 수 있습니다.

    DNS 설정 방법은 [DNS](../../interface_guide/dns.md)를 참조하세요.

<br>

=== "이더넷 포트"

    Ethernet Port 페이지에서는 WAN 및 LAN 포트를 구성하고, WAN/LAN 인터페이스를 이더넷으로 설정하고, WAN 인터페이스의 MAC 모드 및 MAC 주소를 지정하고, 협상된 네트워크 포트 속도를 확인할 수 있습니다.

    이더넷 포트 관리 방법은 [이더넷 포트](../../interface_guide/ethernet_port.md)를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜입니다. 훨씬 넓은 주소 공간을 제공하므로 사실상 무제한에 가까운 고유 IP 주소를 사용할 수 있으며, 이는 인터넷에 연결되는 장치 수의 증가에 대응하는 데 필수적입니다.
    
    IPv6 설정 방법은 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 데 사용하는 네트워크 최적화 기법입니다.
    
    IGMP 스누핑 설정 방법은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

<br>

=== "네트워크 모드"

    네트워크 모드는 장치가 네트워크에 연결되고 다른 장치와 통신하는 방식을 결정하는 구성 설정을 의미합니다.
    
    네트워크 모드 설정 방법은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 AdGuard Home, 암호화 DNS 및 VPN 클라이언트 등의 기능으로 기본 라우터의 기능을 확장합니다. 자세한 내용은 [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) 문서를 참조하세요.

=== "네트워크 가속"

    네트워크 가속은 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높일 수 있습니다.
    
    네트워크 가속 설정 방법은 [네트워크 가속](../../interface_guide/network_acceleration.md)을 참조하세요.

## 트래픽 제어 {#flow-control}

웹 관리 패널 왼쪽에서 **FLOW CONTROL** 메뉴로 이동하세요.

=== "DPI 엔진"

    DPI(Deep Packet Inspection, 심층 패킷 검사)는 지능형 네트워크 관리의 핵심 기능입니다. 출발지 또는 목적지 주소만 식별하는 기존 라우터의 한계를 극복하고, 데이터 패킷의 페이로드를 심층 분석하며, 특징 라이브러리와 비교하여 사용자가 액세스한 애플리케이션과 웹사이트를 정확하게 식별하므로 세밀한 트래픽 분류와 제어가 가능합니다.
    
    [Netify](https://www.netify.ai/){target="_blank"}와 통합된 GL.iNet DPI 기능은 효율적인 배포를 위해 경량 임베디드 플러그인을 사용합니다. 온라인으로 업데이트되는 Netify 시그니처 데이터베이스를 통해 안정적인 관리가 가능하며, 네트워크 제어의 정확성과 효율성이 향상됩니다. 자세한 내용은 [DPI 엔진](../../interface_guide/dpi_engine.md) 문서를 참조하세요.

=== "데이터 통계"

    데이터 통계는 네트워크 사용량을 애플리케이션별로 분류하고 시각화하는 지능형 트래픽 분석 대시보드를 제공합니다. 실시간 트래픽과 과거 트래픽을 모니터링하여 네트워크를 더욱 잘 파악하고 제어할 수 있습니다. 자세한 내용은 [데이터 통계](../../interface_guide/data_statistics.md) 문서를 참조하세요.

=== "콘텐츠 필터"

    콘텐츠 필터는 DPI 기반 분류를 활용한 지능형 온라인 안전 기능으로, 유해하거나 악성인 웹사이트를 자동으로 차단하여 네트워크를 깨끗하고 안전하게 유지합니다. 자세한 내용은 [콘텐츠 필터](../../interface_guide/content_filter.md) 문서를 참조하세요.

<br>

=== "QoS"

    QoS(Quality of Service, 서비스 품질)는 네트워크 혼잡 시 영상 통화나 게임 같은 중요한 활동에 우선순위를 부여하여 대역폭 할당을 최적화하고, 지연 시간을 줄이며 전반적인 네트워크 성능을 향상시킵니다. 로컬 클라이언트 트래픽과 VPN 클라이언트 터널 트래픽에 적용되지만, 라우터가 VPN 서버로 작동할 때 수신하는 트래픽에는 적용되지 않습니다. 자세한 내용은 [QoS](../../interface_guide/qos.md) 문서를 참조하세요.

=== "SQM"

    SQM(Smart Queue Management, 스마트 큐 관리)은 라우터의 네트워크 트래픽을 지능적으로 관리하여 지연 시간과 "버퍼블로트"를 최소화하고 게임과 음성 통화를 더욱 원활하게 합니다. 자세한 내용은 [SQM](../../interface_guide/sqm.md) 문서를 참조하세요.

=== "자녀 보호"

    자녀 보호 기능은 유연한 일정과 콘텐츠 제한을 통해 자녀의 온라인 활동을 관리하도록 설계되었습니다. 부적절한 앱과 웹사이트를 한 번의 클릭으로 차단하거나 필요에 따라 도메인을 직접 입력할 수 있습니다.

    자녀 보호 설정 방법은 [자녀 보호](../../interface_guide/parental_control_v4.9.md)를 참조하세요.

## 보안 {#security}

웹 관리 패널 왼쪽에서 **SECURITY** 메뉴로 이동하세요.

=== "포트 포워딩"

    포트 포워딩은 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있게 합니다.
    
    포트 포워딩 설정 방법은 [포트 포워딩](../../interface_guide/port_forwarding.md)을 참조하세요.

=== "ACL"

    ACL(Access Control List, 액세스 제어 목록)을 사용하면 연결 프로토콜, 장치 주소 및 포트를 기반으로 네트워크 트래픽을 관리하는 규칙을 만들 수 있습니다. 네트워크 액세스를 허용하거나 차단할지 제어합니다. 여러 ACL 규칙이 충돌하면 시스템은 우선순위가 더 높은 규칙을 적용합니다. 자세한 내용은 [ACL](../../interface_guide/acl.md) 문서를 참조하세요.

=== "관리자 액세스"

    Admin Access에서는 무단 액세스로부터 네트워크와 라우터를 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 있습니다:

    * Local Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스로의 액세스를 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서 라우터 인터페이스로의 액세스를 구성하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열려 있는 포트를 제어하여 잠재적 취약점과 무단 액세스를 제한합니다.

    자세한 내용은 [관리자 액세스](../../interface_guide/admin_access.md) 문서를 참조하세요.

=== "NAT 모드"

    NAT Mode 페이지에서는 Full Cone NAT 및 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다.

    NAT 설정 방법은 [NAT 모드](../../interface_guide/nat_settings.md)를 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하여 기능을 사용자 지정하고 확장할 수 있게 하는 소프트웨어 구성 요소입니다.
    
    플러그인 설정 방법은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 네트워크에 원격으로 액세스할 수 있습니다.
    
    동적 DNS 설정 방법은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "네트워크 스토리지"

    네트워크 스토리지는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 공유할 수 있게 하는 중앙 집중식 데이터 저장 솔루션입니다.
    
    네트워크 스토리지 설정 방법은 [네트워크 스토리지](../../interface_guide/network_storage.md)를 참조하세요.

<br>

=== "AdGuard Home"

    AdGuard Home은 DNS 서버로 작동하여 홈 네트워크에 연결된 모든 장치에서 원치 않는 콘텐츠를 필터링하는 네트워크 전체 광고 및 추적기 차단 솔루션입니다.
    
    AdGuard Home 설정 방법은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

=== "Tailscale"

    Tailscale은 어디서나 장치와 애플리케이션에 액세스할 수 있게 하는 VPN 서비스입니다.
    
    Tailscale 설정 방법은 [Tailscale](../../interface_guide/tailscale.md)을 참조하세요.

=== "ZeroTier"

    ZeroTier는 인터넷을 통해 안전한 가상 네트워크를 만들 수 있게 하는 소프트웨어 정의 네트워킹 솔루션으로, 장치가 동일한 로컬 네트워크에 있는 것처럼 연결합니다.
    
    ZeroTier 설정 방법은 [ZeroTier](../../interface_guide/zerotier.md)를 참조하세요.

=== "Tor"

    Tor(The Onion Router)는 인터넷에서 익명 통신을 지원하는 개인 정보 보호 중심 네트워크입니다. 자원봉사자가 운영하는 여러 서버(노드)를 통해 인터넷 트래픽을 라우팅하여 사용자의 위치와 사용 내역을 숨기므로 온라인 활동을 추적하기 어렵게 합니다.
    
    * [Tor 설정 방법](../../interface_guide/tor.md)

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서 다음을 확인할 수 있습니다:

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적 병목 현상을 식별할 수 있습니다.
    * Memory Usage: 라우터의 메모리 사용량을 확인하여 리소스 관리에 활용할 수 있습니다.
    * LED Control: 라우터의 LED를 켜거나 꺼서 장치의 시각적 표시를 사용자 지정할 수 있습니다.
    * Flash Usage: 라우터의 플래시 스토리지 사용량을 확인하여 펌웨어와 구성 데이터를 위한 공간이 충분한지 확인할 수 있습니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N을 포함한 라우터 시스템의 자세한 정보를 확인할 수 있습니다.
    * External Storage: USB 드라이브나 TF 카드 등 라우터에 연결된 외부 저장 장치의 상태를 확인할 수 있습니다.
    
    이 기능은 라우터 작동을 효과적으로 관리하고 모니터링하는 데 필요한 정보와 제어 기능을 제공합니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md) 문서를 참조하세요.

=== "관리자 비밀번호"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경하여 권한이 있는 사용자만 설정을 변경할 수 있게 할 수 있습니다.

    보안을 위해 **Prevent Weak Password**를 켜는 것이 좋습니다.

    **Prevent Weak Password**가 켜져 있으면 새 비밀번호에 다음 요구 사항이 적용됩니다.

    * 최소 5자, 최대 63자여야 합니다.
    * 영문자(대소문자 구분), 숫자 및 기호 `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ ``를 사용할 수 있습니다.
    * 대문자, 소문자, 숫자, 기호 중 최소 두 종류를 포함해야 합니다.

=== "업그레이드"

    Upgrade 페이지는 라우터 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 개선하고 새 기능을 제공하는 데 사용됩니다. 이 페이지에는 두 가지 업그레이드 옵션이 있습니다:

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전이 있는지 자동으로 확인합니다. 온라인에서 새 버전을 사용할 수 있으면 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하므로 업그레이드 버전과 시기를 직접 제어할 수 있습니다.

    이 옵션을 사용하여 최신 개선 사항과 수정 사항을 적용하고 라우터를 최신 상태로 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정의한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 주요 기능은 다음과 같습니다:

    * LED Display Schedule: 라우터 LED를 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄일 수 있습니다.
    * Schedule Reboot: 지정한 간격으로 라우터를 자동 재부팅하도록 구성하여 최적의 성능과 안정성을 유지하는 데 도움이 됩니다.
    
    이 예약 옵션을 사용하면 라우터 작동을 더욱 세밀하게 제어하여 구체적인 요구 사항과 선호에 맞출 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md) 문서를 참조하세요.

<br>

=== "시간대"

    Time Zone 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간 기준의 정확한 타임스탬프가 기록되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성을 올바르게 실행하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 현재 라우터 펌웨어 버전을 기본 설정으로 초기화하고 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정은 현재 설치된 펌웨어 버전의 기본 설정으로 라우터를 복원합니다. 지속되는 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용합니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md) 문서를 참조하세요.

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 액세스하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 다음 로그가 포함됩니다:

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널 작동과 이벤트에 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터에서 Nginx 웹 서버를 사용하는 경우 웹 트래픽과 서버 작동을 상세히 기록한 로그입니다.
    
    또한 이 페이지에는 수집된 모든 로그를 내보내 기술 지원팀의 분석에 활용할 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 상세 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md) 문서를 참조하세요.
