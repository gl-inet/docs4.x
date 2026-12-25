# Fortify (GL-MT6000) 사용자 가이드 {#fortify-gl-mt6000-user-guide}

## 제품 개요 {#product-overview}

Fortify (GL-MT6000)는 GL.iNet과 ExpressVPN이 공동으로 출시한 Wi-Fi 6 공동 브랜드 라우터입니다. 모든 제품에는 무료 1년 ExpressVPN 구독이 제공됩니다. 라우터의 웹 관리 패널에서 직접 구독을 등록하고 계정을 연결할 수 있습니다. ExpressVPN 터널이 연결되면 라우터는 VPN 정책 설정에 따라 트래픽을 암호화하고 해당 터널을 통해 라우팅합니다.

![Fortify gl-mt6000](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000-fortify_interface.png){class="glboxshadow"}

## 구성품 {#package-contents}

- 1 x Fortify (GL-MT6000)
- 1 x 사용 설명서
- 1 x ExpressVPN 활성화 가이드
- 1 x 이더넷 케이블
- 1 x 전원 어댑터
- 1 x 감사 카드
- 1 x 변환기(배송 국가에 따라 제공됨)

![구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/unboxing.png){class="glboxshadow"}

아래에서 Fortify 개봉 동영상을 확인하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/IQEfj7Hff7U" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Fortify 설정 방법 {#how-to-set-up-fortify}

설정 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/FymI3LCRMTA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. Fortify 라우터에 연결하고 콘센트에 꽂으세요. 자동으로 시작됩니다.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 통해 컴퓨터, 노트북 또는 스마트폰 등의 장치를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치에서 Settings -> WLAN으로 이동하고 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾은 다음 비밀번호를 입력하여 연결하세요. 기본 네트워크 이름과 비밀번호는 라우터 라벨에 인쇄되어 있습니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력한 후 로그인하세요. 오른쪽 상단에서 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Next**를 클릭하세요. 비밀번호는 10–63자여야 하며 대문자, 소문자, 숫자, 특수 기호 중 최소 두 종류를 포함해야 합니다.

![Fortify 로그인 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/login1.png){class="glboxshadow"}

Wi-Fi를 설정하세요. Wi-Fi 정보를 변경한 경우 업데이트된 인증 정보로 장치를 라우터의 Wi-Fi에 다시 연결해야 합니다.

![Fortify 로그인 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/login2.png){class="glboxshadow"}

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 지침은 GL.iNet 웹 관리 패널을 통해 라우터를 구성하는 사용자에게 적용됩니다. [GL.iNet 앱](https://www.gl-inet.com/pages/app#download-app-glinet){target="_blank"}을 선호하는 경우 앱을 다운로드하고 화면의 안내를 따르세요.

지원되는 인터넷 연결 방법인 이더넷, 리피터, 테더링 및 셀룰러 중 하나를 사용하여 Fortify를 구성하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 둘 이상의 인터넷 연결을 설정하세요.

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_ethernet.png){class="glboxshadow"}

    이더넷 케이블을 사용하여 Fortify 라우터의 WAN 포트를 모뎀 등의 업스트림 장치에 연결하세요.
    
    인터넷에 성공적으로 연결되면 라우터 LED가 흰색으로 고정됩니다.

    자세한 방법은 [이더넷 케이블로 인터넷에 연결](../../interface_guide/internet_ethernet.md)을 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_repeater.png){class="glboxshadow"}

    1. 웹 관리 패널에서 INTERNET -> Repeater 섹션으로 이동하고 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi를 선택하세요.
    3. 비밀번호를 입력한 다음 **Apply**를 클릭하세요.
    
    인터넷에 성공적으로 연결되면 라우터 LED가 흰색으로 고정됩니다.

    자세한 방법은 [기존 Wi-Fi 네트워크로 인터넷에 연결](../../interface_guide/internet_repeater.md)을 참조하세요.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_tethering.png){class="glboxshadow"}

    1. USB 케이블을 사용하여 스마트폰을 라우터의 USB 포트에 연결하세요.
    2. 스마트폰에서 Settings로 이동하고 USB Tethering을 활성화하세요. iPhone에서는 이 장치를 신뢰하도록 허용하고 Personal Hotspot을 활성화하세요.
    3. 웹 관리 패널에서 INTERNET -> Tethering 섹션으로 이동하고 **Connect**를 클릭하세요.
    
    인터넷에 성공적으로 연결되면 라우터 LED가 흰색으로 고정됩니다.

    자세한 방법은 [USB 테더링으로 인터넷에 연결](../../interface_guide/internet_tethering.md)을 참조하세요.

=== "셀룰러"

    ![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_cellular.png){class="glboxshadow"}

    셀룰러 USB 모뎀을 라우터의 USB 포트에 연결하세요. USB 모뎀의 인터넷 연결을 연결된 모든 장치와 공유할 때 유용합니다.

    인터넷에 성공적으로 연결되면 라우터 LED가 흰색으로 고정됩니다.

    자세한 방법은 [셀룰러로 인터넷에 연결](../../interface_guide/internet_cellular.md)을 참조하세요.

---

다음 섹션에서는 Fortify 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정에 대한 안내를 받을 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## DNS {#dns}

웹 관리 패널 왼쪽에서 **DNS** 메뉴로 이동하세요.

라우터의 DNS 설정은 도메인 이름이 IP 주소로 변환되는 방식을 제어합니다. 이 페이지에서는 업스트림 장치에서 자동으로 가져온 DNS 서버를 사용하거나 사용자 지정 서버를 설정할 수 있습니다. DNS 옵션을 구성하고 정적 호스트 규칙을 편집할 수도 있습니다.

DNS를 설정하려면 [DNS](../../interface_guide/dns_v4.11.md)를 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 Main Network, Guest Network 및 IoT Network를 포함한 Fortify의 Wi-Fi 네트워크를 구성할 수 있습니다. 각 네트워크는 2.4 GHz 및 5 GHz 대역을 모두 지원합니다.

무선 설정 방법은 [무선](../../interface_guide/wireless.md)을 참조하세요.

## 메시 {#mesh}

웹 관리 패널 왼쪽에서 **MESH** 메뉴로 이동하세요.

메시는 Wi-Fi EasyMesh™ 표준을 기반으로 집 전체의 Wi-Fi 범위를 확장하고 끊김 없는 로밍을 제공하는 기능입니다. GL.iNet 라우터가 여러 대 있다면 한 대를 메인 라우터로, 나머지를 메시 노드로 설정하여 집 안에서 끊김 없는 Wi-Fi 로밍을 사용할 수 있습니다.

메시를 설정하려면 [메시](../../interface_guide/mesh.md)를 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 장치 이름, 연결 유형, IP 및 MAC 주소, 다운로드 및 업로드 속도, 트래픽을 포함한 연결된 장치 정보가 표시되며, 한 번의 클릭으로 특정 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다.

자세한 내용은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** 메뉴로 이동하세요.

=== "GL.iNet 계정"

    GL.iNet Account를 사용하면 장치와 클라우드 서비스를 연결하고 관리할 수 있습니다. GoodCloud와 glinet App에 모두 원활하게 액세스할 수 있어 안전하고 향상된 사용 환경을 제공합니다. 이를 통해 언제 어디서나 네트워크를 더욱 편리하게 관리할 수 있습니다.

    자세한 내용은 [GL.iNet 계정](../../interface_guide/glinet_account.md)을 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 쉽고 간편한 방법을 제공합니다.

    GoodCloud를 설정하려면 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

=== "GoodPAS"

    GoodPAS는 원활한 원격 액세스와 장치 관리를 위해 설계된 고급 네트워킹 기능입니다. GL.iNet 라우터에 내장된 GoodPAS 기능은 트래픽 난독화가 내장된 AmneziaWG 프로토콜을 사용하여 안전하고 안정적인 연결을 제공합니다.

    GoodPAS는 Main Node와 하나 이상의 Client Node 사이에 안전한 연결을 설정합니다. Fortify는 홈 네트워크에서 Main Node로 작동할 수 있습니다. 연결된 Client Node는 홈 네트워크에 원격으로 액세스하고 해당 네트워크를 통해 인터넷 트래픽을 라우팅할 수 있습니다.

    GoodPAS를 설정하려면 [GoodPAS](../../interface_guide/goodpas_4.11.md)를 참조하세요.

## VPN {#vpn}

웹 관리 패널 왼쪽에서 **VPN** 메뉴로 이동하세요.

VPN(가상 사설망)은 로컬 장치와 VPN 서버 사이에 안전하고 암호화된 트래픽 터널을 설정합니다. VPN 클라이언트의 개인 정보 보호 및 보안을 한층 강화하고 원격 VPN 서버 네트워크에 액세스할 수 있게 합니다.

Fortify는 [ExpressVPN](https://www.expressvpn.com/){target="_blank"}과 통합되어 몇 분 안에 ExpressVPN 연결을 활성화할 수 있습니다. 모든 Fortify 장치에는 무료 1년 ExpressVPN 구독이 제공됩니다. 라우터의 웹 관리 패널에서 직접 구독을 등록하고 ExpressVPN 계정을 연결할 수 있습니다. ExpressVPN 터널이 연결되면 라우터는 VPN 정책 설정에 따라 트래픽을 암호화하고 해당 터널을 통해 라우팅합니다.

무료 구독 등록 및 VPN 터널 설정 방법은 [ExpressVPN 활성화 가이드](../../interface_guide/expressvpn_activation_guide.md)를 참조하세요.

OpenVPN 서버 설정 방법은 [OpenVPN 서버](../../interface_guide/openvpn_server.md)를 참조하세요.

WireGuard 서버 설정 방법은 [WireGuard 서버](../../interface_guide/wireguard_server.md)를 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK** 메뉴로 이동하세요.

=== "Multi-WAN"

    Multi-WAN은 셀룰러, 리피터 및 이더넷 등의 여러 인터넷 연결을 라우터에 동시에 설정할 수 있는 네트워킹 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 통해 원활하고 끊김 없는 인터넷 액세스를 유지합니다.

    자세한 내용은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN 페이지에서는 Main Network, Guest Network, IoT Network 및 사용자 지정 VLAN 네트워크를 중앙에서 구성하고 관리할 수 있습니다. 다양한 유형의 장치 또는 트래픽을 격리하기 위해 여러 서브넷을 만들고 관리할 수 있습니다.

    자세한 내용은 [LAN](../../interface_guide/lan_4.11.md)을 참조하세요.

=== "이더넷 포트"

    Ethernet Port 페이지에서는 각 포트의 연결 상태를 확인하고, 이더넷 포트 역할(WAN/LAN)을 관리하고, MAC 주소와 협상된 속도 등의 정보를 확인할 수 있습니다. 물리적 포트를 생성한 서브넷에 할당할 수도 있습니다.

    자세한 내용은 [이더넷 포트](../../interface_guide/ethernet_port_v4.10.md)를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜입니다. 훨씬 넓은 주소 공간을 제공하므로 사실상 무제한에 가까운 고유 IP 주소를 사용할 수 있으며, 이는 인터넷에 연결되는 장치 수의 증가에 대응하는 데 필수적입니다.
    
    자세한 내용은 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

<br>

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 데 사용하는 네트워크 최적화 기법입니다.
    
    자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

=== "네트워크 모드"

    네트워크 모드는 장치가 네트워크에 연결되고 다른 장치와 통신하는 방식을 결정하는 구성 설정을 의미합니다.
    
    네트워크 모드 설정 방법은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 AdGuard Home, 암호화 DNS 및 VPN 등 기본 라우터에 없을 수 있는 기능을 추가하여 기능을 확장합니다.
    
    드롭인 게이트웨이 설정 방법은 [드롭인 게이트웨이 설정 방법](../../tutorials/how_to_set_up_drop_in_gateway.md)을 참조하세요.

=== "네트워크 가속"

    네트워크 가속은 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높일 수 있습니다.
    
    네트워크 가속 설정 방법은 [네트워크 가속](../../interface_guide/network_acceleration.md)을 참조하세요.

## 트래픽 제어 {#flow-control}

웹 관리 패널 왼쪽에서 **FLOW CONTROL** 메뉴로 이동하세요.

=== "네트워크 품질"

    Network Quality 대시보드는 인터넷 연결 품질을 실시간으로 모니터링합니다. 응답성, 지연 시간 및 DNS 성능을 평가하고 연결 끊김과 패킷 손실을 감지합니다. 이러한 지표는 대역폭 테스트만으로 드러나지 않을 수 있는 네트워크 불안정과 연결 문제를 식별하는 데 도움이 됩니다.

    자세한 내용은 [네트워크 품질](../../interface_guide/network_quality.md)을 참조하세요.

=== "데이터 통계"

    데이터 통계는 네트워크 사용량을 애플리케이션별로 분류하고 시각화하는 지능형 트래픽 분석 대시보드를 제공합니다. 실시간 트래픽과 과거 트래픽을 모니터링하여 네트워크를 더욱 잘 파악하고 제어할 수 있습니다.

    자세한 내용은 [데이터 통계](../../interface_guide/data_statistics.md)를 참조하세요.

=== "콘텐츠 필터"

    콘텐츠 필터는 DPI 기반 분류를 활용한 지능형 온라인 안전 기능으로, 유해하거나 악성인 웹사이트를 자동으로 차단하여 네트워크를 깨끗하고 안전하게 유지합니다.

    자세한 내용은 [콘텐츠 필터](../../interface_guide/content_filter.md)를 참조하세요.

<br>

=== "QoS"

    QoS(Quality of Service, 서비스 품질)는 네트워크 혼잡 시 영상 통화나 게임 같은 중요한 활동에 우선순위를 부여하여 대역폭 할당을 최적화하고, 지연 시간을 줄이며 전반적인 네트워크 성능을 향상시킵니다. 로컬 클라이언트 트래픽과 VPN 클라이언트 터널 트래픽에 적용되지만, 라우터가 VPN 서버로 작동할 때 수신하는 트래픽에는 적용되지 않습니다.

    자세한 내용은 [QoS](../../interface_guide/qos.md)를 참조하세요.

=== "SQM"

    SQM(Smart Queue Management, 스마트 큐 관리)은 라우터의 네트워크 트래픽을 지능적으로 관리하여 지연 시간과 "버퍼블로트"를 최소화하고 게임과 음성 통화를 더욱 원활하게 합니다.

    자세한 내용은 [SQM](../../interface_guide/sqm.md)을 참조하세요.

=== "자녀 보호"

    자녀 보호 기능은 유연한 일정과 콘텐츠 제한을 통해 자녀의 온라인 활동을 관리하도록 설계되었습니다. 부적절한 앱과 웹사이트를 한 번의 클릭으로 차단하거나 필요에 따라 도메인을 직접 입력할 수 있습니다.

    자세한 내용은 [자녀 보호](../../interface_guide/parental_control_v4.9.md)를 참조하세요.

## 보안 {#security}

웹 관리 패널 왼쪽에서 **SECURITY** 메뉴로 이동하세요.

=== "보안 검사"

    Security Scan은 라우터의 보안을 점검합니다. 라우터의 보안 설정을 평가하고 위험 알림 및 최적화 제안과 함께 보안 점수를 제공합니다. 검사 결과를 바탕으로 구성을 조정하여 라우터의 보안을 강화할 수 있습니다.

    자세한 내용은 [보안 검사](../../interface_guide/security_scan.md)를 참조하세요.

=== "ACL"

    ACL(Access Control List, 액세스 제어 목록)을 사용하면 연결 프로토콜, 장치 주소 및 포트를 기반으로 네트워크 트래픽을 관리하는 규칙을 만들 수 있습니다. 네트워크 액세스를 허용하거나 차단할지 제어합니다. 여러 ACL 규칙이 충돌하면 시스템은 우선순위가 더 높은 규칙을 적용합니다.

    자세한 내용은 [ACL](../../interface_guide/acl.md)을 참조하세요.

=== "포트 포워딩"

    포트 포워딩은 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있게 합니다.
    
    자세한 내용은 [포트 포워딩](../../interface_guide/port_forwarding.md)을 참조하세요.

---

=== "UPnP"

    UPnP(Universal Plug and Play)를 사용하면 호환되는 LAN 장치와 애플리케이션이 GL.iNet 라우터에서 포트 매핑을 자동으로 요청할 수 있습니다. 이 매핑은 들어오는 WAN 트래픽을 지정된 LAN IP 주소와 포트로 전달하므로 외부 클라이언트가 포트 포워딩 규칙을 수동으로 구성하지 않고도 로컬 서비스에 연결할 수 있습니다.

    자세한 내용은 [UPnP](../../interface_guide/upnp.md)를 참조하세요.

=== "관리자 액세스"

    Admin Access에서는 무단 액세스로부터 네트워크와 라우터를 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 있습니다:

    * Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스로의 액세스를 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서 라우터 인터페이스로의 액세스를 구성하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열려 있는 포트를 제어하여 잠재적 취약점과 무단 액세스를 제한합니다.

    자세한 내용은 [관리자 액세스](../../interface_guide/admin_access.md)를 참조하세요.

=== "NAT 모드"

    NAT Mode 페이지에서는 Full Cone NAT 및 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다.

    자세한 내용은 [NAT 모드](../../interface_guide/nat_settings.md)를 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS** 메뉴로 이동하세요.

=== "플러그인"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하여 기능을 사용자 지정하고 확장할 수 있게 하는 소프트웨어 구성 요소입니다.
    
    자세한 내용은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 네트워크에 원격으로 액세스할 수 있습니다.
    
    자세한 내용은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "네트워크 스토리지"

    네트워크 스토리지는 여러 사용자와 장치가 네트워크를 통해 파일에 액세스하고 공유할 수 있게 하는 중앙 집중식 데이터 저장 솔루션입니다.
    
    자세한 내용은 [네트워크 스토리지](../../interface_guide/network_storage.md)를 참조하세요.

=== "AdGuard Home"

    AdGuard Home은 DNS 서버로 작동하여 홈 네트워크에 연결된 모든 장치에서 원치 않는 콘텐츠를 필터링하는 네트워크 전체 광고 및 추적기 차단 솔루션입니다.
    
    자세한 내용은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

<br>

=== "Bark"

    [Bark](https://www.bark.us/){target="_blank"} 서비스는 자녀의 디지털 환경을 보호하고 포괄적인 온라인 보호 기능을 제공하는 데 도움이 됩니다. 일반적으로 유료 구독이 필요합니다. 다만 GL.iNet과 Bark의 파트너십에 따라 Fortify (GL-MT6000)에서는 Bark Home 요금제를 무료로 제공하여 추가 비용 없이 고급 모니터링 및 알림 기능을 사용할 수 있습니다.

    자세한 내용은 [Bark](../../interface_guide/bark.md)를 참조하세요.

=== "Tailscale"

    Tailscale은 전 세계 어디서나 소유한 장치와 애플리케이션에 안전하고 간편하게 액세스할 수 있게 하는 VPN 서비스입니다.

    Fortify (GL-MT6000)는 Tailscale과 통합되어 라우터를 Tailscale 가상 네트워크에 연결할 수 있습니다. 연결되면 WAN 및 LAN 리소스를 포함하여 라우터에 원격으로 액세스할 수 있습니다.
    
    자세한 내용은 [Tailscale](../../interface_guide/tailscale.md)을 참조하세요.

=== "ZeroTier"

    ZeroTier는 인터넷을 통해 안전한 가상 네트워크를 만들 수 있게 하는 소프트웨어 정의 네트워킹 솔루션으로, 장치가 동일한 로컬 네트워크에 있는 것처럼 연결합니다.
    
    자세한 내용은 [ZeroTier](../../interface_guide/zerotier.md)를 참조하세요.

=== "Tor"

    Tor(The Onion Router에서 유래)는 익명 통신을 지원하는 무료 오픈 소스 소프트웨어입니다. 개인 정보를 보호하면서 인터넷을 탐색하는 데 도움이 됩니다.

    자세한 내용은 [Tor](../../interface_guide/tor.md)를 참조하세요.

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
    
    이 기능은 라우터 작동을 효과적으로 관리하고 모니터링하는 데 필요한 정보와 제어 기능을 제공합니다.

    자세한 내용은 [개요](../../interface_guide/system_overview.md)를 참조하세요.

=== "관리자 비밀번호"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경할 수 있습니다.

    자세한 내용은 [관리자 비밀번호](../../interface_guide/admin_password.md)를 참조하세요.

=== "업그레이드"

    Upgrade 페이지는 라우터 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 개선하고 새 기능을 제공하는 데 사용됩니다. 이 페이지에는 두 가지 옵션이 있습니다:

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전이 있는지 자동으로 확인합니다. 온라인에서 새 버전을 사용할 수 있으면 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하므로 업그레이드 버전과 시기를 직접 제어할 수 있습니다.

    자세한 내용은 [업그레이드](../../interface_guide/upgrade.md)를 참조하세요.

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정의한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 주요 기능은 다음과 같습니다:

    * LED Display Schedule: 라우터 LED를 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄일 수 있습니다.
    * Schedule Reboot: 지정한 간격으로 라우터를 자동 재부팅하도록 구성하여 최적의 성능과 안정성을 유지하는 데 도움이 됩니다.
    * 5GHz / 2.4GHz Wi-Fi Status Schedule: 5GHz / 2.4GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 더욱 효율적으로 관리할 수 있습니다.
    
    이 예약 옵션을 사용하면 라우터 작동을 더욱 세밀하게 제어하여 구체적인 요구 사항과 선호에 맞출 수 있습니다.

    자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md)을 참조하세요.

<br>

=== "시간대"

    Time Zone 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간 기준의 정확한 타임스탬프가 기록되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성을 올바르게 실행하는 데 중요합니다.

    자세한 내용은 [시간대](../../interface_guide/time_zone.md)를 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 현재 라우터 펌웨어 버전을 기본 설정으로 초기화하고 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정은 현재 설치된 펌웨어 버전의 기본 설정으로 라우터를 복원합니다. 지속되는 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용합니다.

    자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md)를 참조하세요.

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 액세스하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 다음 로그가 포함됩니다:

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널 작동과 이벤트에 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터에서 Nginx 웹 서버를 사용하는 경우 웹 트래픽과 서버 작동을 상세히 기록한 로그입니다.
    
    또한 이 페이지에는 수집된 모든 로그를 내보내 기술 지원팀의 분석에 활용할 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다.

    자세한 내용은 [로그](../../interface_guide/log.md)를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 상세 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정이 포함됩니다.

    자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md)을 참조하세요.
