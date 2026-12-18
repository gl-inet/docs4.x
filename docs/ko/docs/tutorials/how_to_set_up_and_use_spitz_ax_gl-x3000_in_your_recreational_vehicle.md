# 레저용 차량에서 Spitz AX (GL-X3000) 설정 및 사용 방법 {#how-to-set-up-and-use-spitz-ax-gl-x3000-in-your-recreational-vehicle}

이 가이드에서는 레저용 차량에서 Spitz AX를 설정하고 사용하는 방법을 설명합니다. 시작하기 전에 다음 추가 장비와 서비스 중 필요한 항목을 준비하세요.

- 사용하는 인터넷 연결 방식에 따라 SIM 카드 또는 USB 케이블(테더링용). SIM 카드를 사용하는 경우 통신사에 APN을 문의하세요.
- 더 나은 커버리지가 필요한 경우 지붕 안테나.
- 셀룰러 커버리지가 없는 지역으로 이동하는 경우 [Starlink 구독](https://www.starlink.com/roam){target="_blank"}.

---

## 1. Spitz AX 및 기타 장비 설치 {#1-install-your-spitz-ax-and-other-equipment}

여행을 시작하기 전에 다음 단계에 따라 Spitz AX를 설정하세요.

### 1단계: Spitz AX의 위치 선택 {#step-1-choose-a-location-for-your-spitz-ax}

최대 커버리지를 확보하려면 중앙에 있고 장애물이 없는 위치를 선택하는 것이 좋습니다. 전원 어댑터 케이블의 길이가 1m이므로 전원에서 1m 이내인 위치인지 확인하세요.

![위치](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/x3000-with-power-source.jpg){class="glboxshadow"}

Spitz AX를 평평한 표면에 놓거나 벽에 설치할 수 있습니다. 벽에 설치하려면 다음 단계를 따르세요.

### (선택 사항) 2단계: Spitz AX를 벽에 설치 {#optional-step-2-install-your-spitz-ax-on-the-wall}

Spitz AX를 벽에 설치하는 방법은 두 가지입니다.

- 제공된 접착 패드 사용
- 벽면 마운트 사용

벽면 마운트는 패키지에 포함되어 있습니다. Spitz AX를 벽에 설치하려면 다음 단계를 따르세요.

1. 나사를 사용하여 마운트를 벽에 부착하세요.
2. Spitz AX를 마운트에 끼우세요.

![벽면 마운트](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/x3000-with-screws.jpg){class="glboxshadow"}

### (선택 사항) 3단계: RV 지붕 안테나 설치 {#optional-step-3-install-the-rv-roof-antenna}

![지붕](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/x3000-with-roof-antenna.jpg){class="glboxshadow"}

더 나은 신호를 얻으려면 Spitz AX에 지붕 안테나를 사용하세요. 최적의 네트워크 신호를 제공하는 [MobileMark의 LTMG942 멀티밴드 안테나](https://www.mobilemark.com/product/ltmg942-4xlte-2xwifi-gnss/){target="_blank"} 사용을 권장합니다. 다른 브랜드의 지붕 안테나를 사용하려면 다음 요구 사항을 충족하는지 확인하세요.

- 셀룰러 안테나 4개, 수신 주파수 범위 600M~6GHz.
- Wi-Fi 안테나 2개, 수신 주파수 범위: 2.4G~2.5GHz, 5.15~5.84GHz.

![안테나](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/x3000-with-six-antennas.jpg){class="glboxshadow"}

**참고:** GPS 안테나가 포함된 7-in-1 안테나를 사용할 수 있지만 Spitz AX에는 6개의 안테나만 연결하면 됩니다. Spitz AX의 DIV/GNSS 인터페이스는 수신 주파수 600M~6GHz의 셀룰러 안테나가 GPS 주파수 대역을 지원하므로 GPS 신호를 지원합니다. Spitz AX는 명령줄을 사용하여 GPS 위치를 확인할 수 있지만 현재 지도에 위치를 표시하는 기능은 지원하지 않습니다.

신호 감쇠를 방지하려면 지붕 안테나에서 Spitz AX까지 연결하는 무선 주파수 케이블의 길이가 5m를 초과하지 않아야 합니다. (예를 들어 MobileMark의 무선 주파수 케이블 길이가 5m이면 3000MHz에서 신호 수신이 3dB 감소하여 신호 강도가 절반으로 줄어듭니다. 신호 주파수가 높을수록 감쇠가 커집니다.)

[Spitz AX의 안테나 교체 방법을 알아보세요.](how_to_install_or_change_antennas.md)

---

## 2. Spitz AX의 인터넷 설정 {#2-set-up-the-internet-for-your-spitz-ax}

여행 중 인터넷에 액세스할 수 있도록 SIM 카드를 사용하여 인터넷을 설정하세요.

Spitz AX에는 5G NR 모듈이 내장되어 있으며 듀얼 SIM 카드를 지원합니다. 이동통신사마다 SIM 카드에 제공하는 셀룰러 요금제가 다르고 사용하는 APN도 다릅니다. 설정에 APN을 입력해야 하므로 통신사에 APN을 확인하세요.

SIM 카드를 설정하려면 다음 단계를 따르세요.

1. SIM 카드를 삽입하세요.
![SIM 삽입](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/x3000-with-sim-card.jpg){class="glboxshadow"}
2. 전원 어댑터를 연결하고 라우터를 켜세요.

APN을 입력하려면 다음 단계를 따르세요.

1. 웹 브라우저에 `192.168.8.1`을 입력하고 로그인하세요.
2. 왼쪽 위에 통신사 이름이 표시됩니다. **Manual Setup**을 클릭하세요.
3. **APN** 옆에 APN을 입력하세요.
4. **Apply**를 클릭하세요.

SIM 카드를 두 개 사용하는 경우 한 번에 하나의 SIM 카드만 작동한다는 점에 유의하세요. 매번 사용할 SIM 카드를 수동으로 선택할 수 있습니다. 또는 [Auto Switch 기능](../interface_guide/internet_cellular.md#setup-for-dual-sim-models)을 활성화하세요. 라우터가 SIM 카드 중 하나에서 인터넷에 정상적으로 액세스할 수 없음을 감지하면 다른 SIM 카드로 자동 전환합니다. 전환을 완료하는 데 약 1분이 걸립니다.

---

## 3. 다양한 상황에서 Spitz AX 사용 {#3-use-spitz-ax-in-different-scenarios}

### 도로에서 {#on-the-road}

![도로에서](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/rv-connectivity_scene_rv-antennas.png){class="glboxshadow"}

도로를 주행할 때는 이전 단계에서 설정한 SIM 카드를 통해 인터넷에 연결할 수 있어야 합니다.

### 캠핑장에서 {#at-a-campground}

![캠핑장](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/rv-connectivity_scene_repeater.png){class="glboxshadow"}

여행 중 캠핑장에 정차하면 해당 장소에서 제공하는 공용 Wi-Fi 네트워크를 사용하여 셀룰러 데이터를 절약할 수 있습니다. [기존 Wi-Fi 네트워크에 연결하는 방법을 알아보세요.](../interface_guide/internet_repeater.md)

Wi-Fi 네트워크에 한 번 연결하면 Spitz AX가 네트워크 이름과 비밀번호를 기억할 수 있습니다. 다음에 해당 장소 근처에 오면 네트워크에 자동으로 연결됩니다.

### 셀룰러 커버리지가 없는 지역에서 {#in-areas-without-cellular-coverage}

![셀룰러](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_and_use_in_recreational_vehicle/rv-connectivity_scene_starlink.png){class="glboxshadow"}

셀룰러 커버리지가 없는 지역(예: 인구가 드문 사막 지역)으로 이동하는 경우 위성 인터넷 서비스인 Starlink를 사용하세요. 이렇게 하면 셀룰러 커버리지가 좋은 지역에서는 Spitz AX가 수신하는 5G 신호를 사용하고, 셀룰러 커버리지가 없는 지역에서는 Starlink를 사용할 수 있습니다.

Starlink 안테나를 설치할 때 안테나를 가리는 장애물이 없는지 확인하세요. 도로 양쪽의 장애물(예: 나무)은 수신에 영향을 주므로 장애물에서 떨어진 곳에 주차하세요.

---

## 4. 장애 조치 우선순위 설정 {#4-set-failover-priorities}
Spitz AX는 Multi-WAN(장애 조치 및 부하 분산)을 지원합니다. 사용 시나리오에 따라 네트워크별 장애 조치 우선순위를 설정할 수 있습니다.

| 시나리오| 우선순위 |
| --------| ------- |
| 캠핑장에서(리피터를 사용하여 Wi-Fi 네트워크에 연결됨)    | <p>셀룰러보다 리피터에 더 높은 우선순위를 할당하세요.</p> <p>캠핑장을 떠나면 라우터가 자동으로 셀룰러로 전환합니다.</p>|
| Starlink(이더넷) + 셀룰러 | 셀룰러에 이더넷보다 더 높은 우선순위를 할당하세요. <p>셀룰러 커버리지가 있는 지역에서는 라우터가 셀룰러 네트워크를 사용합니다.</p> <p>셀룰러 커버리지가 없는 지역에 도착하면 라우터가 이더넷을 통해 Starlink로 자동 전환합니다.</p>|

장애 조치를 설정하려면 [장애 조치](../interface_guide/multi-wan.md) 섹션을 참고하세요.

---

아직 궁금한 점이 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
