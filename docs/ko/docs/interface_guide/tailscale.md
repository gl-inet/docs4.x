# Tailscale {#tailscale}

Tailscale은 소유한 장치와 애플리케이션에 전 세계 어디서나 안전하고 간편하게 액세스할 수 있도록 하는 VPN 서비스입니다. Tailscale에 대한 자세한 내용은 [Tailscale 공식 웹사이트](https://tailscale.com/){target="_blank"}를 참조하세요.

GL.iNet 라우터의 Tailscale 기능은 펌웨어 v4.2부터 제공되며, 라우터를 Tailscale 가상 네트워크에 연결할 수 있습니다. 연결 후에는 WAN 및 LAN 리소스를 포함하여 라우터에 원격으로 액세스할 수 있습니다.

**참고**:

1. Tailscale은 WireGuard를 기반으로 하므로, 라우팅 충돌이 발생할 수 있어 다음 기능이나 서비스와 동시에 사용하지 않는 것이 좋습니다: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp, GoodPAS.

2. 이 기능은 현재 베타 버전이며 버그가 있을 수 있습니다.

3. 일부 모델은 펌웨어 v4.2 이상을 실행하더라도 메모리가 부족하여 Tailscale을 지원하지 않습니다.

## 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "지원하지 않는 모델"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Tailscale 네트워크 설정 {#set-up-tailscale-network}

다음은 GL-MT3000을 사용한 예시입니다.

1. 장치를 연결하세요.

    먼저 Tailscale 계정을 등록한 후, 테스트용으로 장치 한두 대(예: 스마트폰, 노트북)를 Tailscale 계정에 연결하세요.

    연결 후 Tailscale 관리 콘솔에서 장치와 해당 상태를 확인할 수 있습니다.

    ![Tailscale 관리 콘솔](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. GL.iNet 라우터에서 Tailscale을 활성화하세요.

    라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Tailscale**로 이동하세요.

    ![GL.iNet 라우터의 Tailscale 비활성화 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    스위치를 켜서 Tailscale을 활성화한 다음 **Apply**를 클릭하세요.

    ![GL.iNet 라우터에서 Tailscale 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. 잠시 후 화면에 **Device Bind Link**가 표시됩니다. Device Bind Link를 클릭하세요.

    ![GL.iNet 장치 연결 링크](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    팝업 창에 Tailscale 링크가 표시됩니다. 링크를 클릭하여 Tailscale 웹사이트로 이동한 후 로그인하세요.

    ![GL.iNet 장치 연결 링크 팝업](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    로그인하면 연결할 장치를 확인하는 메시지가 표시됩니다. **Connect**를 클릭하세요.

    ![Tailscale 장치 연결 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    연결에 성공하면 Tailscale 관리 콘솔로 자동 이동합니다. GL-MT3000의 IP 주소가 `100.91.130.16`인 것을 확인할 수 있습니다. 이제 이 IP 주소로 라우터에 액세스할 수 있습니다.

    ![Tailscale 관리 콘솔](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. 연결을 테스트하세요.

    동일한 Tailscale 네트워크에 연결된 장치에서 다음 세 가지 방법으로 연결을 테스트할 수 있습니다.

    * ping 명령 사용

        ![ping 테스트](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * SSH로 라우터에 로그인

        ![SSH 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * 웹 관리 패널에 액세스

        ![웹 관리 패널](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## WAN 서브넷 알림 {#advertise-wan-subnets}

**참고**: 펌웨어 v4.8 이하에서는 이 기능의 이름이 **Allow Remote Access WAN**입니다.

이 옵션을 활성화하면 Tailscale 가상 네트워크를 통해 장치의 WAN 측 리소스에 액세스할 수 있습니다. 경로는 Tailscale 관리 콘솔에서 승인한 후에만 적용됩니다.

예를 들어, 아래 네트워크 구성도와 같이 이 옵션을 활성화하면 Holly의 노트북 `gl-inet-07`에서 `GL-BE9300`의 IP 주소(`192.168.8.1`)로 해당 장치에 액세스할 수 있습니다. `GL-BE9300`이 `GL-MT3000`의 업스트림 장치이고, GL-MT3000은 `gl-inet-07`과 동일한 Tailscale 네트워크에 연결되어 있기 때문입니다.

![WAN 원격 액세스 네트워크 구성도](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

**Advertise WAN Subnets**의 설정 단계는 다음과 같습니다.

1. 라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Tailscale**로 이동하세요.

    **Advertise WAN Subnets**를 활성화하고 **Apply**를 클릭하세요.

    ![WAN 서브넷 알림 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Tailscale 관리 콘솔로 이동하면 GL-MT3000에 서브넷이 있다는 알림이 표시됩니다.

    GL-MT3000 오른쪽의 점 3개 아이콘을 클릭하고 **Edit route settings**를 선택하세요.

    ![Tailscale 서브넷 알림](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    팝업 창에서 라우터의 WAN 서브넷(이 예시에서는 `192.168.8.0/24`)을 선택하고 **Save**를 클릭하세요.

    ![WAN 서브넷 경로 승인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    그러면 **GL-MT3000** 아래의 **Subnets** 라벨이 파란색으로 바뀝니다.

    ![승인된 WAN 서브넷 경로](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. 이제 다른 장치에서 GL-BE9300의 IP 주소(`192.168.8.1`)로 해당 장치에 액세스할 수 있습니다. 실제로는 `192.168.8.0/24` 서브넷 내의 모든 장치에 액세스할 수 있습니다.

    ![Tailscale을 통한 GL-BE9300 액세스](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## LAN 서브넷 알림 {#advertise-lan-subnets}

**참고**: 펌웨어 v4.8 이하에서는 이 기능의 이름이 **Allow Remote Access LAN**입니다.

이 옵션을 활성화하면 Tailscale 가상 네트워크를 통해 장치의 LAN 측 리소스에 액세스할 수 있습니다. 경로는 Tailscale 관리 콘솔에서 승인한 후에만 적용됩니다.

예를 들어, 아래 네트워크 구성도와 같이 이 옵션을 활성화하면 Holly의 노트북 `gl-inet-07`에서 `GL-MT3000`의 IP 주소(`192.168.8.165`)로 해당 장치에 액세스할 수 있습니다. `GL-BE9300`과 `gl-inet-07`이 동일한 Tailscale 네트워크에 연결되어 있기 때문입니다.

![LAN 원격 액세스 네트워크 구성도](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

**Advertise LAN Subnets**의 설정 단계는 다음과 같습니다.

1. 라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Tailscale**로 이동하세요.

    **Advertise LAN Subnets**를 활성화하고 **Apply**를 클릭하세요.

    ![LAN 서브넷 알림 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Tailscale 관리 콘솔로 이동하면 GL-BE9300에 서브넷이 있다는 알림이 표시됩니다.

    GL-BE9300 오른쪽의 점 3개 아이콘을 클릭하고 **Edit route settings**를 선택하세요.

    ![Tailscale 서브넷 알림](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    팝업 창에서 라우터의 LAN 서브넷(이 예시에서는 `192.168.8.0/24`)을 선택하고 **Save**를 클릭하세요.

    ![LAN 서브넷 경로 승인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    그러면 **GL-BE9300** 아래의 **Subnets** 라벨이 파란색으로 바뀝니다.

    ![승인된 LAN 서브넷 경로](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. 서브넷 경로가 승인되면 동일한 Tailscale 네트워크의 다른 장치에서 `192.168.8.0/24` 서브넷 내의 장치에 액세스할 수 있습니다. 단, 대상 장치에서 요청한 서비스를 허용해야 합니다.

    예를 들어, 아래와 같이 `192.168.8.165`의 GL-MT3000에 SSH로 연결할 수 있습니다.

    ![Tailscale을 통한 GL-MT3000 액세스](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## 사용자 지정 출구 노드 {#custom-exit-nodes}

기본적으로 Tailscale은 오버레이 네트워크로 작동합니다. 즉, Tailscale을 실행하는 장치 간의 트래픽만 라우팅하며, Google과 같은 웹사이트를 탐색할 때 발생하는 일반 인터넷 트래픽은 처리하지 않습니다.

그러나 Tailscale을 통해 일반 인터넷 트래픽을 라우팅해야 할 수도 있습니다. 예를 들어, 집을 떠나 있거나 해외여행 중에 자국에서만 이용할 수 있는 온라인 서비스(예: 은행 서비스)에 액세스해야 한다면, 공인 IP 주소가 있는 집의 노트북(`gl-inet-07`)을 출구 노드로 설정할 수 있습니다. 그런 다음 아래 이미지의 `GL-BE9300` 및 `GL-MT3000`과 같이 동일한 Tailnet에 있는 다른 장치가 이 노드를 통해 트래픽을 전송하도록 구성할 수 있습니다. 이렇게 하면 모든 일반 인터넷 트래픽이 출구 노드를 통해 전달됩니다.

![출구 노드 구성도](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

모든 트래픽을 출구 노드를 통해 라우팅하면 기본 경로(0.0.0.0/0, ::/0)를 사용하게 되며, 이는 일반적인 VPN 연결과 유사하게 작동합니다.

요약하면, 출구 노드는 Tailnet 장치의 아웃바운드 인터넷 트래픽을 라우팅하며 사실상 VPN 서버 역할을 합니다. 출구 노드에 연결하면 Tailscale 이외의 모든 인터넷 트래픽이 해당 노드의 위치에서 발생하는 것으로 표시되므로, 지역 제한 콘텐츠에 액세스하고 온라인 개인정보 보호를 강화하는 데 도움이 됩니다. 이러한 트래픽 전달을 처리하는 장치를 "출구 노드"라고 합니다.

**참고**: 라우터의 DNS 서버가 로컬 네트워크 내에서만 액세스할 수 있는 사설 IP 주소를 사용하는 경우, 출구 노드를 실행할 때 인터넷 연결이 끊길 수 있습니다. 이 문제를 해결하려면 라우터에 로그인하고 **NETWORK** -> **DNS**로 이동하여 8.8.8.8과 같은 공용 DNS 서버를 수동으로 설정하세요.

---

다음 예시에서는 GL.iNet 라우터 **GL-MT3000**과 집의 노트북 **gl-inet-07**이 동일한 Tailnet에 있습니다.

gl-inet-07을 출구 노드로 설정하는 단계는 다음과 같습니다. 사용자 지정 출구 노드의 다른 설정 방법은 [IP 마스커레이딩](#ip-masquerading)을 참조하세요.

1. 라우터의 LAN 서브넷 경로를 활성화하고 승인하세요.

    GL-MT3000의 웹 관리 패널에서 **APPLICATIONS** -> **Tailscale**로 이동하여 **Advertise LAN Subnets**를 활성화하고 **Apply**를 클릭하세요.

    ![LAN 서브넷 알림 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Tailscale 관리 콘솔을 열고 GL-MT3000 옆의 점 3개 아이콘을 클릭한 다음 **Edit route settings**를 선택하세요.

    ![Tailscale 경로 설정 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    팝업 창에서 라우터의 LAN 서브넷 경로를 승인하고 **Save**를 클릭하세요.

    ![LAN 서브넷 경로 승인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. 출구 노드로 사용할 장치(이 예시에서는 gl-inet-07)에서 **Run exit node**를 선택하세요. 다음은 Windows OS에서의 예시입니다.

    ![Windows에서 Tailscale 출구 노드 실행](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    그런 다음 **Yes**를 클릭하세요.

    ![Windows에서 Tailscale 출구 노드 실행 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. Tailscale 관리 콘솔에서 gl-inet-07 오른쪽의 점 3개 아이콘을 클릭하고 **Edit exit node**를 선택하세요.

    ![Tailscale 출구 노드 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    팝업 창에서 **Allow exit node routing for gl-inet-07**을 선택하고 **Save**를 클릭하세요.

    ![Tailscale 출구 노드로 사용 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. GL-MT3000의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Tailscale**로 이동하여 **Custom Exit Node**를 활성화하세요.

    새로 고침 버튼을 클릭하고 드롭다운 메뉴에서 gl-inet-07의 IP 주소를 선택한 다음 **Apply**를 클릭하세요.

    ![GL.iNet 라우터의 Tailscale 사용자 지정 출구 노드](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    그러면 라우터에 연결된 장치는 출구 노드를 통해 트래픽을 라우팅하여 인터넷에 액세스하며, 모든 인터넷 트래픽이 출구 노드의 위치에서 발생하는 것으로 표시됩니다.

5. **문제 해결**: Custom Exit Node를 활성화한 후 GL.iNet 라우터에 연결된 장치가 인터넷에 액세스할 수 없다면, Tailscale 관리 콘솔에서 라우터의 LAN 서브넷 경로가 활성화되어 있는지 확인하세요.

    아래와 같이 라우터의 웹 관리 패널에 관련 안내가 표시될 수 있습니다.

    ![출구 노드 문제 해결 안내](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    이 문제를 해결하려면 위의 **1단계**에 설명된 대로 Tailscale 관리 콘솔에서 라우터의 서브넷 경로를 활성화하세요.

## 출구 노드 실행 {#run-exit-node}

**참고**: 이 기능은 펌웨어 v4.9에서 도입되었습니다.

라우터에서 출구 노드를 실행하면 동일한 tailnet 내의 다른 장치가 이 라우터의 공인 IP를 통해 모든 아웃바운드 인터넷 트래픽을 라우팅할 수 있습니다.

아래 네트워크 구성도에서 노트북은 보스턴에 있고, GL-MT3000 라우터는 홍콩에 설치되어 있습니다. 두 장치 모두 동일한 Tailscale tailnet에 추가되어 있습니다. GL-MT3000을 출구 노드로 설정하면 노트북의 모든 아웃바운드 트래픽이 이 홍콩 라우터를 통해 인터넷으로 나가며, 노트북의 외부 공인 IP는 보스턴 IP 주소 대신 홍콩 IP 주소로 확인됩니다.

![출구 노드 실행 네트워크 구성도](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

**팁**: 노드 인증 키가 만료되어 연결이 끊기는 것을 방지하려면 출구 노드의 키 만료를 비활성화하는 것이 좋습니다.

GL-MT3000을 출구 노드로 설정하는 단계는 다음과 같습니다.

1. GL-MT3000과 여행용 노트북을 동일한 Tailscale tailnet에 등록하세요.

    ![동일한 tailnet에 등록된 장치](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. GL-MT3000의 웹 관리 패널에서 **Run Exit Node**를 활성화하고 **Apply**를 클릭하세요.

    ![출구 노드 실행 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. Tailscale 관리 콘솔로 이동하면 GL-MT3000 아래에 "Exit Node" 태그가 표시됩니다.

    ![출구 노드 태그 표시](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. GL-MT3000 오른쪽의 점 3개 아이콘을 클릭하고 **Edit exit node**를 선택하세요.

    ![출구 노드 경로 설정 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. 팝업 창에서 **Allow exit node routing for gl-mt3000**을 선택하고 **Save**를 클릭하세요.

    ![출구 노드로 사용 설정 저장](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    변경 사항이 적용되면 GL-MT3000 아래의 Exit Node 라벨이 파란색으로 바뀝니다.

    ![승인된 GL-MT3000 출구 노드](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. 키 만료를 비활성화하세요.

    보안 기능에 따라 사용자는 각 장치에서 주기적으로 다시 인증해야 합니다. 출구 노드의 인증 키가 만료되어 연결이 끊기는 것을 방지하려면 출구 노드의 키 만료를 비활성화하는 것이 좋습니다. 키 만료에 대한 자세한 내용은 [여기](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"}를 참조하세요.

    GL-MT3000 오른쪽의 점 3개 아이콘을 클릭하고 **Disable key expiry**를 선택하세요.

    ![키 만료 비활성화 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    적용 후 GL-MT3000 아래에 "Expiry disabled" 태그가 표시됩니다.

    ![키 만료 비활성화 태그 표시](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. 여행용 노트북의 출구 노드로 GL-MT3000을 선택하세요.

    여행용 노트북에서 Tailscale을 실행하세요. 오른쪽 아래 시스템 트레이에 Tailscale 아이콘이 표시됩니다.

    아이콘을 마우스 오른쪽 버튼으로 클릭한 다음 **Exit nodes**를 클릭하고 **gl-mt3000**을 선택하세요.

    ![노트북의 출구 노드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    이제 이 여행용 노트북의 모든 아웃바운드 트래픽은 GL-MT3000을 통해 인터넷으로 나갑니다.

8. 연결을 테스트하세요.

    1. 여행용 노트북에서 웹 브라우저를 열고 [ipcheck.ing](https://ipcheck.ing/){target="_blank"} 또는 다른 IP 조회 웹사이트에 접속하세요. 페이지에 Tailscale 출구 노드의 공인 IP 주소가 표시되면 노트북이 출구 노드(이 예시에서는 홍콩에 있는 GL-MT3000)를 통해 인터넷에 액세스하고 있음을 확인할 수 있습니다.

        ![홍콩 공인 IP 주소 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. `Win+R`을 누르고 `cmd`를 입력하여 명령 프롬프트를 실행한 다음, `tracert google.com`을 실행하여 아웃바운드 트래픽 경로를 추적하세요. 명령 출력에는 인터넷 트래픽의 모든 라우팅 홉이 나열됩니다. 올바르게 구성했다면 아래와 같이 첫 번째 홉에 `100.79.239.16`(MT3000의 Tailscale IP 주소)이 표시되어야 합니다. 이는 아웃바운드 인터넷 트래픽이 이 라우터를 통해 라우팅되고 있음을 나타냅니다.

        ![tracert 경로 추적 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. 비교 테스트를 위해 출구 노드 연결을 해제하세요.

        오른쪽 아래 시스템 트레이의 Tailscale 아이콘을 마우스 오른쪽 버튼으로 클릭하고 **Exit nodes**를 클릭한 다음 **None**을 선택하여 출구 노드 사용을 중지하세요.

        ![출구 노드 연결 해제 후 비교 테스트](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        새 브라우저 탭을 열고 [ipcheck.ing](https://ipcheck.ing/){target="_blank"} 또는 다른 IP 조회 서비스에 접속하세요. 이제 노트북 자체의 공인 IP 주소가 표시되므로, 장치가 대신 로컬 인터넷 연결(이 예시에서는 보스턴)을 사용하고 있음을 확인할 수 있습니다.

        ![보스턴 공인 IP 주소 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}


자세한 내용은 [출구 노드(모든 트래픽 라우팅)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}를 참조하세요.

## IP 마스커레이딩 {#ip-masquerading}

**참고**: 이 기능은 펌웨어 v4.9에서 도입되었습니다.

IP 마스커레이딩은 네트워크 주소를 마스커레이딩하는 메커니즘입니다. 라우터에서 이 옵션을 활성화하면 LAN 클라이언트에서 보낸 패킷의 출발지 IP 주소가 라우터의 Tailscale 인터페이스 IP 주소로 자동 변경됩니다. 따라서 Tailscale 네트워크 내의 다른 노드는 서브넷 라우터가 전달하는 모든 트래픽을 원래 LAN 클라이언트가 아닌 라우터 자체에서 발생한 것으로 인식합니다.

다음과 같은 경우 IP 마스커레이딩을 사용하는 것이 좋습니다.

- 사용자 지정 출구 노드를 설정할 때 Tailscale 관리 콘솔에서 서브넷 경로를 구성하지 않고, 더 간단한 방법으로 라우터가 모든 클라이언트 트래픽을 전달하도록 하려는 경우.

- LAN 장치에 Tailscale을 설치할 수 없지만 라우터를 통해 Tailscale 네트워크에 액세스해야 하는 경우.

아래 예시에서는 GL.iNet 라우터 GL‑BE9300과 GL-MT3000이 동일한 Tailnet에 있습니다.

![동일한 Tailnet에 연결된 라우터](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

다음 단계에 따라 GL‑BE9300에서 **사용자 지정 출구 노드**를 구성하세요.

1. GL-BE9300의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Tailscale**로 이동하여 **IP Masquerading**을 활성화한 다음 **Apply**를 클릭하세요.

    ![IP 마스커레이딩 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    IP 마스커레이딩을 활성화하면 Tailscale 관리 콘솔에서 서브넷 경로를 구성할 필요가 없습니다. 라우터에 연결된 LAN 클라이언트는 라우터의 Tailscale 가상 IP를 통해 Tailscale 네트워크에 직접 액세스할 수 있습니다.

    이 예시에서 GL-BE9300(100.90.133.4)과 GL-MT3000(100.79.239.16)에는 Tailscale 가상 IP 주소가 할당되어 있습니다. PC가 GL‑BE9300에 연결되어 있다면, GL‑BE9300의 Tailscale 인터페이스 IP를 출발지 주소로 사용하여 GL‑MT3000의 웹 관리 패널에 직접 액세스할 수 있습니다.

    ![IP 마스커레이딩 테스트](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. 출구 노드로 사용할 장치(이 예시에서는 GL-MT3000)를 선택하고 **Run exit node**를 활성화하세요.

    ![출구 노드 실행 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    그런 다음 **Apply**를 클릭하세요.

    ![출구 노드 실행 설정 적용](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. Tailscale 관리 콘솔에서 GL-MT3000을 출구 노드로 설정하세요.

    GL-MT3000 오른쪽의 점 3개 아이콘을 클릭하고 **Edit exit node**를 선택하세요.

    ![Tailscale 출구 노드 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    팝업 창에서 **Allow exit node routing for gl-mt3000**을 선택하고 **Save**를 클릭하세요.

    ![Tailscale 출구 노드 사용 승인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    변경 사항이 적용되면 GL-MT3000 아래의 Exit Node 라벨이 파란색으로 바뀝니다.

    ![승인된 GL-MT3000 출구 노드](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. 출구 노드 인증 키가 만료되어 연결이 끊기는 것을 방지하려면 **Disable Key Expiry**를 활성화할 수 있습니다.

    ![키 만료 비활성화 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    적용 후 GL-MT3000 아래에 "Expiry disabled" 태그가 표시됩니다.

    ![키 만료 비활성화 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. GL-BE9300의 웹 관리 패널로 돌아가 **APPLICATIONS** -> **Tailscale**로 이동하고 **Custom Exit Nodes**를 활성화하세요. 새로 고침 버튼을 클릭하고 드롭다운 메뉴에서 GL-MT3000의 IP 주소를 선택한 다음 **Apply**를 클릭하세요.

    ![사용자 지정 출구 노드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

설정 후 라우터 GL-BE9300에 연결된 장치는 출구 노드 GL-MT3000을 통해 트래픽을 라우팅하여 인터넷에 액세스하며, 모든 인터넷 트래픽이 출구 노드의 위치에서 발생하는 것으로 표시됩니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
