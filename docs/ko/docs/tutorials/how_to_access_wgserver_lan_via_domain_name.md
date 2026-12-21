# 클라이언트에서 도메인 이름으로 WireGuard 서버의 LAN 장치에 액세스하는 방법 {#how-to-access-wireguard-server-lan-devices-from-the-client-via-domain-names}

이 튜토리얼에서는 클라이언트에서 도메인 이름을 사용하여 WireGuard 서버의 LAN에 있는 가정용 장치(NAS, IP 카메라 등)에 액세스하는 방법을 설명합니다.

## 네트워크 구성 {#topology}

아래와 같이 클라이언트의 LAN에 있는 PC에서 각 장치의 도메인 이름을 사용하여 WireGuard 서버의 LAN에 있는 NAS, IP 카메라 등의 장치에 액세스할 수 있습니다.

![네트워크 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/topology_be9300_be3600.png){class="glboxshadow"}

## 설정 단계 {#setup-steps}

### 1. 서버의 Hosts 편집(선택 사항) {#1-edit-hosts-on-server-optional}

이 단계는 VPN 서버가 로컬 도메인 이름을 올바르게 확인하지 못하는 경우에 해당합니다. 확실하지 않으면 이 단계를 건너뛰세요.

VPN 서버의 웹 관리 패널에 로그인하고 **NETWORK** -> **DNS** -> **Edit Hosts**로 이동하세요.

![Hosts 편집](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/edit_hosts.png){class="glboxshadow"}

액세스하려는 가정용 장치의 IP 주소와 도메인 이름을 입력한 다음 **Apply**를 클릭하세요.

![IP 주소와 도메인 이름 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/input_ip_domain.png){class="glboxshadow gl-80-desktop"}

### 2. 서버에서 LAN 원격 액세스 허용 {#2-allow-remote-access-lan-on-server}

??? "펌웨어 v4.8을 실행 중인 서버 라우터"

    서버의 웹 관리 패널에서 **VPN** -> **WireGuard Server**로 이동하세요. 오른쪽 위의 **Options**를 클릭하세요.

    ![서버 옵션 4.8](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/server_options_4.8.png){class="glboxshadow gl-90-desktop"}

    **Allow Remote Access the LAN Subnet**을 활성화하고 **Apply**를 클릭하세요.

    ![서버의 LAN 액세스 허용 4.8](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/server-allow-access-lan-4.8.png){class="glboxshadow"}

    **이 옵션을 활성화하면 VPN을 통해 이 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다.**

??? "펌웨어 v4.7 이하를 실행 중인 서버 라우터"

    서버의 웹 관리 패널에서 **VPN** -> **VPN Dashboard** -> **VPN Server** 섹션으로 이동하세요. WireGuard 서버 오른쪽에 있는 톱니바퀴 아이콘을 클릭하세요.

    ![서버 옵션 4.7](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/server_options_4.7.png){class="glboxshadow gl-90-desktop"}

    **Remote Access LAN**을 활성화하고 **Apply**를 클릭하세요.

    ![서버의 LAN 액세스 허용 4.7](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/server-allow-access-lan-4.7.png){class="glboxshadow"}

    **이 옵션을 활성화하면 VPN을 통해 이 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다.**

### 3. VPN 구성 내보내기 {#3-export-vpn-configuration}

서버의 관리 패널에서 **VPN** -> **WireGuard Server** -> **Profiles** 탭으로 이동하고 **Add**를 클릭하여 구성 프로필을 내보내세요.

![구성 내보내기](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/export_config.png){class="glboxshadow"}

그러면 아래와 같이 **.conf** 파일을 받을 수 있습니다.

![다운로드한 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/downloads.png){class="glboxshadow"}

이 파일을 여세요. 파일의 DNS 필드가 서버의 터널 IP를 가리키는지 확인하세요. 터널 IP는 아래와 같이 WireGuard Server 페이지의 **Configuration** 탭에 표시됩니다. 또한 DNS 확인 실패를 방지하기 위해 DNS 필드에 "64.6.64.6"이 있으면 삭제하세요.

![DNS 필드](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/dns_field.png){class="glboxshadow"}

![WireGuard 터널 IP](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/wg_tunnel_ip.png){class="glboxshadow"}

**참고**: WireGuard 서버의 터널 IP는 펌웨어 버전에 따라 다릅니다. 사용 중인 서버의 터널 IP를 확인하세요.

### 4. VPN 서버 활성화 {#4-enable-vpn-server}

**WireGuard Server** 페이지의 오른쪽 위에 있는 **Start** 버튼을 클릭하여 서버를 시작하세요.

![서버 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/start_server.png){class="glboxshadow"}

### 5. VPN 구성 업로드 {#5-upload-vpn-configuration}

VPN 클라이언트의 웹 관리 패널에 로그인하세요. 펌웨어 v4.9 이상에서는 **VPN** -> **VPN Client Profile**로 이동하고 오른쪽 위의 **WireGuard** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **WireGuard Client**로 이동하세요. 그런 다음 **Add Manually**를 클릭하세요.

![수동 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/wgclient_add_manually.png){class="glboxshadow"}

이 그룹의 이름을 지정하고 구성 파일을 업로드하세요.

![수동 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/wgclient_add_manually-2.png){class="glboxshadow"}

업로드가 완료되면 **Apply**를 클릭하세요.

![설정 적용](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/wgclient_add_apply.png){class="glboxshadow"}

그러면 여기에 구성 파일이 표시됩니다.

![적용된 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/wgclient_add_applied.png){class="glboxshadow"}

### 6. VPN 클라이언트 연결 시작 {#6-start-vpn-client-connection}

점 3개 아이콘을 클릭하여 VPN 연결을 시작하세요.

![클라이언트 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/start_client.png){class="glboxshadow"}

회색 점이 녹색으로 바뀌면 WireGuard 클라이언트가 서버에 정상적으로 연결된 것입니다.

![WireGuard 클라이언트 연결 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/wg_client_connected.png){class="glboxshadow"}

이제 클라이언트의 LAN에 있는 PC에서 도메인 이름을 사용하여 서버의 LAN에 있는 가정용 장치(NAS 등)에 액세스할 수 있습니다.

![ping 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/access_server_lan_via_domain_names/ping_nas.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
