# 서버에서 OpenVPN 클라이언트의 LAN에 액세스하는 방법 {#how-to-access-openvpn-client-lan-side-from-server}

이 튜토리얼에서는 OpenVPN 서버 측에서 OpenVPN 클라이언트의 LAN 서브넷에 있는 장치(NAS, IP 카메라 등)에 액세스하는 방법을 설명합니다.

## 네트워크 구성 {#topology}

아래 그림에서 GL-AXT1800은 OpenVPN 서버이고, GL-MT2500은 해당 서버에 연결된 OpenVPN 클라이언트입니다. 서버 측에서 GL-MT2500의 LAN에 있는 장치(NAS 또는 하위 라우터인 GL-MT3000 등)에 액세스할 수 있습니다.

![OpenVPN 서버와 클라이언트 LAN의 네트워크 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/ovpnlantop.jpg){class="glboxshadow"}

## 1. 서버에 라우팅 규칙 추가 {#1-add-route-rule-on-server}

??? "펌웨어 v4.7 이하"

    <u>OpenVPN 서버</u>의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard** -> **VPN Server**로 이동하세요.

    오른쪽의 라우팅 아이콘을 클릭하여 라우팅 규칙 설정으로 이동하세요.

    ![펌웨어 4.7의 OpenVPN 서버 라우팅 규칙 메뉴](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.7-ovpn-route-rule-1.jpg){class="glboxshadow"}

    팝업 창 오른쪽의 **Add Route Rule** 버튼을 클릭하고 액세스할 서브넷을 입력하세요.

    ![펌웨어 4.7의 라우팅 규칙 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.7-ovpn-route-rule-2.png){class="glboxshadow"}

    예를 들어 OpenVPN 클라이언트 GL-MT2500의 LAN 서브넷이 **192.168.48.0/24**이면 Target Address는 **192.168.48.0/24**입니다.

    Gateway는 OpenVPN 서버가 이 OpenVPN 클라이언트에 할당한 Client IP입니다. 여기서는 Gateway를 **10.8.0.1**로 설정한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.7의 대상 주소와 게이트웨이 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.7-ovpn-route-rule-3.jpg){class="glboxshadow"}

    참고: LAN 서브넷에 액세스해야 하는 OpenVPN 클라이언트가 여러 개이면 라우팅 규칙을 설정하기 전에 [이 문서](reserve_fixed_IP_for_ovpn_client.md)를 참고하여 각 OpenVPN 클라이언트의 Client IP를 예약하세요.

??? "펌웨어 v4.8 이상"

    <u>OpenVPN 서버</u>의 웹 관리 패널에 로그인하고 **VPN** -> **OpenVPN Server**로 이동하세요.

    **Route Rules** 탭을 클릭한 다음 오른쪽의 **Add Route Rule** 버튼을 클릭하세요.

    ![펌웨어 4.8의 OpenVPN 서버 라우팅 규칙 탭](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.8-ovpn-route-rule-1.png){class="glboxshadow"}

    팝업 창에 액세스할 서브넷을 입력하세요.

    ![펌웨어 4.8의 라우팅 규칙 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.8-ovpn-route-rule-2.png){class="glboxshadow"}

    예를 들어 OpenVPN 클라이언트 GL-MT2500의 LAN 서브넷이 **192.168.48.0/24**이면 Target Address는 **192.168.48.0/24**입니다.

    Gateway는 OpenVPN 서버가 이 OpenVPN 클라이언트에 할당한 Client IP입니다. 여기서는 Gateway를 **10.8.0.2**로 설정한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.8의 대상 주소와 게이트웨이 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.8-ovpn-route-rule-3.jpg){class="glboxshadow"}

    참고: LAN 서브넷에 액세스해야 하는 OpenVPN 클라이언트가 여러 개이면 라우팅 규칙을 설정하기 전에 [이 문서](reserve_fixed_IP_for_ovpn_client.md)를 참고하여 각 OpenVPN 클라이언트의 Client IP를 예약하세요.

## 2. 클라이언트 LAN에 대한 원격 액세스 허용 {#2-allow-remote-access-to-client-lan}

??? "펌웨어 v4.7 이하"

    <u>OpenVPN 클라이언트</u>의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard** -> **VPN Client**로 이동하세요.

    톱니바퀴 아이콘을 클릭하여 클라이언트 옵션으로 이동하세요.

    ![펌웨어 4.7의 OpenVPN 클라이언트 옵션](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.7-client-options.png){class="glboxshadow"}

    팝업 창에서 **Remote Access LAN**을 활성화한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.7의 LAN 원격 액세스 허용](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.7-allow-remote-access-lan.jpg){class="glboxshadow"}

??? "펌웨어 v4.8"

    <u>OpenVPN 클라이언트</u>의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요.

    VPN 터널의 왼쪽 위에 있는 톱니바퀴 아이콘을 클릭하여 터널 옵션으로 이동하세요.

    ![펌웨어 4.8의 OpenVPN 클라이언트 터널 옵션](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.8-client-tunnel-options.png){class="glboxshadow"}

    팝업 창에서 **Allow Remote Access the LAN Subnet**을 활성화한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.8의 LAN 서브넷 원격 액세스 허용](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.8-allow-remote-access-lan.png){class="glboxshadow"}

??? "펌웨어 v4.9 이상"

    <u>OpenVPN 클라이언트</u>의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요.

    터널 그룹의 톱니바퀴 아이콘을 클릭하고 **Options**를 선택하세요.

    ![펌웨어 4.9의 터널 옵션](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.9-tunnel-options.png){class="glboxshadow"}

    팝업 창에서 **Allow Remote Access the LAN Subnet**을 활성화한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.9의 LAN 서브넷 원격 액세스 허용](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/4.9-allow-remote-access-lan.png){class="glboxshadow" width=600}


## 3. 연결 테스트 {#3-test-connection}

IP 주소가 **192.168.48.211**인 GL-MT3000(OpenVPN 클라이언트의 LAN에 있는 장치)에 액세스하는 예시입니다.

OpenVPN 서버에 연결된 장치에서 GL-MT3000의 IP 주소 **192.168.48.211**로 ping을 보내세요. 이 IP 주소는 OpenVPN 클라이언트(GL-MT2500)가 자신의 LAN에 있는 GL-MT3000에 할당한 주소입니다.

ping에 성공하면 설정이 올바른 것입니다. 다만 이 장치 또는 OpenVPN 클라이언트의 LAN 서브넷에 있는 다른 장치의 서비스에 액세스할 수 있는지는 각 장치의 방화벽 설정과 서비스 구성에 따라서도 달라집니다.

![클라이언트 LAN 장치에 대한 ping 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/openvpn_server-access_client_lan_side/ping-test.jpg){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
