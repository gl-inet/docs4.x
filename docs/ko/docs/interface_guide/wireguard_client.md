# GL.iNet 라우터에서 WireGuard 클라이언트 설정 {#set-up-wireguard-client-on-glinet-routers}

이 페이지의 내용은 펌웨어 v4.7 이상에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택 메뉴에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.7 이상" markdown="1">

- [펌웨어 v4.6 이하](wireguard_client_v4.6.md)

</div>

---

WireGuard®는 최첨단 암호화 기술을 사용하는 매우 간단하면서도 빠른 최신 VPN입니다. IPsec보다 빠르고 간단하며 가볍고 유용하면서도 복잡한 설정의 번거로움을 줄이는 것을 목표로 합니다. 또한 OpenVPN보다 훨씬 높은 성능을 제공하는 것을 지향합니다.

GL.iNet 라우터에서 WireGuard 클라이언트를 설정하려면 다음 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

웹 관리 패널 왼쪽에서 **VPN** -> **VPN Client Profile**로 이동한 후 오른쪽 상단의 **WireGuard** 탭을 선택하세요. 펌웨어 v4.7 또는 v4.8에서는 **VPN** -> **WireGuard Client**로 이동하세요.

GL.iNet 라우터는 다음 VPN 제공업체의 WireGuard 서비스를 기본 지원합니다. 이용 중인 구독이 있다면 아래에서 해당 VPN 제공업체를 선택하여 단계별 안내를 확인하세요.

* [AzireVPN 설정](#set-up-azirevpn)
* [Hide.me 설정](#set-up-hideme)
* [IPVanish 설정](#set-up-ipvanish)
* [Mullvad 설정](#set-up-mullvad)
* [NordVPN 설정](#set-up-nordvpn)
* [PIA (Private Internet Access) 설정](#set-up-pia-private-internet-access)
* [PureVPN 설정](#set-up-purevpn)
* [Surfshark 설정](#set-up-surfshark)
* [Windscribe 설정](#set-up-windscribe)
* [X-VPN 설정](#set-up-x-vpn)

다른 WireGuard 서비스 제공업체를 구독 중이라면 해당 웹사이트에서 구성 파일을 다운로드한 후 라우터에 업로드하여 VPN에 연결하세요. 아래 단계별 안내를 참고하세요.

* [WireGuard 클라이언트 직접 설정(다른 제공업체용)](#set-up-wireguard-client-manually-for-other-providers)

## AzireVPN 설정 {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"}은 개인정보 보호를 중시하는 VPN 서비스로, WireGuard와 같은 안전하고 현대적이며 안정적인 터널을 제공합니다.

웹 관리 패널이나 모바일 앱을 통해 GL.iNet 라우터에서 AzireVPN을 설정하려면 다음 동영상을 시청하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

또는 아래 단계에 따라 웹 관리 패널에서 AzireVPN을 설정하세요.

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **AzireVPN**을 클릭하세요.

1. AzireVPN **Username**과 **Password**(즉, AzireVPN에 로그인할 때 사용하는 자격 증명)를 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![AzireVPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![AzireVPN 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![AzireVPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

3. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![AzireVPN 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. 구독을 갱신하세요.

    **Go Renew**를 클릭하면 구독을 갱신할 수 있는 공식 웹사이트로 이동합니다.

    ![AzireVPN 구독 갱신](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![AzireVPN 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. 인증 정보를 수정하세요.

    필요한 경우 오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![AzireVPN 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 AzireVPN 계정에서 로그아웃하세요.

    ![AzireVPN 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Hide.me 설정 {#set-up-hideme}

[공식 웹사이트](https://hide.me/en/){target="_blank"}

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **Hide.me**를 클릭하세요.

1. Hide.me **Username**과 **Password**(즉, Hide.me에 로그인할 때 사용하는 자격 증명)를 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![Hide.me 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![Hide.me 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![Hide.me 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

3. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![Hide.me 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![Hide.me 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. 인증 정보를 수정하세요.

    필요한 경우 오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![Hide.me 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 Hide.me 계정에서 로그아웃하세요.

    ![Hide.me 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## IPVanish 설정 {#set-up-ipvanish}

[공식 웹사이트](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **IPVanish**를 클릭하세요.

1. IPVanish **Username**과 **Password**(즉, IPVanish에 로그인할 때 사용하는 자격 증명)를 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![IPVanish 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. 서버를 선택하세요.

    연결하려는 서버를 하나 이상 선택하고 **Apply**를 클릭하세요.

    ![IPVanish 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![IPVanish 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![IPVanish 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

4. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![IPVanish 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![IPVanish 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. 인증 정보를 수정하세요.

    필요한 경우 오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![IPVanish 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 IPVanish 계정에서 로그아웃하세요.

    ![IPVanish 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Mullvad 설정 {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"}는 온라인 활동, 신원 및 위치 정보를 비공개로 유지하는 데 도움이 되는 VPN 서비스입니다.

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **Mullvad**를 클릭하세요.

1. Mullvad **Account**(16자리 번호)를 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![Mullvad 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. 서버를 선택하세요.

    연결하려는 서버를 하나 이상 선택하고 **Apply**를 클릭하세요.

    ![Mullvad 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![Mullvad 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![Mullvad 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

4. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![Mullvad 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. 구독을 갱신하세요.

    **Go Renew**를 클릭하면 구독을 갱신할 수 있는 공식 웹사이트로 이동합니다.

    ![Mullvad 구독 갱신](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![Mullvad 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. 인증 정보를 수정하세요.

    필요한 경우 오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![Mullvad 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 Mullvad 계정에서 로그아웃하세요.

    ![Mullvad 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## NordVPN 설정 {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"}은 속도와 보안을 함께 제공하는 온라인 VPN 서비스입니다.

1. [여기](https://my.nordaccount.com/){target="_blank"}를 클릭하여 NordVPN 웹 계정에 로그인하세요.

    ![NordVPN 로그인 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}

    Nord 대시보드에 로그인한 후 왼쪽 메뉴에서 **NordVPN**을 클릭하고 **Access Token** 섹션을 찾아 **Get Access token**을 클릭하세요.

    ![NordVPN 토큰](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    다음 페이지에서 **Generate new token**을 클릭하세요.

    ![NordVPN 토큰](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    팝업 창에서 토큰 만료일을 선택한 후 **Generate token**을 클릭하세요.

    ![NordVPN 토큰](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    그러면 아래와 같이 액세스 토큰이 표시됩니다. 나중에 사용할 수 있도록 토큰을 복사하세요.

    **참고**: 액세스 토큰은 한 번만 표시됩니다. 지금 반드시 복사하여 사용하세요. 이 창을 닫으면 토큰을 더 이상 볼 수 없습니다. 저장하지 못한 경우 새 토큰을 생성해야 합니다.

    ![NordVPN 토큰](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. 라우터의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **NordVPN**을 클릭하세요.

    **Token**을 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![NordVPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. 서버를 선택하세요.

    연결하려는 서버를 하나 이상 선택하고 **Apply**를 클릭하세요.

    ![NordVPN 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![NordVPN 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![NordVPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

5. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![NordVPN 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![NordVPN 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. 인증 정보를 수정하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 NordVPN 토큰을 업데이트하세요.

    ![NordVPN 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 NordVPN 계정에서 로그아웃하세요.

    ![NordVPN 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## PIA (Private Internet Access) 설정 {#set-up-pia-private-internet-access}

[공식 웹사이트](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **PIA**를 클릭하세요.

1. PIA **Username**과 **Password**(즉, PIA에 로그인할 때 사용하는 자격 증명)를 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![PIA 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. 서버를 선택하세요.

    연결하려는 서버를 하나 이상 선택하고 **Apply**를 클릭하세요.

    ![PIA 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![PIA 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![PIA 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

4. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![PIA 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![PIA 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. 인증 정보를 수정하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![PIA 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 PIA 계정에서 로그아웃하세요.

    ![PIA 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## PureVPN 설정 {#set-up-purevpn}

[공식 웹사이트](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[PureVPN 15일 무료 체험](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. [여기](https://www.purevpn.com/){target="_blank"}를 클릭하여 PureVPN 대시보드에 로그인하세요.

    ![PureVPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}

    로그인한 후 왼쪽 메뉴에서 **Subscriptions**를 클릭하고 페이지 하단으로 스크롤하여 **credentials**를 찾으세요. 나중에 사용할 수 있도록 사용자 이름과 비밀번호를 복사하세요.

    ![PureVPN 자격 증명](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. 라우터의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **PureVPN**을 클릭하세요.

    복사한 **Username**과 **Password**를 입력한 후 **Save and Continue**를 클릭하세요.

    ![PureVPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    사용 가능한 모든 구성 파일이 생성됩니다.

    ![PureVPN 구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![PureVPN 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![PureVPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

4. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![PureVPN 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![PureVPN 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. 인증 정보를 수정하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![PureVPN 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 PureVPN 계정에서 로그아웃하세요.

    ![PureVPN 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Surfshark 설정 {#set-up-surfshark}

[공식 웹사이트](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **Surfshark**를 클릭하세요.

1. Surfshark **Username**과 **Password**(즉, Surfshark에 로그인할 때 사용하는 자격 증명)를 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![Surfshark 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. 서버를 선택하세요.

    연결하려는 서버를 하나 이상 선택하고 **Apply**를 클릭하세요.

    ![Surfshark 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![Surfshark 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![Surfshark 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

4. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![Surfshark 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. 새로 고침하세요.

    VPN 서버에 연결할 수 없는 경우 **Refresh**를 클릭하여 공개 키를 업데이트할 수 있습니다.

    ![Surfshark 새로 고침](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![Surfshark 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. 인증 정보를 수정하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![Surfshark 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 Surfshark 계정에서 로그아웃하세요.

    ![Surfshark 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Windscribe 설정 {#set-up-windscribe}

[공식 웹사이트](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **Windscribe**를 클릭하세요.

1. Windscribe **Username**과 **Password**(즉, Windscribe에 로그인할 때 사용하는 자격 증명)를 입력한 후 **Save and Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![Windscribe 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. 서버를 선택하세요.

    연결하려는 서버를 하나 이상 선택하고 **Apply**를 클릭하세요.

    ![Windscribe 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    그러면 선택한 서버에 해당하는 구성 파일 목록이 표시됩니다.

    ![Windscribe 구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![Windscribe 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![Windscribe 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

4. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![Windscribe 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. 새로 고침하세요.

    VPN 서버에 연결할 수 없는 경우 **Refresh**를 클릭하여 공개 키를 업데이트할 수 있습니다.

    ![Windscribe 새로 고침](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하여 선택 모드로 전환하세요. 특정 구성 파일 또는 모든 구성 파일을 선택한 후 **Delete**를 클릭하여 삭제할 수 있습니다.

    ![Windscribe 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. 인증 정보를 수정하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 자격 증명을 수정하세요.

    ![Windscribe 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. 로그아웃하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 Windscribe 계정에서 로그아웃하세요.

    ![Windscribe 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## X-VPN 설정 {#set-up-x-vpn}

[공식 웹사이트](https://xvpn.io/){target="_blank"}

**참고**: X-VPN은 펌웨어 v4.11부터 GL.iNet 라우터에 통합되어 있습니다.

1. 먼저 공식 웹사이트에서 X-VPN 토큰을 발급받으세요.

    [여기](https://xvpn.io/login){target="_blank"}를 클릭하여 X-VPN 웹 계정에 로그인하세요.

    ![X-VPN 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    로그인한 후 왼쪽 메뉴에서 **Settings**를 클릭하세요. **Login Token**을 찾아 **Generate**를 클릭하세요.

    ![X-VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    페이지에서 15분 동안 유효한 토큰이 생성됩니다. 나중에 사용할 수 있도록 토큰을 복사하세요.

    ![X-VPN 토큰 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. GL.iNet 라우터의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Client Profile**로 이동하세요. **WireGuard** 탭을 선택하고 **X-VPN**을 클릭하세요.

    ![X-VPN 토큰 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    토큰을 입력하고 **Save and Continue**를 클릭하세요.

    ![X-VPN 토큰 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. 연결하려는 서버를 하나 이상 선택하고 **Apply**를 클릭하세요.

    ![X-VPN 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    그러면 선택한 서버에 해당하는 구성 파일 목록이 표시됩니다.

    ![X-VPN 구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. 연결을 시작하세요.

    원하는 서버 옆의 점 3개 아이콘을 클릭하고 **Start**를 선택하여 연결하세요.

    ![X-VPN 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    ![X-VPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    **VPN Dashboard**에서 VPN 연결 세부 정보를 확인하고 VPN 터널과 정책을 생성 및 관리할 수도 있습니다.

5. 서버 목록을 업데이트하세요.

    **Update Servers**를 클릭하면 사용 가능한 최신 서버 목록을 가져와 서버 유지보수나 운영 중단으로 인한 연결 실패를 방지할 수 있습니다.

    ![X-VPN 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. 구독을 갱신하세요.

    **Go Renew**를 클릭하면 구독을 갱신할 수 있는 공식 웹사이트로 이동합니다.

    ![X-VPN 구독 갱신](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. 구성을 삭제하세요.

    오른쪽 톱니바퀴 아이콘을 클릭하고 **Delete Configurations**를 선택하면 특정 구성 파일 또는 모든 구성 파일을 한 번에 삭제할 수 있습니다.

    ![X-VPN 구성 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. 인증 정보를 수정하세요.

    필요한 경우 오른쪽 톱니바퀴 아이콘을 클릭하고 **Modify Authentication Information**을 선택하여 로그인 토큰을 수정하세요.

    ![X-VPN 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![X-VPN 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. 로그아웃하세요.

    필요한 경우 오른쪽 톱니바퀴 아이콘을 클릭하고 **Logout**을 선택하여 로그아웃하세요. 라우터에 저장된 계정 자격 증명, 관련 공개 키, 개인 키 및 구성 파일이 삭제되므로 신중하게 진행하세요.

    ![X-VPN 로그아웃](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## WireGuard 클라이언트 직접 설정(다른 제공업체용) {#set-up-wireguard-client-manually-for-other-providers}

다른 WireGuard 서비스 제공업체를 구독 중이라면 해당 웹사이트에서 구성 파일을 다운로드한 후 아래 단계에 따라 WireGuard 클라이언트를 설정하세요. 구성 파일을 다운로드하는 방법을 모르는 경우 [이 가이드](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md)를 참고하거나 해당 제공업체의 고객 지원팀에 문의하세요.

웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동한 후 오른쪽 상단의 **WireGuard** 탭을 선택하세요. 펌웨어 v4.7 또는 v4.8에서는 **VPN** -> **WireGuard Client**로 이동하세요.

1. **Add Manually**를 클릭하세요.

    ![직접 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. 왼쪽 사이드바에 그룹이 생성됩니다.

    ![새 그룹 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. 그룹을 알아보기 쉬운 이름(예: azirevpn)으로 설정하세요. 그런 다음 구성 파일(지원 형식: zip, tar, gz, conf, txt)을 업로드하거나 구성 세부 정보를 텍스트 형식으로 직접 추가하세요.

    ![새 그룹 이름 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **구성 파일 업로드**.

        업로드 영역을 클릭하여 WireGuard 구성 파일을 업로드한 후 **Apply**를 클릭하세요.

        ![프로필 업로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![프로필 업로드 후 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **구성 직접 추가**.

        업로드 영역 하단의 **Manually Add Configuration**을 클릭하세요.

        ![텍스트로 WireGuard 구성 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        알아보기 쉬운 이름을 설정하고 텍스트 상자에 구성을 붙여 넣으세요. 그런 다음 **Apply**를 클릭하세요.

        ![텍스트로 WireGuard 구성 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Text Mode)</small>

        각 항목을 확인하려면 Item Mode로 전환하여 구성 세부 정보를 확인하세요. 그런 다음 **Apply**를 클릭하세요.

        ![항목별 입력 모드로 WireGuard 구성 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Item Mode)</small>

4. 오른쪽의 점 3개 아이콘을 클릭하여 연결을 시작하세요.

    ![프로필 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

    **VPN Dashboard**에서도 VPN 연결 세부 정보를 확인할 수 있습니다.

## 모바일 앱으로 WireGuard 클라이언트 설정 {#set-up-wireguard-client-via-mobile-app}

[모바일 앱](https://www.gl-inet.com/app/#download-app-glinet)을 통해 WireGuard 클라이언트를 설정할 수도 있습니다.

모바일 앱에는 AzireVPN, Mullvad VPN, OVPN, StrongVPN, PIA VPN 등의 WireGuard 서비스 제공업체가 통합되어 있습니다. 구독 중인 WireGuard 서비스의 로그인 자격 증명을 입력하면 WireGuard 클라이언트를 쉽게 설정할 수 있습니다.

앱을 설치하고 화면의 안내에 따라 필요한 설정을 진행하세요.

## GL.iNet 라우터에서 WireGuard 서버 설정 {#set-up-wireguard-server-on-glinet-router}

타사 VPN 서비스를 구독하고 싶지 않다면 GL.iNet 라우터 두 대를 구매하여 한 대는 WireGuard 서버로, 다른 한 대는 WireGuard 클라이언트로 설정할 수 있습니다.

이 방법은 특히 홈 네트워크의 ISP가 공인 IP를 제공하고, 외부에서 VPN을 통해 홈 네트워크에 연결하여 보안을 확보하고 내부 네트워크 리소스에 액세스하려는 경우에 적합합니다. 상용 VPN 서비스를 계속 구독하는 데 드는 비용과 번거로움이 없어집니다.

WireGuard 서버 설정 방법은 [여기](wireguard_server.md)를 참고하세요.

---

WireGuard®는 Jason A.Donenfeld의 등록 상표입니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
