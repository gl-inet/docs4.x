# 자녀 보호 기능 {#parental-control}

이 페이지의 내용은 펌웨어 v4.8 이하에 적용됩니다. 기기에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택기를 사용하여 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.8 이하" markdown="1">

- [펌웨어 v4.9 이상](parental_control_v4.9.md)

</div>

---

웹 관리 패널 왼쪽에서 **APPLICATIONS** -> **Parental Control**로 이동하세요.

자녀 보호 기능은 부적절한 웹사이트를 차단하고 기기 사용 시간을 제한하여 온라인에서 자녀를 안전하게 보호하는 방법입니다. 유해 콘텐츠에 대한 접근을 방지하고, 화면 사용 시간을 관리하며, 자녀가 책임감 있게 인터넷을 사용하도록 돕습니다.

**참고**: Mango (GL-MT300N-V2), Shadow (GL-AR300M series) 등 일부 모델은 메모리가 부족하여 자녀 보호 기능을 지원하지 않습니다.

다음 동영상을 시청하거나 아래 단계에 따라 GL.iNet 라우터에서 자녀 보호 기능을 설정하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/pOyDwQRc3io" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## 로컬 버전 {#local-version}

로컬 버전은 GL.iNet에서 제공합니다. 현재 베타 버전이며 추가 비용이 없습니다. 이 버전에서 애플리케이션별로 요청을 필터링하려면 도메인을 직접 입력해야 합니다.

### 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "지원하지 않는 모델"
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
    - GL-X300B (Collie)

### 설정 단계 {#setup-steps}

라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Parental Control**로 이동하세요.

라우터의 시간이 정확한지 확인하세요. 시간이 정확하지 않으면 먼저 **SYSTEM** -> **Time Zone**으로 이동하여 동기화하세요.

![라우터 시간](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/parental_control_time.png){class="glboxshadow"}

자녀 보호 기능을 활성화하고 **Apply**를 클릭하세요.

![자녀 보호 기능 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/parental_control_enable.png){class="glboxshadow"}

- **Block WAN for Unmanaged Devices**: 자녀 보호 목록에 없는 모든 기기의 인터넷 접속을 차단합니다.

그런 다음 설정 마법사에 따라 자녀 보호 기능을 설정하세요.

---

다음은 참고용 사용 사례입니다. 필요에 따라 설정을 조정할 수 있습니다.


**시나리오**: 프로필에 포함된 기기는 평일 오전 8시부터 오전 11시까지 학습 목적으로만, 주말 오후 6시부터 오후 8시까지 게임 목적으로만 인터넷에 접속할 수 있습니다. 그 외 모든 시간에는 기본적으로 인터넷 접속이 차단됩니다.

아래 단계에 따라 자녀 보호 기능을 설정하세요.

1. 프로필을 만들고 원하는 이름을 지정하세요.

    ![프로필 만들기](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_1_create_profile.png){class="glboxshadow"}

2. 관리할 기기를 선택하세요. 먼저 기기를 라우터에 연결하세요. 라우터에 연결한 적이 없는 기기는 MAC 주소를 입력하여 수동으로 추가하세요.

    ![기기 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_2_select_device.png){class="glboxshadow"}

3. 접속 제한을 설정하세요.

    기본 규칙 세트는 **Block Internet Access**와 **No Limit** 두 가지입니다.

    ![기본 규칙 세트](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_3_default_rulesets.png){class="glboxshadow"}
    
    **Add a New Ruleset**을 클릭하여 나중에 사용할 **Learning**과 **Play** 규칙 세트 두 개를 추가로 만드세요.

    ![새 규칙 세트 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_4_add_ruleset.png){class="glboxshadow"}
    
    규칙 세트 이름(예: Learning)과 색상을 지정하고 차단할 웹사이트를 입력한 다음 **Apply**를 클릭하세요.

    ![첫 번째 규칙 세트 만들기](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_5_add_ruleset_learning.png){class="glboxshadow"}

    **참고**: 차단 목록에 입력한 도메인 이름에는 해당 하위 도메인도 포함됩니다. 예를 들어 "example.com"을 입력하면 "subdomain.example.com"과 같은 모든 하위 도메인도 포함됩니다.

    같은 방법으로 다른 규칙 세트를 만드세요. 규칙 세트 이름(예: Play)과 색상을 지정하고 차단할 웹사이트를 입력한 다음 **Apply**를 클릭하세요.

    ![두 번째 규칙 세트 만들기](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_6_add_ruleset_play.png){class="glboxshadow"}
    
    적용하면 총 네 개의 규칙 세트가 만들어집니다. **Default Ruleset**으로 **Block Internet Access**를 선택하고 **Finish**를 클릭하세요.

    ![네 개의 규칙 세트](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_7_four_rulesets.png){class="glboxshadow"}

4. 다음으로 프로필의 일정을 설정하세요. **Go to Set**을 클릭하세요.

    ![일정 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_8_set_schedule.png){class="glboxshadow"}
    
    **Learning** 규칙 세트를 일정에 추가하세요. **Execution Time**을 평일 오전 8시부터 오전 11시까지로 설정한 다음 **Apply**를 클릭하세요.

    ![학습 일정 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_9_schedule_learning.png){class="glboxshadow"}

5. 새로 만든 프로필의 편집 페이지로 이동합니다.

    ![프로필 생성 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_10_profile_created.png){class="glboxshadow"}

    하단으로 이동하면 생성된 일정을 확인할 수 있습니다. 오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **Add Schedule**을 선택하세요.

    ![프로필에 일정 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_11_add_schedule.png){class="glboxshadow"}

6. **Play** 규칙 세트도 일정에 추가하세요. **Execution Time**을 주말 오후 6시부터 오후 8시까지로 설정한 다음 **Apply**를 클릭하세요.

    ![게임 일정 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_12_schedule_play.png){class="glboxshadow"}

    Play 규칙 세트가 일정에 추가됩니다.

    ![설정된 일정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_13_schedules.png){class="glboxshadow"}

    **참고**: 빨간색 점선은 현재 시간을 나타냅니다.

    일정에서 특정 규칙 세트를 클릭하여 실행 시간을 수정할 수도 있습니다.

    ![일정 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_14_schedule_edit.jpg){class="glboxshadow"}

7. 상단의 **Parental Control**을 클릭하여 자녀 보호 페이지로 돌아가세요.

    ![자녀 보호 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_15_parental_control.png){class="glboxshadow"}

    최종 설정이 표시됩니다. 이제 자녀 보호 기능이 일정에 따라 적용됩니다. 필요에 따라 기존 프로필과 규칙 세트를 수정하거나 새로 추가할 수 있습니다.

    ![최종 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_16_final_config.png){class="glboxshadow"}

### 문제 해결 {#troubleshooting}

설정한 내용이 적용되지 않으면 다음과 같은 원인이 있는지 확인하세요.

1. DNS 캐시 문제.
  
    브라우저와 운영 체제는 DNS 캐시를 유지하므로 설정 변경 사항의 적용이 지연될 수 있습니다. 변경 사항을 즉시 적용하려면 DNS 캐시를 지우세요. 기기별 단계는 [DNS 캐시를 지우는 방법](https://dnsfresh.com/flush-dns#devices){target="_blank"}을 참조하세요.

2. 프로필 일정이 아직 시작되지 않았습니다.

3. 입력한 도메인 이름이 잘못되었을 수 있습니다.

    웹사이트의 공개 도메인은 쉽게 찾을 수 있지만 앱에서 사용하는 API 도메인은 공개되지 않는 경우가 많습니다. 올바른 도메인을 찾으려면 Wireshark와 같은 패킷 캡처 도구를 사용하거나 관련 도메인 정보를 찾아보세요.
    
    예를 들어 `www.google.com`을 차단할 때는 `google.com`을 입력하는 것이 `www.google.com`을 입력하는 것보다 더 효과적입니다.

4. 대상 기기가 네트워크에 연결할 때마다 무작위 MAC 주소를 사용하여 접속 규칙이 적용되지 않습니다. 대상 기기에서 무작위 MAC 주소 기능을 비활성화한 다음 프로필에 기기를 다시 추가하세요.

## Bark 버전 {#bark-version}

이 가이드는 펌웨어 v4.8 이하에 적용됩니다. 이후 펌웨어 버전은 [Bark](bark.md)를 참조하세요.

[Bark](https://www.bark.us/){target="_blank"} 서비스는 자녀의 디지털 환경을 보호하고 포괄적인 온라인 보호 기능을 제공하는 데 도움이 됩니다. 일반적으로 유료 구독이 필요합니다. 다만 GL.iNet은 Bark와의 제휴를 통해 **일부 라우터 모델에서** Bark Home 요금제를 무료로 제공하므로 추가 비용 없이 고급 모니터링 및 알림 기능을 사용할 수 있습니다.

**참고**:

1. Bark 서비스는 **미국, 호주, 남아프리카 공화국에서만** 사용할 수 있습니다. 자세한 내용은 [여기](https://support.bark.us/hc/en-us/articles/360049965072-International-availability){target="_blank"}를 확인하세요.

2. 두 자녀 보호 버전은 동시에 활성화할 수 없습니다. 하나를 활성화하면 다른 하나는 자동으로 비활성화됩니다.

### 지원 모델 {#supported-models_1}

??? "지원 모델"
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)

??? "지원하지 않는 모델"
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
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
    - GL-X300B (Collie)

### 설정 단계 {#setup-steps_1}

라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Parental Control**로 이동하세요. Bark 버전을 선택하세요.

![자녀 보호 버전 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/switch_versions.png){class="glboxshadow"}

스위치를 켜서 Bark를 활성화한 다음 **Apply**를 클릭하세요.

![Bark 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_enable.png){class="glboxshadow"}

다음으로 기기를 Bark 계정과 페어링하세요. **Device Pairing Link** 또는 [여기](https://www.bark.us/app/signup/?ref=glinet&home=glinet)를 클릭하여 이 라우터를 Bark 계정과 페어링하세요.

![Bark 기기 페어링 링크](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_pairing.png){class="glboxshadow"}

Bark 웹사이트로 이동합니다. 화면의 안내에 따라 로그인하고, 기기를 페어링하고, 프로필을 만든 다음 초기 설정을 완료하세요.

![Bark 환영 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_welcome.png){class="glboxshadow"}
<small>(Bark 로그인)</small>

![Bark 기기 페어링](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_setup.png){class="glboxshadow"}
<small>(기기 페어링 완료)</small>

![Bark 프로필 만들기](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_create_profile.png){class="glboxshadow"}
<small>(프로필 만들기)</small>

![Bark 초기 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_get_started.png){class="glboxshadow"}
<small>(초기 설정)</small>

기기가 Bark Cloud 서비스에 연결되고 계정과 페어링되면 라우터의 웹 관리 패널이 다음과 같이 표시됩니다.

![Bark 페어링 완료 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_paired.png){class="glboxshadow"}

**Go to Bark** 또는 [여기](https://www.bark.us/app/children/?ref=glinet&home=glinet){target="_blank"}를 클릭하여 Bark 대시보드에 로그인하고 자녀 보호 규칙을 설정하세요.

GL.iNet은 이 서비스의 제공업체가 아니므로 Bark 사용 중 문제가 발생하면 [Bark 기술 지원팀](https://www.bark.us/contact-us/?ref=glinet&home=glinet){target="_blank"}에 직접 문의하여 도움을 받으세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
