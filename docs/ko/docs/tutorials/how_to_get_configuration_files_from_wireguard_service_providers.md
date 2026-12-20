# WireGuard 서비스 제공업체에서 구성 파일 받기 {#how-to-get-configuration-files-from-wireguard-service-providers}

??? "AzireVPN"
    ### AzireVPN {#azirevpn}

    [공식 웹사이트](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"}

    1. [AzireVPN 공식 웹사이트](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"}에 접속하여 로그인한 다음, [WireGuard 구성 생성기](https://www.azirevpn.com/cfg/wireguard){target="_blank"}에 접속하세요.

        ![AzireVPN WireGuard 구성 생성기](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/azirevpn/azirevpn_wireguard_generator.png){class="glboxshadow"}

    2. IP 옵션에서 **IPv4**를 선택한 다음 **Download Configuration**을 클릭하세요.

        ![AzireVPN WireGuard 구성 생성기의 IP 옵션](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/azirevpn/azirevpn_wireguard_generator_ip.png){class="glboxshadow"}

    3. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-azirevpn)에 따라 계속 진행하세요.

    4. [모바일 앱](../faq/mobile_app.md)을 사용하여 AzireVPN을 설정할 수도 있습니다.

??? "Hide.me VPN"
    ### Hide.me VPN {#hideme-vpn}

    [공식 웹사이트](https://hide.me/?friend=glinet){target="_blank"}

    Hide.me VPN은 GL.iNet 라우터에서 자사의 WireGuard 서비스를 간편하게 사용할 수 있는 방법을 제공합니다.

    1. [SSH](https://docs.gl-inet.com/router/en/3/tutorials/ssh/){target="_blank"}로 라우터에 접속하세요.

    2. 아래 설치 URL이 포함된 명령을 복사하여 터미널에 붙여 넣고 Enter 키를 누르세요. (마우스 오른쪽 버튼을 클릭하면 붙여 넣을 수 있습니다.)

        `curl -fsSL https://raw.githubusercontent.com/eventure/hide.client.routers/master/glinet_v4/hidemevpn | sh -s install`

    3. 설치가 시작되고 사용자 이름과 비밀번호를 입력하라는 메시지가 표시됩니다. 비밀번호를 입력하거나 붙여 넣어도 터미널에는 아무 변화가 표시되지 않습니다. 입력을 마친 후 Enter 키를 누르세요.

    4. 완료한 후 웹 관리 패널로 이동하면 구성 파일이 이미 포함된 hide.me VPN 그룹이 생성되어 있습니다. 다른 구성 파일과 같은 방법으로 연결하세요.

    **참고:** Hide.me VPN 구성 파일의 키는 연결할 때마다 새로 생성되며 연결을 해제하면 무효화됩니다. 따라서 이 구성 파일을 다른 기기로 복사해도 정상적으로 연결할 수 없습니다.

    참고 자료: [라우터용 hide.me VPN - GitHub](https://github.com/eventure/hide.client.routers){target="_blank"}

??? "Mullvad"
    ### Mullvad {#mullvad}

    [공식 웹사이트](https://mullvad.net/){target="_blank"}

    1. [Mullvad 공식 웹사이트](https://mullvad.net/){target="_blank"}에 접속하여 로그인한 다음, [WireGuard 구성 파일 생성기](https://mullvad.net/en/account/#/wireguard-config){target="_blank"}에 접속하세요.

    2. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-mullvad)에 따라 계속 진행하세요.

    3. [모바일 앱](../faq/mobile_app.md)을 사용하여 Mullvad를 설정할 수도 있습니다.

??? "PIA (Private Internet Access)"
    ### PIA (Private Internet Access) {#pia-private-internet-access}

    [공식 웹사이트](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

    PIA 웹사이트에서는 WireGuard 구성 파일을 다운로드할 수 없습니다. [모바일 앱](../faq/mobile_app.md)을 사용하여 PIA VPN을 설정하세요.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/Fc7NTdQ9QFo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

??? "PureVPN"
    ### PureVPN {#purevpn}

    [공식 웹사이트](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

    [이 가이드](https://support.purevpn.com/router/how-to-setup-purevpn-on-glinet-router){target="_blank"} 또는 아래 단계에 따라 PureVPN 구성 파일을 수동으로 받으세요.

    1. 계정으로 [PureVPN 회원 영역](https://my.puremember.com/){target="_blank"}에 로그인하세요. 로그인한 후 왼쪽 메뉴에서 **Manual Configuration**을 클릭하세요.

        ![PureVPN 수동 구성 단계 1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-1.png){class="glboxshadow"}

    2. 원하는 도시를 선택하고 오른쪽의 **Download**를 클릭하세요.

        ![PureVPN 수동 구성 단계 2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-2.png){class="glboxshadow"}

    3. 팝업 창에서 프로토콜로 **WireGuard**를 선택하세요.

        ![PureVPN 수동 구성 단계 3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-3.png){class="glboxshadow"}

    4. 기기 유형으로 **Linux**를 선택한 다음 **Generate Configuration**을 클릭하세요. 구성 파일이 로컬 기기에 다운로드됩니다.

        ![PureVPN 수동 구성 단계 4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-4.png){class="glboxshadow"}

        **참고**: WireGuard 구성은 30분 후에 만료됩니다. 유효 기간 내에 연결을 활성화하세요. 그렇지 않으면 새 구성을 생성해야 합니다.

    5. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 설정을 완료하세요.

    참고 자료: [GL.iNet 라우터에서 PureVPN 설정하기](https://support.purevpn.com/router/how-to-setup-purevpn-on-glinet-router){target="_blank"}

??? "Surfshark"
    ### Surfshark {#surfshark}

    [공식 웹사이트](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

    1. [Surfshark](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}를 사용 중이라면 로그인한 다음 [이 페이지](https://my.surfshark.com/vpn/manual-setup/router){target="_blank"}로 이동하여 **Router**를 클릭하고 **WireGuard**를 선택하세요.

        ![Surfshark WireGuard 수동 설정 단계 1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_1.png){class="glboxshadow"}

    2. 다음 창에서 **I don't have a key pair**를 선택하세요.

        ![Surfshark WireGuard 수동 설정 단계 2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_2.png){class="glboxshadow"}

    3. **Generate a new key pair**를 선택하세요.

        ![Surfshark WireGuard 수동 설정 단계 3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_3.png){class="glboxshadow"}

    4. 키가 생성되면 **Choose a location**을 선택하세요.

        ![Surfshark WireGuard 수동 설정 단계 4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_4.png){class="glboxshadow"}

    5. 마지막으로 설정할 위치를 선택하고 해당 위치 옆의 **download** 버튼을 클릭하세요. 구성 파일을 다운로드할 수 있습니다.

        ![Surfshark WireGuard 수동 설정 단계 5](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_5.png){class="glboxshadow"}

    6. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-surfshark)에 따라 계속 진행하세요.

??? "Windscribe"
    ### Windscribe {#windscribe}

    [공식 웹사이트](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

    1. [여기](https://windscribe.com/login?auth_required){target="_blank"}에서 Windscribe 회원 계정에 로그인한 다음, [WireGuard 구성 생성기](https://windscribe.com/getconfig/wireguard){target="_blank"}에 접속하세요.

    2. 사용할 서버 위치와 포트를 선택한 다음 **Download Config**를 클릭하세요.

        ![Windscribe WireGuard 구성 생성기](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/windscribe/windscribe_01.jpg){class="glboxshadow"}

    3. [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "X-VPN"
    ### X-VPN {#x-vpn}

    [공식 웹사이트](https://xvpn.io/go?aff_id=nk5bu995){target="_blank"}

    펌웨어 v4.11부터 GL.iNet 라우터에 X-VPN이 통합되어 있습니다.

    라우터가 펌웨어 v4.11 이상을 실행 중이라면 로그인 토큰을 사용하여 GL.iNet 웹 관리 패널에서 X-VPN에 직접 로그인할 수 있습니다. 자세한 내용은 [여기](../interface_guide/wireguard_client.md#set-up-x-vpn)를 확인하세요.

    라우터의 펌웨어가 v4.11보다 이전 버전이거나 X-VPN 구성 파일을 수동으로 다운로드하려면 아래 단계를 따르세요.

    1. X-VPN에 [로그인](https://xvpn.io/login){target="_blank"}한 다음 **VPN** -> **VPN on Router**로 이동하세요.

        ![X-VPN WireGuard 구성 페이지](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn1.png){class="glboxshadow"}

    2. 오른쪽에서 **Step 1**을 찾아 프로토콜로 **WireGuard**를 선택하세요.

        ![X-VPN WireGuard 프로토콜 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn2.png){class="glboxshadow"}

    3. **Step 2**에서 원하는 **Region** 및 **State/City**를 선택한 다음 **Search** 버튼을 클릭하세요.

        ![X-VPN WireGuard 서버 검색](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn3.png){class="glboxshadow"}

    4. 검색 결과에서 다운로드 버튼을 클릭하여 원하는 서버의 구성 파일을 받으세요.

    그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "AirVPN"
    ### AirVPN {#airvpn}

    [공식 웹사이트](https://airvpn.org/?referred_by=402389){target="_blank"}

    1. [AirVPN](https://airvpn.org/?referred_by=402389){target="_blank"}을 사용 중이라면 웹사이트에 로그인한 다음 [Client Area](https://airvpn.org/client/){target="_blank"}로 이동하여 [Config Generator](https://airvpn.org/generator/){target="_blank"}를 클릭하세요.

        ![AirVPN 구성 생성기](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_config_generator.png){class="glboxshadow" width="400"}

    2. Config Generator 페이지의 Protocols 영역에서 WireGuard를 선택하세요.

        ![AirVPN 프로토콜 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_protocols.png){class="glboxshadow" width="600"}

    3. 서버를 선택한 다음 페이지 끝까지 아래로 스크롤하여 **Generate** 버튼을 클릭하세요. 구성 파일이 다운로드됩니다.

        ![AirVPN 서버 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_select_server.png){class="glboxshadow" width="600"}

    4. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "Amnezia"
    ### Amnezia {#amnezia}

    [공식 웹사이트](https://amnezia.org/){target="_blank"}

    GL.iNet 라우터에서 Amnezia VPN을 설정하려면 AmneziaWG 프로토콜 지원이 필요합니다. 라우터가 펌웨어 v4.9 이상을 실행 중인지 확인한 다음 아래 단계를 따르세요.

    1. 유효한 **Subscription Key**를 사용하여 [Amnezia Premium 대시보드](https://cp.amnezia.org/en/login){target="_blank"}에 로그인하세요.

        ![Amnezia 로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia1.png){class="glboxshadow"}

    2. Amnezia 대시보드에서 **Connection Assets** -> **Configuration Files**로 이동하세요. 오른쪽의 **Open**을 클릭하세요.

        ![Amnezia 구성 파일 메뉴](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia2.png){class="glboxshadow"}

    3. VPN 서버가 위치한 국가를 선택한 다음 오른쪽의 다운로드 버튼을 클릭하세요.

        ![Amnezia VPN 서버 국가 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia3.png){class="glboxshadow"}

    4. 팝업 창에서 접속 출발지 국가(현재 위치한 국가)를 선택하고 **Yes**를 클릭하여 해당 구성 파일을 기기에 다운로드하세요.

        ![Amnezia 접속 출발지 국가 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia4.png){class="glboxshadow"}

    5. [WireGuard 클라이언트 수동 설정 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 구성 파일을 업로드하고 연결하세요.

??? "Astrill"
    ### Astrill {#astrill}

    [공식 웹사이트](https://www.astrill.com/a/dik2masnw6ig){target="_blank"}

    [Astrill](https://www.astrill.com/a/dik2masnw6ig){target="_blank"}을 사용 중이라면 로그인한 다음 [이 페이지](https://www.astrill.com/member-zone/tools/wireguard-configuration){target="_blank"}에 접속하여 WireGuard 구성을 생성하세요.

    그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "IVPN"
    ### IVPN {#ivpn}

    [공식 웹사이트](https://www.ivpn.net/){target="_blank"}

    [IVPN](https://www.ivpn.net/){target="_blank"}을 사용 중이라면 WireGuard 구성을 수동으로 생성해야 합니다. 사용 중인 운영 체제에 해당하는 가이드를 따르세요.

    [Windows](https://www.ivpn.net/setup/windows-10-wireguard/){target="_blank"}, [macOS](https://www.ivpn.net/setup/macos-wireguard/){target="_blank"}, [Linux](https://www.ivpn.net/setup/linux-wireguard/){target="_blank"}

    그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "NVPN"
    ### NVPN {#nvpn}

    [공식 웹사이트](https://www.nvpn.net/){target="_blank"}

    [여기의 가이드](https://support.nvpn.net/Knowledgebase/Article/View/428/0/how-to-use-our-wireguard#windows){target="_blank"}에 따라 구성을 생성하세요.

    그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "OVPN"
    ### OVPN {#ovpn}

    [공식 웹사이트](https://www.ovpn.com/en?ref=glinet){target="_blank"}

    1. [www.ovpn.com](https://www.ovpn.com/en?ref=glinet){target="_blank"}에 로그인한 다음 아래 메뉴를 찾아 WireGuard 구성 파일을 받으세요.

        ![OVPN 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/get_wireguard_configuration_files.jpg){class="glboxshadow"}

    2. **Generate WireGuard keys**를 클릭하고 원하는 서버를 선택한 다음 구성을 다운로드하세요.

        ![OVPN WireGuard 키 생성](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/download_wireguard_configuration_files.jpg){class="glboxshadow"}

    3. 텍스트 편집기로 구성 파일을 열고 내용을 복사하세요.

        구성에 IPv6 주소가 포함되어 있을 수 있습니다. 호환성 및 연결 문제를 방지하려면 .conf 파일을 열고 IPv6 주소를 제거하세요. 아래 그림에서 강조 표시된 부분이 IPv6 관련 내용입니다.

        ![WireGuard 구성에서 IPv6 관련 내용 제거](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/remove_wireguard_ipv6_content.jpg){class="glboxshadow"}

    4. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

    5. [모바일 앱](../faq/mobile_app.md)을 사용하여 OVPN을 설정할 수도 있습니다.

??? "PrivateVPN"
    ### PrivateVPN {#privatevpn}

    [공식 웹사이트](https://affiliate.privatevpn.com/scripts/click.php?a_aid=5e3a511658bc3){target="_blank"}

    1. 로그인한 다음 [Control panel](https://privatevpn.com/control-panel){target="_blank"}에 접속하세요.

        ![PrivateVPN 제어판](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_1.jpg){class="glboxshadow"}

    2. 서버를 선택하세요.

        ![PrivateVPN 서버 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_2.jpg){class="glboxshadow"}

    3. **GENERATE CONFIG**를 클릭한 다음 구성을 복사하세요.

        ![PrivateVPN 구성 생성](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_3.jpg){class="glboxshadow"}

    4. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "PrivadoVPN"
    ### PrivadoVPN {#privadovpn}

    [공식 웹사이트](https://privadovpn.com/#a_aid=GLINET){target="_blank"}

    PrivadoVPN 웹사이트에 접속하여 로그인하세요.

    대시보드에서 Manual Configuration 영역을 찾아 WireGuard를 클릭하세요. 연결할 서버를 선택한 다음 Download Configuration을 클릭하세요.

    ![PrivadoVPN WireGuard 수동 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privadovpn/privadovpn_wireguard_manual_configuration.png){class="glboxshadow"}

    ![PrivadoVPN WireGuard 수동 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privadovpn/privadovpn_wireguard_manual_configuration_download.png){class="glboxshadow"}

    그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "Proton VPN"
    ### Proton VPN {#proton-vpn}

    [공식 웹사이트](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"}

    [Proton VPN](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"}을 사용 중이라면 [여기의 가이드](https://protonvpn.com/support/wireguard-configurations/){target="_blank"}에 따라 WireGuard 구성 파일을 생성하세요.

    그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "SpiderVPN"
    ### SpiderVPN {#spidervpn}

    [공식 웹사이트](https://spidervpn.org/#a_aid=5ddfa0372e7ff){target="_blank"}

    1. [www.spidervpn.org](https://spidervpn.org/#a_aid=5ddfa0372e7ff)에 로그인한 다음 VPN 구성을 받을 수 있는 영역을 찾으세요. 안내된 단계에 따라 구성을 받으세요.

        ![SpiderVPN 구성 받기](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/spidervpn/spidervpn_config_1.jpg){class="glboxshadow"}

    2. VPN 구성을 다운로드하세요.

        ![SpiderVPN 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/spidervpn/spidervpn_config_2.jpg){class="glboxshadow"}

    3. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "StarVPN"
    ### StarVPN {#starvpn}

    [공식 웹사이트](https://www.starvpn.com/dashboard/aff.php?aff=91){target="_blank"}

    1. **StarVPN 계정 등록**

        [요금제](https://www.starvpn.com/#pricing){target="_blank"} 페이지로 이동하여 필요에 맞는 VPN 요금제를 선택하세요. 결제할 때 등록하거나 [여기](https://www.starvpn.com/dashboard/register.php){target="_blank"}에서 직접 등록할 수 있습니다.

    2. **WireGuard 구성 다운로드**

        StarVPN 회원 영역의 [대시보드](https://www.starvpn.com/dashboard){target="_blank"}에 로그인하세요. **WireGuard Config**를 클릭하여 구성 파일을 다운로드하세요. 각 슬롯에는 고유한 WireGuard 구성 파일이 포함되어 있습니다.

        ![StarVPN WireGuard 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/wgconfigdl.png){class="glboxshadow"}

        **팁**: AmneziaWG 난독화 기술을 사용하려면 **AmneziaWG Config**를 클릭하여 구성 파일을 다운로드하세요. 각 슬롯에는 고유한 AmneziaWG 구성 파일이 포함되어 있습니다.

        ![StarVPN AmneziaWG 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/amneziawgdl.png){class="glboxshadow"}

    3. **구성 파일 편집(선택 사항)**

        구성에 IPv6 주소가 포함되어 있을 수 있습니다. 호환성 및 연결 문제를 방지하려면 아래 그림과 같이 .conf 파일을 열고 IPv6 주소를 제거하세요.

        ![StarVPN WireGuard 구성에서 IPv6 관련 내용 제거](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/remove_ipv6.jpg){class="glboxshadow"}

    4. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 구성 파일을 GL.iNet 라우터에 업로드하세요.

    참고 자료:

    - [GL.iNet 라우터에서 StarVPN으로 WireGuard VPN 설정하기](https://www.starvpn.com/wireguard-setup-on-gl-inet-router/){target="_blank"}
    - [StarVPN으로 AmneziaWG VPN 설정하기](https://www.starvpn.com/amnezia-vpn-setup-with-starvpn){target="_blank"}

??? "StrongVPN"
    ### StrongVPN {#strongvpn}

    [공식 웹사이트](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"}

    1. [StrongVPN](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"}을 사용 중이라면 [https://wg.strongvpn.com](https://wg.strongvpn.com){target="_blank"}에 로그인하세요.

    2. 드롭다운 메뉴에서 위치를 선택하고 **GENERATE**를 클릭한 다음 다운로드한 텍스트 파일을 여세요.

        ![StrongVPN WireGuard 구성 생성기](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/strongvpn/strongvpn_wireguard_configuration_generator.png){class="glboxshadow"}

    3. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

    4. [모바일 앱](../faq/mobile_app.md)을 사용하여 StrongVPN을 설정할 수도 있습니다.

??? "TRUST.ZONE"
    ### TRUST.ZONE {#trustzone}

    [공식 웹사이트](https://trustzonevpn.info/r.php?RID=B-byr1v-MDAxNzE3NjgxMjM4){target="_blank"}

    1. [https://trust.zone/setup](https://trust.zone/setup)에 접속하여 로그인하세요.

    2. WireGuard 영역까지 아래로 스크롤하고 원하는 포트를 선택한 다음 특정 서버의 구성 파일 또는 모든 구성이 포함된 zip 파일을 다운로드하세요.

    3. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "VPN.AC"
    ### VPN.AC {#vpnac}

    [공식 웹사이트](https://vpn.ac/aff.php?aff=1424){target="_blank"}

    1. [VPN.AC](https://vpn.ac/aff.php?aff=1424){target="_blank"}를 사용 중이라면 제어판에 로그인한 다음 "Services" 메뉴에서 WireGuard Manager를 찾으세요.

        ![VPN.AC WireGuard 관리 화면](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnac/vpn.ac_wireguard_manager.jpg){class="glboxshadow"}

    2. 구성을 생성하고 다운로드하세요.

        ![VPN.AC WireGuard 프로필 생성](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnac/vpn.ac_create_wireguard_profiles.jpg){class="glboxshadow"}

    3. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

??? "VPN Safe"
    ### VPN Safe {#vpn-safe}

    [공식 웹사이트](https://secure.vpnsafe.net/aff.php?aff=6){target="_blank"}

    1. **VPN Safe Dashboard**에 로그인한 다음 사용 중인 VPN 서비스를 클릭하세요.

        ![VPN Safe 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe1.jpg){class="glboxshadow"}

    2. Product Details에서 아래로 스크롤하여 **WireGuard Configuration**을 찾으세요.

        ![VPN Safe WireGuard 구성 영역](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe2.jpg){class="glboxshadow"}

    3. VPN Safe WireGuard 구성을 다운로드하는 방법은 필요한 구성 수에 따라 두 가지로 나뉩니다.

        - 구성 하나만 다운로드하려면 드롭다운 목록에서 연결할 서버를 선택한 다음 **Download Config**를 클릭하세요. WireGuard 앱으로 오른쪽의 QR 코드를 스캔하여 빠르게 연결할 수도 있습니다.

            ![VPN Safe 단일 구성 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe3.jpg){class="glboxshadow"}

            ![VPN Safe 단일 구성 다운로드 및 QR 코드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe4.jpg){class="glboxshadow"}

        - 모든 구성을 다운로드하려면 **Download All**을 클릭하여 ZIP 파일을 받으세요. 압축을 풀면 사용 가능한 모든 구성 파일을 확인할 수 있습니다.

            ![VPN Safe 모든 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe5.jpg){class="glboxshadow"}

    4. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

    참고 자료: [GL.iNet 라우터에 VPN Safe WireGuard 구성 추가하기](https://www.youtube.com/watch?v=W-ycLZPeygA&list=PLY3TuHSEidyQ&index=12){target="_blank"}

??? "VPNUK"
    ### VPNUK {#vpnuk}

    [공식 웹사이트](https://www.vpnuk.net/){target="_blank"}

    1. 유효한 VPNUK 사용자 이름과 비밀번호를 사용하여 [WireGuard Config Manager](https://clientcp.vpnuk.info/vpnuk/clients/wireguard_v2.php){target="_blank"}에 로그인하세요.

        ![VPNUK WireGuard 구성 관리자 로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk1.png){class="glboxshadow"}

    2. 하단의 **Add New Config**를 클릭하여 WireGuard® 구성 파일을 생성하세요.

        ![VPNUK 새 구성 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk2.png){class="glboxshadow"}

    3. 시스템이 VPNUK 서버에서 WireGuard® 구성 파일을 가져옵니다. 오른쪽의 **Download** 버튼을 클릭하여 다운로드하세요. WireGuard 앱으로 연결하려면 **QR** 버튼을 클릭하고 앱으로 QR 코드를 스캔하세요.

        ![VPNUK 구성 파일 다운로드 및 QR 코드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk3.png){class="glboxshadow"}

    4. [WireGuard 클라이언트 수동 설정 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 구성 파일을 업로드하고 연결하세요.

    참고 자료: [GL.iNet 라우터에서 WireGuard® VPNUK 설정하기](https://www.vpnuk.net/setup-wireguard-vpn-on-glinet-routers/){target="_blank"}

??? "VPN Unlimited(KeepSolid)"
    ### VPN Unlimited(KeepSolid) {#vpn-unlimitedkeepsolid}

    [공식 웹사이트](https://www.vpnunlimited.com/){target="_blank"}

    1. [VPN Unlimited](https://www.vpnunlimited.com/){target="_blank"}를 사용 중이라면 [User Office](https://my.keepsolid.com/){target="_blank"}에 로그인 > VPN Unlimited® 애플리케이션 선택 > **Manage** 클릭 순서로 진행하세요.

        ![GL.iNet 라우터에서 VPN Unlimited 설정 단계 1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/01.jpg){class="glboxshadow"}

    2. **Device** 아래의 필드를 누르고 **Manually create a new device…** 클릭 > 사용자 지정 이름 설정(예: WireGuard) > **Server**의 적절한 위치 선택 > 드롭다운 메뉴에서 **WireGuard**® 프로토콜 선택 > **Generate** 클릭 순서로 진행하세요.

        ![GL.iNet 라우터에서 VPN Unlimited 설정 단계 2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/02.jpg){class="glboxshadow"}

    3. 그러면 아래에 구성 매개변수가 텍스트 형식으로 표시됩니다.

        ![GL.iNet 라우터에서 VPN Unlimited 설정 단계 3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/03.jpg){class="glboxshadow"}

        아래와 같이 구성을 조합하세요.

        <p>
        [Interface]<br>
        PrivateKey = <i>User Office의 PrivateKey를 붙여 넣으세요</i><br>
        ListenPort = <i>ListenPort 정보를 붙여 넣으세요</i><br>
        Address = <i>Address 정보를 붙여 넣으세요</i><br>
        DNS = <i>User Office의 DNS 정보를 붙여 넣으세요</i><br>
        <br>
        [Peer]<br>
        PublicKey = <i>User Office의 PublicKey를 붙여 넣으세요</i><br>
        PresharedKey = <i>PresharedKey 정보를 붙여 넣으세요</i><br>
        AllowedIPs = <i>AllowedIPs 정보를 붙여 넣으세요</i><br>
        Endpoint = <i>Endpoint 정보를 붙여 넣으세요</i><br>
        </p>

    4. 그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

    참고 자료: [GLiNet 라우터에서 WireGuard 클라이언트 구성하기](https://www.vpnunlimited.com/help/manuals/wireguard-setup-on-glinet-router){target="_blank"}

??? "12VPX"
    ### 12VPX {#12vpx}

    [공식 웹사이트](https://12vpx.com/?aff=1174){target="_blank"}

    [12VPX](https://12vpx.com/?aff=1174){target="_blank"}를 사용 중이라면 로그인한 다음 [이 페이지](https://12vpx.com/setup/wireguard){target="_blank"}에 접속하세요. 모든 서버의 구성을 확인할 수 있습니다.

    그런 다음 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)에 따라 계속 진행하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
