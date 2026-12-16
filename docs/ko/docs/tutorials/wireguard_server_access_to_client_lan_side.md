# 서버에서 WireGuard 클라이언트의 LAN에 액세스하는 방법 {#how-to-access-wireguard-client-lan-side-from-server}

이 튜토리얼에서는 WireGuard 서버 측에서 WireGuard 클라이언트의 LAN 서브넷에 있는 기기(예: IP 카메라, NAS 등)에 액세스하는 단계를 안내합니다.

## 토폴로지 {#topology}

아래 그림에서 GL-MT2500은 WireGuard 서버이고, GL-AXT1800은 이 서버에 연결된 WireGuard 클라이언트입니다. 서버 측에서 GL-AXT1800의 LAN에 있는 기기(예: IP 카메라 또는 NAS)에 액세스할 수 있습니다.

![GL-MT2500 서버와 GL-AXT1800 클라이언트의 네트워크 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/Topology.jpg){class="glboxshadow"}

## 1. 서버에 라우팅 규칙 추가하기 {#1-add-route-rule-on-server}

??? "펌웨어 v4.7 이하"

    <u>WireGuard 서버</u>의 웹 관리 패널에 로그인한 다음 **VPN** -> **VPN Dashboard** -> **VPN Server**로 이동하세요.

    오른쪽의 라우팅 아이콘을 클릭하여 라우팅 규칙 설정으로 이동하세요.

    ![펌웨어 4.7에서 라우팅 규칙 설정 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.7-route-rule-1.jpg){class="glboxshadow"}

    오른쪽 위의 **Add Route Rule**을 클릭하고 액세스하려는 서브넷을 입력하세요.

    ![펌웨어 4.7에서 라우팅 규칙 추가하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.7-route-rule-2.png){class="glboxshadow"}

    예를 들어 WireGuard 클라이언트 GL-AXT1800의 LAN 서브넷이 **192.168.8.0/24**이면 Target Address는 **192.168.8.0/24**입니다.

    Gateway는 WireGuard 서버가 해당 WireGuard 클라이언트에 대해 생성한 클라이언트 IP입니다. **WireGuard Server** 페이지의 **Profiles** 탭에서 확인할 수 있습니다. 아래 그림에서 WireGuard 클라이언트 GL-AXT1800의 클라이언트 IP는 **10.0.0.4**입니다.

    ![펌웨어 4.7에서 클라이언트 IP 10.0.0.4 확인하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.7-client-ip.png){class="glboxshadow"}

    따라서 Gateway를 **10.0.0.4**로, Scope를 **global**로 설정한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.7에서 게이트웨이와 global 범위를 설정한 라우팅 규칙](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.7-route-rule-3.jpg){class="glboxshadow"}

??? "펌웨어 v4.8 이상"

    <u>WireGuard 서버</u>의 웹 관리 패널에 로그인한 다음 **VPN** -> **WireGuard Server**로 이동하세요.

    **Route Rules** 탭을 클릭하고 오른쪽의 **Add Route Rule**을 클릭하세요.

    ![펌웨어 4.8에서 Route Rules 탭 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.8-route-rule-1.png){class="glboxshadow"}

    팝업 창에서 액세스하려는 서브넷을 입력하세요.

    ![펌웨어 4.8에서 라우팅 규칙의 서브넷 입력하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.8-route-rule-2.png){class="glboxshadow"}

    예를 들어 WireGuard 클라이언트 GL-AXT1800의 LAN 서브넷이 **192.168.8.0/24**이면 Target Address는 **192.168.8.0/24**입니다.

    Gateway는 WireGuard 서버가 해당 WireGuard 클라이언트에 대해 생성한 클라이언트 IP입니다. 같은 페이지의 **Profiles** 탭에서 확인할 수 있습니다. 아래 그림에서 WireGuard 클라이언트 GL-AXT1800의 클라이언트 IP는 **10.1.0.2**입니다.

    ![펌웨어 4.8에서 클라이언트 IP 10.1.0.2 확인하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.8-client-ip.png){class="glboxshadow"}

    따라서 Gateway를 **10.1.0.2**로 설정한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.8에서 게이트웨이를 설정한 라우팅 규칙](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.8-route-rule-3.png){class="glboxshadow"}

## 2. 클라이언트 LAN에 대한 원격 액세스 허용하기 {#2-allow-remote-access-to-client-lan}

??? "펌웨어 v4.7 이하"

    <u>WireGuard 클라이언트</u>의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard** -> **VPN Client**로 이동하세요.

    WireGuard 오른쪽의 톱니바퀴 아이콘을 클릭하세요.

    ![펌웨어 4.7에서 WireGuard 클라이언트 옵션 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.7-wgclient-options.png){class="glboxshadow"}

    팝업 창에서 **Remote Access LAN**을 활성화한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.7에서 LAN 원격 액세스 허용하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.7-allow-remote-access-lan.png){class="glboxshadow"}

??? "펌웨어 v4.8"

    <u>WireGuard 클라이언트</u>의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요.

    VPN 터널의 왼쪽 위에 있는 톱니바퀴 아이콘을 클릭하여 터널 옵션을 여세요.

    ![펌웨어 4.8에서 VPN 터널 옵션 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.8-tunnel-options.png){class="glboxshadow"}

    팝업 창에서 **Allow Remote Access the LAN Subnet**을 활성화한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.8에서 LAN 서브넷 원격 액세스 허용하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.8-allow-remote-access-lan.png){class="glboxshadow"}

??? "펌웨어 v4.9 이상"

    <u>WireGuard 클라이언트</u>의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요.

    터널 그룹의 톱니바퀴 아이콘을 클릭하고 **Options**를 선택하세요.

    ![펌웨어 4.9에서 터널 그룹 옵션 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.9-tunnel-options.png){class="glboxshadow"}

    팝업 창에서 **Allow Remote Access the LAN Subnet**을 활성화한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.9에서 LAN 서브넷 원격 액세스 허용하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/4.9-allow-remote-access-lan.png){class="glboxshadow" width=600}

## 3. 연결 테스트하기 {#3-test-connection}

서버 측에서 WireGuard 클라이언트의 LAN 기기에 액세스할 수 있는지 테스트하세요.

ping으로 연결을 테스트할 수 있습니다. 예를 들어 WireGuard 서버(GL-MT2500)에 연결된 기기에서 WireGuard 클라이언트(GL-AXT1800)의 LAN에 있는 기기의 IP 주소로 ping을 보내고 응답이 정상적으로 수신되는지 확인하세요.

![서버 측에서 클라이언트 LAN 기기로 ping 테스트하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wiregaurd_server_access_client_lan_side/ping.jpg){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
