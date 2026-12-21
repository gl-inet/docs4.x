# 리피터로 기존 Wi-Fi를 통해 인터넷에 연결하기 {#connect-to-the-internet-via-an-existing-wi-fi-by-repeater}

<iframe width="560" height="315" src="https://www.youtube.com/embed/7mZtz8u8--E" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

리피터를 사용하면 호텔이나 카페의 무료 Wi-Fi처럼 기존의 다른 무선 네트워크에 라우터를 연결할 수 있습니다.

기본적으로 WISP(Wireless Internet Service Provider) 모드로 동작합니다. 이 모드에서 라우터는 자체 서브넷을 생성하고 방화벽 역할을 하여 공용 네트워크로부터 사용자를 보호합니다.

## 기본 단계 {#basic-steps}

라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Repeater** 섹션으로 이동한 다음 **Connect**를 클릭하세요.

![리피터 섹션](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_section.png){class="glboxshadow"}

사용 가능한 네트워크 목록에서 연결하려는 Wi-Fi 네트워크를 선택하세요.

![연결할 Wi-Fi 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/join_wifi_1.png){class="glboxshadow"}

!!! note
    
    1. 이 페이지에는 라우터에서 지원하는 Wi-Fi 채널이 표시됩니다. 연결하려는 Wi-Fi 네트워크가 이 채널 중 하나를 사용하는지 확인하세요. 그렇지 않으면 사용 가능한 네트워크 목록에 표시되지 않을 수 있습니다.

    2. iPhone 개인용 핫스팟을 검색할 때는 Wi-Fi 비콘이 계속 전송되도록 iPhone 화면을 잠금 해제 상태로 유지하세요. 그렇지 않으면 라우터가 해당 핫스팟을 감지하지 못할 수 있습니다.

올바른 Wi-Fi 비밀번호를 입력하고 **Apply**를 클릭하세요.

![Wi-Fi 비밀번호 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/join_wifi_2.png){class="glboxshadow"}

연결하려는 Wi-Fi SSID가 Available Network 목록에 없으면 오른쪽 위의 **Join Other Network**를 클릭하고 Wi-Fi SSID와 기타 필요한 정보를 직접 입력하세요. 자세한 단계는 [여기](#join-other-network)를 참고하세요.

![다른 네트워크 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/join_other_network_1.png){class="glboxshadow"}

호텔, 공항, 쇼핑몰 등에서 제공하는 공용 핫스팟에 연결하려면 [공용 핫스팟 연결](#for-public-hotspot)을 참고하세요.

기타 설정은 [고급 설정](#advanced-settings)을 참고하세요.

비밀번호가 올바르면 잠시 후 연결됩니다.

![리피터 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_connected.png){class="glboxshadow"}

## 공용 핫스팟 연결 {#for-public-hotspot}

캡티브 포털이 있는 공용 핫스팟에 라우터를 연결할 때 다음 기능을 활성화하면 연결 성공률을 높이는 데 도움이 될 수 있습니다.

![공용 핫스팟용 리피터 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_settings_for_public_hotspot.png){class="glboxshadow"}

- **Auto-Enable Login Mode for Public Hotspots**

    이 기능은 v4.6부터 제공됩니다.

    이 옵션을 활성화하면 라우터가 핫스팟에는 연결되었지만 인터넷에 연결되지 않은 경우 공용 핫스팟 로그인 모드로 자동 전환됩니다. **이 모드에서는 일부 서비스가 일시 중단되고 DNS 모드가 자동 모드로 전환되므로**, 네트워크 활동이 핫스팟 제공업체(예: 호텔이나 쇼핑몰)에 노출될 수 있습니다.

    이 옵션을 활성화하지 않더라도, 라우터가 핫스팟에서 캡티브 포털을 감지하고 로그인에 성공하지 못하면 이 모드로 전환하라는 메시지가 표시됩니다.

    ![공용 핫스팟 로그인 모드](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/login_mode_for_public_hotspots.png){class="glboxshadow"}

- **Enable Camouflage**

    활성화하면 라우터는 관리 패널에 액세스하는 데 사용한 클라이언트 장치의 MAC 주소를 모방하여 해당 장치로 위장합니다.

- **MAC Mode**

    라우터가 공용 핫스팟에 연결할 때 사용할 MAC 주소를 선택할 수 있습니다.

    - **Factory**: 장치에 공장 출하 시 할당된 원래 MAC 주소를 사용합니다.

    - **Clone**: 클라이언트 장치의 MAC 주소를 복제하여 연결합니다. 원하는 MAC 주소가 목록에 없으면 복제할 주소를 직접 입력하세요.
    
        **참고**: 최근의 많은 장치는 Wi-Fi 네트워크에 연결할 때 무작위 MAC 주소(흔히 비공개 Wi-Fi 주소 또는 임의 하드웨어 주소라고 함)를 사용합니다. 따라서 여기에 표시되는 MAC 주소는 장치의 실제 물리적 MAC 주소와 다를 수 있습니다.
  
    - **Random**: 연결에 사용할 무작위 MAC 주소를 자동으로 생성합니다.

    네트워크 구성을 저장하면 MAC Mode(복제되거나 무작위로 생성된 MAC 주소 포함)는 저장한 특정 SSID에 연결됩니다. 각 SSID에 대해 언제든지 이 설정을 수동으로 변경할 수 있습니다.

- **Auto Update MAC**: 이 옵션을 활성화하면 MAC 주소가 자동으로 갱신될 수 있습니다.

## 고급 설정 {#advanced-settings}

네트워크에 연결할 때 다음 추가 옵션을 사용할 수 있습니다.

![고급 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_advanced_settings.png){class="glboxshadow"}

* **Remember**: 현재 중계 중인 Wi-Fi 네트워크를 저장하려면 활성화하세요.

* **Lock BSSID**: 활성화하면 다른 AP가 동일한 SSID를 사용하더라도 라우터는 선택한 BSSID에 해당하는 특정 액세스 포인트(AP)에만 연결됩니다.

* **Manually Set Static IP**: 활성화하면 라우터의 리피터 연결에 사용할 고정 IPv4 주소, 넷마스크, 게이트웨이, DNS 서버를 자동으로 가져오는 대신 직접 구성할 수 있습니다.

    ![고정 IP 수동 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/manually_set_static_ip.png){class="glboxshadow"}

* **TTL**: TTL(Time To Live)은 패킷이 네트워크에서 유지될 수 있는 최대 시간을 설정하며, 통신사의 요구 사항에 따라 입력합니다. 기본적으로 라우터는 클라이언트 장치에서 수신한 TTL에서 1을 뺀 값으로 전달합니다. TTL은 IPv4에만 적용됩니다.
  
    **참고**: 위장이 필요한 경우 여기에 고정값을 설정할 수 있습니다. 대부분의 모델에서는 자동 감소를 보정하기 위해 원하는 실제 적용 TTL에 1을 더한 값을 입력하세요. Mudi 7 (GL‑E5800)은 입력한 값을 변경하지 않고 적용합니다.

* **HL**: IPv6의 HL(Hop Limit) 필드는 네트워크에서 데이터 패킷의 전송 홉 수를 제한하는 데 사용되며, IPv4의 TTL에 해당합니다.

* **MTU**: 기본값은 1500입니다.

## 리피터 옵션 {#repeater-options}

오른쪽 위의 톱니바퀴 아이콘을 클릭하여 리피터 옵션을 구성하세요.

![리피터 옵션 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_connected.png){class="glboxshadow"}

페이지는 펌웨어 버전에 따라 다를 수 있습니다.

![리피터 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_options.png){class="glboxshadow"}

* **Allow Switching to Other Saved Networks**: 활성화하면 현재 연결된 Wi-Fi 네트워크를 사용할 수 없을 때 라우터가 저장된 다른 네트워크에 자동으로 연결됩니다.

* **Band Selection**: 대역을 수동으로 선택하면 라우터는 해당 주파수 대역의 Wi-Fi 네트워크만 검색하고 연결합니다.

## 저장된 네트워크 관리 {#manage-known-network}

저장된 네트워크를 관리하려면 **Switch Network**를 클릭하세요.

![네트워크 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_connected.png){class="glboxshadow"}

현재 연결된 네트워크가 없으면 Repeater 섹션에서 **Connect**를 클릭할 수도 있습니다.

![리피터 섹션](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/repeater_section.png){class="glboxshadow"}

**Known Networks** 섹션에서 휴지통 아이콘을 클릭하여 저장된 네트워크를 삭제하거나, 톱니바퀴 아이콘을 클릭하여 네트워크를 구성하세요.

![저장된 네트워크 관리](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/manage_known_networks.png){class="glboxshadow"}

## 다른 네트워크 연결 {#join-other-network}

SSID가 Available Networks 목록에 없거나 숨겨져 있는 경우 **Join Other Network**를 클릭할 수 있습니다.

![다른 네트워크 연결 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/join_other_network_1.png){class="glboxshadow"}

SSID를 입력하고 Security를 선택한 다음 비밀번호를 입력하세요(필요한 경우).

![다른 네트워크 연결 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/join_other_network_2.png){class="glboxshadow"}

**Security** 설정에는 모델에 따라 두 가지 또는 세 가지 옵션이 있습니다.

* None: 비밀번호가 필요하지 않습니다.
* WPA/WPA2/WPA3: 일반적으로 사용되며 거의 모든 Wi-Fi 네트워크에서 지원됩니다.
* WPA/WPA2/WPA3 Enterprise: 인증에 EAP(Extensible Authentication Protocol)가 필요합니다. 연결하려면 유효한 사용자 이름과 비밀번호가 필요합니다(주로 기업 또는 캠퍼스 네트워크에서 사용).

    ![EAP를 사용하는 다른 네트워크 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/join_other_network_eap.jpg){class="glboxshadow"}

    EAP 네트워크 중계에 대한 자세한 안내는 [여기](../tutorials/eap.md){target="_blank"}를 클릭하세요.

## 재연결 {#reconnection}

다음과 같은 경우 라우터는 일정 간격으로 Wi-Fi에 자동 재연결을 시도합니다. 필요한 경우 이 기능을 수동으로 비활성화할 수 있습니다. SSID/비밀번호 오류의 경우 Known Networks에서 해당 네트워크를 삭제하여 해결하세요.

1. 리피터 설정 중 잘못된 SSID/비밀번호를 입력한 경우.

2. 최초 연결 후 업스트림 라우터의 범위를 벗어난 경우.

3. 연결 후 업스트림 라우터가 SSID/비밀번호를 변경하거나 액세스를 제한한 경우.

재연결 과정은 대기, 검색, 연결의 세 단계로 구분됩니다.

1. 대기 단계: 문제가 발생하지 않으며, 라우터는 재연결 조건이 충족되기를 기다립니다.

2. 검색 단계: 검색 중인 주파수 대역에서 패킷 손실이 발생할 수 있습니다. 새 장치를 연결하는 데 문제가 발생할 수 있습니다. GL-AXT1800/GL-AX1800 모델에서는 게스트 Wi-Fi가 일시적으로 비활성화됩니다.

3. 연결 단계: 연결을 다시 설정하는 동안 대상 대역의 기본 Wi-Fi가 몇 초 동안 끊길 수 있습니다.

**참고**: 문제는 주로 검색 단계와 연결 단계에서 발생합니다.

## 문제 해결 {#troubleshooting}

라우터가 리피터로 Wi-Fi 네트워크에 연결되어 있지만 인터넷을 사용할 수 없는 경우, 아래와 같이 노란색 메시지가 표시됩니다.

**"The interface is connected, but the Internet can't be accessed."**

![연결되었지만 인터넷에 액세스할 수 없음](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_repeater/interface_connected_no_internet.png){class="glboxshadow"}

이 문제를 해결하려면 다음을 확인하세요.

1. 업스트림 장치(즉, 라우터가 연결된 Wi-Fi 네트워크)에서 인터넷에 액세스할 수 있는지 확인하세요.

2. [Multi-WAN](multi-wan.md) 페이지로 이동하여 리피터 인터페이스 상태를 확인하세요.

## DFS {#dfs}

**DFS**(Dynamic Frequency Selection)는 레이더 신호와의 간섭을 피하기 위해 Wi-Fi 채널을 자동으로 전환하는 메커니즘입니다. 업스트림 5G Wi-Fi에 연결하면 라우터의 Wi-Fi도 업스트림 Wi-Fi에 따라 DFS 채널을 사용하거나 사용하지 않습니다.

* 업스트림 Wi-Fi가 DFS 채널을 사용하고 검색 가능한 경우 라우터의 5G Wi-Fi는 동일한 채널을 사용합니다.

* 업스트림 Wi-Fi를 검색할 수 없거나 연결에 실패하면 라우터의 5G Wi-Fi는 비 DFS 채널로 전환됩니다.

??? "지원 모델"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)

??? "미지원 모델"

    - GL-MT5000 (Brume 3)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-AX1800 (Flint)
    - GL-A1300 (Slate Plus)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-AR750 (Creta)
    - GL-AR300M Series (Shadow)
    - GL-MT300N-V2 (Mango)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-X300B (Collie)
    - GL-S1300 (Convexa-S)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-MV1000/GL-MV1000W (Brume)

---

관련 문서

- [인터넷 페이지](internet.md)
- [각 인터넷 접속 방식의 우선순위를 설정하는 방법](multi-wan.md)
- [여러 인터넷 접속 방식을 동시에 사용할 때 부하 분산을 설정하는 방법](multi-wan.md)
- [LAN 및 Wi-Fi MAC 주소를 확인하는 방법](../faq/how_can_i_know_the_lan_wifi_mac.md)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
