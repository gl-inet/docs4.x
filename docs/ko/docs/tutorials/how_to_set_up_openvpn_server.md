# GL.iNet 라우터에서 OpenVPN 서버 설정 방법 {#how-to-set-up-openvpn-server-on-glinet-routers}

이 튜토리얼에서는 GL.iNet 라우터에서 OpenVPN 서버를 설정하는 방법을 설명합니다. VPN 서버를 사용하면 원격으로 집 또는 사무실 네트워크에 안전하게 연결할 수 있습니다. GL.iNet 라우터를 사용하면 몇 분 안에 OpenVPN 서버를 설정할 수 있습니다.

!!! note "시작하기 전에 다음 요구 사항을 충족하는지 확인하세요"
    
    - **공인 IP 주소**

        OpenVPN 서버를 설정하려면 공인 IP 주소가 필요합니다. 공인 IP 주소가 있는지 확인하려면 [공인 IP 주소가 있는지 확인](how_to_check_if_isp_assigns_you_a_public_ip_address.md)을 참고하세요.

    - **포트 포워딩**

        GL.iNet 라우터가 기본 라우터 뒤에 연결되어 있는 경우 포트 포워딩이 필요합니다. 설정 방법은 [기본 라우터에서 포트 포워딩 설정](how_to_set_up_port_forwarding.md)을 참고하세요.

## 1. 라우터에 로그인 {#1-log-in-to-your-router}

웹 브라우저를 열고 라우터의 웹 관리 패널(기본 IP: 192.168.8.1)에 접속하세요. 관리자 비밀번호로 로그인하세요.

![로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/router-login.png){class="glboxshadow"}

## 2. 동적 DNS 활성화(선택 사항) {#2-enable-dynamic-dns-optional}

OpenVPN 서버를 설정하려면 일반적으로 **고정 공인 IP 주소**가 필요합니다. 고정 공인 IP 주소는 다른 장치가 VPN 서버에 액세스할 수 있는 고정 엔드포인트를 제공합니다.

그러나 고정 공인 IP 주소가 없고 대신 동적 공인 IP 주소를 사용하는 경우에는 GL.iNet 라우터에서 **Dynamic DNS (DDNS)**를 활성화해야 할 수 있습니다. 이렇게 하면 공인 IP 주소가 동적으로 변경되더라도 OpenVPN 서버에 지속적으로 연결할 수 있습니다.

Dynamic DNS를 활성화하려면 다음 단계를 따르세요.

1. 라우터의 웹 관리 패널에서 **APPLICATIONS** -> **Dynamic DNS**로 이동하세요.

2. **Enable DDNS**를 켜고 **Terms of Service & Privacy Policy**를 읽고 동의한 다음 **Apply**를 클릭하세요.

    ![적용](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/dynamic-dns-click-apply.png){class="glboxshadow" width=600}

## 3. 구성 파일 다운로드 {#3-download-configuration-file}

1. 라우터의 웹 관리 패널에서 **VPN** -> **OpenVPN Server**로 이동하세요.

2. **Generate Configuration**을 클릭하세요.

3. 기본 설정을 그대로 유지한 다음 **Export Client Configuration**을 클릭하세요.

    ![내보내기 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/click-export-client-configuration.png){class="glboxshadow"}

4. 이전에 **Dynamic DNS**를 설정한 경우 팝업 창에서 **Use DDNS Domain** 스위치를 켜세요.

5. **Download**를 클릭한 다음 파일을 저장하세요.

6. **OpenVPN Server** 페이지 상단에서 **Start**를 클릭하세요.

    ![시작 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/openvpn-server-click-start.png){class="glboxshadow"}

??? "(선택 사항) VPN 서버의 로컬 네트워크에 액세스하려면 다음 설정을 활성화하세요:"
    
    **펌웨어 v4.7 이하**:

    1. 왼쪽 사이드바에서 **VPN** -> **VPN Dashboard**를 클릭하세요.

    2. 옵션 아이콘을 클릭하세요.

    3. **Remote Access LAN** 스위치를 켜세요.

    4. **Apply**를 클릭하세요.

        ![원격 LAN 액세스](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/toggle-enable-remote-access-lan.png){class="glboxshadow"}

    **펌웨어 v4.8 이상**:

    1. 왼쪽 사이드바에서 **VPN** -> **OpenVPN Server**를 클릭하세요.

    2. 오른쪽 위에서 **Options**를 클릭하세요.

    3. **Allow Remote Access to the LAN Subnet** 스위치를 켜세요.

    4. **Apply**를 클릭하세요.

        ![원격 LAN 액세스](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/enable-remote-access-lan-4.9.png){class="glboxshadow"}

## 4. OpenVPN 서버에 연결 {#4-connect-to-openvpn-server}

OpenVPN 서버에 연결하려면 OpenVPN 클라이언트가 필요합니다. 아래 방법 중 하나로 설정할 수 있습니다.

??? "방법 1: 타사 OpenVPN 클라이언트 앱(OpenVPN 클라이언트 설정을 지원하는 추가 라우터가 없는 경우 사용)"

    이 튜토리얼에서는 OpenVPN Inc.가 개발한 공식 앱인 **OpenVPN Connect** 앱을 예로 사용합니다.

    1. 다른 장치에서 OpenVPN 서버의 네트워크가 아닌 다른 Wi-Fi 네트워크에 연결하세요(모바일 장치를 사용하는 경우 셀룰러 네트워크에 연결하세요).

    2. 앞서 다운로드한 구성 파일을 이메일 등으로 장치에 보내고 장치에 다운로드하세요.

    3. 장치의 운영 체제에 맞는 **OpenVPN Connect**를 다운로드하세요.

        * [Windows](https://openvpn.net/client/)
        * [Mac](https://openvpn.net/client/)
        * [Android](https://play.google.com/store/apps/details?id=net.openvpn.openvpn&hl=en&gl=US&pli=1)
        * [iOS](https://apps.apple.com/us/app/openvpn-connect-openvpn-app/id590379981)
        * [Linux](https://openvpn.net/client/)

    4. 앱에서 이용 약관을 읽은 다음 **Agree**를 선택하세요.

    5. **Upload File**을 선택하세요.

        ![파일 업로드](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-upload-file.png){class="glboxshadow"}

    6. **Browse**를 선택한 다음 이전에 다운로드한 구성 파일을 선택하세요.

    7. **OK**를 클릭하세요.

        ![확인](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-ok.png){class="glboxshadow"}

    8. **Connect** -> **OK** -> **Allow**를 선택하세요.

        VPN 프로필 상단에 "Connected"라는 단어가 표시됩니다.

        ![연결 상태](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/connected-status.png){class="glboxshadow"}

??? "방법 2: OpenVPN 클라이언트 설정을 지원하는 라우터"

    OpenVPN 클라이언트 수동 구성을 지원하는 라우터를 사용할 수 있습니다. 이 튜토리얼에서는 GL.iNet의 여행용 라우터 [Beryl AX (GL-MT3000)](../user_guide/gl-mt3000/index.md){target="_blank"}를 예로 사용합니다.

    1. Beryl AX를 OpenVPN 서버 네트워크가 아닌 다른 네트워크(예: 휴대폰 핫스팟 또는 다른 Wi-Fi 네트워크)에 연결하고, 다른 장치(예: 컴퓨터 또는 모바일 장치)를 Wi-Fi 또는 이더넷을 통해 Beryl AX에 연결하세요.

        이 예에서는 Beryl AX에 연결된 노트북을 사용합니다.

    2. 노트북에서 웹 브라우저를 열고 주소 표시줄에 Beryl AX의 IP 주소(예: 192.168.8.1)를 입력하세요. 그런 다음 관리자 비밀번호로 로그인하세요.

    3. Beryl AX 웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하고 오른쪽 위에서 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요. 그런 다음 **Add Manually**를 클릭하세요.

        ![수동 추가 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload1.png){class="glboxshadow"}

    4. 이 그룹의 이름을 만들고 구성 파일을 업로드하세요.

        ![파일 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload2.png){class="glboxshadow"}

        파일이 성공적으로 업로드되면 **Apply**를 클릭하세요.

        ![적용](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload3.png){class="glboxshadow"}

    5. 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결을 설정하세요.

        ![클라이언트 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_start.png){class="glboxshadow"}

        약 1분 정도 기다리세요. 상태 표시기가 녹색으로 바뀌면 VPN 연결이 성공한 것입니다.
 
        ![OpenVPN 클라이언트 연결됨](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_connected.png){class="glboxshadow"}

## 5. VPN 연결 확인 {#5-verify-vpn-connection}

웹 브라우저를 열고 IP 주소와 위치를 검색하세요. 표시된 IP 주소와 위치가 인터넷 서비스 제공업체의 IP 주소와 위치가 아니라 VPN 서버의 IP 주소와 위치와 일치하면 VPN 연결이 성공한 것입니다.

---

아직 궁금한 점이 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
