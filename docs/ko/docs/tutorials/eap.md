# GL.iNet 라우터를 EAP 네트워크에 연결하기 {#connect-glinet-routers-to-an-eap-network}

일부 GL.iNet 라우터는 리피터로 EAP(Extensible Authentication Protocol) Wi-Fi 네트워크에 연결할 수 있습니다.

EAP는 **WPA2‑Enterprise / WPA3‑Enterprise** 네트워크에서 **802.1X 인증**과 함께 널리 사용되는 인증 프레임워크입니다. 대표적인 예로 **eduroam**이 있습니다. eduroam은 802.1X와 EAP를 기반으로 하는 교육 및 연구 기관용 글로벌 Wi‑Fi 로밍 서비스입니다.

이 프레임워크에는 EAP-PEAP, EAP-TLS, EAP-TTLS, EAP-FAST 등 여러 EAP 인증 방식이 있습니다. 모든 라우터 인터페이스와 모델에서 모든 EAP 방식을 지원하는 것은 아닙니다.

이 가이드에서는 GL.iNet 웹 관리 패널과 LuCI를 통해 GL.iNet 라우터를 EAP Wi-Fi 네트워크에 연결하는 두 가지 방법을 소개합니다. 두 방법에서 제공하는 EAP 인증 방식은 서로 다릅니다. 웹 관리 패널은 **EAP-PEAP**만 제공하며, LuCI는 **EAP-TLS**, **EAP-TTLS**, **EAP-PEAP**, **EAP-FAST**를 제공합니다.

일부 GL.iNet 라우터는 이 두 가지 방법 중 하나로만 EAP 리피터 기능을 지원합니다. 아래 지원 모델을 확인하세요.

### 지원 모델 {#supported-models}

??? "지원 모델"
    - <u>GL-MG1300 (Mango 2)</u><sup>1</sup>
    - GL-E5800 (Mudi 7)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - <u>GL-MT6000 (Flint 2)</u><sup>2</sup>
    - <u>GL-MT3000 (Beryl AX)</u><sup>2</sup>
    - <u>GL-AX1800 (Flint)</u><sup>1</sup>
    - <u>GL-AXT1800 (Slate AX)</u><sup>1</sup>
    - <u>GL-SFT1200 (Opal)</u><sup>3</sup>
    - GL-A1300 (Slate Plus)
    - GL-XE300 (Puli)
    - <u>GL-E750/GL-E750V2 (Mudi)</u><sup>1</sup>
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-AR750 (Creta)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-X300B (Collie)

    ---

    **참고**:

    1. GL-MG1300 (Mango 2), GL-AX1800 (Flint), GL-AXT1800 (Slate AX), GL-E750/GL-E750V2 (Mudi)는 GL.iNet 웹 관리 패널을 통해 리피터로 EAP-PEAP 네트워크에 연결할 수 있으며, LuCI를 통해 EAP-TLS/EAP-TTLS/EAP-PEAP/EAP-FAST 네트워크에 연결할 수 있습니다.

    2. GL-MT6000 (Flint 2)와 GL-MT3000 (Beryl AX)는 기본 펌웨어에서 EAP 네트워크 리피터 기능을 지원하지 않습니다. 하지만 GL.iNet은 이 모델용으로 EAP를 지원하는 OpenWrt 펌웨어를 제공합니다. 이 펌웨어를 설치한 후 라우터를 리피터 모드로 설정하여 GL.iNet 웹 관리 패널을 통해 EAP-PEAP 네트워크에 연결하거나, LuCI를 통해 EAP-TLS/EAP-TTLS/EAP-PEAP/EAP-FAST 네트워크에 연결할 수 있습니다.

        필요한 경우 [다운로드 센터](https://dl.gl-inet.com/){target="_blank"}에서 모델을 검색하고 OpenWrt 탭을 선택하여 다운로드하세요.

    3. GL-SFT1200 (Opal)은 펌웨어 v4.8부터 GL.iNet 웹 관리 패널(EAP-PEAP)과 LuCI(EAP-TLS/EAP-TTLS/EAP-PEAP/EAP-FAST) 모두에서 EAP 네트워크 리피터 기능을 지원합니다.

    4. 위에 나열된 나머지 모델은 GL.iNet 웹 관리 패널을 통해서만 EAP-PEAP 네트워크 리피터 기능을 사용할 수 있습니다. 다른 EAP 방식(EAP-TLS, EAP-TTLS, EAP-FAST 등)은 지원하지 않습니다.

??? "미지원 모델"
    - GL-MT6000 (Fortify)
    - GL-MT5000 (Brume 3)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT1300 (Beryl)
    - GL-MT300N-V2 (Mango)

## 웹 관리 패널을 통해 연결하기 {#connect-via-web-admin-panel}

GL.iNet 웹 관리 패널을 통해 라우터를 리피터로 EAP-PEAP 네트워크에 연결할 수 있습니다.

1. 웹 관리 패널에 로그인하고 **INTERNET** -> **Repeater** 섹션으로 이동한 다음 **Connect**를 클릭하세요.

    ![리피터 연결](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/repeater_connect.png){class="glboxshadow"}

    사용 가능한 네트워크를 검색합니다. 연결할 EAP SSID를 찾아 선택하세요.

    ![사용 가능한 네트워크 검색](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/scan_available_wifi.png){class="glboxshadow"}

    또는 오른쪽 위의 **Join Other Network**를 클릭하여 EAP 네트워크에 수동으로 연결하세요.

    ![다른 네트워크에 연결](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/join_other_network.png){class="glboxshadow"}

2. **SSID**를 입력하세요.

    ![SSID 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/ssid.png){class="glboxshadow"}

3. **Security**를 WPA/WPA2/WPA3 Enterprise로 선택하세요.

    ![보안 방식 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/select_security.jpg){class="glboxshadow"}

4. **Username**과 **Password**를 입력한 다음 **Apply**를 클릭하여 연결하세요.

    ![사용자 이름 및 비밀번호 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/username_and_password.jpg){class="glboxshadow"}

## LuCI를 통해 연결하기 {#connect-via-luci}

LuCI를 통해 라우터를 리피터로 EAP-TLS, EAP-TTLS, EAP-PEAP 또는 EAP-FAST 네트워크에 연결할 수 있습니다.

다음 단계는 참고용입니다. 기기의 실제 LuCI 페이지를 기준으로 진행하세요.

1. 웹 관리 패널에 로그인하고 **SYSTEM** -> **Advanced Settings**로 이동하세요. LuCI를 설치하고 **Go to LuCI**를 클릭하세요.

    ![LuCI로 이동](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/gotoluci.png){class="glboxshadow"}

2. 동일한 관리자 비밀번호로 LuCI 인터페이스에 로그인하고 Network -> Wireless로 이동하세요.

    ![무선 네트워크 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/luci_network_wireless.png){class="glboxshadow"}

3. 2.4G 섹션 또는 5G 섹션에서 **Scan**을 클릭하세요.

    ![무선 네트워크 검색](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/luci_wireless_scan.png){class="glboxshadow"}

4. 원하는 네트워크에 연결하세요.

    ![네트워크 연결](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/luci_join_network.png){class="glboxshadow"}

## 문제 해결 {#troubleshooting}

대상 EAP 네트워크에서 EAP 유형(예: PEAP, TTLS), 도메인 접미사 일치, ID, 익명 ID 등의 추가 매개변수를 요구하는 경우 웹 관리 패널을 통한 EAP 연결이 실패할 수 있습니다.

![연결 실패](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/connection_failed.png){class="glboxshadow"}

고급 설정이 필요한 EAP 네트워크에 GL.iNet 라우터를 연결하려면 아래 단계에 따라 LuCI 인터페이스에서 설정하세요.

1. 구성 정보를 확보하세요.

    대상 EAP 네트워크의 구성 매개변수를 미리 확보하세요. 예를 들면 다음과 같습니다.

    - EAP 유형(예: PEAP, TTLS, TLS)
    - 인증 도메인 접미사(예: @company.com)
    - ID(일반적으로 전체 사용자 이름)
    - 익명 ID(선택 사항)
    - 내부 인증 유형(예: MSCHAPv2, PAP)
    - CA 인증서(필요한 경우 .crt 형식 파일 준비)

    다음은 참고용 Xfinity Mobile Wi-Fi 설정 예입니다.

    ![Xfinity Wi-Fi 구성 정보](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/xfinity_mobile_config.png){class="glboxshadow gl-50-desktop"}

2. LuCI에 로그인하세요.

    라우터의 웹 관리 패널에 로그인하세요. 이전에 WebGUI를 통해 대상 EAP 네트워크에 연결하려다 실패했다면 로그인 후 해당 연결 시도를 중단하세요.

    ![연결 시도 중단](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/abort_connection.png){class="glboxshadow"}

    그런 다음 **SYSTEM** -> **Advanced Settings** -> **Go to LuCI**로 이동하세요. 동일한 관리자 비밀번호로 LuCI에 로그인하세요.

    ![LuCI 로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/luci_login.jpg){class="glboxshadow gl-70-desktop"}

3. LuCI에서 리피터를 구성하세요.

    LuCI 인터페이스에서 Network -> Wireless로 이동하세요.

    ![LuCI의 Network 메뉴에서 Wireless 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/wireless.png){class="glboxshadow"}

    5G 또는 2.4G 섹션에서 **Scan** 버튼을 클릭하여 사용 가능한 Wi-Fi 네트워크를 검색하세요.

    ![무선 네트워크 검색](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/wireless_scan.png){class="glboxshadow"}

    검색 결과에서 대상 EAP 네트워크를 찾아 **Join Network**를 클릭하세요.

    ![검색 결과](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/scan_results.png){class="glboxshadow"}

    "Joining Network" 페이지에서 **WPA passphrase**를 입력하고 **Submit** 버튼을 클릭하세요.

    ![네트워크 연결 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/joining_network.png){class="glboxshadow"}

    Wireless Client 구성 화면으로 이동합니다.

4. **Interface Configuration** -> **Wireless Security**를 찾으세요.

    ![무선 보안 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/wireless_security.jpg){class="glboxshadow"}

    아래와 같이 대상 EAP 네트워크에 맞는 구성 매개변수를 선택하거나 입력하세요. **아직 Save를 클릭하지 마세요**.

    ![무선 보안 설정 예](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/wireless_security_example.png){class="glboxshadow"}

5. **Advanced Settings** 탭으로 전환하고 **wlan0**과 같은 인터페이스 이름을 지정하세요. 그런 다음 오른쪽 아래의 **Save**를 클릭하세요.

    ![고급 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/advanced_settings.png){class="glboxshadow"}

6. 변경 사항이 적용 대기 중으로 표시된 Wireless 페이지로 돌아옵니다. 오른쪽 아래의 **Save & Apply** 버튼을 클릭하세요.

    ![저장 및 적용](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/save_apply.png){class="glboxshadow"}

    라우터가 대상 EAP 네트워크에 성공적으로 연결됩니다.

7. 연결을 확인하세요.

    ??? "WebGUI에서 연결 확인"

        라우터가 대상 EAP 네트워크에 성공적으로 연결되면 아래와 같이 WebGUI의 리피터 아이콘이 켜집니다.

        ![연결된 상태](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/connected_status.png){class="glboxshadow"}

        **참고**: LuCI의 구성은 WebGUI의 구성과 동기화되지 않으므로 리피터 인터페이스의 세부 정보(예: 연결된 IP, 게이트웨이 등)는 WebGUI에 표시되지 않습니다.

        이미지에서 볼 수 있듯이 아래쪽 리피터 섹션은 비어 있습니다. 하지만 위쪽 리피터 아이콘이 켜져 있으므로 라우터는 이미 리피터로 대상 EAP 네트워크에 연결된 상태입니다.

    ??? "SSH로 연결 확인"

        1. [SSH](../tutorials/ssh_log_in_to_the_router.md){target="_blank"}로 라우터에 로그인하세요.

        2. **ifconfig**를 입력하고 Enter를 누르세요.

            ![ifconfig 명령 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/ifconfig.png){class="glboxshadow"}

            **wlan0** 인터페이스 상태를 확인할 수 있습니다.

            ![ifconfig 인터페이스 상태](https://static.gl-inet.com/docs/router/en/4/tutorials/eap/ifconfig_2.png){class="glboxshadow"}

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
