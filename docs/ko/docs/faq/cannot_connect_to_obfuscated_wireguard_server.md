# 난독화된 WireGuard 서버에 연결할 수 없는 경우 {#cannot-connect-to-an-obfuscated-wireguard-server}

VPN 난독화는 VPN 트래픽이 일반 인터넷 트래픽처럼 보이도록 위장하는 기술입니다. 현재 일부 GL.iNet 라우터는 AmneziaWG 프로토콜을 지원하므로 트래픽 난독화를 활성화한 WireGuard 서버를 설정할 수 있습니다.

난독화된 WireGuard 서버에 연결할 수 없다면 아래 단계에 따라 문제를 해결하세요.

1. **각 클라이언트에 가져온 WireGuard 구성이 해당 클라이언트 전용인지 확인하세요.**

    각 클라이언트에는 전용 피어 구성 파일이 필요합니다. 여러 클라이언트가 하나의 구성을 공유하면 연결에 실패합니다.

    필요한 경우 **VPN** -> **WireGuard Server** -> **Profiles**로 이동하여 내보낸 프로필을 확인하세요.

    ![WireGuard 프로필](https://static.gl-inet.com/docs/router/en/4/faq/cannot_connect_to_obfuscated_wgserver/wg_profiles.png){class="glboxshadow"}

2. **클라이언트에서 난독화 매개변수를 검증할 수 있는지 확인하세요.**

    AmneziaWG 프로토콜은 하위 호환성을 제공합니다. WireGuard 서버가 AmneziaWG v1.0만 지원하더라도 v2.0을 지원하는 클라이언트로 구성 파일을 가져오면 검증을 통과합니다.
        
    그러나 구성 파일에 AmneziaWG v2.0의 난독화 매개변수가 포함되어 있다면 WireGuard 클라이언트가 AmneziaWG v2.0을 지원하는지 확인하세요. 그렇지 않으면 매개변수 검증에 실패할 수 있습니다.

    !!! tip "AmneziaWG 버전을 식별하는 방법"

        **V1.0**: S3-S4 매개변수가 없으며, H1-H4는 각각 하나의 고정된 정수입니다.
        
        **V2.0**: 아래 조건 중 하나라도 충족하면 V2.0입니다.
        
        - S3-S4 매개변수 포함
        - H1-H4가 숫자 범위로 설정됨
        - 사용자 지정 I1-I5 매개변수 포함
        
        > 참고: I1-I5는 자동으로 생성되지 않습니다. 사용자가 구성 파일에 별도의 줄로 직접 추가하여 AmneziaWG 트래픽이 QUIC 또는 WebRTC와 같은 다른 일반적인 프로토콜처럼 보이게 할 수 있습니다.
    
    WireGuard 서버가 GL.iNet 라우터인 경우 다음 두 가지 방법으로 AmneziaWG 버전을 확인하세요.

    ??? note "라우터 웹 관리 패널에서 확인"

        1. 라우터의 웹 관리 패널에 로그인하세요.

        2. **VPN** -> **WireGuard Server** -> **Configuration**으로 이동하여 난독화 매개변수를 확인하세요. 구성에 **S3-S4**가 포함되어 있거나 **H1–H4**가 고정 값이 아닌 가변 범위로 설정되어 있다면, 아래와 같이 라우터에서 AmneziaWG 2.0을 실행하고 있는 것입니다.
        
            ![웹 관리 패널의 AmneziaWG 2.0](https://static.gl-inet.com/docs/router/en/4/faq/cannot_connect_to_obfuscated_wgserver/awg_2.0_web.png){class="glboxshadow"}

            그렇지 않으면 아래와 같이 AmneziaWG 1.0을 사용합니다.

            ![웹 관리 패널의 AmneziaWG 1.0](https://static.gl-inet.com/docs/router/en/4/faq/cannot_connect_to_obfuscated_wgserver/awg_1.0_web.png){class="glboxshadow"}

    ??? note "SSH 명령으로 확인"

        1. SSH를 통해 라우터에 로그인하세요.
        
        2. `opkg list|grep awg`를 실행하고 출력에서 **kmod-amneziawg** 패키지의 접미부를 확인하세요. 아래와 같이 **2.0**으로 표시되어 있으면 라우터가 AmneziaWG 2.0을 지원합니다.
        
            ![SSH의 AmneziaWG 2.0](https://static.gl-inet.com/docs/router/en/4/faq/cannot_connect_to_obfuscated_wgserver/awg_2.0_ssh.png){class="glboxshadow"}

            그렇지 않으면 아래와 같이 AmneziaWG 1.0을 실행합니다.

            ![SSH의 AmneziaWG 1.0](https://static.gl-inet.com/docs/router/en/4/faq/cannot_connect_to_obfuscated_wgserver/awg_1.0_ssh.png){class="glboxshadow"}

3. **난독화 매개변수를 조정하세요.**

    WireGuard 서버에서 [난독화 매개변수](amneziawg_obfuscation.md)(예: Jc, Jmin, Jmax)를 수동으로 구성했다면 잘못된 매개변수 설정으로 인해 핸드셰이크에 실패할 수 있습니다.
    
    매개변수 불일치 문제인지 확인하려면 이러한 난독화 매개변수를 수정한 후 다시 연결해 보세요. 테스트를 위해 기본 난독화 설정을 복원할 수도 있습니다.

4. **공식 AmneziaWG 앱으로 연결을 테스트하세요.**

    비교 테스트를 수행하세요. 공식 Amnezia WG 앱을 설치하고, 서버에서 내보낸 원본 구성 파일을 앱으로 가져온 후 연결을 시도하세요.

    - 공식 앱에서 연결에 성공하면 구성 파일은 유효합니다. 기존 클라이언트 장치에 문제가 있을 수 있습니다. 해당 장치의 네트워크 연결을 확인하거나 지원팀에 문의하여 추가 지원을 받으세요.
    
    - 여전히 연결에 실패하면 라우터의 VPN 서버 구성, 네트워크 연결 또는 방화벽 설정과 관련된 문제일 수 있습니다. 이러한 설정과 난독화 매개변수를 확인하세요.

---

아직 궁금한 점이 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
