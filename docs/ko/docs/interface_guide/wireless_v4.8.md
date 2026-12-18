# 무선 {#wireless}

이 페이지의 내용은 펌웨어 v4.8 이하에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택기에서 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.8 이하" markdown="1">

- [펌웨어 v4.9 이상](wireless.md)

</div>

---

웹 관리 패널 왼쪽에서 **WIRELESS**로 이동하세요.

무선 페이지에서는 2.4 GHz, 5 GHz, 6 GHz, MLO Wi-Fi 등 개별 Wi-Fi 네트워크를 구성할 수 있습니다(사용 가능 여부는 모델에 따라 다름). 각 대역을 기본 Wi-Fi 또는 게스트 Wi-Fi 네트워크로 설정하여 유연하게 무선 네트워크를 관리할 수 있습니다.

**참고**: GL-MT300N-V2 (Mango), GL-X300B (Collie), GL-XE300 (Puli) 등 일부 모델은 5 GHz Wi-Fi를 지원하지 않습니다. GL-MT5000 (Brume 3), GL-MT2500/GL-MT2500A (Brume 2) 등 일부 모델에는 Wi-Fi 기능이 없습니다.

## MLO Wi-Fi {#mlo-wi-fi}

| 지원 모델                      |           |
| :----------------------------- | :-------: |
| Flint 4 (GL-BE14000)           | √         |
| Slate 7 Pro (GL-BE10000)       | √         |
| Beryl 7 (GL-MT3600BE)          | √         |
| Flint 3e (GL-BE6500)           | √         |
| Flint 3 (GL-BE9300)            | √         |
| Slate 7 (GL-BE3600)            | √         |

MLO(Multi-Link Operation)는 Wi-Fi 7(802.11be)의 핵심 기능 중 하나입니다. 2.4 GHz, 5 GHz, 6 GHz 등 여러 주파수 대역을 동시에 활용하여 네트워크 성능을 높이고 지연 시간을 크게 줄이며 연결 안정성을 향상하도록 설계되었습니다.

아래 탭을 클릭하여 MLO 기본 Wi-Fi와 MLO 게스트 Wi-Fi 설정을 확인하세요.

=== "MLO Wi-Fi"

    MLO 기본 Wi-Fi에서는 Wi-Fi 활성화/비활성화, 무선 대역 선택(두 개 이상), BSSID 무작위화 활성화/비활성화, Wi-Fi 이름(SSID), Wi-Fi 보안, Wi-Fi 비밀번호, SSID 표시 여부 등 여러 설정을 구성할 수 있습니다.

    ![MLO 기본 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/main_wifi_mlo.png){class="glboxshadow"}

    - MLO Wi-Fi 무선 대역에 6 GHz가 포함된 경우, 6 GHz Wi-Fi BSSID가 변경되면 MLO Wi-Fi BSSID도 동기화됩니다.

    - MLO Wi-Fi의 기본 Wi-Fi 보안은 WPA3-SAE이며, MLO를 지원하는 대부분의 장치에 적합합니다.

=== "MLO 게스트 Wi-Fi"

    MLO 게스트 Wi-Fi에서는 Wi-Fi 활성화/비활성화, 무선 대역 선택(두 개 이상), Wi-Fi 이름(SSID), Wi-Fi 보안, 비밀번호, SSID 표시 여부 등 간소화된 설정을 구성할 수 있습니다.

    ![MLO 게스트 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/guest_wifi_mlo.png){class="glboxshadow"}

## 6 GHz Wi-Fi {#6-ghz-wi-fi}

| 지원 모델                      |           |
| :----------------------------- | :-------: |
| Flint 4 (GL-BE14000)           | √         |
| Slate 7 Pro (GL-BE10000)       | √         |
| Mudi 7 (GL-E5800)              | √         |
| Flint 3 (GL-BE9300)            | √         |

6 GHz Wi-Fi는 2.4 GHz 및 5 GHz 대역보다 혼잡이 적어 더 빠르고 안정적인 무선 연결을 제공합니다.

아래 탭을 클릭하여 6 GHz 기본 Wi-Fi와 6 GHz 게스트 Wi-Fi 설정을 확인하세요.

=== "6 GHz Wi-Fi"

    6 GHz 기본 Wi-Fi에서는 Wi-Fi 활성화/비활성화, 송신 전력, BSSID 무작위화 활성화/비활성화, Wi-Fi 이름(SSID), Wi-Fi 보안, Wi-Fi 비밀번호, SSID 표시 여부, Wi-Fi 모드, 대역폭, 채널 등 여러 설정을 구성할 수 있습니다.

    ![6 GHz 기본 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/main_wifi_6g.png){class="glboxshadow"}

    - Enable PSC: PSC(Preferred Scanning Channel)를 활성화하면 6 GHz 장치의 연결을 보장하기 위해 연결성이 더 높은 채널만 유지됩니다.

=== "6 GHz 게스트 Wi-Fi"

    6 GHz 게스트 Wi-Fi에서는 Wi-Fi 활성화/비활성화, Wi-Fi 이름(SSID), Wi-Fi 보안, 비밀번호, SSID 표시 여부 등 간소화된 설정을 구성할 수 있습니다.

    ![6 GHz 게스트 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/guest_wifi_6g.png){class="glboxshadow"}

## 5 GHz Wi-Fi {#5-ghz-wi-fi}

아래 탭을 클릭하여 5 GHz 기본 Wi-Fi와 5 GHz 게스트 Wi-Fi 설정을 확인하세요.

=== "5 GHz Wi-Fi"

    5 GHz 기본 Wi-Fi에서는 Wi-Fi 활성화/비활성화, 송신 전력, BSSID 무작위화 활성화/비활성화, Wi-Fi 이름(SSID), Wi-Fi 보안, Wi-Fi 비밀번호, SSID 표시 여부, Wi-Fi 모드, 대역폭, 채널 등 여러 설정을 구성할 수 있습니다.

    ![5 GHz 기본 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/main_wifi_5g.jpg){class="glboxshadow"}

=== "5 GHz 게스트 Wi-Fi"

    5 GHz 게스트 Wi-Fi에서는 Wi-Fi 활성화/비활성화, Wi-Fi 이름(SSID), Wi-Fi 보안, 비밀번호, SSID 표시 여부 등 간소화된 설정을 구성할 수 있습니다.

    ![5 GHz 게스트 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/guest_wifi_5g.png){class="glboxshadow"}

## 2.4 GHz Wi-Fi {#24-ghz-wi-fi}

아래 탭을 클릭하여 2.4 GHz 기본 Wi-Fi와 2.4 GHz 게스트 Wi-Fi 설정을 확인하세요.

=== "2.4 GHz Wi-Fi"

    2.4 GHz 기본 Wi-Fi에서는 Wi-Fi 활성화/비활성화, 송신 전력, BSSID 무작위화 활성화/비활성화, Wi-Fi 이름(SSID), Wi-Fi 보안, Wi-Fi 비밀번호, SSID 표시 여부, Wi-Fi 모드, 대역폭, 채널 등 여러 설정을 구성할 수 있습니다.

    ![2.4 GHz 기본 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/main_wifi_2.4g.png){class="glboxshadow"}

=== "2.4 GHz 게스트 Wi-Fi"

    2.4 GHz 게스트 Wi-Fi에서는 Wi-Fi 활성화/비활성화, Wi-Fi 이름(SSID), Wi-Fi 보안, 비밀번호, SSID 표시 여부 등 간소화된 설정을 구성할 수 있습니다.

    ![2.4 GHz 게스트 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/guest_wifi_2.4g.png){class="glboxshadow"}

## 일반 Wi-Fi 설정 {#general-wi-fi-settings}

* Wi-Fi SSID 옆의 QR 코드 아이콘 위에 커서를 올리면 해당 Wi-Fi의 QR 코드가 표시됩니다. 휴대폰이나 태블릿으로 스캔하여 해당 Wi-Fi 네트워크에 빠르게 연결할 수 있습니다.

    ![Wi-Fi QR 코드](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/wifi_ssid_qr_code.png){class="glboxshadow"}

* **Randomized BSSID**: 기본적으로 활성화되어 있으며, 고정 BSSID를 통한 라우터 추적을 방지합니다. 자세한 내용은 [BSSID 무작위화](#randomized-bssid)를 참고하세요.

* 라우터가 [리피터](internet_repeater.md)로 동작하는 경우, **Bandwidth**와 **Channel**은 중계하는 네트워크의 설정을 따르므로 변경할 수 없습니다.

* **Channel**을 **Auto**로 설정하면 라우터의 Wi-Fi는 DFS 채널로 자동 전환되지 않습니다.

* 비 DFS 채널에서 DFS 채널로 전환하면 다음과 같은 주의 메시지가 표시됩니다.

    ![DFS 채널 전환 주의 메시지](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/switch_to_dfs_caution.png){class="glboxshadow"}

* **Bandwidth**를 **160 MHz**로 설정하면(일부 모델에서만 사용 가능), 채널 설정에서 비 DFS 채널이나 Auto를 선택하더라도 Wi-Fi는 항상 DFS 채널을 사용합니다.

## BSSID 무작위화 {#randomized-bssid}

BSSID 무작위화는 펌웨어 v4.6부터 제공되는 개인정보 보호 기능으로, 기본적으로 활성화되어 있습니다. 고정 Wi-Fi BSSID(라우터 무선 인터페이스의 MAC 주소)를 통해 라우터의 위치를 파악하고 추적하는 것을 방지합니다.

**고정 BSSID가 개인정보 보호에 위험한 이유**

모바일 운영 체제(예: Android 및 iOS)는 크라우드소싱 방식의 Wi-Fi 위치 확인을 통해 위치 서비스를 제공합니다.

1. 클라이언트 장치(휴대폰, 노트북)는 감지할 수 있는 BSSID와 GPS로 얻은 자신의 위치를 운영 체제/장치 공급업체의 서버에 주기적으로 업로드합니다.

2. 공급업체는 이 데이터를 모아 전 세계 BSSID와 위치를 연결하는 데이터베이스를 구축합니다.

3. Wi-Fi가 활성화된 모든 장치는 GPS가 없더라도 이 데이터베이스를 조회하여 주변 BSSID로 자신의 위치를 추정할 수 있습니다.

![BSSID 무작위화](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless/randomized-bssid-new.jpg){class="glboxshadow"}

따라서 고정 BSSID를 사용하는 라우터는 고정된 위치 비콘처럼 작동합니다. 원격으로 지리적 위치를 파악할 수 있으며, 여행 중 휴대하는 경우처럼 이동 경로가 시간에 따라 추적될 수 있습니다. 공격자도 이러한 데이터베이스를 조회하여 라우터의 위치를 파악하거나 BSSID의 공급업체 정보(OUI)를 통해 라우터를 식별할 수 있습니다.

**BSSID 무작위화의 보호 방식**

이 기능을 활성화하면 라우터는 무작위 BSSID를 생성하고 부팅할 때마다 갱신합니다. BSSID가 계속 변경되므로 공급업체 데이터베이스에서 고정된 위치와 연결될 수 없게 되어, 추적에 사용되는 BSSID와 위치 간의 연결을 끊습니다.

| 상태 | 동작 |
| ----------------- | ---------------------- |
| 활성화됨(기본값) | 부팅할 때마다 새로운 무작위 BSSID가 생성되고 갱신됩니다 |
| 비활성화됨 | 라우터가 실제 공장 출하 시 MAC 주소를 BSSID로 사용합니다 |

**참고**:

1. BSSID는 라우터가 재부팅될 때만 변경되며, 동작 중에는 동일하게 유지됩니다.
2. 게스트 Wi-Fi의 BSSID는 동일한 주파수 대역의 기본 Wi-Fi BSSID와 일치하도록 유지됩니다.
3. MLO Wi-Fi 무선 대역에 6 GHz가 포함된 경우, MLO Wi-Fi BSSID는 6 GHz Wi-Fi BSSID와 동기화됩니다.
4. BSSID 무작위화는 라우터의 BSSID를 통한 추적을 차단하지만, 클라이언트 장치가 자신의 위치를 보고하는 것은 막지 않습니다. 또한 완전한 개인정보 보호 솔루션은 아닙니다. SSID, 채널, 신호 특성은 여전히 관찰할 수 있습니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하세요.
