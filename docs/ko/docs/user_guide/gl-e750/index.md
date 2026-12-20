# Mudi V2 (GL-E750V2) 사용 가이드 {#mudi-v2-gl-e750v2-user-guide}

**참고:** Mudi V2 (GL-E750V2)와 Mudi (GL-E750)는 동일한 펌웨어를 사용합니다. Mudi (GL-E750)를 사용하는 경우 [펌웨어를 업그레이드](https://dl.gl-inet.com/?model=e750)하여 최신 기능을 사용하세요.

## 제품 개요 {#product-overview}

Mudi V2 (GL-E750V2)는 전 세계 통신사와 호환되는 휴대용 4G LTE 여행용 라우터입니다. OpenWrt와 GL.iNet의 SDK 4.0을 기반으로 완전한 오픈 소스로 실행되며, 사용자 지정 기능과 다양한 기능을 제공합니다. Mudi V2 (GL-E750V2)는 300Mbps(2.4GHz) 및 433Mbps(5GHz) Wi-Fi 속도와 최대 1TB MicroSD 카드를 지원합니다. 7000mAh 배터리가 내장되어 있습니다. 또한 모든 장치에서 원활한 연결을 유지하도록 Multi-WAN(장애 조치 및 부하 분산)을 지원합니다.

![gl-e750v2 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/hardware_info/e750_interface.jpg){class="glboxshadow"}

## 버튼 {#button}

- 전원 버튼을 **3초 동안 누르기**: 장치를 켭니다.
- 전원 버튼을 **3~5초 동안 누르기**: 대기 모드로 전환합니다.
- 전원 버튼을 **5초 넘게 누르기**: 장치를 끕니다.

    (3초 동안 누르면 OLED 화면에 먼저 “Standby Mode On”이 표시됩니다. "Standby Mode On" 아래에 "Shut Down"이 표시될 때까지 전원 버튼을 계속 누르세요. 3초 카운트다운 후 장치가 꺼집니다.)

## 대기 모드 {#standby-mode}

대기 모드에서는 전원을 절약하기 위해 Mudi V2 (GL-E750V2)가 Wi-Fi와 4G를 끕니다. 이 모드에서는 Mudi V2 (GL-E750V2)에 연결할 수 없습니다.

대기 모드를 켜거나 끄려면 전원 버튼을 3초 동안 누르세요. OLED 화면에 “Standby Mode On” 또는 “Standby Mode Off”가 표시됩니다.

## 패키지 구성품 {#package-contents}

![gl-e750v2 개봉](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/first_time_setup/e750v2_unboxing.jpg){class="glboxshadow"}

- Mudi V2 (GL-E750V2) 휴대용 4G LTE 라우터 1개
- 전원 어댑터 1개
- 변환 플러그 4개(US, EU, UK 및 AU 플러그)
- 사용 설명서 1개
- 보증서 1개
- 이더넷 케이블 1개
- USB-C 포트 리플리케이터 1개
- USB-C to USB-C 케이블 1개
- USB-A to USB-C 케이블 1개
- 파우치 1개
- 감사 카드 1개

---

## 최초 설정 {#first-time-setup}

이 동영상을 보거나 단계에 따라 Mudi V2를 설정하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/4FzEgmYyy7k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. SIM 카드 삽입 {#1-insert-a-sim-card}

Mudi V2 (GL-E750V2)에 SIM 카드와 선택 사항인 MicroSD 카드를 삽입하세요.

참고: SIM 카드를 사용하는 경우 전원을 켜기 전에 장치에 삽입해야 합니다.

1. Mudi V2 (GL-E750V2)의 뒷면을 향하게 하세요.
2. 덮개 가장자리 근처의 구멍에 손가락을 넣으세요.
3. 가장자리를 따라 미세요.
4. 덮개가 약 25도에서 30도 정도로 약간 올라가면 위로 당겨 여세요.
5. 모서리 근처 기호에 표시된 방향에 따라 카드 슬롯에 카드를 삽입하세요.
6. 덮개를 눌러 커버 플레이트를 닫으세요.

### 2. 전원 켜기 {#2-power-on}

전원 버튼을 눌러 장치를 켜세요.

![gl-e750v2 전원 켜기](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/internet/e750v2_power-on.png){class="glboxshadow"}

Mudi V2 (GL-E750V2)의 전원이 꺼져 있어도 전원 버튼을 눌러 배터리 상태를 확인할 수 있습니다. 전원 버튼을 누르면 OLED 화면에 배터리 상태가 표시됩니다.

![gl-e750v2 배터리](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/internet/e750v2_battery.png){class="glboxshadow"}

표준 5V/2A 전원 어댑터를 사용하세요. 그렇지 않으면 오작동이 발생할 수 있습니다.

![gl-e750v2 배터리](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/internet/e750v2_charge.png){class="glboxshadow"}

---

## 인터넷 {#internet}

라우터의 웹 관리 패널에 로그인하고 왼쪽 메뉴에서 **INTERNET**으로 이동하세요.

이 페이지에서는 이더넷, 리피터, 테더링, 셀룰러 등의 인터넷 연결 유형을 선택할 수 있습니다.

### 이더넷 {#ethernet}

이더넷 케이블로 라우터를 작동 중인 모뎀이나 네트워크 장치에 연결하여 인터넷에 접속하세요. 이 방식은 일반적으로 가장 빠르고 안정적인 인터넷 연결을 제공합니다.

[이더넷 케이블로 인터넷에 연결하는 방법을 알아보려면 클릭하세요](../../interface_guide/internet_ethernet.md)

![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/internet/e750v2_ethernet.png){class="glboxshadow"}

### 리피터 {#repeater}

라우터를 리피터로 설정하여 기존 Wi-Fi 네트워크의 범위를 확장하세요. 리피터는 범위 내의 무선 신호를 수신하고 재전송하여 커버리지를 확장합니다. 단일 라우터로 전체 사용 영역을 커버할 수 없을 때 유용합니다.

[기존 Wi-Fi를 통해 인터넷에 연결하는 방법을 알아보려면 클릭하세요](../../interface_guide/internet_repeater.md)

![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/internet/e750v2_repeater.png){class="glboxshadow"}

### 테더링 {#tethering}

USB 케이블로 라우터의 USB 포트를 모바일 데이터가 활성화된 스마트폰에 연결하여 인터넷에 접속하세요. 라우터에 연결된 여러 장치가 스마트폰의 모바일 데이터를 사용하여 인터넷에 접속할 수 있습니다.

[USB 테더링으로 인터넷에 연결하는 방법을 알아보려면 클릭하세요](../../interface_guide/internet_tethering.md)

![테더링 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/internet/e750v2_tethering.png){class="glboxshadow"}

### 셀룰러 {#cellular}

Mudi V2에서 뒷면 덮개를 분리하고 SIM 카드 슬롯에 SIM 카드를 삽입하여 인터넷에 연결하세요. 이 방식은 하나의 SIM 카드 인터넷 연결을 모든 연결된 장치와 공유할 때 유용합니다.

[셀룰러를 통해 인터넷에 연결하는 방법을 알아보려면 클릭하세요](../../interface_guide/internet_cellular.md)

![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-e750/internet/e750v2_cellular.png){class="glboxshadow"}

GL.iNet 라우터에서 물리형 eSIM 카드를 사용하려면 여기를 클릭하세요: [GL.iNet 라우터에서 물리형 eSIM 카드를 사용하는 방법](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md)

---

## 무선 {#wireless}

무선 설정에서는 기본 Wi-Fi와 게스트 Wi-Fi의 네트워크 보안을 관리할 수 있습니다. 사이드 메뉴에서 **WIRELESS**로 이동하여 액세스하세요.

[무선 구성에 대해 자세히 알아보려면 클릭하세요](../../interface_guide/wireless.md)

---

## 클라이언트 {#clients}

클라이언트는 라우터에 연결된 장치입니다. 클라이언트를 차단하거나 네트워크 속도를 제한할 수 있습니다. 라우터 관리 패널의 사이드 메뉴에서 **CLIENTS**를 클릭하여 액세스하세요.

[장치 클라이언트 관리에 대해 자세히 알아보려면 클릭하세요.](../../interface_guide/clients.md)

---

## VPN {#vpn}

GL.iNet 라우터에는 30개 이상의 VPN 서비스를 지원하는 OpenVPN 및 WireGuard®가 사전 설치되어 있습니다. VPN 클라이언트가 활성화되면 VPN 정책 설정에 따라 VPN 앱을 실행할 수 없는 장치를 포함하여 네트워크의 장치 트래픽을 라우터가 암호화할 수 있습니다. 또한 라우터는 VPN 서버로 작동하여 원격 위치의 클라이언트 장치 트래픽을 공용 인터넷에 액세스하기 전에 VPN 터널을 통해 VPN 서버로 전달할 수 있습니다.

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

GL.iNet 라우터에는 장치 관리를 간소화하고 사용자 인터넷 환경을 개선하며 펌웨어 업데이트를 자동화하는 다양한 추가 기능 등이 포함되어 있습니다.

### 플러그인 {#plug-ins}

[**플러그인**](../../interface_guide/plugins.md) 튜토리얼을 참조하세요.

### 동적 DNS {#dynamic-dns}

[**동적 DNS**](../../interface_guide/ddns.md) 튜토리얼을 참조하세요.

### GoodCloud {#goodcloud}

[**GoodCloud**](../../interface_guide/cloud.md) 튜토리얼을 참조하세요.

---

## 네트워크 {#network}

### 방화벽 {#firewall}

GL.iNet 라우터에는 안전한 연결과 사용자의 전반적인 관리를 위해 여러 방화벽 기능이 포함되어 있습니다. Port Forwarding, Open Ports, DMZ 등의 방화벽 규칙을 구성할 수 있습니다.

[GL.iNet 라우터의 방화벽에 대해 자세히 알아보려면 클릭하세요](../../interface_guide/firewall.md)

### Multi-WAN {#multi-wan}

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

### IGMP 스누핑 {#igmp-snooping}

[**IGMP 스누핑**](../../interface_guide/igmp_snooping.md) 튜토리얼을 참조하세요.

---

## 시스템 {#system}

### 개요 {#overview}

[**시스템 개요**](../../interface_guide/system_overview.md) 튜토리얼을 참조하세요.

### 업그레이드 {#upgrade}

GL.iNet은 성능을 개선하고 버그를 해결하며 취약점을 수정하기 위해 라우터 펌웨어를 정기적으로 업데이트합니다.

[**업그레이드**](../../interface_guide/upgrade.md) 튜토리얼을 참조하세요.

### OLED 화면 설정 {#oled-screen-settings}

이 페이지에서 Mudi V2 (GL-E750V2)의 OLED 화면에 표시되는 정보를 조정할 수 있습니다.

### 예약 작업 {#scheduled-tasks}

[**예약 작업**](../../interface_guide/scheduled_tasks.md) 튜토리얼을 참조하세요.

### 관리자 비밀번호 {#admin-password}

이 기능은 v4.5부터 [**보안**](../../interface_guide/security.md)로 이동했습니다.

[**관리자 비밀번호**](../../interface_guide/admin_password.md) 튜토리얼을 참조하세요.

### 시간대 {#time-zone}

[**시간대**](../../interface_guide/time_zone.md) 튜토리얼을 참조하세요.

### 토글 버튼 설정 {#toggle-button-settings}

[**토글 버튼 설정**](../../interface_guide/toggle_button_settings.md) 튜토리얼을 참조하세요.

### 로그 {#log}

[**로그**](../../interface_guide/log.md) 튜토리얼을 참조하세요.

### 펌웨어 초기화 {#reset-firmware}

[**펌웨어 초기화**](../../interface_guide/reset_firmware.md) 튜토리얼을 참조하세요.

### 고급 설정 {#advanced-settings}

[**고급 설정**](../../interface_guide/advanced_settings.md) 튜토리얼을 참조하세요.
