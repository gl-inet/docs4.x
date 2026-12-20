# GL.iNet 라우터에서 OpenVPN 서버 설정 {#set-up-openvpn-server-on-glinet-routers}

OpenVPN은 가상 사설망 기술을 사용하여 안전한 사이트 간 또는 지점 간 연결을 설정하는 오픈 소스 VPN 프로토콜입니다.

GL.iNet 라우터에서 OpenVPN 서버를 설정하려면 다음 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/GSbytyaqOY0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 공인 IP 주소 보유 여부 확인 {#make-sure-you-have-a-public-ip-address}

인터넷 서비스 제공업체가 공인 IP 주소를 할당하는지 확인하려면 [여기](../tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md)를 클릭하세요.

**공인 IP 주소가 없으면 라우터를 OpenVPN 서버로 설정할 수 없습니다.**

대안:

1. 기본 라우터가 있는 경우 해당 라우터에 로그인하여 ISP에서 공인 IP를 할당받는지 확인하세요.
2. ISP에 공인 IP 주소를 요청하세요. 추가 요금이 발생할 수 있습니다.
3. 위의 두 방법으로 해결되지 않는 경우(예: 네트워크가 CGNAT 뒤에 있는 경우) GL.iNet의 SD-WAN 솔루션인 [AstroWarp](../interface_guide/astrowarp.md){target="_blank"}를 사용해 볼 수 있습니다.

## 포트 포워딩 필요 여부 확인 {#confirm-if-port-forwarding-is-required}

**네트워크 토폴로지**

??? "GL.iNet이 기본 라우터인 경우"

    * GL.iNet 라우터가 네트워크의 기본 라우터인 경우 포트 포워딩이 필요하지 않습니다. [다음 단계](#set-up-openvpn-server)로 이동하세요.

??? "GL.iNet이 하위 라우터인 경우"

    * 이미 기본 라우터를 사용 중이고 GL.iNet 라우터가 보조 라우터로 구성되어 있는 경우 기본 라우터에서 [포트 포워딩](../tutorials/how_to_set_up_port_forwarding.md)을 구성해야 합니다.

    * 이미 기본 라우터를 사용 중이고 GL.iNet 라우터가 기본 라우터 아래 여러 단계에 걸쳐 연결되어 있는 경우 각 중간 단계에서 [포트 포워딩](../tutorials/how_to_set_up_port_forwarding.md)을 구성하세요.

## OpenVPN 서버 설정 {#set-up-openvpn-server}

웹 관리 패널에 로그인하고 **VPN** -> **OpenVPN Server**로 이동하세요.

1. **Generate Configuration**을 클릭하세요(VPN 서버 최초 설정 시에만 필요).

    ![OpenVPN 서버 구성 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_generate.png){class="glboxshadow"}

2. 구성을 적용하세요.

    기본 구성은 대부분의 경우에 적합합니다.

    구성을 수정할 필요가 없으면 하단의 **Export Client Configuration**을 클릭하고 3단계로 이동하세요.

    구성을 수정한 경우 클라이언트 구성을 내보내기 전에 **Apply**를 클릭하세요.

    ![OpenVPN 서버 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_configuration.png){class="glboxshadow"}

    * **Device Mode:** TAP-S2S 또는 Tun입니다. 차이점을 확인하려면 [여기](../tutorials/how_to_enable_openvpn_tap_s2s_mode_on_glinet_routers.md#tap-s2s-vs-tun-mode)를 클릭하세요.

    * **Protocol:** UDP 또는 TCP입니다. 차이점을 확인하려면 [여기](../faq/openvpn_tcp_udp.md)를 클릭하세요.

    * **Authentication Mode:** 클라이언트가 서버에 연결할 때 사용하는 인증 방식을 결정합니다. 세 가지 옵션이 있습니다.

        - **Certificate Only**: 이 옵션을 선택하면 라우터가 서버 및 클라이언트 인증서를 자동으로 생성하고 클라이언트 구성 파일에 클라이언트 인증서와 키를 포함합니다. 구성을 클라이언트에 업로드할 때 추가 자격 증명이 필요하지 않습니다.

        - **Username/Password Only**: 이 옵션을 선택하면 라우터가 인증서 키 없이 클라이언트 구성을 생성합니다. 클라이언트 구성을 내보내기 전에 Users 탭에서 사용자 이름과 비밀번호를 먼저 추가해야 합니다. 구성을 클라이언트에 업로드할 때 인증을 위해 이 자격 증명을 입력해야 합니다.

        - **Username/Password and Certificate**: 이 옵션을 선택하면 먼저 클라이언트 구성을 내보내기 전에 Users 탭에서 사용자 이름과 비밀번호를 추가해야 합니다. 그런 다음 라우터가 서버 및 클라이언트 인증서를 자동으로 생성하고 구성 파일에 클라이언트 인증서와 키를 포함합니다. 구성을 클라이언트에 업로드하면 먼저 인증서 키를 확인한 후 사용자 이름/비밀번호 인증을 수행하여 2단계 보안을 제공합니다.

        다음은 사용자 생성 예시입니다.

        ![OpenVPN 서버 사용자 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_add_a_user.png){class="glboxshadow"}

    * **Advanced Configuration**: 필요에 따라 추가 서버 설정을 수정할 수 있습니다.

        ![OpenVPN 서버 고급 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_advanced_config.png){class="glboxshadow"}

3. 클라이언트 구성을 내보내세요.

    Configuration 탭 하단의 **Export Client Configuration**을 클릭하거나 수정한 구성을 적용하면 아래와 같은 창이 나타납니다.

    ![OpenVPN 구성 내보내기](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_export_config.png){class="glboxshadow"}

    - 네트워크의 공인 IP가 자주 변경되는 경우 [DDNS](ddns.md)를 활성화하여 DDNS 도메인을 서버 주소로 사용할 수 있습니다.

    - 펌웨어 v4.8부터 공인 IP, DDNS 도메인, 현재 WAN IP 중에서 서버 주소를 지정할 수 있습니다. 변경하면 구성 파일의 서버 주소도 동시에 업데이트됩니다.

    그런 다음 **Download**를 클릭하여 구성을 내보내세요.

4. OpenVPN 서버를 시작하세요.

    OpenVPN Server 페이지 오른쪽 상단의 **Start** 버튼을 클릭하여 서버를 시작하세요. 그런 다음 VPN Dashboard 페이지로 이동하여 상태와 기타 설정을 확인하세요.

    ![OpenVPN 서버 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/start_ovpnserver.png){class="glboxshadow"}

## OpenVPN 서버 정상 작동 여부 확인 {#check-if-openvpn-server-is-working-properly}

### 서버 상태 확인 {#verify-server-status}

펌웨어 v4.8부터 **OpenVPN Server** 페이지에서 서버 연결 상태를 확인할 수 있습니다.

업로드/다운로드 트래픽 통계가 표시되면 OpenVPN 서버가 실행 중인 것입니다.

![OpenVPN 서버 연결 상태 v4.8](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_status.jpg){class="glboxshadow"}

펌웨어 v4.7 이하에서는 **VPN Dashboard** 페이지에서 서버 연결 상태를 확인하세요.

![OpenVPN 서버 연결 상태 v4.7](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/openserverup.jpg){class="glboxshadow"}

### 클라이언트 IP 확인 {#verify-clients-ip}

서버에 정상적으로 연결되었는지 확인하려면 이전에 내보낸 OpenVPN 구성을 다른 네트워크의 장치(서버와 동일한 로컬 네트워크가 아닌 장치)로 가져오세요. 그런 다음 웹 브라우저를 열고 자신의 IP 주소와 위치를 검색하세요. 검색 결과가 인터넷 서비스 제공업체의 IP가 아닌 VPN 서버의 IP 및 위치와 일치하면 VPN 연결이 성공한 것입니다.

가장 간단한 방법은 공식 [OpenVPN 앱](https://openvpn.net/vpn-client/){target="_blank"}이 설치된 스마트폰을 사용하는 것입니다. 먼저 스마트폰의 Wi-Fi를 끄고 셀룰러 데이터(4G/5G)로만 인터넷에 연결하세요. 그런 다음 OpenVPN 앱을 열고 구성 파일을 가져온 후 연결을 시작하세요. 스마트폰에서 인터넷에 액세스할 수 있는지, IP 주소가 OpenVPN 서버의 IP와 일치하는지 확인하세요.

구성 파일을 OpenVPN 앱으로 가져올 때 아래와 같은 알림이 표시될 수 있습니다. 인증서가 이미 구성 파일에 포함되어 있으므로 **CONTINUE**를 클릭하여 계속하세요.

![OpenVPN 앱 인증서 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/select_certificate.png){class="glboxshadow" width="360"}

연결에 실패하는 일반적인 원인은 다음과 같습니다.

* 인터넷 서비스 제공업체가 공인 IP 주소를 할당하지 않습니다. [여기](#make-sure-you-have-a-public-ip-address)를 확인하세요.
* 포트 포워딩을 설정해야 할 수 있습니다. [여기](#confirm-if-port-forwarding-is-required)를 확인하세요.
* 인터넷 서비스 제공업체가 OpenVPN 서버에서 사용하는 포트를 차단합니다. 다른 포트로 변경하거나 인터넷 서비스 제공업체에 추가 지원을 요청하세요.
* 일부 국가/지역에서는 VPN 연결을 차단할 수 있습니다.

## 서버 옵션 {#server-options}

서버 옵션에는 서버 LAN 원격 액세스, IP 마스커레이딩 등의 서버 측 고급 설정이 포함됩니다. 필요에 따라 설정하세요.

펌웨어 v4.8 이상에서는 **OpenVPN Server**로 이동하여 오른쪽 상단의 **Options**를 클릭하세요.

![OpenVPN 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_options1.png){class="glboxshadow"}

펌웨어 v4.7 이하에서는 **VPN Dashboard** -> **VPN Server**로 이동하여 톱니바퀴 아이콘을 클릭하면 OpenVPN 옵션에 액세스할 수 있습니다.

![OpenVPN 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_options2.jpg){class="glboxshadow"}

팝업 창에 다음 기능이 표시됩니다.

![OpenVPN 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_options3.png){class="glboxshadow"}

- **Allow Remote Access to the LAN Subnet**: 활성화하면 VPN 터널을 통해 서버의 LAN 서브넷에 있는 리소스에 액세스할 수 있습니다.

- **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소를 라우터의 VPN 터널 IP로 다시 씁니다. 원격 피어가 로컬 LAN 서브넷을 알고 있는 사이트 간 연결(site-to-site) 구성에서만 이 옵션을 비활성화하세요.

    아래와 같이 IP 마스커레이딩이 활성화된 상태에서 홈 LAN의 NAS(192.168.8.100)가 터널을 통해 여행 중인 노트북(192.168.10.200)으로 트래픽을 보내면 홈 라우터는 출발지 IP를 `192.168.8.100`에서 VPN 서버의 터널 주소인 `10.1.0.1`로 다시 씁니다. 따라서 원격 측에서는 해당 트래픽이 서버의 로컬 LAN이 아닌 서버에서 시작된 것으로 인식합니다.

    ![OpenVPN 서버 IP 마스커레이딩](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ip_masquerading.png){class="glboxshadow"}

- **MTU**: Maximum Transmission Unit(최대 전송 단위)의 약자입니다. 터널에 설정한 MTU 값은 구성 파일의 MTU 설정보다 우선 적용됩니다.

## 클라이언트 간 통신 {#client-to-client}

클라이언트 간 통신(Client-to-Client)은 서버 측 VPN 기능입니다. 활성화하면 연결된 VPN 클라이언트가 각자의 VPN 터널 IP 주소를 사용하여 서로 통신할 수 있습니다.

네트워크 토폴로지는 다음과 같습니다.

![클라이언트 간 통신 토폴로지](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ptptopology.jpg){class="glboxshadow"}

필요한 경우 다음 단계에 따라 OpenVPN 서버에서 Client to Client를 활성화하세요.

1. **OpenVPN Server** 페이지 오른쪽 하단의 **Advanced Configuration**을 클릭하세요.

    ![](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/ovpnserver_config_advanced.png){class="glboxshadow"}

2. **Client to Client**를 활성화하고 **Apply**를 클릭하세요. 그런 다음 새 구성을 내보내 OpenVPN 클라이언트에 업로드하세요.

    ![클라이언트 간 통신](https://static.gl-inet.com/docs/router/en/4/interface_guide/openvpn_server/client-to-client.png){class="glboxshadow"}

**팁**: Client-to-Client는 각 클라이언트의 터널 IP 주소만 알립니다. 각 VPN 클라이언트 뒤에 있는 로컬 LAN 서브넷을 자동으로 노출하지는 않습니다. 클라이언트가 서로의 LAN 서브넷에 액세스할 수 있도록 하려면 VPN 서버에 라우팅 규칙을 추가하여 해당 원격 LAN 서브넷을 알리세요.

## OpenVPN 앱 설치 {#openvpn-app-install}

[OpenVPN 공식 웹사이트](https://openvpn.net/vpn-client/){target="_blank"}에서 OpenVPN 앱을 다운로드하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
