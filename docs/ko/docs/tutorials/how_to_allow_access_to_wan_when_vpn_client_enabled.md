# VPN 클라이언트가 활성화된 상태에서 WAN 액세스를 허용하는 방법 {#how-to-allow-access-to-wan-when-vpn-client-is-enabled}

GL.iNet 라우터에서 VPN 클라이언트를 활성화하면 기본 전역 모드에서는 LAN 장치가 로컬 WAN 장치나 서비스에 액세스할 수 없습니다. DNS 유출을 방지하기 위해 LAN의 모든 트래픽이 업스트림 네트워크(WAN)가 아닌 VPN 터널을 통해 라우팅되기 때문입니다.

이 튜토리얼에서는 VPN 클라이언트의 LAN 장치에서 로컬 WAN 서비스(프린터, NAS 등)에 액세스할 수 있도록 설정하는 단계를 설명합니다.

![WAN 액세스 허용 구성도](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/allow_access_wan_diagram.jpg){class="glboxshadow gl-90-desktop"}

## 펌웨어 v4.7 이하 {#for-firmware-v47-and-earlier}

VPN 클라이언트의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard** -> **VPN Client**로 이동하세요. 오른쪽 위의 **Global Options**를 클릭하세요.

![전역 옵션](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/4.7-global-options.png){class="glboxshadow"}

**Allow Access WAN**을 활성화하고 **Apply**를 클릭하세요.

![액세스 허용](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/4.7-allow-access-wan.png){class="glboxshadow"}

이 옵션을 활성화하면 VPN이 연결된 상태에서도 클라이언트 장치가 상위 서브넷의 WAN 서비스(프린터, NAS 등)에 계속 액세스할 수 있습니다.

## 펌웨어 v4.8 {#for-firmware-v48}

펌웨어 v4.8에서는 VPN Dashboard의 **Allow Access WAN** 옵션이 제거되었습니다. 하지만 VPN 정책을 사용하여 로컬 WAN 액세스를 허용할 수 있습니다.

아래 단계를 따르세요.

1. VPN 클라이언트의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요.

    오른쪽 위의 모드를 클릭하세요.

    ![모드 전환](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/switch-mode-1.png){class="glboxshadow"}

    **Policy Mode**로 전환하고 **Apply**를 클릭하세요.

    ![모드 전환](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/switch-mode-2.png){class="glboxshadow"}

    페이지가 새로 고쳐지며 아래와 같이 표시됩니다.

    ![정책 모드](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/primary-tunnel.png){class="glboxshadow"}

2. 가운데 상자를 클릭하여 터널의 트래픽 목적지를 설정하세요.

    ![터널 트래픽 목적지](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/select-target.png){class="glboxshadow"}

    **Exclude specified Domain / IP List**를 선택하고 라우터의 WAN 서브넷을 입력한 다음 **Apply**를 클릭하세요.

    이렇게 하면 WAN 서브넷으로 향하는 모든 트래픽이 VPN 터널이 아닌 로컬 WAN을 통해 라우팅됩니다.

    ![목적지 제외](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/exclude-target.png){class="glboxshadow"}

    여기서는 서브넷 192.168.1.0/24를 예로 사용합니다. 이 서브넷을 입력하고 적용하면 VPN 터널이 아래와 같이 표시됩니다.

    ![목적지 제외 적용](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/target-apply.png){class="glboxshadow"}

    ??? "GL.iNet 라우터의 WAN 서브넷은 어떻게 확인하나요?"

        GL.iNet 라우터의 WAN 서브넷은 일반적으로 INTERNET 페이지에서 확인할 수 있습니다. 이 서브넷은 라우터의 WAN 인터페이스에 연결된 업스트림 장치(예: ISP 모뎀 또는 업스트림 게이트웨이)에 의해 결정됩니다.

        예를 들어 라우터가 보조 라우터로 작동하며 WAN 포트가 ISP 모뎀이나 기본 라우터의 LAN 포트 등 다른 로컬 네트워크에 연결되어 있다고 가정하겠습니다. 라우터의 WAN IP가 192.168.1.165, Gateway가 192.168.1.1, Subnet Mask가 255.255.255.0(소규모 네트워크에서 흔히 사용하는 마스크)이면 해당 WAN 서브넷은 192.168.1.0/24입니다. 이는 업스트림 장치의 LAN 서브넷이기도 합니다.

        ![WAN 서브넷 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/local-wan-details.png){class="glboxshadow gl-80-desktop"}

        **참고**: 192.168.1.0/24의 프리픽스 길이는 24이며, 이는 서브넷 마스크 255.255.255.0에 해당합니다. 라우터의 WAN Subnet Mask가 255.255.255.0이 아니면 WAN 서브넷의 프리픽스 길이는 "/24"가 아닙니다. 실제 WAN 구성을 기준으로 WAN 서브넷을 확인하세요.

3. 오른쪽 상자를 클릭하여 터널 동작(VPN 사용 또는 미사용)을 설정하세요.

    ![목적지 제외](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/select-config-1.png){class="glboxshadow"}

    **Use VPN**을 선택하고 VPN 구성 파일을 선택하세요. 그런 다음 **Apply**를 클릭하세요.

    사용 가능한 구성이 없으면 먼저 구성 파일을 업로드하여 라우터를 VPN 클라이언트로 설정하세요. 그런 다음 이 페이지로 돌아와 Use VPN을 선택하고 VPN 구성 파일을 선택하세요. 그런 다음 Apply를 클릭하세요.

    ![목적지 제외](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/select-config-2.jpg){class="glboxshadow"}

4. 오른쪽 위의 스위치를 켜서 이 VPN 터널을 활성화하세요. 연결이 시작됩니다.

    ![VPN 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/enable_vpn.png){class="glboxshadow"}

    몇 분 정도 기다리세요. 연결이 완료되면 표시등이 녹색으로 바뀝니다.

    ![VPN 연결 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/vpn_connected.png){class="glboxshadow"}

    공인 IP 주소를 조회하여 VPN 연결을 테스트하세요. 예를 들어 브라우저를 열고 [whatismyip](https://whatismyipaddress.com/){target="_blank"}에 접속하세요. 아래와 같이 공인 IP 주소와 위치가 표시됩니다.

    ![VPN 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/ipcheck.png){class="glboxshadow"}

5. WAN 서브넷의 장치나 서비스에 접속하여 정상적으로 액세스할 수 있는지 확인하세요.

    ping 명령으로 연결 상태를 테스트할 수 있습니다.

    ![ping 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/ping-test.png){class="glboxshadow"}

## 펌웨어 v4.9 이상 {#for-firmware-v49-and-above}

아래 단계에 따라 VPN 클라이언트의 LAN 장치에서 로컬 WAN 서비스에 액세스할 수 있도록 설정하세요.

1. VPN 클라이언트의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요.

    Add VPN Tunnel을 클릭하여 시작하세요.

    ![VPN 터널 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/add_vpn_tunnel.png){class="glboxshadow" width=700}

2. 하나 이상의 프로필을 선택하고 필요에 따라 오른쪽에서 우선순위를 조정한 다음 **Next**를 클릭하세요.

    ![프로필 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/select_profiles_4.9.png){class="glboxshadow" width=600}

    **All Clients**를 선택한 다음 Next를 클릭하세요. 필요에 따라 특정 클라이언트를 선택할 수도 있습니다.

    ![모든 클라이언트](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/all_clients_4.9.png){class="glboxshadow" width=600}

    **Exclude specified Domain / IP List**를 선택하고 라우터의 WAN 서브넷을 입력한 다음 **Apply**를 클릭하세요. 이렇게 하면 WAN 서브넷으로 향하는 모든 트래픽이 VPN 터널이 아닌 로컬 WAN을 통해 라우팅됩니다.

    여기서는 서브넷 192.168.1.0/24를 예로 사용합니다. 이 서브넷을 입력하고 적용하세요.

    ![목적지 제외](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/exclude-target_4.9.png){class="glboxshadow" width=600}

    ??? "GL.iNet 라우터의 WAN 서브넷은 어떻게 확인하나요?"

        GL.iNet 라우터의 WAN 서브넷은 일반적으로 INTERNET 페이지에서 확인할 수 있습니다. 이 서브넷은 라우터의 WAN 인터페이스에 연결된 업스트림 장치(예: ISP 모뎀 또는 업스트림 게이트웨이)에 의해 결정됩니다.

        예를 들어 라우터가 보조 라우터로 작동하며 WAN 포트가 ISP 모뎀이나 기본 라우터의 LAN 포트 등 다른 로컬 네트워크에 연결되어 있다고 가정하겠습니다. 라우터의 WAN IP가 192.168.1.165, Gateway가 192.168.1.1, Subnet Mask가 255.255.255.0(소규모 네트워크에서 흔히 사용하는 마스크)이면 해당 WAN 서브넷은 192.168.1.0/24입니다. 이는 업스트림 장치의 LAN 서브넷이기도 합니다.

        ![WAN 서브넷 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/local-wan-details.png){class="glboxshadow gl-80-desktop"}

        **참고**: 192.168.1.0/24의 프리픽스 길이는 24이며, 이는 서브넷 마스크 255.255.255.0에 해당합니다. 라우터의 WAN Subnet Mask가 255.255.255.0이 아니면 WAN 서브넷의 프리픽스 길이는 "/24"가 아닙니다. 실제 WAN 구성을 기준으로 WAN 서브넷을 확인하세요.

3. 오른쪽 위의 톱니바퀴 아이콘을 클릭하여 어떤 VPN 터널과도 일치하지 않는 트래픽에 대한 정책을 설정하세요.

    ![구성 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/select-config_4.9.png){class="glboxshadow"}

    **Allow Non-VPN Traffic**을 선택한 다음 **Apply**를 클릭하세요.

    ![VPN을 사용하지 않는 트래픽 허용](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/allow_non-vpn_traffic.png){class="glboxshadow" width=500}

4. 전원 버튼을 클릭하여 이 VPN 터널을 활성화하세요. 연결이 시작됩니다.

    ![VPN 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/enable_vpn_4.9.png){class="glboxshadow" width=700}

    몇 분 정도 기다리세요. VPN 연결이 설정되면 터널 상태 표시등이 녹색으로 바뀝니다.

    ![VPN 연결 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/vpn_connected_4.9.png){class="glboxshadow" width=700}

    공인 IP 주소를 조회하여 VPN 연결을 테스트하세요. 예를 들어 브라우저를 열고 [whatismyip](https://whatismyipaddress.com/){target="_blank"}에 접속하세요. 아래와 같이 공인 IP 주소와 위치가 표시됩니다.

    ![VPN 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/ipcheck_4.9.png){class="glboxshadow"}

5. WAN 서브넷의 장치나 서비스에 접속하여 정상적으로 액세스할 수 있는지 확인하세요.

    ping 명령으로 연결 상태를 테스트할 수 있습니다.

    ![ping 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/allow_access_to_vpn_server_wan/ping-test_4.9.png){class="glboxshadow" width=500}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
