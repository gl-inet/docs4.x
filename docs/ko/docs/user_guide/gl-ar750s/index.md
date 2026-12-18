# Slate (GL-AR750S) 사용 가이드 {#slate-gl-ar750s-user-guide}

## 제품 개요 {#product-overview}

Slate (GL-AR750S)는 GL.iNet의 첫 번째 듀얼 밴드 기가비트 AC 여행용 라우터입니다. 기가비트 이더넷 포트 3개를 갖추어 여행 중 더 빠른 속도를 제공합니다. 또한 128MB Flash는 듀얼 플래시를 제공하여 저장 공간을 늘리고 작동 속도를 높입니다. MicroSD (TF) 슬롯을 통해 저장 공간을 최대 128GB까지 확장할 수 있습니다.

![gl-ar750s 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750s/hardware_info/ar750s_interface.jpg){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

패키지에 포함된 어댑터는 배송 국가에 따라 다릅니다.

패키지에는 다음 구성품이 포함되어 있습니다.

- 사용 설명서 1개
- Slate (GL-AR750S) 1개
- 이더넷 케이블 1개
- 감사 카드 1개
- 보증서 1개
- 전원 어댑터 1개 (선택한 플러그 유형)

![gl-ar750s 개봉](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750s/first_time_setup/ar750s_unboxing.jpg){class="glboxshadow"}

## 사양 {#specifications}

[GL-AR750S 사양](https://www.gl-inet.com/products/gl-ar750s/#specs){target="_blank"}

## 최초 설정 {#first-time-setup}

모든 GL.iNet 라우터의 설정 절차는 비슷합니다. [최초 설정 방법을 확인하세요](../../faq/first_time_setup.md).

## 인터넷 {#internet}

라우터의 웹 관리 패널에 로그인하고 왼쪽 메뉴에서 **INTERNET**으로 이동하세요.

이 페이지에서는 Ethernet, Repeater, Tethering, Cellular 등의 인터넷 연결 유형을 선택할 수 있습니다.

### 이더넷 {#ethernet}

이더넷 케이블로 라우터를 작동 중인 모뎀이나 네트워크 장치에 연결하여 인터넷에 접속하세요. 이 방식은 일반적으로 가장 빠르고 안정적인 인터넷 연결을 제공합니다.

[이더넷 케이블로 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_ethernet.md)

![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750s/internet/ar750s_ethernet.png){class="glboxshadow"}

### 리피터 {#repeater}

라우터를 리피터로 설정하여 기존 Wi-Fi 네트워크의 범위를 확장하세요. 리피터는 범위 내의 무선 신호를 수신하고 재전송하여 네트워크 범위를 확장합니다. 이 방식은 라우터 한 대로 전체 사용 영역을 포괄할 수 없을 때 유용합니다.

[기존 Wi-Fi를 통해 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_repeater.md)

![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750s/internet/ar750s_repeater.png){class="glboxshadow"}

### 테더링 {#tethering}

USB 케이블로 라우터의 USB 포트와 모바일 데이터가 활성화된 스마트폰을 연결하여 인터넷에 접속하세요. 이 방식은 라우터에 연결된 여러 장치가 스마트폰의 모바일 데이터를 사용하여 인터넷에 접속할 수 있게 합니다.

[USB 테더링으로 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_tethering.md)

![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750s/internet/ar750s_tethering.png){class="glboxshadow"}

### 셀룰러 {#cellular}

셀룰러 연결을 지원하는 USB 모뎀을 라우터의 USB 포트에 꽂아 라우터를 인터넷에 연결하세요. 이 방식은 USB 모뎀의 인터넷 연결을 연결된 모든 장치와 공유할 때 유용합니다.

[USB 모뎀으로 인터넷에 연결하는 방법을 확인하세요](../../interface_guide/internet_cellular.md)

![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar750s/internet/ar750s_cellular.png){class="glboxshadow"}

### Multi-WAN {#multi-wan}

Multi-WAN은 라우터에서 여러 인터넷 연결(예: 이더넷, 리피터)을 동시에 설정할 수 있는 네트워크 기능입니다. 우선순위가 가장 높은 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 장애 조치라고도 하며, 원활하고 중단 없는 인터넷 접속을 보장합니다.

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

GL.iNet 라우터에는 30+ VPN 서비스를 지원하는 OpenVPN과 WireGuard®가 사전 설치되어 있습니다. VPN 클라이언트를 활성화하면 VPN 정책 설정에 따라 VPN 앱을 실행할 수 없는 장치를 포함한 네트워크 내 장치의 트래픽을 라우터가 암호화할 수 있습니다. 또한 라우터는 VPN 서버로 작동하여 원격 위치에 있는 클라이언트 장치의 트래픽이 공용 인터넷에 접속하기 전에 VPN 터널을 통해 VPN 서버로 전달되도록 할 수 있습니다.

### VPN 대시보드 {#vpn-dashboard}

- [**VPN Dashboard**](../../interface_guide/vpn_dashboard_v4.7.md)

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

GL.iNet 라우터에는 장치 관리를 간소화하고, 사용자의 인터넷 사용 환경을 개선하고, 펌웨어 업데이트를 자동화하는 등 다양한 부가 기능이 포함되어 있습니다.

### 플러그인 {#plug-ins}

[**Plug-ins**](../../interface_guide/plugins.md) 튜토리얼을 참조하세요.

### 동적 DNS {#dynamic-dns}

[**Dynamic DNS**](../../interface_guide/ddns.md) 튜토리얼을 참조하세요.

### GoodCloud {#goodcloud}

[**GoodCloud**](../../interface_guide/cloud.md) 튜토리얼을 참조하세요.

### 네트워크 스토리지 {#network-storage}

[**Network Storage**](../../interface_guide/network_storage.md) 튜토리얼을 참조하세요.

### 자녀 보호 {#parental-control}

[**Parental Control**](../../interface_guide/parental_control.md) 튜토리얼을 참조하세요.

### ZeroTier {#zerotier}

[**ZeroTier**](../../interface_guide/zerotier.md) 튜토리얼을 참조하세요.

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

[**Network Mode**](../../interface_guide/network_mode.md) 튜토리얼을 참조하세요.

### IPv6 {#ipv6}

[**IPv6**](../../interface_guide/ipv6.md) 튜토리얼을 참조하세요.

### MAC 주소 {#mac-address}

Mac Address 페이지의 이전 이름은 Mac Clone이었으며, v4.2부터 Mac Address로 변경되었습니다.

[**MAC Address**](../../interface_guide/mac_address.md) 튜토리얼을 참조하세요.

### 드롭인 게이트웨이 {#drop-in-gateway}

[**Drop-in Gateway**](../../interface_guide/drop-in_gateway.md) 튜토리얼을 참조하세요.

### IGMP 스누핑 {#igmp-snooping}

[**IGMP Snooping**](../../interface_guide/igmp_snooping.md) 튜토리얼을 참조하세요.

---

## 시스템 {#system}

### 개요 {#overview}

[**System Overview**](../../interface_guide/system_overview.md) 튜토리얼을 참조하세요.

### 업그레이드 {#upgrade}

GL.iNet은 성능을 개선하고 버그 및 취약점을 수정하기 위해 라우터 펌웨어를 정기적으로 업데이트합니다.

[**Upgrade**](../../interface_guide/upgrade.md) 튜토리얼을 참조하세요.

### 예약 작업 {#scheduled-tasks}

[**Scheduled Tasks**](../../interface_guide/scheduled_tasks.md) 튜토리얼을 참조하세요.

### 관리자 비밀번호 {#admin-password}

이 기능은 v4.5부터 [**Security**](../../interface_guide/security.md)로 이동했습니다.

[**Admin Password**](../../interface_guide/admin_password.md) 튜토리얼을 참조하세요.

### 시간대 {#time-zone}

[**Time Zone**](../../interface_guide/time_zone.md) 튜토리얼을 참조하세요.

### 토글 버튼 설정 {#toggle-button-settings}

[**Toggle Button Settings**](../../interface_guide/toggle_button_settings.md) 튜토리얼을 참조하세요.

### 로그 {#log}

[**Log**](../../interface_guide/log.md) 튜토리얼을 참조하세요.

### 보안 {#security}

이 기능은 v4.5부터 사용할 수 있습니다.

[**Security**](../../interface_guide/security.md) 튜토리얼을 참조하세요.

### 펌웨어 초기화 {#reset-firmware}

[**Reset Firmware**](../../interface_guide/reset_firmware.md) 튜토리얼을 참조하세요.

### 고급 설정 {#advanced-settings}

[**Advanced Settings**](../../interface_guide/advanced_settings.md) 튜토리얼을 참조하세요.
