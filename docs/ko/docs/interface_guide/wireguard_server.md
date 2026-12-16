# GL.iNet 라우터에서 WireGuard 서버 설정하기 {#set-up-wireguard-server-on-glinet-routers}

WireGuard®는 최첨단 암호화 기술을 사용하는 매우 간단하면서도 빠르고 현대적인 VPN입니다. IPSec보다 빠르고 간단하며 가볍고 유용하면서도 복잡한 설정 부담을 줄이는 것을 목표로 합니다. 또한 OpenVPN보다 훨씬 뛰어난 성능을 지향합니다.

GL.iNet 라우터에서 WireGuard 서버를 설정하려면 다음 동영상을 보거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jvc-CNmXfuM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 공인 IP 주소가 있는지 확인하기 {#make-sure-you-have-a-public-ip-address}

인터넷 서비스 제공업체가 공인 IP 주소를 할당하는지 확인하려면 [여기](../tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md)를 클릭하세요.

**공인 IP 주소가 없으면 라우터를 WireGuard 서버로 설정할 수 없습니다.**

대안은 다음과 같습니다.

1. 기본 라우터가 있다면 해당 라우터에 로그인하여 ISP로부터 공인 IP를 할당받는지 확인하세요.
2. ISP에 공인 IP 주소를 요청하세요. 추가 요금이 발생할 수 있습니다.
3. 위의 두 방법으로 해결되지 않으면(예: 네트워크가 CGNAT 뒤에 있는 경우) SD-WAN 솔루션인 [AstroWarp](https://www.astrowarp.net/){target="_blank"}를 사용해 볼 수 있습니다.

## 포트 포워딩이 필요한지 확인하기 {#confirm-if-port-forwarding-is-required}

**네트워크 토폴로지**

??? "GL.iNet이 기본 라우터인 경우"

    * GL.iNet 라우터가 네트워크의 기본 라우터라면 포트 포워딩이 필요하지 않습니다. [다음 단계](#set-up-wireguard-server)로 이동하세요.

??? "GL.iNet이 하위 라우터인 경우"

    * 이미 기본 라우터를 사용 중이고 GL.iNet 라우터가 보조 라우터로 설정되어 있다면 기본 라우터에서 [포트 포워딩](../tutorials/how_to_set_up_port_forwarding.md)을 설정해야 합니다.

    * 이미 기본 라우터를 사용 중이고 GL.iNet 라우터가 기본 라우터 아래 여러 단계에 걸쳐 연결되어 있다면 중간의 각 단계에서 [포트 포워딩](../tutorials/how_to_set_up_port_forwarding.md)을 설정하세요.

## WireGuard 서버 설정하기 {#set-up-wireguard-server}

웹 관리 패널에 로그인하고 **VPN** -> **WireGuard Server**로 이동하세요.

1. **Generate Configuration**을 클릭하세요(VPN 서버를 처음 설정할 때만 필요).

    ![구성 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/generate_configuration.png){class="glboxshadow"}

2. 구성을 확인하세요.

    아래와 같이 기본 구성은 대부분의 경우에 사용할 수 있습니다.

    ![구성 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/check_configuration.png){class="glboxshadow"}

    - **IPv4 Address**: WireGuard 서버의 터널 IP입니다. 상위 라우터의 게이트웨이와 충돌하지 않으면 변경할 필요가 없습니다.

        상위 라우터의 게이트웨이와 충돌하면 주소를 **10.1.0.1/24**와 같은 다른 주소로 변경한 다음 **Apply**를 클릭하세요. 연결 문제가 발생하지 않도록 "/24" CIDR 표기를 반드시 포함하세요.

        ![구성 변경](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/modify_ipv4.png){class="glboxshadow"}

        예를 들어 GL.iNet 라우터의 상위에 Xfinity 라우터가 있는 경우, Xfinity 라우터의 IP는 10.0.0.1일 수 있습니다. 일부 GL.iNet 라우터를 WireGuard 서버로 설정하면 이 주소가 터널 IP와 충돌할 수 있으므로 위와 같이 변경해야 할 수 있습니다. 충돌하지 않으면 이 단계를 건너뛰세요.

        ![Xfinity 게이트웨이](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/xfinitygateway.jpg){class="glboxshadow"}

    - **IPv6 Address**: GL.iNet 라우터에서는 기본적으로 IPv6가 비활성화되어 있습니다. IPv6 주소를 사용하려면 라우터에서 [IPv6](https://docs.gl-inet.com/router/en/4/interface_guide/ipv6/)를 활성화하세요.

    - **Listen Port**: WireGuard 서버가 수신 대기하는 UDP 포트입니다. 기본값은 일반적으로 사용되는 WireGuard 포트인 `51820`입니다. 네트워크에서 해당 포트를 이미 사용 중인 경우가 아니면 기본값을 유지하세요. 포트를 변경하면 각 클라이언트의 `Endpoint`와 상위 라우터의 포트 포워딩 규칙도 설정에 맞게 업데이트하세요.

    - **Enable Obfuscation**: 활성화하면 서버가 AmneziaWG를 사용하며, AmneziaWG 난독화를 지원하는 클라이언트가 필요합니다. 매개변수에 익숙하지 않다면 기본 난독화 설정을 유지하는 것이 좋습니다. 다음 링크를 참고하세요.

        - [GL.iNet 라우터의 AmneziaWG 난독화](https://docs.gl-inet.com/router/en/4/faq/amneziawg_obfuscation/)<br>
        - [GL.iNet 라우터에서 VPN 난독화 설정하기](https://docs.gl-inet.com/router/en/4/tutorials/how_to_set_up_vpn_obfuscation_on_glinet_routers/)

3. 프로필을 추가하세요.

    **Profiles** 탭으로 전환하고 **Add** 버튼을 클릭하여 기기용 프로필을 생성하세요.

    ![프로필 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/add_profiles.png){class="glboxshadow"}

    알아보기 쉬운 이름을 지정하고 **Apply**를 클릭하여 계속하세요.

    ![프로필 이름](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/add_profiles_name.png){class="glboxshadow"}

    고급 설정이 필요하면 **Set More**를 클릭하세요. 그런 다음 **Apply**를 클릭하여 계속하세요.

    ![프로필 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/add_profiles_set_more.png){class="glboxshadow"}

    ??? "필요한 경우 라우팅 규칙 추가하기"

        대부분의 경우 라우팅 규칙을 추가할 필요가 없습니다.

        서버에서 WireGuard 클라이언트의 LAN 기기에 액세스하려면 **WireGuard Server** 페이지의 **Route Rules** 탭으로 전환하여 라우팅 규칙을 설정하세요. 자세한 안내는 [여기](https://docs.gl-inet.com/router/en/4/tutorials/wireguard_server_access_to_client_lan_side/)를 클릭하세요.

        ![라우팅 규칙](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/route_rules.png){class="glboxshadow"}

        그렇지 않으면 4단계로 이동하여 클라이언트 구성을 다운로드하세요.

4. 구성을 다운로드하세요.

    프로필을 추가하고 적용하면 QR 코드, 일반 텍스트, .conf 파일의 세 가지 형식으로 구성이 생성됩니다. 원하는 방법으로 구성을 가져오세요.

    - **QR code**: WireGuard 앱이 설치된 단말 기기(예: 스마트폰, 태블릿, 노트북)에 적합합니다. 특정 기기를 WireGuard 클라이언트로 설정하려면 WireGuard 앱을 열고 QR 코드를 스캔하세요. 구성이 자동으로 가져와집니다.

        ![클라이언트 구성 QR 코드](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/download_config_qrcode.png){class="glboxshadow"}

    - **Plain text**: 일반 텍스트 형식으로 구성 세부 정보를 검토하고, WireGuard 앱이나 GL.iNet 라우터 등에서 수동으로 구성할 수 있도록 다른 곳에 간편하게 복사하여 붙여넣을 수 있습니다.

        ![클라이언트 구성 일반 텍스트](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/download_config_text.png){class="glboxshadow"}

    - **.conf file**: **Download** 버튼을 클릭하여 .conf 파일을 로컬 기기에 저장하세요. 이 파일도 편리하게 사용할 수 있으며 WireGuard 앱이나 GL.iNet 라우터에 직접 업로드할 수 있습니다.

        ![클라이언트 구성 파일](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/download_config_file.png){class="glboxshadow"}

    필요한 경우 공인 IP, DDNS 도메인, 현재 WAN IP 중에서 서버 주소를 지정할 수 있습니다. 이 기능은 펌웨어 v4.8부터 사용할 수 있습니다. 변경하면 구성 파일의 서버 주소도 동시에 업데이트됩니다.

    예를 들어 네트워크의 공인 IP가 자주 변경된다면 [DDNS](https://docs.gl-inet.com/router/en/4/interface_guide/ddns/)를 활성화하고 DDNS 도메인을 서버 주소로 사용하는 것이 좋습니다.

    ![서버 주소 변경](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/change_server_address.png){class="glboxshadow"}

5. WireGuard 서버를 시작하세요.

    오른쪽 위에 있는 **Start** 버튼을 클릭하여 WireGuard 서버를 시작하세요.

    ![WireGuard 서버 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/start_wgserver.png){class="glboxshadow"}

    같은 페이지에 연결 상태가 표시됩니다.

    ![WireGuard 서버 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/wgserver_status.png){class="glboxshadow"}

## WireGuard 서버가 정상적으로 작동하는지 확인하기 {#check-if-wireguard-server-is-working-properly}

### 서버 상태 확인하기 {#verify-server-status}

펌웨어 v4.8부터 **WireGuard Server** 페이지에서 서버 연결 상태를 확인할 수 있습니다.

업로드/다운로드 트래픽 통계와 온라인으로 연결된 기기가 표시되면 WireGuard 서버가 실행 중이며 WireGuard 클라이언트가 연결되어 있다는 의미입니다.

![연결된 WireGuard 서버](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/wgserver_status.png){class="glboxshadow"}

트래픽이 0이고 클라이언트가 0으로 표시되면 연결된 WireGuard 클라이언트가 없다는 의미입니다.

![클라이언트가 없는 WireGuard 서버](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/wgserver_status_no_client.png){class="glboxshadow"}

펌웨어 v4.7 이하에서는 **VPN Dashboard** 페이지에서 서버 연결 상태를 확인하세요.

### 클라이언트 IP 확인하기 {#verify-clients-ip}

서버에 성공적으로 연결되었는지 확인하려면 앞서 내보낸 WireGuard 구성을 다른 네트워크의 기기(서버와 동일한 로컬 네트워크가 아닌 기기)에 가져오세요. 그런 다음 웹 브라우저를 열고 IP 주소와 위치를 검색하세요. IP 주소와 위치가 인터넷 서비스 제공업체의 IP가 아닌 VPN 서버의 IP 및 위치와 일치하면 VPN 연결이 성공한 것입니다.

가장 간단한 방법은 공식 [WireGuard 앱](https://www.wireguard.com/install){target="_blank"}이 설치된 스마트폰을 사용하는 것입니다. 먼저 스마트폰의 Wi-Fi를 비활성화하고 셀룰러 데이터(4G/5G)만으로 인터넷에 연결하세요. 그런 다음 WireGuard 앱을 열고 구성 파일을 가져온 후 연결을 시작하세요. 스마트폰에서 인터넷에 액세스할 수 있는지, IP 주소가 WireGuard 서버의 IP와 일치하는지 확인하세요.

연결에 실패하는 일반적인 원인은 다음과 같습니다.

* 인터넷 서비스 제공업체가 공인 IP 주소를 할당하지 않습니다. [여기](#make-sure-you-have-a-public-ip-address)를 확인하세요.
* 포트 포워딩을 설정해야 할 수 있습니다. [여기](#confirm-if-port-forwarding-is-required)를 확인하세요.
* 인터넷 서비스 제공업체가 WireGuard 서버에서 사용하는 포트를 차단합니다. 다른 포트로 변경하거나 인터넷 서비스 제공업체에 문의하여 추가 지원을 받으세요.
* 일부 국가/지역에서는 VPN 연결을 차단할 수 있습니다.

## 서버 옵션 {#server-options}

서버 옵션에는 서버의 LAN에 대한 원격 액세스, IP 마스커레이딩 등 서버 측 고급 설정이 포함되어 있습니다. 필요에 따라 설정하세요.

펌웨어 v4.8 이상에서는 **WireGuard Server**로 이동하고 오른쪽 위의 **Options**를 클릭하세요.

![WireGuard 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/wgserver_options1.png){class="glboxshadow"}

펌웨어 v4.7 이하에서는 **VPN Dashboard** -> **VPN Server**로 이동하고 톱니바퀴 아이콘을 클릭하여 WireGuard 옵션에 액세스하세요.

![WireGuard 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/wgserver_options2.png){class="glboxshadow"}

팝업 창에 다음 기능이 표시됩니다.

![WireGuard 서버 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/wgserver_options3.png){class="glboxshadow"}

- **Allow Remote Access to the LAN Subnet**: 활성화하면 VPN 터널을 통해 서버의 LAN 서브넷 내부 리소스에 액세스할 수 있습니다.

- **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소가 라우터의 VPN 터널 IP로 다시 작성됩니다. 원격 피어가 로컬 LAN 서브넷을 알고 있는 사이트 간 연결(site-to-site) 구성에서만 비활성화하세요.

    아래 그림과 같이 IP 마스커레이딩이 활성화된 상태에서 홈 LAN의 NAS(192.168.8.100)가 터널을 통해 여행 중 사용하는 노트북(192.168.10.200)으로 트래픽을 보내면, 홈 라우터는 출발지 IP를 `192.168.8.100`에서 VPN 서버의 터널 주소인 `10.1.0.1`로 다시 작성합니다. 따라서 원격 측에서는 트래픽이 서버의 로컬 LAN이 아닌 서버에서 시작된 것으로 보입니다.

    ![WireGuard 서버 IP 마스커레이딩](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_server/ip_masquerading.png){class="glboxshadow"}

- **MTU**: Maximum Transmission Unit(최대 전송 단위)의 약자입니다. 터널에 설정한 MTU 값이 구성 파일의 MTU 설정보다 우선 적용됩니다.

- **Client to Client**: 활성화하면 이 서버에 연결된 VPN 클라이언트가 각자의 VPN 터널 IP를 통해 서로 액세스할 수 있습니다.

    Client-to-Client는 각 클라이언트의 터널 IP 주소만 알립니다. 각 VPN 클라이언트 뒤에 있는 로컬 LAN 서브넷을 자동으로 노출하지는 않습니다. 클라이언트가 서로의 LAN 서브넷에 액세스할 수 있도록 하려면 VPN 서버에 라우팅 규칙을 추가하여 해당 원격 LAN 서브넷을 알리세요.

## WireGuard 앱 설치 {#wireguard-app-install}

[WireGuard 공식 웹사이트](https://www.wireguard.com/install){target="_blank"}에서 WireGuard 앱을 다운로드하세요.

---

WireGuard®는 Jason A.Donenfeld의 등록 상표입니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
