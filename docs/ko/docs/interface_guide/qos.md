# QoS(Quality of Service) {#qos-quality-of-service}

**참고**: 이 기능은 펌웨어 v4.9에서 도입되었습니다.

Mango 2 (GL-MG1300)와 같은 일부 모델은 메모리가 부족하여 펌웨어 v4.9 이상에서도 QoS를 지원하지 않습니다. 자세한 내용은 [지원 모델](#supported-models)을 참조하세요.

---

웹 관리 패널의 왼쪽에서 **FLOW CONTROL** -> **QoS**로 이동하세요.

QoS(Quality of Service)는 네트워크가 혼잡할 때 중요한 활동(예: 화상 통화, 게임)의 우선순위를 지정하여 대역폭 할당을 최적화하고, 지연 시간을 줄이며 전반적인 네트워크 성능을 향상합니다.

**참고**:

1. 이 기능은 라우터가 게이트웨이로 작동할 때 라우터를 통과하는 트래픽에만 영향을 줍니다. 여기에는 로컬 클라이언트 트래픽과 VPN 클라이언트 트래픽이 포함됩니다. 라우터가 VPN 서버로 작동할 때 들어오는 트래픽에는 적용되지 않습니다.
2. 라우터가 Drop-in Gateway 모드일 때는 QoS가 적용되지 않습니다.
3. QoS와 SQM은 동시에 활성화할 수 없습니다.
4. QoS는 Network Acceleration과 함께 작동하지 않습니다. 안정적인 성능을 위해 QoS를 활성화하면 Network Acceleration이 자동으로 비활성화됩니다.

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

스위치를 켜서 QoS를 활성화한 다음 아래 단계에 따라 설정을 완료하세요.

![v4.11 QoS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/QoS.png){class="glboxshadow" width=600}

1. **WAN Bandwidth**

    WAN 업로드 및 다운로드 속도(입력 범위: 1 - 10000)를 직접 입력하거나 **Run Speedtest**를 클릭하여 속도를 측정하고 필드를 자동으로 입력하세요. 속도 테스트를 실행하려면 인터넷 연결이 활성화되어 있어야 합니다.

    ![WAN 대역폭 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/wan_bandwidth.png){class="glboxshadow" width=600}

    **참고**: 입력 필드의 값은 **Mbps**(초당 메가비트) 단위입니다. 참고할 수 있도록 이에 해당하는 **MB/s**(초당 메가바이트)도 표시됩니다.

2. **Scheduling Policy**

    정책 모드 하나를 선택할 수 있습니다. 고급 규칙과 일치하는 트래픽에는 해당 규칙이 기본 정책보다 우선 적용됩니다.

    - **Device Priority**

        이 모드에서는 WAN 연결이 혼잡할 때 선택한 로컬 클라이언트에 더 높은 네트워크 우선순위가 부여됩니다. **Add Device**를 클릭하고 WAN 부하가 높을 때 대역폭 우선순위를 부여할 장치를 선택하세요.

        ![장치 우선순위](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/device_priority.png){class="glboxshadow" width=600}

        클라이언트 이름, MAC 주소 또는 IP 주소로 장치를 검색할 수 있습니다. 대상 장치를 선택하고 **Apply**를 클릭하세요.

        ![장치 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/select_devices.png){class="glboxshadow" width=500}

    - **Application Priority**

        이 모드에서는 서로 다른 애플리케이션의 우선순위를 설정할 수 있습니다. 라우터는 그에 따라 대역폭을 할당합니다.

        ![애플리케이션 우선순위](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/application_priority.png){class="glboxshadow" width=600}

        애플리케이션 우선순위를 사용자 지정하려면 **Customize**를 선택하고 **Pre-Set up**을 클릭하세요.

        ![우선순위 사용자 지정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/customize_priority_1.png){class="glboxshadow" width=600}

        팝업 창에서 모든 카테고리는 기본적으로 Medium Priority로 설정됩니다.

        ![우선순위 사용자 지정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/customize_priority2.png){class="glboxshadow" width=600}

        필요한 대로 카테고리를 드래그하여 우선순위를 조정한 다음 **Confirm**을 클릭하세요.

        ![우선순위 사용자 지정 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/customize_priority3.png){class="glboxshadow" width=600}

    - **Advanced QoS**

        이 모드에서는 높은 우선순위의 트래픽에 적용할 고급 QoS 규칙을 만들 수 있습니다. **Add Rule**을 클릭하여 프로토콜, 포트 및 출발지 IP를 기준으로 규칙을 정의하세요.

        ![고급 QoS](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/advanced_qos.png){class="glboxshadow" width=600}

        Name, Protocol, Source Address 및 Destination Port를 지정한 다음 **Apply**를 클릭하세요.

        ![고급 QoS 규칙](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/advanced_qos_rule.png){class="glboxshadow" width=500}

## 펌웨어 v4.9~v4.10 {#for-firmware-v49-to-v410}

스위치를 켜서 QoS를 활성화하면 페이지가 다음과 같이 표시됩니다.

![QoS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/qos.png){class="glboxshadow" width=600}

트래픽 스케줄링에 사용할 최대 업로드 및 다운로드 속도(입력 범위: 1 - 10000)를 설정하세요. 최상의 결과를 얻으려면 실제 인터넷 대역폭에 맞게 설정하세요.

![QoS 속도 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/up_down_speed.png){class="glboxshadow" width=600}

**참고**: 입력 필드의 값은 **Mbps**(초당 메가비트) 단위입니다. 참고할 수 있도록 이에 해당하는 **MB/s**(초당 메가바이트)도 표시됩니다.

그런 다음 서로 다른 애플리케이션의 우선순위를 설정하세요. 라우터는 그에 따라 대역폭을 할당합니다.

![애플리케이션 우선순위](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/app_priority.png){class="glboxshadow" width=600}

애플리케이션 우선순위를 사용자 지정하려면 **Customize**를 선택하고 **Pre-Set up**을 클릭하세요.

![우선순위 사용자 지정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/customize_priority1.png){class="glboxshadow" width=600}

팝업 창에서 모든 카테고리는 기본적으로 Medium Priority로 설정됩니다.

![우선순위 사용자 지정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/customize_priority2.png){class="glboxshadow" width=600}

필요한 대로 카테고리를 드래그하여 우선순위를 조정한 다음 **Confirm**을 클릭하세요.

![우선순위 사용자 지정 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/qos/customize_priority3.png){class="glboxshadow"  width=600}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
