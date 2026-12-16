# SQM(스마트 큐 관리) {#sqm-smart-queue-management}

**참고**: 이 기능은 펌웨어 v4.9에서 도입되었습니다.

Mango 2 (GL-MG1300)와 같은 일부 모델은 메모리가 부족하여 펌웨어 v4.9 이상에서도 SQM을 지원하지 않습니다.

---

웹 관리 패널의 왼쪽에서 **FLOW CONTROL** -> **SQM**으로 이동하세요.

SQM(Smart Queue Management)은 라우터의 네트워크 트래픽을 지능적으로 관리하여 지연 시간과 "버퍼블로트"를 최소화하고 게임과 음성 통화를 더 원활하게 합니다.

**참고**:

1. 이 기능은 라우터가 게이트웨이로 작동할 때 라우터를 통과하는 트래픽에만 영향을 주며, 로컬 클라이언트 트래픽과 VPN 클라이언트 트래픽이 포함됩니다. 라우터가 VPN 서버로 작동할 때 들어오는 트래픽에는 적용되지 않습니다.
2. SQM은 리소스를 많이 사용하므로 대역폭이 낮거나 혼잡한 네트워크에 가장 적합합니다. 고속 연결에서 활성화하면 최대 처리량이 줄어들 수 있습니다.
3. 라우터가 Drop-in Gateway 모드일 때는 SQM이 적용되지 않습니다.
4. SQM과 QoS는 동시에 활성화할 수 없습니다.
5. SQM은 Network Acceleration과 함께 작동할 수 없습니다. SQM을 활성화하면 안정적인 성능을 위해 Network Acceleration이 자동으로 비활성화됩니다.

## 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-MT3000 (Beryl AX)

??? "지원하지 않는 모델"
    - GL-MG1300 (Mango 2)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-A1300 (Slate Plus)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)

## 펌웨어 v4.11 이상 {#for-firmware-v411-and-above}

스위치를 켜서 SQM을 활성화한 다음 아래 단계에 따라 설정을 완료하세요.

![펌웨어 v4.11의 SQM](https://static.gl-inet.com/docs/router/en/4/interface_guide/sqm/sqm_v4.11.png){class="glboxshadow" width=600}

1. **WAN Bandwidth**

    WAN 업로드 및 다운로드 속도(입력 범위: 1 - 10000)를 직접 입력하거나 **Run Speedtest**를 클릭하여 속도를 측정하고 필드를 자동으로 채우세요. 속도 테스트를 실행하려면 인터넷 연결이 활성화되어 있어야 합니다.

    ![WAN 대역폭 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/sqm/wan_bandwidth.png){class="glboxshadow" width=600}

    **참고**: 입력 필드의 값은 **Mbps**(초당 메가비트) 단위입니다. 참고할 수 있도록 이에 해당하는 **MB/s**(초당 메가바이트)도 표시됩니다.

2. **Queue Discipline**

    부하가 있을 때 트래픽을 관리하고 지연 시간을 줄일 큐 규칙을 선택하세요.

    ![큐 규칙 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/sqm/queue_discipline.png){class="glboxshadow" width=600}

    - **cake**: 전반적인 지연 시간을 효과적으로 제어하는 지능형 자동 트래픽 셰이핑입니다(권장).

        큐 규칙으로 **cake**를 선택하면 선택적 기능인 **Cake Autorate**를 사용할 수 있습니다.

        Cake Autorate는 탐색 패킷의 왕복 시간(RTT)에 따라 CAKE 대역폭을 실시간으로 줄이거나 늘리는 지연 시간 기반 셰이퍼입니다. 능동적인 속도 테스트는 수행하지 않으며, 가벼운 ping만 사용합니다. WAN 대역폭이 변동하는 경우에 권장하며, 안정적인 연결에서는 필요하지 않습니다.

        ![Cake Autorate 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/sqm/cake_autorate.png){class="glboxshadow" width=600}

        **참고**: Cake Autorate는 백그라운드에서 지속적으로 탐색 트래픽을 생성합니다. 종량제 연결을 사용할 때는 이로 인한 추가 데이터 사용량을 고려하세요.

        기본 설정은 대부분의 연결에 적합합니다. 다음 매개변수가 Cake Autorate에 미치는 영향을 이해하는 경우에만 변경하세요. 필요한 경우 **Reset to Default**를 클릭하여 기본 탐색 및 임계값 설정을 복원하세요.

        ![탐색 및 임계값 매개변수](https://static.gl-inet.com/docs/router/en/4/interface_guide/sqm/probe_threshold_parameters.png){class="glboxshadow" width=600}

        - **Probe Server Addresses**: 네트워크 품질 탐색에 사용하는 IP 주소 목록으로, 쉼표로 구분합니다.

        - **Probe Interval**: 간격이 짧을수록 더 빠르게 반응하지만 CPU 리소스를 더 많이 사용합니다.

        - **Concurrent Probes**: 동시 탐색 수는 탐색 서버 수를 초과해서는 안 됩니다. 값이 높을수록 CPU 부하가 증가합니다.

        - **Idle Detection Threshold**: 전송 속도가 이 값보다 낮아지면 연결이 유휴 상태로 간주됩니다. 이 값은 설정된 속도 제한의 25%를 초과해서는 안 됩니다.

        - **Download Latency Threshold**: 다운로드 지연 시간이 이 임계값을 초과하면 대역폭 감소가 트리거됩니다.

        - **Upload Latency Threshold**: 업로드 지연 시간이 이 임계값을 초과하면 대역폭 감소가 트리거됩니다.

    - **fq_codel**: 기본적인 지연 시간 감소 기능을 제공하는 간단하고 효율적인 공정 큐잉입니다.

## 펌웨어 v4.9~v4.10 {#for-firmware-v49-to-v410}

스위치를 켜서 SQM을 활성화하고 트래픽 스케줄링에 사용할 최대 업로드 및 다운로드 속도(입력 범위: 1 - 10000)를 설정하세요. 최상의 결과를 얻으려면 실제 인터넷 대역폭과 일치하도록 설정하세요.

![SQM 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/sqm/sqm.png){class="glboxshadow"}

**참고**: 입력 필드의 값은 **Mbps**(초당 메가비트) 단위입니다. 참고할 수 있도록 이에 해당하는 **MB/s**(초당 메가바이트)도 표시됩니다.

![업로드 및 다운로드 속도 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/sqm/up_down_speed.jpg){class="glboxshadow"}

Queue Rule에는 다음 두 가지 옵션이 있습니다.

- **cake**: 전반적인 지연 시간을 효과적으로 제어하는 지능형 자동 트래픽 셰이핑입니다(권장).

- **fq_codel**: 기본적인 지연 시간 감소 기능을 제공하는 간단하고 효율적인 공정 큐잉입니다.

!!! Tip

    QoS와 SQM 설정의 차이점은 QoS에서는 애플리케이션 우선순위를 설정하여 라우터가 그에 따라 대역폭을 할당하도록 하는 반면, SQM에서는 큐 규칙을 선택할 수 있다는 점입니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
