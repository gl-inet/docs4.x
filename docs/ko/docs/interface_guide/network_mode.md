# 네트워크 모드 {#network-mode}

웹 관리 패널의 왼쪽에서 **NETWORK** -> **Network Mode**로 이동하세요.

네트워크 모드는 다양한 네트워크 구축 요구에 맞춰 라우터가 수행할 수 있는 작동 역할과 기능을 의미합니다. 가정 내 Wi-Fi 범위 확장부터 기업 수준의 다중 링크 네트워크까지 다양한 환경에 맞게 설계되어 있으며, 각 모드에서는 성능을 최적화하기 위해 특정 라우터 기능을 활성화하거나 비활성화합니다.

!!! note

    1. 라우터의 네트워크 모드를 변경하면 모든 클라이언트 기기를 다시 연결해야 할 수 있습니다.

    2. **라우터가 Access Point / WDS / Bridge 모드이면 기존 LAN IP 주소로 웹 관리 패널에 액세스할 수 없습니다.** 대신 상위 라우터에 로그인하여 이 라우터에 할당된 IP 주소를 확인한 다음 해당 IP 주소로 웹 관리 패널에 액세스해야 합니다. 상위 라우터에 액세스할 수 없으면 Reset 버튼을 4초 동안 눌러 기본 Router 모드로 되돌리세요.

    3. **Router 이외의 모드에서는 다음 기능을 사용할 수 없습니다**: Access Control (Allowlist and Blocklist), AstroWarp, VPN, AdGuard Home, Parental Control, ZeroTier, Tailscale, Port Forwarding, Multi-WAN, DHCP Server, Address Reservation, Guest Network, DNS, Port Management, IPv6, Drop-in Gateway, IGMP Snooping, Network Acceleration, NAT Settings.

## Wi-Fi가 있는 모델 {#for-models-with-wi-fi}

일부 모델을 제외하면 대부분의 GL.iNet 무선 라우터에는 Wi-Fi 기능이 있습니다.

Wi-Fi 기능이 있는 모델은 일반적으로 Router, Access Point, Extender, WDS의 네 가지 네트워크 모드를 지원합니다. 일부 모델은 WDS 모드를 지원하지 않습니다.

![Wi-Fi가 있는 모델의 네트워크 모드 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_mode/network_mode_page.png){class="glboxshadow"}

- **Router**: 대부분의 가정 및 소규모 사무실 라우터의 기본 작동 모드입니다. 사설 로컬 네트워크를 구성하고 공용 인터넷과 연결된 기기 사이에서 전용 게이트웨이 역할을 하도록 설계되었습니다.

    Router 모드에서는 NAT, DHCP 및 내장 방화벽 등의 핵심 기능이 활성화됩니다. 광대역 광회선 등의 상위 회선에 연결하고, 연결된 기기에 사설 IP 주소를 자동으로 할당하며, 전체 사설 네트워크에 네트워크 보안을 제공합니다.

    ---

- **Access Point**: LAN 케이블을 통해 유선 네트워크에 연결하고 무선 신호를 송출하는 모드입니다. 넓은 공간에서 Wi-Fi 범위를 확장하여 더 많은 기기가 네트워크에 액세스할 수 있게 합니다.

    Access Point 모드에서는 NAT와 DHCP 기능이 비활성화됩니다. 독립적인 게이트웨이가 아니라 무선 신호 송신기와 스위치로만 작동합니다.

    Access Point 모드로 전환하면 기존 LAN IP 주소로 웹 관리 패널에 액세스할 수 없습니다. 대신 상위 라우터에 로그인하여 이 AP에 할당된 IP 주소를 확인한 다음 해당 IP 주소로 웹 관리 패널에 액세스해야 합니다. 상위 라우터에 액세스할 수 없으면 Reset 버튼을 4초 동안 눌러 기본 Router 모드로 되돌리세요.

    연결 방식, 성능 및 관리 방식을 비교하려면 [Mesh, Extender, Access Point 모드 비교](mesh.md#mesh-vs-extender-vs-access-point-mode)를 참고하세요.

    !!! tip

        여러 액세스 포인트를 구축할 때는 AP 배치, 채널 선택, 커버리지 중첩 및 송신 출력이 로밍과 성능에 영향을 줄 수 있습니다. 구축 방법은 [Wi-Fi 커버리지, 액세스 포인트 및 송신 출력 이해하기](../tutorials/understanding_wifi_coverage_access_points_and_transmit_power.md)를 참고하세요.

    ---

- **Extender**: 기존 무선 네트워크의 Wi-Fi 범위를 확장하고 연결 상태가 좋지 않은 곳의 음영 지역을 해소하도록 설계된 모드입니다.

    Extender 모드에서는 기존 Wi-Fi 네트워크에 연결하고 트래픽을 전달하여 메인 라우터와 이더넷으로 연결하지 않고도 커버리지를 확장합니다. 상위 연결과 연결된 클라이언트가 동일한 Wi-Fi 라디오와 채널을 공유하면 트래픽을 수신하고 재전송하는 데 추가 무선 전송 시간(airtime)이 사용되어 처리량이 줄어들 수 있습니다.

    연결 방식, 성능 및 관리 방식을 비교하려면 [Mesh, Extender, Access Point 모드 비교](mesh.md#mesh-vs-extender-vs-access-point-mode)를 참고하세요.

    Extender 모드에서는 기존 LAN IP 주소로 웹 관리 패널에 계속 액세스할 수 있습니다.

    ---

- **WDS**: Wireless Distribution System(WDS) 모드는 Wi-Fi 범위를 무선으로 확장한다는 점에서 Extender 모드와 비슷하지만, 여러 호환 라우터 사이의 무선 브리징을 지원합니다. 상위 라우터에 WDS 기능이 있는 경우 무선 네트워크 확장에 권장됩니다.

    여러 라우터가 함께 하나의 무선 네트워크를 구성해야 하는 다층 건물이나 소규모 사무실 단지 등에 적합합니다. 하나의 메인 라우터에서 하나의 확장기로만 신호를 전달하는 Extender 모드와 달리, WDS 모드에서는 상호 연결된 라우터가 신호를 송수신하여 여러 신호 노드로 더 넓은 영역에 끊김 없는 커버리지를 제공합니다.

    WDS 모드로 전환하면 기존 LAN IP 주소로 웹 관리 패널에 액세스할 수 없습니다. 대신 상위 라우터에 로그인하여 이 WDS 라우터에 할당된 IP 주소를 확인한 다음 해당 IP 주소로 웹 관리 패널에 액세스해야 합니다. 상위 라우터에 액세스할 수 없으면 Reset 버튼을 4초 동안 눌러 기본 Router 모드로 되돌리세요.

## Wi-Fi가 없는 모델 {#for-models-without-wi-fi}

Wi-Fi 기능이 없는 모델(예: GL-MT5000, GL-MT2500, GL-MT2500A)은 Access Point, Extender 또는 WDS 모드를 지원하지 않지만 Router 모드와 Bridge 모드를 지원합니다.

![GL-MT2500의 네트워크 모드 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_mode/network_mode_page_mt2500.png){class="glboxshadow"}

- **Router**: 대부분의 가정 및 소규모 사무실 라우터의 기본 작동 모드입니다. 사설 로컬 네트워크(LAN)를 구성하고 공용 인터넷과 연결된 기기 사이에서 전용 게이트웨이 역할을 하도록 설계되었습니다.

    Router 모드에서는 NAT, DHCP 및 내장 방화벽 등의 핵심 기능이 활성화됩니다. 광대역 광회선 등의 상위 회선에 연결하고, 연결된 기기에 사설 IP 주소를 자동으로 할당하며, 전체 사설 네트워크에 네트워크 보안을 제공합니다.

    ---

- **Bridge**: 유선 네트워크에 연결하여 네트워크 기기 사이에서 브리지 역할을 하도록 합니다.

    이 모드에서 라우터는 기본적으로 스위치처럼 작동하며 NAT, 방화벽 또는 DHCP 서비스를 수행하지 않고 연결된 기기 사이에서 데이터를 전달합니다. 네트워크 게이트웨이가 아니라 단순한 연결 지점으로 작동하여 같은 네트워크의 기기들이 원활하게 통신할 수 있게 합니다.

    Bridge 모드로 전환하면 기존 LAN IP 주소로 웹 관리 패널에 액세스할 수 없습니다. 대신 상위 라우터에 로그인하여 이 Bridge 라우터에 할당된 IP 주소를 확인한 다음 해당 IP 주소로 웹 관리 패널에 액세스해야 합니다. 상위 라우터에 액세스할 수 없으면 Reset 버튼을 4초 동안 눌러 기본 Router 모드로 되돌리세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
