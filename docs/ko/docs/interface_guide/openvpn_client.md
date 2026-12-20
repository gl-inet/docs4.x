# GL.iNet 라우터에서 OpenVPN 클라이언트 설정 {#set-up-openvpn-client-on-glinet-routers}

OpenVPN은 가상 사설망 기술을 사용하여 안전한 사이트 간 또는 지점 간 연결을 설정하는 오픈 소스 VPN 프로토콜입니다.

GL.iNet 라우터에서 OpenVPN 클라이언트를 설정하려면 다음 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

시작하기 전에 OpenVPN 수동 구성을 지원하는 VPN 서비스 제공업체의 유효한 구독이 있는지 확인하세요. GL.iNet과 호환되는 OpenVPN 제공업체를 확인하려면 [여기](https://www.gl-inet.com/solutions/vpn/){target="_blank"}를 클릭하세요.

일반적으로 먼저 구독 중인 VPN 서비스 제공업체의 공식 웹사이트에서 구성 파일을 다운로드한 다음 라우터에 업로드하여 OpenVPN 클라이언트로 설정합니다. 구성 파일을 구하는 방법을 모르는 경우 [이 링크](#get-configuration-files-from-openvpn-service-providers)를 참조하거나 제공업체의 지원팀에 문의하세요.

웹 관리 패널 또는 [모바일 앱](../faq/mobile_app.md)을 통해 OpenVPN 클라이언트를 설정할 수 있습니다. 아래에서는 웹 관리 패널을 통한 설정 방법을 설명합니다.

---

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하고 오른쪽 상단의 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요.

NordVPN 구독이 있으면 **NordVPN**을 클릭하여 로그인하세요. 그 외의 경우에는 **Add Manually**를 클릭하여 OpenVPN 구성 파일을 업로드하세요.

![OpenVPN 클라이언트](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

## NordVPN 설정 {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"}은 속도와 보안으로 널리 사용되는 온라인 VPN 서비스입니다.

GL.iNet 라우터의 관리 패널에는 NordVPN 빠른 설정 기능이 통합되어 있습니다. 라우터의 웹 관리 패널이나 모바일 앱에 NordVPN Dashboard에서 얻은 계정 자격 증명을 입력하면 모든 NordVPN 서버의 구성 파일을 온라인으로 가져올 수 있어 파일을 수동으로 업로드할 필요가 없습니다.

1. [여기](https://my.nordaccount.com/){target="_blank"}에서 NordVPN 웹 계정에 로그인하세요.

    ![NordVPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_login.png){class="glboxshadow"}

    로그인한 후 Nord Dashboard의 왼쪽 메뉴에서 **NordVPN**을 클릭하고 **Set up NordVPN manually**를 클릭하세요.

    ![NordVPN 수동 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_setup_manually.png){class="glboxshadow"}

    **service credentials**를 찾을 수 있습니다. 먼저 이메일을 인증하여 자격 증명을 확인한 다음 나중에 사용할 수 있도록 복사하세요.

    ![NordVPN 서비스 자격 증명](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_service_credentials.jpg){class="glboxshadow"}

2. 라우터의 웹 관리 패널에 로그인하세요. 펌웨어 v4.9 이상에서는 **VPN** -> **VPN Client Profile**로 이동하고 오른쪽 상단의 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요. 그런 다음 **NordVPN**을 클릭하세요.

    1단계에서 얻은 **service credentials**를 입력하고 **Save and Continue**를 클릭하세요(참고: 서비스 자격 증명은 로그인 계정의 이메일과 비밀번호가 **아닙니다**).

    ![NordVPN 서비스 자격 증명 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn1.png){class="glboxshadow"}

3. 프로토콜을 선택하고 위치별 최대 서버 수를 설정한 다음 위치를 선택하세요. **Show only selected item**을 선택하여 선택한 위치만 확인할 수도 있습니다. 그런 다음 **Apply**를 클릭하세요.

    ![NordVPN 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn2.png){class="glboxshadow"}

    구성 파일이 다운로드됩니다.

    ![NordVPN 구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn3.png){class="glboxshadow"}

4. 연결을 시작하세요.

    원하는 서버를 선택하고 오른쪽의 점 3개 아이콘을 클릭하여 연결을 시작하세요.

    ![NordVPN 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn4.png){class="glboxshadow"}

5. 연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![NordVPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn5.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

6. 서버를 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수 또는 종료로 인한 연결 실패를 방지할 수 있습니다.

    ![NordVPN 서버 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn6.png){class="glboxshadow"}

7. 구성을 삭제하세요.

    오른쪽의 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 다음 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![NordVPN 구성 전체 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn7.png){class="glboxshadow"}

8. 인증 정보를 수정하세요.

    오른쪽의 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하세요.

    ![NordVPN 자격 증명 편집 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn8-1.png){class="glboxshadow"}

    여기에서 NordVPN 서비스 자격 증명을 편집할 수 있습니다.

    ![NordVPN 자격 증명 편집 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nordvpn8-2.png){class="glboxshadow"}

9. 로그아웃하세요.

    오른쪽의 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 NordVPN 계정에서 로그아웃하세요.

    ![로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/logout.png){class="glboxshadow"}

## OpenVPN 클라이언트 수동 설정(다른 제공업체) {#set-up-openvpn-client-manually-for-other-providers}

OpenVPN 서비스 제공업체가 관리 패널에 통합되어 있지 않은 경우 먼저 구독 중인 제공업체의 공식 웹사이트에서 구성 파일을 받으세요. 그런 다음 라우터에 업로드하여 OpenVPN 클라이언트를 설정하세요.

다음 단계에서는 [PIA (Private Internet Access)](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}를 예로 사용합니다.

1. PIA 공식 웹사이트에서 구성 파일을 다운로드하세요.

2. 라우터의 웹 관리 패널에 로그인하세요. 펌웨어 v4.9 이상에서는 **VPN** -> **VPN Client Profile**로 이동하고 오른쪽 상단의 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요. 그런 다음 **Add Manually**를 클릭하세요.

    ![수동 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/manual1.png){class="glboxshadow"}

3. 왼쪽 사이드바에 그룹이 생성됩니다.

    ![새 그룹 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/manual2.png){class="glboxshadow"}

4. 그룹을 알아보기 쉬운 이름으로 지정하세요(예: private internet access).

    ![새 그룹 이름 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/manual3.png){class="glboxshadow"}

5. OpenVPN 구성 파일을 업로드하세요. 필요한 경우 자격 증명을 입력하고 **Apply**를 클릭하세요.

    ![파일 수동 업로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/manual4.png){class="glboxshadow"}

    - 인증에 사용하는 자격 증명 유형은 4가지입니다.

        1. 인증 없음.

        2. 사용자 이름과 비밀번호만 사용.

        3. 암호 구문만 사용.

        4. 사용자 이름, 비밀번호, 암호 구문 사용.

    업로드된 구성 파일이 표시됩니다.

    ![파일 수동 업로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/manual5.png){class="glboxshadow"}

6. 오른쪽의 점 3개 아이콘을 클릭하여 연결을 시작하세요.

    ![연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/manual6.png){class="glboxshadow"}

7. 연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![OpenVPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/manual7.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

## GL.iNet 라우터에서 OpenVPN 서버 설정 {#set-up-openvpn-server-on-glinet-router}

GL.iNet 라우터가 두 대 있는 경우 한 대는 OpenVPN 서버(공인 IP 필요)로, 다른 한 대는 OpenVPN 클라이언트로 설정할 수 있습니다. 이렇게 하면 타사 VPN 서비스를 구독하지 않고도 자체 VPN 연결을 구성할 수 있습니다.

OpenVPN 서버 설정 방법은 [여기](openvpn_server.md)를 확인하세요.

## OpenVPN 서비스 제공업체에서 구성 파일 받기 {#get-configuration-files-from-openvpn-service-providers}

GL.iNet은 30개 이상의 OpenVPN 서비스 제공업체를 테스트하고 구성 파일을 받는 방법을 문서화했습니다. 구성 파일을 구하는 방법을 모르는 경우 아래 단계를 참조하세요.

구독 중인 서비스 제공업체가 아래 목록에 없으면 해당 제공업체의 지원팀에 추가 지원을 요청하세요.

??? "NordVPN"
    ### NordVPN {#nordvpn}

    [공식 웹사이트](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"}

    1. **NordVPN 계정에 로그인**

        [공식 웹사이트](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"}에 로그인하고 Nord Account Dashboard로 이동하면 서비스 자격 증명을 찾을 수 있습니다.

        ![NordVPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_login.png){class="glboxshadow"}

        Nord 대시보드에 로그인한 후 왼쪽의 NordVPN을 클릭하고 **Set up NordVPN manually**를 클릭하세요.

        ![NordVPN 대시보드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_dashboard.png){class="glboxshadow"}

        ![NordVPN 수동 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_setup_manually.png){class="glboxshadow"}

        **Service credentials**를 찾으세요. 구성 업로드 시 필요할 수 있으므로 복사해 두세요.

        ![NordVPN 서비스 자격 증명](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_service_credentials.jpg){class="glboxshadow"}

    2. **NordVPN 서버 선택 및 구성 파일 다운로드**

        **Server recommendation** 탭으로 이동하세요. 네트워크에 따라 서버를 추천하고 다운로드할 수 있는 프로토콜을 제공합니다. **Get setup configuration**을 클릭하여 계속하세요.

        ![NordVPN 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_config_download.png){class="glboxshadow"}

        팝업 창에서 **OpenVPN** 프로토콜을 선택하고 UDP 또는 TCP 구성을 다운로드하세요.

        ![NordVPN 프로토콜 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/nord_select_protocol.png){class="glboxshadow"}

    모든 서버 구성을 [여기](https://downloads.nordcdn.com/configs/archives/servers/ovpn.zip)에서 다운로드할 수 있습니다.

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

    [참고 링크](https://support.nordvpn.com/Connectivity/Router/1047409122/GL-iNet-setup-with-NordVPN.htm){target="_blank"}

    [모바일 앱](../faq/mobile_app.md)으로 NordVPN을 설정할 수도 있습니다.

??? "AirVPN"
    ### AirVPN {#airvpn}

    [공식 웹사이트](https://airvpn.org/?referred_by=402389){target="_blank"}

    1. AirVPN 계정에 로그인하세요.

        ![AirVPN 클라이언트 세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/airvpn/airvpn1.png){class="glboxshadow"}

    2. 왼쪽에서 Config Generator를 선택한 다음 운영 체제로 Linux를 선택하세요. 그런 다음 원하는 서버를 선택하세요.

        ![OpenVPN 구성 생성기](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/airvpn/airvpn2.png){class="glboxshadow"}

    3. 구성 파일 다운로드 페이지가 표시됩니다.

        ![구성 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/airvpn/airvpn3.png){class="glboxshadow"}

??? "Astrill"
    ### Astrill {#astrill}

    [공식 웹사이트](https://www.astrill.com/a/dik2masnw6ig){target="_blank"}

    [Astrill 공식 안내](https://wiki.astrill.com/Astrill_Setup_Manual:How_to_configure_OpenVPN_with_OpenVPN_application_on_Windows){target="_blank"}에서 인용한 정보입니다.

    1. Astrill OpenVPN 구성 ZIP을 생성하고 다운로드하세요.

        ![Astrill VPN 도구](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/astrillvpn/astrill1.png){class="glboxshadow"}

        ![새 인증서 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/astrillvpn/astrill2.png){class="glboxshadow"}

    2. Description에 OPENVPN_GUI와 같은 설명을 입력하세요.

    3. ADD to my certificates 버튼을 클릭하세요.

        ![새 인증서 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/astrillvpn/astrill3.png){class="glboxshadow"}

    4. OpenVPN 인증서가 추가되면 Download 버튼을 클릭하세요.

        ![인증서 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/astrillvpn/astrill4.png){class="glboxshadow"}

??? "BolehVPN"
    ### BolehVPN {#bolehvpn}

    [공식 웹사이트](https://www.bolehvpn.net/){target="_blank"}

    [Dashboard](https://users.bolehvpn.net/){target="_blank"}에 로그인하여 구성 파일을 다운로드하고 [Linux_iOS inline](https://users.bolehvpn.net/download/inline/6){target="_blank"} 형식을 선택하세요. 다운로드가 완료되면 zip 파일의 압축을 해제하세요.

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

    [참고 링크](https://www.bolehvpn.net/clients-installations/#1487691248224-0c435dba-d612){target="_blank"}

??? "CactusVPN"
    ### CactusVPN {#cactusvpn}

    [공식 웹사이트](https://billing.cactusvpn.com/aff.php?aff=2310){target="_blank"}

    직접 [다운로드](https://www.cactusvpn.com/downloads/){target="_blank"}하세요.

    ![CactusVPN OpenVPN 프로필 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/cactusvpn/cactusvpn1.jpg){class="glboxshadow"}

??? "Cryptostorm"
    ### Cryptostorm {#cryptostorm}

    [공식 웹사이트](https://cryptostorm.is/){target="_blank"}

    직접 [다운로드](https://cryptostorm.is/configs/ecc/){target="_blank"}하세요.

??? "CyberGhost"
    ### CyberGhost {#cyberghost}

    [공식 웹사이트](https://www.cyberghostvpn.com/offer/GLiNet_rem6fdij){target="_blank"}

    [CyberGhost 공식 안내](https://support.cyberghostvpn.com/hc/en-us/articles/213811885-Router-How-to-configure-OpenVPN-for-flashed-DD-WRT-routers){target="_blank"}에서 인용한 정보입니다.

    1. CyberGhost VPN 온라인 계정에 로그인하세요.

        ![로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/cyberghost/cyberghost1.png){class="glboxshadow"}

    2. 왼쪽 메뉴에서 "**VPN**"을 선택한 다음 "**Configure Device**"를 클릭하고 아래 설명에 따라 서버 구성을 생성하세요.

        ![장치 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/cyberghost/cyberghost2.jpg){class="glboxshadow"}

        ![구성 저장](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/cyberghost/cyberghost3.jpg){class="glboxshadow"}

    3. 이제 아래 설명에 따라 서버 구성을 생성하세요.

        * **Protocol** : **OpenVPN**
        * **Country** : 기본 프로토콜 연결은 정확히 하나의 서버에서만 사용할 수 있으므로 인터넷에 접속할 때 사용할 국가를 선택해야 합니다. 해당 국가에서 사용할 서버는 CyberGhost가 자동으로 선택합니다.
        * **Server group** : 사용할 서버 그룹과 OpenVPN 프로토콜(UDP 또는 TCP)을 선택하세요.

        **OpenVPN UDP**는 TCP 버전보다 속도가 빠르지만 경우에 따라 다운로드가 중단될 수 있습니다. 기본 설정입니다.

        **OpenVPN TCP**는 UDP 버전보다 연결이 안정적이지만 속도가 약간 느립니다. 갑작스러운 연결 끊김과 같은 연결 문제가 반복되면 이 버전을 선택하세요.

        원하는 매개변수를 선택한 후 **Save Configuration**으로 저장하세요.

    4. 구성 대시보드에서 생성된 **OpenVPN** 자격 증명을 보려면 **View Configuration**을 누르세요.

        ![구성 보기](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/cyberghost/cyberghost4.png){class="glboxshadow"}

    5. 연결 환경설정을 구성한 후 다음 사항을 확인하세요.

        * **Server Group** : 연결하려는 국가(서버)의 주소입니다(예: '12345-1-ca.cg-dialup.net'). 이 주소는 이전 단계에서 선택한 국가에 따라 달라집니다. 실제로 사용할 개별 서버는 CyberGhost가 자동으로 선택합니다.
        * **Username** : 이 프로토콜 전용으로 생성된 사용자 이름입니다. 일반 CyberGhost 계정의 사용자 이름이 아니며, 수동 구성을 통해 CyberGhost 서버에 인증할 때만 사용됩니다. GL.iNet 라우터에서 OpenVPN을 설정할 때 필요합니다.
        * **Password** : 프로토콜 사용 전용으로 생성된 비밀번호입니다. 일반 CyberGhost 계정의 비밀번호가 아니며, 수동 구성을 통해 CyberGhost 서버에 인증할 때만 사용됩니다. GL.iNet 라우터에서 OpenVPN을 설정할 때 필요합니다.

        완료되면 구성 파일을 다운로드하세요. *Download Configuration*을 클릭하여 컴퓨터에 구성 파일을 다운로드하세요.

        ![구성 저장](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/cyberghost/cyberghost5.png){class="glboxshadow"}

??? "ExpressVPN"
    ### ExpressVPN {#expressvpn}

    [공식 웹사이트](https://go.expressvpn.com/c/4130682/1645813/16063){target="_blank"} | [30일 무료 이용](https://www.expressvpn.com/refer-a-friend/30-days-free?referrer_id=97477587){rel="sponsored" target="_blank"}

    1. [ExpressVPN](https://go.expressvpn.com/c/4130682/1645813/16063){rel="sponsored" target="_blank"} 웹사이트로 이동하고 ExpressVPN 자격 증명으로 로그인하세요.

        ![ExpressVPN 계정 로그인 클릭](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/expressvpn/expressvpn-account-click-sign-in.jpg){target="_blank"}

        이메일로 전송된 **인증 코드를 입력하세요**.

    2. 왼쪽 탐색 모음에서 **Set up your devices**를 클릭하세요.

        ![ExpressVPN 장치 설정의 추가 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/expressvpn/set_up_your_devices_more.png){class="glboxshadow"}

    3. **Applications** 아래에서 **Advanced setup**을 펼치고 **Manual Configuration**을 클릭하세요.

        ![ExpressVPN 장치 설정의 수동 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/expressvpn/set_up_your_devices_manual_configuration.png){class="glboxshadow"}

    4. **username**, **password**, **OpenVPN 구성 파일** 목록이 표시됩니다.

        ![ExpressVPN 설정 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/expressvpn/setup_info.png){class="glboxshadow"}

        원하는 위치를 클릭하여 .ovpn 파일을 다운로드하세요.

        **이 브라우저 창을 열어 두세요**. 나중에 설정할 때 이 정보가 필요합니다.

    [참고 링크](https://www.expressvpn.com/support/vpn-setup/manual-config-for-linux-with-openvpn/#download){rel="sponsored" target="_blank"}

??? "FastestVPN"
    ### FastestVPN {#fastestvpn}

    [공식 웹사이트](https://go.fastestvpn.com/affiliate/pap?a_aid=5ffd2a3e9d687){target="_blank"}

    [여기](https://support.fastestvpn.com/download/fastestvpn_ovpn/)에서 OpenVPN TCP 및 UDP용 FastestVPN 구성 파일(ZIP 파일)을 다운로드하세요.

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

    [참고 링크](https://support.fastestvpn.com/tutorials/routers/gl-inet/openvpn){target="_blank"}

??? "FinchVPN"
    ### FinchVPN {#finchvpn}

    [공식 웹사이트](https://www.finchvpn.com/){target="_blank"}

    1. FinchVPN 계정에 로그인하세요.

        ![FinchVPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/finchvpn/finchvpn1.jpg){class="glboxshadow"}

    2. Download 페이지로 이동하고 FinchVPN OpenVPN Config 아래의 Download를 클릭하세요.

        ![FinchVPN 다운로드 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/finchvpn/finchvpn2.jpg){class="glboxshadow"}

    3. Linux를 선택하세요.

        ![FinchVPN](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/finchvpn/finchvpn3.jpg){class="glboxshadow"}

    4. 원하는 프로토콜을 선택하세요. 일반적으로 첫 번째 옵션인 **Port 8484 over UDP**를 선택할 수 있습니다.

        ![FinchVPN](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/finchvpn/finchvpn4.jpg){class="glboxshadow"}

    5. 파일을 다운로드하기 전에 사용자 이름과 비밀번호를 포함하는 확인란을 선택하세요.

        ![FinchVPN](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/finchvpn/finchvpn5.jpg){class="glboxshadow"}

??? "HideIPVPN"
    ### HideIPVPN {#hideipvpn}

    [공식 웹사이트](https://www.hideipvpn.com/){target="_blank"}

    1. HideIPVPN 계정에 로그인하세요.

    2. 왼쪽의 Package로 이동하여 자신의 패키지를 클릭하고 활성 상태인지 확인하세요.

        ![HideIPVPN 클라이언트 영역](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/hideipvpn/package.jpg){class="glboxshadow"}

    3. VPN 탭의 VPN Login Details에 사용자 이름과 비밀번호가 있습니다. OpenVPN 연결 시 로그인에 사용하는 정보입니다.

        ![HideIPVPN 클라이언트 영역](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/hideipvpn/vpn_username_password.jpg){class="glboxshadow"}

    4. 아래로 스크롤하여 OpenVPN 구성 파일을 다운로드하세요.

        ![HideIPVPN 클라이언트 영역](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/hideipvpn/openvpn_config_files.jpg){class="glboxshadow"}

??? "Hide.me VPN"
    ### Hide.me VPN {#hideme-vpn}

    [공식 웹사이트](https://hide.me/?friend=glinet){target="_blank"}

    1. Hide.me 계정에 로그인하고 왼쪽에서 Server Locations를 찾으세요.

    2. Windows용 OpenVPN Configuration을 다운로드하세요.

        ![Hide.me VPN 대시보드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/hideme/hideme_dashboard.jpg){class="glboxshadow"}

??? "Hotspot Shield"
    ### Hotspot Shield {#hotspot-shield}

    [공식 웹사이트](https://trk.aclktrkr.com/aff_c?offer_id=59&aff_id=3722){target="_blank"}

    **참고: Hotspot Shield 라우터 구성 파일은 더 이상 제공되거나 지원되지 않습니다. 아래 단계는 해당 파일이 아직 설치되어 있는 사용자를 위한 기존 사용 안내입니다.**

    1. [https://www.hotspotshield.com/](https://www.hotspotshield.com/){target="_blank"}으로 이동하여 Account를 클릭하세요. 로그인을 요청하면 로그인하세요.

        ![Hotspot Shield 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/hotspot_shield/hotspotshield_front_page.png){class="glboxshadow"}

    2. [https://app.hotspotshield.com/app/hotspotshield/router](https://app.hotspotshield.com/app/hotspotshield/router){target="_blank"}로 이동하세요.

        Select location 드롭다운에서 라우터가 사용할 가상 위치를 선택하세요. 그런 다음 "Download file"을 클릭하세요. 구성 파일(config.ovpn)이 컴퓨터에 다운로드됩니다. 라우터에서 OpenVPN 클라이언트를 설정할 때 사용자 이름과 비밀번호를 입력해야 합니다.

        ![Hotspot Shield 라우터 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/hotspot_shield/link_router.png){class="glboxshadow"}

    [참고 링크](https://support.hotspotshield.com/hc/en-us/articles/360038538012-How-do-I-install-Hotspot-Shield-on-my-GL-iNet-router){target="_blank"}

??? "IPVANISH"
    ### IPVANISH {#ipvanish}

    [공식 웹사이트](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

    - [여기](https://configs.ipvanish.com/configs/configs.zip)에서 모든 서버의 구성 파일을 다운로드할 수 있습니다. 모든 서버 구성 파일(.ovpn)과 인증서 파일(.crt)이 포함되어 있습니다. 일부 모델에서는 .zip 파일이 다소 클 수 있으므로 사용하지 않을 서버의 구성(.ovpn)을 삭제하세요.

        ![IPVANISH 전체 OpenVPN 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/ipvanish/ipvanish_all_openvpn_configs.png){class="glboxshadow"}

    - [여기](https://www.ipvanish.com/software/configs/){target="_blank"}에서 개별 서버 구성 파일을 다운로드할 수도 있지만 **ca.ipvanish.com.crt**도 다운로드해야 합니다. 라우터에 업로드하기 전에 **ca.ipvanish.com.crt**와 .ovpn 구성 파일을 .zip 파일로 압축해야 합니다.

        ![IPVANISH OpenVPN 구성 파일과 인증서 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/ipvanish/ipvanish_openvpn_config_file_with_certificate_file.png){class="glboxshadow"}

    [참고 링크](https://support.ipvanish.com/hc/en-us/articles/360001329813-Android-OpenVPN-Setup){target="_blank"}

??? "IVACY"
    ### IVACY {#ivacy}

    [공식 웹사이트](https://billing.ivacy.com/page/22852){target="_blank"}

    Ivacy를 사용하여 OpenVPN 클라이언트를 설정하려면 다음이 필요합니다.

    - "Download Configuration" 안내에 표시되는 OpenVPN 수동 구성용 사용자 이름
     ![Ivacy OpenVPN 사용자 이름](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/ivacy-username.png){class="glboxshadow"}
    - 비밀번호(Ivacy 계정에 로그인할 때 사용하는 비밀번호와 동일)
    - OpenVPN 구성 파일

    [참고 링크](https://support.ivacy.com/setup_guide/how-to-setup-ivacy-on-gl-inet-router/){target="_blank"}

??? "IVPN"
    ### IVPN {#ivpn}

    [공식 웹사이트](https://www.ivpn.net/){target="_blank"}

    1. [OpenVPN 구성 파일](https://www.ivpn.net/releases/config/ivpn-openvpn-config.zip)을 다운로드하세요.

    2. [IVPN Client Area](https://www.ivpn.net/clientarea/login){target="_blank"}에서 Account ID를 찾으세요.

    3. 구성 파일을 Add a New OpenVPN Configuration으로 끌어다 놓으면 User Name과 Password를 입력하라는 메시지가 표시됩니다. User Name에는 **ivpn**으로 시작하는 Account ID를 입력하세요. 비밀번호는 **ivpn**과 같이 임의의 값을 사용할 수 있습니다.

        ![GL.iNet 라우터에서 IVPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/ivpn/ivpn_set_up_openvpn_client.png){class="glboxshadow"}

    [참고 링크](https://www.ivpn.net/setup/gnu-linux-terminal.html){target="_blank"}

??? "OVPN"
    ### OVPN {#ovpn}

    [공식 웹사이트](https://www.ovpn.com/en?ref=glinet){target="_blank"}

    로그인한 다음 아래 메뉴를 클릭하면 OpenVPN 구성 파일을 쉽게 받을 수 있습니다.

    ![OVPN 구성 파일 받기](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/ovpn/get_ovpn_configuration_files.jpg){class="glboxshadow"}

    서버를 선택하고 다운로드하세요.

    ![OVPN OpenVPN 구성 파일 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/ovpn/download_configuration_files.jpg){class="glboxshadow"}

    사용자 이름과 비밀번호는 OVPN 로그인에 사용하는 정보와 동일합니다.

??? "OysterVPN"
    ### OysterVPN {#oystervpn}

    [공식 웹사이트](https://go.oystervpn.net?a_aid=glinet){target="_blank"}

    1. [OysterVPN 서버 목록 페이지](https://support.oystervpn.com/server-list/){target="_blank"}에 접속하고 **Download .ovpn file**을 클릭하여 구성 파일을 다운로드하세요.

        ![OysterVPN .ovpn 파일 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/oystervpn/download_ovpn_file.png){class="glboxshadow"}

    2. OpenVPN 연결용 사용자 이름과 비밀번호는 OysterVPN 로그인에 사용하는 정보와 동일합니다.

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

??? "PIA (Private Internet Access)"
    ### PIA {#pia}

    [공식 웹사이트](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

    직접 [다운로드](https://www.privateinternetaccess.com/openvpn/openvpn.zip)하세요.

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

??? "PrivadoVPN"
    ### PrivadoVPN {#privadovpn}

    [공식 웹사이트](https://privadovpn.com/#a_aid=GLINET){target="_blank"}

    로그인하면 **Download VPN Configuration**을 쉽게 찾을 수 있습니다.

    ![PrivadoVPN OpenVPN 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/privadovpn/privadovpn_openvpn_configuration.png){class="glboxshadow"}

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

??? "PrivateVPN"
    ### PrivateVPN {#privatevpn}

    [공식 웹사이트](https://affiliate.privatevpn.com/scripts/click.php?a_aid=5e3a511658bc3){target="_blank"}

    직접 [다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/privatevpn/PrivateVPN-TUN.zip){target="_blank"}하세요.

    공식 다운로드 링크는 [여기](https://privatevpn.com/client/PrivateVPN-TUN.zip)입니다. 라우터로 가져올 때 발생하는 버그는 압축 파일 내부의 파일 이름에 포함된 특수 문자 'Bogotá'와 관련되어 있습니다. GL.iNet은 파일 이름을 변경하여 위의 다운로드 링크로 제공하고 있습니다. 이 버그는 향후 버전에서 수정할 예정입니다.

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

??? "Proton VPN"
    ### Proton VPN {#proton-vpn}

    [공식 웹사이트](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"}

    **Proton VPN은 WireGuard 서비스를 제공하며, WireGuard 사용을 권장합니다. [여기](wireguard_client.md)를 확인하세요**.

    1. [Proton VPN](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"} 계정에 로그인하세요.

    2. 왼쪽의 **Download**를 클릭하세요.

    3. Router 플랫폼, 프로토콜 등을 선택한 다음 원하는 국가를 찾아 구성 파일을 다운로드하세요.

        ![Proton VPN OpenVPN 구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/protonvpn/proton_openvpn_configuration_file.jpg){class="glboxshadow"}

    4. OpenVPN 연결용 자격 증명은 Proton 웹사이트 대시보드 로그인용 자격 증명과 다릅니다. **Account -> OpenVPN/IKEv2 username**에서 확인할 수 있습니다.

        ![Proton VPN OpenVPN 자격 증명](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/protonvpn/protonvpn_openvpn_credential.jpg){class="glboxshadow"}

??? "PureVPN"
    ### PureVPN {#purevpn}

    [공식 웹사이트](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

    PureVPN을 사용하여 OpenVPN 클라이언트를 설정하려면 OpenVPN 사용자 이름, 비밀번호 및 구성 파일이 필요합니다. PureVPN 계정에서 찾을 수 있습니다.

    1. [PureVPN 계정에 로그인하세요.](https://my.purevpn.com/){target="_blank"}
    2. 왼쪽 사이드바에서 **Subscriptions**를 클릭하세요.
    3. 아래로 스크롤하여 OpenVPN 사용자 이름과 비밀번호를 찾으세요.
        ![PureVPN 사용자 이름 및 비밀번호](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/purevpn-vpn-username-vpn-password.png){class="glboxshadow"}
    4. 왼쪽 사이드바에서 **Manual Configuration**을 클릭하세요.
    5. VPN 위치를 선택하고 **Download**를 클릭하여 구성 파일을 다운로드하세요.

    [참고 링크](https://support.purevpn.com/openvpn-files){target="_blank"}

    PureVPN의 [전용 IP](https://www.purevpn.com/dedicated-ip){target="_blank"} 기능에는 PPTP가 필요하므로 GL.iNet 라우터는 이 기능을 지원하지 않습니다.

??? "SaferVPN"
    ### SaferVPN {#safervpn}

    [공식 웹사이트](https://safervpn.com/?a_aid=563){target="_blank"}

    [여기](https://support.safervpn.com/hc/en-us/articles/360035425314-What-are-SaferVPN-s-OpenVPN-configuration-ovpn-files-for-manual-setup){target="_blank"}를 클릭하여 구성 파일을 직접 다운로드하세요.

    ![SaferVPN OpenVPN 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/safervpn/safervpn1.png){class="glboxshadow"}

??? "StarVPN"
    ### StarVPN {#starvpn}

    [공식 웹사이트](https://www.starvpn.com/dashboard/aff.php?aff=91){target="_blank"}

    StarVPN은 OpenVPN 및 WireGuard 프로토콜을 사용하는 VPN 서비스를 제공합니다. WireGuard가 일반적으로 OpenVPN보다 빠르므로 WireGuard를 권장합니다. [여기](wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)를 확인하세요.

    OpenVPN 프로토콜을 사용하려면 아래 단계에 따라 구성 파일을 다운로드하세요.

    1. **StarVPN 계정 등록**

        [요금제](https://www.starvpn.com/#pricing){target="_blank"} 옵션을 확인하고 필요에 맞는 VPN 요금제를 선택하세요. 결제 시 등록하거나 [여기](https://www.starvpn.com/dashboard/register.php){target="_blank"}에서 직접 등록할 수 있습니다.

    2. **OpenVPN 구성 다운로드**

        StarVPN 회원 영역의 [대시보드](https://www.starvpn.com/dashboard){target="_blank"}에 로그인하세요. 대시보드에서 **VPN Configuration** 섹션을 찾아 **OpenVPN Config**를 클릭하세요. OVPN 사용자 이름과 비밀번호를 복사하세요. 파일을 GL.iNet 라우터에 업로드할 때 인증을 위해 이 자격 증명이 필요합니다.

        ![StarVPN OVPN 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/starvpn/ovpnconfigdl.png){class="glboxshadow"}

        UDP 또는 TCP를 선택하고 구성 파일을 다운로드하세요.

        ![UDP 또는 TCP 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/starvpn/udp_tcp.png){class="glboxshadow"}

    3. **구성 파일 편집**

        일부 GL.iNet 라우터는 IPv6를 지원하지 않습니다. 호환성 및 연결 문제를 방지하려면 .ovpn 구성 파일을 열고 아래와 같이 IPv6 관련 내용을 삭제하세요.

        ![IPv6 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/starvpn/remove_ipv6.png){class="glboxshadow"}

??? "StreamVPN"
    ### StreamVPN {#streamvpn}

    [공식 웹사이트](https://billing.streamvpn.com/account/signup?aff_t=aaf341756f7b94ed3f040f78292b80f1db1adf3318eacb87dd9c4ad4e08fde11a%3A2%3A%7Bs%3A6%3A%22aff_id%22%3Bs%3A6%3A%22645311%22%3Bs%3A6%3A%22off_id%22%3Bi%3A10%3B%7D){target="_blank"}

    1. [StreamVPN](https://billing.streamvpn.com/account/signup?aff_t=aaf341756f7b94ed3f040f78292b80f1db1adf3318eacb87dd9c4ad4e08fde11a%3A2%3A%7Bs%3A6%3A%22aff_id%22%3Bs%3A6%3A%22645311%22%3Bs%3A6%3A%22off_id%22%3Bi%3A10%3B%7D){target="_blank"} 계정으로 로그인하면 구독 정보를 확인할 수 있습니다. **Install & Guides**를 클릭하세요.

        ![StreamVPN 구독 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/streamvpn/streamvpn_subscription.png){class="glboxshadow"}

    2. **VPN Router**를 클릭하면 `StreamVPN.zip`이라는 .zip 압축 파일이 다운로드됩니다.

        ![StreamVPN 안내의 VPN 라우터](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/streamvpn/streamvpn_guide_router.png){class="glboxshadow"}

    **참고:** 파일 이름에 "Primary"가 포함된 구성 파일만 작동합니다.

??? "StrongVPN"
    ### StrongVPN {#strongvpn}

    [공식 웹사이트](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"}

    1. [StrongVPN](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"} 계정으로 로그인하면 VPN Accounts Summary를 확인할 수 있습니다. **Account Setup Instructions**를 클릭하세요.

        ![StrongVPN 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/strongvpn/strong_vpn_setup_01.jpg){class="glboxshadow"}

    2. Manual setup 섹션을 찾아 안내에 따라 구성을 받으세요.

        ![StrongVPN 구성 받기](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/strongvpn/strong_vpn_setup_02.jpg){class="glboxshadow"}

??? "Surfshark"
    ### Surfshark {#surfshark}

    [공식 웹사이트](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

    1. **로그인 정보 확인**

        Surfshark 서비스 자격 증명은 이메일 주소와 비밀번호로 구성된 Surfshark 계정 자격 증명과 다릅니다. 라우터에서 수동 OpenVPN 구성 방식으로 VPN에 연결하려면 Surfshark 서비스 자격 증명이 필요합니다.

        [공식 웹사이트](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}에 로그인하고 [이 페이지](https://my.surfshark.com/vpn/manual-setup/router){target="_blank"}로 이동하면 수동 연결에 필요한 모든 정보를 찾을 수 있습니다.

        ![Surfshark 서비스 자격 증명](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/surfshark/surfshark_service_credential.png){class="glboxshadow"}

    2. **Surfshark 서버 선택**

        **Locations** 탭을 선택하면 모든 Surfshark 서버가 표시됩니다.

        ![Surfshark 위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/surfshark/surfshark_locations.png){class="glboxshadow"}

        TCP 또는 UDP를 선택하라는 메시지가 표시됩니다. 차이점을 확인하려면 [여기](../faq/openvpn_tcp_udp.md)를 클릭하세요.

        ![Surfshark TCP 및 UDP](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/surfshark/surfshark_udp_tcp.png){class="glboxshadow" width="400"}


    모든 구성을 [여기](https://api.surfshark.com/v1/server/configurations)에서 직접 다운로드할 수 있습니다.

    팁: zip 파일이 너무 커서 업로드할 수 없으면 .zip 파일에서 일부 .ovpn 파일을 삭제하거나 단일 .ovpn 파일을 업로드하세요.

    [참고 링크](https://support.surfshark.com/hc/en-us/articles/360011856259-How-to-set-up-Surfshark-on-GL-iNet-router-3-x-firmware-){target="_blank"}

??? "VPN.AC"
    ### VPN.AC {#vpnac}

    [공식 웹사이트](https://vpn.ac/aff.php?aff=1424){target="_blank"}

    [다운로드](https://vpn.ac/ovpn/)하세요.

    <img class="glboxshadow" alt="VPN.AC 구성 다운로드" src="https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpn.ac/vpn.ac1.png" />

??? "VPNGate"
    ### VPNGate {#vpngate}

    [공식 웹사이트](https://www.vpngate.net/en/){target="_blank"}

    [VPN Gate 웹사이트](https://www.vpngate.net/en/)에는 서버 위치별로 OpenVPN 구성 파일이 나열되어 있습니다.

    1. **OpenVPN** 열에서 OpenVPN Config file을 클릭하세요.

        ![VPNGate 서버 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpngate/vpngate1.png){class="glboxshadow"}

    2. 다운로드 페이지가 표시됩니다.

        ![VPNGate 다운로드 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpngate/vpngate2.png){class="glboxshadow"}

??? "VPN Safe"
    ### VPN Safe {#vpn-safe}

    [공식 웹사이트](https://secure.vpnsafe.net/aff.php?aff=6){target="_blank"}

    1. **VPN Safe Dashboard**에 로그인하고 사용 중인 활성 VPN 서비스를 클릭하세요.

        ![VPN Safe 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnsafe/vpnsafe1.png){class="glboxshadow"}

    2. Product Details에서 아래로 스크롤하여 **OpenVPN Configuration**을 찾으세요.

        ![VPN Safe 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnsafe/vpnsafe2.png){class="glboxshadow"}

        ![VPN Safe 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnsafe/vpnsafe3.png){class="glboxshadow"}

    3. 모든 UDP/TCP 구성을 다운로드하려면 **UDP Configs**(권장) 또는 **TCP Configs**를 클릭하여 ZIP 파일을 받으세요. 압축을 해제하면 사용 가능한 모든 구성 파일을 얻을 수 있습니다.

        ![VPN Safe 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnsafe/vpnsafe4.jpg){class="glboxshadow"}

    4. 사용 가능한 모든 UDP/TCP 서버를 보려면 **UDP Servers**(권장) 또는 **TCP Servers**를 클릭하여 URL 목록을 확인하세요.

        ![VPN Safe 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnsafe/vpnsafe5.jpg){class="glboxshadow"}

    5. 개별 UDP/TCP 구성을 다운로드하려면 드롭다운 목록에서 연결할 서버를 선택한 다음 **Download UDP/TCP Config**를 클릭하세요.

        ![VPN Safe 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnsafe/vpnsafe6.jpg){class="glboxshadow"}

        ![VPN Safe 7](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnsafe/vpnsafe7.jpg){class="glboxshadow"}

??? "VPN Unlimited(KeepSolid)"
    ### VPN Unlimited(KeepSolid) {#vpn-unlimitedkeepsolid}

    [공식 웹사이트](https://www.vpnunlimited.com/){target="_blank"}

    [VPN Unlimited 공식 안내](https://www.vpnunlimitedapp.com/en/info/manuals/how-to-manually-create-vpn-conf){target="_blank"}에서 인용한 정보입니다.

    먼저 User Office에 로그인하고 VPN Unlimited 서비스의 Manage를 누른 다음 아래의 간단한 단계를 따르세요.

    1. 장치를 선택하세요.

        목록에서 장치를 선택하거나 새 장치를 생성하세요. 무료 슬롯이 더 이상 없으면 기존 장치를 삭제하거나 추가 슬롯을 구매하세요.

        ![VPN Unlimited OpenVPN 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnunlimited/keepsolid1.png){class="glboxshadow"}

    2. 원하는 서버 위치를 선택하세요.

        VPN Unlimited는 400개 이상의 다양한 서버를 70개 이상의 위치에서 제공합니다. 이 예시에서는 Germany를 선택합니다.

    3. VPN 프로토콜을 선택하세요.

        OpenVPN 프로토콜을 선택하세요.

        ![VPN Unlimited 프로토콜 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnunlimited/keepsolid2.png){class="glboxshadow"}

    4. 구성을 생성하세요.

        Generate를 누르면 VPN 연결 설정에 필요한 모든 데이터를 얻을 수 있습니다.

        ![VPN Unlimited 구성 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/vpnunlimited/keepsolid3.png){class="glboxshadow"}

??? "VyprVPN"
    ### VyprVPN {#vyprvpn}

    VyprVPN은 다음 페이지에서 OpenVPN 파일을 제공합니다. [OpenVPN 파일은 어디에서 찾을 수 있나요? – VyprVPN 지원](https://support.vyprvpn.com/hc/en-us/articles/360038096131-Where-can-I-find-the-OpenVPN-files-){target="_blank"}

    제공된 zip 파일에는 .ovpn 파일이 들어 있는 두 개의 폴더가 있습니다. 하나는 OpenVPN160이고 다른 하나는 OpenVPN256입니다. zip 파일에서 OpenVPN160 폴더를 삭제한 다음 평소와 같이 GL.iNet 라우터에 업로드하세요.

??? "Windscribe"
    ### Windscribe {#windscribe}

    [공식 웹사이트](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

    1. [여기](https://windscribe.com/login?auth_required){target="_blank"}에서 Windscribe 회원 계정에 로그인한 다음 [OpenVPN Config Generator](https://windscribe.com/getconfig/openvpn){target="_blank"}에 접속하세요.

    2. 사용할 서버 위치, 프로토콜(UDP/TCP), 포트(예: 1194), OpenVPN 버전(가급적 최신 버전)을 선택하고 **Download Config**를 클릭하세요. 그러면 확장자가 ".ovpn"인 파일이 로컬 장치에 다운로드됩니다.

        ![Windscribe OpenVPN 구성 생성기](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/windscribe/ovpn-config-generator.png){class="glboxshadow"}

    3. 같은 페이지에서 **Get Credentials** 버튼을 클릭하세요. 해당 자격 증명이 표시되며, 나중에 라우터의 웹 관리 패널에서 구성 파일을 라우터에 업로드할 때 인증에 사용합니다. 자격 증명을 복사하거나 이 웹페이지를 열어 두세요.

    4. 그런 다음 [이 가이드](../interface_guide/openvpn_client.md#set-up-openvpn-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "ZoogVPN"
    ### ZoogVPN {#zoogvpn}

    [공식 웹사이트](https://zoogvpn.com/pricing?ref=xrsyzx){target="_blank"}

    [공식 웹사이트](https://zoogvpn.com/pricing?ref=xrsyzx){target="_blank"}에 로그인한 다음 [OpenVPN 구성 파일 페이지](https://app.zoogvpn.com/setup/configuration-files){target="_blank"}에 접속하면 모든 서버를 찾을 수 있습니다. TCP 열 또는 UDP 열에서 구성 파일을 다운로드하세요.

    ![ZoogVPN OpenVPN 구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_client/zoogvpn/zoogvpn_openvpn_config_files.png)

    그런 다음 [GL.iNet 라우터에서 OpenVPN 클라이언트 설정 가이드](#set-up-openvpn-client-manually-for-other-providers)를 따르세요. 사용자 이름과 비밀번호는 ZoogVPN 웹사이트 로그인에 사용하는 정보와 동일합니다.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
