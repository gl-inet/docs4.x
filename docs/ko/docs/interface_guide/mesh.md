# 메시 {#mesh}

**참고**: 이 기능은 펌웨어 v4.10에서 도입되었습니다.

Mango 2 (GL-MG1300)와 Mudi 7 (GL-E5800)은 펌웨어 v4.10 이상에서도 메시를 지원하지 않습니다. 자세한 내용은 [지원 모델](#supported-models)을 참조하세요.

---

웹 관리 패널의 왼쪽에서 **MESH**로 이동하세요.

메시는 Wi-Fi EasyMesh™ 표준을 기반으로 집 전체의 Wi-Fi 커버리지를 확장하고 원활한 로밍을 지원하는 기능입니다. GL.iNet 라우터가 여러 대 있다면 한 대를 메인 라우터로, 나머지를 메시 노드로 설정하여 집 안에서 원활한 Wi-Fi 로밍을 사용할 수 있습니다.

어떤 모드를 선택해야 할지 모르겠다면 [메시, 익스텐더, 액세스 포인트 모드 비교](#mesh-vs-extender-vs-access-point-mode)를 참조하세요.

## 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-MT3000 (Beryl AX)
    - ※ GL-BE14000 (Flint 4)
    - ※ GL-BE10000 (Slate 7 Pro)
    - ※ GL-MT3600BE (Beryl 7)
    - ※ GL-MT5000 (Brume 3)
    - ※ GL-BE6500 (Flint 3e)
    - ※ GL-XE3000 (Puli AX)
    - ※ GL-X3000 (Spitz AX)

    **참고**:

    1. ※ 표시가 있는 모델은 베타 펌웨어에서 메시를 지원합니다.

    2. GL-MT5000 (Brume 3)는 메인 라우터로만 사용할 수 있습니다. Wi-Fi가 내장되어 있지 않으므로 메시 노드를 이더넷 케이블로 연결해야 합니다.

??? "지원하지 않는 모델"
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-X2000 (Spitz Plus)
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

## 빠른 설정 {#quick-setup}

다음 예에서는 Flint 3 (GL‑BE9300)와 Slate 7 (GL‑BE3600)을 사용하여 메시 네트워크를 구성합니다.

**Flint 3**는 인터넷에 연결하고 모든 메시 노드를 관리하는 메인 라우터입니다.

**Slate 7**은 메인 라우터의 Wi-Fi 커버리지를 확장하는 메시 노드입니다.

1. 메시 노드의 전원을 켜고 메인 라우터 가까이에 놓으세요.

    처음 설정할 때는 빠르게 검색할 수 있도록 메시 노드를 메인 라우터 옆에 두세요. 설정이 완료되면 Wi-Fi 커버리지를 확장하기 위해 메인 라우터와 Wi-Fi 음영 지역 사이의 중간 지점으로 옮길 수 있습니다.

2. 메시 노드의 웹 관리 패널에 로그인하고 **MESH**로 이동하세요. **Mesh Node**를 클릭하세요.

    ![메시 노드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/mesh_node.png){class="glboxshadow"}

    노드가 검색 가능한 상태가 되며, 메시 네트워크에 추가되기 전에는 네트워크에 연결되지 않습니다.

3. 메인 라우터의 웹 관리 패널에 로그인하고 **INTERNET**으로 이동하세요. 지원되는 연결 유형인 Ethernet, Repeater, Tethering 또는 Cellular 중 하나를 통해 인터넷에 연결하세요.

4. 인터넷 설정을 마친 후 **MESH**로 이동하고 **Main Router**를 클릭하세요.

    ![메인 라우터 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/main_router.png){class="glboxshadow"}

5. 페이지에는 메시 노드를 추가하는 두 가지 방법인 Wi-Fi Scan과 Ethernet Backhaul이 표시됩니다.

    ![메시 노드 추가 방법](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/add_mesh_node.jpg){class="glboxshadow"}

    아래에서 해당하는 안내를 선택하여 메시 노드를 추가하세요.

    ??? note "Wi-Fi Scan"

        **Start Scanning**을 클릭하세요.

        ![메시 노드 검색 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/start_scanning.png){class="glboxshadow"}

        Wi-Fi를 통해 주변 메시 노드를 검색하기 시작합니다. 추가할 장치를 선택하고 **Add**를 클릭하세요.

        ![Wi-Fi 검색으로 추가할 노드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/wifiscan1.png){class="glboxshadow"}

        메시 노드가 메시 네트워크에 추가됩니다. **Finish**를 클릭하세요.

        ![Wi-Fi 검색을 통한 노드 추가 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/wifiscan2.png){class="glboxshadow"}

    ??? note "Ethernet Backhaul"

        이더넷 케이블로 메시 노드의 WAN 포트를 메인 라우터의 LAN 포트에 연결하면 이더넷 백홀 네트워크가 자동으로 구성됩니다.

        ![이더넷 백홀 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/ethernet_backhaul.png){class="glboxshadow"}

6. 메시 노드가 추가되면 메인 라우터의 관리 패널에 토폴로지가 표시됩니다.

    ![메인 라우터에 표시된 메시 토폴로지](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/main_topology_wifi.png){class="glboxshadow"}

## 노드 관리 {#manage-nodes}

설정이 완료되면 메시 노드의 기존 IP 주소로는 더 이상 액세스할 수 없습니다. 메인 라우터의 관리 패널에서 메인 라우터와 모든 메시 노드를 관리할 수 있습니다.

### 노드 세부 정보 보기 {#view-node-details}

메인 라우터의 관리 패널에서 **MESH**로 이동하고 토폴로지의 **Main Router**를 클릭하세요.

![토폴로지에서 메인 라우터 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/main_node_info1.png){class="glboxshadow"}

모델, IP 주소 및 MAC 주소, 가동 시간, 연결된 클라이언트 등 메인 라우터의 세부 정보를 확인할 수 있습니다.

![메인 라우터 세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/main_node_info2.png){class="glboxshadow"}

토폴로지에서 **Mesh Node**를 클릭하세요.

![토폴로지에서 메시 노드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/mesh_node_info1.png){class="glboxshadow"}

모델, IP 주소 및 MAC 주소, 펌웨어 버전, 가동 시간, 연결된 클라이언트 등 메시 노드의 세부 정보를 확인할 수 있습니다.

![메시 노드 세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/mesh_node_info2.png){class="glboxshadow"}

### 메시 노드 편집 {#edit-mesh-node}

메인 라우터의 관리 패널에서 **MESH**로 이동하고 토폴로지의 **Mesh Node**를 클릭하세요.

![편집할 메시 노드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/mesh_node_info1.png){class="glboxshadow"}

각 메시 노드의 기본 이름은 "Node" 뒤에 MAC 주소의 마지막 네 자리를 붙인 형식입니다. 편집 아이콘을 클릭하여 메시 노드의 이름을 변경하세요.

![메시 노드 이름 편집 아이콘](https://static.gl-inet.com/docs/router/en/4/interface_guide/astromesh/edit_node1.png){class="glboxshadow"}

![메시 노드 이름 변경](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/edit_node2.png){class="glboxshadow"}

### 메시 노드에 액세스 {#access-mesh-node}

메인 라우터의 관리 패널에서 **MESH**로 이동하고 토폴로지의 **Mesh Node**를 클릭하세요.

![액세스할 메시 노드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/mesh_node_info1.png){class="glboxshadow"}

오른쪽 위의 톱니바퀴 아이콘을 클릭하고 **Open Admin Panel**을 선택하세요.

![메시 노드 관리 패널 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/access_mesh_node1.png){class="glboxshadow"}

메인 라우터가 할당한 IP 주소의 메시 노드 로그인 페이지로 이동합니다. 이제 메시 노드에 로그인할 수 있습니다.

![메시 노드 관리 패널 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/access_mesh_node2.png){class="glboxshadow"}

### 노드 추가 {#add-more-nodes}

필요에 따라 토폴로지 오른쪽 위의 **Add**를 클릭하여 노드를 더 추가하세요.

![메시 노드 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/mesh/add_node.png){class="glboxshadow"}

## 메시, 익스텐더, 액세스 포인트 모드 비교 {#mesh-vs-extender-vs-access-point-mode}

세 모드 모두 Wi-Fi 커버리지를 확장할 수 있습니다. 주요 차이점은 메인 라우터에 연결하는 방식과 장치를 설정하고 관리하는 방식입니다. **백홀**은 메인 라우터와 익스텐더, 액세스 포인트 또는 메시 노드 사이의 연결입니다.

다음 표는 GL.iNet의 독립형 익스텐더 모드 및 액세스 포인트 모드와 GL.iNet의 메시 구현을 비교합니다.

| 기능 | 익스텐더 모드 | 액세스 포인트 모드 | 메시 모드 |
|---|---|---|---|
| **무선 백홀** | ✅ 지원 | ❌ 해당 없음 | ✅ 지원 |
| **이더넷 백홀** | ❌ 이 모드에서는 사용하지 않음 | ✅ 지원 | ✅ 지원 |
| **전이중 백홀** | ❌ Wi-Fi는 반이중 | ✅ 이더넷 | ✅ 이더넷만 해당, 무선 백홀은 여전히 반이중 |
| **2.4/5 GHz 무선 백홀** | ⚠️ 사용 가능한 대역은 모델과 펌웨어에 따라 다름 | ❌ 해당 없음 | ⚠️ 사용 가능한 대역은 모델과 펌웨어에 따라 다름 |
| **6 GHz 무선 백홀** | ⚠️ 모델과 펌웨어에 따라 다름 | ❌ 해당 없음 | 🔜 향후 지원 예정 |
| **Wi-Fi 로밍** | ✅ 클라이언트가 제어 | ✅ 클라이언트가 제어 | ✅ 클라이언트가 제어하며 802.11k/v가 보조 |
| **Wi-Fi 설정 자동 동기화** | ❌ 개별 설정 | ❌ 개별 설정 | ✅ 메인 라우터에서 동기화 |
| **중앙 집중식 노드 관리** | ❌ 개별 설정 | ❌ 개별 설정 | ✅ 메인 라우터에서 관리 |
| **네트워크 토폴로지 및 클라이언트 개요** | ❌ 메시 전체 개요 없음 | ❌ 메시 전체 개요 없음 | ✅ 메인 라우터에서 확인 가능 |
| **중앙 집중식 확장 관리** | ❌ 독립적인 익스텐더 | ❌ 독립적인 액세스 포인트 | ✅ 메인 라우터 한 대와 최대 8개 노드 |
| **중앙에서 관리하는 무선 홉** | ❌ 메시에서 관리하지 않음 | ❌ 해당 없음 | ✅ 최대 3개의 무선 홉 |
| **유선/무선 백홀 자동 전환** | ❌ 메시에서 관리하는 전환 없음 | ❌ 메시에서 관리하는 전환 없음 | ✅ 이더넷 우선 사용 |
| **적합한 용도** | 간단한 무선 커버리지 확장 | 이더넷을 사용할 수 있는 곳에서 커버리지 확장 | 유선, 무선 또는 혼합 연결을 통한 통합 커버리지 제공 |

✅ 지원 · ❌ 이 모드에서 지원하지 않거나 해당 없음 · ⚠️ 하드웨어, 펌웨어 또는 설정에 따라 다름 · 🔜 지원 예정 기능

메시는 지원되는 주 네트워크, 게스트 네트워크, IoT 및 MLO Wi-Fi 설정을 동기화합니다. 또한 지원되는 GL.iNet 노드의 재시작, 제거, 업데이트를 비롯한 중앙 집중식 노드 관리를 제공합니다. Wi-Fi 검색, 이더넷 연결 또는 지원되는 경우 Mesh/WPS 버튼을 통해 노드를 추가할 수 있습니다. 백홀 관리에는 이더넷 우선 사용, 유선/무선 전환, 루프 방지가 포함됩니다.

### 성능 차이 이해하기 {#understanding-performance-differences}

#### 익스텐더 모드 {#extender-mode}

장치는 기존 Wi-Fi 네트워크에 연결됩니다. 이 업스트림 연결에 사용되는 무선 모듈은 메인 라우터의 채널을 따릅니다. 같은 무선 모듈을 사용하는 클라이언트도 해당 채널을 사용하므로 업스트림 트래픽과 클라이언트 트래픽이 무선 전송 시간을 공유합니다.

지원되는 멀티밴드 모델에서는 별도의 무선 모듈이 다른 대역의 클라이언트에 서비스를 제공할 수 있습니다. 예를 들어 익스텐더가 2.4 GHz로 업스트림에 연결하면서 별도의 5 GHz 무선 모듈로 클라이언트에 서비스를 제공할 수 있습니다. 이 두 연결은 같은 채널의 무선 전송 시간을 두고 경쟁하지 않습니다. 사용 가능한 조합은 모델과 펌웨어에 따라 다르며, 익스텐더 모드가 본질적으로 단일 대역 작동으로 제한되는 것은 아닙니다.

동일한 업스트림 채널 요구 사항은 GL.iNet의 Repeater 연결 기능에도 적용됩니다. 다만 Repeater 작동 방식과 독립형 익스텐더 네트워크 모드는 다른 측면에서 차이가 있습니다.

#### 무선 메시 {#wireless-mesh}

테스트한 트라이밴드 메시 구성에서는 노드가 **무선 백홀에 5 GHz를 사용**합니다. 노드의 5 GHz 채널은 메인 라우터를 따르며 독립적으로 변경할 수 없지만, 별도의 **2.4 GHz 및 6 GHz 채널 설정은 독립적으로 구성할 수 있습니다**. 이는 채널 설정에 대한 설명이지, 클라이언트 장치가 어떤 대역에 연결할 수 있는지를 나타내는 것은 아닙니다. 클라이언트용 채널을 변경해도 백홀 대역은 변경되지 않습니다.

따라서 성능에 미치는 영향은 클라이언트가 연결되는 방식에 따라 달라집니다.

- **5 GHz로 연결된 장치:** 휴대전화, 노트북 또는 다른 장치가 메시 노드의 5 GHz Wi-Fi에 연결되어 있고 같은 무선 모듈이 무선 백홀도 처리하는 경우, 두 연결은 무선 전송 시간을 공유합니다. 노드의 5 GHz 채널이 고정되어 있다고 해서 클라이언트 장치가 해당 대역에 연결할 수 없는 것은 아닙니다.
- **2.4 GHz 또는 6 GHz로 연결된 장치:** 이러한 클라이언트가 5 GHz 무선 백홀과 별도의 무선 모듈을 사용하면 두 링크 사이에 동일 채널 전달로 인한 성능 저하가 발생하지 않습니다.

이는 테스트한 구성에 대한 설명이며, 지원되는 모든 메시 모델에 해당하는 것은 아닙니다. 별도의 무선 모듈을 통한 전달은 메시만의 기능이 아니며, 익스텐더에서 메시로 전환한다고 해서 처리량이 자동으로 향상되는 것은 아닙니다.

#### 액세스 포인트 모드와 유선 메시 {#access-point-mode-and-wired-mesh}

두 방식 모두 메인 라우터와의 연결에 이더넷을 사용합니다. 이더넷 백홀은 전이중으로 작동하며 Wi-Fi로 백홀 트래픽을 전송하지 않습니다. 클라이언트의 Wi-Fi 연결은 여전히 반이중입니다. 다른 하드웨어와 조건이 비슷하다면 액세스 포인트 모드와 유선 메시는 비슷한 처리량을 제공할 수 있으며, 메시는 여기에 통합 설정과 관리 기능을 더합니다.

메시는 이더넷 백홀을 우선 사용하며, 적절한 무선 연결을 사용할 수 있을 때 무선으로 전환할 수 있습니다. 테스트한 구성에서는 이더넷 백홀이 활성화되어 있을 때에도 노드의 5 GHz 채널이 메인 라우터와 일치하는 상태를 유지합니다. 그렇다고 해서 무선 백홀이 트래픽을 전달하고 있다는 뜻은 아닙니다. 이더넷은 무선 데이터 백홀 홉을 없애지만, 같은 Wi-Fi 채널을 사용하는 주변 노드와 클라이언트는 여전히 무선 전송 시간을 두고 경쟁할 수 있습니다.

!!! note "6 GHz 메시 백홀 — 향후 지원 예정"

    6 GHz 메시 백홀을 사용하려면 메인 라우터와 메시 노드 양쪽 모두에 호환되는 6 GHz 하드웨어와 이를 지원하는 펌웨어가 필요합니다. 메시를 지원하는 모든 모델이 이 기능을 지원할 것이라고 가정하지 마세요.

    이는 클라이언트를 노드의 기존 6 GHz Wi-Fi 네트워크에 연결하는 것과는 다릅니다. 6 GHz 백홀을 사용하면 별도의 5 GHz 무선 모듈이 백홀 채널의 무선 전송 시간을 공유하지 않고 클라이언트에 서비스를 제공할 수 있습니다. 무선 모듈이 클라이언트에도 서비스를 제공하는 대신 백홀 용도로만 예약되어 있을 때에만 백홀 전용이라고 할 수 있습니다.

!!! important "별도의 무선 모듈을 사용해도 Wi-Fi가 전이중이 되는 것은 아닙니다"

    각 Wi-Fi 링크는 여전히 반이중입니다. 별도의 무선 모듈을 통한 전달은 백홀 링크와 클라이언트 링크가 하나의 채널을 공유하지 않도록 하지만, 다른 간섭, 경합 또는 다중 홉의 한계를 없애지는 못합니다. 종단 간 처리량은 여전히 더 느린 링크와 네트워크 조건에 의해 제한됩니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
