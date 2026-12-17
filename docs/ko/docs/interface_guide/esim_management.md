# eSIM 관리 {#esim-management}

**참고**:

1. 이 가이드는 GL.iNet 물리형 eSIM 카드를 지원하는 모델에 적용됩니다.

2. GL-E5800 (Mudi 7)에는 eSIM이 내장되어 있으며 GL.iNet 물리형 eSIM 카드를 지원하지 않습니다. Mudi 7에서 물리형 eSIM 카드는 eSIM 기능이 없는 일반 SIM으로 인식됩니다.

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

## eSIM 관리 {#esim-management_1}

웹 관리 패널 왼쪽에서 **APPLICATIONS** -> **eSIM Management**로 이동하세요.

이 페이지에서는 물리형 eSIM 카드의 상태를 확인하고 eSIM 프로필을 관리할 수 있습니다. 페이지는 **Current eSIM Status**와 **eSIM Profile List**의 두 부분으로 구성됩니다.

![eSIM 감지됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_detected.png){class="glboxshadow"}

## 현재 eSIM 상태 {#current-esim-status}

이 섹션에는 현재 활성화된 eSIM 프로필의 기본 정보와 세부 정보가 표시됩니다.

![eSIM 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_status.png){class="glboxshadow"}

- **EID:** eUICC(eSIM 칩)의 전 세계 고유 식별자로, 식별 및 프로필 관리에 사용됩니다.
- **ICCID:** 현재 활성화된 eSIM 프로필의 집적 회로 카드 식별자입니다.
- **IMSI:** 현재 활성화된 eSIM 프로필의 국제 이동 가입자 식별자입니다.
- **eSIM OS Version:** eUICC의 운영 체제 버전으로, 호환성과 지원 기능을 결정합니다.
- **eSIM Storage (remain/total):** eSIM 프로필을 저장할 수 있는 eUICC의 남은 저장 공간과 전체 저장 용량입니다.
- **eSIM Profile Number:** 현재 eUICC에 저장된 eSIM 프로필 수입니다. 통신사마다 제공하는 eSIM 프로필의 크기가 다르므로 eUICC에 저장할 수 있는 프로필 수도 달라집니다.

## eSIM 프로필 목록 {#esim-profile-list}

이 섹션에는 eSIM 시드 프로필과 일반 프로필에 대한 정보가 표시됩니다.

![eSIM 프로필 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_profile_list.png){class="glboxshadow"}

- **Seed Profile**: 이 섹션에서는 남은 데이터, 전체 데이터 제공량, 만료일을 포함한 시드 프로필의 사용 현황을 확인할 수 있습니다.

    GL.iNet은 다른 인터넷 연결을 사용할 수 없을 때 초기 설정과 eSIM 프로필 다운로드에 사용할 수 있도록 시드 프로필을 사전 탑재하여 제공합니다. 포함된 데이터 요금제는 제품에 따라 다릅니다. GL.iNet 물리형 eSIM 카드에는 전 세계에서 사용할 수 있는 100MB 데이터와 유럽 및 미국에서 사용할 수 있는 1GB 데이터가 포함됩니다. 두 데이터 제공량 모두 활성화한 날부터 1년 동안 유효합니다. Mudi 7 (GL-E5800)의 내장 eSIM에는 테스트 요금제만 포함되며, 이러한 데이터 제공량은 포함되지 않습니다.

- **Normal Profile**: eSIM 프로필을 구매하여 QR 코드 또는 활성화 코드로 업로드하면 여기에 표시됩니다.

### 시드 프로필 충전 {#top-up-seed-profile}

사전 제공된 무료 데이터를 모두 사용했거나 무료 데이터의 유효 기간이 만료된 후에도 서비스를 계속 사용하려면 시드 프로필을 충전할 수 있습니다.

**Seed Profile** 섹션 오른쪽의 **Top-up**을 클릭하세요.

![시드 프로필 충전](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/top-up_seed1.png){class="glboxshadow"}

팝업 창에서 QR 코드를 스캔하고 안내에 따라 충전을 완료하세요.

![시드 프로필 충전](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/top-up_seed2.png){class="glboxshadow" width="500"}

### eSIM 프로필 구매 {#purchase-esim-profile}

권장 스토어, 테스트한 스토어 또는 기타 타사 eSIM 제공업체에서 eSIM 프로필을 구매할 수 있습니다.

??? note "방법 1: 권장 스토어에서 구매"

    권장 스토어는 [EIOTCLUB eSIM Store](https://www.eiotclub.com/pages/esim){target="_blank"}와 [Tuge eSIM Store](https://esim_store.gl-inet.com){target="_blank"} 두 곳입니다.

    **Normal Profile** 섹션 오른쪽의 **eSIM Profile Recommended Store**를 클릭하세요.

    ![eSIM 권장 스토어](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/recommended_store1.png){class="glboxshadow"}

    QR 코드를 스캔하거나 링크를 클릭하여 eSIM 프로필을 구매하세요.

    ![eSIM 권장 스토어](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/recommended_store2.png){class="glboxshadow"}

    **참고**: 이 두 스토어에서 구매한 모든 eSIM 프로필 패키지는 GL.iNet 라우터와 완벽하게 호환됩니다. 질문이 있으면 지원팀([support@gl-inet.com](mailto:support@gl-inet.com))에 문의하세요.

??? note "방법 2: 테스트한 스토어에서 구매"

    GL.iNet에서 테스트한 스토어 목록은 [이 링크](https://forum.gl-inet.com/t/carriers-supported-by-gl-inet-physical-esim/54164){target="_blank"}에서 확인하세요.

    **참고**: 이 스토어의 모든 프로필이나 패키지가 GL.iNet 라우터와 완벽하게 호환된다고 보장할 수는 없습니다. GL.iNet은 해당 스토어와 제휴 관계가 아니므로 구매 후 지원이나 환불 관련 도움을 제공할 수 없습니다.

??? note "방법 3: 기타 타사 eSIM 제공업체에서 구매"

    기타 타사 제공업체에서 eSIM 프로필을 구매할 수 있습니다.

    다만, 기타 타사 제공업체에서 구매한 eSIM 프로필이 GL.iNet 라우터와 완벽하게 호환된다고 보장할 수는 없습니다. 이를 고려하여 구매 여부를 결정하세요. GL.iNet은 호환성 문제에 대해 책임지지 않습니다.

    구매 후 지원이나 환불은 해당 eSIM 제공업체에 문의하세요.

### eSIM 프로필 업로드 {#upload-esim-profile}

eSIM 프로필을 구매하면 일반적으로 QR 코드 또는 활성화 코드를 받게 됩니다. 코드를 저장한 다음 아래 단계에 따라 eSIM 프로필을 업로드하세요.

1. **Normal Profile** 섹션 하단의 **Add eSIM Profile**을 클릭하세요.

    ![eSIM 프로필 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/add_esim_profile1.png){class="glboxshadow"}

2. eSIM QR 코드를 업로드하거나 활성화 코드를 입력한 다음 **Install**을 클릭하세요. 그러면 eSIM 프로필이 라우터에 다운로드되어 설치됩니다.

    ![eSIM 프로필 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/add_esim_profile2.png){class="glboxshadow"}

    **참고:**

    1. 대부분의 eSIM 프로필은 한 번만 다운로드하여 설치할 수 있습니다.

    2. 올바른 형식의 QR 코드에는 **LPA:**로 시작하는 활성화 코드가 표시됩니다. 하지만 일부 비표준 QR 코드는 LPA 접두사가 없는 활성화 코드만 제공할 수 있습니다. 이 경우 Install 버튼을 클릭하기 전에 코드 맨 앞에 `LPA:`를 직접 추가하세요.

        ![eSIM 활성화 코드](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/activation_code.jpg){class="glboxshadow" width="550"}

    3. 아직 eSIM 프로필을 구매하지 않았다면 eSIM Profile Recommended Store에서 구매할 수 있습니다. 자세한 내용은 [여기](#purchase-esim-profile)를 클릭하세요.

3. eSIM 프로필을 활성화하세요.

    업로드가 완료되면 새 eSIM 프로필이 **Normal Profile** 목록에 표시됩니다. **Enable**을 클릭하여 활성화하세요.

    ![프로필 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/enable_profile.jpg){class="glboxshadow"}

4. 인터넷에 연결하세요.

    eSIM 프로필을 활성화한 후 **INTERNET** -> **Cellular**로 이동하세요. **Connect**를 클릭하여 인터넷에 연결하세요.

    ![eSIM 인터넷 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_connect.png){class="glboxshadow"}

    **참고**: 일부 eSIM 프로필은 APN, PIN 또는 TTL 설정 등의 추가 구성이 필요할 수 있습니다. 필요한 경우 **Manual Setup** 또는 **SIM Card Settings**를 클릭하여 이러한 매개변수를 조정하세요. 경우에 따라 인터넷에 연결하려면 기기를 재부팅해야 할 수 있습니다.

### 지원용 로그 내보내기 {#export-log-for-support}

**Export Log for Support**를 클릭하면 모든 eSIM 관련 로그를 확인할 수 있습니다. 문제가 발생하여 기술 지원이 필요한 경우 eSIM 로그를 내보내 지원팀([support@gl-inet.com](mailto:support@gl-inet.com))에 전달하세요.

![로그 내보내기](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/export_log.png){class="glboxshadow"}

---

관련 문서:

- [GL.iNet 라우터에서 물리형 eSIM 카드 사용하기](../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md)
- [Android 기기에서 물리형 eSIM 카드 사용하기](../tutorials/how_to_use_the_esim_physical_card_with_android_devices.md)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
