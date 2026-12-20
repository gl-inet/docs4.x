# Collie (GL-X300B) 사용자 가이드 {#collie-gl-x300b-user-guide}

## 제품 개요 {#product-overview}

Collie (GL-X300B)는 고온 환경과 잠재적인 물리적 위험이 있는 상황에서 작동하도록 설계된 산업용 셀룰러 게이트웨이입니다. Collie에는 실내 고정 시설에서 작동하도록 설계된 버전(GL-X300B-RS485 / GL-X300B-BLE)과 운송 차량에서 작동하도록 설계된 버전(GL-X300B-GPS)이 있습니다. Collie는 전기적 노이즈가 큰 환경에서 전기 장치 간 기계 대 기계 통신에 적합합니다.

![gl-x300b 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/hardware_info/gl-x300b_interface.jpg){class="glboxshadow"}

**GL-X300B-RS485, GL-X300B-BLE, GL-X300B-GPS의 차이점은 무엇인가요?**

![gl-x300b 시리즈](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/hardware_info/x300b_series.png){class="glboxshadow"}

![gl-x300b 모델 비교](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/hardware_info/model_comparison.png){class="glboxshadow"}

- **GL-X300B-RS485**에는 RS485 인터페이스가 있는 RS485 칩이 포함되어 있습니다. 이 모듈은 산업 자동화 및 IoT 현장에서 다양한 장치의 양방향 데이터 전송을 지원하여 데이터 수집, 제어 및 모니터링 기능을 구현합니다.

- **GL-X300B-BLE**에는 2.4GHz Wi-Fi, 4G LTE 및 BLE 통신을 위한 외부 무지향성 안테나 3개가 장착되어 있습니다. 모든 방향에서 신호를 수신하므로 산업 환경에서 설치 위치를 유연하게 선택할 수 있습니다.

- **GL-X300B-GPS**에는 2.4GHz Wi-Fi 안테나 2개, 4G LTE 안테나 2개, GPS 안테나 1개를 포함한 외부 안테나 5개가 장착되어 있습니다. 연장 가능한 유선 안테나는 차량 내부 여러 위치에 배치할 수 있어 네트워크 밀도가 높은 도시를 이동할 때 수신 음영 지역을 최소화합니다.

!!! Note

    BLE 및 GPS 버전은 최소 주문 수량으로 제공됩니다.

    장치 버전에 맞는 안테나 커넥터를 선택하세요. 호환되지 않는 커넥터를 사용하면 안테나 오작동 또는 비정상적인 신호 성능이 발생할 수 있습니다. 각 버전의 안테나 인터페이스는 다음과 같습니다.

    - X300B‑GPS: SMB male 커넥터 5개  
    - X300B‑RS485: RP‑SMA female 커넥터 2개, SMA female 커넥터 1개   
    - X300B‑BLE: RP‑SMA female 커넥터 3개
   
    안테나는 결합되는 타입의 커넥터를 사용해야 합니다. 장치 포트가 male이면 female 커넥터 안테나를 사용하고, 장치 포트가 female이면 male 커넥터 안테나를 사용하세요.

## 패키지 구성 {#package-contents}

- 사용자 설명서 1개
- Collie (GL-X300B-RS485) 1개 (2년 보증)
- 이더넷 케이블 1개
- 외부 4G 안테나 1개
- 외부 Wi-Fi 안테나 2개
- 터미널 블록(녹색) 1개
- 벽면 장착 키트 1개
- DIN 레일 키트 1개
- 전원 어댑터 1개
- 변환 플러그 4개(US, UK, EU 및 AU 플러그) (3개월 보증)

![gl-x300b 패키지 구성](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/hardware_info/x300b-rs485_package.jpg){class="glboxshadow"}

## 사양 {#specifications}

[GL-X300B 사양](https://www.gl-inet.com/products/gl-x300b/#specs){target="_blank"}

## 안테나 설치 {#antenna-installation}

!!! note "GL-X300B-RS485"

    **Collie (GL-X300B-RS485)**에는 다음 안테나가 포함되어 있습니다.

    * 외부 4G 안테나 1개
    * 외부 Wi-Fi 안테나(2.4GHz) 2개

    다음 단계에 따라 안테나를 설치하세요.

    1. 안테나를 연결하세요(순서는 관계없음).

        - 동일한 Wi-Fi 안테나 2개를 **2.4G** 포트에 연결하세요.
        - 4G 안테나 1개를 **4G** 포트에 연결하세요.

        ![x300b rs485 안테나](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/antenna_installation/x300b-rs485-back.png){class="gl-80-desktop glboxshadow"}

    2. 최적의 성능을 위해 안테나를 위쪽으로 세우세요.

!!! note "GL-X300B-BLE"

    **Collie (GL-X300B-BLE)**에는 다음 안테나가 포함되어 있습니다.

    * 외부 4G 안테나 1개
    * 외부 Wi-Fi 안테나(2.4GHz) 1개
    * 외부 BLE 안테나 1개

    다음 단계에 따라 안테나를 설치하세요.

    1. 안테나를 연결하세요(순서는 관계없음).

        - Wi-Fi 안테나 1개를 **2.4G** 포트에 연결하세요.
        - 4G 안테나 1개를 **4G** 포트에 연결하세요.
        - BLE 안테나 1개를 **BLE** 포트에 연결하세요.

        ![x300b ble 안테나](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/antenna_installation/x300b-ble-back.png){class="gl-80-desktop glboxshadow"}

    2. 최적의 성능을 위해 안테나를 위쪽으로 세우세요.

!!! note "GL-X300B-GPS"

    **Collie (GL-X300B-GPS)**에는 다음 안테나가 포함되어 있습니다.

    * 외부 4G 안테나 2개
    * 외부 Wi-Fi 안테나(2.4GHz) 2개
    * 외부 GPS 안테나 1개

    다음 단계에 따라 안테나를 설치하세요.

    1. 안테나를 연결하세요(순서는 관계없음).

        - 동일한 Wi-Fi 안테나 2개를 **2.4G** 포트에 연결하세요.
        - 동일한 4G 안테나 2개를 **4G** 포트에 연결하세요.
        - GPS 안테나 1개를 **GPS** 포트에 연결하세요.

        ![x300b gps 안테나 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/antenna_installation/x300b-gps-back.png){class="gl-80-desktop glboxshadow"}

    2. 최적의 성능을 위해 안테나를 올바르게 배치하고 서로 엉키지 않도록 하세요.

        ![x300b gps 안테나 배치](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/antenna_installation/x300b-gps.jpg){class="glboxshadow"}

## 최초 설정 {#first-time-setup}

모든 GL.iNet 라우터의 설정 과정은 비슷합니다. [최초 설정 방법을 알아보려면 여기를 클릭하세요](../../faq/first_time_setup.md).

## 인터넷 {#internet}

라우터의 웹 관리 패널에 로그인한 다음 왼쪽 메뉴에서 **INTERNET**으로 이동하세요.

이 페이지에서는 모델에 따라 이더넷, 리피터, 테더링 및 셀룰러와 같은 인터넷 연결 유형을 선택할 수 있습니다.

Collie (GL-X300B)는 이더넷, 리피터 및 셀룰러의 세 가지 연결 유형을 지원합니다.

### 이더넷 {#ethernet}

인터넷에 액세스하려면 이더넷 케이블을 사용하여 라우터를 활성 모뎀 또는 활성 네트워크 장치에 연결하세요. 이 방법은 일반적으로 가장 빠르고 안정적인 인터넷 연결을 제공합니다.

[이더넷 케이블을 통해 인터넷에 연결하는 방법을 알아보려면 여기를 클릭하세요](../../interface_guide/internet_ethernet.md)

![이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/internet/x300b_ethernet.png){class="glboxshadow"}

### 리피터 {#repeater}

기존 Wi-Fi 네트워크의 Wi-Fi 범위를 확장하려면 라우터를 리피터로 설정하세요. 리피터는 범위 내에서 무선 신호를 수신하고 재전송하여 커버리지를 확장합니다. 단일 라우터로 전체 사용 영역을 커버할 수 없을 때 유용합니다.

[기존 Wi-Fi를 통해 인터넷에 연결하는 방법을 알아보려면 여기를 클릭하세요](../../interface_guide/internet_repeater.md)

![리피터 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/internet/x300b_repeater.png){class="glboxshadow"}

### 셀룰러 {#cellular}
 
라우터의 SIM 카드 슬롯에 SIM 카드를 삽입하여 인터넷에 연결하세요. 이 방법을 사용하면 하나의 SIM 카드에서 연결된 모든 장치로 인터넷 액세스를 공유할 수 있습니다.

[셀룰러를 통해 인터넷에 연결하는 방법을 알아보려면 여기를 클릭하세요](../../interface_guide/internet_cellular.md)

![셀룰러 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x300b/internet/x300b_cellular.png){class="glboxshadow"}

### Multi-WAN {#multi-wan}

Multi-WAN은 이더넷, 리피터 및 셀룰러와 같은 여러 인터넷 연결을 동시에 사용하도록 라우터를 설정할 수 있는 네트워킹 기능입니다. 최우선 인터넷 연결에 장애가 발생하면 라우터가 자동으로 다른 인터넷 연결로 전환합니다. 이를 장애 조치(Failover)라고 하며, 원활하고 중단 없는 인터넷 액세스를 보장합니다.

각 인터넷 연결의 우선순위를 설정하려면 [Multi-WAN](../../interface_guide/multi-wan.md)으로 이동하세요.

또는 Multi-WAN 모드를 장애 조치(Failover)에서 부하 분산(Load Balance)으로 전환할 수 있습니다. 이 경우 여러 네트워크 인터페이스를 동시에 사용하여 라우터의 총 대역폭을 늘릴 수 있습니다.

---

## 무선 {#wireless}

무선 설정에서는 기본 Wi-Fi 및 게스트 Wi-Fi의 네트워크 보안을 관리할 수 있습니다. 사이드 메뉴에서 **WIRELESS**로 이동하여 액세스할 수 있습니다.

[무선 구성에 대해 자세히 알아보려면 여기를 클릭하세요](../../interface_guide/wireless.md)

---

## 클라이언트 {#clients}

클라이언트는 라우터에 연결된 장치입니다. 클라이언트를 차단하거나 네트워크 속도를 제한할 수 있습니다. 라우터의 관리 패널 사이드 메뉴에서 **CLIENTS**를 클릭하여 이 인터페이스에 액세스할 수 있습니다.

[장치 클라이언트 관리 방법을 자세히 알아보려면 여기를 클릭하세요.](../../interface_guide/clients.md)

---

## VPN {#vpn}

GL.iNet 라우터에는 OpenVPN 및 WireGuard®가 사전 설치되어 있으며 30개 이상의 VPN 서비스를 지원합니다. VPN 클라이언트가 활성화되면 VPN 앱을 실행할 수 없는 장치를 포함하여 네트워크의 장치에 대한 트래픽을 VPN 정책 설정에 따라 암호화할 수 있습니다. 또한 라우터를 VPN 서버로 사용하여 원격 위치의 클라이언트 장치에서 발생한 트래픽을 VPN 터널을 통해 VPN 서버로 전달한 후 공용 인터넷에 액세스할 수 있습니다.

### VPN 대시보드 {#vpn-dashboard}

- [**VPN 대시보드**](../../interface_guide/vpn_dashboard_v4.7.md)

### OpenVPN {#openvpn}

단계별 설정 안내는 다음 링크를 참조하세요.

- [**OpenVPN 클라이언트 설정**](../../interface_guide/openvpn_client.md)
- [**OpenVPN 서버 설정**](../../interface_guide/openvpn_server.md)

### WireGuard {#wireguard}

단계별 설정 안내는 다음 링크를 참조하세요.

- [**WireGuard 클라이언트 설정**](../../interface_guide/wireguard_client.md)
- [**WireGuard 서버 설정**](../../interface_guide/wireguard_server.md)

---

## 애플리케이션 {#applications}

GL.iNet 라우터에는 장치 관리를 간소화하고, 인터넷 사용 환경을 개선하며, 펌웨어 업데이트를 자동화하는 등 다양한 추가 기능이 포함되어 있습니다.

### 플러그인 {#plug-ins}

[**플러그인**](../../interface_guide/plugins.md) 튜토리얼을 참조하세요.

### 동적 DNS {#dynamic-dns}

[**동적 DNS**](../../interface_guide/ddns.md) 튜토리얼을 참조하세요.

### GoodCloud {#goodcloud}

[**GoodCloud**](../../interface_guide/cloud.md) 튜토리얼을 참조하세요.

---

## 네트워크 {#network}

### 방화벽 {#firewall}

GL.iNet 라우터에는 안전한 연결과 사용자의 완전한 관리를 보장하기 위한 여러 방화벽 기능이 포함되어 있습니다. 포트 포워딩, 포트 열기 및 DMZ를 포함한 방화벽 규칙을 구성할 수 있습니다.

[GL.iNet 라우터의 방화벽에 대해 자세히 알아보려면 여기를 클릭하세요](../../interface_guide/firewall.md)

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

MAC Address 페이지는 이전에 Mac Clone이라고 불렸으며 v4.2부터 Mac Address로 변경되었습니다.

[**MAC 주소**](../../interface_guide/mac_address.md) 튜토리얼을 참조하세요.

### 드롭인 게이트웨이 {#drop-in-gateway}

[**드롭인 게이트웨이**](../../interface_guide/drop-in_gateway.md) 튜토리얼을 참조하세요.

### IGMP 스누핑 {#igmp-snooping}

[**IGMP 스누핑**](../../interface_guide/igmp_snooping.md) 튜토리얼을 참조하세요.

---

## 시스템 {#system}

### 개요 {#overview}

[**시스템 개요**](../../interface_guide/system_overview.md) 튜토리얼을 참조하세요.

### 업그레이드 {#upgrade}

GL.iNet은 성능을 개선하고 버그를 해결하며 보안 취약점을 수정하기 위해 라우터 펌웨어를 정기적으로 업데이트합니다.

[**업그레이드**](../../interface_guide/upgrade.md) 튜토리얼을 참조하세요.

### 예약 작업 {#scheduled-tasks}

[**예약 작업**](../../interface_guide/scheduled_tasks.md) 튜토리얼을 참조하세요.

### 관리자 비밀번호 {#admin-password}

이 기능은 v4.5부터 [**보안**](../../interface_guide/security.md)으로 이동되었습니다.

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
