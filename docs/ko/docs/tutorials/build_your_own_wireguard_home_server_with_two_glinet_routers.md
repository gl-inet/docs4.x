# GL.iNet 라우터 두 대로 나만의 WireGuard 홈 서버 구축하기 {#build-your-own-wireguard-home-server-with-two-glinet-routers}

이 문서에서는 가정용 라우터를 WireGuard VPN 서버로, 여행용 라우터를 WireGuard VPN 클라이언트로 설정하여 원격으로 연결하는 방법을 안내합니다. 이렇게 하면 어디서든 여행용 라우터로 집의 IP 주소를 사용할 수 있습니다.

다음 동영상을 시청하거나 아래 단계를 참고하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/7mJXA5MfMb8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(이 동영상에서는 GL-MT5000 (Brume 3)과 GL-MT3600BE (Beryl 7)를 사용하여 VPN 설정을 시연합니다.)</small>

아래 단계에서는 GL-MT6000 (Flint 2)과 GL-MT3000 (Beryl AX)을 예로 사용합니다.

- 가정용 라우터인 GL-MT6000을 WireGuard VPN 서버로 설정합니다. 무선 기능이 필요하지 않다면 보안 게이트웨이 GL-MT2500이나 다른 모델도 고려할 수 있습니다.

- 여행용 라우터인 GL-MT3000을 WireGuard VPN 클라이언트로 설정하여 집의 VPN 서버에 원격으로 연결합니다.

## 나만의 WireGuard 홈 서버를 구축하는 이유 {#why-build-your-own-wireguard-home-server}

1. 집의 IP 주소를 공인 IP로 사용하여 트래픽이 집에서 발생한 것처럼 보이게 할 수 있습니다.
2. 타사 VPN 서비스의 월 이용 요금을 내지 않아도 됩니다.
3. 홈 네트워크로 연결되는 터널을 통해 모든 인터넷 트래픽을 암호화하여 개인정보를 보호할 수 있습니다.
4. 어디서든 집의 기기와 로컬 스트리밍 서비스에 액세스할 수 있습니다.

## 준비 사항 {#preparations}

### 공인 IP가 있는지 확인하기 {#check-if-you-have-a-public-ip}

먼저 GL-MT6000의 WAN 측에 공인 IP 주소가 있어 어디서든 액세스할 수 있는지 확인하세요. 그렇지 않으면 여행 중에 여행용 라우터로 이 서버에 VPN 연결을 설정할 수 없습니다.

공인 IP 주소가 있는지 확인하려면 웹 브라우저를 열고 주소 표시줄에 [ipcheck.ing](https://ipcheck.ing/){target="_blank"}을 입력하세요.

![공인 IP 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/ipcheck.png){class="glboxshadow"}

공인 IP 주소가 표시됩니다. 이 주소가 ISP에서 GL-MT6000에 제공한 WAN IP와 일치하면 공인 IP 주소가 있는 것입니다.

공인 IP 주소가 없다면 다음 방법을 사용할 수 있습니다.

1. 서버의 업스트림에 다른 라우터(예: 주 라우터)가 있다면 해당 라우터에 로그인하여 ISP에서 공인 IP를 받는지 확인하세요.
2. ISP에 공인 IP 주소 할당을 요청하세요. 추가 요금이 부과될 수 있습니다.

### 포트 포워딩이 필요한지 확인하기 {#check-if-port-forwarding-is-required}

??? "GL.iNet을 주 라우터로 사용하는 경우"

    GL.iNet 라우터가 이더넷 케이블로 ISP 모뎀에 직접 연결되어 있다면 이 GL.iNet 라우터가 주 라우터입니다.

    **GL.iNet 라우터가 ISP 모뎀에 직접 연결되어 있는지 확인하는 방법**

    GL.iNet 관리 패널에 로그인하세요. 왼쪽 사이드바에서 **INTERNET**을 선택하세요. 토폴로지와 연결 세부 정보를 확인하세요.

    이더넷으로 직접 연결되어 있다면 "Ethernet" 섹션에 Protocol, IP address, Gateway 등의 세부 정보가 표시됩니다.

    아래 그림에서 표시된 IP Address는 ISP가 이 GL.iNet 라우터에 제공한 WAN IP입니다.

    ![가정용 GL-MT6000 연결 정보](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/mt6000_home.png){class="glboxshadow"}

    이 WAN IP는 공인 IP 주소이므로, 주 라우터로 작동하는 이 GL.iNet 라우터에는 공인 IP가 있으며 **포트 포워딩을 설정할 필요가 없습니다**.

    이 GL.iNet 라우터를 WireGuard 서버로 설정하고 여행용 라우터를 이 서버에 연결하는 WireGuard 클라이언트로 설정하기만 하면 됩니다. 그러면 두 라우터 사이에 VPN 터널이 구축됩니다.

    ![WireGuard 직접 연결 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/topologywg.jpg){class="glboxshadow"}

??? "GL.iNet을 하위 라우터로 사용하는 경우"

    GL.iNet 라우터가 NAT 뒤에 있다면 주 라우터에서 GL.iNet 라우터에 대한 **포트 포워딩**을 설정하세요.

    ![하위 라우터의 WireGuard 연결 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/topologywgtp.jpg){class="glboxshadow"}

    예: TP-Link 라우터를 집의 주 라우터로 사용하는 경우입니다.

    가정용 라우터의 Wi-Fi 또는 LAN에 연결한 다음 웹 관리 패널에 로그인하세요. ISP에서 받은 WAN IP 주소를 확인하세요. 아래 그림의 공인 IP는 **42.200.00.00**(일부 가림 처리)입니다.

    ![TP-Link 주 라우터의 WAN IP](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/tp_home.png){class="glboxshadow"}

    **포트 포워딩을 설정하기 전에 주 라우터에서 GL.iNet 라우터의 IP 주소를 예약하여 GL.iNet 라우터에 고정 IP를 할당할 수 있도록 하는 것을 권장합니다.** 그렇지 않으면 주 라우터나 GL.iNet 라우터가 다시 시작될 때 주 라우터가 GL.iNet 라우터에 다른 IP 주소를 할당하여 포트 포워딩 규칙이 작동하지 않을 수 있습니다.

    그런 다음 주 라우터에서 GL.iNet 라우터에 대한 포트 포워딩을 설정하세요.

    1. "Advanced"로 이동하여 "Virtual Server"를 클릭한 다음 "Add"를 클릭하세요.

    2. Internal IP (Device IP): GL.iNet 라우터에 할당된 IP 주소입니다. TP-Link의 클라이언트 목록에서 확인할 수 있습니다.

    3. External/Internal port: 두 필드 모두에 "51820"을 입력하세요.

    4. Protocol: "All or UDP or TCP/UDP"를 선택할 수 있습니다.

    ![TP-Link 포트 포워딩 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/tp_port1.jpg){class="glboxshadow"}

    **더 많은 [포트 포워딩](how_to_set_up_port_forwarding.md) 예시**

## WireGuard 서버 설정하기 {#set-up-wireguard-server}

1. 웹 관리 패널에 로그인하고 **VPN** -> **WireGuard Server**로 이동하세요. **Generate Configuration**을 클릭하세요(VPN 서버를 처음 설정할 때만 필요).

    ![구성 생성하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/generate_configuration.png){class="glboxshadow"}

2. 구성을 확인하세요.

    아래와 같이 대부분의 경우 기본 구성을 사용할 수 있습니다.

    ![구성 확인하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/wg_configuration.png){class="glboxshadow"}

    - **IPv4 Address**: WireGuard 서버의 터널 IP입니다. 업스트림 라우터의 게이트웨이와 충돌하지 않으면 변경할 필요가 없습니다.

        업스트림 라우터의 게이트웨이와 충돌한다면 **10.1.0.1/24**와 같은 다른 주소로 변경한 다음 **Apply**를 클릭하세요. 연결 문제를 방지하려면 반드시 "/24" CIDR 표기를 포함하세요.

        ![IPv4 구성 변경하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/modify_ipv4.png){class="glboxshadow"}

        예를 들어 GL.iNet 라우터의 업스트림에 Xfinity 라우터가 있다면 Xfinity 라우터의 IP가 10.0.0.1일 수 있습니다. 일부 GL.iNet 라우터를 WireGuard 서버로 설정하면 이 터널 IP와 충돌할 수 있으므로 위와 같이 변경해야 할 수 있습니다. 충돌이 없다면 이 단계를 건너뛰세요.

        ![Xfinity 게이트웨이](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/xfinitygateway.jpg){class="glboxshadow"}

    - **IPv6 Address**: GL.iNet 라우터에서는 IPv6가 기본적으로 비활성화되어 있습니다. IPv6 주소를 사용하려면 라우터에서 [IPv6](../interface_guide/ipv6.md)를 활성화하세요.

    - **Listen Port**: WireGuard 서버는 기본적으로 UDP 포트 `51820`에서 수신 대기합니다. 이 포트를 변경하고 포트 포워딩을 사용한다면 서버의 새 수신 대기 포트로 전달하도록 업스트림 규칙을 업데이트하세요. 각 클라이언트 프로필의 `Endpoint`에는 포워딩된 외부 포트를 사용하세요. 서버에 직접 연결할 수 있다면 서버의 수신 대기 포트를 사용하세요.

    - **Enable Obfuscation**: 활성화하면 이 VPN 서버는 AmneziaWG 난독화 프로토콜을 사용하여 VPN 트래픽을 위장합니다. 기본 난독화 설정을 유지하고, 이러한 매개변수에 익숙한 경우에만 변경하는 것을 권장합니다. 다음 링크를 참고하세요.

        - [GL.iNet 라우터의 AmneziaWG 난독화](../faq/amneziawg_obfuscation.md)  
        - [GL.iNet 라우터에서 VPN 난독화를 설정하는 방법](../tutorials/how_to_set_up_vpn_obfuscation_on_glinet_routers.md)

3. 프로필을 추가하세요.

    **Profiles** 탭으로 전환하고 **Add** 버튼을 클릭하여 기기용 프로필을 생성하세요.

    ![프로필 추가하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/add_profiles.png){class="glboxshadow"}

    알아보기 쉬운 이름을 지정하고 **Apply**를 클릭하여 계속하세요.

    ![프로필 이름 설정하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/add_profiles_name.png){class="glboxshadow"}

    고급 설정이 필요하다면 **Set More**를 클릭하세요. 그런 다음 **Apply**를 클릭하여 계속하세요.

    ![프로필 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/add_profiles_set_more.png){class="glboxshadow"}

    ??? "필요한 경우 라우팅 규칙 추가하기"

        대부분의 경우 라우팅 규칙을 추가할 필요가 없습니다.

        서버에서 WireGuard 클라이언트의 LAN 기기에 액세스하려면 **WireGuard Server** 페이지의 **Route Rules** 탭으로 전환하여 라우팅 규칙을 설정하세요. 자세한 안내는 [여기](../tutorials/wireguard_server_access_to_client_lan_side.md)를 참고하세요.

        ![라우팅 규칙](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/route_rules.png){class="glboxshadow"}

        그렇지 않으면 4단계로 이동하여 클라이언트 구성을 다운로드하세요.

4. 구성을 다운로드하세요.

    프로필을 추가하고 **Apply**를 클릭하면 라우터에서 QR 코드, 일반 텍스트 또는 다운로드 가능한 `.conf` 파일 형식으로 구성을 제공합니다.

    - **QR 코드**: WireGuard 앱으로 QR 코드를 스캔하여 표준 프로필을 가져오세요. 난독화를 활성화했다면 AmneziaWG 또는 이를 지원하는 앱을 사용하세요.

        ![클라이언트 구성 QR 코드](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/download_config_qrcode.png){class="glboxshadow"}

    - **일반 텍스트**: 일반 텍스트 형식에서는 구성 세부 정보를 확인하고, WireGuard 앱이나 GL.iNet 라우터 등에서 수동으로 구성할 수 있도록 다른 곳에 간편하게 복사하여 붙여넣을 수 있습니다.

        ![일반 텍스트 형식의 클라이언트 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/download_config_text.png){class="glboxshadow"}

    - **.conf 파일**: **Download** 버튼을 클릭하여 .conf 파일을 로컬 기기에 저장하세요. 이 파일도 편리하게 사용할 수 있으며 WireGuard 앱이나 GL.iNet 라우터에 직접 업로드할 수 있습니다.

        ![클라이언트 구성 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/download_config_file.png){class="glboxshadow"}

    필요하다면 공인 IP, DDNS 도메인, 현재 WAN IP 중에서 서버 주소를 지정할 수 있습니다. 이 기능은 펌웨어 v4.8부터 제공됩니다. 변경하면 구성 파일의 서버 주소도 동시에 업데이트됩니다.

    예를 들어 네트워크의 공인 IP 주소가 자주 변경된다면 [DDNS](../interface_guide/ddns.md)를 활성화하고 DDNS 도메인을 서버 주소로 사용하세요.

    ![서버 주소 변경하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/change_server_address.png){class="glboxshadow"}

5. 오른쪽 위의 **Start** 버튼을 클릭하여 WireGuard 서버를 시작하세요. 연결 상태가 같은 페이지에 표시됩니다.

    ![WireGuard 서버 시작하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/start_wgserver.png){class="glboxshadow"}

## WireGuard 클라이언트 설정하기 {#set-up-wireguard-client}

### LAN IP 변경하기 {#change-the-lan-ip}

이 튜토리얼에서 예로 사용하는 GL-MT6000과 GL-MT3000의 기본 LAN IP는 모두 **192.168.8.1**이므로, 충돌을 방지하려면 둘 중 하나의 LAN IP를 다른 주소로 변경해야 합니다.

다음은 GL-MT3000(WireGuard 클라이언트)의 LAN IP를 변경하는 단계입니다.

GL-MT3000의 웹 관리 패널에 로그인하고 **NETWORK** -> **LAN**으로 이동하여 LAN IP를 변경하세요. 예를 들어 기본값인 192.168.8.1을 `192.168.20.1`로 변경할 수 있습니다.

![LAN IP 변경하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/change_lan_ip.png){class="glboxshadow"}

### 구성 추가하기 {#add-the-configuration}

GL-MT3000의 웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요. 오른쪽 위의 **WireGuard** 탭을 선택하고 **Add Manually**를 클릭하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **WireGuard Client**로 이동하여 **Add Manually**를 클릭하세요.

![WireGuard 클라이언트 구성 추가하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/addwgclient-1.png){class="glboxshadow"}

왼쪽에서 그룹을 생성하고 이름을 지정한 다음, 업로드할 구성 파일을 선택하거나 오른쪽 업로드 상자로 끌어다 놓으세요.

![그룹 생성 및 구성 파일 업로드](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/addwgclient-2.png){class="glboxshadow"}

파일 검증이 완료되면 **Apply**를 클릭하세요.

![검증된 구성 적용하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/addwgclient-3.png){class="glboxshadow"}

**Manually Add Configuration**을 클릭하여 구성 텍스트를 붙여넣은 다음 **Apply**를 클릭할 수도 있습니다.

![구성 수동 추가하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/addwgclient-4.png){class="glboxshadow"}

![구성 텍스트 붙여넣기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/addwgclient-5.png){class="glboxshadow" width=570}

업로드가 완료되면 구성 파일이 페이지에 표시됩니다.

![업로드된 구성 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/addwgclient-6.png){class="glboxshadow"}

### 연결 시작하기 {#start-the-connection}

점 세 개 아이콘을 클릭한 다음 **Start**를 클릭하세요.

![WireGuard 연결 시작하기](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/wgclientstart.png){class="glboxshadow"}

몇 분 정도 기다리세요. 연결에 성공하면 녹색 점이 켜집니다.

![WireGuard 연결 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/wgclient_connected.png){class="glboxshadow"}

**VPN Dashboard**로 이동하면 클라이언트가 집의 공인 IP로 서버에 연결되어 있는 것을 확인할 수 있습니다. 펌웨어 버전에 따라 페이지가 약간 다를 수 있습니다.

![VPN 대시보드의 클라이언트 연결 상태](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/wgclientup.png){class="glboxshadow"}

GL-MT6000(WireGuard 서버)의 웹 관리 패널에 다시 로그인하고 **VPN** -> **WireGuard Server**로 이동하세요(펌웨어 v4.7 이하에서는 **VPN** -> **VPN Dashboard**로 이동). 여기에서도 클라이언트가 연결되었음을 나타내는 연결 상태를 확인할 수 있습니다.

![펌웨어 v4.8 이상의 서버 연결 상태](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/wgservercon-4.8.png){class="glboxshadow"}
<small>(펌웨어 v4.8 이상의 WireGuard Server 페이지)</small>

![펌웨어 v4.7 이하의 서버 연결 상태](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_wireguard_server/wgservercon-4.7.jpg){class="glboxshadow"}
<small>(펌웨어 v4.7 이하의 VPN Dashboard 페이지)</small>

## 원격 VPN 문제 해결에 미리 대비하기 {#prep-for-remote-vpn-fixes-ahead}

여행을 떠나기 전에 두 라우터를 모두 GoodCloud 계정에 미리 연결하세요. 그러면 구성이나 기타 네트워크 문제로 VPN 연결이 실패할 경우 원격으로 문제를 해결할 수 있습니다. 원격 액세스는 라우터의 전원이 켜져 있고 인터넷에 연결되어 있을 때만 작동합니다.

---

관련 문서

- [GL.iNet 라우터에서 WireGuard 서버 설정하기](../interface_guide/wireguard_server.md)
- [GL.iNet GoodCloud](../interface_guide/cloud.md)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
