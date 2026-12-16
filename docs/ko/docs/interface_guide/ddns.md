# 동적 DNS {#dynamic-dns}

동적 도메인 이름 서비스(Dynamic DNS 또는 DDNS)는 도메인 이름을 네트워크 기기의 동적 IP 주소에 매핑하는 서비스입니다. 동적 DNS를 사용하면 라우터에 원격으로 액세스할 수 있습니다. 이 기능을 사용하려면 인터넷 공인 IP 주소가 필요합니다.

## DDNS 활성화하기 {#enable-ddns}

웹 관리 패널의 왼쪽에서 **APPLICATIONS** -> **Dynamic DNS**로 이동하세요.

![Dynamic DNS 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/ddns.png){class="glboxshadow"}

**Enable DDNS**를 켜고 **Terms of Services & Privacy Policy**에 동의한 다음 **Apply**를 클릭하세요.

![DDNS 활성화 및 약관 동의](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/enable_ddns.png){class="glboxshadow"}

오른쪽 아래에 있는 **Security Settings**를 클릭하세요.

![Dynamic DNS 페이지의 Security Settings 버튼](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/security_settings-1.png){class="glboxshadow"}

팝업 창에서 사용하려는 원격 액세스 프로토콜이 활성화되어 있는지 확인하세요. 활성화되어 있지 않으면 **SYSTEM** -> **Security** -> **Remote Access Control**로 이동하여 활성화하세요.

![원격 액세스 프로토콜의 활성화 상태를 보여 주는 팝업 창](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/security_settings-2.png){class="glboxshadow"}

원하는 원격 액세스 프로토콜을 활성화하고 **Apply**를 클릭하세요.

![원격 액세스 프로토콜이 활성화된 보안 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/remote_access_enabled.jpg){class="glboxshadow"}

DNS 서버 간 레코드 동기화에는 최대 10분의 지연이 발생할 수 있습니다. 따라서 DDNS를 활성화한 직후나 공인 IP가 변경되었을 때는 DDNS 도메인 이름으로 즉시 액세스하지 못할 수 있습니다.

**참고**: DDNS와 VPN 클라이언트를 동시에 활성화하는 경우 **Services From GL.iNet Use VPN**이 비활성화되어 있는지 확인하세요. 이 기능은 VPN Dashboard의 [VPN 클라이언트 옵션](https://docs.gl-inet.com/router/en/4/interface_guide/vpn_dashboard_v4.8/#tunnel-options)에서 찾을 수 있습니다.

## DDNS 작동 여부 확인하기 {#check-if-ddns-works}

DDNS 테스트 도구를 사용하거나 명령어로 직접 확인하여 DDNS가 작동하는지 확인할 수 있습니다.

=== "DDNS 테스트 도구 사용"

    Dynamic DNS 페이지에서 **DDNS Test**를 클릭하세요.

    ![Dynamic DNS 페이지의 DDNS Test 버튼](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/ddns_test.png){class="glboxshadow"}

    DDNS 도메인 이름 해석으로 얻은 IP 주소가 라우터의 WAN IP와 일치하는지 확인하세요.

    일치하지 않으면 상단에 노란색 안내가 표시됩니다. 이는 라우터가 NAT 뒤에 있을 수 있으며 상위 라우터에서 포트 포워딩을 설정해야 함을 나타냅니다.

    ![NAT 뒤에 있을 가능성과 상위 라우터의 포트 포워딩 필요성을 알리는 DDNS 테스트 안내](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/ddns_test_no_public_ip.png){class="glboxshadow"}

=== "명령어 사용"

    1. 아래와 같이 `nslookup` 명령어를 사용하여 도메인 이름과 IP 주소 간의 매핑을 확인하세요.

        ![nslookup으로 DDNS 도메인의 IP 주소 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/nslookup.png){class="glboxshadow" width="600"}

        **도움말:**

        - 위 이미지의 "xxxxxxx.glddns.com"을 해당 라우터의 Host Name으로 바꾸세요.

        - 위 이미지의 "8.8.8.8"은 Google DNS입니다. 이 주소를 그대로 사용하거나 다른 DNS로 바꾼 다음 Enter를 누르세요.

    2. 반환된 결과를 바탕으로 DDNS 도메인이 공인 IP 주소에 정상적으로 매핑되었는지 확인하세요.

        - 위 이미지의 "183.178.10.100"과 같은 공인 IP 주소가 반환되면 DDNS 도메인이 공인 IP 주소에 정상적으로 매핑되었음을 의미합니다.

        - "server can't find xxxxxxx.glddns.com"이라는 메시지가 표시되면 도메인 이름 해석에 실패하여 DDNS 도메인이 공인 IP 주소에 정상적으로 매핑되지 않았을 수 있습니다. 다음 단계로 이동하여 확인하세요.

    3. 라우터의 웹 관리 패널에 로그인하고 **INTERNET**으로 이동하세요. 현재 활성화된 인터페이스에서 라우터의 WAN IP 주소를 찾으세요. 이 IP 주소를 위에서 확인한 공인 IP 주소와 비교하세요. 두 주소가 같으면 DDNS가 적용된 것이고, 다르면 적용되지 않은 것입니다.

## HTTPS 원격 액세스 {#https-remote-access}

!!! Note

    1. HTTPS 원격 액세스를 사용하려면 **공인 IP** 주소가 필요합니다.

        인터넷 서비스 제공업체(ISP)가 공인 IP 주소를 할당하는지 확인하려면 [여기](../tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md)를 클릭하세요.

    2. 라우터가 NAT 뒤에 있으면 HTTPS 액세스를 위해 상위 라우터에서 포트 포워딩(포트 **443**)을 설정하세요.

아래 단계에 따라 라우터의 HTTPS 원격 액세스를 활성화하세요.

1. Dynamic DNS 페이지에서 **Enable DDNS**를 켜고 **Terms of Services & Privacy Policy**에 동의한 다음 **Apply**를 클릭하세요.

    ![DDNS 활성화 및 약관 동의](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/enable_ddns.png){class="glboxshadow"}

2. 웹 관리 패널에서 **SYSTEM** -> **Security** -> **Remote Access Control**로 이동하세요.

    ![원격 액세스가 비활성화된 Remote Access Control 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/remote_access_disabled.png){class="glboxshadow"}

3. **HTTPS Remote Access**를 활성화하고 **Apply**를 클릭하세요.

    ![HTTPS 원격 액세스 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/enable_https_remote_access.png){class="glboxshadow"}

활성화하면 어디서든 DDNS 호스트 이름을 사용하여 **HTTPS**로 라우터의 관리 패널에 액세스할 수 있습니다(예: `https://xxxxxxx.glddns.com`).

포트 포워딩을 설정한 경우 `https://xxxxxxx.glddns.com:external_port`로 액세스하세요(external_port를 실제 포트 번호로 바꾸세요).

**참고**: 이 기능은 자체 서명 인증서를 사용하므로 DDNS 호스트 이름을 사용하여 **HTTPS**로 라우터의 관리 패널에 액세스하면 브라우저에 **Your connection is not private**라는 경고가 표시됩니다. 아래 예시에서는 포트 8001을 사용합니다.

![Android Chrome에 표시된 HTTPS 연결의 개인정보 보호 경고](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/https_remote_access_android_chrome_0.jpg){class="glboxshadow" width="400"}

HTTPS 원격 액세스를 계속하려면 하단의 **Advanced**를 클릭하세요.

![Android Chrome 경고 화면의 Advanced 버튼](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/https_remote_access_android_chrome_1.png){class="glboxshadow" width="400"}

그런 다음 **Proceed to xxxxxxx.glddns.com**을 클릭하여 계속하세요.

![Android Chrome의 고급 경고 설명과 DDNS 호스트로 계속 이동하는 링크](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/https_remote_access_android_chrome_2.png){class="glboxshadow" width="400"}

이제 DDNS 호스트 이름을 사용하여 HTTPS로 웹 관리 패널에 액세스할 수 있습니다.

![DDNS 호스트 이름을 통해 HTTPS로 접속한 웹 관리 패널](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/https_remote_access_android_chrome_3.png){class="glboxshadow" width="400"}

## SSH 원격 액세스 {#ssh-remote-access}

!!! Note

    1. SSH 원격 액세스를 사용하려면 **공인 IP** 주소가 필요합니다.

        인터넷 서비스 제공업체(ISP)가 공인 IP 주소를 할당하는지 확인하려면 [여기](../tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md)를 클릭하세요.

    2. 라우터가 NAT 뒤에 있으면 SSH 액세스를 위해 상위 라우터에서 포트 포워딩(포트 **22**)을 설정하세요.

아래 단계에 따라 라우터의 SSH 원격 액세스를 활성화하세요.

1. Dynamic DNS 페이지에서 **Enable DDNS**를 켜고 **Terms of Services & Privacy Policy**에 동의한 다음 **Apply**를 클릭하세요.

    ![DDNS 활성화 및 약관 동의](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/enable_ddns.png){class="glboxshadow"}

2. 웹 관리 패널에서 **SYSTEM** -> **Security** -> **Remote Access Control**로 이동하세요.

    ![원격 액세스가 비활성화된 Remote Access Control 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/remote_access_disabled.png){class="glboxshadow"}

3. **SSH Remote Access**를 활성화하고 **Apply**를 클릭하세요.

    ![SSH 원격 액세스 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/ddns/enable_ssh_remote_access.png){class="glboxshadow"}

활성화하면 DDNS 호스트 이름을 사용하여 **SSH**로 라우터의 터미널에 원격으로 액세스할 수 있습니다(예: `ssh root@xxxxxxx.glddns.com`).

포트 포워딩을 설정한 경우 `ssh -p external_port root@xxxxxxx.glddns.com`으로 액세스하세요(external_port를 실제 포트 번호로 바꾸세요).

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
