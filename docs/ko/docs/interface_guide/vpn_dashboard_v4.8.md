# VPN 대시보드(펌웨어 v4.8) {#vpn-dashboard-firmware-v48}

이 페이지의 내용은 펌웨어 v4.8에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중이라면 아래 선택 메뉴에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.8" markdown="1">

- [펌웨어 v4.7 이하](vpn_dashboard_v4.7.md)
- [펌웨어 v4.9 이상](vpn_dashboard.md)

</div>

웹 관리 패널 왼쪽에서 **VPN** -> **VPN Dashboard**로 이동하세요.

VPN 대시보드에는 터널 규칙, 서버 주소, 트래픽 통계, 클라이언트 가상 IP, 연결 로그 등의 VPN 연결 정보가 표시되며, VPN 킬 스위치, IP 마스커레이딩, MTU 등의 고급 설정을 구성할 수 있습니다.

다중 터널 사용을 위해 여러 VPN 연결을 활성화할 수도 있습니다.

## 설정 마법사 {#setup-wizard}

왼쪽 위의 책 아이콘을 클릭하고 VPN 설정 마법사를 따라 VPN 구성을 빠르게 완료하세요.

![VPN 마법사 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/vpn_wizard_1.png){class="glboxshadow"}

![VPN 마법사 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/vpn_wizard_2.png){class="glboxshadow"}

**참고**: VPN 설정 마법사는 AzireVPN, Hide.me, IPVanish, Mullvad, NordVPN, PIA, Surfshark 등 통합된 VPN 서비스에만 사용할 수 있습니다. 다른 VPN 서비스는 마법사를 건너뛰고 [OpenVPN 클라이언트](openvpn_client.md){target="_blank"} 또는 [WireGuard 클라이언트](wireguard_client.md){target="_blank"}로 이동하여 수동으로 설정하세요.

다음은 **Hide.me**를 사용한 예입니다. Hide.me 로그인 정보를 입력하여 로그인하세요.

![VPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/vpn_login.png){class="glboxshadow"}

VPN 서버를 선택하고 **Apply**를 클릭하세요. 이 VPN 터널을 통해 연결할 서버이며, 공인 IP 주소의 위치는 선택한 서버의 위치로 표시됩니다.

![서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/select_server.png){class="glboxshadow"}

자동으로 연결됩니다. 연결에 성공한 후 VPN 대시보드로 이동하면 VPN 터널이 활성화된 것을 확인할 수 있습니다.

![VPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/connected.png){class="glboxshadow"}

현재 사용 중인 VPN 프로토콜(예: WireGuard), 구성 파일, 서버 주소, 서버 수신 대기 포트, 트래픽 통계, 클라이언트 가상 IP가 표시됩니다. 오른쪽 아래에서 연결 로그를 확인할 수 있습니다.

연결된 모든 클라이언트는 이 VPN 터널을 통해 인터넷에 액세스합니다.

VPN 정책을 구성하려면 [정책 모드](#policy-mode)를 참고하세요.

## VPN 모드 {#vpn-mode}

VPN 대시보드 오른쪽 위의 버튼을 클릭하여 VPN 모드를 전환하세요.

![VPN 모드](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/vpn_mode.png){class="glboxshadow"}

**Global Mode**와 **Policy Mode**의 두 가지 모드를 사용할 수 있습니다.

![VPN 모드](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/global_mode.png){class="glboxshadow"}

### 전역 모드 {#global-mode}

이 모드에서는 모든 트래픽이 VPN 터널을 통해 라우팅되며, VPN 클라이언트 인스턴스는 하나만 활성화할 수 있습니다.

네트워크 보안을 통합하거나 특정 지역의 콘텐츠에 액세스하는 등, 모든 클라이언트 트래픽을 하나의 VPN 서버를 통해 라우팅하는 경우에 적합합니다.

다음 예에서는 라우터가 WireGuard 프로토콜을 사용하여 호주 서버에 연결합니다. 연결된 클라이언트의 모든 트래픽은 이 VPN 터널을 통해 라우팅됩니다.

![전역 모드 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/connected-global-mode.png){class="glboxshadow"}

#### 터널 옵션 {#tunnel-options}

VPN 킬 스위치, IP 마스커레이딩, MTU 등 VPN 터널의 고급 설정을 구성할 수 있습니다.

오른쪽 위의 톱니바퀴 아이콘을 클릭하세요.

![전역 모드 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/global_mode_options1.png){class="glboxshadow"}

![전역 모드 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/global_mode_options2.png){class="glboxshadow"}

- **Kill Switch**: 활성화하면 VPN 연결이 끊어질 때 이 VPN 터널을 통해 라우팅되는 모든 트래픽이 자동으로 차단됩니다. 비활성화하면 트래픽이 로컬 WAN으로 전환되어 VPN 터널을 거치지 않고 인터넷에 액세스합니다.

- **Services from GL.iNet Use VPN**: 활성화하면 GoodCloud, DDNS, rtty 서비스가 VPN 터널을 통해 패킷을 전송합니다. 이러한 서비스가 정상적으로 작동하려면 일반적으로 장치의 실제 IP 주소가 필요하므로 이 옵션은 기본적으로 비활성화되어 있습니다.

- **Allow Remote Access the LAN Subnet**: 활성화하면 VPN을 통해 이 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다. VPN 서버에서 이 라우터의 LAN 서브넷으로 향하는 경로를 알려야 합니다.

- **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소를 라우터의 VPN 터널 IP로 다시 씁니다. 원격 피어가 로컬 LAN 서브넷을 알고 있는 사이트 간 연결(site-to-site) 구성에서만 이 옵션을 비활성화하세요.

    아래와 같이 IP 마스커레이딩이 활성화된 상태에서 여행지 LAN의 노트북(192.168.10.200)이 터널을 통해 집의 NAS(192.168.8.100)로 트래픽을 보내면, 여행용 라우터는 출발지 IP를 `192.168.10.200`에서 VPN 클라이언트의 터널 주소인 `10.1.0.2`로 다시 씁니다. 따라서 서버 측에서는 이 트래픽이 클라이언트의 로컬 LAN이 아니라 클라이언트에서 시작된 것으로 인식합니다.

    ![IP 마스커레이딩](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/ip_masquerading.png){class="glboxshadow"}

- **MTU**: Maximum Transmission Unit(최대 전송 단위)의 약자입니다. 터널에 설정한 MTU 값은 구성 파일에 정의된 값보다 우선 적용됩니다.

### 정책 모드 {#policy-mode}

이 모드에서는 라우터가 여러 VPN 서버에 연결할 수 있으며, 클라이언트나 트래픽 목적지별로 라우팅 규칙을 지정할 수 있습니다.

여러 VPN 서버를 통해 서로 다른 트래픽을 각각의 목적지로 라우팅하는 등 유연한 트래픽 관리가 필요한 경우에 적합합니다.

VPN 모드를 Policy Mode로 전환하고 **Apply**를 클릭하세요.

![정책 모드](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/policy_mode.png){class="glboxshadow"}

전환 후 VPN이 활성화되어 있지 않으면 페이지가 아래와 같이 표시되며, Primary Tunnel, Add Tunnel, All Other Traffic의 세 영역으로 구성됩니다.

![VPN이 없는 정책 모드](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/policy_no_vpn_file.png){class="glboxshadow"}

각 영역을 클릭하여 자세히 알아보세요.

- [기본 터널](#primary-tunnel)
- [터널 추가](#add-tunnel)
- [기타 모든 트래픽](#all-other-traffic)

#### 기본 터널 {#primary-tunnel}

기본 터널은 정책 모드에 <u>미리 설정된</u> 터널입니다. 우선순위가 가장 높으며, 터널이 둘 이상인 경우 [터널 우선순위](#tunnel-priority)를 변경할 수 있습니다.

이 터널에서는 다음 세 요소를 설정하여 터널 규칙을 지정할 수 있습니다.

1. **From**: 트래픽 출발지, 즉 이 터널을 통해 라우팅할 트래픽을 의미합니다.

    회색 상자를 클릭하여 트래픽 출발지를 선택하세요.

    ![트래픽 출발지](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/traffic_from_1.png){class="glboxshadow"}

    ![트래픽 출발지](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/traffic_from_2.jpg){class="glboxshadow"}

    - **All Clients**: 선택하면 모든 장치의 트래픽이 이 규칙에 일치합니다.

        ![모든 클라이언트](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/all_clients.jpg){class="glboxshadow"}

    - **Specified Connection Types**: 선택하면 지정한 연결 유형(예: LAN 서브넷, Drop-in Gateway, Guest Network)의 트래픽이 이 규칙에 일치합니다.

        ![지정된 연결 유형](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/specified_connection_types_1.jpg){class="glboxshadow"}

        이 라우터에서 OpenVPN 서버 또는 WireGuard 서버를 활성화했다면 Specified Connection Types 아래에 추가 옵션이 표시됩니다. 이는 [VPN 캐스케이딩](../tutorials/how_to_use_vpn_cascading_on_glinet_routers.md)에 유용합니다.

        ![지정된 연결 유형](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/specified_connection_types_2.png){class="glboxshadow"}

    - **Specified Devices**: 선택하면 지정한 장치(MAC 주소로 식별)의 트래픽이 이 규칙에 일치합니다.

        ![지정된 장치](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/specified_devices.jpg){class="glboxshadow"}

    - **Exclude Specified Devices**: 선택하면 지정한 장치(MAC 주소로 식별)의 트래픽은 이 규칙에 **일치하지 않습니다**.

        ![장치 제외](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/exclude_devices.jpg){class="glboxshadow"}

2. **To**: 트래픽 목적지를 의미합니다.

    회색 상자를 클릭하여 트래픽 목적지를 선택하세요.

    ![트래픽 목적지](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/traffic_to_1.png){class="glboxshadow"}

    ![트래픽 목적지](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/traffic_to_2.png){class="glboxshadow"}

    - **All Targets**: 선택하면 이 규칙에 일치하는 트래픽이 모든 대상으로 라우팅됩니다.

        ![모든 대상](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/all_targets.png){class="glboxshadow"}

    - **Specified Domain / IP List**: 선택하면 이 규칙에 일치하는 트래픽이 지정한 도메인 또는 IP 주소로 라우팅됩니다. 도메인 또는 IP 주소를 직접 입력해야 합니다.

        <u>루트 도메인</u>을 지정하면 모든 하위 도메인도 포함됩니다. 예를 들어 한 터널에 `archive.ubuntu.com`, `security.ubuntu.com`, `old-releases.ubuntu.com`을 지정하려면 루트 도메인인 `ubuntu.com`만 지정하면 됩니다.

        ![도메인/IP 수동 지정](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/specified_domain_ip_manual.png){class="glboxshadow"}

        또는 **Input Mode**를 Manual에서 Subscription URL로 전환하고 URL 링크를 입력하세요.

        ![도메인/IP 구독 지정](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/specified_domain_ip_subscription.png){class="glboxshadow"}

        !!! Note

            - 루트 도메인을 지정하면 모든 하위 도메인도 포함됩니다.

            - Subscribe URL을 선택하면 URL에 있는 도메인 이름 또는 IP가 매일 자동으로 업데이트됩니다.

            - 올바른 URL을 입력하세요. URL 감지 기능이 도메인 이름 또는 IP 주소의 유효성을 확인합니다. [자세히 알아보기](../tutorials/how_to_configure_domain_and_ip_filtering_rules_for_glinet_routers_via_an_online_text_file.md){target="_blank"}

    - **Exclude Specified Domain / IP List**: 선택하면 이 규칙에 일치하는 트래픽은 지정한 도메인 또는 IP 주소로 **라우팅되지 않습니다**. 도메인 또는 IP 주소를 직접 입력해야 합니다.

        <u>루트 도메인</u>을 지정하면 모든 하위 도메인도 포함됩니다. 예를 들어 한 터널에 `archive.ubuntu.com`, `security.ubuntu.com`, `old-releases.ubuntu.com`을 지정하려면 루트 도메인인 `ubuntu.com`만 지정하면 됩니다.

        ![제외할 도메인/IP 수동 지정](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/exclude_domain_ip_manual.png){class="glboxshadow"}

        또는 **Input Mode**를 Manual에서 Subscription URL로 전환하고 URL 링크를 입력하세요.

        ![제외할 도메인/IP 구독 지정](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/exclude_domain_ip_subscription.png){class="glboxshadow"}

        !!! Note

            - 루트 도메인을 지정하면 모든 하위 도메인도 포함됩니다.

            - Subscribe URL을 선택하면 URL에 있는 도메인 이름 또는 IP가 매일 자동으로 업데이트됩니다.

            - 올바른 URL을 입력하세요. URL 감지 기능이 도메인 이름 또는 IP 주소의 유효성을 확인합니다. [자세히 알아보기](../tutorials/how_to_configure_domain_and_ip_filtering_rules_for_glinet_routers_via_an_online_text_file.md){target="_blank"}

3. **Via**: 트래픽 라우팅 방식, 즉 VPN 사용 여부를 의미합니다.

    회색 상자를 클릭하여 라우팅 방식을 선택하세요.

    ![라우팅 방식](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/traffic_via_1.png){class="glboxshadow"}

    ![라우팅 방식](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/traffic_via_2.png){class="glboxshadow"}

    - **Use VPN**: 선택하면 이 규칙에 일치하는 트래픽이 VPN을 통해 선택한 목적지로 라우팅됩니다.

        먼저 라우터를 VPN 클라이언트로 구성해야 합니다. [VPN 설정 마법사](#setup-wizard)로 구성을 빠르게 완료하거나, 왼쪽 사이드바의 OpenVPN Client / WireGuard Client로 이동하여 수동으로 구성하세요.

        라우터를 VPN 클라이언트로 설정한 후 이 터널에 사용할 VPN 구성 파일을 선택하고 **Apply**를 클릭하세요.

        ![VPN 사용](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/use_vpn_2.png){class="glboxshadow"}

    - **Not Use VPN**: 선택하면 이 규칙에 일치하는 트래픽이 VPN 대신 로컬 WAN을 통해 선택한 목적지로 라우팅됩니다.

        ![VPN 사용 안 함](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/not_use_vpn.png){class="glboxshadow"}

4. 트래픽 출발지, 목적지, 라우팅 방식을 선택하면 기본 터널 규칙 설정이 완료됩니다.

다음 예에서 기본 터널 규칙은 모든 클라이언트가 VPN을 사용하여 지정된 도메인에 액세스하도록 설정되어 있습니다. 클라이언트의 트래픽은 호주 서버를 통해 라우팅되며, 이 터널을 거쳐 선택한 인터넷 도메인으로 나갑니다.

![정책 모드 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/connected-policy-mode.jpg){class="glboxshadow"}

**참고**: 보안을 위해 터널을 활성화하기 전에 [기타 모든 트래픽](#all-other-traffic)과 [터널 옵션](#tunnel-options_1)에서 다른 설정을 확인하세요.

#### 터널 추가 {#add-tunnel}

여러 VPN 인스턴스를 위한 추가 터널을 만들려면 Primary Tunnel 아래의 **Add Tunnel**을 클릭하고 사용자 지정 규칙을 구성하세요.

![터널 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/add_tunnel.jpg){class="glboxshadow"}

터널 이름을 지정하세요.

![터널 이름 지정](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/name_tunnel.png){class="glboxshadow"}

VPN 대시보드에 터널이 하나 더 표시됩니다.

![두 개의 터널](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/two_tunnels.png){class="glboxshadow"}

필요하면 터널을 더 추가할 수 있습니다. 미리 설정된 기본 터널을 포함하여 최대 5개의 터널을 만들 수 있습니다.

트래픽 출발지, 목적지, 라우팅 방식을 설정하여 터널 규칙을 지정하세요. [기본 터널](#primary-tunnel)을 참고하세요.

**참고**: 보안을 위해 터널을 활성화하기 전에 [기타 모든 트래픽](#all-other-traffic)과 [터널 옵션](#tunnel-options_1)에서 다른 설정을 확인하세요.

#### 기타 모든 트래픽 {#all-other-traffic}

정책 모드에서는 VPN 대시보드 아래쪽에 <u>미리 활성화된</u> 터널이 표시됩니다.

![기타 모든 트래픽](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/all_other_traffic.png){class="glboxshadow"}

이 터널은 위의 VPN 터널 그룹 중 어느 것에도 일치하지 않는 트래픽의 인터넷 액세스 허용 여부를 제어합니다. VPN을 통해 라우팅되지 않는 트래픽이 정상적으로 인터넷에 액세스하도록 기본적으로 활성화되어 있습니다.

- 활성화하면 규칙에 일치하지 않는 트래픽도 인터넷에 액세스할 수 있습니다.

    ![기타 모든 트래픽 켜짐](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/all_other_traffic_on.png){class="glboxshadow"}

- 비활성화하면 VPN을 통해 라우팅되는 트래픽만 인터넷에 액세스할 수 있습니다. 모든 비 VPN 트래픽과 VPN 연결에서 장애 조치로 넘어온 트래픽이 차단됩니다. 이 옵션은 각 VPN 터널의 개별 킬 스위치 설정보다 우선하지 않습니다.

    ![기타 모든 트래픽 꺼짐](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/all_other_traffic_off.png){class="glboxshadow"}

#### 터널 우선순위 {#tunnel-priority}

기본적으로 미리 설정된 Primary Tunnel의 우선순위가 가장 높고, 그다음은 수동으로 추가한 다른 터널(있는 경우), 마지막은 로컬 WAN을 통한 로컬 네트워크 연결을 보장하는 All Other Traffic 터널입니다.

터널 우선순위를 변경하려면 위쪽 정보 표시줄의 **Modify Priority**를 클릭하거나, 터널 왼쪽 위의 **우선순위 레이블**(예: Priority 1/Priority 2)을 클릭하세요.

![우선순위 변경](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/modify_priority_1.png){class="glboxshadow"}

오른쪽의 세 줄 아이콘을 누른 채로 끌어 터널 순서를 바꾸고 **Apply**를 클릭하세요.

![우선순위 변경](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/modify_priority_2.png){class="glboxshadow"}

**여러 터널이 활성화되어 있으면 라우터는 다음 순서로 트래픽을 라우팅합니다**.

1. 먼저 우선순위가 가장 높은 터널 규칙에 트래픽이 일치하는지 확인합니다. 일치하면 해당 터널을 통해 라우팅하고, 일치하지 않으면 다음 우선순위 터널을 확인합니다. 이 과정을 "All Other Traffic" 터널에 일치할 때까지 반복합니다.

2. VPN 터널 연결이 예기치 않게 끊어지면 해당 터널의 **Kill Switch** 활성화 여부에 따라 트래픽을 다음 우선순위 터널로 장애 조치할지 결정합니다.

    - 킬 스위치가 활성화되어 있으면 트래픽이 차단되며 다음 우선순위 터널로 장애 조치되지 않습니다.
    - 킬 스위치가 비활성화되어 있으면 트래픽이 다음 우선순위 터널로 장애 조치되며, 해당 터널 규칙에 일치하는지 확인합니다.

3. **All Other Traffic** 터널은 VPN 터널에 일치하지 않는 트래픽도 인터넷에 액세스할 수 있도록 기본적으로 활성화되어 있습니다.

    - 활성화하면 규칙에 일치하지 않거나 장애 조치로 넘어온 트래픽을 로컬 WAN을 통해 라우팅합니다.
    - 비활성화하면 킬 스위치를 강화하여 일반 인터넷 액세스를 차단하고 IP 누출을 방지합니다.

#### 터널 옵션 {#tunnel-options_1}

각 VPN 터널에 대해 VPN 킬 스위치, IP 마스커레이딩, MTU 등의 고급 설정을 구성할 수 있습니다.

터널 이름 옆의 톱니바퀴 아이콘을 클릭하고 **Options**를 선택하세요.

![터널 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/tunnel_options_1.png){class="glboxshadow"}

![터널 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/tunnel_options_2.png){class="glboxshadow"}

- **Kill Switch**: 활성화하면 VPN 연결이 끊어질 때 이 VPN 터널을 통해 라우팅되는 모든 트래픽이 자동으로 차단됩니다. 비활성화하면 트래픽이 다음 우선순위 터널 또는 로컬 WAN으로 장애 조치됩니다.

- **Services from GL.iNet Use VPN**: 활성화하면 GoodCloud, DDNS, rtty 서비스가 VPN 터널을 통해 패킷을 전송합니다. 이러한 서비스가 정상적으로 작동하려면 일반적으로 장치의 실제 IP 주소가 필요하므로 이 옵션은 기본적으로 비활성화되어 있습니다.

- **Allow Remote Access the LAN Subnet**: 활성화하면 VPN을 통해 이 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다. VPN 서버에서 이 라우터의 LAN 서브넷으로 향하는 경로를 알려야 합니다.

- **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소를 라우터의 VPN 터널 IP로 다시 씁니다. 원격 피어가 로컬 LAN 서브넷을 알고 있는 사이트 간 연결(site-to-site) 구성에서만 이 옵션을 비활성화하세요.

    아래와 같이 IP 마스커레이딩이 활성화된 상태에서 여행지 LAN의 노트북(192.168.10.200)이 터널을 통해 집의 NAS(192.168.8.100)로 트래픽을 보내면, 여행용 라우터는 출발지 IP를 `192.168.10.200`에서 VPN 클라이언트의 터널 주소인 `10.1.0.2`로 다시 씁니다. 따라서 서버 측에서는 이 트래픽이 클라이언트의 로컬 LAN이 아니라 클라이언트에서 시작된 것으로 인식합니다.

    ![IP 마스커레이딩](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.8/ip_masquerading.png){class="glboxshadow"}

- **MTU**: Maximum Transmission Unit(최대 전송 단위)의 약자입니다. 터널에 설정한 MTU 값은 구성 파일에 정의된 값보다 우선 적용됩니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
