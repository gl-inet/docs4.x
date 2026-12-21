# GL.iNet 라우터를 캡티브 포털이 있는 공용 핫스팟에 연결하기 {#connect-a-glinet-router-to-public-hotspots-with-a-captive-portal}

## 캡티브 포털이란? {#what-is-a-captive-portal}

캡티브 포털은 공용 핫스팟에서 인터넷 접속을 허용하기 전에 사용자가 열어 보고 필요한 작업을 수행하도록 요구하는 웹 페이지입니다.

## 공용 핫스팟에 라우터를 사용하는 이유 {#why-use-a-router-for-public-hotspots}

* 공용 Wi-Fi는 안전하지 않습니다

    공용 Wi-Fi의 위험은 아무리 강조해도 지나치지 않습니다. GL.iNet 라우터를 공용 Wi-Fi에 연결하면 라우터의 관리 패널에서 직접 VPN 계정에 로그인할 수 있습니다. 라우터가 모든 로컬 트래픽을 VPN으로 라우팅하도록 설정되어 있으면 연결된 장치의 트래픽이 VPN을 통해 암호화되므로 각 장치에서 VPN을 설정할 필요가 없습니다.

* 리피터로 사용하여 여러 장치 연결

    일부 공용 Wi-Fi 네트워크(예: 호텔 Wi-Fi)는 접속 가능한 장치를 두 대 등으로 제한하기도 합니다. 여러 명이 함께 여행할 때는 불편할 수 있습니다. 대신 여행용 라우터를 호텔 Wi-Fi에 연결하고 리피터로 사용하면 노트북, 스마트폰, 태블릿 등 모든 장치에 Wi-Fi 신호를 제공할 수 있습니다. 호텔 Wi-Fi는 여행용 라우터를 하나의 장치로 인식하지만, 여행용 라우터에는 최대 클라이언트 수 한도 내에서 여러 장치를 연결할 수 있습니다.

## 라우터를 캡티브 포털이 있는 공용 핫스팟에 연결하는 방법 {#how-to-connect-router-to-public-hotspots-with-captive-portal}

다음 동영상을 보거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/CM4_soLf9fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

1. 스마트폰이나 컴퓨터를 라우터에 연결하세요.

    라우터의 전원을 켜세요. 스마트폰이나 컴퓨터에서 라우터의 SSID를 검색하고 Wi-Fi 비밀번호를 입력하세요. 기본 SSID와 비밀번호는 라우터 밑면에 인쇄되어 있습니다.

2. 라우터의 웹 관리 패널에 로그인하세요.

    스마트폰이나 컴퓨터에서 웹 브라우저를 열고 주소 표시줄에 라우터의 IP 주소(기본 IP: `192.168.8.1`)를 입력하세요. 라우터의 웹 관리 패널에 접속할 수 있습니다.
    
    처음 로그인하는 경우 언어를 선택하고 라우터 웹 관리 패널의 로그인 비밀번호를 만드세요.

3. 라우터를 공용 핫스팟에 연결하세요. [리피터](../interface_guide/internet_repeater.md) 튜토리얼을 참조하세요.

## 문제 해결 {#troubleshooting}

캡티브 포털에 접속하지 못하면 라우터가 인터넷에 접속하지 못할 수 있습니다. 다음 방법으로 문제를 해결해 보세요.

### 방법 1: Public Hotspot Login Mode 및 Camouflage 활성화 {#method-1-enable-public-hotspot-login-mode-camouflage}

**참고**: 이 두 기능은 펌웨어 v4.6 이상에서만 사용할 수 있습니다.

라우터를 공용 핫스팟에 연결할 때 **Join Network** 페이지에서 다음 기능을 활성화하면 연결 성공률을 높이는 데 도움이 될 수 있습니다.

![핫스팟 로그인 모드 및 위장 기능](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/hotspot_login_mode_camouflage.png){class="glboxshadow"}

- Auto-Enable Login Mode for Public Hotspots

    이 옵션을 활성화하면 라우터가 핫스팟에 연결되었지만 인터넷에는 연결되지 않은 경우 자동으로 Login Mode for Public Hotspots로 전환됩니다. 이 모드에서는 일부 서비스가 일시 중지되고 DNS 모드가 자동 모드로 전환되므로 네트워크 활동이 핫스팟 제공업체(예: 호텔이나 쇼핑몰)에 노출될 수 있습니다.

- Enable Camouflage

    활성화하면 라우터가 관리 패널에 접속하는 데 사용하는 클라이언트 장치의 MAC 주소를 모방하여 해당 장치로 위장합니다.

---

### 방법 2: 라우터 설정 변경 {#method-2-change-router-settings}

1. 웹 관리 패널에 로그인하고 NETWORK -> DNS로 이동하세요. **DNS Rebinding Attack Protection**이 비활성화되어 있고 **Mode**가 **Automatic**으로 설정되어 있는지 확인하세요.

    ![DNS 리바인딩 공격 보호](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/dns_rebinding_attack_protection.png){class="glboxshadow" width="600"}

2. 웹 관리 패널에서 VPN -> VPN Dashboard로 이동하세요. 모든 VPN 연결이 비활성화되어 있는지 확인하세요.

    **펌웨어 v4.7 이하**에서는 페이지가 아래와 같이 표시됩니다.
    
    ![VPN 클라이언트 비활성화 v4.7](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/vpn_client_is_disable.png){class="glboxshadow" width="600"}
    
    **펌웨어 v4.8 이상**에서는 페이지가 아래와 같이 표시됩니다.

    ![VPN 클라이언트 비활성화 v4.8](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/vpn_disabled_4.8.png){class="glboxshadow" width="600"}

3. 웹 관리 패널에서 APPLICATIONS -> AdGuard Home으로 이동하세요. AdGuard Home이 비활성화되어 있는지 확인하세요.

    ![AdGuard Home 중지됨](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/adguardhome_init.png){class="glboxshadow"}

4. 웹 브라우저를 열고 캡티브 포털 웹 페이지 주소를 다시 입력하거나 페이지를 새로 고치세요. 1분 정도 기다린 후 캡티브 포털 인증 페이지로 자동 리디렉션되는지 확인하세요.

    스마트폰을 사용 중이며 웹 브라우저가 캡티브 포털로 리디렉션되지 않는 경우, 스마트폰의 Wi-Fi를 껐다가 다시 켠 다음 라우터의 Wi-Fi에 다시 연결하세요. Wi-Fi 비밀번호를 입력하면 캡티브 포털이 바로 나타나야 합니다.

    ![연결됨](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/connected.png){class="glboxshadow"}

---

### 방법 3: MAC 복제 {#method-3mac-clone}

일부 호텔은 MAC 주소를 인식하여 고객별로 호텔 Wi-Fi에 연결할 수 있는 장치 수를 제한하며, 장치가 처음 연결될 때 MAC 주소를 기록합니다. 이 경우 휴대폰이 호텔 Wi-Fi에 연결할 때 사용하는 MAC 주소를 라우터에 복제하면 라우터가 해당 MAC 주소로 호텔 Wi-Fi에 접속할 수 있습니다.

1. 휴대폰을 호텔 Wi-Fi에 연결하세요. 휴대폰이 호텔 Wi-Fi에 연결할 때 사용하는 MAC 주소를 확인하세요.

    iPhone (iOS 16.1.2)의 예는 다음과 같습니다. Settings -> Wi-Fi로 이동한 후 호텔 Wi-Fi를 선택하면 Wi-Fi Address를 확인할 수 있습니다. 이 주소를 적어 두세요.

    ![iPhone Wi-Fi 비공개 주소](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/iphone_wifi_private_address.png){class="glboxshadow" width="350"}

    일부 구형 모델에서는 Wi-Fi 설정에 MAC 주소가 표시되지 않을 수 있습니다. 이 경우 장치는 공용 Wi-Fi에 연결할 때 실제 MAC 주소를 사용할 수 있으며, 이 주소는 휴대폰의 Settings > About(또는 "About Phone")에서 확인할 수 있습니다.

2. 휴대폰이나 컴퓨터를 라우터에 연결하세요. 라우터의 웹 관리 패널에 로그인한 다음 이 MAC 주소를 복제하거나 수동으로 입력하세요.

    **펌웨어 v4.5 이하**에서는 왼쪽의 NETWORK -> MAC Address를 선택하세요.

    Manual Mode를 선택하고 1단계에서 확인한 MAC 주소를 입력한 다음 Apply를 클릭하세요.

    ![MAC 수동 설정](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/mac_address_manual.png){class="glboxshadow"}

    **펌웨어 v4.6 이상**에서는 왼쪽의 INTERNET을 선택하고 Repeater 섹션에서 Modify를 클릭하세요.

    ![리피터 수정](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/repeater_modify.png){class="glboxshadow gl-90-desktop"}

    팝업 창에서 MAC Mode를 Clone으로 변경하고 MAC 주소를 수동으로 입력한 다음 Apply를 클릭하세요.

    ![리피터 MAC 복제](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/repeater_clone_mac.png){class="glboxshadow gl-90-desktop"}

3. 변경 사항을 적용하려면 라우터를 재부팅해야 할 수 있습니다.

---

### 방법 4: 호텔 직원에게 도움 요청 {#method-4seek-help-from-hotel-staff}

일부 호텔은 네트워크에 매우 엄격한 인증 정책을 적용합니다. 위 방법으로도 해결되지 않으면 호텔 직원에게 라우터의 MAC 주소(임의 주소가 아닌 공장 출하 시 기본 MAC 주소 사용)를 호텔 네트워크의 허용 목록에 직접 추가해 달라고 요청하세요.

---

아직 궁금한 점이 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
