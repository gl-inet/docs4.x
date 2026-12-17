# Tor {#tor}

Tor(**The Onion Router**에서 유래)는 익명 통신을 지원하는 무료 오픈 소스 소프트웨어입니다. 사용자가 개인정보를 보호하며 인터넷을 탐색할 수 있도록 돕습니다. [Tor에 대해 자세히 알아보기](https://www.torproject.org/){target="_blank"}.

Tor 기능을 사용하면 라우터에 연결된 기기에서 인터넷으로 향하는 TCP 트래픽이 자동으로 Tor 네트워크를 통해 라우팅됩니다. 각 기기에서 프록시를 설정할 필요는 없습니다. Tor를 통해 접속한 공개 웹사이트에는 사용자의 공인 IP 주소 대신 Tor 출구 노드의 IP 주소가 표시됩니다.

**참고**:

1. 이 기능은 현재 베타 버전이며, 일부 국가에서는 문제가 발생할 수 있습니다. Tor를 활성화하면 다음 기능이 정상적으로 작동하지 않습니다.
    - VPN
    - DNS
    - IPv6
    - AdGuard Home.

2. Tor는 TCP 기반 애플리케이션용으로 설계되었으며, 범용 UDP 전송을 지원하지 않습니다.

## 지원 모델 {#supported-models}

??? "지원 모델"

    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MT3600BE (Beryl 7)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - *GL-SFT1200 (Opal)
    - *GL-MT1300 (Beryl)
    - *GL-E750/E750V2 (Mudi)

    **참고**: *로 표시된 모델은 Tor를 기본적으로 지원하지 않지만, 플러그인을 통해 Tor를 수동으로 설치할 수 있습니다. 자세한 내용은 [여기](#manual-install)를 클릭하세요.

??? "미지원 모델"
    - GL-MG1300 (Mango 2)
    - GL-X2000 (Spitz Plus)
    - GL-AR750S (Slate)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

## 빠른 설정 {#quick-setup}

웹 관리 패널의 왼쪽 메뉴에서 **VPN** -> **Tor**로 이동하세요.

펌웨어 v4.8.4 이상에서는 **APPLICATIONS** -> **Tor**로 이동하세요.

토글 스위치를 클릭하여 Tor를 활성화하고, 필요한 경우 **Custom Exit Nodes**를 활성화한 다음 **Apply**를 클릭하세요.

![Tor 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/tor/enable_tor.png){class="glboxshadow"}

연결이 시작됩니다. 네트워크가 요구 사항을 충족하면 연결 완료 상태가 표시됩니다.

![Tor 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/tor/connected.png){class="glboxshadow" width="672"}

## 수동 설치 {#manual-install}

**참고**: 일부 모델에서는 플러그인을 통해 Tor를 수동으로 설치할 수 있지만, CPU 부하가 증가하고 시스템 응답 속도가 느려질 수 있습니다.

웹 관리 패널의 왼쪽 메뉴에서 **APPLICATIONS** -> **Plug-ins**로 이동하세요.

**gl-sdk4-ui-torview**를 검색하여 설치하세요.

![Tor 플러그인 설치](https://static.gl-inet.com/docs/router/en/4/interface_guide/tor/torview.jpg){class="glboxshadow"}

![Tor 설정 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/tor/torpage.jpg){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
