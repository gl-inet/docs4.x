# 이더넷 포트 {#ethernet-port}

**참고**: 이 페이지의 내용은 펌웨어 v4.10 및 이후 버전에 적용됩니다. 기기에서 다른 펌웨어 버전을 실행 중인 경우 아래 선택기를 사용하여 해당 안내로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.10 및 이후 버전" markdown="1">

- [펌웨어 v4.9 및 이전 버전](ethernet_port.md)

</div>

---

웹 관리 패널의 왼쪽에서 **NETWORK** -> **Ethernet Port**로 이동하세요.

이 페이지에는 라우터의 모든 인터페이스가 표시됩니다. 각 인터페이스의 연결 상태를 확인하고, 이더넷 포트의 역할(WAN 또는 LAN)을 관리하며, MAC 주소와 협상된 속도 등의 포트 세부 정보를 확인할 수 있습니다. 또한 생성한 서브넷에 물리적 인터페이스를 할당할 수 있습니다.

다음 예에서는 Slate 7 (GL-BE3600)을 사용합니다. 사용 가능한 포트는 모델에 따라 다를 수 있습니다.

![이더넷 포트](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: 포트 아이콘이 파란색으로 강조 표시되면 물리적 링크가 활성 상태입니다.

- **Link Down**: 포트 아이콘이 회색이면 물리적 링크가 비활성 상태입니다.

- **Speed**: 이더넷 포트의 협상된 전송 속도입니다.

- **MAC**: 포트의 MAC 주소입니다.

- **VLAN Mode**: LAN 포트의 작동 모드를 Standard Mode 또는 Multiple VLANs Mode로 설정할 수 있습니다.

- **Native Network**: LAN 포트에 할당된 기본 비태그 서브넷입니다.

- **Allowed VLANs**: Multiple VLANs Mode에서 이 포트를 통과할 수 있는 태그 VLAN을 지정합니다.

- **Settings**: 클릭하면 각 포트의 설정 페이지에 액세스합니다.

## WAN {#wan}

이 영역에는 포트 모드(WAN 또는 LAN), MAC 주소, 협상된 속도가 표시됩니다.

![WAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: 물리적 WAN 포트의 현재 작동 모드입니다. 필요에 따라 LAN으로 설정할 수 있습니다.

- **MAC Mode**: 기본값은 Factory Mode입니다. Clone Mode 또는 Random Mode로 전환할 수 있습니다.

- **MAC Address**: WAN 인터페이스의 MAC 주소입니다.

- **Negotiated Network Port Rate**: WAN 인터페이스의 협상된 링크 속도이며, 유효한 링크가 감지될 때만 표시됩니다.

## LAN {#lan}

이 영역에서는 LAN 포트의 협상된 링크 속도를 확인하고 VLAN 모드와 네트워크 할당을 설정할 수 있습니다.

![LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: 물리적 LAN 포트의 작동 역할을 지정합니다. 기본값은 **LAN**입니다.

    지원되는 모델에서는 지정된 LAN 포트를 보조 WAN 포트로 설정할 수 있습니다. 자세한 내용은 [듀얼 이더넷 WAN](#dual-ethernet-wan)을 참고하세요.

- **Negotiated Network Port Rate**: LAN 인터페이스의 협상된 링크 속도이며, 유효한 링크가 감지될 때만 표시됩니다.

- **Mode**: 필요에 따라 두 가지 VLAN 모드(**Standard Mode** 및 **Multiple VLANs Mode**) 중에서 선택할 수 있습니다. 자세한 내용은 아래를 참고하세요.

    ??? "Standard Mode"

        Standard Mode에서는 포트가 단일 VLAN의 비태그 트래픽을 전달할 수 있습니다. 일반적으로 컴퓨터, 프린터, IP 카메라와 같은 최종 기기를 연결하는 데 사용됩니다.

        ![LAN 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: 이 포트에서 수신한 비태그 트래픽을 할당할 네트워크를 지정합니다. 선택한 VLAN에 속하는 트래픽은 VLAN 태그 없이 이 포트를 통해 전송됩니다. 드롭다운 목록에서 기본 네트워크(`main (1)`, `guest (9)`, `iot (10)`) 중 하나 또는 생성한 서브넷을 이 포트의 네트워크로 선택할 수 있습니다.

            예를 들어 이 LAN 포트의 Native Network로 `guest (9)`를 선택하고 컴퓨터를 연결하면 컴퓨터에서 수신한 비태그 트래픽이 `VLAN 9`에 할당됩니다. 컴퓨터는 게스트 네트워크에 연결되며 해당 네트워크의 액세스 제어 규칙을 따릅니다.

    ??? "Multiple VLANs Mode"

        Multiple VLANs Mode에서는 포트가 여러 VLAN의 태그 트래픽을 전달할 수 있으며, 선택적으로 네이티브 네트워크의 비태그 트래픽도 전달할 수 있습니다. 일반적으로 VLAN을 지원하는 스위치나 액세스 포인트를 연결하는 데 사용됩니다.

        ![LAN 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: 이 포트의 비태그 트래픽에 사용할 기본 네트워크를 지정합니다. 드롭다운 목록에서 네트워크를 선택하거나 **Drop Untagged Packets**를 선택하여 VLAN 태그가 없는 모든 수신 트래픽을 삭제할 수 있습니다.

        - **Allowed Tagged Networks**: 태그 모드에서 이 포트를 통과할 수 있는 VLAN을 지정합니다. 목록에서 VLAN 네트워크를 선택할 수 있으며, 일치하는 트래픽만 전달됩니다.

            예를 들어 Native Network를 `main (1)`로 설정하고 Allowed Tagged Networks에서 `guest (9)`와 `iot (10)`을 선택하세요. 이 포트는 하나의 이더넷 케이블을 통해 기본 네트워크의 비태그 트래픽과 게스트 및 IoT 네트워크의 태그 트래픽을 전달합니다.

## 듀얼 이더넷 WAN {#dual-ethernet-wan}

듀얼 이더넷 WAN 기능을 사용하면 기본 LAN 이더넷 포트를 보조 WAN 포트로 전환하여 두 개의 이더넷 연결로 인터넷에 액세스할 수 있습니다. 이를 통해 안정적인 백업 연결을 제공하고 대역폭 사용량이 많은 작업을 위한 대역폭 집성(호환되는 경우)을 지원합니다. 또한 두 개의 독립된 네트워크(예: 업무용 및 개인용)에 동시에 연결할 수 있어 추가 하드웨어 없이 유연성을 높일 수 있습니다.

??? "지원 모델"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **참고**: GL-E5800 (Mudi 7)에는 이더넷 포트 1개(기본값은 LAN이며 WAN으로 전환 가능)와 **OTG를 지원하는 USB-C 포트**가 있습니다. 듀얼 이더넷 WAN을 위한 두 번째 이더넷 포트를 추가하려면 별매 USB‑C‑이더넷 어댑터를 USB‑C 포트에 연결하세요.

??? "미지원 모델"
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

아래 단계에 따라 LAN 포트를 WAN 포트로 전환하세요. 여기서는 Slate 7 (GL-BE3600)을 예로 사용합니다.

1. **Ethernet Port** 페이지에서 설정하려는 LAN 포트의 **Settings**를 클릭하세요.

    ![듀얼 이더넷 WAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    그런 다음 포트 역할을 **WAN**으로 전환하고 **Apply**를 클릭하세요.

    ![듀얼 이더넷 WAN 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Ethernet Port 페이지로 돌아가 포트 역할이 WAN으로 전환되었는지 확인할 수 있습니다.

    ![듀얼 이더넷 WAN 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. 이제 선택한 포트가 WAN 포트로 작동합니다. 이어서 [여기](multi-wan.md)에서 Multi-WAN을 설정할 수 있습니다.

## VLAN {#vlan}

### VLAN이란? {#what-is-vlan}

VLAN(Virtual Local Area Network)은 물리적 네트워크를 여러 논리적 네트워크로 나누는 기술입니다. 서로 다른 기기 그룹의 트래픽을 분리하고 각 그룹의 네트워크 액세스 권한을 독립적으로 관리할 수 있습니다.

동일한 스위치에 연결된 기기를 서로 다른 VLAN에 할당할 수 있습니다. 같은 VLAN에 속한 기기는 일반적으로 직접 통신할 수 있지만, 서로 다른 VLAN은 계층 2에서 격리됩니다. VLAN 간 통신에는 계층 3 라우팅이 필요하며, 적용되는 방화벽 또는 액세스 제어 규칙에서 이를 허용해야 합니다.

![VLAN 개요](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### VLAN 사용 사례 {#vlan-use-cases}

다음과 같은 경우에 VLAN 사용을 권장합니다.

- **사무실 네트워크와 게스트 네트워크 분리**: 사무실 기기와 게스트 기기를 서로 다른 VLAN에 할당하세요. 게스트의 인터넷 액세스를 허용하면서 액세스 제어 규칙을 사용하여 사무실 컴퓨터 및 NAS 기기와 같은 내부 리소스에 대한 액세스를 제한하세요.

- **IoT 기기 별도 관리**: 카메라, 스마트 홈 기기 및 기타 IoT 기기를 자체 액세스 권한을 가진 별도의 네트워크에 배치하세요.

- **하나의 이더넷 케이블로 여러 네트워크 전달**: VLAN을 지원하는 스위치나 AP를 연결하여 사무실, 게스트 및 기타 네트워크를 하나의 케이블로 전달하고 배선 수를 줄이세요.

### VLAN ID와 VLAN 태그의 차이 {#vlan-id-vs-vlan-tag}

네트워크 기기는 **VLAN ID**로 VLAN을 구분하고 **VLAN 태그**로 이더넷 프레임에 VLAN 정보를 담아 전달합니다.

- **VLAN ID**는 VLAN을 식별하는 숫자로, **1**부터 **4094**까지의 값을 가집니다. 예를 들면 `VLAN 8` 또는 `VLAN 20`이 있습니다.

- **VLAN 태그**는 이더넷 프레임에 삽입되는 필드로, VLAN ID를 포함하여 네트워크 기기가 트래픽이 속한 VLAN을 판단할 수 있게 합니다.

트래픽은 VLAN 태그의 포함 여부에 따라 **비태그** 또는 **태그** 트래픽으로 구분됩니다.

- **비태그 트래픽**: VLAN 태그가 없는 트래픽입니다. 컴퓨터나 프린터와 같은 최종 기기는 일반적으로 비태그 트래픽을 전송합니다. 수신 포트는 포트 설정에 따라 이를 VLAN에 할당합니다. 예를 들어 포트의 Native Network를 VLAN ID가 20인 네트워크로 설정하면 수신한 비태그 트래픽이 `VLAN 20`에 할당됩니다.

- **태그 트래픽**: VLAN 태그가 포함된 트래픽입니다. 일반적으로 라우터, 스위치 또는 AP 간 연결에서 하나의 이더넷 케이블로 여러 VLAN을 전달하는 데 사용됩니다. 각 태그의 VLAN ID로 트래픽을 구분하며, 연결된 기기는 해당 VLAN을 처리하도록 설정되어 있어야 합니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
