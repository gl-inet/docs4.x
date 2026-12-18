# GL.iNet 라우터에서 WireGuard 클라이언트 설정 {#set-up-wireguard-client-on-glinet-routers}

이 페이지의 내용은 펌웨어 v4.6 이하에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택 메뉴에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.6 이하" markdown="1">

- [펌웨어 v4.7 이상](wireguard_client.md)

</div>

---

WireGuard®는 최첨단 암호화 기술을 사용하는 매우 간단하면서도 빠른 최신 VPN입니다. IPsec보다 빠르고 간단하며 가볍고 유용하면서도 복잡한 설정의 번거로움을 줄이는 것을 목표로 합니다. 또한 OpenVPN보다 훨씬 높은 성능을 제공하는 것을 지향합니다.

WireGuard 서비스를 이미 구매했지만 구성 파일을 받는 방법을 모르는 경우 [WireGuard 서비스 제공업체에서 구성 파일 받기](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md)를 참고하거나 해당 제공업체의 고객 지원팀에 문의하세요.

웹 관리 패널 또는 [모바일 앱](../faq/mobile_app.md)을 통해 WireGuard 클라이언트를 설정할 수 있습니다.

- 모바일 앱에는 AzireVPN, Mullvad, OVPN, StrongVPN, PIA VPN 등의 WireGuard 서비스 제공업체가 통합되어 있습니다.

- 웹 관리 패널은 지원하는 WireGuard 서비스 제공업체가 더 적지만(예: AzireVPN 및 Mullvad), 더 직관적이고 상세한 페이지를 제공합니다.

아래는 웹 관리 패널을 통한 설정 단계입니다.

---

웹 관리 패널에 로그인하고 **VPN** -> **WireGuard Client**로 이동하세요.

**AzireVPN** 또는 **Mullvad** 회원이라면 해당 서비스의 자격 증명으로 바로 로그인할 수 있습니다. 또는 **Add Manually**를 클릭하여 WireGuard 프로필을 직접 업로드하세요.

![초기 설정 전 WireGuard 클라이언트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/wireguard_client_no_initialized.png){class="glboxshadow"}

## AzireVPN 설정 {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"}은 개인정보 보호를 중시하는 VPN 서비스로, WireGuard와 같은 안전하고 현대적이며 안정적인 터널을 제공합니다.

![AzireVPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/azirevpn.png){class="glboxshadow"}

1. **Username**과 **Password**를 입력한 후 **Save Credentials & Get Servers**를 클릭하세요. 각 서버의 구성 파일이 생성됩니다.

    ![AzireVPN 프로필](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/azirevpn_generated_profiles.png){class="glboxshadow"}

2. VPN Dashboard로 이동하여 연결을 활성화하세요.

    ![VPN Dashboard의 AzireVPN](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/vpn_dashboard_azirevpn.png){class="glboxshadow"}

    연결되면 사용자 IP 주소와 송수신 바이트 수가 표시됩니다.

    ![VPN Dashboard의 AzireVPN 연결 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/vpn_dashboard_azirevpn_connected.png){class="glboxshadow"}

3. 서버 목록 업데이트

    AzireVPN의 일부 서버는 유지보수 또는 운영 중단으로 인해 연결되지 않을 수 있습니다. **Update Servers**를 클릭하여 사용 가능한 최신 서버 목록을 가져올 수 있습니다.

    ![AzireVPN 서버 목록 업데이트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/azirevpn_update_servers.png){class="glboxshadow"}

4. 자격 증명 수정

    톱니바퀴 아이콘을 클릭하여 자격 증명을 수정하세요.

    ![AzireVPN 자격 증명 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/azirevpn_edit_credential.png){class="glboxshadow"}

5. 삭제

    **Delete All**을 클릭하면 모든 구성 파일을 한 번에 삭제할 수 있습니다.

    ![AzireVPN 모든 구성 파일 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/azirevpn_delete_all_configuration_file.png){class="glboxshadow"}

## Mullvad 설정 {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"}는 온라인 활동, 신원 및 위치 정보를 비공개로 유지하는 데 도움이 되는 VPN 서비스입니다.

펌웨어 4.x에는 Mullvad WireGuard 서비스가 통합되어 있습니다.

![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/mullvad.png){class="glboxshadow"}

1. **Account**를 입력한 후 **Save Credentials & Get Servers**를 클릭하세요.

    Mullvad 계정 번호는 "1000 0000 0000 0000"부터 "9999 9999 9999 9999"까지의 범위에 있는 16자리 10진수입니다.

    위치를 선택하는 대화 상자가 표시됩니다.

    ![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/mullvad_select_servers.png){class="glboxshadow"}

    그러면 선택한 위치에 있는 서버의 구성 파일이 생성됩니다.

    **Public Key**는 Mullvad 서버로 전송할 WireGuard 공개 키입니다. 동시에 최대 5개의 키를 보유할 수 있으며, [Mullvad 페이지](https://mullvad.net/en/account/#/ports){target="_blank"}에서 WireGuard 키를 관리할 수 있습니다.

    ![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/mullvad_generated_profiles.png){class="glboxshadow"}

2. VPN Dashboard로 이동하여 연결을 활성화하세요.

    ![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/vpn_dashboard_mullvadvpn.png){class="glboxshadow"}

    연결되면 사용자 IP 주소와 송수신 바이트 수가 표시됩니다.

    ![VPN Dashboard의 Mullvad 연결 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/vpn_dashboard_mullvad_connected.png){class="glboxshadow"}

3. 서버 목록 업데이트

    Mullvad의 일부 서버는 유지보수 또는 운영 중단으로 인해 연결되지 않을 수 있습니다. **Update Servers**를 클릭하여 사용 가능한 최신 서버 목록을 가져올 수 있습니다.

    ![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/mullvad_update_servers.png){class="glboxshadow"}

4. 자격 증명 수정

    ![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/mullvad_edit_credential.png){class="glboxshadow"}

5. 계정 정보 삭제

    **Delete**를 클릭하면 **라우터에 저장된** 계정 자격 증명, 개인 키, 공개 키 및 구성 파일이 삭제됩니다.

    ![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/wgclient_delete_all.png){class="glboxshadow"}

6. 삭제

    모든 구성 파일을 한 번에 삭제할 수 있으며, 개인 키와 공개 키도 함께 삭제할지 묻는 메시지가 표시됩니다.

    ![Mullvad VPN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/wgclient_delete_all_configuration_file.png){class="glboxshadow"}

## WireGuard 클라이언트 설정 {#set-up-wireguard-client}

펌웨어 4.0부터 WireGuard 프로필을 그룹으로 관리할 수 있습니다.

1. **Add Manually**를 클릭하세요.

    ![직접 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/wireguard_client_add_manually.png){class="glboxshadow"}

2. 그룹이 생성됩니다.

    ![새 그룹 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/add_a_new_group.png){class="glboxshadow"}

3. 그룹을 알아보기 쉬운 이름(예: azirevpn)으로 설정하세요. 그런 다음 구성 파일을 업로드하거나 구성을 직접 추가할 수 있습니다.

    ![새 그룹 이름 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/set_new_group_name.png){class="glboxshadow"}

    1. **구성 파일 업로드**

        WireGuard 구성 파일을 업로드하고 **Apply**를 클릭하세요.

        ![프로필 업로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/upload_profile.png){class="glboxshadow"}

        ![프로필 업로드 후 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/after_upload_profile.png){class="glboxshadow"}

    2. **Manually Add Configuration**은 WireGuard 구성을 붙여 넣거나 각 항목을 직접 입력하려는 경우에 사용합니다.

        ![텍스트로 WireGuard 구성 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        알아보기 쉬운 이름을 입력하고 구성을 붙여 넣은 후 **Apply**를 클릭하여 계속 진행하세요.

        ![텍스트로 WireGuard 구성 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/add_wg_by_text.png){class="glboxshadow"}

        또는 **Item Mode**를 클릭하여 각 항목을 입력하는 방식으로 구성을 추가할 수 있습니다.

        ![항목별 입력 모드로 WireGuard 구성 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/add_wg_item_mode_1.png){class="glboxshadow"}

        ![항목별 입력 모드로 WireGuard 구성 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/add_wg_item_mode_2.png){class="glboxshadow"}

4. 점 3개 아이콘을 클릭하여 프로필을 시작 / 수정 / 삭제하세요.

    ![프로필 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/start_the_profile.png){class="glboxshadow"}

5. [VPN Dashboard](vpn_dashboard_v4.7.md) 페이지에서 연결 상태를 확인하세요.

    ![VPN Dashboard 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client_v4.6/set_up_wireguard_client/vpn_dashboard_wireguard_status.png){class="glboxshadow"}

---

WireGuard®는 Jason A.Donenfeld의 등록 상표입니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
