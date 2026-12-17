# WireGuard 서버가 정상적으로 작동하지 않을 때 해결 방법 {#what-should-i-do-if-the-wireguard-server-is-not-working-properly}

GL.iNet 라우터의 WireGuard 서버가 정상적으로 작동하지 않는 데는 여러 가지 원인이 있을 수 있습니다.

발생한 문제에 따라 아래 문제 해결 단계를 따르세요.

## 상황 1. WireGuard 서버가 시작 중이지만 연결할 수 없는 경우 {#situation-1-the-wireguard-server-is-starting-but-cant-be-connected}

??? "다음 단계를 따르세요"

    ![WireGuard 클라이언트 연결 상태](https://static.gl-inet.com/docs/router/en/4/faq/troubleshooting/my_wireguard_server_is_not_working/client.jpg){class="glboxshadow"}

    보조 라우터(GL.iNet)에 연결된 기본 라우터에 설정한 포트 포워딩이 정상적으로 작동하지 않을 수 있습니다.
    포트 포워딩이 정상적으로 작동하는지 확인하려면 기본 라우터의 HTTPS 포트를 WireGuard 서버로 포워딩해 보세요. 다음 단계를 따르세요.

    1. 기본 라우터의 HTTPS 포트를 WireGuard 서버로 포워딩하세요.

        1. 기본 라우터의 관리 패널에 로그인하세요.
        2. 포트 포워딩 화면으로 이동하세요.
        3. 새 포트를 만들고 이름을 **HTTPS**로 지정하세요.
        4. 다음 정보를 입력하세요.
            * **External port/Internal port:** **443**을 입력하세요.
            * **Protocol:** **All** 또는 **UDP/TCP**를 선택하세요.
            * **Internal IP**(또는 **Host IP**로 표시됨): 보조 라우터의 WAN IP 주소를 입력하거나, 드롭다운 목록에서 선택할 수 있으면 보조 라우터를 선택하세요.
            ![기본 라우터의 HTTPS 포트 포워딩 설정](https://static.gl-inet.com/docs/router/en/4/faq/troubleshooting/my_wireguard_server_is_not_working/ddns1.jpg){class="glboxshadow"}

    2. GL.iNet 라우터에서 DDNS 및 HTTPS 원격 액세스를 활성화하세요.

        1. 웹 브라우저에 GL.iNet 라우터 관리 패널의 URL(예: 192.168.8.1)을 입력하고 로그인하세요.
        2. 왼쪽 사이드바에서 **Applications** > **Dynamic DNS**를 클릭하세요.
        3. **Enable DDNS**를 켜고 **I have read and agree to the Terms of Service & Privacy Policy** 확인란을 선택하세요.
            ![DDNS 활성화 및 이용 약관과 개인정보 처리방침 동의](https://static.gl-inet.com/docs/router/en/4/faq/troubleshooting/my_wireguard_server_is_not_working/ddns2.jpg){class="glboxshadow"}
        4. 나중에 사용할 수 있도록 호스트 이름을 기록해 둔 다음 **Apply**를 클릭하세요.
        5. 왼쪽 사이드바에서 **System** > **Security**를 클릭하세요.
        6. **Remote Access Control**에서 **HTTPS Remote Access**를 켜세요.
            ![HTTPS 원격 액세스 활성화](https://static.gl-inet.com/docs/router/en/4/faq/troubleshooting/my_wireguard_server_is_not_working/ddns3.jpg){class="glboxshadow"}
        7. **Apply**를 클릭하세요.

    3. GL.iNet 라우터의 관리 패널에 액세스할 수 있는지 확인하세요.

        1. 다른 장치(예: 노트북 또는 모바일 장치)를 다른 Wi-Fi 네트워크나 셀룰러 네트워크에 연결하세요.
        2. 웹 브라우저 주소 표시줄에 앞서 기록한 호스트 이름(abcd123.glddns.com)을 입력하세요.
        3. **Advanced**를 클릭하세요.
            ![브라우저의 고급 옵션](https://static.gl-inet.com/docs/router/en/4/faq/troubleshooting/my_wireguard_server_is_not_working/ddns4.jpg){class="glboxshadow"}
        4. **Proceed to abcd123.glddns.com(unsafe)**를 클릭하세요.
            ![호스트 이름으로 접속 계속](https://static.gl-inet.com/docs/router/en/4/faq/troubleshooting/my_wireguard_server_is_not_working/ddns5.jpg){class="glboxshadow"}

    GL.iNet 라우터(보조 라우터)의 로그인 화면이 표시되면 기본 라우터에 설정한 포트 포워딩이 정상적으로 작동하는 것입니다.

    ![GL.iNet 보조 라우터의 로그인 화면](https://static.gl-inet.com/docs/router/en/4/faq/troubleshooting/my_wireguard_server_is_not_working/ddns6.jpg){class="glboxshadow"}

    GL.iNet 라우터(보조 라우터)의 로그인 화면이 표시되지 않으면 포트 포워딩이 정상적으로 작동하지 않는 것입니다. 포트 포워딩을 다시 설정하거나 포트 포워딩 기능이 정상적으로 작동하는 라우터를 기본 라우터로 사용하세요.

## 상황 2. WireGuard 서버에 연결된 클라이언트가 표시되지만 VPN 클라이언트에서 인터넷에 액세스할 수 없는 경우 {#situation-2-the-wireguard-server-shows-connected-client-but-the-vpn-client-cannot-access-the-internet}

??? "다음 단계를 따르세요"

    아래의 가능한 원인별 단계를 따르고 문제가 해결되었는지 확인하세요. 문제가 해결되면 이 섹션의 나머지 단계는 건너뛰어도 됩니다.

    **가능한 원인 1: 인터넷 서비스 제공업체가 GL.iNet의 DNS 서버를 확인하지 못할 수 있습니다.**

    다음 단계에 따라 DNS 서버 주소를 수동으로 설정해 보세요.

    1. 웹 브라우저에 GL.iNet 라우터 관리 패널의 URL(예: 192.168.8.1)을 입력하고 로그인하세요.
    2. 왼쪽 사이드바에서 **Network** > **DNS**를 클릭하세요.
    3. **Mode**에서 **Manual DNS**를 선택하세요.
    4. **DNS Server 1**에서 **Google Public DNS**를 선택하세요.
    5. **Apply**를 클릭하세요.

    **가능한 원인 2: 기본 라우터의 게이트웨이 IP가 WireGuard 서버의 IP 주소와 충돌합니다.**

    다음 단계에 따라 IPv4 주소를 변경해 보세요.

    1. 웹 브라우저에 GL.iNet 라우터 관리 패널의 URL(예: 192.168.8.1)을 입력하고 로그인하세요.
    2. 왼쪽 사이드바에서 **VPN** > **WireGuard Server**를 클릭하세요.
    3. **Configuration** 탭의 **IPv4 Address** 필드에 새 IP 주소(예: 10.1.0.1/24)를 입력하세요.
    4. **Apply**를 클릭하세요.

    **가능한 원인 3: WireGuard 서버와 WireGuard 클라이언트를 모두 GL.iNet 라우터에 설정한 경우 두 라우터의 LAN IP 주소가 충돌합니다.**

    다음 단계에 따라 두 라우터 중 하나의 LAN IP 주소를 변경해 보세요.

    1. 웹 브라우저에서 두 GL.iNet 라우터 중 하나의 관리 패널(예: 192.168.8.1)에 로그인하세요.
    2. 왼쪽 사이드바에서 **Network** > **LAN**을 클릭하세요.
    3. **Router IP address** 필드에 새 LAN IP 주소(예: 192.168.10.1)를 입력하세요.
    4. **Apply**를 클릭하세요.

    **가능한 원인 4: WireGuard 서버의 IP 주소를 변경했지만 서브넷이 누락되었습니다.**

    다음 단계에 따라 WireGuard 서버 IP 주소에 서브넷을 추가하세요.

    1. 웹 브라우저에 GL.iNet 라우터 관리 패널의 URL(예: 192.168.8.1)을 입력하고 로그인하세요.
    2. 왼쪽 사이드바에서 **VPN** > **WireGuard Server**를 클릭하세요.
    3. **Configuration** 탭의 **IPv4 Address** 필드에서 **10.0.0.1** 뒤에 **/24**를 추가하세요.
    4. **Apply**를 클릭하세요.

## 상황 3. WireGuard 서버가 실행 중이지만 VPN 클라이언트에서 연결할 수 없는 경우 {#situation-3-the-wireguard-server-is-running-but-vpn-client-cannot-connect-to-it}

??? "다음 단계를 따르세요"

    아래의 가능한 원인별 단계를 따르고 문제가 해결되었는지 확인하세요. 문제가 해결되면 이 섹션의 나머지 단계는 건너뛰어도 됩니다.

    **가능한 원인 1: 기본 라우터에 설정한 포트 포워딩이 정상적으로 작동하지 않을 수 있습니다.**

    포트 포워딩이 정상적으로 작동하는지 확인하려면 상황 1의 해결 단계에 따라 HTTPS 포트를 WireGuard 서버로 포워딩해 보세요.

    **가능한 원인 2: 공인 IP 주소가 없을 수 있습니다.**

    공인 IP 주소가 있는지 확인하려면 [이 문서](../tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md)를 참고하세요.

    **가능한 원인 3: WireGuard 서버와 WireGuard 클라이언트를 모두 GL.iNet 라우터에 설정한 경우 두 라우터의 LAN IP 주소가 충돌합니다.**

    다음 단계에 따라 두 라우터 중 하나의 LAN IP 주소를 변경하세요.

    1. 웹 브라우저에서 두 GL.iNet 라우터 중 하나의 관리 패널(예: 192.168.8.1)에 로그인하세요.
    2. 왼쪽 사이드바에서 **Network** > **LAN**을 클릭하세요.
    3. **Router IP address** 필드에 새 LAN IP 주소(예: 192.168.10.1)를 입력하세요.
    4. **Apply**를 클릭하세요.

    **가능한 원인 4: WireGuard 서버에 연결하려는 장치가 해당 서버의 Wi-Fi 네트워크나 LAN 포트에 연결되어 있습니다.**

    장치를 다른 Wi-Fi 네트워크나 셀룰러 네트워크에 연결하세요.

    **가능한 원인 5: 클라이언트 장치에 업로드한 구성 파일에서 일부 줄이 누락되었을 수 있습니다.**

    구성 정보를 다시 업로드하세요.

## 상황 4. WireGuard 서버에 연결되지만 연결이 불안정한 경우 {#situation-4-the-wireguard-server-is-connected-but-the-connection-is-not-stable}

??? "다음 단계를 따르세요"

    아래 단계에 따라 문제를 해결하세요. 각 단계를 수행한 후 문제가 해결되었는지 확인하세요. 문제가 해결되면 나머지 단계는 건너뛰어도 됩니다.

    1. VPN 클라이언트 장치에서 MTU를 **1420**에서 더 작은 값(예: 1380)으로 변경하세요.
    2. 기본 라우터에 VPN 패스스루 기능이 있으면 활성화하세요.
    3. 다음 단계에 따라 GL.iNet 라우터의 DNS 서버를 수동으로 설정해 보세요.
        1. 웹 브라우저에 GL.iNet 라우터 관리 패널의 URL(예: 192.168.8.1)을 입력하고 로그인하세요.
        2. 왼쪽 사이드바에서 **Network** > **DNS**를 클릭하세요.
        3. Mode에서 **Manual DNS**를 선택하세요.
        4. **DNS Server 1**에서 **Google Public DNS**를 선택하세요.
        5. **Apply**를 클릭하세요.

## 상황 5. WireGuard 서버가 갑자기 작동하지 않는 경우 {#situation-5-the-wireguard-server-suddenly-stopped-working}

??? "다음 단계를 따르세요"

    아래의 가능한 원인별 단계를 따르고 문제가 해결되었는지 확인하세요. 문제가 해결되면 이 섹션의 나머지 단계는 건너뛰어도 됩니다.

    **가능한 원인 1: WireGuard 서버가 설치된 장소에 정전이 발생했을 수 있습니다.**

    상황 1의 해결 단계를 따르거나 [GoodCloud](../interface_guide/cloud.md)를 통해 WireGuard 서버가 여전히 온라인 상태인지 확인하세요. GoodCloud는 이전에 라우터를 연결해 둔 경우에 사용할 수 있습니다.

    **가능한 원인 2: 동적 DNS(DDNS)를 활성화하지 않았습니다.**

    IP 주소가 동적 주소인 경우(대부분 이에 해당합니다) DDNS를 활성화해야 합니다. [DDNS를 활성화](https://www.youtube.com/watch?v=qLEj9zoiYRs&t=26s)하고 나머지 단계에 따라 WireGuard 서버를 다시 설정하세요.

    **가능한 원인 3: 알 수 없는 이유로 포트 포워딩이 작동하지 않게 되었습니다.**

    다른 포트로 [포트 포워딩을 다시 설정](../tutorials/how_to_set_up_port_forwarding.md)하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
