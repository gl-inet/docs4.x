# VPN 클라이언트의 DNS 쿼리를 VPN 서버의 업스트림 DNS로 라우팅하는 방법 {#how-to-route-vpn-client-dns-queries-to-the-vpn-servers-upstream-dns}

이 튜토리얼에서는 VPN 클라이언트의 모든 DNS 쿼리를 VPN 서버의 업스트림에 있는 기본 라우터의 LAN 측에 직접 구축한 DNS 서버로 리디렉션하는 단계를 설명합니다.

## 네트워크 구성 {#topology}

이 튜토리얼에서는 **Flint 3 (GL-BE9300)**와 **Slate 7 (GL-BE3600)**을 예로 사용합니다.

Flint 3는 업스트림 네트워크에 기본 라우터가 있는 VPN 서버이며, Slate 7은 Flint 3에 연결하는 VPN 클라이언트입니다.

VPN 서버와 클라이언트 사이에 VPN 터널이 설정되면 기본적으로 VPN 클라이언트의 DNS 쿼리는 먼저 VPN 서버로 전송된 다음 기본 라우터로 전달됩니다. 마지막으로 기본 라우터의 WAN에 설정된 ISP 할당 DNS 서버에서 도메인 이름을 확인합니다.

![네트워크 구성 1](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/topology-1.jpg){class="glboxshadow"}

그러나 기본 라우터에 자체 호스팅 DNS 서버(IP 주소 `192.168.1.13`)를 구축한 경우 DNS 쿼리를 이 서버로 라우팅하려면 추가 설정이 필요합니다.

![네트워크 구성 2](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/topology-2.jpg){class="glboxshadow"}

## 설정 {#setup}

1. Flint 3의 웹 관리 패널에 로그인하고 **NETWORK** -> **DNS**로 이동하세요. DNS Server Mode를 **Manual DNS**로 전환하고 DNS 서버의 IP 주소를 입력하세요.

    ![수동 DNS 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/manual_dns.png){class="glboxshadow"}

2. **VPN** -> **WireGuard Server**로 이동하고 **Configuration** 탭을 선택하세요. IPv4 Address 필드에는 라우터 모델과 펌웨어 버전에 따라 일반적으로 `10.0.0.1/24` 또는 `10.1.0.1/24`가 표시됩니다. 4단계에서 사용할 수 있도록 프리픽스 길이를 제외한 IP 주소(예: `10.0.0.1`)를 기록하세요.

    ![서버 IP](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/server_ip.png){class="glboxshadow"}

3. **Profiles** 탭으로 전환하여 클라이언트 구성을 추가하고 Slate 7용 프로필을 내보내세요.

    ![프로필 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/add_profile.png){class="glboxshadow"}

4. 프로필을 열고 DNS가 2단계에서 확인한 VPN 서버의 IP 주소로 설정되어 있는지 확인하세요.

    DNS 확인 실패를 방지하기 위해 "64.6.64.6"이 있으면 삭제한 다음 변경 사항을 저장하세요.

    ![구성 편집](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/edit_config.png){class="glboxshadow"}

5. Flint 3의 웹 관리 패널에서 **WireGuard Server** 페이지 상단의 **Start** 버튼을 클릭하여 서버를 실행하세요.

    ![서버 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/start_server.png){class="glboxshadow"}

6. Slate 7의 웹 관리 패널에 로그인하세요. 펌웨어 v4.9 이상에서는 **VPN** -> **VPN Client Profile**로 이동하고 오른쪽 위의 **WireGuard** 탭을 선택하세요. 펌웨어 v4.8 이하에서는 **VPN** -> **WireGuard Client**로 이동하세요.

    **Add Manually**를 클릭하고 편집한 프로필을 업로드하세요.

    ![구성 업로드](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/upload_config.png){class="glboxshadow"}

7. 점 3개 아이콘을 클릭하고 **Start**를 선택하여 VPN 연결을 설정하세요.

    ![클라이언트 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/start_client.png){class="glboxshadow"}

    약 1분 정도 기다리세요. 상태 표시등이 녹색으로 바뀌면 VPN 연결이 완료된 것입니다.

    ![WireGuard 클라이언트 연결 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/wg_client_connected.png){class="glboxshadow"}

## DNS 확인 동작 검증 {#verify-dns-resolution}

VPN 클라이언트에서 다음 명령을 실행하여 DNS 트래픽을 캡처하세요. 모든 VPN 클라이언트 DNS 트래픽이 VPN 서버(이 예에서는 `10.0.0.1`)로 전송되는 것을 확인할 수 있습니다.

![클라이언트 DNS 트래픽](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/client_dns_traffic.png){class="glboxshadow"}

VPN 서버에서 다음 명령을 실행하여 DNS 트래픽을 캡처하세요. 모든 VPN 클라이언트 DNS 트래픽이 최종적으로 자체 호스팅 DNS 서버(이 예에서는 `192.168.1.13`)로 전송되는 것을 확인할 수 있습니다.

![서버 DNS 트래픽](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/server_dns_traffic.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
