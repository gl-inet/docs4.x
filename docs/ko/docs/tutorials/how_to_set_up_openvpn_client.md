# GL.iNet 라우터에서 OpenVPN 클라이언트 설정 방법 {#how-to-set-up-openvpn-client-on-glinet-routers}

이 튜토리얼에서는 GL.iNet 라우터에서 OpenVPN 클라이언트를 설정하는 방법을 설명합니다.

이 동영상을 시청하거나 아래 단계를 참고하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

시작하기 전에 OpenVPN 수동 구성을 지원하는 VPN 서비스 제공업체의 활성 구독이 있는지 확인하세요. 구성 파일을 받는 방법을 모르는 경우 [이 링크](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers)를 참고하거나 해당 업체의 고객 지원팀에 문의하세요.

다음은 라우터의 웹 관리 패널을 통해 OpenVPN 클라이언트를 설정하는 단계입니다.

1. 라우터에 로그인하세요.

    웹 브라우저를 열고 라우터의 웹 관리 패널(기본 IP: 192.168.8.1)에 접속하세요. 관리자 비밀번호로 로그인하세요.

    ![로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. **VPN** -> **VPN Client Profile**로 이동한 다음 오른쪽 위에서 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요.

    NordVPN을 구독 중인 경우 **NordVPN**을 클릭하여 로그인하세요. 그 외에는 **Add Manually**를 클릭하여 OpenVPN 구성 파일을 업로드하세요.

    ![OpenVPN 클라이언트 초기 화면](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}
    
    구독한 VPN 서비스 제공업체에 따라 아래의 해당 지침을 참고하세요.

    ??? "NordVPN"

        1. **NordVPN**을 클릭하세요.

            ![NordVPN 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. 서비스 자격 증명을 입력한 다음 **Save and Continue**를 클릭하세요.

            참고: NordVPN 웹사이트의 NordVPN Dashboard에서 받은 서비스 자격 증명을 사용하세요. 계정 이메일 주소와 비밀번호를 사용하지 마세요.

            ![NordVPN 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. 연결할 VPN 서버의 위치를 선택한 다음 **Apply**를 클릭하세요. 그러면 구성 파일 목록이 표시됩니다.

            ![NordVPN 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. 연결할 VPN 서버를 선택하고 오른쪽의 점 3개 아이콘을 클릭한 다음 **Start**를 선택하세요.

            ![NordVPN 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "기타 OpenVPN 서비스 제공업체"

        1. **Add Manually**를 클릭하세요.

            ![수동 추가 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. 왼쪽 사이드바에 그룹이 자동으로 생성됩니다. 그룹을 설명하는 이름을 설정한 다음 확인 아이콘을 클릭하세요.

            ![수동 추가 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. VPN 서비스 제공업체가 제공한 구성 파일과 필요한 경우 자격 증명을 다운로드했는지 확인하세요. 구성 파일을 받는 방법을 모르는 경우 [이 링크](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers)를 참고하거나 해당 업체의 고객 지원팀에 문의하세요.
        
        4. 다운로드한 구성 파일을 업로드하세요. 필요한 경우 자격 증명을 입력한 다음 **Apply**를 클릭하세요.

            ![수동 추가 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. 오른쪽의 점 3개 아이콘을 클릭한 다음 **Start**를 클릭하여 연결을 시작하세요.

            ![수동 추가 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. VPN 연결을 확인하세요.

    웹 브라우저를 열고 IP 주소와 위치를 검색하세요. 표시된 IP 주소와 위치가 인터넷 서비스 제공업체의 IP 주소와 위치가 아니라 VPN 서버의 IP 주소와 위치와 일치하면 VPN 연결이 성공한 것입니다.

---

아직 궁금한 점이 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
