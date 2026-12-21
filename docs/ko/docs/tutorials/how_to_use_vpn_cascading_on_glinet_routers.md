# GL.iNet 라우터에서 VPN 캐스케이딩 사용하기 {#how-to-use-vpn-cascading-on-glinet-routers}

## 소개 {#introduction}

VPN 캐스케이딩은 일부 맥락에서 "Double VPN"이라고도 하지만, GL.iNet 라우터에서는 의미가 약간 다를 수 있습니다. 핵심 개념은 아래 그림과 같습니다.

![GL.iNet VPN 캐스케이딩](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/mt2500_vpn-cascading.jpg){class="glboxshadow"}

**VPN 1(라우터가 VPN 서버로 작동)**: 라우터가 VPN 서버로 작동할 때 이 서버에 연결된 클라이언트는 기본적으로 라우터의 ISP 네트워크를 통해 인터넷에 액세스합니다.

**VPN 2(라우터가 VPN 클라이언트로 작동)**: 라우터는 VPN 클라이언트로도 작동하며 타사 VPN 서비스에 연결합니다.

**VPN 캐스케이딩**: 라우터가 VPN 1 터널의 트래픽을 VPN 2 터널로 전달합니다. 따라서 VPN 1을 통해 라우터에 연결된 장치는 라우터의 ISP 네트워크 대신 타사 VPN 서비스(VPN 2)를 통해 인터넷에 액세스할 수 있습니다.

## VPN 캐스케이딩 활성화 방법 {#how-to-enable-vpn-cascading}

### 펌웨어 v4.7 이하 {#for-firmware-v47-and-earlier}

1. 먼저 라우터를 VPN 서버로 설정하세요. 더 빠른 속도를 위해 WireGuard 프로토콜을 권장합니다. [이 링크](../interface_guide/wireguard_server.md){target="_blank"}를 참고하세요.

2. 라우터에서 구성 파일을 내보내고, VPN을 통해 라우터에 연결할 클라이언트 장치에 업로드하세요.

3. 라우터를 VPN 클라이언트로 설정하여 타사 VPN 서비스에 연결하세요. 더 빠른 속도를 위해 WireGuard 프로토콜을 권장합니다. [이 링크](../interface_guide/wireguard_client.md){target="_blank"}를 참고하세요.

4. 연결되면 **VPN Dashboard** 페이지가 아래와 같이 표시됩니다. 라우터가 VPN 서버와 VPN 클라이언트로 동시에 설정된 상태입니다.

    ![VPN 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.7-vpn-dashboard.png){class="glboxshadow"}

    같은 페이지의 VPN 서버 영역으로 이동하여 **Global Options**를 클릭하세요.

    ![전역 옵션](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.7-global-options.png){class="glboxshadow"}

    **VPN Cascading**을 활성화하고 **Apply**를 클릭하세요.

    ![VPN 캐스케이딩 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/enable_vpn_cascading.png){class="glboxshadow gl-80-desktop"}

5. VPN 캐스케이딩이 활성화되었습니다. VPN을 통해 라우터에 연결된 장치는 라우터의 ISP 네트워크 대신 타사 VPN 서비스를 통해 인터넷에 액세스합니다.

### 펌웨어 v4.8 {#for-firmware-v48}

1. 먼저 라우터를 VPN 서버로 설정하세요. 더 빠른 속도를 위해 WireGuard 프로토콜을 권장합니다. [이 링크](../interface_guide/wireguard_server.md){target="_blank"}를 참고하세요.

2. 라우터에서 구성 파일을 내보내고, VPN을 통해 라우터에 연결할 클라이언트 장치에 업로드하세요.

3. 라우터를 VPN 클라이언트로 설정하여 타사 VPN 서비스에 연결하세요. 더 빠른 속도를 위해 WireGuard 프로토콜을 권장합니다. [이 링크](../interface_guide/wireguard_client.md){target="_blank"}를 참고하세요.

4. 웹 관리 패널에서 **VPN Dashboard**로 이동하세요. 사용 중인 VPN 모드에 따라 아래 지침을 따르세요.

    ??? "Global Mode"

        VPN 모드가 Global Mode라면 아래와 같이 VPN 클라이언트를 활성화하는 즉시 VPN 캐스케이딩이 자동으로 활성화됩니다.

        VPN을 통해 라우터에 연결된 장치는 라우터의 ISP 네트워크 대신 타사 VPN 서비스를 통해 인터넷에 액세스합니다.

        ![전역 모드에서 VPN 연결](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.8-global-mode.png){class="glboxshadow"}

    ??? "Policy Mode"

        VPN 모드가 Policy Mode라면 VPN 터널 규칙을 설정해야 합니다.

        왼쪽의 회색 상자를 클릭하세요.

        ![트래픽 출발지](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.8-traffic_from_1.png){class="glboxshadow"}

        이 규칙을 적용할 트래픽 출발지를 선택하세요. VPN 캐스케이딩을 활성화하려면 **All Clients**를 선택하거나 **Specified Connection Types**를 선택한 다음 **WireGuard/OpenVPN Server**를 선택하세요.

        ![트래픽 출발지 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/select_traffic.jpg){class="glboxshadow"}

        - **All Clients**: 모든 LAN 장치, Drop-in Gateway 장치, 게스트 네트워크 장치, VPN을 통해 라우터에 연결된 장치를 포함합니다.

            모든 장치의 트래픽에 같은 터널 규칙을 적용하려면 **All Clients**를 선택하고 **Apply**를 클릭하세요.

            ![모든 클라이언트](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/all_clients.png){class="glboxshadow"}

        - **Specified Connection Types**: 특정 방식으로 라우터에 연결된 장치(예: VPN을 통해 연결된 장치)를 지정하여 이 터널 규칙을 적용할 수 있습니다.

            라우터의 VPN 클라이언트에 다른 장치와 다른 규칙을 적용하려면 **WireGuard/OpenVPN Server**를 선택하고 **Apply**를 클릭하세요.

            ![지정된 연결 유형](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/specified_connection_types.png){class="glboxshadow"}

            다음은 정책 모드의 VPN 터널 규칙 예입니다.

            ![VPN 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.8-vpn-dashboard.png){class="glboxshadow"}

5. VPN 캐스케이딩이 활성화되었습니다. VPN을 통해 라우터에 연결된 장치는 라우터의 ISP 네트워크 대신 타사 VPN 서비스를 통해 인터넷에 액세스합니다.

6. **연결 테스트**: VPN을 통해 라우터에 연결된 노트북에서 브라우저를 열고 [What Is My IP](https://whatismyipaddress.com/){target="_blank"}에 접속하여 공인 IP를 확인하세요.

    노트북의 IP 주소가 타사 VPN 서버의 지역(이 가이드에서는 Buenos Aires)에 있는 것으로 표시되면 VPN 캐스케이딩이 적용된 것입니다.

    ![VPN 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.8-ipcheck.png){class="glboxshadow"}

### 펌웨어 v4.9 이상 {#for-firmware-v49-and-later}

1. 먼저 라우터를 VPN 서버로 설정하세요. 더 빠른 속도를 위해 WireGuard 프로토콜을 권장합니다. [이 링크](../interface_guide/wireguard_server.md){target="_blank"}를 참고하세요.

2. 라우터에서 클라이언트 구성 파일을 내보내고, VPN을 통해 라우터에 연결할 클라이언트 장치에 업로드하세요.

3. 라우터를 VPN 클라이언트로 설정하여 타사 VPN 서비스에 연결하세요. 더 빠른 속도를 위해 WireGuard 프로토콜을 권장합니다. [이 링크](../interface_guide/wireguard_client.md)를 참고하세요.

4. 연결이 설정되면 **VPN Dashboard** 페이지가 아래와 같이 표시됩니다.

    기본 터널 설정(**All Clients** 및 **All Targets**)에서는 VPN 캐스케이딩이 자동으로 활성화됩니다. VPN을 통해 라우터에 연결된 장치의 모든 인터넷 트래픽은 라우터의 ISP 네트워크 대신 타사 VPN 서비스를 통과합니다.

    ![4.9 VPN 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.9-vpn-dashboard.png){class="glboxshadow"}

    VPN 캐스케이딩에 사용할 VPN 터널 규칙을 직접 구성할 수도 있습니다. 아래의 VPN 터널 설정 지침을 따르세요.

    ??? "VPN 터널 설정"

        VPN 대시보드에서 **Add VPN Tunnel**을 클릭하세요. 오른쪽에 VPN 설정 마법사가 열립니다.

        ![VPN 터널 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/add_vpn_tunnel.png){class="glboxshadow"}

        프로필을 하나 이상 선택하고 필요에 따라 오른쪽에서 우선순위를 조정한 다음 **Next**를 클릭하세요.

        ![프로필 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/select_profile.png){class="glboxshadow" width=650}

        이 규칙을 적용할 트래픽 출발지를 선택하세요. VPN 캐스케이딩을 활성화하려면 All Clients를 선택하거나 Specified Connection Types를 선택한 다음 WireGuard Server를 선택하세요.

        - **All Clients**: 모든 LAN 장치, Drop-in Gateway 장치, 게스트 네트워크 장치, VPN을 통해 라우터에 연결된 장치를 포함합니다.

            모든 장치의 트래픽에 같은 터널 규칙을 적용하려면 All Clients를 선택하고 **Next**를 클릭하세요.

            ![모든 클라이언트](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.9_all_clients.png){class="glboxshadow" width=650}

        - **Specified Connection Types**: 특정 방식으로 라우터에 연결된 장치(예: VPN을 통해 연결된 장치)를 지정하여 이 터널 규칙을 적용할 수 있습니다.

            원격 VPN 클라이언트에 다른 터널 규칙을 적용하려면 **WireGuard Server**를 선택하고 **Next**를 클릭하세요.

            ![지정된 연결 유형](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.9_specified_connection_types.png){class="glboxshadow" width=650}

        필요에 따라 대상 목적지를 선택한 다음 **Apply**를 클릭하세요.

        ![대상 목적지 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.9_select_target_destination.png){class="glboxshadow" width=650}

        아래는 VPN 터널 규칙의 예입니다.

        ![4.9 VPN 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.9-vpn-dashboard.png){class="glboxshadow"}

    새 VPN 터널을 만들었다면 VPN 대시보드에서 활성화하세요. 연결되면 해당 규칙에 일치하는 트래픽이 타사 VPN 서비스를 통과합니다.

    **참고**: 여러 터널을 활성화한 경우, 이 터널의 우선순위가 규칙이 겹치는 다른 터널보다 높은지 확인하세요.

5. **연결 테스트**: 캐스케이딩 터널의 목적지 규칙에 `whatismyipaddress.com`이 포함되어 있는지 확인하세요. VPN을 통해 라우터에 연결된 노트북에서 브라우저를 열고 [What Is My IP](https://whatismyipaddress.com/){target="_blank"}에 접속하여 공인 IP를 확인하세요.

    노트북의 IP 주소가 타사 VPN 서버의 지역(이 가이드에서는 Ballerup)에 있는 것으로 표시되면 VPN 캐스케이딩이 적용된 것입니다.

    ![VPN 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_cascading/4.9-ipcheck.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
