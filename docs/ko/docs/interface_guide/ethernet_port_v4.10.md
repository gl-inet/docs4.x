# 이더넷 포트 {#ethernet-port}

**참고**: 이 페이지의 내용은 펌웨어 v4.10 및 이후 버전에 적용됩니다. 기기에서 다른 펌웨어 버전을 실행 중인 경우 아래 선택기를 사용하여 해당 안내로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.10 및 이후 버전" markdown="1">

- [펌웨어 v4.9 및 이전 버전](ethernet_port.md)

</div>

---

웹 관리 패널의 왼쪽에서 **NETWORK** -> **Ethernet Port**로 이동하세요.

이 페이지에는 라우터의 모든 인터페이스가 표시됩니다. 각 인터페이스의 연결 상태를 확인하고, 이더넷 포트의 역할(WAN 또는 LAN)을 관리하며, MAC 주소, 협상된 속도, 현재 링크 상태 등의 포트 세부 정보를 확인할 수 있습니다. 또한 생성한 서브넷에 물리적 인터페이스를 할당할 수 있습니다.

![이더넷 포트](https://static.gl-inet.com/docs/router/en/4/interface_guide/ehternet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: 포트 아이콘이 파란색으로 강조 표시되면 물리적 링크가 활성 상태입니다.

- **Link Down**: 포트 아이콘이 회색이면 물리적 링크가 비활성 상태입니다.

- **Speed**: 이더넷 포트의 협상된 전송 속도입니다.

- **MAC**: 포트의 MAC 주소입니다.

- **VLAN Mode**: LAN 포트의 작동 모드를 Standard 또는 Multiple VLANs 모드로 설정할 수 있습니다.

- **Native Network**: LAN 포트에 할당된 기본 비태그 서브넷입니다.

- **Allowed VLANs**: Multiple VLANs 모드에서 이 포트를 통과할 수 있는 태그 VLAN을 지정합니다.

- **Settings**: 클릭하면 각 포트의 설정 페이지에 액세스합니다.

## WAN {#wan}

이 영역에는 포트 모드(WAN 또는 LAN), MAC 주소, 협상된 속도가 표시됩니다.

![WAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/ehternet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: 물리적 WAN 포트의 현재 작동 모드입니다. 필요에 따라 LAN으로 설정할 수 있습니다.

- **MAC Mode**: 기본값은 Factory Mode입니다. Clone Mode 또는 Random Mode로 전환할 수 있습니다.

- **MAC Address**: WAN 인터페이스의 MAC 주소입니다.

- **Negotiated Network Port Rate**: WAN 인터페이스의 협상된 링크 속도이며, 유효한 링크가 감지될 때만 표시됩니다.

## LAN {#lan}

이 영역에는 LAN 포트 설정이 표시됩니다. 필요에 따라 Ethernet Mode를 **Standard** 또는 **Multiple VLANs**로 설정할 수 있습니다.

### 표준 모드 {#standard-mode}

표준 모드는 하나의 VLAN(비태그)만 허용하며, 최종 기기를 연결하는 데 사용됩니다.

![LAN 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ehternet_port_v4.10/lan1.png){class="glboxshadow" width=600}

- **Negotiated Network Port Rate**: LAN 인터페이스의 협상된 링크 속도이며, 유효한 링크가 감지될 때만 표시됩니다.

- **Ethernet Mode**: 기본값은 Standard Mode입니다.

- **Access Network**: LAN 포트를 서로 다른 서브넷에 할당하여 네트워크를 격리할 수 있습니다.

설정을 완료한 후 Ethernet Port 페이지로 돌아가 설정을 확인할 수 있습니다.

### 다중 VLAN 모드 {#multiple-vlans-mode}

다중 VLAN 모드는 하나의 포트에서 여러 VLAN(태그)을 허용하며, 일반적으로 AP 또는 다른 스위치를 연결하는 데 사용됩니다.

![LAN 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ehternet_port_v4.10/lan2.png){class="glboxshadow" width=600}

- **Negotiated Network Port Rate**: LAN 인터페이스의 협상된 링크 속도이며, 유효한 링크가 감지될 때만 표시됩니다.

- **VLAN Mode**: 다중 VLAN 모드로 전환하려면 Multiple VLANs 탭을 클릭하세요.

- **Untagged Traffic Handling**: 포트의 비태그 패킷 처리 방식을 설정합니다. 이러한 패킷을 바로 삭제하거나, 네이티브 PVID 네트워크로 사용할 다른 서브넷으로 전달하도록 선택할 수 있습니다.

- **Allowed Tagged Networks**: 태그 모드에서 이 포트를 통과할 수 있는 VLAN을 지정합니다. 목록에서 VLAN 네트워크를 선택할 수 있으며, 일치하는 트래픽만 전달됩니다.

설정을 완료한 후 Ethernet Port 페이지로 돌아가 설정을 확인할 수 있습니다.

일부 모델은 듀얼 이더넷 WAN 구성에 사용할 수 있도록 LAN 1을 WAN 포트로 전환하는 기능을 지원합니다. 자세한 내용은 [듀얼 이더넷 WAN](#dual-ethernet-wan)을 클릭하세요.

## 듀얼 이더넷 WAN {#dual-ethernet-wan}

듀얼 이더넷 WAN 기능을 사용하면 기본 LAN 이더넷 포트를 보조 WAN 포트로 전환하여 두 개의 이더넷 연결로 인터넷에 액세스할 수 있습니다. 이를 통해 안정적인 백업 연결을 제공하고 대역폭 사용량이 많은 작업을 위한 대역폭 집성(호환되는 경우)을 지원합니다. 또한 두 개의 독립된 네트워크(예: 업무용 및 개인용)에 동시에 연결할 수 있어 추가 하드웨어 없이 유연성을 높일 수 있습니다.

??? "지원 모델"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※GL-E5800 (Mudi 7)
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

아래 단계에 따라 LAN 포트를 WAN 포트로 전환하세요. 여기서는 Flint 3 (GL-BE9300)를 예로 사용합니다.

1. **Ethernet Port** 페이지에서 **LAN1** 설정을 클릭하여 설정 페이지로 이동하세요. 그런 다음 포트 역할을 WAN으로 전환하고 **Apply**를 클릭하세요.

    ![듀얼 이더넷 WAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/ehternet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    ![듀얼 이더넷 WAN 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ehternet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Ethernet Port 페이지로 돌아가 포트 역할이 WAN으로 전환되었는지 확인할 수 있습니다.

    ![듀얼 이더넷 WAN 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ehternet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. 이제 선택한 포트가 WAN 포트로 작동합니다. 이어서 [여기](multi-wan.md)에서 Multi-WAN을 설정할 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
