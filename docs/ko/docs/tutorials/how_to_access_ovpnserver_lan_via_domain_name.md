# 클라이언트에서 도메인 이름으로 OpenVPN 서버의 LAN 장치에 액세스하는 방법 {#how-to-access-openvpn-server-lan-devices-from-the-client-via-domain-names}

이 튜토리얼에서는 클라이언트에서 도메인 이름을 사용하여 OpenVPN 서버의 LAN에 있는 가정용 장치(NAS, IP 카메라 등)에 액세스하는 방법을 설명합니다.

## 네트워크 구성 {#topology}

아래와 같이 클라이언트의 LAN에 있는 PC에서 각 장치의 도메인 이름을 사용하여 OpenVPN 서버의 LAN에 있는 NAS, IP 카메라 등의 장치에 액세스할 수 있습니다.

![네트워크 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/topology_be9300_be3600.png){class="glboxshadow"}

## 설정 단계 {#setup-steps}

### 1. 서버의 Hosts 편집(선택 사항) {#1-edit-hosts-on-server-optional}

이 단계는 VPN 서버가 로컬 도메인 이름을 올바르게 확인하지 못하는 경우에 해당합니다. 확실하지 않으면 이 단계를 건너뛰세요.

VPN 서버의 웹 관리 패널에 로그인하고 **NETWORK** -> **DNS** -> **Edit Hosts**로 이동하세요.

![Hosts 편집](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/edit_hosts.png){class="glboxshadow"}

액세스하려는 가정용 장치의 IP 주소와 도메인 이름을 입력한 다음 **Apply**를 클릭하세요.

![IP 주소와 도메인 이름 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/input_ip_domain.png){class="glboxshadow gl-80-desktop"}

### 2. 서버에서 LAN 원격 액세스 허용 {#2-allow-remote-access-lan-on-server}

서버의 웹 관리 패널에서 **VPN** -> **OpenVPN Server**로 이동하세요. 오른쪽 위의 **Options**를 클릭하세요.

![OpenVPN 서버 옵션 4.8](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnserver_options.png){class="glboxshadow"}

**Allow Remote Access the LAN Subnet**을 활성화하고 **Apply**를 클릭하세요.

![OpenVPN 서버의 LAN 액세스 허용 4.8](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/allow_remote_access_lan.png){class="glboxshadow"}

이 옵션을 활성화하면 VPN을 통해 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다.

### 3. VPN 구성 내보내기 {#3-export-vpn-configuration}

서버의 관리 패널에서 **VPN** -> **OpenVPN Server** -> **Configuration** 탭으로 이동하고 하단의 **Export Client Configuration**을 클릭하세요.

![구성 내보내기](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/export1.png){class="glboxshadow"}

팝업 창에서 **Export**를 클릭하세요.

**참고**: 서버의 공인 IP 주소가 주기적으로 변경되는 동적 주소인 경우 클라이언트 구성을 내보내기 전에 **APPLICATIONS** -> **Dynamic DNS**로 이동하여 **DDNS**를 활성화하세요.

![구성 내보내기](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/export2.png){class="glboxshadow"}

그러면 아래와 같이 **.ovpn** 파일을 받을 수 있습니다.

![다운로드한 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/download.png){class="glboxshadow"}

서버 라우터가 펌웨어 v4.8 이상을 실행 중이면 구성 파일을 편집할 필요가 없습니다. 다음 단계로 진행하세요.

서버 라우터가 펌웨어 v4.7 이하를 실행 중이면 이 파일을 열고 다음 줄을 추가하여 DNS 서버를 OpenVPN 서버의 터널 IP로 설정한 다음 변경 사항을 저장하세요.

`dns server 1 address 10.8.0.1`

![구성 편집](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/edit_config.png){class="glboxshadow"}

팁: OpenVPN 서버의 터널 IPv4 서브넷은 아래와 같이 OpenVPN Server 페이지의 **Configuration** 탭에서 확인할 수 있습니다. 이 서브넷은 펌웨어 버전에 따라 다릅니다. 사용 중인 OpenVPN 서버의 터널 IP를 확인하세요.

![OpenVPN 서버 터널 IP](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnserver_tunnel_ip.png){class="glboxshadow"}

### 4. VPN 서버 활성화 {#4-enable-vpn-server}

**OpenVPN Server** 페이지의 오른쪽 위에 있는 **Start** 버튼을 클릭하여 서버를 시작하세요.

![서버 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnserver_start.png){class="glboxshadow"}

### 5. VPN 구성 업로드 {#5-upload-vpn-configuration}

VPN 클라이언트의 웹 관리 패널에 로그인하세요. 펌웨어 v4.9 이상에서는 **VPN** -> **VPN Client Profile**로 이동하고 오른쪽 위의 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요. 그런 다음 **Add Manually**를 클릭하세요.

![수동 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnclient_upload1.png){class="glboxshadow"}

이 그룹의 이름을 지정하고 구성 파일을 업로드하세요.

![수동 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnclient_upload2.png){class="glboxshadow"}

업로드가 완료되면 **Apply**를 클릭하세요.

![설정 적용](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnclient_upload3.png){class="glboxshadow"}

그러면 여기에 구성 파일이 표시됩니다.

![적용된 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnclient_upload4.png){class="glboxshadow"}

### 6. VPN 클라이언트 연결 시작 {#6-start-vpn-client-connection}

점 3개 아이콘을 클릭하여 VPN 연결을 시작하세요.

![클라이언트 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnclient_start.png){class="glboxshadow"}

회색 점이 녹색으로 바뀌면 OpenVPN 클라이언트가 서버에 정상적으로 연결된 것입니다.

![OpenVPN 클라이언트 연결 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ovpnclient_connected.png){class="glboxshadow"}

이제 클라이언트의 LAN에 있는 PC에서 도메인 이름을 사용하여 서버의 LAN에 있는 가정용 장치(NAS 등)에 액세스할 수 있습니다.

![ping 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/access_ovpnserver_lan_via_domain_names/ping_test.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
