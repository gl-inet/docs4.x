# U-Boot로 라우터 복구하기 {#using-uboot-to-unbrick-your-router}

DIY 작업을 하거나 잘못된 펌웨어를 설치하여 라우터가 작동하지 않게 되면 라우터에 접속하지 못할 수 있습니다. 이 경우 U-Boot 복구 모드를 사용하여 펌웨어를 다시 설치할 수 있습니다.

**참고:** U-Boot 작업을 수행하면 라우터 설정과 설치된 플러그인이 삭제됩니다.

---

## 준비 사항 {#preparation}

다음 항목을 준비하세요.

- 이더넷 포트가 있는 컴퓨터 또는 노트북. 컴퓨터에 이더넷 포트가 없다면 USB 이더넷 어댑터도 필요합니다.
- 이더넷 케이블
- 핀 또는 종이 클립 (선택 사항). 라우터의 Reset 버튼이 안쪽으로 들어간 작은 구멍 형태인 경우 버튼을 누르는 데 필요할 수 있습니다.

**참고**: GL-E5800 (Mudi 7)은 현재 U-Boot를 통한 펌웨어 설치를 지원하지 않습니다.

## 복구 단계 {#unbrick-steps}

다음 동영상 튜토리얼을 참고하거나 아래 절차에 따라 U-Boot 웹 UI에 접속하여 펌웨어를 다시 설치하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/pz0DidfIXRk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<small>U-Boot로 펌웨어를 다시 설치하는 단계는 대체로 동일하며, 이 동영상에서는 Mudi/Mudi V2를 예로 사용합니다. 다른 모델은 아래 절차를 따르세요.</small>

1. [라우터 펌웨어 다운로드 센터](https://dl.gl-inet.com/){target="_blank"}에서 U-Boot 펌웨어를 컴퓨터에 다운로드하세요.

    일부 모델에는 두 가지 펌웨어가 제공됩니다. U-Boot와 호환되는 펌웨어를 다운로드하세요.

2. 라우터의 전원을 분리하세요. 컴퓨터를 라우터의 **이더넷 LAN 포트**에 연결하고 다른 모든 포트에는 아무것도 연결하지 마세요.

    !!! note

        일부 모델에서는 특정 LAN 포트를 WAN으로 전환할 수 있습니다. 이 LAN 포트는 펌웨어 설치에 사용하지 마세요. 예를 들어 GL-MT6000 (Flint 2)에서는 LAN 1을 사용하지 마세요. 대신 LAN 2, LAN 3 또는 LAN 4를 사용하세요.

3. Reset 버튼을 확실히 누른 상태에서 **라우터의 전원을 켜세요**. **아래에 나열된 해당 모델의 신호가 나타나면 Reset 버튼에서 손을 떼세요.** 라우터에 터치스크린이 있는 경우 화면에 안내가 표시될 때만 버튼에서 손을 떼세요.

    !!! note "모델별 버튼 해제 신호"

        동일한 라우터 모델이라도 생산 시기에 따라 LED 색상이나 깜박임 순서가 다를 수 있습니다. 이는 U-Boot 복구 과정에 영향을 주지 않습니다. LED의 깜박임 상태가 바뀌는지 확인하세요.

        - **GL-MT6000 (Fortify)**: 파란색 LED가 6번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-MG1300 (Mango 2)**: 파란색 LED가 7번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-BE14000 (Flint 4), GL-BE10000 (Slate 7 Pro), GL-BE3600 (Slate 7)**: Reset 버튼을 약 5초 동안 누르고 있으면 터치스크린에 5초 카운트다운이 표시됩니다. 다음 안내가 화면에 표시될 때까지 Reset 버튼을 계속 누르세요. 예를 들어 컴퓨터의 IP 주소를 192.168.1.2로 수동 설정하고 브라우저에서 http://192.168.1.1 주소에 접속하라는 안내가 표시됩니다. 자세한 안내는 4단계를 확인하세요.

        - **GL-MT3600BE (Beryl 7)**: 파란색 LED가 7번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-MT5000 (Brume 3)**: 전원 LED가 파란색으로 7번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-BE6500 (Flint 3e)**: 파란색 LED가 6번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-BE9300 (Flint 3)**: 파란색 LED가 6번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-X2000 (Spitz Plus)**: 인터넷 LED가 5번 깜박인 다음 Wi-Fi LED가 켜진 상태를 유지합니다.

        - **GL-B3000 (Marble)**: 파란색 LED가 7번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-MT6000 (Flint 2)**: 파란색 LED가 6번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-MT3000 (Beryl AX)**: 파란색 LED가 6번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-MT2500/GL-MT2500A (Brume 2)**: 전원 LED가 파란색으로 5번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-X3000 (Spitz AX)**: 인터넷 LED가 5번 깜박인 다음 Wi-Fi LED가 켜진 상태를 유지합니다.

        - **GL-XE3000 (Puli AX)**: 인터넷 LED가 5번 깜박인 다음 Wi-Fi LED가 켜진 상태를 유지합니다.

        - **GL-XE300 (Puli)**: LAN LED가 5번 깜박인 다음 Wi-Fi LED가 켜진 상태를 유지합니다.

        - **GL-E750 (Mudi)**: 화면에 먼저 "Booting", 이어서 "Reset Counting 1 to 4", 마지막으로 "Please Open Web 192.168.1.1"이 표시됩니다.

        - **GL-X750 (Spitz)**: 인터넷 LED가 5번 깜박인 다음 Wi-Fi LED가 켜진 상태를 유지합니다.

        - **GL-AX1800 (Flint)**: 파란색 LED가 5번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-AXT1800 (Slate AX)**: 파란색 LED가 5번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-SFT1200 (Opal)**: 파란색 LED가 5번 깜박인 다음 흰색으로 켜진 상태를 유지합니다.

        - **GL-MT1300 (Beryl)**: 파란색 LED가 천천히 2번 깜박인 다음 더 빠르게 5번 깜박이고 흰색으로 켜진 상태를 유지합니다.

        - **GL-A1300 (Slate Plus)**: LED가 천천히 5번 깜박인 다음 잠시 켜진 상태를 유지하고, 이후 계속 빠르게 깜박입니다.

        - **GL-MT300N-V2 (Mango)** 및 **GL-AR300M (Shadow)**: LED가 5번 깜박입니다.

        - **GL-X300B (Collie)**: WAN LED가 5번 깜박인 다음 Wi-Fi LED가 켜진 상태를 유지합니다.

        - **GL-AP1300 (Cirrus)**: 전원 LED가 천천히 5번 깜박인 다음 잠시 켜진 상태를 유지하고, 이후 계속 빠르게 깜박입니다.

        - **GL-B1300 (Convexa-B)** 및 **GL-S1300 (Convexa-S, EOL)**: LED가 4번 깜박입니다.

            맨 왼쪽 전원 LED는 계속 켜져 있고, 맨 오른쪽 Wi-Fi LED가 4번 깜박인 다음 가운데 Mesh LED가 켜진 상태를 유지합니다.

            (일부 구형 GL-B1300에서는 맨 왼쪽 전원 LED가 계속 켜져 있고, 가운데 LED와 맨 오른쪽 LED가 동시에 5번 깜박인 다음 켜진 상태를 유지합니다.)

        - **GL-B2200 (Velica)**: 두 LED가 처음에는 파란색으로 켜졌다가 흰색으로 바뀌어 5번 깜박인 다음 파란색으로 켜진 상태를 유지합니다.

        - **GL-SF1200**: 5G LED가 5번 깜박인 다음 켜진 상태를 유지합니다.

        - **GL-S200**: 청록색 LED가 5번 깜박인 다음 잠시 보라색으로 바뀌었다가 청록색으로 켜진 상태를 유지합니다.

        - **GL-AR750 (Creta)** 및 **GL-AR750S-EXT (Slate)**: LED가 5번 깜박입니다.

        - **GL-USB150 (Microuter)**, **microuter-N300**, **GL-AR150 (White)**: LED가 5번 깜박입니다.

        - **GL-MV1000/GL-MV1000W (Brume)**: LED가 반복해서 깜박이는 신호가 없습니다. 전원 LED와 WAN LED가 계속 켜진 상태를 유지합니다.

        - **GL-MiFi**: LED가 6번 깜박입니다.

        - **GL-MT300N** 및 **GL-MT300A**: LED가 3번 깜박입니다.

4. 컴퓨터의 IP 주소를 **192.168.1.2**로 수동 설정하세요. 운영 체제별 단계는 아래 안내를 확인하세요.

    ??? "Windows 7 / Windows 10"

        1. **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**로 이동하세요.

        2. **Local Area Connection**을 마우스 오른쪽 버튼으로 클릭한 다음 **Properties**를 선택하세요.

        3. **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**를 클릭하세요.

        4. **IP address**를 `192.168.1.2`로 수동 설정하세요.

        5. **Subnet mask**를 `255.255.255.0`으로 설정하세요.

            ![IPv4 속성 설정](https://static.gl-inet.com/docs/router/en/4/faq/debrick/set_ip.jpg){class="glboxshadow"}

        6. **OK** 버튼을 클릭하세요.

    ??? "Windows 11"

        1. Settings를 여세요.

        2. **Network & Internet**을 클릭하세요.

        3. **Ethernet** 탭을 클릭하세요.

            ![Windows 11 이더넷 설정](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windwos11_ethernet.png){class="glboxshadow"}

        4. "IP assignment" 섹션에서 **Edit** 버튼을 클릭하세요.

            ![Windows 11 이더넷 IP 할당 편집](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_ip_assignment_edit.png){class="glboxshadow"}

        5. **Manual** 옵션을 선택하세요.

            ![Windows 11 IP 수동 설정 선택](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_edit_ip_settings.png){class="glboxshadow"}

        6. **IPv4 toggle** 스위치를 켜세요.

        7. 고정 **IP address**를 **192.168.1.2**로 설정하세요.

            ![Windows 11 고정 IPv4 주소 입력](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_edit_ip_settings_2.png){class="glboxshadow"}

        8. **Subnet mask**를 **255.255.255.0**으로 지정하세요.

        9. **Save** 버튼을 클릭하세요.

    ??? "macOS"

        **참고**: 다음 단계에서는 macOS Big Sur 11 인터페이스를 예로 사용합니다. 다른 macOS 버전은 [Apple 지원](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}에서 해당 macOS 버전을 선택하여 안내를 확인하세요.

        1. 화면 왼쪽 상단의 **Apple** 아이콘을 클릭하고 **System Preferences**를 선택하세요.

            ![macOS 시스템 환경설정](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_system_preferences.png){class="glboxshadow"}

        2. **Network**를 클릭하세요.

            ![macOS 시스템 환경설정의 네트워크 항목](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_system_preferences_network.png){class="glboxshadow"}

        3. 왼쪽에서 **Ethernet**을 클릭한 다음 **Configure IPv4** 옆의 드롭다운 상자를 클릭하고 **Manually**를 선택하세요. USB 이더넷 어댑터를 사용하는 경우 Ethernet 항목 대신 USB 이더넷 어댑터 이름이 표시될 수 있습니다.

            ![macOS IPv4 수동 설정 선택](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_ip_manually_1.png){class="glboxshadow"}

        4. **IPv4 Address**에 `192.168.1.2`, **Subnet Mask**에 `255.255.255.0`, **Router**에 `192.168.1.1`을 입력한 다음 오른쪽 하단의 Apply 버튼을 클릭하세요.

            ![macOS 수동 IP 주소 입력](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        다음 단계에서는 Ubuntu 24.04 LTS Desktop을 예로 사용합니다.

        1. **Settings** -> **Network**를 연 다음 **Wired** 연결 옆의 톱니바퀴 아이콘을 클릭하세요.

            ![Linux 유선 네트워크 설정 열기](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. **IPv4** 탭을 선택하고 **IPv4 Method**를 **Manual**로 설정하세요. **Addresses**에서 **Address**를 `192.168.1.2`, **Netmask**를 `255.255.255.0`으로 설정하세요.

            ![Linux IPv4 주소 수동 설정](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. **Apply**를 클릭한 다음 유선 연결을 껐다가 다시 켜서 변경 사항을 적용하세요.

5. 웹 브라우저에서 **http://192.168.1.1**에 접속하세요. 이 주소는 U-Boot 웹 UI입니다.

    ![U-Boot 웹 UI](https://static.gl-inet.com/docs/router/en/4/faq/debrick/uboot_ui.png){class="glboxshadow"}

    !!! Note

        - U-Boot 웹 UI에 접속할 수 없으면 실행 중인 VPN 또는 프록시 소프트웨어가 있는지 확인하세요. Tailscale과 ZeroTier를 포함하여 모든 VPN 및 프록시 소프트웨어를 비활성화하세요.

        - 생산 시기에 따라 U-Boot 버전이 다르므로 위의 U-Boot 웹 UI가 실제 표시되는 화면과 정확히 같지 않을 수 있습니다. 일부 예외적인 경우에는 U-Boot 버전 업그레이드를 권장합니다. [이 튜토리얼](upgrade_uboot_version.md)을 참고하세요.

6. **Choose file**을 클릭하고 펌웨어 파일을 선택하세요. 그런 다음 **Update firmware**를 클릭하세요.

7. 약 3분 동안 기다리세요. **펌웨어 업데이트 중에는 장치의 전원을 끄지 마세요.** 펌웨어 설치가 완료되면 라우터가 자동으로 재시작됩니다.

    ![펌웨어 업데이트 진행 화면](https://static.gl-inet.com/docs/router/en/4/faq/debrick/updating.png){class="glboxshadow"}

    라우터가 재시작되면 [LED 표시등 상태](led.md) 안내를 참고하여 해당 모델의 표시등을 확인하세요.

8. 4단계에서 변경한 IP 설정을 원래대로 되돌리고, 이더넷 케이블로 컴퓨터를 라우터의 LAN 포트에 연결하거나 Wi-Fi로 연결하세요. 그러면 **192.168.8.1**을 통해 라우터의 웹 관리 패널에 다시 접속할 수 있습니다.

    **참고:** 라우터에 접속하려면 시크릿/InPrivate 창을 열거나 브라우저 캐시와 쿠키를 삭제해야 할 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
