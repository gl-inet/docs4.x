# 하드웨어 가속 {#hardware-acceleration}

**참고**: 이 가이드는 펌웨어 v4.2 이하에 적용됩니다. 이후 펌웨어 버전은 [Network Acceleration](network_acceleration.md)을 참조하세요.

---

하드웨어 가속(*하드웨어 NAT, 플로 오프로딩 또는 오프로딩*이라고도 함)은 패킷 전달을 CPU에서 라우터의 SoC/NIC 하드웨어로 처리하도록 전환하여 CPU 부하를 줄입니다. 일반적으로 최대 처리량을 높이고 CPU 사용률을 낮추지만, Linux 네트워킹 스택(netfilter/iptables/nftables) 또는 SQM(Smart Queue Management)에서 사용하는 커널 큐잉 규율(qdisc)에 의존하는 기능에는 중요한 트레이드오프가 있습니다.

하드웨어 가속을 활성화하면 다음 기능이 정상적으로 작동하지 않습니다. Client Speed and Traffic Statistics, Client Speed Limit.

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

## 빠른 설정 {#quick-setup}

웹 관리 패널 왼쪽에서 **NETWORK** -> **Hardware Acceleration**으로 이동하세요.

![하드웨어 가속](https://static.gl-inet.com/docs/router/en/4/interface_guide/hardware_acceleration/hardware_acceleration.png){class="glboxshadow"}

스위치를 켜서 활성화한 다음 Apply를 클릭하세요.

---

## 하드웨어 NAT와 소프트웨어 NAT 비교 {#hardware-nat-vs-software-nat}

* 처리량을 가장 중요하게 생각하고(예: 멀티기가비트 광대역) 라우터에서 SQM 또는 클라이언트별 트래픽 셰이핑을 사용할 필요가 없다면 → Hardware NAT / Network Acceleration을 활성화하세요. 이 설정은 가장 높은 처리량과 가장 낮은 CPU 사용량을 제공합니다.

* 낮은 지연 시간, 일관된 QoS, 클라이언트별 제한을 중요하게 생각하거나 SQM(cake/fq_codel)에 의존한다면 → Software NAT를 사용하세요(하드웨어 오프로딩 비활성화). SQM과 QoS는 패킷이 커널 qdisc 스택을 통과해야 하므로, 오프로딩된 패킷은 이 경로를 우회하여 트래픽 셰이핑이 적용되지 않습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
