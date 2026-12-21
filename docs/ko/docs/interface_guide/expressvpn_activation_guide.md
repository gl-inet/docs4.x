# ExpressVPN 활성화 가이드 {#expressvpn-activation-guide}

**참고:** 이 가이드는 GL.iNet x ExpressVPN 공동 브랜드 라우터 **Fortify (GL-MT6000)**에만 적용됩니다.

---

[ExpressVPN](https://www.expressvpn.com/){target="_blank"}은 온라인 개인정보 보호, 인터넷 연결 보안, 어디서나 안전한 스트리밍을 제공하도록 설계된 세계적인 프리미엄 VPN 서비스 중 하나입니다. 매우 빠른 속도, 군사급 암호화, 100개 이상의 국가에 있는 서버에 대한 액세스를 제공합니다. 스트리밍, 비공개 브라우징, 공용 Wi-Fi에서의 데이터 보호 등 다양한 용도로 빠르고 안전한 사용 환경을 제공합니다.

**Fortify (GL-MT6000)**는 GL.iNet과 ExpressVPN이 공동 출시한 공동 브랜드 라우터입니다. 모든 제품에는 ExpressVPN 1년 구독이 무료로 제공됩니다. 라우터의 웹 관리 패널에서 직접 구독을 등록하고 계정을 연결할 수 있습니다. ExpressVPN 터널이 연결되면 라우터는 VPN 정책 설정에 따라 트래픽을 암호화하고 해당 터널을 통해 라우팅합니다.

이 가이드는 라우터의 웹 관리 패널에서 ExpressVPN 12개월 요금제를 등록하는 방법을 안내합니다. 또한 사용 환경과 요구 사항에 맞게 VPN 정책을 사용자 지정하는 방법을 설명하여, 암호화된 안전한 고속 인터넷 연결을 손쉽게 이용할 수 있도록 도와줍니다.

## ExpressVPN 요금제 등록 {#redeem-expressvpn-plan}

Fortify의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Client Profile**로 이동하세요.

![VPN 클라이언트 프로필](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/vpn_client_profile.png){class="glboxshadow"}

**Terms of Service**와 **Privacy Policy**를 읽고 동의한 다음 **Get Started**를 클릭하세요.

![시작하기](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/get_started.png){class="glboxshadow"}

**Claim 12-Month Plan**을 클릭하세요.

![12개월 요금제 등록](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/claim_plan.png){class="glboxshadow"}

팝업 창에 **Order ID**를 입력하세요. GL.iNet Store에서 라우터를 구매한 경우 **Order Email**도 입력해야 합니다. 그런 다음 **Continue to ExpressVPN**을 클릭하세요.

![Amazon 주문으로 12개월 요금제 등록](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/amazon_order.png){class="glboxshadow"}

![스토어 주문으로 12개월 요금제 등록](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/store_order_email.png){class="glboxshadow"}

ExpressVPN 결제 페이지로 이동합니다. 오른쪽에는 추가 비용 없이 12개월 구독을 활성화할 수 있는 교환 코드가 적용되어 있습니다.

상단에 이메일 주소를 입력하고, 최초 구독 기간이 끝난 후에도 중단 없이 VPN을 이용할 수 있도록 결제 수단을 추가하세요. 그런 다음 **Subscribe with Card**를 클릭하세요.

![ExpressVPN 결제 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_checkout1.png){class="glboxshadow"}

요금제가 활성화되었습니다. Fortify 라우터의 웹 관리 패널로 돌아가 계정으로 로그인하세요.

![ExpressVPN 결제 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_checkout2.png){class="glboxshadow"}

## ExpressVPN 로그인 {#log-in-to-expressvpn}

Fortify의 웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요.

**Log in to ExpressVPN**을 클릭하면 ExpressVPN 보안 로그인 페이지로 이동합니다.

![ExpressVPN 로그인 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_login1.png){class="glboxshadow"}

이메일 주소를 입력하고 **Send Code**를 클릭하세요. 이메일로 6자리 인증 코드가 전송됩니다.

![ExpressVPN 로그인 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_login2.png){class="glboxshadow"}

인증 코드를 입력하고 **Continue**를 클릭하세요.

![ExpressVPN 로그인 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_login3.png){class="glboxshadow"}

비밀번호를 변경하여 계정을 활성화하세요.

![ExpressVPN 로그인 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_login4.png){class="glboxshadow"}

다음 단계에서 **Yes**를 클릭하여 라우터에서 ExpressVPN에 액세스할 수 있도록 승인하세요.

![ExpressVPN 로그인 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_login5.png){class="glboxshadow"}

로그인되었습니다. 이 브라우저 창을 닫고 장치로 돌아가세요.

![ExpressVPN 로그인 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_login6.png){class="glboxshadow"}

Fortify의 웹 관리 패널에서 **VPN** -> **VPN Client Profile**로 이동하세요.

이 라우터에서 ExpressVPN에 로그인된 상태입니다. **Go to ExpressVPN Dashboard**를 클릭하세요.

![ExpressVPN 로그인 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_signed_in.png){class="glboxshadow"}

이제 필요에 따라 VPN 터널을 추가하고 VPN 정책을 설정할 수 있습니다.

![ExpressVPN 대시보드](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/expressvpn_dashboard.png){class="glboxshadow"}

## VPN 터널 추가 {#add-vpn-tunnel}

### 일반적인 단계 {#general-steps}

아래 단계에 따라 VPN 터널을 추가하고 VPN 정책을 설정하세요. 필요한 경우 [설정 사례](#case-reference)를 참고하세요.

1. Fortify의 웹 관리 패널에서 **VPN** -> **ExpressVPN Dashboard**로 이동하세요. **Add VPN Tunnel**을 클릭하세요.

    ![대시보드](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/dashboard_initial.png){class="glboxshadow"}

2. VPN 프로필을 선택한 다음 **Next**를 클릭하세요.

    ExpressVPN 프로필 목록이 표시됩니다. 하나 이상의 프로필을 선택하고 필요에 따라 오른쪽에서 우선순위를 조정하세요.

    ![프로필 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/select-profile.png){class="glboxshadow"}

    !!! note

        여러 프로필을 선택하면 터널은 연결이 성공할 때까지 우선순위에 따라 각 프로필로 연결을 시도합니다. 한 터널 내의 모든 프로필이 연결에 실패하면, 시스템은 [터널 옵션](#tunnel-options)의 킬 스위치 상태와 [기타 모든 트래픽](#all-other-traffic) 설정에 따라 라우터의 로컬 네트워크(WAN)로 전환할지 결정합니다.

3. 클라이언트 출발지를 선택한 다음 **Next**를 클릭하세요.

    다음 네 가지 옵션이 있습니다.

    - **All Clients**: 선택하면 모든 장치의 트래픽이 이 규칙에 일치합니다.
    ![모든 클라이언트](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/all-clients.png){class="glboxshadow"}

    - **Specified Connection Types**: 선택하면 지정된 연결 유형(예: LAN 서브넷, Drop-in Gateway, Guest Network)의 트래픽이 이 규칙에 일치합니다.
    ![지정된 연결 유형](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/specified-connection.png){class="glboxshadow"}

    - **Specified Devices**: 선택하면 지정된 장치(MAC 주소로 식별)의 트래픽이 이 규칙에 일치합니다.
    ![지정된 장치](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/specified-devices.png){class="glboxshadow"}

    - **Exclude Specified Devices**: 선택하면 지정된 장치(MAC 주소로 식별)의 트래픽이 이 규칙에 일치하지 않습니다.
    ![지정된 장치 제외](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/exclude-specified-devices.png){class="glboxshadow"}

4. 대상 목적지를 선택한 다음 **Apply**를 클릭하세요.

    다음 세 가지 옵션이 있습니다.

    - **All Targets**: 선택하면 이 규칙에 일치하는 트래픽이 모든 대상으로 라우팅됩니다.
    ![모든 대상](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/all-targets.png){class="glboxshadow"}

    - **Specified Domain / IP List**: 선택하면 이 규칙에 일치하는 트래픽이 지정된 도메인 또는 IP 주소로 라우팅됩니다. 도메인 또는 IP 주소를 직접 입력해야 합니다.
    ![지정된 도메인 및 IP](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/specified-domain-ip.png){class="glboxshadow"}

    - **Exclude specified Domain / IP List**: 선택하면 이 규칙에 일치하는 트래픽이 지정된 도메인 또는 IP 주소로 라우팅되지 않습니다. 도메인 또는 IP 주소를 직접 입력해야 합니다.
    ![지정된 도메인 및 IP 제외](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/exclude-specified-domain-ip.png){class="glboxshadow"}

5. VPN 터널이 추가되면 **ExpressVPN Dashboard**로 이동합니다. 필요한 경우 VPN 터널을 더 추가하세요.

### 설정 사례 {#case-reference}

참고할 수 있도록 두 가지 일반적인 VPN 정책 설정 사례와 단계별 설정 방법을 소개합니다.

??? note "사례 1: 지정된 장치만 VPN을 통해 라우팅하기."

    **요구 사항:**

    1. 이 라우터에 연결된 특정 장치만 VPN을 통해 인터넷에 액세스합니다. 다른 모든 장치는 로컬 WAN을 통해 인터넷에 액세스합니다.

    2. 선택한 장치는 반드시 VPN 연결만 사용해야 합니다. VPN 연결이 예기치 않게 끊어지면 DNS 유출과 IP 추적을 방지하기 위해 해당 장치의 인터넷 액세스가 차단됩니다.

    **설정 단계:**

    1. VPN 프로필을 선택하세요.

        하나 이상의 프로필을 선택하고 필요에 따라 오른쪽에서 우선순위를 조정한 다음 **Next**를 클릭하세요.

        ![사례 1 프로필 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-select-profiles.png){class="glboxshadow"}

    2. 클라이언트 출발지를 선택하세요.

        **Specified Devices** 탭을 클릭하고 VPN을 사용할 장치를 선택한 다음 **Next**를 클릭하세요.

        ![사례 1 출발지](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-specified-devices.png){class="glboxshadow"}

    3. 대상 목적지를 선택하세요.

        **All Targets** 탭을 클릭하여 트래픽 목적지로 설정한 다음 **Apply**를 클릭하세요.

        ![사례 1 대상](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-all-targets.png){class="glboxshadow"}

    4. ExpressVPN Dashboard로 이동합니다. 이제 VPN 터널이 추가되었습니다.

        ![사례 1 대시보드](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-tunnel-apply.png){class="glboxshadow"}

    5. 이 터널의 **Kill Switch**가 활성화되어 있는지 확인하세요. VPN 연결이 예기치 않게 끊어지면 DNS 유출과 IP 추적을 방지하기 위해 이 터널에 일치하는 트래픽의 인터넷 액세스가 차단됩니다.

        ![사례 1 킬 스위치 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-killswitch1.png){class="glboxshadow"}

        ![사례 1 킬 스위치 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-killswitch2.png){class="glboxshadow"}

    6. **Allow Non-VPN Traffic**이 활성화되어 있는지 확인하세요. 이 옵션은 VPN 터널에 일치하지 않는 트래픽이 로컬 WAN 네트워크를 통해 계속 인터넷에 액세스할 수 있도록 기본적으로 활성화되어 있습니다.

        ![사례 1 비VPN 트래픽 허용](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-allow-non-vpn.png){class="glboxshadow"}

    7. 가운데 버튼을 클릭하여 이 터널을 활성화하세요.

        ![사례 1 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-start-vpn.png){class="glboxshadow"}

    8. 연결되면 페이지에 VPN 정책, 클라이언트 가상 IP, 서버 주소, 수신 대기 포트, 트래픽 통계 등의 VPN 연결 세부 정보가 표시됩니다.

        ![사례 1 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case1-connected.png){class="glboxshadow"}

        이제 지정된 두 장치만 VPN을 통해 인터넷에 액세스합니다. VPN 연결이 예기치 않게 끊어지면 DNS 유출과 IP 추적을 방지하기 위해 해당 장치의 인터넷 액세스가 차단됩니다. 다른 모든 장치는 대신 로컬 WAN 네트워크를 통해 인터넷에 액세스합니다.

??? note "사례 2: 모든 장치가 특정 웹사이트에는 VPN 1을 사용하고, 나머지 모든 트래픽에는 VPN 2를 사용하도록 라우팅하기."

    **요구 사항:**

    1. 모든 장치는 특정 소셜 미디어 및 스트리밍 서비스의 웹사이트에 액세스할 때 VPN 터널 1을 사용하고, 나머지 모든 인터넷 액세스에는 VPN 터널 2를 사용합니다.

    2. VPN 터널 연결이 예기치 않게 끊어지면 DNS 유출과 IP 추적을 방지하기 위해 모든 장치의 인터넷 액세스가 차단됩니다.

    **설정 단계:**

    1. 터널 1의 VPN 프로필을 선택하세요.

        하나 이상의 프로필을 선택하고 필요에 따라 오른쪽에서 우선순위를 조정한 다음 **Next**를 클릭하세요.

        ![사례 2 프로필 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-select-profiles1.png){class="glboxshadow"}

    2. 클라이언트 출발지를 선택하세요.

        **All Clients** 탭을 클릭하여 터널 1의 클라이언트 출발지로 설정한 다음 **Next**를 클릭하세요.

        ![사례 2 출발지 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-all-clients.png){class="glboxshadow"}

    3. 대상 목적지를 선택하세요.

        **Specified Domain / IP List** 탭을 클릭하고 아래와 같이 특정 소셜 미디어 및 스트리밍 서비스의 도메인을 입력한 다음 **Apply**를 클릭하세요.

        ![사례 2 대상 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-specified-domain.png){class="glboxshadow"}

    4. ExpressVPN Dashboard로 이동합니다. 이제 VPN 터널 1이 추가되었습니다.

        ![사례 2 터널 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-tunnel1.png){class="glboxshadow"}

    5. 터널 1의 **Kill Switch**가 활성화되어 있는지 확인하세요. VPN 연결이 예기치 않게 끊어지면 DNS 유출과 IP 추적을 방지하기 위해 이 터널에 일치하는 트래픽의 인터넷 액세스가 차단됩니다.

        ![킬 스위치 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-killswitch1.png){class="glboxshadow"}

        ![킬 스위치 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-killswitch2.png){class="glboxshadow"}

    6. **Add New Tunnel**을 클릭하여 터널 2를 추가하세요.

        ![사례 2 터널 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-add-tunnel2.png){class="glboxshadow"}

    7. 터널 2의 VPN 프로필을 선택하세요.

        하나 이상의 프로필을 선택하고 필요에 따라 오른쪽에서 우선순위를 조정한 다음 **Next**를 클릭하세요.

        ![사례 2 프로필 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-select-profiles2.png){class="glboxshadow"}

    8. 클라이언트 출발지를 선택하세요.

        **All Clients** 탭을 클릭하여 터널 2의 클라이언트 출발지로 설정한 다음 **Next**를 클릭하세요.

        ![사례 2 출발지 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-all-clients.png){class="glboxshadow"}

    9. 대상 목적지를 선택하세요.

        **All Targets** 탭을 클릭하여 터널 2의 트래픽 목적지로 설정한 다음 **Apply**를 클릭하세요.

        ![사례 2 대상 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-all-targets.png){class="glboxshadow"}

    10. VPN Dashboard로 이동합니다. 이제 VPN 터널 2가 추가되었습니다.

        ![사례 2 터널 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-tunnel2.png){class="glboxshadow"}

    11. 터널 2의 **Kill Switch**가 활성화되어 있는지 확인하세요. VPN 연결이 예기치 않게 끊어지면 DNS 유출과 IP 추적을 방지하기 위해 이 터널에 일치하는 트래픽의 인터넷 액세스가 차단됩니다.

        ![킬 스위치 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-killswitch3.png){class="glboxshadow"}

        ![킬 스위치 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-killswitch4.png){class="glboxshadow"}

    12. 오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **Enhanced Kill Switch**를 활성화한 다음 **Apply**를 클릭하세요. 이렇게 하면 모든 트래픽이 VPN을 통해서만 인터넷에 액세스할 수 있습니다.

        ![향상된 킬 스위치 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-enhanced-killswitch1.png){class="glboxshadow"}

        ![향상된 킬 스위치 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-enhanced-killswitch2.png){class="glboxshadow"}

        적용하면 페이지 상단에 **Enhanced Kill Switch**가 표시됩니다.

        ![향상된 킬 스위치 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-enhanced-killswitch3.png){class="glboxshadow"}

    13. 가운데 버튼을 클릭하여 터널 1과 터널 2를 활성화하세요.

        ![사례 2 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-start-vpn.png){class="glboxshadow"}

    14. 연결되면 페이지에 VPN 정책, 클라이언트 가상 IP, 서버 주소, 수신 대기 포트, 트래픽 통계 등의 VPN 연결 세부 정보가 표시됩니다.

        ![사례 2 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/case2-connected.png){class="glboxshadow"}

        이제 모든 장치는 지정된 도메인에 액세스할 때 **VPN 터널 1**을 사용하고, 나머지 모든 인터넷 액세스에는 **VPN 터널 2**를 사용합니다. VPN 터널 연결이 예기치 않게 끊어지면 DNS 유출과 IP 추적을 방지하기 위해 모든 장치의 인터넷 액세스가 차단됩니다.

## 킬 스위치 {#kill-switch}

VPN 킬 스위치는 VPN 연결이 실패할 때 트래픽이 암호화되지 않은 인터넷 연결로 전환되는 것을 방지하는 데 도움이 됩니다.

개별 터널에서 **Kill Switch**를 활성화하면 해당 터널의 연결이 실패할 때 그 터널에 할당된 트래픽의 인터넷 액세스가 차단됩니다. 다른 트래픽은 **All Other Traffic** 설정을 따릅니다.

**Enhanced Kill Switch**는 어떤 VPN 터널에도 일치하지 않는 인터넷 트래픽을 차단합니다. 각 터널의 **Kill Switch** 설정보다 우선하지는 않습니다.

Fortify는 전체 VPN 연결과 각 개별 VPN 터널에 대한 킬 스위치 설정을 지원합니다.

- 전체 VPN 연결의 킬 스위치(즉, 향상된 킬 스위치)를 설정하려면 [기타 모든 트래픽](#all-other-traffic)을 참고하세요.

- 각 개별 VPN 터널의 킬 스위치를 설정하려면 [터널 옵션](#tunnel-options)을 참고하세요.

## 기타 모든 트래픽 {#all-other-traffic}

오른쪽 상단의 톱니바퀴 아이콘을 클릭하여 VPN 터널에 일치하지 않는 트래픽의 정책을 설정하세요.

![기타 모든 트래픽](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/all_other_traffic.png){class="glboxshadow"}

이 정책은 어떤 VPN 터널 그룹에도 일치하지 않는 트래픽의 인터넷 액세스 허용 여부를 제어합니다. **Allow Non-VPN Traffic**과 **Enhanced Kill Switch**의 두 가지 옵션이 있습니다.

- **Allow Non-VPN Traffic**: 비VPN 트래픽의 정상적인 인터넷 액세스를 보장하도록 기본적으로 활성화되어 있습니다.

    ![비VPN 트래픽 허용](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/allow_non-vpn_traffic.png){class="glboxshadow"}

- **Enhanced Kill Switch**: 모든 장치가 반드시 VPN을 통해 인터넷에 액세스하도록 합니다. VPN 터널에 일치하지 않는 모든 트래픽은 차단됩니다. 이 전역 설정은 개별 VPN 터널에 설정된 킬 스위치보다 우선하지 않습니다.

    ![향상된 킬 스위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/enhanced_killswitch.png){class="glboxshadow"}

## 터널 옵션 {#tunnel-options}

각 VPN 터널의 VPN 킬 스위치, IP 마스커레이딩, MTU 등의 고급 설정을 구성할 수 있습니다.

터널 그룹의 톱니바퀴 아이콘을 클릭하고 **Options**를 선택하세요.

![터널 옵션 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/tunnel_options1.png){class="glboxshadow"}

![터널 옵션 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/tunnel_options2.png){class="glboxshadow"}

- **Kill Switch**: 활성화하면 VPN 연결이 예기치 않게 실패할 때 이 VPN 터널에 일치하는 트래픽이 차단됩니다. 비활성화하면 해당 트래픽은 장애 조치로 **All Other Traffic** 터널로 전환됩니다.

- **Services from GL.iNet Use VPN**: 활성화하면 GoodCloud, DDNS, rtty 서비스가 VPN 터널을 통해 패킷을 전송합니다. 이러한 서비스는 일반적으로 정상적인 작동을 위해 장치의 실제 IP 주소가 필요하므로 이 옵션은 기본적으로 비활성화되어 있습니다.

- **Allow Remote Access to the LAN Subnet**: 활성화하면 VPN을 통해 이 라우터와 LAN 장치에 원격으로 액세스할 수 있습니다. 이를 위해서는 VPN 서버가 이 라우터의 LAN 서브넷으로 돌아오는 경로를 광고해야 합니다.

- **IP Masquerading**: 활성화하면 LAN 클라이언트의 출발지 IP 주소가 라우터의 VPN 터널 IP로 변경됩니다. 원격 피어가 LAN 서브넷을 알고 있는 사이트 간 연결(Site-to-Site) 구성에서만 이 옵션을 비활성화하세요.

- **MTU**: 터널에 설정한 MTU 값은 구성 파일의 MTU 설정보다 우선합니다.

## 터널 우선순위 {#tunnel-priority}

터널 우선순위를 조정하려면 터널 그룹의 톱니바퀴 아이콘을 클릭하고 **Priority**를 선택하세요.

![우선순위 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/priority1.png){class="glboxshadow"}

오른쪽의 세 줄 아이콘을 길게 눌러 터널 순서를 변경한 다음 **Apply**를 클릭하세요.

![우선순위 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/expressvpn_dashboard/priority2.png){class="glboxshadow"}

**여러 터널이 활성화된 경우 라우터는 다음 규칙에 따라 트래픽을 라우팅합니다**:

1. 트래픽은 먼저 우선순위가 가장 높은 터널 규칙과 일치하는지 확인합니다. 일치하면 해당 터널을 통해 라우팅되고, 일치하지 않으면 다음 우선순위의 터널을 확인하는 방식으로 진행합니다.

2. 각 터널 그룹은 독립적으로 작동합니다. 트래픽이 터널 규칙에 일치하면 해당 터널을 통해 라우팅되며, 터널 그룹 간에는 장애 조치가 이루어지지 않습니다.

3. 각 터널 그룹 내에서 여러 프로필을 선택하여 터널 내부의 장애 조치를 활성화할 수 있습니다. 터널 그룹에서 우선순위가 가장 높은 프로필의 연결이 끊어지면, 터널은 두 번째로 우선순위가 높은 프로필을 사용하여 자동으로 연결하고 이후에도 같은 방식으로 진행합니다.

4. VPN 터널 연결이 예기치 않게 끊어지면, 시스템은 이 터널의 **Kill Switch** 활성화 여부에 따라 트래픽을 장애 조치로 All Other Traffic 터널로 전환할지 결정합니다.

    - 킬 스위치가 활성화되어 있으면 트래픽이 차단되며 All Other Traffic 터널로 장애 조치되지 않습니다.
    - 킬 스위치가 비활성화되어 있으면 트래픽이 All Other Traffic 터널로 장애 조치됩니다.

5. **All Other Traffic** 터널에서는 모드에 따라 VPN 터널에 일치하지 않는 트래픽의 인터넷 액세스 허용 여부가 결정됩니다.

    - **Allow Non-VPN Traffic**: VPN 터널에 일치하지 않는 트래픽이 로컬 WAN을 통해 계속 인터넷에 액세스할 수 있도록 기본적으로 활성화되어 있습니다.

    - **Enhanced Kill Switch**: 모든 장치가 반드시 VPN을 통해 인터넷에 액세스하도록 합니다. VPN 터널에 일치하지 않는 모든 트래픽은 차단됩니다. 이 전역 설정은 개별 VPN 터널에 설정된 킬 스위치보다 우선하지 않습니다. 즉, 킬 스위치 보호를 강화하고 일반 인터넷 액세스를 차단하여 IP 유출을 방지합니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
