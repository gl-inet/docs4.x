# VPN 클라이언트 프로필 {#vpn-client-profile}

**참고**: 이 페이지는 펌웨어 v4.9에서 도입되었습니다.

---

웹 관리 패널 왼쪽에서 **VPN** -> **VPN Client Profile**로 이동하세요.

펌웨어 v4.9부터 [OpenVPN 클라이언트](openvpn_client.md)와 [WireGuard 클라이언트](wireguard_client.md)가 하나의 **VPN Client Profile** 페이지로 통합되어 더 간편하게 관리할 수 있습니다. 레이아웃이 약간 조정되었지만 핵심 기능은 변경되지 않았습니다. 필요한 경우 기존의 개별 가이드를 계속 참조할 수 있습니다.

이 페이지에서는 일부 통합 VPN 서비스에 로그인하고 프로필을 간편하게 다운로드하여 VPN에 연결하거나, 다른 VPN 제공업체의 웹사이트에서 내보낸 구성 파일을 수동으로 업로드할 수 있습니다. 필요한 경우 오른쪽 상단에서 VPN 프로토콜을 전환할 수 있습니다.

## WireGuard {#wireguard}

WireGuard®는 최첨단 암호화 기술로 구축된 가볍고 성능이 뛰어난 최신 VPN입니다. IPsec에 비해 속도, 단순성, 실용성이 뛰어나며 OpenVPN보다 성능이 훨씬 우수합니다.

GL.iNet 라우터는 다음 VPN 제공업체에 대한 WireGuard 지원을 기본 제공합니다. 유효한 구독이 있다면 **VPN Client Profile** 페이지에 서비스 자격 증명을 입력하여 빠르게 설정을 완료할 수 있습니다.

* AzireVPN
* Hide.me
* IPVanish
* Mullvad
* NordVPN
* PIA (Private Internet Access)
* PureVPN
* Surfshark
* Windscribe
* X-VPN

**참고**: X-VPN은 펌웨어 v4.11에서 도입되었습니다.

![WireGuard 프로필](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/wg.png){class="glboxshadow"}

다른 WireGuard 서비스 제공업체를 구독하는 경우 해당 웹사이트에서 구성 파일을 다운로드한 다음 **Add Manually**를 클릭하여 파일을 라우터에 업로드하고 VPN에 연결하세요.

![WireGuard 구성 수동 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/wg_manual.png){class="glboxshadow"}

구성 파일을 다운로드하는 방법을 모르면 [여기](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md)를 참조하거나 해당 제공업체의 지원팀에 문의하세요.

---

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"}을 예로 설명합니다.

1. **VPN Client Profile** 페이지에서 **AzireVPN**을 클릭하세요.

    ![WireGuard AzireVPN 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/wg_azirevpn.png){class="glboxshadow"}

2. **Username**과 **Password**를 입력한 다음 **Save and Continue**를 클릭하세요.

    ![AzireVPN 자격 증명 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/azirevpn1.png){class="glboxshadow"}

    시스템이 사용 가능한 모든 서버의 구성 파일을 생성합니다.

    ![AzireVPN 구성 파일 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/azirevpn2.png){class="glboxshadow"}

3. 실제 필요에 따라 아래의 해당 안내를 참조하세요.

    ??? note "경우 1. 연결된 모든 클라이언트가 VPN을 통해 인터넷에 액세스하도록 하려면 다음 단계를 따르세요."

        1. 원하는 서버를 선택하고 오른쪽의 점 세 개 아이콘을 클릭하여 연결을 시작하세요.

            ![AzireVPN 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/azirevpn3.png){class="glboxshadow"}

        2. 연결되면 구성 파일 옆에 녹색 점이 표시됩니다.

            ![AzireVPN 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/azirevpn4.png){class="glboxshadow"}

            이제 VPN 연결이 활성화되었으며, 이 라우터에 연결된 모든 클라이언트는 VPN을 통해 안전하게 인터넷에 액세스하게 됩니다.

        3. (선택 사항) VPN 연결이 예기치 않게 끊어질 때 시스템이 로컬 네트워크의 모든 인터넷 액세스를 자동으로 차단하여 실제 IP 주소와 온라인 데이터의 노출을 방지하고 개인정보 보호와 보안을 지속적으로 유지하도록 하려면 **VPN Dashboard**로 이동하여 **Kill Switch**를 활성화하세요.

            * 개별 VPN 터널마다 킬 스위치를 설정하려면 [여기](vpn_dashboard.md#tunnel-options)를 참조하세요.

            * 전역 VPN 연결에 킬 스위치(즉, 향상된 킬 스위치)를 설정하려면 [여기](vpn_dashboard.md#all-other-traffic)를 참조하세요.

    ??? note "경우 2. VPN 정책을 직접 구성하려면 다음 단계를 따르세요."

        1. 하단의 **Go to Dashboard**를 클릭하세요.

            ![VPN 대시보드로 이동](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/azirevpn5.png){class="glboxshadow"}

        2. 그러면 VPN 정책을 구성할 수 있는 **VPN Dashboard**로 이동합니다. 자세한 내용은 [여기](vpn_dashboard.md#add-vpn-tunnel)를 클릭하세요.

## OpenVPN {#openvpn}

OpenVPN은 가상 사설망 기술을 사용하여 안전한 사이트 간 연결 또는 지점 간 연결을 설정하는 오픈 소스 VPN 프로토콜입니다.

GL.iNet 라우터는 [NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&aff_id=12016&url_id=902){target="_blank"}에 대한 OpenVPN 지원을 기본 제공합니다. 유효한 구독이 있다면 **VPN Client Profile** 페이지에 서비스 자격 증명을 입력하여 빠르게 설정을 완료할 수 있습니다.

![OpenVPN 프로필](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/ovpn.png){class="glboxshadow"}

다른 OpenVPN 서비스 제공업체를 구독하는 경우 해당 웹사이트에서 구성 파일을 다운로드한 다음 **Add Manually**를 클릭하여 파일을 라우터에 업로드하고 VPN에 연결하세요.

![OpenVPN 구성 수동 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/vpn_client_profile/ovpn_manual.png){class="glboxshadow"}

구성 파일을 다운로드하는 방법을 모르면 [여기](openvpn_client.md#get-configuration-files-from-openvpn-service-providers)를 참조하거나 해당 제공업체의 지원팀에 문의하세요.

---

관련 문서

- [VPN 대시보드(펌웨어 v4.9)](vpn_dashboard.md)
- [GL.iNet 라우터에서 WireGuard 클라이언트 설정](wireguard_client.md)
- [GL.iNet 라우터에서 OpenVPN 클라이언트 설정](openvpn_client.md)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
