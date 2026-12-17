# GoodPAS {#goodpas}

**참고**: 이 페이지의 내용은 펌웨어 **v4.11.1** 이상에 적용됩니다. 장치에서 다른 펌웨어 버전을 실행 중이라면 아래 선택기를 사용하여 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.11.1 이상" markdown="1">

- [펌웨어 v4.11.0 이하](goodpas.md)

</div>

---

웹 관리 패널 왼쪽에서 **CLOUD SERVICES** -> **GoodPAS**로 이동하세요.

GoodPAS는 하드웨어와 소프트웨어를 결합한 GL.iNet의 고급 사설 원격 액세스 솔루션입니다. GL.iNet 라우터에서 GoodPAS는 트래픽 난독화 기능이 내장된 AmneziaWG 프로토콜을 사용하여 언제 어디서나 원격 액세스를 위한 안정적이고 안전한 연결을 제공합니다.

GoodPAS는 메인 노드와 하나 이상의 클라이언트 노드 사이에 안전한 연결을 설정하여 원활한 원격 액세스를 제공합니다. 메인 노드는 자체 로컬 네트워크에 대한 액세스를 제공하고 클라이언트 노드의 인터넷 출구 노드 역할을 합니다. 클라이언트 노드의 인터넷 트래픽은 메인 노드의 공인 IP를 사용하여 메인 노드의 네트워크를 통해 인터넷으로 나갑니다.

홈 라우터와 GoodPAS 동글은 메인 노드로만 작동할 수 있습니다. 여행용 라우터와 GoodPAS App을 실행하는 장치는 클라이언트 노드로만 작동할 수 있습니다.

계정을 등록하거나 로그인할 필요 없이 메인 노드에서 제공하는 임시 액세스 코드를 사용하여 클라이언트 노드를 메인 노드와 페어링할 수 있습니다. 이를 통해 여행 중이거나 원격으로 근무할 때 홈 네트워크에 쉽게 액세스할 수 있습니다.

**참고**:

1. GoodPAS App을 실행하는 장치(클라이언트 노드)를 라우터(메인 노드)에 연결하려면 라우터에서 펌웨어 v4.11.1 이상을 실행해야 합니다.

2. 라우팅 충돌이 발생할 수 있으므로 GoodPAS를 다음 기능과 동시에 사용하는 것은 권장하지 않습니다: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale, Tor.

3. GoodPAS가 활성화되어 있으면 Network Mode를 사용할 수 없습니다.

4. GoodPAS가 활성화되면 라우팅 우선순위가 가장 높아지며 VPN Client와 연쇄 연결할 수 없습니다.

    예를 들어, 라우터 A와 라우터 B가 GoodPAS 네트워크를 구성하고 라우터 B가 인터넷 출구 노드인 경우, 라우터 B에서 VPN Client가 활성화되어 있더라도 GoodPAS를 통해 전달된 트래픽은 라우터 B의 WAN 공인 IP를 통해 인터넷으로 나갑니다. 이 트래픽은 라우터 B의 VPN Client 터널을 통해 전달되지 않습니다.

## 빠른 설정 {#quick-setup}

다음 예에서는 **Flint 2 (GL-MT6000)**와 **Beryl AX (GL-MT3000)**를 사용하여 GoodPAS 네트워크를 설정합니다.

Flint 2는 홈 라우터(메인 노드) 역할을 하고, Beryl AX는 인터넷 액세스를 위해 네트워크 트래픽을 Flint 2로 다시 라우팅하는 여행용 라우터(클라이언트 노드) 역할을 합니다.

![네트워크 구성도](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Flint 2의 인터넷 연결을 설정하세요.

    Flint 2의 웹 관리 패널에 로그인하고 **INTERNET** 페이지로 이동하세요. 지원되는 인터넷 연결 방식인 이더넷, 리피터, 테더링, 셀룰러 중 하나를 사용하여 인터넷에 연결하세요.

    아래 그림에서는 Flint 2가 이더넷 케이블로 ISP 모뎀(Hong Kong Broadband Network Ltd)에 연결되어 있습니다.

    ![홈 라우터의 인터넷 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. 액세스 코드를 생성하세요.

    Flint 2의 웹 관리 패널에서 **CLOUD SERVICES** -> **GoodPAS**로 이동하세요. **Get Started**를 클릭하세요.

    ![메인 노드](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    **Client Invitations**에서 **Generate Access Code**를 클릭하세요.

    ![액세스 코드 생성 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    액세스 코드가 생성됩니다. 이 코드를 사용하여 GL.iNet 여행용 라우터 또는 GoodPAS App을 실행하는 장치를 이 메인 노드에 연결할 수 있습니다.

    모바일 장치에서 GoodPAS App을 사용하는 경우 QR 코드를 스캔하여 연결할 수도 있습니다.

    **참고**: 액세스 코드는 **30**분 동안 유효합니다. 만료되면 새 코드를 생성해야 합니다. 대기 중인 액세스 코드는 한 번에 최대 5개까지 존재할 수 있습니다. 한도에 도달하면 사용하지 않은 코드를 삭제한 후 새 코드를 생성하세요.

    ![액세스 코드 생성 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Beryl AX의 인터넷 연결을 설정하세요.

    Beryl AX의 웹 관리 패널에 로그인하고 **INTERNET** 페이지로 이동하세요. 지원되는 인터넷 연결 방식인 이더넷, 리피터, 테더링, 셀룰러 중 하나를 사용하여 인터넷에 연결하세요.

    아래 그림에서는 Beryl AX가 iPhone 17의 개인용 핫스팟에 연결되어 있습니다. 이 iPhone은 선전에 있으며 China Unicom Guangdong Province 네트워크를 사용합니다.

    ![여행용 라우터의 네트워크](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. 액세스 코드를 입력하세요.

    Beryl AX의 웹 관리 패널에서 **CLOUD SERVICES** -> **GoodPAS**로 이동하세요. **Get Started**를 클릭하세요.

    ![클라이언트 노드](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    2단계에서 얻은 액세스 코드를 입력하세요.

    ![액세스 코드 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    확인이 완료될 때까지 기다리세요.

    ![확인 진행 중](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    이후 Beryl AX가 Flint 2에 정상적으로 연결됩니다. 이제 홈 네트워크를 통해 안전하게 인터넷을 이용할 수 있습니다.

5. GoodPAS 연결을 관리하세요.

    여행용 라우터에서는 연결 상태를 확인하고, 링크 속도 테스트를 실행하고, 무선 설정을 동기화할 수 있습니다.

    ![여행용 라우터 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    홈 라우터에서도 연결된 장치와 각 장치의 연결 지속 시간을 확인하고, 장치 연결을 해제하고, 만료된 액세스 코드를 관리할 수 있습니다.

    ![홈 라우터 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## 연결 테스트 {#test-connectivity}

1. 노트북이나 스마트폰을 Beryl AX의 Wi-Fi에 연결하세요.

2. 브라우저를 열고 [ipcheck.ing](https://ipcheck.ing/){target="_blank"} 또는 다른 IP 주소 조회 웹사이트를 방문하세요.

    Flint 2가 사용하는 공인 IP 주소가 표시됩니다. 이는 Beryl AX가 Flint 2를 통해 인터넷에 액세스하고 있음을 나타냅니다.

    ![홍콩 공인 IP 조회 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Beryl AX에서 GoodPAS 연결을 해제한 다음, 웹페이지를 새로 고쳐 IP 조회 요청을 다시 보내세요.

    Beryl AX가 사용하는 공인 IP 주소가 표시됩니다. 이는 Beryl AX가 로컬 네트워크를 통해 인터넷에 액세스하고 있음을 나타냅니다.

    ![선전 공인 IP 조회 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## 링크 속도 테스트 {#link-speed-test}

**Link Speed Test**를 사용하여 GoodPAS 링크를 통한 메인 노드와 클라이언트 노드 간의 연결 속도를 측정할 수 있습니다.

**참고**: 이 테스트는 실제 인터넷 속도가 아니라 GoodPAS 링크의 처리량을 측정합니다.

![링크 속도 테스트 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

**Run Speedtest**를 클릭하고 아래와 같이 결과가 표시될 때까지 기다리세요.

![링크 속도 테스트 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency**: 밀리초(ms) 단위로 측정한 연결 지연 시간입니다.

- **Link Speed**: 초당 메가비트(Mbps) 단위로 측정한 연결 속도입니다.

- **Last Time**: 가장 최근 테스트의 날짜와 시간입니다.

## 무선 설정 동기화 {#sync-wireless-settings}

**Sync Wireless Settings**를 사용하면 여행용 라우터(클라이언트 노드)가 홈 라우터(메인 노드)에서 Wi-Fi 이름(SSID)과 비밀번호를 가져올 수 있습니다. 해당 자격 증명이 저장된 장치는 새 Wi-Fi 이름이나 비밀번호를 입력하지 않아도 연결할 수 있습니다.

**참고**: 이 기능은 클라이언트 노드로 구성된 라우터에서만 사용할 수 있습니다.

이 섹션에서 **Get Now**를 클릭하여 홈 네트워크에서 사용 가능한 Wi-Fi 네트워크를 가져오세요.

![무선 설정 동기화 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

동기화할 네트워크를 하나 이상 선택하세요. 예를 들어 홈 라우터의 5 GHz 네트워크만 선택하면 해당 Wi-Fi 이름과 비밀번호가 여행용 라우터의 5 GHz 네트워크에 적용됩니다. **Sync**를 클릭하세요.

![무선 설정 동기화 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

그러면 아래와 같이 이 섹션에 동기화된 Wi-Fi 네트워크가 표시됩니다.

![무선 설정 동기화 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

여행용 라우터의 **WIRELESS** 페이지에서도 업데이트된 Wi-Fi 설정을 확인할 수 있습니다. 선택하지 않은 네트워크는 기존 설정을 유지합니다.

![무선 설정 동기화 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. 동기화는 홈 라우터의 설정이 아니라 여행용 라우터에서 선택한 Wi-Fi 네트워크를 변경합니다. 영향을 받는 네트워크에 연결된 장치는 연결이 해제될 수 있으며, 동기화된 자격 증명을 사용하여 다시 연결해야 할 수 있습니다.

    2. 여행용 라우터에서 GoodPAS 연결을 해제하거나 GoodPAS를 초기화해도 이전 Wi-Fi 설정이 자동으로 복원되지는 않습니다. 복원하려면 **WIRELESS** 페이지로 이동하여 수동으로 변경하세요.

## 액세스 모드 {#access-mode}

여행용 라우터에서 **Access Mode**를 펼쳐 필요에 따라 **Visible on LAN**을 활성화하거나 비활성화하세요.

![로컬 네트워크에서의 가시성 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Enabled**: 장치가 로컬 장치와 직접 통신할 수 있으며, 모든 인터넷 트래픽은 계속 보안 터널을 통과합니다. 단, 메인 노드의 로컬 네트워크에 액세스하지 못할 수 있습니다.

- **Disabled**: 클라이언트 노드가 위치한 로컬 네트워크의 다른 장치에 사용자 장치가 보이지 않게 됩니다. CarPlay, 화면 공유, 스마트 홈 연결과 같은 로컬 서비스가 작동하지 않을 수 있습니다. 메인 노드의 로컬 네트워크에 액세스할 수 있으며, 모든 인터넷 트래픽은 보안 터널을 통과합니다.

## 자주 묻는 질문 {#faq}

1. **Q: 동적 액세스 코드는 어떤 형식이며, 유효 시간은 얼마인가요?**

    A: 영문 대문자로만 구성된 8자 코드이며, **30**분 동안 유효합니다.

2. **Q: 동일한 액세스 코드를 여러 장치와 공유할 수 있나요?**

    A: 아니요. 각 액세스 코드는 장치 한 대를 연결하는 데만 사용할 수 있습니다. 다른 장치를 연결하려면 새 액세스 코드를 생성하세요.

3. **Q: 메인 노드의 GoodPAS 클라이언트 목록에서 클라이언트 노드를 제거하면 어떻게 되나요?**

    A: 클라이언트 노드는 GoodPAS에서 연결 해제되고 자체 로컬 네트워크를 사용하여 인터넷에 액세스합니다. 다시 연결하려면 메인 노드에서 새 액세스 코드를 생성하고 클라이언트 노드에 입력하세요.

4. **Q: 여행용 라우터는 어떤 경우에 대기 상태가 되나요?**

    A: 메인 노드의 인터넷 액세스가 끊기면 여행용 라우터가 대기 상태가 됩니다.

5. **Q: 여행용 라우터의 GoodPAS 페이지 오른쪽 상단에 있는 Reset 버튼은 어떤 기능을 하나요?**

    A: 여행용 라우터의 현재 GoodPAS 구성을 모두 지우고 보안 연결을 해제합니다. 여행용 라우터는 **GoodPAS** 페이지로 돌아갑니다. 이 작업은 되돌릴 수 없습니다.

    ![클라이언트 노드 초기화](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Q: 홈 라우터에서 GoodPAS를 초기화하면 여행용 라우터는 어떻게 되나요?**

    A: 홈 라우터에서 GoodPAS를 초기화하면 연결된 클라이언트가 제거되고 각 클라이언트의 로컬 네트워크를 통해 인터넷에 액세스하게 됩니다. 홈 라우터는 **GoodPAS** 페이지로 돌아갑니다.

    ![메인 노드 초기화](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Q: GoodPAS App을 실행하는 장치가 홈 라우터에 연결되지 않는 이유는 무엇인가요?**

    A: 홈 라우터에서 펌웨어 v4.11.1 이상을 실행 중인지, 액세스 코드가 사용되지 않았고 만료되지 않았는지 확인하세요. 코드가 이미 사용되었거나 만료되었다면 새 코드를 생성하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
