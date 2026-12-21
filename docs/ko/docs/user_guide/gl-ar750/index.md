# Creta (GL-AR750) 사용 가이드 {#creta-gl-ar750-user-guide}

## 제품 개요 {#product-overview}

Creta (GL-AR750)는 듀얼 밴드 여행용 AC 라우터입니다. 동시 듀얼 밴드는 최대 733Mbps(2.4GHz: 300Mbps + 5GHz: 433Mbps)의 무선 전송 속도를 지원합니다. Creta는 공용 네트워크를 개인 Wi-Fi로 변환하여 안전하게 인터넷을 사용할 수 있도록 합니다. 외부 저장 장치는 최대 128GB MicroSD를 지원합니다. OpenWrt/LEDE와 OpenVPN이 사전 설치되어 있습니다. 따라서 Creta는 최신 암호화를 활용하는 빠르고 간편한 VPN을 제공하여 개인정보 보호를 중시하는 사용자에게 적합합니다.

![ar750 개요](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750/product_info/ar750_overview.png){class="glboxshadow"}

### 사양 {#specifications}

[GL-AR750 사양](https://www.gl-inet.com/products/gl-ar750/#specs){target="_blank"}

## Creta 설정 방법 {#how-to-set-up-creta}

Creta를 설정하려면 지원되는 네 가지 인터넷 연결 방법인 이더넷, 리피터, 테더링, 셀룰러 중 하나를 사용합니다. 설정 동영상을 보거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3dm0w5kjAlc?si=3YykOcaz_YK_vp28" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(이 동영상은 다른 GL.iNet 라우터를 사용하여 설정을 설명하지만 Creta 및 다른 라우터 모델에서도 단계는 동일합니다.)</small>

### 1. Creta 전원 켜기 {#1-power-on-creta}

Micro USB 전원 케이블을 라우터의 전원 포트에 연결하세요. 표준 5V/2A 전원 어댑터를 사용하는지 확인하세요.

!!! Note

    TF 카드는 핫 플러그를 지원하지 않습니다. TF 카드를 사용하려면 라우터 전원을 켜기 전에 삽입하세요.

### 2. 장치를 Creta에 연결하기 {#2-connect-your-device-to-creta}

Wi-Fi 또는 이더넷을 사용하여 컴퓨터나 모바일 장치를 라우터에 연결하세요.

=== "Wi-Fi"

    장치에서 사용 가능한 네트워크 목록에 있는 라우터의 Wi-Fi 네트워크 이름을 찾고 비밀번호를 입력하세요. (기본 네트워크 이름과 비밀번호는 라우터 라벨에서 확인할 수 있습니다.)

=== "이더넷"

    이더넷 케이블을 사용하여 장치를 라우터의 LAN 포트에 연결하세요.

### 3. Creta를 인터넷에 연결하기 {#3-connect-creta-to-the-internet}

**참고:** 다음 지침은 웹 관리 패널을 통해 라우터를 인터넷에 연결하는 경우를 기준으로 작성되었습니다. 웹 관리 패널 대신 GL.iNet 앱을 사용하려면 [앱을 다운로드](https://www.gl-inet.com/app/){target="_blank"}하고 화면의 지침을 따르세요.

#### 1. 라우터 웹 관리 패널에 로그인하기 {#1-log-in-to-the-router-web-admin-panel}

웹 브라우저의 주소 표시줄에 `192.168.8.1`을 입력하세요. 언어를 선택한 다음 **Next**를 클릭하세요. 관리자 비밀번호를 설정한 다음 **Apply**를 클릭하세요.

#### 2. 인터넷 연결 방법 설정하기 {#2-set-up-your-internet-connection-methods}

=== "이더넷"

    ![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750/internet_setup/ethernet.png){class="glboxshadow"}

    이더넷 케이블을 라우터의 WAN 포트와 모뎀 같은 업스트림 장치에 연결하세요. 인터넷에 성공적으로 연결되면 "Ethernet" 옆에 녹색 점이 표시됩니다.

    자세한 지침은 [이더넷 케이블로 인터넷에 연결하기](../../interface_guide/internet_ethernet.md)를 참조하세요.

=== "리피터"

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750/internet_setup/repeater.png){class="glboxshadow"}

    1. 웹 관리 패널의 기본 화면에서 "Repeater" 섹션을 찾은 다음 **Connect**를 클릭하세요.
    2. Wi-Fi 네트워크를 선택하세요.
    3. 네트워크 비밀번호를 입력한 다음 **Apply**를 클릭하세요.

    인터넷에 성공적으로 연결되면 Wi-Fi 네트워크 이름 옆에 녹색 점이 표시됩니다.

    자세한 지침은 [기존 Wi-Fi 네트워크를 통해 인터넷에 연결하기](../../interface_guide/internet_repeater.md)를 참조하세요.

=== "테더링"

    ![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750/internet_setup/tethering.png){class="glboxshadow"}

    1. USB 케이블로 스마트폰을 라우터에 연결하고 설정의 Personal hotspot에서 네트워크 공유를 활성화하세요.
    2. 웹 관리 패널의 기본 화면에서 "Tethering" 섹션을 찾은 다음 **Connect**를 클릭하세요.
    3. 인터넷에 성공적으로 연결되면 "Tethering" 옆에 녹색 점이 표시됩니다.

    자세한 지침은 [USB 테더링으로 인터넷에 연결하기](../../interface_guide/internet_tethering.md)를 참조하세요.

=== "셀룰러"

    ![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750/internet_setup/usb_modem.png){class="glboxshadow"}

    1. 셀룰러를 지원하는 USB 모뎀을 라우터의 USB 포트에 삽입하세요.
    2. 웹 관리 패널의 기본 화면에서 "Cellular" 섹션을 찾은 다음 **Connect**를 클릭하세요.
    3. 인터넷에 성공적으로 연결되면 "Cellular" 옆에 녹색 점이 표시됩니다.

    자세한 지침은 [USB 모뎀으로 인터넷에 연결하기](../../interface_guide/internet_cellular.md)를 참조하세요.

**참고:** Multi-WAN 기능을 사용하려면 둘 이상의 인터넷 연결 방법을 설정해야 합니다.

---

## VPN 설정 방법 {#how-to-set-up-a-vpn}

VPN(가상 사설망)은 장치와 VPN 서버 사이의 트래픽을 안전하게 암호화합니다. VPN 클라이언트는 개인정보 보호와 보안을 한층 강화하고, VPN 서버는 원격 네트워크에 액세스할 수 있도록 합니다. Creta 및 다른 GL.iNet 라우터는 OpenVPN과 WireGuard를 지원합니다.

=== "OpenVPN"

    Creta 및 다른 GL.iNet 라우터는 강력한 보안을 제공하는 OpenVPN 프로토콜을 지원합니다. OpenVPN을 설정하려면 다음 튜토리얼을 따르세요.

    * [OpenVPN 클라이언트 설정 방법](../../interface_guide/openvpn_client.md)
    * [OpenVPN 서버 설정 방법](../../interface_guide/openvpn_server.md)

=== "WireGuard"

    Creta 및 다른 GL.iNet 라우터는 빠르고 편리한 WireGuard 프로토콜을 지원합니다. WireGuard를 설정하려면 다음 튜토리얼을 따르세요.

    * [WireGuard 클라이언트 설정 방법](../../interface_guide/wireguard_client.md)
    * [WireGuard 서버 설정 방법](../../interface_guide/wireguard_server.md)

---

## 추가 애플리케이션 {#more-applications}

=== "플러그인"

    플러그인은 라우터의 기능을 확장하는 추가 기능입니다. 플러그인을 설정하려면 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    Dynamic DNS(DDNS)는 도메인에 연결된 IP 주소를 실시간으로 자동 감지하고 업데이트합니다. 도메인 이름을 라우터의 동적 공인 IP 주소에 매핑하므로 고정 IP 주소 없이 원격으로 네트워크에 액세스할 수 있습니다. Dynamic DNS를 설정하려면 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} 클라우드 관리 서비스는 GL.iNet 라우터에 원격으로 액세스하고 관리하는 간편한 방법을 제공합니다. GoodCloud를 설정하려면 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

---

## 네트워크 설정 {#network-settings}

=== "방화벽"

    Firewall 페이지는 네트워크의 필수 보안 기능을 제공합니다. Port Forwarding, Open Ports, DMZ 등의 기능이 포함되어 있습니다. 이러한 도구를 사용하여 네트워크 트래픽 흐름을 관리하고 사용자 지정하며 보안을 강화할 수 있습니다.

    * Port Forwarding: 인터넷의 특정 트래픽을 네트워크 내부의 지정된 장치로 전달하여 게임 서버나 웹 서버 같은 서비스에 액세스할 수 있도록 합니다.
    * Open Ports: 라우터에서 열려 있는 포트를 모니터링하고 제어하여 무단 액세스 및 잠재적인 보안 위협을 방지하는 데 도움을 줍니다.
    * DMZ (Demilitarized Zone): 모든 인바운드 트래픽을 한 장치로 전달하여 해당 장치를 인터넷에 노출합니다.

    자세한 설정 방법과 추가 정보는 [방화벽](../../interface_guide/firewall.md)을 참조하세요.

=== "Multi-WAN"

    Multi-WAN은 여러 인터넷 연결(예: 셀룰러, 리피터, 이더넷)을 동시에 설정할 수 있는 네트워크 기능입니다. 현재 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 통해 원활하고 중단 없는 인터넷 액세스를 유지합니다.

    Multi-WAN을 설정하려면 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN 페이지에서는 라우터의 로컬 영역 네트워크 설정을 관리하고 구성할 수 있습니다. 이 페이지에서 사용할 수 있는 주요 기능은 다음과 같습니다.

    * Router IP Address: 네트워크 구성에 맞게 라우터의 IP 주소를 변경합니다.
    * Netmask: 네트워크의 크기와 IP 주소 범위를 결정하는 서브넷 마스크를 설정합니다.
    * DHCP: 네트워크의 장치에 IP 주소를 자동으로 할당하는 Dynamic Host Configuration Protocol을 활성화하거나 구성합니다.
    * Address Reservation: 특정 장치에 특정 IP 주소를 예약하여 DHCP 서버에서 항상 같은 IP 주소를 받도록 합니다.

    자세한 설정 방법과 추가 정보는 [LAN](../../interface_guide/lan.md)을 참조하세요.

---

=== "DNS"

    DNS 페이지에서는 라우터의 Domain Name System 설정을 사용자 지정하여 보안과 성능을 향상할 수 있습니다. 주요 기능은 다음과 같습니다.

    * Encrypted DNS: 모니터링되거나 변조되지 않도록 브라우징 데이터를 보호하는 암호화된 DNS를 구성합니다.
    * Manual DNS: 원하는 DNS 서버를 수동으로 설정하여 DNS 쿼리를 사용자 지정하고 더 빠른 확인 시간을 얻을 수 있습니다.
    * DNS Proxy: DNS 프록시를 활성화하여 장치의 DNS 요청을 지정된 DNS 서버를 통해 라우팅하고 DNS 트래픽을 추가로 제어합니다.

    이러한 설정을 사용하면 필요에 따라 네트워크의 DNS 성능과 보안을 최적화할 수 있습니다.

    자세한 설정 방법과 추가 정보는 [DNS](../../interface_guide/dns.md)를 참조하세요.

=== "네트워크 모드"

    Network Mode 페이지에서는 라우터를 다양한 모드로 작동하도록 구성할 수 있습니다. 사용 가능한 모드는 다음과 같습니다.

    * Router: 표준 라우터로 작동하여 로컬 네트워크와 인터넷 사이의 트래픽을 관리하고 NAT, 방화벽, DHCP 등의 기능을 제공합니다.
    * Access Point: 액세스 포인트로 작동하여 트래픽을 라우팅하지 않고 무선 연결을 제공함으로써 기존 유선 네트워크를 확장합니다.
    * Extender: 범위 확장기로 작동하여 기존 무선 네트워크의 신호를 증폭하고 더 넓은 영역을 커버하여 음영 지역을 없앱니다.
    * WDS (Wireless Distribution System): Extender와 유사합니다. 기본 라우터가 WDS 모드를 지원하면 WDS를 선택하세요.

    자세한 설정 방법과 추가 정보는 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "IPv6"

    IPv6 페이지에서는 최신 인터넷 프로토콜을 지원하도록 네트워크의 IPv6 설정을 구성할 수 있습니다. IPv6를 활성화하고 네트워크 요구 사항에 맞는 네 가지 모드 중 하나를 선택할 수 있습니다.

    * Native: ISP에서 IPv6 주소를 직접 가져와 간단하고 효율적인 네이티브 IPv6 연결을 제공합니다.
    * Passthrough: IPv6 트래픽이 라우터를 통과하여 네트워크의 장치로 전달되도록 하며, 라우터 자체는 IPv6 라우팅을 처리하지 않습니다.
    * NAT6: IPv6에 Network Address Translation(NAT6)을 사용하여 IPv4에서 NAT가 작동하는 방식과 유사하게 내부 및 외부 IPv6 주소를 변환합니다.
    * Static IPv6: 라우터에 고정 IPv6 주소를 수동으로 구성하여 일관된 연결과 네트워크 서비스의 간편한 관리를 제공합니다.

    이러한 모드는 다양한 네트워크 환경에 맞는 유연한 IPv6 구성 옵션을 제공합니다.

    자세한 설정 방법과 추가 정보는 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

---

=== "MAC 주소"

    MAC Address 페이지에서는 라우터와 연결된 Media Access Control(MAC) 주소를 확인하고 관리할 수 있습니다. 주요 기능은 다음과 같습니다.

    * Factory Default: 라우터의 Ethernet 및 Repeater 모드에 대한 기본 MAC 주소를 표시하여 원래 하드웨어 설정을 확인할 수 있습니다.
    * Clone: 특정 클라이언트 장치의 MAC 주소를 복제합니다. 네트워크 액세스가 특정 장치로 제한된 경우에 유용합니다.
    * Manual: 라우터에 사용자 지정 MAC 주소를 수동으로 지정합니다. 또한 Random 버튼을 사용하여 임의의 MAC 주소를 생성할 수 있어 유연성과 개인정보 보호를 강화합니다.

    이러한 기능을 사용하면 다양한 네트워크 환경에서 라우터의 MAC 주소를 효과적으로 관리할 수 있습니다.

    자세한 설정 방법과 추가 정보는 [MAC 주소](../../interface_guide/mac_address.md)를 참조하세요.

=== "드롭인 게이트웨이"

    Drop-in Gateway는 AdGuard Home, 암호화된 DNS, VPN 등 기본 라우터에 없을 수 있는 기능을 추가하여 기본 라우터의 기능을 확장합니다. Drop-in Gateway를 설정하려면 [드롭인 게이트웨이 설정 방법](../../tutorials/how_to_set_up_drop_in_gateway.md)을 참조하세요.

=== "IGMP 스누핑"

    IGMP Snooping 페이지에서는 네트워크의 멀티캐스트 트래픽 관리를 최적화하는 설정을 구성할 수 있습니다. IGMP Snooping은 IGMP 프로토콜 패킷을 수신하고 정보를 추출하여 Layer 2 멀티캐스트 전달 테이블을 설정하고 유지합니다. 이를 통해 멀티캐스트 그룹에 가입한 호스트에만 멀티캐스트 그룹 데이터가 전달되므로 원치 않는 멀티캐스트 트래픽이 다른 호스트에 도달하는 것을 방지합니다.

    이러한 설정은 스트리밍 비디오나 온라인 게임처럼 멀티캐스트 트래픽이 많은 환경에서 네트워크 성능과 효율성을 최적화하는 데 도움을 줍니다.

    자세한 설정 방법과 추가 정보는 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

## 시스템 설정 {#system-settings}

=== "개요"

    Overview 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 확인할 수 있습니다. 다음 정보를 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악합니다.
    * Memory Usage: 사용 중인 라우터 메모리의 양을 확인하여 리소스를 관리합니다.
    * Flash Usage: 라우터 플래시 저장소의 사용량을 확인하여 펌웨어와 구성 데이터를 저장할 공간이 충분한지 확인합니다.
    * LED Control: 라우터의 LED를 켜거나 꺼서 장치의 시각적 표시기를 사용자 지정합니다.
    * System Info: 펌웨어 버전, 가동 시간, 네트워크 상태 등 라우터 시스템의 자세한 정보를 확인합니다.

    이러한 기능은 라우터 작동을 효과적으로 관리하고 모니터링하는 데 필요한 정보와 제어 기능을 제공합니다.

    자세한 설정 방법과 추가 정보는 [개요](../../interface_guide/system_overview.md)를 참조하세요.

=== "업그레이드"

    Upgrade 페이지는 라우터의 펌웨어를 최신 버전으로 업데이트하여 성능, 보안 및 새로운 기능을 향상하는 데 사용됩니다. 업그레이드 방법은 다음 두 가지입니다.

    * Online Upgrade: 제조업체 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 사용할 수 있으면 최신 버전을 설치할 수 있습니다.
    * Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하므로 업그레이드 버전과 시기를 직접 제어할 수 있습니다.

    이러한 옵션을 사용하면 최신 개선 사항과 수정 사항으로 라우터를 최신 상태로 유지할 수 있습니다.

    자세한 설정 방법과 추가 정보는 [업그레이드](../../interface_guide/upgrade.md)를 참조하세요.

=== "예약 작업"

    Scheduled Tasks 페이지에서는 미리 정의된 일정에 따라 다양한 라우터 기능을 자동화할 수 있습니다. 주요 기능은 다음과 같습니다.

    * LED Display Schedule: 특정 시간에 라우터의 LED를 자동으로 켜거나 끄도록 일정을 설정하여 빛 공해를 줄입니다.
    * Schedule Reboot: 지정된 간격으로 라우터가 자동으로 재부팅되도록 구성하여 성능과 안정성을 유지하는 데 도움을 줍니다.
    * 5GHz Wi-Fi Status Schedule: 특정 시간에 5GHz Wi-Fi 대역을 활성화하거나 비활성화하도록 일정을 만들어 네트워크 사용과 에너지 효율을 최적화합니다.
    * 2.4GHz Wi-Fi Status Schedule: 2.4GHz Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성과 전력 소비를 관리합니다.

    이러한 일정 옵션을 사용하면 라우터 작동을 더욱 세밀하게 제어하여 필요와 선호 사항에 맞출 수 있습니다.

    자세한 설정 방법과 추가 정보는 [예약 작업](../../interface_guide/scheduled_tasks.md)을 참조하세요.

---

=== "관리자 비밀번호"

    Admin Password 페이지에서는 라우터 관리 인터페이스의 비밀번호를 설정하거나 변경하여 인증된 사용자만 라우터 설정에 액세스하고 수정할 수 있도록 합니다. 이 비밀번호는 무단 액세스와 구성 변경으로부터 네트워크의 보안과 무결성을 유지하는 데 중요합니다.

    자세한 설정 방법과 추가 정보는 [관리자 비밀번호](../../interface_guide/admin_password.md)를 참조하세요.

=== "시간대"

    Time Zone 페이지에서는 라우터의 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간에 따른 정확한 타임스탬프가 기록되도록 합니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성을 올바르게 실행하는 데 중요합니다.

    자세한 설정 방법과 추가 정보는 [시간대](../../interface_guide/time_zone.md)를 참조하세요.

=== "토글 버튼 설정"

    Toggle Button Settings 페이지에서는 라우터의 물리적 토글 버튼을 구성하여 빠른 액세스와 제어를 위해 특정 기능을 버튼에 할당할 수 있습니다. 이 기능은 일반 작업과 설정에 편리한 바로 가기를 제공합니다.

    자세한 설정 방법과 추가 정보는 [토글 버튼 설정](../../interface_guide/toggle_button_settings.md)을 참조하세요.

---

=== "로그"

    Log 페이지에서는 라우터 활동과 이벤트를 기록하는 다양한 로그에 액세스할 수 있어 문제 해결과 성능 모니터링에 도움을 줍니다. 이 페이지에는 다음 로그가 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 자세한 로그입니다.
    * Kernel Log: 커널 작업 및 이벤트와 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류를 기록하여 중요한 문제를 진단하는 데 도움을 줍니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동 로그입니다.
    * Nginx Log: 라우터에서 사용하는 경우 Nginx 웹 서버의 웹 트래픽 및 서버 작업 로그입니다.

    또한 Export Log 버튼을 사용하여 기술 지원 분석을 위해 수집된 모든 로그를 내보낼 수 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 유용합니다.

    자세한 설정 방법과 추가 정보는 [로그](../../interface_guide/log.md)를 참조하세요.

=== "펌웨어 초기화"

    Reset Firmware 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 재설정하여 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정에서 현재 설치된 펌웨어 버전의 기본 설정으로 라우터가 복원됩니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용할 수 있습니다.

    자세한 설정 방법과 추가 정보는 [펌웨어 초기화](../../interface_guide/reset_firmware.md)를 참조하세요.

=== "고급 설정"

    Advanced Settings 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 액세스할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터의 설정과 기능을 세밀하게 조정할 수 있으며, 여기에는 상세한 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정이 포함됩니다.

    자세한 설정 방법과 추가 정보는 [고급 설정](../../interface_guide/advanced_settings.md)을 참조하세요.
