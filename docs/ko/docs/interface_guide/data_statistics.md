# 데이터 통계 {#data-statistics}

**참고**: 이 기능은 펌웨어 v4.9에서 처음 도입되었습니다.

Mango 2 (GL-MG1300)와 같은 일부 모델은 펌웨어 v4.9 이상을 실행하더라도 메모리가 부족하여 데이터 통계를 지원하지 않습니다. 자세한 내용은 [지원 모델](#supported-models)을 참조하세요.

---

웹 관리 패널 왼쪽에서 **FLOW CONTROL** -> **Data Statistics**로 이동하세요.

Data Statistics는 애플리케이션과 프로토콜별 네트워크 사용량을 확인할 수 있는 직관적인 트래픽 대시보드를 제공합니다. 1시간, 1일, 7일 동안의 기록 추세를 확인하고, 사용량 순위를 표시하며, 장치별 트래픽을 모니터링하고, 원하지 않는 앱을 한 번에 차단할 수 있습니다.

**참고**:

1. 라우터가 Drop-in Gateway 모드에 있으면 Data Statistics가 적용되지 않습니다.
2. Data Statistics는 Network Acceleration과 함께 사용할 수 없습니다. 안정적인 성능을 위해 Data Statistics를 활성화하면 Network Acceleration이 자동으로 비활성화됩니다.
3. Data Statistics는 Client 페이지에 나열된 장치의 트래픽 사용량만 추적합니다. 장치가 터널 인터페이스(예: VPN Client, Tailscale 또는 AstroWarp)를 통해 라우터에 연결되는 경우, 해당 장치에서 시작되어 라우터를 통해 전달되는 트래픽은 이 통계에서 제외됩니다.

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

??? "지원되지 않는 모델"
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

오른쪽 위의 스위치를 전환하여 **Application Total Data**를 확인하세요.

![데이터 통계](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/data_statistics.png){class="glboxshadow"}

이 페이지는 다음 두 부분으로 구성됩니다.

- **Top 10 Apps by Bandwidth Usage**: 선택한 기간(예: 지난 하루) 동안 상위 10개 애플리케이션의 대역폭 사용량을 보여 주는 시간별 추세 차트를 표시합니다.

    차트 위에 마우스를 올리면 특정 시점에 대역폭을 가장 많이 사용한 상위 10개 앱의 데이터 사용량을 확인할 수 있습니다.

    ![상위 10개 앱 차트](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/top10_apps_chart.png){class="glboxshadow"}

- **App Traffic Statistics**: 각 애플리케이션의 Download, Upload, Total Bandwidth를 포함한 자세한 트래픽 지표를 표시합니다. 필요한 경우 검색창에서 특정 앱을 검색하세요.

    열 머리글 옆의 정렬 화살표를 클릭하여 목록을 오름차순 또는 내림차순으로 정렬하세요.

    ![앱 트래픽 통계](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/app_traffic_stat.png){class="glboxshadow"}

### 데이터 저장 규칙 {#data-storage-rules}

1. 트래픽 통계는 15초마다 RAM에 저장되고 1시간마다 플래시에 저장됩니다. 플래시 메모리의 수명을 보호하기 위해 잦은 플래시 쓰기를 방지합니다.

2. 소프트 재부팅으로는 데이터가 손실되지 않습니다. 시스템은 재시작하기 전에 RAM의 데이터를 플래시에 먼저 기록합니다.

3. 하드 재부팅(전원을 뽑았다가 다시 연결하는 방식) 또는 펌웨어 업그레이드(설정 유지)로 인해 최근 1시간까지의 데이터가 손실될 수 있습니다.

### 클라이언트 선택기 {#client-selector}

Client Selector를 사용하면 특정 클라이언트를 선택하거나 기본값인 All clients를 유지할 수 있습니다. 선택한 장치의 트래픽 데이터만 표시하도록 차트와 통계 표가 자동으로 새로 고쳐집니다.

**참고**: 이 기능은 펌웨어 v4.11에서 처음 도입되었습니다.

![클라이언트 선택기](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/client_selector.png){class="glboxshadow"}

### 차트 보기 전환 {#switch-chart-views}

App Traffic Statistics를 확인할 때 필요에 따라 차트 유형을 전환할 수 있습니다.

**참고**: 이 기능은 펌웨어 v4.11에서 처음 도입되었습니다.

![차트 보기 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/switch_chart_views.png){class="glboxshadow"}

- **Line chart**: 선택한 시간 범위 동안의 대역폭 사용량을 추적합니다. 연속 곡선으로 시간에 따른 트래픽 변화를 확인할 수 있어 사용량이 증가하거나 감소하는 추세를 파악하는 데 적합합니다.

    ![선 차트](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/line_chart.png){class="glboxshadow"}

- **Bar chart**: 애플리케이션별 대역폭 사용량을 나란히 비교합니다. 각 막대를 통해 어느 앱이 더 많은 대역폭을 사용하는지 한눈에 확인할 수 있습니다.

    ![막대 차트](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/bar_chart.png){class="glboxshadow"}

- **Pie chart**: 전체 대역폭 사용량을 비율별로 나누어 표시합니다. 각 조각으로 애플리케이션별 트래픽 사용 비중을 확인할 수 있습니다.

    ![원형 차트](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/pie_chart.png){class="glboxshadow"}

### 시간 범위 전환 {#switch-time-range}

필요에 따라 시간 범위를 Past hour, Past day, Past week 중에서 전환할 수 있습니다.

![시간 범위 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/select-time-range.png){class="glboxshadow"}

선택한 시간 범위에 따라 데이터가 표시되는 방식이 달라집니다.

- **세부적으로 확인하는 경우(예: Past Hour)**: 차트에 세밀한 실시간 변동이 표시됩니다. 피크는 더 높고 하락은 더 가파르게 표시되므로 대역폭 사용량의 갑작스러운 급증을 쉽게 확인할 수 있습니다.

    ![지난 1시간](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/past-hour.png){class="glboxshadow"}

- **전체적인 추세를 확인하는 경우(예: Past Day 또는 Past Week)**: 차트가 데이터를 더 긴 시간 축으로 압축하여 표시합니다. 곡선이 더 부드러워지며, 모든 작은 변화가 아닌 전체적인 트래픽 추세를 보여 줍니다.

    ![지난 1주일](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/past-week.png){class="glboxshadow"}

### 통계 지우기 {#clear-statistics}

필요에 따라 왼쪽 위의 빗자루 아이콘을 클릭하여 통계를 지우세요.

![데이터 지우기 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/clear_data_1.png){class="glboxshadow"}

지운 후에는 아래와 같이 페이지가 업데이트됩니다. 새 통계가 로드되기 시작할 때까지 잠시 기다려야 할 수 있습니다.

![데이터 지우기 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/clear_data_2.png){class="glboxshadow"}

## 펌웨어 v4.9~v4.10 {#for-firmware-v49-to-v410}

오른쪽 위의 스위치를 전환하여 **Application Total Data**를 확인하세요.

![데이터 통계](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/data_stat.png){class="glboxshadow"}

이 페이지는 다음 두 부분으로 구성됩니다.

- **Top 10 Apps by Bandwidth Usage**: 선택한 기간(예: 지난 하루) 동안 상위 10개 애플리케이션의 대역폭 사용량을 보여 주는 시간별 추세 차트를 표시합니다.

    차트 위에 마우스를 올리면 특정 시점에 대역폭을 가장 많이 사용한 상위 10개 앱의 데이터 사용량을 확인할 수 있습니다.

    ![상위 10개 앱 차트](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/top10_apps_chart.png){class="glboxshadow"}

- **App Traffic Statistics**: 각 애플리케이션의 Download, Upload, Total Bandwidth를 포함한 자세한 트래픽 지표를 표시합니다. 필요한 경우 검색창에서 특정 앱을 검색하세요.

    열 머리글 옆의 정렬 화살표를 클릭하여 목록을 오름차순 또는 내림차순으로 정렬하세요.

    ![앱 트래픽 통계](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/app_traffic_stat1.png){class="glboxshadow"}

### 데이터 저장 규칙 {#data-storage-rules_1}

1. 트래픽 통계는 15초마다 RAM에 저장되고 1시간마다 플래시에 저장됩니다. 플래시 메모리의 수명을 보호하기 위해 잦은 플래시 쓰기를 방지합니다.

2. 소프트 재부팅으로는 데이터가 손실되지 않습니다. 시스템은 재시작하기 전에 RAM의 데이터를 플래시에 먼저 기록합니다.

3. 하드 재부팅(전원을 뽑았다가 다시 연결하는 방식) 또는 펌웨어 업그레이드(설정 유지)로 인해 최근 1시간까지의 데이터가 손실될 수 있습니다.

### 시간 범위 전환 {#switch-time-range_1}

필요에 따라 시간 범위를 Past hour, Past day, Past week 중에서 전환할 수 있습니다.

![시간 범위 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/select_time_range.jpg){class="glboxshadow"}

선택한 시간 범위에 따라 데이터가 표시되는 방식이 달라집니다.

- **세부적으로 확인하는 경우(예: Past Hour)**: 차트에 세밀한 실시간 변동이 표시됩니다. 피크는 더 높고 하락은 더 가파르게 표시되므로 대역폭 사용량의 갑작스러운 급증을 쉽게 확인할 수 있습니다.

    ![지난 1시간](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/past_hour.png){class="glboxshadow"}

- **전체적인 추세를 확인하는 경우(예: Past Day 또는 Past Week)**: 차트가 데이터를 더 긴 시간 축으로 압축하여 표시합니다. 곡선이 더 부드러워지며, 모든 작은 변화가 아닌 전체적인 트래픽 추세를 보여 줍니다.

    ![지난 1주일](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/past_week.png){class="glboxshadow"}

### 통계 지우기 {#clear-statistics_1}

필요에 따라 왼쪽 위의 빗자루 아이콘을 클릭하여 통계를 지우세요.

![데이터 지우기](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/clear_data1.png){class="glboxshadow"}

지운 후에는 아래와 같이 페이지가 업데이트됩니다. 새 통계가 로드되기 시작할 때까지 잠시 기다려야 할 수 있습니다.

![데이터 지우기](https://static.gl-inet.com/docs/router/en/4/interface_guide/data_statistics/clear_data2.png){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
