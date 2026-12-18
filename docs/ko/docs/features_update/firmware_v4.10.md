# 펌웨어 v4.10 {#firmware-v410}

이번 릴리스에서는 Mesh, GL.iNet Account, 기본 제공 VLAN 지원을 도입합니다. 또한 GoodCloud 계정 관리를 개선하고 더욱 사용하기 쉬운 인터페이스를 제공하여 전반적인 사용자 경험을 향상합니다.

[펌웨어 다운로드 센터](https://dl.gl-inet.com/){target="_blank"}에서 최신 펌웨어를 다운로드하세요.

## Mesh {#mesh}

[Mesh](../interface_guide/mesh.md)는 Wi-Fi EasyMesh™ 표준을 기반으로 집 전체의 Wi-Fi 범위를 확장하고 끊김 없는 로밍을 지원하는 기능입니다. GL.iNet 라우터가 여러 대 있는 경우, 한 대를 메인 라우터로 설정하고 나머지를 메시 노드로 설정하면 집 안에서 이동하면서 끊김 없이 Wi-Fi 로밍을 사용할 수 있습니다.

![메시 네트워크](https://static.gl-inet.com/docs/router/en/4/features_update/4.10/mesh.png){class="glboxshadow"}

## GL.iNet Account {#glinet-account}

[GL.iNet Account](../interface_guide/glinet_account.md)는 장치를 연결하거나 관리하고 클라우드 서비스에 액세스할 수 있는 통합 페이지를 제공합니다. 하나의 GL.iNet Account로 GoodCloud와 GL.iNet App에 원활하게 액세스하여 네트워크와 장치를 더욱 편리하게 관리할 수 있습니다. 또한 GoodPAS 페이지(GL-MG1300 이외 모델의 v4.10에서는 AstroWarp라는 이름으로 표시됨)에 빠르게 액세스하여 여행용 라우터와 홈 네트워크 간에 보안 연결을 설정할 수 있습니다.

![GL.iNet 계정](https://static.gl-inet.com/docs/router/en/4/features_update/4.10/account.png){class="glboxshadow"}

## GoodCloud {#goodcloud}

[GoodCloud](../interface_guide/cloud.md)는 GL.iNet 라우터를 원격으로 배포하고 관리하는 클라우드 플랫폼입니다. 여러 위치의 장치를 중앙에서 관리하며, 일괄 구성과 펌웨어 업그레이드를 지원합니다. 또한 웹 관리 패널과 SSH를 통한 장치 터미널 원격 액세스를 제공하여 라우터를 더욱 쉽게 원격으로 관리할 수 있습니다.

펌웨어 v4.10에서는 GoodCloud 계정 연결 절차가 간소화되었으며, 공장 초기화 시 클라우드 계정 데이터를 삭제할 수 있습니다.

![GoodCloud](https://static.gl-inet.com/docs/router/en/4/features_update/4.10/goodcloud.png){class="glboxshadow"}

## 서브넷 {#subnet}

[서브넷](../interface_guide/subnet.md) 페이지는 LAN, 게스트 네트워크, IoT 네트워크, 사용자 지정 VLAN 네트워크의 구성을 하나의 통합 화면으로 제공합니다. 모든 서브넷 관련 설정을 위한 중앙 관리 인터페이스에서 여러 서브넷을 생성하고 관리하여 서로 다른 유형의 장치나 트래픽을 격리할 수 있습니다.

다음 그림은 Flint 3 (GL-BE9300)의 Subnet 페이지입니다.

![서브넷](https://static.gl-inet.com/docs/router/en/4/features_update/4.10/subnet.png){class="glboxshadow"}

## 이더넷 포트 {#ethernet-port}

[이더넷 포트](../interface_guide/ethernet_port_v4.10.md) 페이지에는 라우터의 모든 이더넷 인터페이스가 표시됩니다. 연결 상태를 확인하고, 포트 역할을 WAN과 LAN 간에 전환하고, MAC 주소, 협상된 속도, 링크 상태 등의 세부 정보를 확인할 수 있습니다. 또한 생성한 서브넷에 물리 인터페이스를 할당할 수 있어 VLAN(Virtual Local Area Network) 구성에 적합합니다.

다음 그림은 Flint 3 (GL-BE9300)의 Ethernet Port 페이지입니다.

![이더넷 포트](https://static.gl-inet.com/docs/router/en/4/features_update/4.10/ehternet_port.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
