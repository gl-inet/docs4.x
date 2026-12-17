# GL.iNet 라우터에서 Urban Shield VPN 설정하기 {#how-to-set-up-urban-shield-vpn-on-glinet-router}

[Urban Shield VPN](https://urbanshieldvpn.com/)은 전 세계 사용자에게 보안성과 성능이 높은 VPN 솔루션을 제공하는 VPN 서비스 제공업체입니다. 사전 구성된 GL.iNet VPN 라우터와 유연한 구독 요금제를 제공하여 안전하게 개인정보를 보호하며 웹을 탐색할 수 있도록 합니다. 라우터에서 Urban Shield VPN을 활성화하면 VPN의 보호를 받으며 전 세계 서버에 액세스하여 안심하고 웹 탐색과 스트리밍을 즐길 수 있습니다.

## 설정 가이드 {#setup-guide}

이 가이드에서는 GL-B3000을 WireGuard 클라이언트로 설정하여 Urban Shield VPN에 연결하는 방법을 예로 설명합니다.

### 1. Urban Shield VPN 가입 {#1-sign-up-urban-shield-vpn}

[Urban Shield VPN 공식 웹사이트](https://urbanshieldvpn.com/){target="_blank"}를 방문하여 Urban Shield VPN 계정을 만드세요.

![Urban Shield VPN 가입](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/sign_in.png){class="glboxshadow"}

### 2. 라우터 전원 켜기 {#2-power-on-router}

라우터의 전원을 켠 다음 이더넷 케이블 또는 Wi-Fi를 통해 노트북이나 스마트폰 등의 기기를 라우터에 연결하세요.

### 3. 웹 관리 패널 접속 {#3-access-web-admin-panel}

아래 단계에 따라 웹 관리 패널에 접속하세요. 이미 로그인했다면 [다음 단계](#4-network-setup)로 이동하세요.

웹 브라우저(Chrome, Edge 또는 Safari 권장)를 열고 [192.168.8.1](http://192.168.8.1){target="_blank"}에 접속하세요. 아래와 같이 웹 관리 패널의 초기 설정 화면이 나타납니다. 관리자 비밀번호를 설정하고 **Next**를 클릭하여 계속하세요.

![관리자 비밀번호 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/web_panel_signup.png){class="glboxshadow"}

Wi-Fi 네트워크를 설정하세요. 이 페이지에는 Wi-Fi 이름(SSID)과 비밀번호를 포함한 공장 출하 시 Wi-Fi 정보가 표시되며, 이를 변경하거나 그대로 유지할 수 있습니다. Wi-Fi 정보를 변경했다면 기기를 변경된 Wi-Fi에 다시 연결하세요.

![Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/set_up_wifi.png){class="glboxshadow"}

그런 다음 **Next**를 클릭하고 관리자 비밀번호로 로그인하세요.

### 4. 네트워크 설정 {#4-network-setup}

오른쪽 상단에 **Network Setup Wizard**가 있습니다(펌웨어 v4.7 이상에서 사용 가능). VPN을 설정하기 전에 마법사의 안내에 따라 라우터가 인터넷에 연결되도록 설정하세요.

![네트워크 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/network_setup_wizard.jpg){class="glboxshadow"}

### 5. Urban Shield VPN 활성화 {#5-activate-urban-shield-vpn}

왼쪽 메뉴에서 **VPN** -> **WireGuard Client**로 이동하세요. Urban Shield VPN 로그인 페이지가 나타납니다.

![Urban Shield VPN 로그인 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/urban_shield_login_1.png){class="glboxshadow"}

Urban Shield VPN 로그인 정보(**Email** 및 **Password**)를 입력한 다음 **Save And Continue**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

![Urban Shield VPN 로그인 정보 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/urban_shield_login_2.png){class="glboxshadow"}

원하는 서버를 선택하고 **Apply**를 클릭하세요.

![서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/select_server.png){class="glboxshadow"}

그러면 사용 가능한 서버가 목록에 표시됩니다.

![서버 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/get_servers.png){class="glboxshadow"}

점 세 개 아이콘을 클릭하여 연결을 시작하세요.

![서버 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/start_server.jpg){class="glboxshadow"}

연결에 성공하면 파란색 점이 표시됩니다.

![서버 연결 성공](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/server_started.jpg){class="glboxshadow"}

VPN Dashboard에서도 연결 상태를 확인할 수 있습니다.

![VPN Dashboard 연결 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/vpn_dashboard.png){class="glboxshadow"}

## 계정 정보 수정 또는 로그아웃 {#edit-account-info-or-logout}

톱니바퀴 아이콘을 클릭하여 계정 정보를 수정하거나 로그아웃하세요.

![계정 정보 수정 또는 로그아웃 메뉴](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/edit_account_or_logout_1.jpg){class="glboxshadow"}

![계정 정보 수정 또는 로그아웃 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/edit_account_or_logout_2.jpg){class="glboxshadow"}

## 구독 갱신 {#go-renew}

**Go Renew**를 클릭하면 구독을 갱신할 수 있는 공식 웹사이트로 이동합니다.

![구독 갱신](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/go_renew.jpg){class="glboxshadow"}

## 삭제 {#delete}

한 번의 클릭으로 모든 구성 파일과 개인 키 및 공개 키를 삭제할 수 있습니다.

![모든 구성 파일 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/setup_urban_shield_vpn/delete_all.jpg){class="glboxshadow"}

---
