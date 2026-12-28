# Mango (GL-MT300N-V2) 사용 가이드 {#mango-gl-mt300n-v2-user-guide}

## 제품 개요 {#product-overview}

Mango (GL-MT300N-V2)는 휴대와 여행에 적합하도록 설계된 포켓 크기의 미니 라우터로, 최대 300Mbps의 무선 전송 속도를 지원합니다. Mango는 OpenVPN, WireGuard®, DNS 서버 지원을 비롯한 고급 보안 기능을 제공합니다. 공용 네트워크를 개인 Wi-Fi로 전환하여 안전하게 인터넷을 이용할 수 있으며, 30개 이상의 VPN 서비스 제공업체에서 제공하는 VPN 구성 파일을 업로드하여 VPN 클라이언트로 설정할 수도 있습니다. 이를 통해 장치와 VPN 서버 간의 트래픽을 암호화하고 개인정보 보호와 보안을 강화할 수 있습니다.

![mt300n-v2 제품 그림](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/product_info/mt300n_v2_overview.png){class="glboxshadow"}

## Mango 설정 방법 {#how-to-set-up-mango}

Mango를 설정할 때는 지원되는 네 가지 인터넷 연결 방식인 이더넷, 리피터, 테더링, 셀룰러 중 하나를 사용합니다. 아래 단계를 따르세요.

### 1. 전원 켜기 {#1-power-on}

Micro USB 전원 케이블을 라우터의 전원 포트에 꽂고, 반대쪽 끝을 5V/2A 전원 어댑터(별도 구매)에 연결한 다음 전원 콘센트에 꽂으세요.

### 2. 장치 연결 {#2-connect-device}

Wi-Fi 또는 이더넷을 사용하여 장치(예: 데스크톱 컴퓨터, 노트북, 스마트폰)를 라우터에 연결하세요.

- 이더넷

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

- Wi-Fi

    장치에서 Settings -> WLAN으로 이동하여 사용 가능한 네트워크 목록에서 라우터의 Wi-Fi 네트워크 이름을 찾고 비밀번호를 입력하세요. 기본 네트워크 이름과 비밀번호는 라우터 하단 라벨에 인쇄되어 있습니다.

### 3. 웹 관리 패널 로그인 {#3-log-in-to-web-admin-panel}

웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인하세요. 언어를 선택하고 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

Wi-Fi 정보를 변경하면 변경된 인증 정보로 장치를 라우터의 Wi-Fi에 다시 연결해야 합니다.

### 4. 인터넷 설정 {#4-internet-setup}

**참고:** 다음 안내는 GL.iNet 웹 관리 패널을 통해 라우터를 설정하는 사용자를 대상으로 합니다. GL.iNet 앱을 사용하려면 [앱을 다운로드](https://www.gl-inet.com/app/){target="_blank"}하고 화면의 안내를 따르세요.

지원되는 인터넷 연결 방식인 이더넷, 리피터, 테더링, 셀룰러 중 하나를 사용하여 Mango를 설정하세요. [Multi-WAN](../../interface_guide/multi-wan.md) 기능을 사용하려면 인터넷 연결을 두 개 이상 설정하세요.

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/ethernet.png){class="glboxshadow"}

    이더넷 케이블로 라우터의 WAN 포트와 모뎀 등의 업스트림 장치를 연결하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Ethernet 영역에 녹색 점이 표시됩니다. 자세한 내용은 [이더넷 케이블로 인터넷에 연결](../../interface_guide/internet_ethernet.md) 문서를 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/repeater.png){class="glboxshadow"}

    1. 웹 관리 패널의 INTERNET 페이지에서 Repeater 영역을 찾아 **Connect**를 클릭하세요.
    2. 사용 가능한 네트워크에서 Wi-Fi 네트워크를 선택하세요.
    3. 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Repeater 영역에 녹색 점이 표시됩니다. 자세한 내용은 [기존 Wi-Fi 네트워크를 통해 인터넷에 연결](../../interface_guide/internet_repeater.md) 문서를 참조하세요.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/tethering.png){class="glboxshadow"}

    1. USB 케이블을 사용하여 모바일 장치(예: 스마트폰 또는 USB 동글)를 라우터의 USB 포트에 연결하세요.
    2. 모바일 장치에서 Settings로 이동하여 USB Tethering을 활성화하세요.
    3. 웹 관리 패널의 INTERNET 페이지에서 Tethering 영역의 **Connect**를 클릭하세요.

    인터넷에 성공적으로 연결되면 INTERNET 페이지의 Tethering 영역에 녹색 점이 표시됩니다. 자세한 내용은 [USB 테더링으로 인터넷에 연결](../../interface_guide/internet_tethering.md) 문서를 참조하세요.

=== "셀룰러"

    ![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/usb_modem.png){class="glboxshadow"}

    이 방식은 USB 모뎀의 인터넷 연결을 연결된 모든 장치와 공유할 때 유용합니다.

    1. 셀룰러 연결을 지원하는 USB 모뎀을 라우터의 USB 포트에 꽂으세요.
    2. 웹 관리 패널의 INTERNET 페이지에서 Cellular 영역을 찾아 **Connect**를 클릭하세요.
    3. 인터넷에 성공적으로 연결되면 INTERNET 페이지의 Cellular 영역에 녹색 점이 표시됩니다.

    자세한 내용은 [USB 모뎀으로 인터넷에 연결](../../interface_guide/internet_cellular.md) 문서를 참조하세요.

---

다음 섹션에서는 Mango 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET** 메뉴로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 라우터 모델에 따라 최대 4가지 인터넷 액세스 방식(Ethernet, Repeater, Tethering, Cellular)을 구성할 수 있습니다.

인터넷을 설정하려면 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS** 메뉴로 이동하세요.

Wireless 페이지에서는 2.4 GHz Wi-Fi 네트워크 설정을 구성할 수 있습니다. Wi-Fi 활성화, 송신(TX) 출력 설정, Wi-Fi 이름(SSID) 지정, Wi-Fi 보안 모드 및 비밀번호 선택, SSID 표시 여부 설정, Wi-Fi 모드, 대역폭, 채널 선택 등이 가능합니다.

무선 설정 방법은 [무선](../../interface_guide/wireless_v4.8.md)을 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS** 메뉴로 이동하세요.

Clients 페이지에는 연결된 장치의 정보가 표시됩니다. 각 클라이언트의 이름, IP 주소와 MAC 주소, 다운로드 및 업로드 속도, 총 트래픽을 확인할 수 있으며, 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다.

클라이언트 설정 방법은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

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

    플러그인은 라우터의 기능을 확장하는 추가 기능입니다.

    플러그인 설정 방법은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인에 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이도 네트워크에 원격으로 액세스할 수 있습니다.

    동적 DNS 설정 방법은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} 클라우드 관리 서비스는 GL.iNet 라우터에 원격으로 액세스하고 관리할 수 있는 쉽고 간단한 방법을 제공합니다.

    GoodCloud 설정 방법은 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK** 메뉴로 이동하세요.

=== "방화벽"

    Firewall 페이지는 네트워크에 필수적인 보안 강화 기능을 제공합니다. Port Forwarding, Open Ports, DMZ 등의 기능이 포함되어 있습니다. 이러한 도구를 사용하여 네트워크의 트래픽 흐름을 관리하고 사용자 지정하며 보안을 강화할 수 있습니다.

    * Port Forwarding: 인터넷에서 들어오는 특정 트래픽을 네트워크 내 지정된 장치로 전달하여 게임 서버나 웹 서버 등의 서비스에 액세스할 수 있게 합니다.
    * Open Ports: 라우터에서 열려 있는 포트를 모니터링하고 제어하여 무단 액세스와 잠재적인 보안 위협을 방지하는 데 도움이 됩니다.
    * DMZ(비무장 지대): 모든 인바운드 트래픽을 한 장치로 전달하여 해당 장치를 인터넷에 노출합니다.

    방화벽 관련 설정 방법은 [방화벽](../../interface_guide/firewall.md)을 참조하세요.

=== "Multi-WAN"

    Multi-WAN은 라우터에서 여러 인터넷 연결(예: 셀룰러, 리피터, 이더넷)을 동시에 설정할 수 있는 네트워크 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 통해 원활하고 중단 없는 인터넷 접속을 보장합니다.

    Multi-WAN 설정 방법은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN 페이지에서는 라우터의 로컬 영역 네트워크 설정을 관리하고 구성할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Router IP Address: 네트워크 구성에 맞게 라우터의 IP 주소를 변경합니다.
    * Netmask: 네트워크 크기와 IP 주소 범위를 결정하는 서브넷 마스크를 설정합니다.
    * DHCP: 네트워크의 장치에 IP 주소를 자동으로 할당하는 동적 호스트 구성 프로토콜을 활성화하거나 구성합니다.
    * Address Reservation: 특정 장치에 특정 IP 주소를 예약하여 DHCP 서버에서 항상 동일한 IP 주소를 받도록 합니다.

    LAN 설정 방법은 [LAN](../../interface_guide/lan.md)을 참조하세요.

<br>

=== "DNS"

    DNS 페이지에서는 라우터의 도메인 이름 시스템 설정을 사용자 지정하여 보안과 성능을 모두 강화할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Encrypted DNS: 암호화된 DNS를 구성하여 웹 탐색 데이터가 감시되거나 변조되지 않도록 보호하고 개인정보 보호와 보안을 보장합니다.
    * Manual DNS: 원하는 DNS 서버를 수동으로 설정하여 DNS 쿼리를 사용자 지정 방식으로 제어하고 이름 확인 시간을 단축할 수 있습니다.
    * DNS Proxy: DNS 프록시를 활성화하여 장치의 DNS 요청을 지정된 DNS 서버를 통해 전달하고 DNS 트래픽에 대한 제어를 강화합니다.

    이러한 설정으로 필요에 맞게 네트워크의 DNS 성능과 보안을 최적화할 수 있습니다.

    DNS 설정 방법은 [DNS](../../interface_guide/dns.md)를 참조하세요.

=== "네트워크 모드"

    Network Mode 페이지에서는 라우터가 다양한 모드로 작동하도록 구성하여 여러 네트워크 요구 사항에 유연하게 대응할 수 있습니다. 사용 가능한 모드는 다음과 같습니다.

    * Router: 표준 라우터로 작동하여 로컬 네트워크와 인터넷 사이의 트래픽을 관리하고 NAT, 방화벽, DHCP 등의 기능을 제공합니다.
    * Access Point: 액세스 포인트로 작동하여 트래픽을 라우팅하지 않고 무선 연결을 제공함으로써 기존 유선 네트워크를 확장합니다.
    * Extender: 범위 확장기로 작동하여 기존 무선 네트워크의 신호를 증폭하고 더 넓은 영역을 지원하며 음영 지역을 없앱니다.
    * WDS(Wireless Distribution System): Extender와 유사하며, 기본 라우터가 WDS 모드를 지원하는 경우 WDS를 선택하세요.

    네트워크 모드 설정 방법은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "IPv6"

    IPv6 페이지에서는 네트워크의 IPv6 설정을 구성하여 최신 인터넷 프로토콜을 지원할 수 있습니다. 이 페이지에서 IPv6를 활성화하고 네트워크 요구 사항에 맞게 네 가지 모드 중 하나를 선택할 수 있습니다.

    * Native: ISP에서 직접 IPv6 주소를 받아 간단하고 효율적인 네이티브 IPv6 연결을 사용합니다.
    * Passthrough: IPv6 트래픽이 라우터를 통과하여 네트워크의 장치에 도달하도록 허용합니다. 라우터가 직접 IPv6 라우팅을 처리하지 않고 연결을 브리지합니다.
    * NAT6: IPv6용 네트워크 주소 변환(NAT6)을 사용하여 내부 IPv6 주소와 외부 IPv6 주소 사이를 변환합니다. 이는 IPv4에서 NAT가 작동하는 방식과 유사합니다.
    * Static IPv6: 라우터의 고정 IPv6 주소를 수동으로 구성하여 일관된 연결과 간편한 네트워크 서비스 관리를 위한 고정 주소를 제공합니다.

    이러한 모드는 다양한 네트워크 환경에 맞는 유연한 IPv6 구성 옵션을 제공합니다.

    IPv6 설정 방법은 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

<br>

=== "MAC 주소"

    MAC Address 페이지에서는 라우터와 관련된 MAC 주소를 확인하고 관리할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Factory Default: 라우터의 Ethernet 및 Repeater 모드에 대한 기본 MAC 주소를 표시하여 원래 하드웨어 설정을 참조할 수 있게 합니다.
    * Clone: 특정 클라이언트 장치의 MAC 주소를 복제합니다. 네트워크 액세스가 특정 장치로 제한된 경우 특히 유용합니다.
    * Manual: 라우터의 사용자 지정 MAC 주소를 수동으로 지정합니다. 또한 Random 버튼을 사용하여 임의의 MAC 주소를 생성함으로써 유연성과 개인정보 보호를 강화할 수 있습니다.

    이러한 기능을 통해 라우터의 MAC 주소를 효과적으로 관리하여 다양한 네트워크 환경에서 호환성과 유연성을 확보할 수 있습니다.

    MAC 주소 관리 방법은 [MAC 주소](../../interface_guide/mac_address.md)를 참조하세요.

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 기본 라우터에 없을 수 있는 AdGuard Home, 암호화된 DNS, VPN 등의 기능을 추가하여 기능을 확장합니다. 자세한 내용은 [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) 문서를 참조하세요.

=== "IGMP 스누핑"

    IGMP Snooping 페이지에서는 네트워크 내 멀티캐스트 트래픽 관리를 최적화하는 설정을 구성할 수 있습니다. IGMP 스누핑은 IGMP 프로토콜 패킷을 수신하고 정보를 추출하여 계층 2 멀티캐스트 포워딩 테이블을 만들고 유지합니다. 이를 통해 멀티캐스트 그룹 데이터가 해당 그룹에 가입한 호스트에만 전달되며, 원치 않는 멀티캐스트 트래픽이 다른 호스트에 도달하는 것을 방지합니다.

    이러한 설정은 스트리밍 동영상이나 온라인 게임처럼 멀티캐스트 트래픽이 많은 환경에서 특히 네트워크 성능과 효율성을 최적화하는 데 도움이 됩니다.

    IGMP 스누핑 설정 방법은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM** 메뉴로 이동하세요.

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서 확인할 수 있는 항목은 다음과 같습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악할 수 있습니다.
    * Memory Usage: 라우터 메모리의 사용량을 확인하여 리소스를 관리하는 데 도움이 됩니다.
    * Flash Usage: 라우터의 플래시 저장 공간 사용량을 확인하여 펌웨어와 구성 데이터를 위한 공간이 충분한지 확인할 수 있습니다.
    * LED Control: 라우터의 LED 조명을 켜거나 꺼서 장치의 시각적 표시를 사용자 지정할 수 있습니다.
    * System Info: 펌웨어 버전, 가동 시간, 네트워크 상태 등 라우터 시스템의 상세 정보를 확인할 수 있습니다.

    이러한 기능은 필수적인 정보와 제어 기능을 제공하여 라우터의 작동을 효과적으로 관리하고 모니터링하는 데 도움이 됩니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md) 문서를 참조하세요.

=== "업그레이드"

    Upgrade 페이지에서는 라우터의 펌웨어를 최신 버전으로 업데이트하여 성능과 보안을 강화하고 새로운 기능을 사용할 수 있습니다. 이 페이지는 두 가지 업그레이드 옵션을 제공합니다.

    * Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 최신 버전을 사용할 수 있으면 설치할 수 있습니다.
    * Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트합니다. 업그레이드 버전과 시점을 직접 제어할 수 있습니다.

    이러한 옵션을 사용하면 최신 개선 사항과 수정 사항을 적용하여 라우터를 최신 상태로 유지할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 라우터의 LED 조명을 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄입니다.
    * Schedule Reboot: 지정된 간격으로 라우터를 자동 재부팅하도록 구성하여 최적의 성능과 안정성을 유지하는 데 도움이 됩니다.
    * 2.4GHz Wi-Fi Status Schedule: 2.4GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 더 효과적으로 관리합니다.

    이러한 예약 옵션을 사용하면 라우터의 작동을 더욱 세밀하게 제어하여 필요와 선호에 맞출 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md) 문서를 참조하세요.

<br>

=== "관리자 비밀번호"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경하여 권한이 있는 사용자만 라우터 설정에 액세스하고 수정할 수 있도록 합니다. 이 비밀번호는 무단 액세스와 구성 변경을 방지하여 네트워크의 보안과 무결성을 유지하는 데 중요합니다. 자세한 내용은 [관리자 비밀번호](../../interface_guide/admin_password.md) 문서를 참조하세요.

=== "시간대"

    Time Zone 페이지에서는 라우터의 시간대를 올바르게 설정하여 모든 예약 작업, 로그, 시스템 이벤트에 현지 시간에 맞는 정확한 타임스탬프가 기록되도록 합니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성이 올바르게 실행되도록 하는 데 중요합니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

=== "토글 버튼 설정"

    Toggle Button Settings 페이지에서는 라우터의 물리적 토글 버튼에 특정 기능을 할당하여 빠르게 액세스하고 제어할 수 있도록 구성할 수 있습니다. 이 기능은 자주 사용하는 작업과 설정에 편리한 바로가기를 제공하여 사용 편의성을 높이고 라우터 관리를 간소화합니다. 자세한 내용은 [토글 버튼 설정](../../interface_guide/toggle_button_settings.md) 문서를 참조하세요.

<br>

=== "로그"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 액세스하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 이 페이지에는 다음 항목이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널의 작동과 이벤트에 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터가 Nginx 웹 서버를 사용하는 경우, 웹 트래픽과 서버 작동을 상세히 기록한 해당 서버의 로그입니다.

    또한 이 페이지에는 수집된 모든 로그를 내보내 기술 지원팀의 분석에 활용할 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 초기화하며, 모든 사용자 지정 구성을 삭제합니다. 이 과정은 라우터를 현재 설치된 펌웨어 버전의 기본 설정으로 복원합니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md) 문서를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스의 옵션을 넘어 라우터의 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 상세 네트워크 구성, 방화벽 설정, 기타 고급 시스템 사용자 지정이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md) 문서를 참조하세요.
