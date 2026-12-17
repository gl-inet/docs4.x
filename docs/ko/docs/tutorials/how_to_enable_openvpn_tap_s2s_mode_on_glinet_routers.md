# GL.iNet 라우터에서 OpenVPN TAP-S2S 모드를 활성화하는 방법 {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

OpenVPN TAP-S2S(사이트 간 연결, site-to-site) 모드는 OpenVPN 터널을 통해 두 GL.iNet 라우터의 LAN을 연결합니다.

TAP-S2S는 다음과 같은 경우에 유용합니다.

- 서로 분리된 두 LAN을 연결하여 양쪽 LAN의 기기가 서로 통신하도록 할 때
- 클라이언트 LAN의 인터넷 트래픽을 서버 라우터를 통해 전달할 때

이 튜토리얼에서는 **GL-MT6000**을 OpenVPN 서버 라우터로, **GL-X3000**을 OpenVPN 클라이언트 라우터로 사용합니다.

## TAP-S2S 모드와 TUN 모드 비교 {#tap-s2s-vs-tun-mode}

OpenVPN에서 TAP은 계층 2 이더넷 브리징을 사용하고, TUN은 계층 3 IP 라우팅을 사용합니다.

각 모드의 네트워크 토폴로지는 다음과 같습니다.

![TAP-S2S 네트워크 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(TAP-S2S 네트워크 토폴로지)</small>

![TUN 네트워크 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(TUN 네트워크 토폴로지)</small>

주요 차이점은 다음과 같습니다.

| 동작 | TAP-S2S 모드 | TUN 모드 |
|---|---|---|
| GL-X3000의 LAN에서 GL-MT6000의 웹 관리 패널에 액세스 | 가상 IP 주소를 사용하지 않음 | 가상 IP 주소를 사용함 |
| GL-X3000의 LAN에서 GL-X3000의 웹 관리 패널에 액세스 | 가상 IP 주소를 사용함 | 가상 IP 주소를 사용하지 않음 |
| GL-X3000의 LAN에서 대상 기기의 IP 주소로 GL-MT6000의 LAN 기기에 액세스 | 직접 액세스 가능 | 추가 라우팅 또는 설정 필요 |
| GL-X3000 네트워크의 인터넷 액세스 | 트래픽이 GL-MT6000을 통과함 | 트래픽이 GL-X3000의 인터넷 연결을 직접 사용함 |
| 클라이언트 네트워크에 적용되는 VPN 정책 | GL-MT6000의 정책이 적용됨 | GL-X3000의 정책을 적용할 수 있음 |

두 LAN 간에 직접 통신해야 하는 경우 TAP-S2S를 선택하세요. 라우팅 기반 VPN 액세스와 독립적인 클라이언트 측 네트워크 정책이 필요한 경우 TUN 모드를 선택하세요.

## 사전 요구 사항 {#prerequisites}

시작하기 전에 다음 사항을 확인하세요.

- 두 라우터 모두 펌웨어 v4.5 이상을 실행해야 합니다. 최상의 호환성과 최신 수정 사항을 적용하려면 두 라우터를 모두 최신 펌웨어로 업데이트하세요.
- 서버 라우터에는 공인 IP 주소가 있어야 합니다.
- 서버 라우터에서 OpenVPN 서버를 실행해야 합니다.
- 클라이언트 라우터에서 OpenVPN 클라이언트를 실행해야 합니다.
- 두 라우터가 모두 인터넷에 연결되어 있는지 확인하세요.

## OpenVPN 서버 설정 {#set-up-openvpn-server}

1. GL-MT6000의 웹 관리 패널에 로그인하고 **VPN** -> **OpenVPN Server**로 이동하세요.

2. 기기 모드로 **TAP-S2S**를 선택한 다음 **Apply**를 클릭하세요.

    ![TAP-S2S 모드 선택하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. OpenVPN Server 페이지 하단에서 **Export Client Configuration**을 클릭하세요.

    ![클라이언트 구성 내보내기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    팝업 창에서 **Export**를 클릭하여 나중에 사용할 클라이언트 구성 파일을 다운로드하세요.

    ![클라이언트 구성 파일 다운로드하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip

        1. 위에 표시된 주소는 VPN 구성에 사용되는 서버 주소입니다. 서버의 공인 IP 주소, DDNS 도메인 또는 현재 WAN IP 주소를 사용할 수 있습니다.

        2. 서버의 공인 IP 주소가 자주 변경되는 경우 DDNS를 활성화하여 DDNS 도메인을 서버 주소로 사용할 수 있습니다.

        3. 펌웨어 v4.8부터 공인 IP 주소, DDNS 도메인 및 현재 WAN IP 주소 중에서 서버 주소를 지정할 수 있습니다. 주소를 변경하면 구성 파일의 서버 주소도 함께 업데이트됩니다.

4. 오른쪽 상단의 **Start**를 클릭하여 서버를 시작하세요.

    ![OpenVPN 서버 시작하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## OpenVPN 클라이언트 설정 {#set-up-openvpn-client}

1. GL-X3000의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Client Profile**로 이동한 다음 오른쪽 상단의 **OpenVPN** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **OpenVPN Client**로 이동하세요.

2. **Add Manually**를 클릭하세요.

    ![클라이언트 수동으로 추가하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. 왼쪽 사이드바에 그룹이 자동으로 생성됩니다. 알아보기 쉬운 그룹 이름을 지정하고 확인 표시 아이콘을 클릭하세요.

    오른쪽의 업로드 영역에 구성 파일을 업로드하세요.

    ![구성 파일 업로드하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    구성 파일 검증이 완료되면 **Apply**를 클릭하세요.

    ![업로드한 구성 적용하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. 구성 파일이 클라이언트 라우터에 업로드됩니다. 오른쪽의 점 세 개 아이콘을 클릭하고 **Start**를 클릭하여 연결을 시작하세요.

    ![OpenVPN 연결 시작하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## 연결 확인 {#verify-the-connection}

TAP-S2S 연결이 설정되면 클라이언트 라우터의 기본 LAN이 서버 라우터의 LAN에 브리지로 연결됩니다. IP 주소를 자동으로 받도록 설정된 기기는 서버 라우터의 DHCP 서버에서 주소를 받아야 합니다.

다음 방법으로 연결을 확인할 수 있습니다.

??? note "VPN 상태 확인"

    클라이언트 라우터에서 **VPN** -> **VPN Dashboard**로 이동하여 OpenVPN 연결이 활성화되어 있는지 확인하세요.

??? note "클라이언트 라우터의 IP 주소 확인"

    TAP-S2S가 연결되면 클라이언트 라우터의 IP 주소가 변경됩니다. 새 IP 주소를 찾으려면 서버 라우터의 웹 관리 패널에 로그인하고 **Clients**로 이동하세요.

    아래와 같이 클라이언트 라우터를 찾아 할당된 IP 주소를 확인하세요.

    ![클라이언트 라우터의 새 IP 주소 확인하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    다음 중 하나가 발생하면 클라이언트 라우터가 이전 네트워크 상태로 돌아가고 원래 IP 주소가 복원됩니다.

    - 서버 라우터의 네트워크 연결이 끊깁니다.
    - 서버 라우터의 웹 관리 패널에서 OpenVPN 서버를 끕니다.
    - 클라이언트 라우터의 웹 관리 패널에서 OpenVPN 클라이언트를 끕니다.

??? note "연결된 기기의 네트워크 설정 확인"

    클라이언트 라우터의 기본 LAN에 연결된 컴퓨터에서 IP 주소, 서브넷 마스크 및 기본 게이트웨이를 확인하세요.

    컴퓨터에는 서버 라우터의 LAN 서브넷에 속하는 IP 주소가 할당되어 있어야 하며, 서버 라우터의 LAN IP 주소를 기본 게이트웨이로 사용해야 합니다.

    컴퓨터가 여전히 클라이언트 라우터의 원래 서브넷 주소를 사용하는 경우 네트워크에 다시 연결하거나 DHCP 임대를 갱신하세요.

??? note "두 사이트 간 액세스 테스트"

    클라이언트 라우터의 LAN에 연결된 기기에서 대상 기기의 IP 주소를 사용하여 서버 라우터의 LAN 기기에 액세스하세요. 예를 들어 NAS 웹 인터페이스나 사용 가능한 다른 로컬 서비스를 여세요.

    반대 방향으로도 테스트하여 양방향 액세스를 확인하세요.

    대상 기기가 ICMP 에코 요청을 허용하는 경우 `ping`을 사용할 수도 있습니다. 대상 기기의 방화벽이 이러한 요청을 차단할 수 있으므로, ping 실패만으로 VPN에 문제가 있다고 단정할 수는 없습니다.

## 제한 사항 {#limitations}

TAP-S2S는 **Global Proxy** 모드만 지원합니다. TAP-S2S가 활성화된 동안에는 클라이언트 라우터에 설정된 VPN 정책이 적용되지 않습니다. 클라이언트 네트워크의 인터넷 트래픽은 서버 라우터에 설정된 VPN 정책을 따릅니다.

OpenVPN 터널이 TAP-S2S 모드로 연결되면 클라이언트 라우터에서 다음 기능을 사용할 수 없습니다.

- OpenVPN Server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
