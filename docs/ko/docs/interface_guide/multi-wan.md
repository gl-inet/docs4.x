# Multi-WAN {#multi-wan}

<iframe width="560" height="315" src="https://www.youtube.com/embed/D1s1WScLP4s" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

웹 관리 패널의 왼쪽에서 **NETWORK** -> **Multi-WAN**으로 이동하세요.

라우터에 여러 인터넷 연결 방식을 설정하면 한 연결 방식을 사용할 수 없을 때 짧은 시간 내에 다른 연결 방식으로 자동 전환할 수 있습니다. 또는 여러 인터넷 연결 방식을 동시에 사용하면서 일정한 비율에 따라 네트워크 연결을 각 방식에 할당할 수 있습니다.

GL.iNet 라우터는 [이더넷](internet_ethernet.md), [리피터](internet_repeater.md), [테더링](internet_tethering.md), [셀룰러](internet_cellular.md) 등 여러 방식으로 인터넷에 연결할 수 있습니다.

!!! Note

    1. Wi-Fi 기능이 없는 모델(예: GL-MT2500/GL-MT2500A)은 이더넷, 테더링, 셀룰러 네트워크 연결만 지원합니다.

    2. USB 포트가 없는 모델(예: GL-B3000)은 이더넷과 리피터 네트워크 연결만 지원합니다.

    3. 일부 모델은 [듀얼 이더넷 WAN](ethernet_port.md#dual-ethernet-wan)을 지원하며, 이러한 모델의 Multi-WAN 페이지에는 이더넷 인터페이스가 하나 더 표시됩니다.

## 인터페이스 상태 추적 {#interface-status-track}

GL.iNet 라우터는 최대 5개의 가상 네트워크 인터페이스를 지원하지만, 정확한 수는 모델에 따라 다를 수 있습니다. 예를 들어 GL-MT6000에는 **Ethernet 1**, **Ethernet 2**, **Repeater**, **Tethering**, **Cellular**가 있으며, 각 인터페이스는 소프트웨어로 정의된 구성에서 서로 다른 네트워크 기능을 수행합니다.

라우터는 **ping** 또는 **httping**(v4.3 및 이전 버전에서만 사용) 명령으로 대상 IP에 대한 연결 상태를 추적하여 인터페이스를 사용할 수 있는지 판단합니다.

인터페이스를 사용할 수 있으면 왼쪽에 녹색 점이 표시되고, 그렇지 않으면 회색 점이 표시됩니다.

![인터페이스 상태 추적 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/interface_status_track_1.jpg){class="glboxshadow"}

### 상태 추적 설정 {#status-track-settings}

톱니바퀴 아이콘을 클릭하여 각 네트워크 인터페이스의 상태 추적 설정에 액세스하세요.

아래는 이더넷 인터페이스의 상태 추적 설정 예시이며, 다른 인터페이스에도 동일하게 적용됩니다.

![인터페이스 상태 추적 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/interface_status_track_2.png){class="glboxshadow"}

- **Enable Interface Status Track**: 기본적으로 활성화되어 있습니다. 인터페이스 상태 추적을 비활성화하면 라우터가 물리적 상태(예: 네트워크 케이블 연결 여부)를 기준으로 인터페이스 상태를 판단합니다.

- **Detection Mode**: 이 기능은 v4.5에서 Low Data Mode라는 이름으로 도입되었으며, v4.7에서 Detection Mode로 이름이 변경되었습니다. Normal Mode, Low Data Mode, Strict Mode의 세 가지 모드를 사용할 수 있습니다.

    기본적으로 일반 모드를 사용합니다. 저데이터 모드에서는 인터페이스 네트워크 오류가 발생할 때만 추적하며, 엄격 모드에서는 공인 IP를 대상으로 실행한 감지 명령의 결과만으로 인터페이스 상태를 판단합니다.

    데이터 사용량이 제한된 요금제를 사용하는 경우 Low Data Mode를 사용할 수 있습니다. 다만 네트워크 연결이 끊긴 후 다시 연결되는 속도가 일반 모드보다 약간 느릴 수 있으며, 기본적으로 셀룰러 인터페이스만 활성화됩니다.

- **Track Command**: ping 명령으로 대상 IP에 대한 연결 상태를 추적하여 인터페이스를 사용할 수 있는지 판단합니다. 펌웨어 v4.3 및 이전 버전에서는 httping 명령도 사용할 수 있습니다.

- **IPv4 Track IP**: 여기에서 추적할 IPv4 주소를 사용자 지정할 수 있습니다.

!!! Note

    v4.3 등의 일부 이전 펌웨어에는 **Track Interval**, **Change to Failure Condition**, **Change to Available Condition** 등의 설정이 있습니다. 이러한 설정은 v4.5부터 제거되고 Detection Mode와 Sensitivity Options로 대체되었습니다.

### 민감도 옵션 {#sensitivity-options}

이 기능은 v4.5부터 사용할 수 있습니다.

![민감도 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/sensitivity_options.jpg){class="glboxshadow"}

이 민감도는 인터넷 상태를 감지하는 시간 간격을 결정합니다.

- 네트워크가 안정적이고 동영상 또는 실시간 스트리밍 시청, 게임 등의 용도로 사용하는 경우, 네트워크 연결이 끊겼을 때 빠르게 전환할 수 있도록 높은 민감도를 사용하는 것이 좋습니다.
- 네트워크가 불안정하고 캐시된 파일을 다운로드하는 경우, 네트워크가 계속 전환되거나 연결 실패가 감지되는 것을 방지하기 위해 낮은 민감도를 사용하는 것이 좋습니다.

**팁**: 높은 민감도로 전환하면 네트워크 연결이 끊길 수 있으므로 신중하게 조정하세요.

## Multi-WAN 모드 {#multi-wan-mode}

Multi-WAN에는 **Failover**와 **Load Balance** 두 가지 모드가 있습니다. 두 모드는 상호 배타적이므로 하나만 사용할 수 있습니다.

### 장애 조치 {#failover}

장애 조치는 여러 WAN 연결이 있을 때의 기본 모드입니다. 활성 링크에 장애가 발생하면 라우터가 인터넷 연결을 위해 다른 네트워크 인터페이스로 자동 전환합니다.

![Multi-WAN 장애 조치](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/failover.png){class="glboxshadow"}

각 인터페이스의 우선순위를 설정할 수 있습니다. 활성 인터페이스에 장애가 발생하면 라우터는 사용 가능한 다음 인터페이스 중 우선순위가 가장 높은 인터페이스를 통해 새 연결을 전송합니다. 우선순위가 더 높은 인터페이스를 다시 사용할 수 있게 되면 새 연결은 해당 인터페이스를 사용합니다.

예를 들어 **WAN 1**이 우선순위가 더 높은 인터페이스이고 **WAN 2**가 백업인 경우 다음과 같이 작동합니다.

1. WAN 1에 장애가 발생하면 새 연결은 WAN 2를 사용합니다.
2. WAN 1을 다시 사용할 수 있게 되면 새 연결은 WAN 1을 사용합니다.
3. WAN 2를 통해 이미 설정된 연결은 종료될 때까지 WAN 2에 유지됩니다. 연결을 이동하면 중단되므로 WAN 1으로 이동하지 않습니다.

### 부하 분산 {#load-balance}

부하 분산은 여러 네트워크 링크를 동시에 사용하여 대역폭을 늘리고 전체 처리량을 향상시킵니다.

**Load Ratio**는 인터페이스 간 트래픽 분배 비율을 결정하며, 시스템은 설정된 비율에 따라 새 연결을 각 인터페이스에 분배합니다.

![Multi-WAN 부하 분산](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/load_balance.png){class="glboxshadow"}

다음 두 가지 부하 비율을 설정할 수 있습니다.

- **Default Load Ratio**

    라우터가 네트워크 4개(이더넷, 리피터, 테더링, 셀룰러)에 동시에 연결되어 있고 네 인터페이스 모두 인터넷에 액세스할 수 있는 경우, Load Balance를 활성화하고 1:1:1:1로 설정하면 네 인터페이스가 네트워크 대역폭의 부하를 균등하게 분담합니다. 시스템이 설정된 부하 비율 1:1:1:1에 따라 새 연결을 이 네 인터페이스에 할당하기 때문입니다.

- **Customize Load Ratio**

    이더넷 대역폭이 200 Mbps, 리피터 Wi-Fi 대역폭이 100 Mbps이고 활성 테더링 또는 셀룰러 연결이 없는 경우, 이더넷의 부하 비율을 2, 리피터를 1, 테더링/셀룰러를 0으로 설정할 수 있습니다. 시스템은 설정된 2:1 비율에 따라 새 연결을 할당하므로 이더넷이 리피터의 약 두 배에 해당하는 연결을 처리합니다. 장애 조치 모드와 달리 사용 가능한 인터페이스 간에 부하를 분산하여 전체 처리량 효율을 최적화합니다.

**참고:** 현재 활성 상태인 연결이나 트래픽이 부하 비율과 일치한다는 보장은 없습니다. 사용 시간이 길어질수록 이 비율에 가까워집니다.

## 사용 시나리오 {#usage-scenarios}

* 매장의 계산대 시스템은 유선으로 인터넷에 연결하고, 인근 매장의 Wi-Fi에 리피터로 연결하거나 SIM 카드를 삽입하여 셀룰러 네트워크를 활성화하는 방식을 백업 인터넷 연결로 사용합니다. 이를 통해 네트워크 케이블을 사용할 수 없을 때 모바일 결제가 중단되는 것을 방지합니다.

* 라우터를 리피터로 공용 Wi-Fi에 연결했지만 네트워크 속도가 충분하지 않은 경우, 모바일 테더링을 동시에 사용하여 부하를 분산하고 전체 대역폭을 개선할 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
