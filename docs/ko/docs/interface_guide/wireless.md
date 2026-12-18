# 무선 {#wireless}

이 페이지의 내용은 펌웨어 v4.9 이상에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택기에서 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.9 이상" markdown="1">

- [펌웨어 v4.8 이하](wireless_v4.8.md)

</div>

---

웹 관리 패널 왼쪽에서 **WIRELESS**로 이동하세요.

무선 페이지에서는 MLO Wi-Fi(일부 모델에서 사용 가능), 기본 네트워크, 게스트 네트워크, IoT 네트워크 등 다양한 Wi-Fi 네트워크를 구성할 수 있습니다. 지원되는 Wi-Fi 대역은 모델에 따라 다릅니다.

## 다중 링크 동작(MLO) {#multi-link-operation-mlo}

??? "지원 모델"
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)

??? "미지원 모델"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

MLO(Multi-Link Operation)는 Wi-Fi 7(802.11be)의 핵심 기능 중 하나입니다. 2.4 GHz, 5 GHz, 6 GHz 등 여러 주파수 대역을 동시에 활용하여 네트워크 성능을 높이고 지연 시간을 크게 줄이며 연결 안정성을 향상하도록 설계되었습니다.

Wi-Fi 7 클라이언트는 MLO Wi-Fi에 연결하는 것을 권장합니다. 다중 대역 연결을 통해 네트워크 처리량과 안정성이 크게 향상됩니다.

**Add**를 클릭하여 MLO Wi-Fi 네트워크를 설정한 다음 **Apply**를 클릭하세요. 사용 가능한 Wi-Fi 대역은 모델에 따라 다릅니다.

![MLO Wi-Fi 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/mlo1.png){class="glboxshadow"}

![MLO Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/mlo2.png){class="glboxshadow"}

- Wi-Fi Band: 무선 대역을 두 개 이상 선택하세요.
- Wi-Fi Security: 6 GHz 대역을 선택하면 WPA3-SAE만 사용할 수 있으며, 이 옵션을 권장합니다. 대부분의 MLO 지원 장치에서 가장 원활하게 작동합니다.
- Enable Randomized BSSID: 6 GHz 대역을 선택하면 MLO Wi-Fi의 6 GHz BSSID가 기본 Wi-Fi와 동기화됩니다.

활성화하면 페이지가 아래와 같이 표시됩니다.

![활성화된 MLO Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/mlo3.png){class="glboxshadow"}

## 기본 네트워크 {#main-network}

기본 네트워크는 주로 사용하는 Wi-Fi 네트워크로, 서로 다른 무선 대역에서 동시에 신호를 송출할 수 있으며 모든 대역이 기본적으로 활성화되어 있습니다. 각 대역별로 Wi-Fi SSID, 보안 모드, 비밀번호, BSSID 무작위화, 송신 전력, 대역폭, 채널 등을 별도로 설정할 수 있습니다.

![기본 네트워크](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/main.png){class="glboxshadow"}

각 대역의 Wi-Fi 설정을 확인하거나 변경하려면 오른쪽의 톱니바퀴 아이콘을 클릭하세요.

**참고**: 사용 가능한 Wi-Fi 대역은 모델에 따라 다릅니다.

- 6 GHz

    ![기본 네트워크 6 GHz 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/main_6g.png){class="glboxshadow"}

- 5 GHz

    ![기본 네트워크 5 GHz 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/main_5g.png){class="glboxshadow"}

- 2.4 GHz

    ![기본 네트워크 2.4 GHz 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/main_2.4g.png){class="glboxshadow"}

## 게스트 네트워크 {#guest-network}

게스트 네트워크는 방문자 전용 Wi-Fi 네트워크이며, 모든 대역이 기본적으로 비활성화되어 있습니다. 각 대역을 활성화하고 Wi-Fi SSID, 보안 모드, 비밀번호 등 기본 네트워크 설정을 구성하거나 BSSID 무작위화를 활성화할 수 있습니다.

**Add**를 클릭하여 게스트 Wi-Fi 네트워크를 설정한 다음 **Apply**를 클릭하세요.

**참고**: 사용 가능한 Wi-Fi 대역은 모델에 따라 다릅니다.

![게스트 Wi-Fi 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/guest1.png){class="glboxshadow"}

![게스트 Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/guest2.png){class="glboxshadow"}

활성화하면 페이지가 아래와 같이 표시됩니다.

![활성화된 게스트 Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/guest3.png){class="glboxshadow"}

## IoT 네트워크 {#iot-network}

IoT 네트워크는 스마트 장치 전용 Wi-Fi 네트워크이며, 모든 대역이 기본적으로 비활성화되어 있습니다. 각 대역을 활성화하고 Wi-Fi SSID, 보안 모드, 비밀번호 등 기본 네트워크 설정을 구성하거나 BSSID 무작위화를 활성화할 수 있습니다.

**Add**를 클릭하여 IoT Wi-Fi 네트워크를 설정한 다음 **Apply**를 클릭하세요.

**참고**: IoT 네트워크에는 6 GHz 대역이 포함되지 않으며, 사용 가능한 Wi-Fi 대역은 모델에 따라 다릅니다.

![IoT Wi-Fi 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/iot1.png){class="glboxshadow"}

![IoT Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/iot2.png){class="glboxshadow"}

활성화하면 페이지가 아래와 같이 표시됩니다.

![활성화된 IoT Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireless_v4.9/iot3.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하세요.
