# 직접 구축한 OpenVPN 연결에서 클라이언트의 고정 IP 예약 방법 {#how-to-reserve-a-fixed-ip-for-openvpn-client-in-a-self-built-openvpn-connection}

이 튜토리얼에서는 서버에 연결하는 OpenVPN 클라이언트의 고정 IP를 예약하는 방법을 설명합니다. 아래 단계를 진행하기 전에 먼저 GL.iNet 라우터를 OpenVPN 서버로 설정하세요.

1. OpenVPN 서버의 웹 관리 패널에 로그인하고 왼쪽 사이드바에서 **VPN** -> **OpenVPN Server**로 이동하세요.

    **Configuration** 탭에서 **IPv4 subnet** 값을 기록하고(아래 이미지에서는 10.8.0.0/24), Authentication Mode를 **Username and Password Only**로 변경하세요.

    ![OpenVPN 서버의 서브넷 및 인증 모드 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/reserve_fixed_ip_for_ovpn_client/ovpn_server_config.png){class="glboxshadow"}

2. **Users** 탭으로 이동하여 아래와 같이 사용자 이름과 비밀번호를 생성하세요.

    ![OpenVPN 서버 사용자 생성](https://static.gl-inet.com/docs/router/en/4/tutorials/reserve_fixed_ip_for_ovpn_client/ovpn_server_users.png){class="glboxshadow"}

3. SSH로 라우터에 로그인한 뒤 다음 명령을 실행하여 OpenVPN 서버 구성 스크립트 파일을 여세요.

    `vi /lib/netifd/proto/openserver.sh`

    열린 파일의 스크립트에 "*client-config-dir /etc/openvpn/ccd*" 줄이 있는지 확인하세요.

    ![클라이언트 구성 디렉터리 설정 줄 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/reserve_fixed_ip_for_ovpn_client/check_config_line.png){class="glboxshadow"}

    없으면 직접 추가한 다음 파일을 저장하고 종료하세요.

4. `/etc/openvpn/`으로 이동하고 `mkdir ccd` 명령으로 ccd 폴더를 추가하세요.

    ![ccd 폴더 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/reserve_fixed_ip_for_ovpn_client/add_ccd_folder.png){class="glboxshadow"}

5. `/etc/openvpn/ccd`로 이동하여 "GLsupport" 파일을 추가하고, `ifconfig-push 10.8.0.10 255.255.255.0`을 입력한 다음 파일을 저장하고 종료하세요.

    `cat GLsupport` 명령으로 내용을 확인하세요.

    ![ifconfig-push 명령이 포함된 GLsupport 파일 내용](https://static.gl-inet.com/docs/router/en/4/tutorials/reserve_fixed_ip_for_ovpn_client/ifconfig-push.png){class="glboxshadow"}

    - GLsupport로 OpenVPN 서버에 연결하면 해당 GLsupport 사용자에게 고정 IP 10.8.0.10이 할당됩니다.

    - "255.255.255.0"은 서브넷 마스크이며, OpenVPN 서버의 서브넷 마스크로 바꿀 수 있습니다.

    **참고**: 여러 OpenVPN 클라이언트에 고정 IP 주소를 할당하려면 2단계에서 여러 사용자 이름과 비밀번호를 생성한 다음 5단계를 반복하세요. user_1, user_2, user_3과 같이 사용자별로 CCD 폴더에 파일을 추가하고, 각 파일에 "ifconfig-push" 명령과 해당 사용자의 고정 IP 및 서브넷 마스크를 입력하세요.

    예: `ifconfig-push 10.8.0.20 255.255.255.0`, `ifconfig-push 10.8.0.30 255.255.255.0`, `ifconfig-push 10.8.0.40 255.255.255.0`

6. 마지막으로 OVPN 클라이언트로 테스트하여 Client Virtual IP (IPv4)가 예약한 IP인지 확인하세요.

    예를 들어 OpenVPN 클라이언트가 GL.iNet 라우터라면, OpenVPN 클라이언트 라우터의 웹 관리 패널에 로그인하고 VPN Dashboard로 이동하여 Client Virtual IP (IPv4)를 확인할 수 있습니다.

    ![펌웨어 v4.7의 OpenVPN 클라이언트 가상 IP 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/reserve_fixed_ip_for_ovpn_client/ovpn_client_test_4.7.png){class="glboxshadow"}
    <small>(펌웨어 v4.7 및 이전 버전의 VPN Dashboard)</small>

    ![펌웨어 v4.8의 OpenVPN 클라이언트 가상 IP 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/reserve_fixed_ip_for_ovpn_client/ovpn_client_test_4.8.png){class="glboxshadow"}
    <small>(펌웨어 v4.8의 VPN Dashboard)</small>

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
