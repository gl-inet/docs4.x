# Velica 7 Mesh Node (GL-VB3600BE) 사용자 가이드 {#velica-7-mesh-node-gl-vb3600be-user-guide}

## 제품 개요 {#product-overview}

Velica 7 Mesh Node (GL-VB3600BE)는 Velica 7 Mesh Hub (GL-VB7200BE) 또는 Mesh 기능을 지원하는 호환 GL.iNet 라우터에 추가할 수 있는 듀얼 밴드 Wi-Fi 7 장치입니다. 별도로 구매할 수 있으며, 더 많은 방이나 다른 층에 Wi-Fi 범위가 필요할 때 기존 네트워크를 확장할 수 있습니다. 각 노드는 최대 3.6 Gbps의 통합 Wi-Fi 속도를 제공하며, 유선 백홀이나 클라이언트 연결에 사용할 수 있는 2개의 2.5GbE 이더넷 포트를 갖추고 있습니다. 유선 또는 무선 백홀을 지원하며, Mesh 네트워크에 연결되면 메인 라우터의 Wi-Fi 이름과 비밀번호를 동기화합니다.

![gl-vb3600be 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Velica 7 Node 설정 방법 {#how-to-set-up-velica-7-node}

> **Velica 7 Mesh System 키트를 사용하시나요?** 키트에 포함된 허브와 노드 2개는 공장에서 페어링되어 있습니다. 처음 설정할 때는 [Mesh System 설정](../gl-vb7200be/index.md#set-up-the-mesh-system)을 따르세요.

다음 단계는 별도로 구매한 노드를 메인 라우터의 네트워크에 추가하는 경우에 적용됩니다. 메인 라우터로는 Velica 7 Mesh Hub 또는 Mesh 기능을 지원하는 호환 GL.iNet 라우터를 사용할 수 있습니다.

### 시작하기 전에 {#before-you-begin}

1. 메인 라우터의 전원이 켜져 있고 초기 설정이 완료되었으며 인터넷에 연결되어 있는지 확인하세요.
2. 페어링을 위해 노드를 메인 라우터 가까이에 놓으세요.
3. 동봉된 **5V/3A** USB-C 전원 어댑터를 사용하여 노드의 전원을 켜세요.
4. 노드의 상태 LED가 **파란색으로 천천히 깜박일** 때까지 기다리세요. 이는 페어링할 준비가 되었음을 나타냅니다.

### 페어링 시작 {#start-pairing}

다음 방법 중 하나를 선택하여 노드를 메인 라우터와 페어링하세요.

??? note "방법 1: Mesh 버튼 사용"

    이 방법은 메인 라우터가 Velica 7 Mesh Hub (GL-VB7200BE)인 경우에만 적용됩니다.

    1. GL-VB7200BE 허브의 **Mesh** 버튼을 한 번 눌러 페어링을 시작하세요. 허브는 2분 동안 페어링 모드를 유지합니다.
    2. 2분 이내에 GL-VB3600BE 노드의 **Mesh** 버튼을 한 번 눌러 페어링을 시작하세요.
    3. 두 장치의 전원을 켠 상태로 서로 가까이 두세요. 노드가 Mesh 네트워크에 연결되고 허브의 Wi-Fi 설정을 동기화할 때까지 기다리세요.
    4. 허브의 터치스크린을 확인하거나 웹 관리 패널의 **MESH** 페이지를 열어 노드가 온라인 상태인지 확인하세요.

??? note "방법 2: 메인 라우터에서 검색"

    1. 장치(예: 컴퓨터, 노트북 또는 스마트폰)를 메인 라우터의 네트워크에 연결하세요.
    2. 연결된 장치에서 웹 브라우저를 열고 메인 라우터의 관리 주소를 입력하세요. 기본 주소는 [http://192.168.8.1](http://192.168.8.1)입니다. 관리자 비밀번호로 로그인하세요. 주소를 변경한 경우 변경된 주소를 사용하세요.
    3. 로그인한 후 **MESH** 페이지로 이동하세요. 모드를 **Main Router**로 선택하고 **Start Scanning**을 클릭하세요.

        ![Wi-Fi 검색 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        GL-VB3600BE 노드를 선택하고 **Add**를 클릭하세요.
        
        ![Wi-Fi 검색 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. 노드가 연결되고 구성을 동기화할 때까지 기다리세요. 노드가 메인 라우터의 네트워크에 추가되면 아래와 같이 Mesh 토폴로지에 온라인 상태로 표시됩니다.

        ![Mesh 토폴로지](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (선택 사항) GL-VB3600BE 노드를 더 추가해야 하는 경우 **Add** 버튼을 클릭하고 **Wi-Fi Scan**을 선택하여 검색을 시작하세요.

        ![노드 추가](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "방법 3: 유선 백홀"

    메인 라우터의 웹 관리 패널에서 **MESH**로 이동하고, 아직 해당 모드가 활성화되어 있지 않다면 **Main Router**를 선택하세요. Cat6/Cat6A 이상의 케이블을 사용하여 메인 라우터의 LAN 포트 중 하나를 노드의 이더넷 포트 2개 중 하나에 연결하세요. 구성이 동기화될 때까지 기다린 후 메인 라우터의 웹 관리 패널에서 Mesh 토폴로지를 확인하세요.
    
    나머지 포트에는 유선 클라이언트를 연결할 수 있습니다.

> **노드를 찾을 수 없나요?** 노드가 메인 라우터 가까이에 있고 파란색으로 천천히 깜박이는지 확인한 다음 다시 검색하세요.

> 파란색으로 계속 켜져 있거나 빠르게 깜박이는 경우 시작, 페어링 또는 펌웨어 업데이트가 완료될 때까지 기다리세요.

> 다른 라우터와 페어링한 적이 있는 경우 전원이 켜진 상태에서 노드 하단의 **Reset** 버튼을 **10초** 동안 길게 누르세요. 그러면 페어링 정보를 포함한 모든 데이터가 삭제됩니다. 파란색으로 천천히 깜박일 때까지 기다린 후 다시 추가해 보세요.

### 노드 배치 {#place-the-node}

페어링이 완료되면 Wi-Fi 범위를 확장하려는 곳으로 노드를 옮기세요. 무선 백홀을 사용하는 경우 기존 Mesh 네트워크의 Wi-Fi 범위 안에 두고, 연결이 약하면 메인 라우터에 더 가까이 옮기세요. 유선 백홀을 사용하는 경우 메인 라우터의 LAN으로 이어지는 연결에 이더넷 케이블을 다시 연결하세요. 노드에 전원을 다시 연결하고 온라인 상태로 돌아오는지 확인하세요.

노드는 연결된 후 메인 라우터와 동일한 Wi-Fi 이름과 비밀번호를 사용합니다. 장치를 기존 네트워크에 연결하여 집 전체를 아우르는 Mesh 네트워크를 이용하세요.

## 노드 관리 {#manage-your-node}

Mesh 네트워크에 연결된 장치에서 메인 라우터의 웹 관리 패널에 로그인하세요. **MESH** 페이지를 열어 노드의 온라인 상태, 백홀 방식 및 연결 품질을 확인하세요.

![노드 관리 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

토폴로지에서 Mesh 노드를 클릭하면 노드 세부 정보를 확인하고 사용 가능한 관리 작업을 수행할 수 있습니다.

![노드 관리 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
