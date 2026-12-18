# VPN 대시보드 {#vpn-dashboard}

이 페이지의 내용은 펌웨어 v4.9 이상에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중이라면 아래 선택 메뉴에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.9 이상" markdown="1">

- [펌웨어 v4.7 이하](vpn_dashboard_v4.7.md)
- [펌웨어 v4.8](vpn_dashboard_v4.8.md)

</div>

---

웹 관리 패널 왼쪽에서 **VPN** -> **VPN Dashboard**로 이동하세요.

VPN 대시보드에는 라우팅 규칙, 연결된 서버, 트래픽 통계, 클라이언트 가상 IP, 연결 로그 등의 VPN 연결 정보가 표시되며, VPN 킬 스위치, IP 마스커레이딩, MTU 등의 고급 설정을 구성할 수 있습니다.

펌웨어 v4.8과 비교하여 v4.9의 VPN 대시보드에는 다음과 같은 개선 사항이 있습니다.

1. **터널 그룹 내에서 여러 프로필을 선택하고 우선순위를 설정할 수 있습니다**. 터널은 연결에 성공할 때까지 우선순위에 따라 각 프로필로 연결을 시도합니다.

2. **각 터널 그룹은 독립적으로 작동하며 그룹 간 장애 조치를 수행하지 않습니다**. 한 터널의 모든 프로필이 연결에 실패하면, 시스템은 터널 킬 스위치와 All Other Traffic 터널의 상태에 따라 로컬 WAN으로 전환할지 결정합니다.

## VPN 프로필 업로드 {#upload-vpn-profile}

이 페이지에 처음 접속했을 때 생성된 터널이 없다면 다음과 같이 표시됩니다. **Add VPN Tunnel**을 클릭하여 시작하세요.

![VPN 터널 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/add_vpn_tunnel.png){class="glboxshadow"}

**VPN Client Profile** 페이지로 이동합니다. VPN 제공업체를 선택하고 로그인하세요.

![VPN 제공업체 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/vpn_client_profile.png){class="glboxshadow"}

!!! Tip

    1. 위 이미지에 나열된 VPN 제공업체는 GL.iNet 라우터의 웹 관리 패널에 통합되어 있습니다. 유효한 구독이 있다면 로그인 정보만 입력하여 즉시 로그인하고 VPN 연결용 구성 파일을 받을 수 있습니다.

    2. 다른 VPN 제공업체를 구독 중이거나 개인 VPN 구성을 업로드하려면 **Add Manually**를 클릭하고 구성을 업로드하세요.

[PureVPN](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}을 예로 들어 보겠습니다. PureVPN을 클릭하고 유효한 로그인 정보로 로그인하세요.

![PureVPN1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/purevpn1.png){class="glboxshadow"}

![PureVPN2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/purevpn2.png){class="glboxshadow"}

VPN 프로필 목록이 표시됩니다. 일부 VPN 서비스 제공업체는 프로필 목록을 표시하기 전에 VPN 프로토콜이나 선호하는 서버/도시를 선택해야 할 수 있습니다.

![PureVPN3](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/purevpn3.png){class="glboxshadow"}

아래쪽의 **Go to Dashboard**를 클릭하세요. VPN 대시보드로 이동하여 VPN 터널을 추가하고 VPN 정책을 구성할 수 있습니다.

## VPN 터널 추가 {#add-vpn-tunnel}

### 기본 절차 {#general-steps}

다음 단계에 따라 VPN 터널을 추가하고 VPN 정책을 구성하세요. 필요한 경우 [설정 사례](#case-reference)를 참고하세요.

1. VPN 대시보드에서 **Add VPN Tunnel**을 클릭하세요. 오른쪽에 VPN 설정 마법사가 열립니다.

    ![VPN 터널 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/add_vpn_tunnel.png){class="glboxshadow"}

2. VPN 프로필을 선택하세요.

    프로필을 하나 이상 선택하고 필요에 따라 오른쪽에서 우선순위를 조정한 다음 **Next**를 클릭하세요.

    ![프로필 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/select_profile.png){class="glboxshadow"}

    **참고**: 여러 프로필을 선택하면 터널은 연결에 성공할 때까지 우선순위에 따라 각 프로필로 연결을 시도합니다. 한 터널 내의 모든 프로필이 연결에 실패하면, 시스템은 [터널 옵션](#tunnel-options)의 Kill Switch 상태와 [기타 모든 트래픽](#all-other-traffic) 설정에 따라 라우터의 로컬 WAN으로 전환할지 결정합니다.

3. 클라이언트 출발지를 선택한 다음 **Next**를 클릭하세요.

    다음 네 가지 옵션이 있습니다.

    - **All Clients**: 선택하면 모든 장치의 트래픽이 이 규칙에 일치합니다.
    ![모든 클라이언트](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/all_clients.png){class="glboxshadow"}

    - **Specified Connection Types**: 선택하면 지정한 연결 유형(예: LAN 서브넷, Drop-in Gateway, Guest Network)의 트래픽이 이 규칙에 일치합니다.
    ![지정된 연결 유형](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/specified_connection.png){class="glboxshadow"}

    - **Specified Devices**: 선택하면 지정한 장치(MAC 주소로 식별)의 트래픽이 이 규칙에 일치합니다.
    ![지정된 장치](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/specified_device.png){class="glboxshadow"}

    - **Exclude Specified Devices**: 선택하면 지정한 장치(MAC 주소로 식별)의 트래픽은 이 규칙에 일치하지 않습니다.
    ![지정된 장치 제외](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/exclude_specified_device.png){class="glboxshadow"}

4. 대상 목적지를 선택한 다음 **Apply**를 클릭하세요.

    다음 세 가지 옵션이 있습니다.

    - **All Targets**: 선택하면 이 규칙에 일치하는 트래픽이 모든 대상으로 라우팅됩니다.
    ![모든 대상](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/all_targets.png){class="glboxshadow"}

    - **Specified Domain / IP List**: 선택하면 이 규칙에 일치하는 트래픽이 지정한 도메인 또는 IP 주소로 라우팅됩니다. 도메인 또는 IP 주소를 직접 입력해야 합니다.
    ![도메인/IP 지정](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/specified_domain_ip.png){class="glboxshadow"}

    - **Exclude specified Domain / IP List**: 선택하면 이 규칙에 일치하는 트래픽은 지정한 도메인 또는 IP 주소로 라우팅되지 않습니다. 도메인 또는 IP 주소를 직접 입력해야 합니다.
    ![지정된 도메인/IP 제외](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/exclude_specified_domain_ip.png){class="glboxshadow"}

5. VPN 터널이 추가되었으며 **VPN Dashboard**로 이동합니다. 필요하면 VPN 터널을 더 추가하세요.

    보안을 위해 VPN 터널을 활성화하기 전에 [기타 모든 트래픽](#all-other-traffic)과 [터널 옵션](#tunnel-options)에서 **Kill Switch** 상태를 확인하세요.

### 설정 사례 {#case-reference}

참고할 수 있도록 대표적인 VPN 정책 구성 사례 두 가지와 단계별 설정 방법을 안내합니다.

??? note "사례 1: 지정한 장치만 VPN을 통해 라우팅"

    **요구 사항:**

    1. 이 라우터에 연결된 특정 장치만 VPN을 통해 인터넷에 액세스합니다. 나머지 모든 장치는 로컬 WAN을 통해 인터넷에 액세스합니다.

    2. 선택한 장치는 반드시 VPN 연결만 사용해야 합니다. VPN 연결이 예기치 않게 끊어지면 DNS 누출과 IP 추적을 방지하기 위해 해당 장치의 인터넷 액세스를 차단합니다.

    **구성 단계:**

    1. VPN 프로필을 선택하세요.

        통합된 VPN 서비스의 로그인 정보로 로그인했거나 구성 파일을 업로드했다면 사용 가능한 프로필이 여기에 나열됩니다. 그렇지 않다면 **VPN Client Profile**로 이동하여 로그인 정보로 로그인하거나 구성 파일을 수동으로 업로드하세요.

        [PureVPN](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}을 예로 들어 보겠습니다. 프로필을 하나 이상 선택하고 필요에 따라 오른쪽에서 우선순위를 조정하세요.

        ![사례 1 프로필](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_profiles.png){class="glboxshadow"}

    2. 클라이언트 출발지를 선택하세요.

        **Specified Devices** 탭을 클릭하고 VPN을 사용할 장치를 선택한 다음 **Next**를 클릭하세요.

        ![사례 1 출발지](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_specified_devices.png){class="glboxshadow"}

    3. 대상 목적지를 선택하세요.

        **All Targets** 탭을 클릭하여 트래픽 목적지로 설정한 다음 **Apply**를 클릭하세요.

        ![사례 1 대상](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_all_targets.png){class="glboxshadow"}

    4. VPN 대시보드로 이동합니다. 아래와 같이 VPN 터널이 추가되었습니다.

        ![사례 1 대시보드](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_dashboard.png){class="glboxshadow"}

    5. 이 터널의 **Kill Switch**가 활성화되어 있는지 확인하세요. VPN 연결이 예기치 않게 끊어지면 DNS 누출과 IP 추적을 방지하기 위해 이 터널에 일치하는 트래픽의 인터넷 액세스가 차단됩니다.

        ![사례 1 킬 스위치 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_killswitch1.png){class="glboxshadow"}

        ![사례 1 킬 스위치 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_killswitch2.png){class="glboxshadow"}

    6. **Allow Non-VPN Traffic**이 활성화되어 있는지 확인하세요. VPN 터널에 일치하지 않는 트래픽도 로컬 WAN을 통해 인터넷에 액세스할 수 있도록 이 옵션은 기본적으로 활성화되어 있습니다.

        ![사례 1 비 VPN 트래픽 허용](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_allow_nonvpn.png){class="glboxshadow"}

    7. 가운데 버튼을 클릭하여 이 터널을 활성화하세요.

        ![사례 1 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_connect.png){class="glboxshadow"}

    8. 연결되면 페이지에 VPN 정책, 트래픽 통계, 서버 주소, 수신 대기 포트, 가상 IP 주소 등의 VPN 연결 정보가 표시됩니다.

        ![사례 1 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/1_connected.png){class="glboxshadow"}

        이제 지정한 두 장치만 VPN을 통해 인터넷에 액세스합니다. VPN 연결이 예기치 않게 끊어지면 DNS 누출과 IP 추적을 방지하기 위해 해당 장치의 인터넷 액세스가 차단됩니다. 나머지 모든 장치는 로컬 WAN을 통해 인터넷에 액세스합니다.

??? note "사례 2: 모든 장치가 특정 웹사이트에는 VPN 1을 사용하고, 나머지 모든 트래픽에는 VPN 2를 사용하도록 라우팅"

    **요구 사항:**

    1. 모든 장치가 특정 소셜 미디어 및 스트리밍 서비스의 도메인에 액세스할 때 **VPN Tunnel 1**을 사용하고, 나머지 모든 인터넷 액세스에는 **VPN Tunnel 2**를 사용합니다.

    2. VPN 터널 연결이 예기치 않게 끊어지면 DNS 누출과 IP 추적을 방지하기 위해 모든 장치의 인터넷 액세스를 차단합니다.

    **구성 단계:**

    1. 터널 1의 VPN 프로필을 선택하세요.

        통합된 VPN 서비스의 로그인 정보로 로그인했거나 구성 파일을 업로드했다면 사용 가능한 프로필이 여기에 나열됩니다. 그렇지 않다면 **VPN Client Profile**로 이동하여 로그인 정보로 로그인하거나 구성 파일을 수동으로 업로드하세요.

        [PureVPN](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}을 예로 들어 보겠습니다. 프로필을 하나 이상 선택하고 필요에 따라 오른쪽에서 우선순위를 조정한 다음 **Next**를 클릭하세요.

        ![사례 2 프로필 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_profiles1.png){class="glboxshadow"}

    2. 클라이언트 출발지를 선택하세요.

        **All Clients** 탭을 클릭하여 터널 1의 클라이언트 출발지로 설정한 다음 **Next**를 클릭하세요.

        ![사례 2 출발지 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_all_clients.png){class="glboxshadow"}

    3. 대상 목적지를 선택하세요.

        **Specified Domain / IP List** 탭을 클릭하고 아래와 같이 자주 사용하는 소셜 미디어 및 스트리밍 서비스의 도메인을 입력한 다음 **Apply**를 클릭하세요.

        ![사례 2 대상 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_specified_targets.png){class="glboxshadow"}

    4. VPN 대시보드로 이동합니다. VPN 터널 1이 추가되었습니다.

        ![사례 2 터널 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_tunnel1.png){class="glboxshadow"}

    5. 터널 1의 **Kill Switch**가 활성화되어 있는지 확인하세요. VPN 연결이 예기치 않게 끊어지면 DNS 누출과 IP 추적을 방지하기 위해 이 터널에 일치하는 트래픽의 인터넷 액세스가 차단됩니다.

        ![터널 1 킬 스위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_killswitch1.png){class="glboxshadow"}

        ![터널 1 킬 스위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_killswitch2.png){class="glboxshadow"}

    6. **Add New Tunnel**을 클릭하여 터널 2를 추가하세요.

        ![사례 2 터널 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_add_tunnel.png){class="glboxshadow"}

    7. 터널 2의 VPN 프로필을 선택하세요.

        [PureVPN](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}을 예로 들어 보겠습니다. 프로필을 하나 이상 선택하고 필요에 따라 오른쪽에서 우선순위를 조정하세요.

        ![사례 2 프로필 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_profiles2.png){class="glboxshadow"}

    8. 클라이언트 출발지를 선택하세요.

        **All Clients** 탭을 클릭하여 터널 2의 클라이언트 출발지로 설정한 다음 **Next**를 클릭하세요.

        ![사례 2 출발지 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_all_clients.png){class="glboxshadow"}

    9. 대상 목적지를 선택하세요.

        **All Targets** 탭을 클릭하여 터널 2의 트래픽 목적지로 설정한 다음 **Apply**를 클릭하세요.

        ![사례 2 대상 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_all_targets.png){class="glboxshadow"}

    10. VPN 대시보드로 이동합니다. VPN 터널 2가 추가되었습니다.

        ![사례 2 터널 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_tunnel2.png){class="glboxshadow"}

    11. 터널 2의 **Kill Switch**가 활성화되어 있는지 확인하세요. VPN 연결이 예기치 않게 끊어지면 DNS 누출과 IP 추적을 방지하기 위해 이 터널에 일치하는 트래픽의 인터넷 액세스가 차단됩니다.

        ![터널 2 킬 스위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_killswitch3.png){class="glboxshadow"}

        ![터널 2 킬 스위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_killswitch4.png){class="glboxshadow"}

    12. 오른쪽 위의 톱니바퀴 아이콘을 클릭하고 **Enhanced Kill Switch**를 활성화하세요. 이렇게 하면 모든 트래픽이 반드시 VPN을 통해 인터넷에 액세스하도록 합니다.

        ![강화된 킬 스위치 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_enhanced_killswitch1.png){class="glboxshadow"}

        ![강화된 킬 스위치 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_enhanced_killswitch2.png){class="glboxshadow"}

    13. 가운데 버튼을 클릭하여 터널 1과 터널 2를 활성화하세요.

        ![사례 2 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_connect.png){class="glboxshadow"}

    14. 연결되면 페이지에 VPN 정책, 트래픽 통계, 서버 주소, 수신 대기 포트, 가상 IP 주소 등의 VPN 연결 정보가 표시됩니다.

        ![사례 2 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/2_connected.png){class="glboxshadow"}

        이제 모든 장치는 지정한 도메인에 액세스할 때 **VPN Tunnel 1**을 사용하고, 나머지 모든 인터넷 액세스에는 **VPN Tunnel 2**를 사용합니다. VPN 터널 연결이 예기치 않게 끊어지면 DNS 누출과 IP 추적을 방지하기 위해 모든 장치의 인터넷 액세스가 차단됩니다.

## 킬 스위치 {#kill-switch}

!!! Tip "킬 스위치란?"

    VPN 킬 스위치는 VPN 연결이 끊어졌을 때 트래픽이 암호화되지 않은 인터넷 연결로 전환되는 것을 방지하는 데 도움이 됩니다.

    개별 터널의 **Kill Switch**를 활성화하면 해당 터널의 연결이 끊어질 때 그 터널에 할당된 트래픽의 인터넷 액세스를 차단합니다. 다른 트래픽은 **All Other Traffic** 설정을 따릅니다.

    **Enhanced Kill Switch**는 어떤 VPN 터널에도 일치하지 않는 인터넷 트래픽을 차단합니다. 각 터널의 **Kill Switch** 설정보다 우선하지 않습니다.

펌웨어 v4.8부터 GL.iNet 라우터는 전역 VPN 연결과 개별 VPN 터널 각각에 대한 킬 스위치 설정을 지원합니다.

- 전역 VPN 연결의 킬 스위치(즉, Enhanced Kill Switch)를 설정하려면 [기타 모든 트래픽](#all-other-traffic)을 참고하세요.

- 각 VPN 터널의 킬 스위치를 설정하려면 [터널 옵션](#tunnel-options)을 참고하세요.

## 기타 모든 트래픽 {#all-other-traffic}

오른쪽 위의 톱니바퀴 아이콘을 클릭하여 어떤 VPN 터널에도 일치하지 않는 트래픽의 정책을 설정하세요.

![기타 모든 트래픽](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/all_other_traffic.png){class="glboxshadow"}

이 정책은 어떤 VPN 터널 그룹에도 일치하지 않는 트래픽의 인터넷 액세스 허용 여부를 제어합니다. **Allow Non-VPN Traffic**과 **Enhanced Kill Switch**의 두 가지 옵션이 있습니다.

- **Allow Non-VPN Traffic**: 비 VPN 트래픽이 정상적으로 인터넷에 액세스할 수 있도록 기본적으로 활성화되어 있습니다.

    ![비 VPN 트래픽 허용](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/allow_non-vpn_traffic.png){class="glboxshadow"}

- **Enhanced Kill Switch**: 모든 장치가 반드시 VPN을 통해 인터넷에 액세스하도록 합니다. VPN 터널에 일치하지 않는 모든 트래픽은 차단됩니다. 이 전역 설정은 개별 VPN 터널에 구성된 킬 스위치 설정보다 우선하지 않습니다.

    ![강화된 킬 스위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/enhanced_killswitch.png){class="glboxshadow"}

## 터널 옵션 {#tunnel-options}

각 VPN 터널에 대해 VPN 킬 스위치, IP 마스커레이딩, MTU 등의 고급 설정을 구성할 수 있습니다.

터널 그룹의 톱니바퀴 아이콘을 클릭하고 **Options**를 선택하세요.

![터널 옵션 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/tunnel_options1.png){class="glboxshadow"}

![터널 옵션 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/tunnel_options2.png){class="glboxshadow"}

- **Kill Switch**: 활성화하면 VPN 연결이 예기치 않게 끊어질 때 이 VPN 터널에 일치하는 트래픽이 차단됩니다. 비활성화하면 해당 트래픽이 **All Other Traffic** 터널로 장애 조치됩니다.

- **Services from GL.iNet Use VPN**: 활성화하면 GoodCloud, DDNS, rtty 서비스가 VPN 터널을 통해 패킷을 전송합니다. 이러한 서비스가 정상적으로 작동하려면 일반적으로 장치의 실제 IP 주소가 필요하므로 이 옵션은 기본적으로 비활성화되어 있습니다.

- **Allow Remote Access to the LAN Subnet**: 활성화하면 VPN을 통해 이 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다. VPN 서버에서 해당 LAN 서브넷으로 돌아오는 경로를 알려야 합니다.

- **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소를 라우터의 VPN 터널 IP로 다시 씁니다. 원격 피어가 로컬 LAN 서브넷을 알고 있는 사이트 간 연결(site-to-site) 구성에서만 이 옵션을 비활성화하세요.

    아래와 같이 IP 마스커레이딩이 활성화된 상태에서 여행지 LAN의 노트북(192.168.10.200)이 터널을 통해 집의 NAS(192.168.8.100)로 트래픽을 보내면, 여행용 라우터는 출발지 IP를 `192.168.10.200`에서 VPN 클라이언트의 터널 주소인 `10.1.0.2`로 다시 씁니다. 따라서 서버 측에서는 이 트래픽이 클라이언트의 로컬 LAN이 아니라 클라이언트에서 시작된 것으로 인식합니다.

    ![IP 마스커레이딩](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/ip_masquerading.png){class="glboxshadow"}

- **MTU**: 터널에 설정한 MTU 값은 구성 파일의 MTU 설정보다 우선 적용됩니다.

## 터널 우선순위 {#tunnel-priority}

터널 우선순위를 조정하려면 터널 그룹의 톱니바퀴 아이콘을 클릭하고 **Priority**를 선택하세요.

![우선순위 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/priority1.png){class="glboxshadow"}

오른쪽의 세 줄 아이콘을 누른 채로 끌어 터널 순서를 바꾼 다음 **Apply**를 클릭하세요.

![우선순위 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_dashboard/4.9/priority2.png){class="glboxshadow"}

**여러 터널이 활성화되어 있으면 라우터는 다음 규칙에 따라 트래픽을 라우팅합니다**.

1. 먼저 우선순위가 가장 높은 터널 규칙에 트래픽이 일치하는지 확인합니다. 일치하면 해당 터널을 통해 라우팅하고, 일치하지 않으면 다음 우선순위 터널을 확인하는 과정을 반복합니다.

2. 각 터널 그룹은 독립적으로 작동합니다. 트래픽이 터널 규칙에 일치하면 해당 터널을 통해 라우팅되며, 터널 그룹 간에는 장애 조치되지 않습니다.

3. 각 터널 그룹 내에서 여러 프로필을 선택하여 터널 내부의 장애 조치를 사용할 수 있습니다. 터널 그룹에서 우선순위가 가장 높은 프로필의 연결이 끊어지면, 터널은 두 번째로 우선순위가 높은 프로필로 자동 연결을 시도하며 이후에도 같은 방식으로 진행합니다.

4. VPN 터널 연결이 예기치 않게 끊어지면 해당 터널의 **Kill Switch** 활성화 여부에 따라 트래픽을 All Other Traffic 터널로 장애 조치할지 결정합니다.

    - 킬 스위치가 활성화되어 있으면 트래픽이 차단되며 All Other Traffic 터널로 장애 조치되지 않습니다.
    - 킬 스위치가 비활성화되어 있으면 트래픽이 All Other Traffic 터널로 장애 조치됩니다.

5. **All Other Traffic** 터널에서는 모드에 따라 VPN 터널에 일치하지 않는 트래픽의 인터넷 액세스 허용 여부가 결정됩니다.

    - **Allow Non-VPN Traffic**: VPN 터널에 일치하지 않는 트래픽도 로컬 WAN을 통해 인터넷에 액세스할 수 있도록 기본적으로 활성화되어 있습니다.

    - **Enhanced Kill Switch**: 모든 장치가 반드시 VPN을 통해 인터넷에 액세스하도록 합니다. VPN 터널에 일치하지 않는 모든 트래픽은 차단됩니다. 이 전역 설정은 개별 VPN 터널에 구성된 킬 스위치 설정보다 우선하지 않습니다. 즉, 킬 스위치를 강화하고 일반 인터넷 액세스를 차단하여 IP 누출을 방지합니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
