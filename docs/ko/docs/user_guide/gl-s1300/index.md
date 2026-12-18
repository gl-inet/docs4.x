# Convexa-S (GL-S1300) 사용 가이드 {#convexa-s-gl-s1300-user-guide}

## 제품 개요 {#product-overview}

Convexa-S (GL-S1300)는 빔포밍 Wi-Fi와 선택 사항인 Bluetooth를 지원하는 독특한 스마트 홈 게이트웨이로, 모든 IoT 장치를 연결합니다. 통합 Wi-Fi 속도 1267Mbps, 기가비트 포트 3개를 제공하며 MU-MIMO와 Wi-Fi SON을 지원하여 음영 지역을 제거합니다. 8GB 저장 공간과 OpenWrt를 통해 VPN, 네트워크 스토리지, 사용자 지정 솔루션을 사용할 수 있고 GoodCloud 원격 제어도 지원합니다.

![gl-s1300 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-s1300/hardware_info/s1300_interface.jpg){class="glboxshadow"}

## 사양 {#specifications}

[GL-S1300 사양](https://www.gl-inet.com/products/gl-s1300/#specs){target="_blank"}

---

## 최초 설정 {#first-time-setup}

모든 GL.iNet 라우터의 설정 절차는 비슷합니다. [최초 설정 방법을 확인하세요](../../faq/first_time_setup.md).

---

## 인터넷 {#internet}

라우터의 웹 관리 패널에 로그인하고 왼쪽 메뉴에서 **INTERNET**으로 이동하세요.

이 페이지에서는 Ethernet, Repeater, Tethering, Cellular 등의 인터넷 연결 유형을 선택할 수 있습니다.

### 이더넷 {#ethernet}

이더넷 케이블로 라우터를 작동 중인 모뎀이나 네트워크 장치에 연결하여 인터넷에 접속하세요. 이 방식은 일반적으로 가장 빠르고 안정적인 인터넷 연결을 제공합니다.

[이더넷 케이블로 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_ethernet.md)

### 리피터 {#repeater}

라우터를 리피터로 설정하여 기존 Wi-Fi 네트워크의 범위를 확장하세요. 리피터는 범위 내의 무선 신호를 수신하고 재전송하여 네트워크 범위를 확장합니다. 이 방식은 라우터 한 대로 전체 사용 영역을 포괄할 수 없을 때 유용합니다.

[기존 Wi-Fi를 통해 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_repeater.md)

### 테더링 {#tethering}

USB 케이블로 라우터의 USB 포트와 모바일 데이터가 활성화된 스마트폰을 연결하여 인터넷에 접속하세요. 이 방식은 라우터에 연결된 여러 장치가 스마트폰의 모바일 데이터를 사용하여 인터넷에 접속할 수 있게 합니다.

[USB 테더링으로 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_tethering.md)

### 셀룰러 {#cellular}

셀룰러 연결을 지원하는 USB 모뎀을 라우터의 USB 포트에 꽂아 라우터를 인터넷에 연결하세요. 이 방식은 USB 모뎀의 인터넷 연결을 연결된 모든 장치와 공유할 때 유용합니다.

[USB 모뎀으로 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_cellular.md)

### Multi-WAN {#multi-wan}

Multi-WAN은 라우터에서 여러 인터넷 연결(예: Ethernet, Repeater)을 동시에 설정할 수 있는 네트워크 기능입니다. 우선순위가 가장 높은 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 Failover라고도 하며, 원활하고 중단 없는 인터넷 접속을 보장합니다.

[Multi-WAN](../../interface_guide/multi-wan.md)으로 이동하여 각 인터넷 연결의 우선순위를 설정하세요.

또는 Multi-WAN 모드를 Failover에서 Load Balance로 전환할 수 있습니다. 이 모드에서는 여러 네트워크 인터페이스를 동시에 사용하여 라우터의 총 대역폭을 늘릴 수 있습니다.

---

## 무선 {#wireless}

무선 설정에서는 기본 Wi-Fi와 게스트 Wi-Fi의 네트워크 보안을 관리할 수 있습니다. 사이드 메뉴의 **WIRELESS**로 이동하여 설정할 수 있습니다.

[무선 설정에 대해 자세히 알아보세요](../../interface_guide/wireless.md)

---

## 클라이언트 {#clients}

클라이언트는 라우터에 연결된 장치입니다. 클라이언트를 차단하거나 네트워크 속도를 제한할 수 있습니다. 라우터 관리 패널의 사이드 메뉴에서 **CLIENTS**를 클릭하여 해당 화면에 접근할 수 있습니다.

[클라이언트 장치 관리에 대해 자세히 알아보세요.](../../interface_guide/clients.md)

---

## VPN {#vpn}

GL.iNet 라우터에는 30개 이상의 VPN 서비스를 지원하는 OpenVPN 및 WireGuard®가 사전 설치되어 있습니다. VPN 클라이언트를 활성화하면 VPN 앱을 실행할 수 없는 장치를 포함하여 네트워크의 장치에서 발생하는 트래픽을 VPN 정책 설정에 따라 라우터가 암호화할 수 있습니다. 또한 라우터를 VPN 서버로 사용할 수 있으며, 원격 위치의 클라이언트 장치에서 발생한 트래픽을 VPN 터널을 통해 VPN 서버로 전달한 후 공용 인터넷에 액세스할 수 있습니다.

### VPN 대시보드 {#vpn-dashboard}

- [**VPN 대시보드**](../../interface_guide/vpn_dashboard_v4.7.md)

### OpenVPN {#openvpn}

단계별 설정 방법은 다음 링크를 참조하세요.

- [**OpenVPN 클라이언트 설정**](../../interface_guide/openvpn_client.md)
- [**OpenVPN 서버 설정**](../../interface_guide/openvpn_server.md)

### WireGuard {#wireguard}

단계별 설정 방법은 다음 링크를 참조하세요.

- [**WireGuard 클라이언트 설정**](../../interface_guide/wireguard_client.md)
- [**WireGuard 서버 설정**](../../interface_guide/wireguard_server.md)

### Tor {#tor}

- [**Tor**](../../interface_guide/tor.md)

---

## 애플리케이션 {#applications}

GL.iNet 라우터에는 장치 관리를 간소화하고, 인터넷 사용 환경을 개선하며, 펌웨어 업데이트를 자동화하는 등 다양한 추가 기능이 포함되어 있습니다.

### 플러그인 {#plug-ins}

[**플러그인**](../../interface_guide/plugins.md) 튜토리얼을 참조하세요.

### 동적 DNS {#dynamic-dns}

[**동적 DNS**](../../interface_guide/ddns.md) 튜토리얼을 참조하세요.

### GoodCloud {#goodcloud}

[**GoodCloud**](../../interface_guide/cloud.md) 튜토리얼을 참조하세요.

### 네트워크 스토리지 {#network-storage}

[**네트워크 스토리지**](../../interface_guide/network_storage.md) 튜토리얼을 참조하세요.

### AdGuard Home {#adguard-home}

[**AdGuard Home**](../../interface_guide/adguardhome.md) 튜토리얼을 참조하세요.

---

## 네트워크 {#network}

### 방화벽 {#firewall}

GL.iNet 라우터에는 안전한 연결을 보장하고 사용자가 전반적으로 관리할 수 있도록 여러 방화벽 기능이 포함되어 있습니다. Port Forwarding, Open Ports, DMZ 등의 방화벽 규칙을 설정할 수 있습니다.

[GL.iNet 라우터의 방화벽에 대해 자세히 알아보세요](../../interface_guide/firewall.md)

### Multi-WAN {#multi-wan_1}

[**Multi-WAN**](../../interface_guide/multi-wan.md) 튜토리얼을 참조하세요.

### LAN {#lan}

[**LAN**](../../interface_guide/lan.md) 튜토리얼을 참조하세요.

### DNS {#dns}

[**DNS**](../../interface_guide/dns.md) 튜토리얼을 참조하세요.

### 네트워크 모드 {#network-mode}

[**네트워크 모드**](../../interface_guide/network_mode.md) 튜토리얼을 참조하세요.

### IPv6 {#ipv6}

[**IPv6**](../../interface_guide/ipv6.md) 튜토리얼을 참조하세요.

### MAC 주소 {#mac-address}

Mac Address 페이지는 이전에 Mac Clone이라고 불렸으며 v4.2부터 Mac Address로 변경되었습니다.

[**MAC 주소**](../../interface_guide/mac_address.md) 튜토리얼을 참조하세요.

### 드롭인 게이트웨이 {#drop-in-gateway}

[**드롭인 게이트웨이**](../../interface_guide/drop-in_gateway.md) 튜토리얼을 참조하세요.

### IGMP 스누핑 {#igmp-snooping}

[**IGMP 스누핑**](../../interface_guide/igmp_snooping.md) 튜토리얼을 참조하세요.

### 네트워크 가속 {#network-acceleration}

이전에는 [Hardware Acceleration](../../interface_guide/hardware_acceleration.md)이라고 불렸습니다.

[**네트워크 가속**](../../interface_guide/network_acceleration.md) 튜토리얼을 참조하세요.

---

## 시스템 {#system}

### 개요 {#overview}

[**시스템 개요**](../../interface_guide/system_overview.md) 튜토리얼을 참조하세요.

### 업그레이드 {#upgrade}

GL.iNet은 성능을 개선하고 버그와 취약점을 수정하기 위해 라우터 펌웨어를 정기적으로 업데이트합니다.

[**업그레이드**](../../interface_guide/upgrade.md) 튜토리얼을 참조하세요.

### 예약 작업 {#scheduled-tasks}

[**예약 작업**](../../interface_guide/scheduled_tasks.md) 튜토리얼을 참조하세요.

### 관리자 비밀번호 {#admin-password}

이 기능은 v4.5부터 [**보안**](../../interface_guide/security.md)로 이동했습니다.

[**관리자 비밀번호**](../../interface_guide/admin_password.md) 튜토리얼을 참조하세요.

### 시간대 {#time-zone}

[**시간대**](../../interface_guide/time_zone.md) 튜토리얼을 참조하세요.

### 로그 {#log}

[**로그**](../../interface_guide/log.md) 튜토리얼을 참조하세요.

### 보안 {#security}

이 기능은 v4.5부터 사용할 수 있습니다.

[**보안**](../../interface_guide/security.md) 튜토리얼을 참조하세요.

### 펌웨어 초기화 {#reset-firmware}

[**펌웨어 초기화**](../../interface_guide/reset_firmware.md) 튜토리얼을 참조하세요.

### 고급 설정 {#advanced-settings}

[**고급 설정**](../../interface_guide/advanced_settings.md) 튜토리얼을 참조하세요.
