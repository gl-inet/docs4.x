# HaLowLink 2 사용자 가이드 {#halowlink-2-user-guide}

## 제품 개요 {#product-overview}

HaLowLink 2는 가정, 농장, 창고, 별채 등에서 IoT 장치를 연결하도록 설계된 장거리 Wi-Fi HaLow 라우터입니다. IEEE 802.11ah 기반의 Wi-Fi HaLow는 sub-1 GHz 대역에서 작동하여 기존의 고주파 Wi-Fi보다 더 먼 거리까지 연결하고 벽과 기타 장애물을 더 잘 통과합니다. HaLowLink 2는 Wi-Fi HaLow, 2.4 GHz Wi-Fi 및 WAN/LAN 이더넷 연결을 함께 제공합니다. HaLow 지원 장치를 연결하거나 두 대를 페어링하여 원격 위치의 일반 Wi-Fi 및 유선 장치까지 네트워크를 확장하세요.

![HaLowLink 2 개요](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## HaLowLink 2 설정 방법 {#how-to-set-up-halowlink-2}

### 1. 안테나 설치 {#1-install-the-antenna}

1. HaLow 안테나를 라우터의 안테나 커넥터에 연결하세요.
2. 라우터를 스탠드에 장착하고 안테나를 수직으로 세우세요.
3. 5V/2A 전원 어댑터로 라우터의 전원을 켜고 시작될 때까지 기다리세요.

![안테나 설치](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. 장치 연결 {#2-connect-your-device}

아래 방법 중 하나를 사용하여 컴퓨터나 스마트폰 등의 장치를 설정하려는 HaLowLink 2에 연결하세요.

- **Ethernet:** 이더넷 케이블을 사용하여 장치를 라우터의 **LAN** 포트에 연결하세요.
- **Wi-Fi:** 장치에서 Settings -> WLAN으로 이동하고 사용 가능한 네트워크 목록에서 HaLowLink 2의 Wi-Fi 네트워크 이름(**SSID**)을 찾으세요. **Wi-Fi Key**를 입력하여 연결하세요. 기본 네트워크 이름과 비밀번호는 HaLowLink 2 하단 라벨에 인쇄되어 있습니다.

!!! Tip

    일반 스마트폰과 노트북은 2.4 GHz Wi-Fi 또는 LAN 포트를 통해 HaLowLink 2에 연결됩니다. Sub-1 GHz Wi-Fi HaLow 네트워크에 연결하려면 HaLow 지원 장치가 필요합니다.

### 3. 웹 관리 패널에 로그인 {#3-log-in-to-web-admin-panel}

연결된 장치에서 웹 브라우저를 열고 주소 표시줄에 [http://192.168.8.1](http://192.168.8.1)을 입력하세요. 화면의 지침에 따라 관리자 비밀번호와 Wi-Fi 네트워크를 설정하고 초기 설정을 완료하세요.

![웹 로그인 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(관리자 비밀번호 설정)</small>

![웹 로그인 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Wi-Fi 네트워크 설정)</small>

### 4. 라우터 인터넷 설정 {#4-router-internet-setup}

이더넷 또는 리피터 연결을 통해 HaLowLink 2 라우터를 인터넷에 연결하세요. 인터넷 장애 조치 또는 부하 분산을 위해 Multi-WAN 기능을 사용하려면 이더넷과 리피터 연결을 모두 설정하세요.

=== "Ethernet"

    1. 이더넷 케이블을 사용하여 HaLowLink 2의 **WAN** 포트를 모뎀이나 업스트림 라우터에 연결하세요.
    2. 연결이 활성화되면 HaLowLink 2의 상태 LED 표시등이 녹색으로 계속 켜집니다.
    3. HaLowLink 2 웹 관리 패널에 로그인하고 **INTERNET** -> **Ethernet** 섹션으로 이동하세요. 연결이 활성화되면 IP 주소와 게이트웨이 등의 이더넷 세부 정보가 표시됩니다.

=== "Repeater"

    1. HaLowLink 2 웹 관리 패널에 로그인하고 **INTERNET** -> **Repeater** 섹션으로 이동하세요.
    2. **Connect**를 클릭하여 주변 Wi-Fi 네트워크를 검색하세요.
    3. 사용 가능한 네트워크 목록에서 업스트림 라우터의 Wi-Fi를 선택하고 올바른 비밀번호를 입력하여 연결하세요.
    4. 연결이 활성화되면 HaLowLink 2의 상태 LED 표시등이 녹색으로 계속 켜지고, INTERNET 페이지에 IP 주소와 게이트웨이 등의 리피터 세부 정보가 표시됩니다.

### 5. HaLowLink 2에 연결 {#5-connect-to-halowlink-2}

**이더넷 케이블**, **2.4 GHz Wi-Fi** 또는 **HaLow Sub-1 GHz Wi-Fi**를 통해 카메라, 센서, 컴퓨터 등의 장치를 HaLowLink 2에 연결하세요.

연결된 장치가 네트워크에 액세스할 수 있는지 확인하세요. HaLow 연결이 약하거나 불안정하면 장치를 더 가까이 이동하고 큰 장애물과 금속 캐비닛에서 떨어뜨려 놓으세요.

*Wi-Fi HaLow의 연결 거리는 장애물, 간섭 및 설치 환경에 따라 최대 1 km(0.6마일)에 이를 수 있습니다.*

## 한 대로 연결 범위 확장 {#using-a-single-unit-to-extend-coverage}

기존 메인 라우터가 Sub-1 GHz Wi-Fi를 지원하지 않으면 멀리 있는 IoT 장치까지 연결 범위가 미치지 못할 수 있습니다. HaLowLink 2 라우터를 추가하면 최대 1 km(0.6마일)에 이르는 Sub-1 GHz(HaLow) 무선 연결로 범위를 확장하여 원격 카메라, 센서 및 기타 스마트 장치를 연결할 수 있습니다.

![네트워크 구성 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

위 그림과 같이 **HaLowLink 2** `192.168.20.0/24`는 이더넷 케이블 또는 Wi-Fi를 통해 업스트림 메인 라우터 **GL-BE9300 Flint 3** `192.168.8.0/24`에 연결됩니다(Wi-Fi를 사용하는 경우 리피터로 설정). 따라서 멀리 있는 카메라나 센서도 2.4 GHz 또는 Sub-1 GHz Wi-Fi를 통해 연결할 수 있습니다.

## 두 대로 더 먼 거리 연결 {#using-two-units-for-further-distance}

카메라, 센서 및 기타 IoT 장치가 메인 건물에서 너무 멀리 떨어져 있으면 HaLowLink 2 두 대를 설치할 수 있습니다. 메인 장치는 이더넷으로 인터넷에 연결되고, 원격 장치는 최대 1 km*의 장거리 Sub-1 GHz(HaLow) Wi-Fi를 통해 메인 장치에 연결되어 원격 위치에 2.4 GHz Wi-Fi를 제공합니다.

![네트워크 구성 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*Wi-Fi HaLow의 연결 거리는 장애물, 간섭 및 설치 환경에 따라 최대 1 km(0.6마일)에 이를 수 있습니다.*

!!! note "서브넷 충돌 확인"

    HaLowLink 2 두 대를 사용할 때는 업스트림 라우터(있는 경우), HaLowLink 2 메인 장치 및 HaLowLink 2 원격 장치가 각각 별도의 LAN 서브넷을 사용하는지 확인하세요. 장치에서 충돌을 보고하면 해당 장치의 **NETWORK** -> **Subnet**을 열고 **Main Network** 아래의 **Edit**를 클릭한 다음 **Router IP Address**를 사용하지 않는 서브넷으로 변경하세요.

    예를 들어 이 구성에서 다른 라우터가 `192.168.20.0/24` 서브넷을 사용하고 있지 않은 경우에만 기본 IP `192.168.8.1`을 `192.168.20.1`로 변경하세요. 변경 사항을 적용하고 장치를 다시 연결한 다음 새 주소로 로그인하세요. 이후 설정 단계에서도 이 주소를 사용하세요.

## 로컬 카메라 액세스 {#local-camera-access}

이 섹션에서는 메인 라우터의 LAN에 있는 NVR 또는 PC에서 HaLowLink 2 라우터에 연결된 카메라에 액세스하는 방법을 설명합니다. 아래 방법 중 하나를 선택하세요.

![네트워크 구성 3](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### 시작하기 전에 {#before-you-begin}

- 메인 라우터와 HaLowLink 2 라우터에 모두 로그인하세요.
- 메인 라우터가 HaLowLink 2에 할당한 WAN IP 주소를 기록하세요. 이후 설정에 필요할 수 있습니다.
- 카메라의 MAC 주소와 현재 IP 주소를 기록하세요.
- 카메라가 사용하는 포트를 확인하세요. 일반적으로 사용되는 포트는 아래 표와 같습니다.

    | 포트 | 프로토콜 | 용도 |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | RTSP 동영상 스트림 |
    | 80 / 8080 | TCP | HTTP / ONVIF 제어 |
    | 8000 | TCP | 제조업체 스트리밍(모델에 따라 다름) |
    | 3702 | UDP | ONVIF WS-Discovery(멀티캐스트 `239.255.255.250`) |

### 방법 1. Access Point 모드 {#method-1-access-point-mode}

이 구성에서 HaLowLink 2 라우터는 NAT와 DHCP 기능을 비활성화한 액세스 포인트로 작동하며, 메인 라우터가 NAT와 DHCP 서버 역할을 수행합니다. 메인 라우터와 HaLowLink 2에 연결된 모든 장치는 메인 라우터에서 주소를 할당받고 하나의 서브넷을 공유합니다.

**참고**: Access Point 모드로 전환하면 기존 LAN IP 주소로 HaLowLink 2 웹 관리 패널에 액세스할 수 없습니다. 대신 업스트림 라우터에 로그인하여 HaLowLink 2에 할당된 IP 주소를 찾은 다음 이 주소로 HaLowLink 2 웹 관리 패널에 액세스하세요. 업스트림 라우터에 액세스할 수 없으면 HaLowLink 2의 Reset 버튼을 **4초** 동안 길게 눌러 기본 Router 모드로 되돌리세요.

아래 단계에 따라 HaLowLink 2를 액세스 포인트로 설정하세요.

1. 이더넷 케이블을 사용하여 메인 라우터의 LAN 포트를 HaLowLink 2의 WAN 포트에 연결하세요. HaLow 라우터의 LAN 포트는 연결하지 마세요.

2. HaLowLink 2 웹 관리 패널에 로그인하고 **NETWORK** -> **Network Mode**로 이동하세요. **Access Point** 모드를 선택하고 **Apply**를 클릭하세요.

3. 메인 라우터에 로그인하고 원격 카메라의 DHCP 예약을 생성하세요. 라우터나 카메라가 다시 시작되어도 IP 주소가 변경되지 않도록 메인 서브넷의 고정 IP 주소(예: `192.168.8.100`)를 할당하세요.

4. 자동 검색 또는 IP 주소 수동 입력을 통해 카메라를 NVR에 추가하세요.

**참고:** 이 방법은 모든 장치가 동일한 브로드캐스트 도메인에 있으므로 ONVIF 및 mDNS 자동 검색을 유지합니다.

### 방법 2. 포트 포워딩을 사용하는 이중 NAT {#method-2-double-nat-with-port-forwarding}

브로드캐스트 트래픽 격리 등을 위해 HaLowLink 2의 별도 서브넷을 유지하려면 이 방법을 사용하세요.

HaLowLink 2와 메인 라우터가 모두 NAT와 DHCP 기능을 유지하므로 이 네트워크 구성에서는 이중 NAT가 발생합니다.

1. 이더넷 케이블을 사용하여 메인 라우터의 LAN 포트를 HaLowLink 2의 WAN 포트에 연결하세요. HaLow 라우터의 LAN 포트는 연결하지 마세요.

    메인 라우터와 HaLowLink 2를 Wi-Fi로 연결하려면 HaLowLink 2를 리피터로 설정하세요.

2. HaLowLink 2 웹 관리 패널에 로그인하고 **NETWORK** -> **Subnet**으로 이동하세요. **Main Network** 아래의 **Edit**를 클릭하고 **Address Reservation**을 찾으세요.

3. 카메라의 DHCP 예약을 생성하고 `192.168.20.100` 등의 고정 IP 주소를 할당하여 라우터나 카메라가 다시 시작되어도 IP 주소가 변경되지 않도록 하세요.

4. **SECURITY** -> **Port Forwarding**을 여세요. NVR에 필요한 각 포트의 포트 포워딩 규칙을 생성하세요.

    예를 들어 `HaLowLink 2's WAN IP:554`를 `Camera's IP:554`로 전달하세요. HTTP, ONVIF 및 제조업체 스트리밍 포트에도 같은 작업을 반복하세요. 카메라 포트를 인터넷에 전달하지 마세요.

5. NVR에서 전달된 주소(예: `rtsp://HaLowLink 2's WAN IP:554/...`)를 사용하여 카메라를 수동으로 추가하세요.

### 연결 확인 {#verify-connection}

방법 1을 사용하는 경우 메인 라우터에 연결된 NVR 또는 PC에서 `ping <camera-ip>`를 실행하세요.

방법 2를 사용하는 경우 메인 라우터에 연결된 NVR 또는 PC에서 전달된 RTSP 포트를 테스트하세요(예: `nc -vz <halowlink2-wan-ip> 554`). VLC에서 전달된 RTSP URL을 열어 스트림이 재생되는지 확인하세요.

## 인터넷 {#internet}

다음 섹션에서는 HaLowLink 2 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

웹 관리 패널 왼쪽에서 **INTERNET**으로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 또한 이더넷과 리피터의 두 가지 인터넷 연결을 설정할 수 있습니다. Setup Wizard를 사용하여 인터넷 액세스 설정 안내를 받을 수 있습니다. 자세한 내용은 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS**로 이동하세요.

Wireless 페이지에서는 Main network, HaLow network(Sub-1 GHz), Guest network 및 IoT network 등 다양한 Wi-Fi 네트워크를 설정할 수 있습니다. 지원되는 Wi-Fi 대역은 모델에 따라 다릅니다. 자세한 내용은 [무선](../../interface_guide/wireless.md)을 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS**로 이동하세요.

Clients 페이지에는 연결된 장치에 관한 정보가 표시됩니다. 각 클라이언트의 이름, IP 주소 및 MAC 주소, 다운로드 및 업로드 속도, 총 트래픽을 확인하고 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다. 자세한 내용은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES**로 이동하세요.

=== "GL.iNet Account"

    GL.iNet Account를 통해 장치와 클라우드 서비스를 연결하고 관리할 수 있습니다. GoodCloud와 glinet 앱을 모두 원활하게 이용하여 더욱 안전하고 개선된 환경을 사용할 수 있습니다. 이를 통해 언제 어디서나 네트워크를 더 편리하게 관리할 수 있습니다. 자세한 내용은 [GL.iNet 계정](../../interface_guide/glinet_account.md)을 참조하세요.

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"}는 GL.iNet 라우터에 원격으로 액세스하고 관리할 수 있는 간편한 방법을 제공합니다. 자세한 내용은 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

## VPN {#vpn}

웹 관리 패널 왼쪽에서 **VPN**으로 이동하세요.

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

    HaLowLink 2 및 기타 GL.iNet 라우터는 OpenVPN 프로토콜을 지원하며 OpenVPN 서버로 설정할 수 있습니다. 자세한 내용은 [OpenVPN 서버](../../interface_guide/openvpn_server.md)를 참조하세요.

=== "WireGuard Server"

    WireGuard®는 최신 암호화 기술을 사용하는 매우 단순하면서도 빠르고 현대적인 VPN입니다. IPSec보다 더 빠르고, 단순하고, 가볍고, 유용하면서 복잡한 설정 부담을 줄이는 것을 목표로 합니다.

    HaLowLink 2 및 기타 GL.iNet 라우터는 WireGuard 프로토콜을 지원하며 WireGuard 서버로 설정할 수 있습니다. 자세한 내용은 [WireGuard 서버](../../interface_guide/wireguard_server.md)를 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK**로 이동하세요.

=== "Multi-WAN"

    Multi-WAN을 사용하면 이더넷과 리피터 인터넷 연결을 설정할 수 있습니다. Failover 모드에서는 활성 연결에 장애가 발생하면 라우터가 사용 가능한 다른 연결로 자동 전환합니다. 자세한 내용은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "Subnet"

    Subnet 페이지에서는 Main Network, Guest Network, IoT Network 및 사용자 지정 VLAN 네트워크를 중앙에서 설정하고 관리할 수 있습니다. 여러 서브넷을 생성하고 관리하여 장치 또는 트래픽 유형을 격리할 수 있습니다. 자세한 내용은 [서브넷](../../interface_guide/subnet.md)을 참조하세요.

=== "Ethernet Port"

    Ethernet Port 페이지에는 라우터의 모든 인터페이스가 표시됩니다. 각 인터페이스의 연결 상태를 확인하고 이더넷 포트 역할(WAN 또는 LAN)을 관리하며 MAC 주소, 협상된 속도 및 현재 링크 상태 등의 포트 세부 정보를 확인할 수 있습니다. 또한 생성한 서브넷에 물리적 인터페이스를 할당할 수 있습니다. 자세한 내용은 [이더넷 포트](../../interface_guide/ethernet_port_v4.10.md)를 참조하세요.

=== "DNS"

    DNS 페이지에서는 사용자 지정 DNS 서버 설정, DNS 리바인딩 공격 방지 활성화, 모든 클라이언트의 DNS 설정 재정의 및 사용자 지정 DNS가 VPN DNS를 재정의하도록 허용하는 설정을 구성할 수 있습니다. 업스트림 장치에서 자동으로 받은 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 수동으로 지정할 수 있습니다. 자세한 내용은 [DNS](../../interface_guide/dns.md)를 참조하세요.

<br>

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜 버전입니다. 훨씬 넓은 주소 공간을 제공하여 사실상 무제한의 고유 IP 주소를 사용할 수 있으므로 증가하는 인터넷 연결 장치를 수용하는 데 중요합니다. 자세한 내용은 [IPV6](../../interface_guide/ipv6.md)를 참조하세요.

=== "IGMP Snooping"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 네트워크 최적화 기술입니다. 자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

=== "Network Mode"

    네트워크 모드는 장치가 네트워크에 연결하고 다른 장치와 통신하는 방식을 결정하는 설정입니다. 자세한 내용은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "Network Acceleration"

    네트워크 가속은 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높일 수 있습니다. 자세한 내용은 [네트워크 가속](../../interface_guide/network_acceleration.md)을 참조하세요.

## 트래픽 제어 {#flow-control}

웹 관리 패널 왼쪽에서 **FLOW CONTROL**로 이동하세요. 여기에서 Parental Control을 활성화할 수 있습니다.

자녀가 자주 사용하는 스마트폰이나 태블릿 등의 장치에 인터넷 차단 시간을 설정하고 부적절한 앱과 웹사이트를 차단하여 자녀의 수면의 질과 온라인 환경을 보호할 수 있습니다. 자세한 내용은 [자녀 보호 기능](../../interface_guide/parental_control_v4.9.md)을 참조하세요.

## 보안 {#security}

웹 관리 패널 왼쪽에서 **SECURITY**로 이동하세요.

=== "Port Forwarding"

    포트 포워딩을 사용하면 인터넷의 원격 서버와 장치가 사설 네트워크의 장치에 액세스할 수 있습니다. 자세한 내용은 [포트 포워딩](../../interface_guide/port_forwarding.md)을 참조하세요.

=== "Admin Access"

    Admin Access에서는 네트워크와 라우터를 무단 액세스로부터 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 포함됩니다.

    * Local Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스로의 액세스를 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서 라우터 인터페이스로의 액세스를 설정하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열리는 포트를 제어하여 잠재적인 취약점과 무단 액세스를 제한합니다.

    자세한 내용은 [관리자 액세스](../../interface_guide/admin_access.md) 문서를 참조하세요.

=== "NAT Mode"

    NAT Mode 페이지에서는 Full Cone NAT 및 SIP ALG 기능을 활성화하거나 비활성화할 수 있습니다. 자세한 내용은 [NAT 모드](../../interface_guide/nat_settings.md)를 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS**로 이동하세요.

=== "Plug-ins"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하여 사용자 지정과 기능 확장을 가능하게 하는 소프트웨어 구성 요소입니다. 자세한 내용은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "Dynamic DNS"

    동적 DNS(DDNS)는 도메인과 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 연결하므로 고정 IP 주소 없이도 네트워크에 원격으로 액세스할 수 있습니다. 자세한 내용은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM**으로 이동하세요.

=== "Overview"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 이 페이지에서는 다음 정보를 볼 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악할 수 있습니다.
    * Memory Usage: 라우터 메모리 사용량을 확인하여 리소스를 관리할 수 있습니다.
    * LED Control: 라우터 LED를 켜거나 꺼서 장치의 시각적 표시를 조정할 수 있습니다.
    * Flash Usage: 라우터의 플래시 저장 공간 사용량을 확인하여 펌웨어와 구성 데이터에 충분한 공간이 있는지 파악할 수 있습니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N 등 라우터 시스템의 세부 정보를 확인할 수 있습니다.
    * External Storage: USB 드라이브 또는 TF 카드 등 라우터에 연결된 외부 저장 장치의 상태를 확인할 수 있습니다.

    이러한 기능은 라우터 작동을 효과적으로 관리하고 모니터링하는 데 필요한 정보와 제어 기능을 제공합니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md)를 참조하세요.

=== "Admin Password"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 관리하여 권한이 있는 사용자만 설정을 변경하도록 할 수 있습니다. 자세한 내용은 [관리자 비밀번호](../../interface_guide/admin_password.md)를 참조하세요.

=== "Upgrade"

    Upgrade 페이지에서는 라우터 펌웨어를 최신 버전으로 업데이트하여 성능, 보안 및 새로운 기능을 개선할 수 있습니다. 다음 두 가지 업그레이드 옵션이 제공됩니다.

    * Firmware Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 최신 버전을 사용할 수 있으면 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터의 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하고 업그레이드 버전과 시기를 직접 제어할 수 있습니다.

    이러한 옵션을 통해 라우터에 최신 개선 사항과 수정 사항을 적용할 수 있습니다. 자세한 내용은 [업그레이드](../../interface_guide/upgrade.md)를 참조하세요.

=== "Scheduled Tasks"

    Scheduled Tasks 페이지에서는 미리 정의한 일정에 따라 라우터의 다양한 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 라우터 LED가 자동으로 켜지거나 꺼지는 일정을 설정하여 특정 시간대의 빛 공해를 줄일 수 있습니다.
    * Schedule Reboot: 지정된 간격으로 라우터를 자동 재부팅하여 최적의 성능과 안정성을 유지할 수 있습니다.
    * Wi-Fi Status Schedule: 2.4GHz Wi-Fi를 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 개선할 수 있습니다.

    이러한 예약 옵션을 통해 라우터 작동을 더 세밀하게 제어하고 필요와 선호에 맞게 사용할 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md)을 참조하세요.

<br>

=== "Time Zone"

    Time Zone 페이지에서는 라우터의 시간대를 올바르게 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 정확한 현지 시간이 기록되도록 할 수 있습니다. 정확한 기록과 시간 기반 설정의 올바른 실행을 위해 필요한 설정입니다. 자세한 내용은 [시간대](../../interface_guide/time_zone.md)를 참조하세요.

=== "Reset Firmware"

    Reset Firmware 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 되돌리고 모든 사용자 지정 설정을 삭제할 수 있습니다. 이 과정은 라우터를 현재 설치된 펌웨어 버전의 기본 설정으로 복원합니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 설정으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md)를 참조하세요.

=== "Log"

    Log 페이지에서는 라우터의 활동과 이벤트를 기록한 다양한 로그에 액세스하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 이 페이지에는 다음 항목이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널 작동에 관한 로그입니다.
    * Crash Log: 심각한 문제 진단에 유용한 시스템 충돌 기록입니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와의 상호 작용 로그입니다.
    * Nginx Log: 라우터에서 Nginx 웹 서버를 사용하는 경우 웹 트래픽과 서버 작동을 기록한 로그입니다.

    또한 Export Log 버튼을 사용하여 수집한 모든 로그를 내보내 기술 지원 분석에 활용할 수 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 유용합니다. 자세한 내용은 [로그](../../interface_guide/log.md)를 참조하세요.

=== "Advanced Settings"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 세부 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md)을 참조하세요.
