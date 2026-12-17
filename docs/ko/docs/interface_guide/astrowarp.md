# AstroWarp {#astrowarp}

이 가이드는 GL.iNet 라우터 SDK에 통합된 새로운 AstroWarp에 적용됩니다. 트래픽 난독화 기능이 내장된 AmneziaWG 프로토콜을 사용하여 안정적이고 안전한 연결을 제공하므로 언제 어디서나 안정적으로 원격 액세스를 이용할 수 있습니다.

이 기능을 사용하면 홈 네트워크에 원활하게 원격 액세스할 수 있습니다. 등록하거나 로그인할 필요 없이 웹 관리 패널에서 동적 액세스 코드로 장치를 직접 설정하고 페어링하여, 단 몇 초 만에 여행용 라우터와 홈 네트워크 간에 안전한 연결을 설정할 수 있습니다.

기존 AstroWarp는 웹 관리 패널에 표시되지만, 원격 네트워크 연결을 설정하려면 별도의 AstroWarp 플랫폼을 사용해야 했습니다. 기존 AstroWarp에 관한 문서는 [AstroWarp 문서](https://docs.astrowarp.net/){target="_blank"}를 클릭하세요.

**참고:**

1. 라우팅 충돌이 발생할 수 있으므로 AstroWarp를 다음 기능과 동시에 사용하는 것은 권장하지 않습니다: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale, Tor.

2. AstroWarp가 활성화되어 있으면 Network Mode를 사용할 수 없습니다.

3. AstroWarp가 활성화되면 라우팅 우선순위가 가장 높아지며 VPN Client와 연쇄 연결할 수 없습니다.

    예를 들어, 라우터 A와 라우터 B가 AstroWarp 네트워크를 구성하고 라우터 B가 인터넷 출구 노드인 경우, 라우터 B에서 VPN Client가 활성화되어 있더라도 AstroWarp를 통해 전달된 트래픽은 라우터 B의 WAN 공인 IP를 통해 인터넷으로 나갑니다. 이 트래픽은 라우터 B의 VPN Client 터널을 통해 전달되지 않습니다.

4. 이 기능의 이름은 펌웨어 v4.11(GL-MG1300에서는 v4.10)에서 [GoodPAS](./goodpas.md)로 변경되었습니다.

## 지원 모델 {#supported-models}

??? "지원 모델"

    다음 모델은 새로운 AstroWarp와 호환됩니다. 기존 AstroWarp의 지원 모델 목록을 보려면 [여기](https://docs.astrowarp.net/en/quick_start/){target="_blank"}를 클릭하세요.

    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-MG1300 (Mango 2)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - ※GL-X3000 (Spitz AX)
    - ※GL-XE3000 (Puli AX)
    - ※GL-X2000 (Spitz Plus)
    - ※GL-AX1800 (Flint)
    - ※GL-AXT1800 (Slate AX)
    - ※GL-MT3000 (Beryl AX)
    - ※GL-MT2500/GL-MT2500A (Brume 2)

    **참고**: ※로 표시된 모델은 Beta 펌웨어에서 통합형 AstroWarp를 지원합니다.

??? "미지원 모델"

    다음 장치는 새로운 AstroWarp와 호환되지 않지만, 일부 모델은 기존 AstroWarp를 계속 사용할 수 있습니다. 자세한 내용은 [여기](https://docs.astrowarp.net/en/quick_start/){target="_blank"}를 참조하세요.

    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-BE6500 (Flint 3e)
    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-X300B (Collie)

## 빠른 설정 {#quick-setup}

다음 예에서는 **Flint 3 (GL-BE9300)**와 **Slate 7 (GL-BE3600)**을 사용하여 AstroWarp 네트워크를 설정합니다.

Flint 3는 홈 라우터 역할을 하고, Slate 7은 인터넷 액세스를 위해 네트워크 트래픽을 Flint 3로 다시 라우팅하는 여행용 라우터 역할을 합니다.

![네트워크 구성도](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/aw_topology.png){class="glboxshadow"}

1. Flint 3의 인터넷 연결을 설정하세요.

    Flint 3의 웹 관리 패널에 로그인하고 **INTERNET** 페이지로 이동하세요. 지원되는 인터넷 연결 방식인 이더넷, 리피터, 테더링, 셀룰러 중 하나를 사용하여 인터넷에 연결하세요.

    아래 그림에서는 Flint 3 홈 라우터가 이더넷 케이블로 ISP 모뎀(Hong Kong Broadband Network Ltd)에 연결되어 있습니다.

    ![홈 라우터의 인터넷 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/home_internet.png){class="glboxshadow"}

2. 액세스 코드를 생성하세요.

    Flint 3의 웹 관리 패널에서 **CLOUD SERVICES** -> **AstroWarp**로 이동하세요. **Use At Home**을 클릭하세요.

    ![홈 라우터로 사용](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/use_at_home.png){class="glboxshadow"}

    **Access Code**가 생성됩니다. 나중에 사용할 수 있도록 이 코드를 복사하세요.

    ![액세스 코드 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/home_generate_code.png){class="glboxshadow"}

3. Slate 7의 인터넷 연결을 설정하세요.

    Slate 7의 웹 관리 패널에 로그인하고 **INTERNET** 페이지로 이동하세요. 지원되는 인터넷 연결 방식인 이더넷, 리피터, 테더링, 셀룰러 중 하나를 사용하여 인터넷에 연결하세요.

    아래 그림에서는 Slate 7 여행용 라우터가 iPhone 15 Pro의 개인용 핫스팟에 연결되어 있습니다. 이 iPhone은 선전에 있으며 China Unicom Guangdong Province 네트워크를 사용합니다.

    ![여행용 라우터의 인터넷 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/travel_internet.png){class="glboxshadow"}

4. 액세스 코드를 입력하세요.

    Slate 7의 웹 관리 패널에서 **CLOUD SERVICES** -> **AstroWarp**로 이동하세요. **Use While Travelling**을 클릭하세요.

    ![여행용 라우터로 사용](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/use_for_travel.png){class="glboxshadow"}

    2단계에서 얻은 액세스 코드를 입력하세요.

    ![액세스 코드 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/enter_access_code.png){class="glboxshadow"}

    확인이 완료될 때까지 기다리세요.

    ![확인 진행 중](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/verifying.png){class="glboxshadow"}

    이후 Flint 3 홈 라우터에 정상적으로 연결됩니다. 이제 홈 네트워크를 통해 안전하게 인터넷을 이용할 수 있습니다.

    ![여행용 라우터 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/connected_travel.png){class="glboxshadow"}

    Flint 3의 웹 관리 패널에도 아래와 같이 연결 상태가 표시됩니다.

    ![홈 라우터 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/connected_home.png){class="glboxshadow"}

## 연결 테스트 {#test-connectivity}

1. 노트북이나 스마트폰을 Slate 7 여행용 라우터의 Wi-Fi에 연결하세요.

2. 브라우저를 열고 [ipcheck.ing](https://ipcheck.ing/){target="_blank"} 또는 다른 IP 주소 조회 웹사이트를 방문하세요.

    Flint 3의 공인 IP 주소가 표시됩니다. 이는 Slate 7이 Flint 3 홈 라우터를 통해 인터넷에 액세스하고 있음을 나타냅니다.

    ![홍콩 공인 IP 조회 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/ipcheck_hk.png){class="glboxshadow"}

3. Slate 7에서 AstroWarp 연결을 해제한 다음, 웹페이지를 새로 고쳐 IP 조회 요청을 다시 보내세요.

    Slate 7의 공인 IP 주소가 표시됩니다. 이는 Slate 7이 로컬 네트워크를 통해 인터넷에 액세스하고 있음을 나타냅니다.

    ![선전 공인 IP 조회 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/ipcheck_sz.png){class="glboxshadow"}

## 자주 묻는 질문 {#faq}

1. **Q: 동적 액세스 코드는 어떤 형식이며, 유효 시간은 얼마인가요?**

    A: 숫자와 영문 대문자를 조합한 8자 코드이며, 10분 동안 유효합니다.

2. **Q: 홈 라우터에서 연결을 종료하면 여행용 라우터는 어떻게 되나요?**

    A: 여행용 라우터의 연결이 해제되고 네트워크에 액세스할 수 없는 대기 상태가 됩니다. 홈 라우터의 연결이 재개되면 액세스 코드를 다시 입력하지 않아도 여행용 라우터가 자동으로 다시 연결할 수 있습니다.

3. **Q: 여행용 라우터는 어떤 경우에 대기 상태가 되나요?**

    A: 홈 라우터가 다음 조건 중 하나에 해당하면 여행용 라우터가 대기 상태가 됩니다.

    - AstroWarp 연결을 종료한 경우
    - 인터넷 액세스가 끊긴 경우

4. **Q: 오른쪽 상단의 Reset 버튼은 어떤 기능을 하나요?**

    A: 승인된 모든 장치를 지우고 라우터 역할 선택 페이지로 돌아가 역할을 다시 선택할 수 있게 합니다.

5. **Q: 홈 라우터에서 AstroWarp를 초기화하면 여행용 라우터는 어떻게 되나요?**

    A: 홈 라우터가 초기화되면 원격으로 연결된 장치가 AstroWarp 네트워크에서 연결 해제되고, 각 장치의 로컬 네트워크로 돌아가 인터넷에 액세스합니다.

6. **Q: 라우터의 웹 관리 패널에서 새로운 AstroWarp를 활성화한 경우, 이를 비활성화하고 기존 AstroWarp로 다시 전환하려면 어떻게 해야 하나요?**

    A: 라우터의 웹 관리 패널에서 **CLOUD SERVICES** -> **AstroWarp**로 이동한 다음 오른쪽 상단의 **Reset**을 클릭하세요.

    ![초기화](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/reset.png){class="glboxshadow"}

    그런 다음 클라우드 계정으로 [astrowarp.net](https://my.astrowarp.net/#/login){target="_blank"}에 로그인하세요. 로그인한 후 **"+"** 버튼을 클릭하여 라우터를 AstroWarp 네트워크에 추가하세요.

    ![장치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/astrowarp/add_device.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
