# WireGuard로 외부 네트워크의 RDP 연결 보호하기 {#securing-rdp-from-an-external-network-with-wireguard}

외부 네트워크에서 PC에 원격으로 액세스하거나 반대 방향으로 액세스해야 할 수 있습니다. 직접 구축한 WireGuard 터널을 통해 액세스하는 것은 안전한 방법입니다. 포트 포워딩을 설정하고 공인 IP 주소로 PC에 직접 액세스하는 것보다 보안성이 높습니다. 터널을 설정한 후에는 **Windows Remote Desktop**을 사용하여 어디서든 PC에 액세스할 수 있습니다.

이 튜토리얼에서는 GL.iNet 라우터 두 대를 예로 사용하여 WireGuard 네트워크를 통해 Windows RDP를 보호하는 방법을 설명합니다.

## 토폴로지 {#topology}

![WireGuard를 통한 RDP 연결 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/wgrdp.jpg){class="glboxshadow"}

## 설정 단계 {#setup-steps}

1. WireGuard 네트워크를 구축하세요.

    먼저 GL.iNet 라우터 두 대를 사용하여 WireGuard 서버와 WireGuard 클라이언트를 직접 설정하세요. [GL.iNet 라우터 두 대로 나만의 WireGuard 서버 구축하기](build_your_own_wireguard_home_server_with_two_glinet_routers.md)를 참고하세요.

2. WireGuard 서버가 클라이언트 LAN에 액세스하도록 허용하세요.

    서버와 클라이언트 간 양방향 액세스를 활성화하려면 먼저 서버가 클라이언트 LAN 측에 액세스하도록 허용하세요. [서버에서 WireGuard 클라이언트의 LAN에 액세스하는 방법](wireguard_server_access_to_client_lan_side.md)을 참고하세요.

    펌웨어 버전에 따라 단계가 다를 수 있습니다.

3. WireGuard 클라이언트가 서버 LAN에 액세스하도록 허용하세요.

    이 단계는 펌웨어 버전에 따라 다를 수 있습니다. 아래에서 WireGuard 클라이언트로 설정한 라우터의 펌웨어 버전을 선택하여 참고하세요.

    ??? note "펌웨어 v4.7 이하"

        WireGuard 클라이언트에 로그인하고 **VPN** -> **VPN Dashboard**로 이동하세요. **VPN Server**를 찾아 오른쪽의 톱니바퀴 아이콘을 클릭하세요.

        ![WireGuard 서버 옵션 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/wgserver_options1.png){class="glboxshadow"}

        팝업 창에서 **Remote Access LAN**을 활성화하고 **Apply**를 클릭하세요.

        ![LAN 원격 액세스 활성화하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/wgserver_options2.png){class="glboxshadow"}

    ??? note "펌웨어 v4.8 이상"

        WireGuard 클라이언트에 로그인하고 **VPN** -> **WireGuard Server**로 이동하세요. 오른쪽 위의 **Options**를 클릭하세요.

        ![펌웨어 v4.8 이상의 WireGuard 서버 옵션 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/wgserver_options1_v4.8.png){class="glboxshadow"}

        팝업 창에서 **Allow Remote Access to the LAN Subnet**을 활성화하고 **Apply**를 클릭하세요.

        ![LAN 서브넷 원격 액세스 활성화하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/wgserver_options2_v4.8.png){class="glboxshadow"}

4. 액세스할 컴퓨터를 VPN 서버에 연결하고 해당 컴퓨터의 LAN IP 주소를 확인하세요.

    다음 예에서 서버 측 PC의 IP 주소는 **192.168.29.123**입니다.

5. 서버 측 PC에 액세스할 수 있도록 설정하세요.

    서버 측 PC에서 **System Settings**로 이동하여 **Remote Desktop**을 클릭하세요.

    ![원격 데스크톱 설정 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/rdp1.jpg){class="glboxshadow"}

    **Remote Desktop**을 활성화하고 **Confirm**을 클릭하세요.

    ![원격 데스크톱 활성화하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/rdp2.jpg){class="glboxshadow"}

    ![원격 데스크톱 활성화 확인하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/rdp3.jpg){class="glboxshadow"}

6. 클라이언트 측 노트북에서 원격으로 액세스하세요.

    검색 창에서 **Remote Desktop Connection**을 검색하세요.

    ![원격 데스크톱 연결 검색하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/rdp4.jpg){class="glboxshadow"}

    앱을 실행하고 서버 측 PC의 IP 주소(예: **192.168.29.123**)를 입력하세요.

    ![서버 측 PC의 IP 주소 입력하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/rdp5.jpg){class="glboxshadow"}

    서버 측 PC의 자격 증명을 입력하여 연결하세요.

    ![자격 증명 입력하기](https://static.gl-inet.com/docs/router/en/4/tutorials/wireguard_rdp/rdp6.jpg){class="glboxshadow"}

    이제 서버 측 PC를 원격으로 제어할 수 있습니다.

    반대 방향으로 액세스하려면 서버 측 PC와 클라이언트 측 노트북의 역할을 바꾸어 단계를 진행하세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
