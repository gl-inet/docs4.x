# GL.iNet 라우터에서 전용 IP로 NordVPN에 연결하려면 어떻게 해야 하나요? {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

이 문서는 GL.iNet 라우터에서 전용 IP를 사용하는 NordVPN 연결을 설정하는 방법을 설명합니다.

다음 단계에서는 Slate AX (GL-AXT1800)를 예로 사용합니다. 펌웨어 버전에 따라 메뉴가 약간 다를 수 있습니다.

1. Nord 계정에 로그인하고 전용 IP 세부 정보를 확인하세요.

    아래 예시에서 할당된 IP는 **193.32.211.142**이며, 서버는 **United Kingdom 1625**입니다.

    ![NordVPN 전용 IP 정보](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"}으로 이동하여 **United Kingdom 1625**의 구성 파일을 찾으세요. UDP 또는 TCP 구성 파일을 다운로드하세요.

    ![NordVPN 전용 IP 구성 파일 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Nord 계정 페이지로 돌아가 **Manual Setup**으로 이동한 다음 **Set up NordVPN Manually**를 클릭하여 **서비스 자격 증명**을 확인하세요.

    ![NordVPN 수동 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    서비스 자격 증명은 다음과 같습니다.

    ![NordVPN 수동 설정 서비스 자격 증명](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. 라우터의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Client Profile**로 이동한 다음 오른쪽 상단의 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요. 그런 다음 **Add Manually**를 클릭하세요.

    ![수동 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. 왼쪽 사이드바에 그룹이 자동으로 생성됩니다. 원하는 경우 그룹을 알아보기 쉬운 이름으로 설정한 다음 체크 아이콘을 클릭하세요.

    2단계에서 다운로드한 구성 파일을 업로드하고 3단계에서 확인한 서비스 자격 증명을 입력한 다음 **Apply**를 클릭하세요.

    ![구성 파일 업로드](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. 오른쪽의 점 세 개 아이콘을 클릭하고 **Start**를 클릭하여 연결을 시작하세요.

    ![연결 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    연결하기 전에 **VPN Dashboard**로 이동하여 구성 파일을 선택하고 VPN 정책을 설정할 수도 있습니다.

7. 라우터가 NordVPN에 연결되면 브라우저를 열고 [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} 또는 다른 IP 주소 조회 웹사이트를 방문하세요. 현재 IP가 NordVPN의 전용 IP와 일치하면 VPN 연결이 성공한 것입니다.

    ![IP 주소 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
