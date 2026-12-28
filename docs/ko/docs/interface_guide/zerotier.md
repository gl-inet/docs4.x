# ZeroTier {#zerotier}

ZeroTier는 인터넷을 통해 장치 간 안전하고 암호화된 통신을 가능하게 하는 소프트웨어 기반 가상 사설망(VPN)입니다. 물리적 위치나 네트워크 토폴로지와 관계없이 장치가 같은 로컬 네트워크에 있는 것처럼 통신할 수 있는 비공개 가상 네트워크를 생성합니다. ZeroTier는 설정과 사용이 간편하도록 설계되었으며, 종단 간 암호화, 네트워크 세분화, 네트워크 브리징 기능을 제공합니다.

GL.iNet 라우터의 ZeroTier 기능은 펌웨어 v4.2부터 제공되며, 라우터를 ZeroTier 가상 네트워크에 연결할 수 있습니다. 연결하면 WAN 및 LAN 리소스를 포함하여 라우터에 원격으로 액세스할 수 있습니다.

**참고**:

1. 다음 기능 또는 서비스와 ZeroTier를 동시에 사용하면 라우팅 충돌이 발생할 수 있으므로 권장하지 않습니다: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, Tailscale, AstroWarp, GoodPAS.

2. 이 기능은 현재 베타 버전이므로 일부 버그가 있을 수 있습니다.

3. 펌웨어 v4.2 이상을 실행하더라도 메모리 부족으로 ZeroTier를 지원하지 않는 모델이 있습니다.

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
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "지원되지 않는 모델"
    - GL-MG1300 (Mango 2)
    - GL-X2000 (Spitz Plus)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## ZeroTier 네트워크 설정 {#set-up-zerotier-network}

ZeroTier Central은 New Central과 Legacy Central의 두 가지 버전으로 제공됩니다.

- **New Central**: 사용성이 개선되고 새로운 기능이 추가된 최신 버전의 ZeroTier Central입니다. 최신 도구와 최상의 사용 환경을 제공하므로 신규 사용자에게 권장됩니다.

- **Legacy Central**: 2025년 11월 이전에 생성된 계정용입니다. Legacy Central은 기존 사용자가 네트워크를 관리할 수 있도록 계속 지원됩니다.

두 버전은 동시에 사용할 수 있지만 현재 직접 마이그레이션할 수 있는 방법은 없습니다.

계속하려면 적절한 버전을 선택하세요.

### New Central {#new-central}

다음은 GL-MT3600BE를 사용하는 예시입니다.

1. [ZeroTier 공식 웹사이트](https://www.zerotier.com/){target="_blank"}를 방문하여 계정으로 로그인하세요.

    ![ZeroTier 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/zerotier_login.jpg){class="glboxshadow"}

2. 조직을 생성하세요.

    ![조직 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/create_org.png){class="glboxshadow"}

3. 요금제를 선택하세요. 여기서는 장치 10대, 네트워크 관리자 1명, 네트워크 1개가 포함된 Personal 요금제를 예시로 선택합니다. 네트워크를 더 생성하거나, 장치를 더 추가하거나, 사용자 지정 경로 및 DNS를 추가해야 하는 경우 Essential 또는 Scale 요금제를 선택하세요.

    ![요금제 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/select_plan.png){class="glboxshadow"}

4. 이제 ZeroTier 네트워크가 생성되었습니다. 나중에 다른 장치를 연결할 때 필요하므로 오른쪽 위에 있는 16자리 영숫자 조합인 **Network ID**를 기록해 두세요.

    ![네트워크 ID](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/zt_network_id.png){class="glboxshadow"}

5. GL.iNet 라우터에서 ZeroTier를 활성화하세요.

    라우터의 웹 관리 패널에 로그인한 다음 **APPLICATIONS** -> **ZeroTier**로 이동하세요.

    ZeroTier를 활성화하고 같은 페이지에 Network ID를 입력한 다음 **Apply**를 클릭하세요.

    ![ZeroTier 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/enable_zerotier.png){class="glboxshadow"}

    잠시 후 인터페이스에 승인이 필요하다는 메시지가 표시됩니다. **ZeroTier Central** 하이퍼링크를 클릭하여 ZeroTier Central로 이동하세요.

    ![승인 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/authorize1.png){class="glboxshadow"}

6. ZeroTier Central에서 장치를 승인하세요.

    ZeroTier Central에서 Pending 상태인 장치를 찾아 승인하세요.

    ![승인 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/authorize2.png){class="glboxshadow"}

    승인되면 다음과 같이 표시됩니다.

    ![승인 완료 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/authorized1.png){class="glboxshadow"}

7. [이 가이드](https://docs.zerotier.com/platforms/){target="_blank"}에 따라 컴퓨터나 스마트폰과 같은 다른 장치를 같은 ZeroTier 네트워크에 추가하세요.

    다음은 Windows 10 Pro 노트북을 사용하는 예시입니다.

    1. [여기](https://www.zerotier.com/download/){target="_blank"}에서 노트북에 ZeroTier를 설치하세요.

    2. ZeroTier를 실행하세요. 바탕 화면 오른쪽 아래의 시스템 트레이에 ZeroTier 아이콘이 표시됩니다.

    3. 아이콘을 마우스 오른쪽 버튼으로 클릭하고 **Join New Network**를 선택한 다음, 팝업 창에 4단계에서 확인한 **Network ID**를 입력하세요.

        ![노트북 네트워크 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/laptop_join_network.png){class="glboxshadow"}

        그런 다음 ZeroTier Central로 이동하여 Pending 상태인 장치를 찾아 승인하세요.

        ![승인 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/authorize3.png){class="glboxshadow"}

    4. 승인되면 다음과 같이 표시됩니다. 장치 구성원의 **Device ID**, **Name**, **Status**, **Managed IP**, **Public IP** 등의 세부 정보를 확인할 수 있습니다.

        ![승인 완료 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/authorized2.png){class="glboxshadow"}

        **팁**: 오른쪽의 점 3개 아이콘을 클릭하여 장치 이름, Managed IP(s), 고급 설정 등 장치 구성원 설정을 편집할 수 있습니다.

8. 라우터의 **Managed IP**를 클릭하여 복사하세요. 그런 다음 같은 ZeroTier 네트워크에 연결된 노트북에서 이 Managed IP를 사용하여 라우터에 액세스할 수 있습니다.

    ![ZeroTier 가상 IP](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/zerotier_virtual_ip.png){class="glboxshadow"}

9. 연결을 테스트하세요.

    같은 ZeroTier 네트워크에 연결된 노트북에서 웹 브라우저를 열고 이전 단계에서 확인한 라우터의 Managed IP를 입력하세요.

    라우터의 웹 관리 패널에 액세스할 수 있으면 ZeroTier 연결이 성공한 것입니다.

    ![웹 관리 패널](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/connectivity_test1.png){class="glboxshadow"}

    노트북에서 라우터의 Managed IP로 `ping`을 실행하여 연결을 테스트할 수도 있습니다. 성공적인 응답을 받으면 ZeroTier 연결이 성공적으로 설정된 것입니다.

    ![ping 테스트](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/new_central/connectivity_test2.png){class="glboxshadow"}

### Legacy Central {#legacy-central}

다음은 GL-MT2500을 사용하는 예시입니다.

1. 첫 번째 ZeroTier 네트워크를 생성하세요.

    ZeroTier 공식 [시작하기 가이드](https://docs.zerotier.com/getting-started/getting-started/){target="_blank"}를 참조하여 ZeroTier 계정과 네트워크를 생성하세요. 나중에 다른 장치를 연결할 때 필요하므로 16자리 영숫자 조합인 Network ID를 기록해 두세요.

    ![ZeroTier 네트워크 ID](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_network_id.png){class="glboxshadow"}

2. GL.iNet 라우터에서 ZeroTier를 활성화하세요.

    라우터의 웹 관리 패널에 로그인한 다음 **APPLICATIONS** -> **ZeroTier**로 이동하세요.

    ZeroTier를 활성화하고 같은 페이지에 Network ID를 입력한 다음 **Apply**를 클릭하세요.

    ![ZeroTier 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_enable.png){class="glboxshadow"}

    잠시 후 인터페이스에 승인이 필요하다는 메시지가 표시됩니다.

    **ZeroTier Central** 하이퍼링크를 클릭하여 ZeroTier Central로 이동하세요.

    ![ZeroTier Central](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_central.png){class="glboxshadow"}

3. ZeroTier Central에서 장치를 승인하세요.

    ZeroTier Central에서 **Members** 섹션으로 이동하세요. 새 장치를 찾아 **Auth** 확인란을 클릭하여 승인하세요. 원하는 경우 장치 이름을 사용자 지정하세요.

    ![ZeroTier 구성원, 승인](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_members_auth.png){class="glboxshadow"}

    잠시 후 ZeroTier가 장치에 **Managed IP**를 할당합니다. 테스트 단계에서 사용할 IP 주소이므로 기록해 두세요.

    ![ZeroTier Managed IP](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/managed_ip.png){class="glboxshadow"}

4. [이 가이드](https://docs.zerotier.com/platforms/){target="_blank"}에 따라 컴퓨터나 스마트폰과 같은 다른 장치를 같은 ZeroTier 네트워크에 추가하세요.

5. 연결을 테스트하세요.

    같은 ZeroTier 네트워크에 연결된 다른 장치에서 웹 브라우저를 열고 이전 단계에서 확인한 라우터의 ZeroTier Managed IP를 입력하세요.

    라우터의 웹 관리 패널에 액세스할 수 있습니다.

    ![웹 관리 패널](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/web_admin_panel.png)

    `ping` 명령을 사용하여 연결을 테스트할 수도 있습니다. ZeroTier [빠른 시작 가이드](https://docs.zerotier.com/quickstart/#6-test-your-connection){target="_blank"}를 참조하세요.

## WAN 원격 액세스 허용 {#allow-remote-access-wan}

이 옵션을 활성화하면 장치의 WAN 측 리소스에 ZeroTier 가상 네트워크를 통해 액세스할 수 있습니다.

예를 들어 아래 토폴로지와 같이 이 기능을 활성화하면 `leo-phone`에서 IP 주소(`192.168.29.1`)를 사용하여 `GL-AXT1800`에 액세스할 수 있습니다. 이는 GL-AXT1800이 `GL-MT2500`의 상위 장치이고, GL-MT2500이 leo-phone과 같은 ZeroTier 네트워크에 연결되어 있기 때문입니다.

![WAN 원격 액세스 토폴로지](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_access_wan_topology.png){class="glboxshadow"}

**참고**: 이 기능을 사용하려면 ZeroTier 네트워크에 라우팅 규칙을 추가해야 합니다. Legacy Central에서는 사용자 지정 경로 하나를 무료로 추가할 수 있지만, New Central에서는 Essential 요금제 이상에서만 사용자 지정 경로를 구성할 수 있습니다. 자세한 내용은 [여기](https://www.zerotier.com/pricing/)를 클릭하세요.

다음 단계에서는 Legacy Central을 예시로 사용합니다.

1. 라우터의 웹 관리 패널에 로그인한 다음 **APPLICATIONS** -> **ZeroTier**로 이동하세요.

    **Allow Remote Access WAN**을 활성화하고 **Apply**를 클릭하세요.

    ![WAN 원격 액세스 허용 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/enable_allow_remote_access_wan_1.png){class="glboxshadow"}

    라우팅 규칙을 구성하라는 메시지가 표시됩니다. 경로 세부 정보(Destination 및 Via)가 다음 단계에서 필요하므로 이 웹 페이지를 열어 두거나 기록해 두세요.

    ![WAN 원격 액세스 허용 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/enable_allow_remote_access_wan_2.png){class="glboxshadow"}

2. **ZeroTier Central**로 이동하여 **Advanced** 섹션을 찾으세요.

    이전 단계에서 확인한 경로 세부 정보(Destination 및 Via)를 입력한 다음 **Submit**을 클릭하세요.

    ![경로 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/add_routes_1.png){class="glboxshadow"}

    경로가 추가되면 **Managed Routes** 섹션이 아래와 같이 표시됩니다.

    ![경로 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/add_routes_2.png){class="glboxshadow"}

3. 이제 다른 장치에서 IP 주소(`192.168.29.1`)를 사용하여 `GL-AXT1800`에 액세스할 수 있습니다. 실제로 `192.168.29.0/24` 서브넷 내의 모든 장치에 액세스할 수 있습니다.

    ![AXT1800 액세스](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_access_axt1800.jpg){class="glboxshadow gl-50-desktop"}

## LAN 원격 액세스 허용 {#allow-remote-access-lan}

이 옵션을 활성화하면 장치의 LAN 측 리소스에 ZeroTier 가상 네트워크를 통해 액세스할 수 있습니다.

예를 들어 아래 토폴로지와 같이 이 기능을 활성화하면 `leo-phone`에서 IP 주소(`192.168.8.110`)를 사용하여 `Ubuntu`에 SSH로 로그인할 수 있습니다. 이는 `Ubuntu`가 `GL-MT2500`의 하위 장치이고, GL-MT2500이 leo-phone과 같은 ZeroTier 네트워크에 연결되어 있기 때문입니다.

![LAN 원격 액세스 토폴로지](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_access_lan_topology.png){class="glboxshadow"}

**참고**: 이 기능을 사용하려면 ZeroTier 네트워크에 라우팅 규칙을 추가해야 합니다. Legacy Central에서는 사용자 지정 경로 하나를 무료로 추가할 수 있지만, New Central에서는 Essential 요금제 이상에서만 사용자 지정 경로를 구성할 수 있습니다. 자세한 내용은 [여기](https://www.zerotier.com/pricing/)를 클릭하세요.

다음 단계에서는 Legacy Central을 예시로 사용합니다.

1. 라우터의 웹 관리 패널에 로그인한 다음 **APPLICATIONS** -> **ZeroTier**로 이동하세요.

    **Allow Remote Access LAN**을 활성화하고 **Apply**를 클릭하세요.

    ![LAN 원격 액세스 허용 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/enable_allow_remote_access_lan_1.png){class="glboxshadow"}

    라우팅 규칙을 구성하라는 메시지가 표시됩니다. 경로 세부 정보(Destination 및 Via)가 다음 단계에서 필요하므로 이 웹 페이지를 열어 두거나 기록해 두세요.

    ![LAN 원격 액세스 허용 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/enable_allow_remote_access_lan_2.png){class="glboxshadow"}

2. **ZeroTier Central**로 이동하여 **Advanced** 섹션을 찾으세요.

    이전 단계에서 확인한 경로 세부 정보(Destination 및 Via)를 입력한 다음 **Submit**을 클릭하세요.

    ![경로 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/add_routes_3.png){class="glboxshadow"}

    경로가 추가되면 **Managed Routes** 섹션이 아래와 같이 표시됩니다.

    ![경로 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/add_routes_4.png){class="glboxshadow"}

3. 이제 다른 장치에서 IP 주소(`192.168.8.110`)를 사용하여 `Ubuntu`에 ping을 보내거나 SSH로 로그인할 수 있습니다. 실제로 `192.168.8.0/24` 서브넷 내의 모든 장치에 액세스할 수 있습니다.

    ![Ubuntu 액세스](https://static.gl-inet.com/docs/router/en/4/interface_guide/zerotier/zerotier_access_ubuntu.jpg){class="glboxshadow gl-80-desktop"}

---

질문이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
