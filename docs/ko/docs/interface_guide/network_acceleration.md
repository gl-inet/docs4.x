# 네트워크 가속 {#network-acceleration}

네트워크 가속은 CPU 부하를 줄이고 트래픽 패킷 전달 속도를 높이지만, 일부 기능과 충돌할 수 있습니다.

네트워크 가속을 활성화하면 Client Speed and Traffic Statistics와 Client Speed Limit 기능이 정상적으로 작동하지 않습니다.

## 지원 모델 {#supported-models}

??? "지원 모델"

    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)

??? "지원하지 않는 모델"
    - GL-AXT1800 (Slate AX)
    - GL-AX1800 (Flint)
    - GL-A1300 (Slate Plus)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

## 설정 {#setup}

웹 관리 패널의 왼쪽에서 **NETWORK** -> **Network Acceleration**으로 이동하세요.

![네트워크 가속 설정 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_acceleration/network_acceleration.png){class="glboxshadow"}

세 가지 모드를 사용할 수 있습니다.

- **Auto**

    Auto 모드는 실제 사용 상황에 따라 두 가지 가속 모드 사이를 자동으로 전환합니다.

- **Hardware Acceleration**

    하드웨어 가속은 <u>Ethernet</u>과 <u>Repeater</u>에서 작동합니다.

    하드웨어 가속은 NAT, 패킷 전달, 체크섬 검증과 같이 빈번하게 수행되는 네트워크 작업을 NPU나 HWNAT 칩 등의 전용 하드웨어로 넘겨 처리합니다. Ethernet(유선 WAN/LAN)과 Repeater 연결에서 작동하며, 경로가 고정되고 규칙이 단순한 이러한 환경에서 높은 처리량과 낮은 지연 시간을 제공하고 CPU 부하를 최소화하여 회선 속도로 데이터를 전송하는 데 적합합니다.

- **Software Acceleration**

    소프트웨어 가속은 <u>Cellular</u>에서 작동합니다.

    소프트웨어 가속은 라우터의 범용 CPU와 최적화된 커널 또는 드라이버(예: SWNAT)를 함께 사용합니다. 일반적으로 하드웨어 가속을 사용할 수 없는 주요 환경인 Cellular(4G/5G) 연결에서 작동하며, 높은 호환성과 복잡한 프로토콜 지원을 제공합니다. 유연하게 사용할 수 있지만, 대역폭 사용량이 많은 경우, 특히 DPI, QoS 또는 포트 포워딩과 같은 고급 기능을 실행할 때 CPU 병목 현상이 발생할 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
