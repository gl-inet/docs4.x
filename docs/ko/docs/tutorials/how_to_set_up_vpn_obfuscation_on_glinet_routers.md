# GL.iNet 라우터에서 VPN 난독화를 설정하는 방법 {#how-to-set-up-vpn-obfuscation-on-glinet-routers}

**참고**: GL.iNet 라우터는 펌웨어 v4.9 이상에서 AmneziaWG를 지원합니다. 먼저 라우터를 지원되는 펌웨어 버전으로 업그레이드하세요.

이 튜토리얼에서는 GL.iNet 라우터에서 AmneziaWG 난독화를 설정하는 두 가지 시나리오를 소개합니다.

## GL.iNet 라우터 두 대 사용 {#using-two-glinet-routers}

이 시나리오에서는 GL.iNet 라우터 두 대를 사용하여 AmneziaWG 프로토콜을 통한 VPN 난독화 연결을 설정합니다.

- Brume 3 (GL-MT5000): 가정용 VPN 서버입니다.
- Beryl AX (GL-MT3000): 이동 중에 사용하는 휴대용 VPN 클라이언트입니다.

### VPN 서버 설정 {#set-up-vpn-server}

1. Brume 3의 웹 관리 패널에 로그인하세요.

    장치(예: 노트북 또는 PC)를 이더넷 케이블로 Brume 3의 LAN 포트에 연결하세요. 브라우저를 열고 기본 관리 주소(일반적으로 `192.168.8.1`)를 입력한 다음 관리자 비밀번호로 로그인하세요.

2. 인터넷에 액세스할 수 있도록 Brume 3의 초기 설정을 완료하세요.

    Brume 3를 기본 라우터로 사용하는 경우 WAN 포트를 ISP 모뎀과 같은 업스트림 네트워크에 연결하세요.
    
    기본 라우터가 아닌 경우(즉, ISP 라우터와 같은 다른 업스트림 장치가 기본 라우터 역할을 하는 경우) 기본 라우터에서 **포트 포워딩**을 설정해야 합니다. [기본 라우터에서 포트 포워딩을 설정하는 방법](how_to_set_up_port_forwarding.md)을 참조하세요.

3. DDNS를 활성화하세요(선택 사항).

    공인 IP가 고정 IP가 아닌 동적 IP인 경우 DDNS 기능을 활성화하세요.
    
    왼쪽 사이드바에서 **APPLICATIONS** -> **Dynamic DNS**로 이동하세요. **Enable DDNS**를 켜고 **Terms of Service & Privacy Policy**에 동의한 다음 **Apply**를 클릭하세요.

    ![DDNS 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/enable_ddns.png){class="glboxshadow"}

4. 난독화를 활성화하세요.

    왼쪽 사이드바에서 **VPN** > **WireGuard Server** -> **Configurations** 탭으로 이동하고 **Enable Obfuscation**을 켠 다음 **Apply**를 클릭하세요.

    ![난독화 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation1.png){class="glboxshadow"}

    난독화 매개변수를 수동으로 설정해야 한다면 **Set Obfuscation Parameters**를 클릭하여 매개변수 필드를 펼치고, 필요에 따라 값을 조정한 다음 **Apply**를 클릭하세요. 기본 설정을 유지하고 이러한 매개변수에 익숙한 경우에만 변경하는 것이 좋습니다. [GL.iNet 라우터의 AmneziaWG 난독화](../faq/amneziawg_obfuscation.md)를 참조하세요.
    
    ![난독화 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation2.jpg){class="glboxshadow"}

    펌웨어 v4.11.1부터는 난독화 버전도 전환할 수 있습니다. 드롭다운 목록에서 필요한 버전을 선택하고 **Regenerate**를 클릭한 다음 **Apply**를 클릭하세요.
    
    아래 동영상에서 방법을 확인할 수 있습니다.

    <video src="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4"
        controls playsinline preload="metadata" width="800" style="max-width:100%;height:auto">
    브라우저가 삽입된 동영상을 지원하지 않습니다. 새 탭에서 시연 동영상을 여세요: <a href="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4" target="_blank" rel="noopener">select_version.mp4</a>.
    </video>

5. 구성 파일을 내보내세요.

    **WireGuard Server** 페이지에서 **Profiles** 탭으로 전환하고 **Add** 버튼을 클릭하여 Beryl AX가 연결할 때 사용할 구성 파일을 생성하세요.

    ![프로필 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles1.png){class="glboxshadow"}

    알아보기 쉬운 이름(예: Travel Router)을 설정한 다음 **Apply**를 클릭하세요.

    ![프로필 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles2.png){class="glboxshadow"}

    팝업 창에서 **Export**를 클릭하여 나중에 사용할 구성 파일을 장치에 다운로드하세요.

    ![프로필 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/wg_config_qrcode.png){class="glboxshadow"}

6. VPN 서버를 시작하세요.

    **WireGuard Server** 페이지 상단에서 **Start** 버튼을 클릭하여 서버를 실행하세요.

    ![서버 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start1.png){class="glboxshadow"}

    이제 AmneziaWG 난독화를 사용하는 VPN 서버가 활성화되었습니다. AmneziaWG 앱 또는 AmneziaWG 난독화를 지원하는 펌웨어를 실행하는 GL.iNet 라우터를 통해 이 VPN 서버인 Brume 3에 연결할 수 있습니다.
    
    **참고: AmneziaWG 난독화를 지원하지 않는 클라이언트는 연결할 수 없습니다.**

    ![서버 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start2.png){class="glboxshadow"}

### VPN 클라이언트 설정 {#set-up-vpn-client}

1. Beryl AX의 웹 관리 패널에 로그인하세요.

    장치(예: 노트북 또는 PC)를 Beryl AX의 Wi-Fi에 연결하거나 이더넷 케이블로 LAN 포트에 연결하세요. 브라우저를 열고 기본 관리 주소(일반적으로 `192.168.8.1`)를 입력한 다음 관리자 비밀번호로 로그인하세요.

2. 인터넷에 액세스할 수 있도록 Beryl AX의 초기 설정을 완료하세요.

    **팁**: Beryl AX를 Brume 3와 다른 네트워크에 연결하세요. 예를 들어 모바일 핫스팟을 켜서 Beryl AX를 연결할 수 있습니다.

3. 구성 파일을 업로드하세요.

    왼쪽 사이드바에서 **VPN** -> **VPN Client Profile**로 이동하세요. 오른쪽 상단에서 **WireGuard** 탭을 선택하고 **Add Manually**를 클릭하세요.

    ![수동 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    왼쪽 사이드바에 새 그룹이 나타납니다. 알아보기 쉬운 이름(예: Home Router)을 설정할 수 있습니다.

    ![클라이언트 그룹 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_add_group.png){class="glboxshadow"}

    오른쪽에서 앞서 내보낸 구성 파일을 업로드하세요.

    ![클라이언트 파일 업로드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_upload_file.png){class="glboxshadow"}

    구성 파일을 업로드하고 검증을 통과하면 **Apply**를 클릭하세요.

    ![클라이언트 업로드 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_uploaded.png){class="glboxshadow"}

    페이지가 새로 고쳐지고 목록에 구성 파일 하나가 표시됩니다.
    
4. VPN 연결을 시작하세요.

    점 세 개 아이콘을 클릭한 다음 **Start**를 선택하세요.

    ![클라이언트 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_start.png){class="glboxshadow"}

    약 1분 동안 기다리세요. 상태 표시기가 녹색으로 바뀌면 VPN 연결에 성공한 것입니다.

    ![클라이언트 연결됨](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_connected.png){class="glboxshadow"}

    **VPN Dashboard**로 이동하면 Beryl AX가 가정용 라우터인 Brume 3에 연결된 것을 확인할 수 있습니다.

    ![클라이언트 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_home.png){class="glboxshadow"}

5. 다시 확인하세요(선택 사항).

    Brume 3의 웹 관리 패널에 로그인하고 **VPN** -> **WireGuard Server**로 이동하세요. 이 VPN 서버인 Brume 3에 현재 연결된 온라인 클라이언트 Beryl AX도 확인할 수 있습니다.

    ![서버의 온라인 클라이언트](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_online_client.png){class="glboxshadow"}

    VPN 연결이 완료되었습니다. 이제 Beryl AX의 모든 장치가 Brume 3의 게이트웨이를 통해 인터넷에 액세스하며, VPN 난독화 연결을 사용합니다.

## GL.iNet 라우터 한 대 사용 {#using-a-single-glinet-router}

이 시나리오에서는 GL.iNet 라우터 **Brume 3 (GL-MT5000)** 한 대를 VPN 클라이언트로 사용하여 AmneziaVPN 서버에 연결합니다.

이 경우 자체 서버를 구축할 필요가 없습니다. [Amnezia 공식 웹사이트](https://amnezia.org/){target="_blank"} 또는 AmneziaWG를 통합한 VPN 서비스 제공업체에서 AmneziaWG 구성 파일을 다운로드한 다음 GL.iNet 라우터에 업로드하면 됩니다. 그러면 난독화가 활성화된 VPN 연결을 설정할 수 있습니다.

### 구성 다운로드 {#download-configuration}

<u>옵션 1</u>: Amnezia 공식 사이트에서 구성을 다운로드합니다(Premium 구독 필요).

1. 구독 키로 [Amnezia Premium 대시보드](https://cp.amnezia.org/en/login){target="_blank"}에 로그인하세요.

    ![Amnezia 로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_login.png){class="glboxshadow"}

2. Amnezia 대시보드에서 **Connection Assets** -> **Configuration Files**로 이동하고 국가를 선택한 다음, 나중에 사용할 구성 파일을 로컬 장치에 다운로드하세요.

    ![Amnezia 구성](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_config.png){class="glboxshadow"}

<u>옵션 2</u>: AmneziaWG를 통합한 다른 VPN 제공업체에서 구성을 다운로드합니다.

StarVPN을 예로 들어 설명합니다.

1. StarVPN의 [요금제](https://www.starvpn.com/#pricing){target="_blank"} 페이지로 이동하여 필요에 맞는 VPN 요금제를 선택하세요. 결제 시 또는 [여기](https://www.starvpn.com/dashboard/register.php){target="_blank"}에서 직접 StarVPN 계정을 등록할 수 있습니다.

2. [StarVPN 대시보드](https://www.starvpn.com/dashboard){target="_blank"}에 로그인하고 **VPN Configuration**을 찾은 다음 **AmneziaWG Config**를 클릭하여 구성 파일을 다운로드하세요.
    
    ![StarVPN AmneziaWG 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_starvpn.png){class="glboxshadow"}

3. 구성에 IPv6 주소가 포함되어 있을 수 있습니다. 호환성 및 연결 문제를 방지하려면 아래와 같이 .conf 파일을 열고 IPv6 주소를 제거하세요.

    ![StarVPN IPv6 제거](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_remove_ipv6.png){class="glboxshadow"}

    그런 다음 아래 단계에 따라 VPN 클라이언트를 설정하세요.

### VPN 클라이언트 설정 {#using-a-single-glinet-router-set-up-vpn-client}

1. Brume 3의 웹 관리 패널에 로그인하세요.

    장치(예: 노트북 또는 PC)를 이더넷 케이블로 Brume 3의 LAN 포트에 연결하세요. 브라우저를 열고 기본 관리 주소(일반적으로 `192.168.8.1`)를 입력한 다음 관리자 비밀번호로 로그인하세요.

2. 인터넷에 액세스할 수 있도록 Brume 3의 초기 설정을 완료하세요.

3. 구성 파일을 업로드하세요.

    왼쪽 사이드바에서 **VPN** -> **VPN Client Profile**로 이동하세요. 오른쪽 상단에서 **WireGuard** 탭을 선택하고 **Add Manually**를 클릭하세요.

    ![수동 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    왼쪽 사이드바에 새 그룹이 나타납니다. 알아보기 쉬운 이름(예: AmneziaVPN)을 설정할 수 있습니다.

    ![클라이언트 Amnezia 그룹 추가](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_add_group.png){class="glboxshadow"}

    오른쪽에서 앞서 내보낸 AmneziaVPN 구성 파일을 업로드하세요.

    ![클라이언트 Amnezia 업로드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_upload.png){class="glboxshadow"}

    구성 파일을 업로드하고 검증을 통과하면 **Apply**를 클릭하세요.

    ![클라이언트 Amnezia 업로드 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_uploaded.png){class="glboxshadow"}

    페이지가 새로 고쳐지고 목록에 구성 파일 하나가 표시됩니다.
    
4. VPN 연결을 시작하세요.

    점 세 개 아이콘을 클릭한 다음 **Start**를 선택하세요.

    ![클라이언트 Amnezia 시작](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_start.png){class="glboxshadow"}

    약 1분 동안 기다리세요. 상태 표시기가 녹색으로 바뀌면 VPN 연결에 성공한 것입니다.

    ![클라이언트 Amnezia 연결됨](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_connected.png){class="glboxshadow"}

    **VPN Dashboard**로 이동하세요. Brume 3가 AmneziaVPN 서버에 연결된 것을 확인할 수 있습니다.

    ![클라이언트 Amnezia 대시보드](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_amnezia.png){class="glboxshadow"}
    
    VPN 연결이 완료되었습니다. 이제 Brume 3의 모든 장치가 AmneziaVPN 서버를 통해 인터넷에 액세스하며, VPN 난독화 연결을 사용합니다.

---

관련 문서:

- [AmneziaWG 공식 문서](https://docs.amnezia.org/documentation/amnezia-wg/){target="_blank"}
- [GL.iNet 라우터의 AmneziaWG 난독화](../faq/amneziawg_obfuscation.md)

아직 궁금한 점이 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
