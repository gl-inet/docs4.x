# GL.iNet 라우터에서 물리형 eSIM 카드 사용하기 {#how-to-use-the-esim-physical-card-with-glinet-routers}

이 가이드에서는 GL.iNet 온라인 스토어에서 구매한 물리형 eSIM 카드를 GL.iNet 라우터에서 사용하는 방법을 안내합니다.

![물리형 eSIM 카드](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/simpoyo-esim-physical-card.png){class="glboxshadow"}

## 주요 기능 {#features}

물리형 eSIM 카드의 주요 기능은 다음과 같습니다.

- 4G 및 5G 네트워크를 지원하여 안정적이고 빠르게 연결할 수 있습니다.
- eSIM 프로필을 추가, 삭제 또는 활성화하여 간편하게 관리할 수 있습니다.
- 언제든지 전 세계 대부분의 eSIM 스토어에서 원하는 데이터 패키지를 선택하여 구매할 수 있습니다.
- 전 세계 대부분의 eSIM 스토어에서 제공하는 eSIM 프로필을 사용할 수 있습니다.
- 개인 정보를 제공하지 않고 온라인으로 eSIM 프로필을 구매할 수 있어 개인 정보 유출 위험을 줄일 수 있습니다.
- 미국 및 유럽에서 사용할 수 있는 1GB 무료 데이터와 전 세계에서 사용할 수 있는 100MB 데이터가 포함된 시드 프로필이 제공되며, 활성화한 날부터 1년 동안 유효합니다.
- 일부 GL.iNet 기기와 호환됩니다.

## 지원 모델 {#supported-models}

!!! note "지원 모델"

    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-E750V2 (Mudi V2)
    - ※ GL-E750 (Mudi)
    - ※ GL-XE300 (Puli)
    - ※ GL-X750 (Spitz)
    - ※ GL-X300B (Collie)

    **참고**:

    1. **※ 표시가 있는 모델**은 사용 중인 모듈에 따라 물리형 eSIM 카드 지원 여부가 달라집니다.

        - **EC25-AF**, **EC25-E** 또는 **EG25-G** 모듈을 사용하는 경우, 물리형 eSIM 카드를 사용하기 전에 eSIM 지원 펌웨어를 설치하세요. 자세한 안내는 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 통해 확인하세요.

        - **EP06-E** 모듈을 사용하는 경우, 먼저 [이 링크](https://forum.gl-inet.com/t/upgrade-ep06-e-firmware-to-support-esim/48907){target="_blank"}를 참고하여 모듈 펌웨어를 업그레이드한 다음 eSIM 지원 펌웨어를 설치하세요.

        - **EP06-A** 모듈을 사용하는 경우, Qualcomm 소프트웨어가 필요한 AT 명령을 지원하지 않으므로 물리형 eSIM 카드를 지원하지 않습니다.

    2. **GL-E750V2 <u>vSIM</u>**은 물리형 eSIM 카드를 지원하지 않습니다.

    3. **GL-E5800 (Mudi 7)**에는 eSIM이 내장되어 있습니다. 따라서 Mudi 7에서 물리형 eSIM 카드는 eSIM 기능이 없는 일반 SIM 카드로 인식됩니다.

## 물리형 eSIM 카드 설정 {#set-up-esim-physical-card}

물리형 eSIM 카드를 처음 사용하는 경우, 이 설정 동영상을 시청하거나 아래 단계에 따라 GL.iNet 라우터에서 설정하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/SCex_vuvgNQ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

**1단계:** 물리형 eSIM 카드를 라우터에 삽입하세요. 자세한 방법은 아래 이미지를 참고하세요.

![E750V2](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/e750v2-sim-card.jpg){class="glboxshadow"}

![X3000](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/x3000-sim-card.jpg){class="glboxshadow"}

![XE3000](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/xe3000-sim-card.jpg){class="glboxshadow"}

**2단계:** 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 GL.iNet 관리 패널에 로그인하세요.

![로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/login-admin-panel.jpg){class="glboxshadow"}

**3단계:** 기기를 인터넷에 연결하세요.

로그인한 후 **INTERNET** -> **Cellular**로 이동하세요.

듀얼 SIM 라우터에서는 물리형 eSIM 카드가 삽입된 슬롯이 **Active SIM Card**로 설정되어 있는지 확인하세요. 그렇지 않으면 **SIM Card Switch**를 클릭하고 물리형 eSIM 카드가 설치된 SIM 슬롯을 선택하세요.

그런 다음 **Connect**(이전 펌웨어 버전에서는 **Auto Setup**)를 클릭하여 셀룰러 네트워크로 인터넷에 연결하세요.

*이 물리형 eSIM 카드에는 미국 및 유럽에서 사용할 수 있는 1GB 무료 데이터와 전 세계에서 사용할 수 있는 100MB 데이터가 포함된 시드 프로필이 제공되며, 활성화한 날부터 1년 동안 유효합니다. 이 데이터는 eSIM 프로필 구매 및 다운로드 전용이며, 일반적인 인터넷 사용을 위한 것이 아닙니다.*

![초기 설정 시 연결](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/initial-setup-connect.jpg){class="glboxshadow"}

연결이 완료되면 다음과 같은 화면이 표시됩니다.

![초기 설정 연결 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/initial-setup-connected.jpg){class="glboxshadow"}

## eSIM 프로필 관리 {#manage-your-esim-profile}

**1단계:** GL.iNet 기기에 최신 펌웨어가 설치되어 있는지 확인하세요.

Version이 4.0 이상이고 Firmware Type 번호가 0319 이상인지 확인하세요.

![최신 펌웨어 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/latest-firmware.png){class="glboxshadow"}

펌웨어가 **최신 버전이 아닌 경우**, 온라인으로 자동 업그레이드하거나 수동으로 업그레이드할 수 있습니다.

<u>방법 1</u>: 온라인 펌웨어 업그레이드

1. 기기가 인터넷에 연결되어 있는지 확인하세요.

2. 웹 관리 패널에서 **SYSTEM** -> **Upgrade** -> **Online Upgrade**로 이동한 다음 **Install** 버튼을 클릭하여 최신 펌웨어로 자동 업데이트하세요.

    ![온라인 업그레이드](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/online-upgrade.png){class="glboxshadow"}

<u>방법 2</u>: 수동 펌웨어 업데이트

1. [여기](https://dl.gl-inet.com/){target="_blank"}에서 해당 모델의 eSIM 기능을 지원하는 펌웨어를 다운로드하세요.

2. 웹 관리 패널에서 **SYSTEM** -> **Upgrade** -> **Local Upgrade**로 이동하세요. 펌웨어 파일을 선택하거나 지정된 영역으로 끌어다 놓아 최신 버전으로 업그레이드하세요.

    ![로컬 업그레이드](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/local-upgrade.png){class="glboxshadow"}

!!! Note

    1. Mudi (GL-E750), Puli (GL-XE300), Spitz (GL-X750) 등의 일부 모델은 Quectel EP06-A 모듈이 장착된 경우 eSIM을 지원하지 않습니다. Qualcomm 소프트웨어가 특정 AT 명령을 지원하지 않기 때문입니다.

    2. EP06-E 모듈이 장착된 경우, [이 링크](https://forum.gl-inet.com/t/48907){target="_blank"}를 참고하여 eSIM 기능을 사용할 수 있도록 모듈을 최신 소프트웨어로 업그레이드하세요.

**2단계:** eSIM 관리 페이지로 이동하세요.

펌웨어를 업데이트한 후 기기가 재부팅될 때까지 기다린 다음 GL.iNet 관리 패널에 로그인하세요.

**APPLICATIONS** -> **eSIM Management**로 이동하세요. 여기에서 eSIM 상태를 확인하고 eSIM 프로필을 관리할 수 있습니다.

![eSIM 관리](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_the_esim/esim-manage-status.jpg){class="glboxshadow"}

한 번에 하나의 eSIM 프로필만 활성화할 수 있습니다. 녹색 점은 선택한 eSIM 프로필이 현재 활성화되어 있음을 나타냅니다.

---

관련 문서:

- [eSIM 관리](../interface_guide/esim_management.md){target="_blank"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
