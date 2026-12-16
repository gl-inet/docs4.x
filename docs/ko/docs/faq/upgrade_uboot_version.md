# U-Boot 버전 업그레이드 {#upgrade-u-boot-version}

## 경고 {#warning}

**U-Boot 업그레이드는 매우 위험하며 일반적으로 권장하지 않습니다. 업그레이드에 실패하면 장치를 영구적으로 사용할 수 없게 되며, 복구할 방법이 없습니다. 반드시 필요한 경우나 GL.iNet 지원팀의 지시가 있는 경우에만 진행하세요**.

**업그레이드 중에는 절대로 전원을 끄지 마세요. 전원을 끄면 업그레이드가 실패하고 장치를 사용할 수 없게 될 수 있습니다**.

## 준비 사항 {#preparation}

- 이더넷 포트가 있는 컴퓨터. 이더넷 포트가 없다면 USB 이더넷 어댑터를 추가로 준비하세요.
- 이더넷 케이블.
- GL.iNet 지원 담당자의 안내에 따라 U-Boot 파일을 다운로드하세요. 올바른 U-Boot 파일을 사용하는지 확인하세요. U-Boot 파일을 다운로드하는 방법을 모르면 support@gl-inet.com으로 이메일을 보내 문의하세요.

## 업그레이드 단계 {#upgrade-steps}

아래 절차에 따라 U-Boot 업그레이드 페이지에 접속하세요.

1. 라우터의 전원을 분리하세요. 컴퓨터를 라우터의 **이더넷 LAN 포트**에 연결하세요. **다른 모든 포트에는 반드시 아무것도 연결하지 않아야 합니다**.

    !!! note

        일부 모델에서는 특정 LAN 포트와 WAN 포트의 역할을 서로 바꿀 수 있습니다. 이 LAN 포트는 사용하지 마세요. 예를 들어 GL-MT6000 (Flint 2)에서는 LAN 1을 사용하지 마세요. 대신 LAN 2, LAN 3 또는 LAN 4를 사용하세요.

2. Reset 버튼을 확실히 누른 상태에서 라우터의 전원을 켜세요. 라우터에 전원 버튼이 없으면 전원을 연결할 때 자동으로 켜집니다.

    LED가 일정한 패턴으로 여러 번 깜박입니다. 깜박임 패턴이 바뀌면 버튼에서 손을 떼세요.

3. 컴퓨터의 IP 주소를 **192.168.1.2**로 수동 설정하세요. 운영 체제별 단계는 아래 안내를 확인하세요.

    ??? "Windows 7 / Windows 10"

        1. **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**로 이동하세요.

        2. **Local Area Connection**을 마우스 오른쪽 버튼으로 클릭한 다음 **Properties**를 선택하세요.

        3. **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**를 클릭하세요.

        4. **IP address**를 `192.168.1.2`로 수동 설정하세요.

        5. **Subnet mask**를 `255.255.255.0`으로 설정하세요.

            ![IPv4 속성 설정](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/set_ip.jpg){class="glboxshadow"}

        6. **OK** 버튼을 클릭하세요.

    ??? "Windows 11"

        1. Settings를 여세요.

        2. **Network & Internet**을 클릭하세요.

        3. **Ethernet** 탭을 클릭하세요.

            ![Windows 11 이더넷 설정](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/windwos11_ethernet.png){class="glboxshadow"}

        4. "IP assignment" 섹션에서 **Edit** 버튼을 클릭하세요.

            ![Windows 11 이더넷 IP 할당 편집](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/windows11_ethernet_ip_assignment_edit.png){class="glboxshadow"}

        5. **Manual** 옵션을 선택하세요.

            ![Windows 11 IP 수동 설정 선택](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/windows11_ethernet_edit_ip_settings.png){class="glboxshadow"}

        6. **IPv4 toggle** 스위치를 켜세요.

        7. 고정 **IP address**를 **192.168.1.2**로 설정하세요.

            ![Windows 11 고정 IPv4 주소 입력](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/windows11_ethernet_edit_ip_settings_2.png){class="glboxshadow"}

        8. **Subnet mask**를 **255.255.255.0**으로 지정하세요.

        9. **Save** 버튼을 클릭하세요.

    ??? "macOS"

        **참고**: 다음 단계에서는 macOS Big Sur 11 인터페이스를 예로 사용합니다. 다른 macOS 버전은 [Apple 지원](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}에서 해당 macOS 버전을 선택하여 안내를 확인하세요.

        1. 화면 왼쪽 상단의 **Apple** 아이콘을 클릭하고 **System Preferences**를 선택하세요.

            ![macOS 시스템 환경설정](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/macos_system_preferences.png){class="glboxshadow"}

        2. **Network**를 클릭하세요.

            ![macOS 시스템 환경설정의 네트워크 항목](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/macos_system_preferences_network.png){class="glboxshadow"}

        3. 왼쪽에서 **Ethernet**을 클릭한 다음 **Configure IPv4** 옆의 드롭다운 상자를 클릭하고 **Manually**를 선택하세요. USB 이더넷 어댑터를 사용하는 경우 Ethernet 항목 대신 USB 이더넷 어댑터 이름이 표시될 수 있습니다.

            ![macOS IPv4 수동 설정 선택](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/macos_ip_manually_1.png){class="glboxshadow"}

        4. **IPv4 Address**에 `192.168.1.2`, **Subnet Mask**에 `255.255.255.0`, **Router**에 `192.168.1.1`을 입력한 다음 오른쪽 하단의 Apply 버튼을 클릭하세요.

            ![macOS 수동 IP 주소 입력](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/macos_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        다음 단계에서는 Ubuntu 24.04 LTS Desktop을 예로 사용합니다.

        1. **Settings** -> **Network**를 연 다음 **Wired** 연결 옆의 톱니바퀴 아이콘을 클릭하세요.

            ![Linux 유선 네트워크 설정 열기](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/linux_ip_manually_1.png){class="glboxshadow"}

        2. **IPv4** 탭을 선택하고 **IPv4 Method**를 **Manual**로 설정하세요. **Addresses**에서 **Address**를 `192.168.1.2`, **Netmask**를 `255.255.255.0`으로 설정하세요.

            ![Linux IPv4 주소 수동 설정](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/linux_ip_manually_2.png){class="glboxshadow"}

        3. **Apply**를 클릭한 다음 유선 연결을 껐다가 다시 켜서 변경 사항을 적용하세요.

4. **Google Chrome 또는 Microsoft Edge를 사용하여 `http://192.168.1.1/uboot.html`에 접속하세요**. 캐시된 추천 주소로 인해 잘못된 주소로 이동하지 않도록 전체 URL을 입력하세요.

    **Mozilla Firefox를 사용하면 라우터를 사용할 수 없게 될 수 있으므로 절대로 사용하지 마세요.**

    ![GL-AR750S U-Boot 업데이트 페이지](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_uboot_version/u-boot_update.png){class="glboxshadow" width="700"}

5. **Choose file** 버튼을 클릭하고 다운로드한 U-Boot 파일을 선택하세요.

6. **Update U-Boot** 버튼을 클릭하세요. 업그레이드 중에는 절대로 전원을 끄지 마세요. 업데이트에는 몇 분이 걸립니다.

7. 업데이트가 완료되면 라우터가 재부팅됩니다. 이때 3단계에서 변경한 IP 설정을 원래대로 되돌리고 **192.168.8.1**을 통해 웹 관리 패널에 접속해 보세요. 웹 관리 패널에 정상적으로 접속할 수 있으면 라우터가 재부팅된 것입니다.

    **참고:** 라우터에 접속하려면 시크릿 모드를 사용하거나 브라우저 캐시와 쿠키를 삭제해야 할 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
