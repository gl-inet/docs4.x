# 셀룰러로 인터넷에 연결하기(v4.7 및 이전 버전) {#connect-to-the-internet-via-cellular-v47-and-earlier}

이 페이지의 내용은 펌웨어 v4.7 및 이전 버전에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중이라면 아래 선택기를 사용하여 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.7 및 이전 버전" markdown="1">

- [펌웨어 v4.10 및 이후 버전](internet_cellular_v4.10.md)
- [펌웨어 v4.8 - v4.9](internet_cellular.md)

</div>

---

대부분의 GL.iNet 라우터는 셀룰러 연결을 지원합니다. 이 가이드에서는 다음 세 가지 유형의 모델을 다룹니다.

1. **4G 모듈 내장 단일 SIM 모델**

    GL-XE300 (Puli)과 같은 일부 모델에는 단일 SIM 카드 슬롯이 있는 4G 모듈이 내장되어 있습니다. [단일 SIM 모델 설정](#setup-for-single-sim-models)을 참조하세요.

2. **USB 모뎀 호환 모델**

    GL-AXT1800 (Slate AX)과 같은 일부 모델에는 USB 포트가 있으며 USB 모뎀을 통한 셀룰러 연결을 지원합니다. 설정 단계는 4G 모듈 내장 단일 SIM 모델과 비슷합니다. [단일 SIM 모델 설정](#setup-for-single-sim-models)을 참조하세요.

3. **5G 모듈 내장 듀얼 SIM 모델**

    GL-X3000 (Spitz AX)과 같은 일부 모델에는 듀얼 SIM 카드 슬롯이 있는 5G 모듈이 내장되어 있습니다. 웹 관리 패널의 셀룰러 설정은 약간 다를 수 있습니다. [듀얼 SIM 모델 설정](#setup-for-dual-sim-models)을 참조하세요.

**참고:** 일부 SIM 카드는 처음 사용하기 전에 활성화해야 합니다. 호환성을 확보하려면 라우터에 삽입하기 전에 스마트폰에서 SIM 카드를 활성화하세요.

## 단일 SIM 모델 설정 {#setup-for-single-sim-models}

다음 단계는 아래 모델에 적용됩니다.

- GL-XE300 Puli와 같이 셀룰러 모뎀이 내장되어 있고 SIM 카드 슬롯이 하나인 모델
- GL-AXT1800 Slate AX와 같이 내장 SIM 카드 슬롯은 없지만 USB 포트를 통해 외장 USB 모뎀을 연결할 수 있는 모델

여기서는 외장 USB 모뎀을 연결한 **GL-AXT1800 (Slate AX)**을 예로 설명합니다.

**시작하기 전에**:

1. 라우터에 전원 어댑터가 포함되어 있다면 해당 어댑터를 사용하세요. 그렇지 않으면 라우터의 지정 입력 전압과 일치하고 필요한 정격 전류 이상을 공급하는 어댑터를 사용하세요. DC 배럴 커넥터를 사용하는 경우 플러그의 크기와 극성도 일치해야 합니다. 그렇지 않으면 라우터가 USB 포트를 통해 충분한 전원을 공급하지 못해 USB 모뎀 연결이 실패하거나 불안정해질 수 있습니다.

2. 먼저 라우터의 전원을 끄고, 미리 활성화한 SIM 카드를 USB 모뎀에 삽입한 후 모뎀을 라우터의 USB 포트에 연결하고 라우터의 전원을 켜는 것이 좋습니다. 라우터 부팅이 완료된 후 USB 모뎀을 연결하면 웹 관리 패널이 자동으로 갱신되지 않을 수 있습니다. 이 경우 페이지를 새로 고치거나 라우터를 다시 시작하세요.

### 자동 설정 {#auto-setup}

라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Cellular**로 이동하세요.

1. 처음 접속하면 자동으로 연결되지 않을 수 있지만, 왼쪽 상단에 통신사 이름과 IMEI가 표시되어야 합니다. **Auto Setup**을 클릭하세요.

    *Incompatible Modem* 경고는 무시하세요.

    ![USB 모뎀 자동 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/usb_modem_auto_setup.png){class="glboxshadow"}

2. 연결이 시작됩니다.

    **참고:** 일부 SIM 카드에는 특정 APN을 요구하는 등의 특별한 사용 제한이 있을 수 있습니다. SIM 카드 등록에 실패하면 통신사에 특별한 제한이 있는지 문의하세요.

    ![USB 모뎀 연결 중](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/usb_modem_connecting.png){class="glboxshadow"}

3. 연결되면 페이지에 네트워크 세부 정보와 함께 녹색 점이 표시되어 연결이 성공했음을 나타냅니다.

    ![USB 모뎀 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/usb_modem_connected.png){class="glboxshadow"}

    **참고:** 초기 설정 후 USB 모뎀을 연결한 상태로 라우터를 다시 시작하거나 모뎀을 다시 연결하면 USB 모뎀이 자동으로 인식되며, Auto Setup 버튼을 다시 클릭하지 않아도 네트워크 연결이 설정됩니다.

자동 설정에 실패하면 [수동 설정](#manual-setup)을 시도하세요.

### 수동 설정 {#manual-setup}

Cellular 섹션에서 **Manual Setup**을 클릭하여 현재 SIM 카드의 셀룰러 설정을 확인하거나 수정하세요.

**참고**: 일부 SIM 카드는 특정 APN을 요구할 수 있습니다. SIM 카드 등록에 실패하면 통신사에 제한 사항이 있는지 문의하세요. 필요한 경우 라우터에 올바른 APN을 설정하세요.

변경 사항을 적용하면 다시 연결됩니다.

![4G 모뎀 수동 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/cellular_settings.png){class="glboxshadow"}

- **Protocol**: 셀룰러 통신 프로토콜입니다(예: 3G, QMI 또는 QCM). 일반적으로 자동 감지되며, 모뎀과 통신사의 요구 사항에 맞게 변경할 수 있습니다.

- **Port**: 셀룰러 모뎀과 통신하는 데 사용하는 직렬 포트입니다. 일반적으로 자동 감지되므로 수동으로 조정할 필요가 없습니다.

- **APN**: APN(Access Point Name)은 셀룰러 네트워크 연결에 필요한 게이트웨이 매개변수입니다. 라우터가 이동통신사에서 제공하는 인터넷에 연결할 수 있도록 합니다. 기본 APN을 사용하거나 통신사에서 제공한 사용자 지정 APN을 설정할 수 있습니다.

- **PIN**: SIM 카드가 PIN 코드로 보호되어 있다면 여기에 입력하세요. PIN이 설정되어 있지 않다면 이 필드는 선택 사항입니다.

- **TTL**: TTL(Time To Live)은 패킷이 네트워크에서 유지될 수 있는 최대 시간을 정의합니다. 기본적으로 라우터는 클라이언트 장치에서 수신한 패킷의 TTL을 1만큼 줄인 후 전달합니다. TTL 설정은 IPv4에만 적용됩니다.

    **참고**: TTL을 재정의하거나 스푸핑해야 한다면 여기에 고정값을 설정하세요. 대부분의 모델에서는 자동 감소를 보정하기 위해 원하는 실제 TTL에 1을 더한 값을 입력하세요.

- **Service**: 모뎀이 사용할 네트워크 기술을 지정하려면 셀룰러 서비스 유형을 선택하세요.

- **Dial Number**: 통신사에서 제공한 전화 접속 번호를 입력하세요. 대개 미리 설정되어 있으며 대부분의 최신 네트워크에서는 비워 두어도 됩니다.

- **Authentication**: 통신사에서 요구하는 인증 방식을 선택하세요(예: NONE, PAP, CHAP). 자격 증명이 필요하지 않다면 일반적으로 NONE으로 설정됩니다.

### 호환 모뎀 {#compatible-modems}

다음은 이전에 테스트한 지원 모뎀 목록입니다.

**SIMPoYo uFi**는 Wi-Fi 핫스팟 기능이 있는 소형 플러그 앤 플레이 USB 동글로, 어디서나 빠르고 안정적으로 연결할 수 있도록 설계되었습니다. 대부분의 GL.iNet 라우터뿐 아니라 노트북, 보조 배터리, 차량용 USB 포트 및 기타 USB 전원 공급 장치와도 원활하게 작동합니다. 영국과 유럽 34개국에서 사용할 수 있는 30일간의 무료 데이터 10GB가 제공됩니다.

| 모델                                  | 셀룰러 | 유형       | 테스트 수행자       | 비고* |
| -------------------------------------- | -------- | ---------- | --------------- | --------- |
| [SIMPoYo SP-N150C4](https://www.gl-inet.com/campaign/simpoyo-ufi/)  | 4G    | USB 동글 | GL.iNet |           |
| Quectel RM520N-GL                      | 5G       | 모듈     | GL.iNet         |           |
| Quectel EC20-E, EC20-A, EC20-C         | 4G       | 모듈     | GL.iNet         |           |
| Quectel EC25-E, EC25-A, EC25-V, EC25-C | 4G       | 모듈     | GL.iNet         |           |
| Quectel EC200A series                  | 4G       | 모듈     | akw2312         | Host-less |
| Quectel EP06-E, EP06-A                 | 4G       | 모듈     | 익명       |           |
| Quectel EM060K-GL, EM120K-GL           | 4G       | 모듈     | 익명       |           |
| Quectel EM120R-GL, EM160R-GL           | 4G       | 모듈     | 익명       |           |
| Huawei E3276                           | 4G       | USB 동글 | GL.iNet         |           |
| Huawei E3372h-153                      | 4G       | USB 동글 | GL.iNet         | Host-less |
| Huawei E3372h-320 (Ukraine)            | 4G       | USB 동글 | 익명       | Host-less |
| Huawei E3372h-607                      | 4G       | USB 동글 | GL.iNet         |           |
| Huawei K5161h                          | 4G       | USB 동글 | 익명       |           |
| ZTE MF833U1                            | 4G       | USB 동글 | 익명       | Host-less |
| ZTE MF79U                              | 4G       | USB 동글 | GL.iNet         | Host-less |
| ZTE M823                               | 4G       | USB 동글 | Arnas Risqianto |           |
| MeiG O4H13 (Qualcomm MDM9207)          | 4G       | USB 동글 | GL.iNet         | Host-less |
| XTRONS 4G LTE USB Dongle               | 4G       | USB 동글 | GL.iNet         | Host-less |

- **QMI**: 이 모뎀은 QMI 모드를 지원합니다. 셀룰러 라우터의 프로토콜로 QMI를, 직렬 포트로 **/dev/cdc-wdm0**을 선택하세요.

- **Host-less**: 이 모뎀은 테더링 모드를 지원합니다. Cellular 인터페이스 대신 라우터의 Tethering 인터페이스에서 연결을 관리하세요.

## 듀얼 SIM 모델 설정 {#setup-for-dual-sim-models}

다음 단계는 듀얼 SIM 카드를 지원하는 셀룰러 모뎀이 내장된 모델에 적용됩니다. 웹 관리 패널은 단일 SIM 모델과 약간 다를 수 있습니다.

여기서는 **GL-X3000 (Spitz AX)**을 예로 설명합니다. 이 모델은 듀얼 SIM, 단일 대기를 지원합니다. 즉, 셀룰러 액세스용 SIM 카드 두 개를 장착할 수 있지만 한 번에 하나의 SIM 카드만 활성화할 수 있습니다. 두 SIM 카드 간에 수동으로 전환할 수 있습니다.

먼저 라우터의 전원을 끄고 미리 활성화한 SIM 카드를 슬롯에 삽입한 다음 전원을 켜는 것이 좋습니다. 라우터 부팅이 완료된 후 SIM 카드를 삽입하면 웹 관리 패널이 자동으로 갱신되지 않을 수 있습니다. 이 경우 페이지를 새로 고치거나 라우터를 다시 시작하세요.

### 자동 설정 {#auto-setup_1}

라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Cellular**로 이동하세요.

1. SIM 카드가 삽입되어 있지 않으면 페이지가 다음과 같이 표시됩니다.

    ![듀얼 SIM 모델의 SIM 카드 미삽입 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/no_sim.png){class="glboxshadow"}

2. SIM 카드를 삽입하면 라우터가 자동으로 연결을 시작합니다.

    연결에 성공하면 페이지가 다음과 같이 표시됩니다.

    ![듀얼 SIM 모델의 5G SIM 연결 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/5g_sim.png){class="glboxshadow"}

자동으로 연결되지 않으면 **Auto Setup**을 클릭하고 라우터가 연결될 때까지 기다리거나 **Manual Setup**을 시도하세요.

### 수동 설정 {#manual-setup_1}

Cellular 섹션에서 **Manual Setup**을 클릭하여 Cellular Settings로 이동하세요.

![셀룰러 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/manual_setup/cellular_settings.png){class="glboxshadow gl-90-desktop"}

현재 SIM 카드의 셀룰러 설정을 확인하거나 수정할 수 있습니다. 일부 사전 구성된 프로필도 저장되어 있으며, "Saved Settings"에 구성을 수동으로 추가할 수 있습니다.

### SIM 카드 슬롯 설정 {#sim-card-slot-settings}

Cellular 섹션에서 **Current SIM Card**를 클릭하세요.

![듀얼 SIM 모델의 현재 SIM 카드](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/current_sim_card.png){class="glboxshadow"}

**SIM Card Slot Settings**로 이동합니다.

![듀얼 SIM 모델의 SIM 카드 슬롯 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/sim_card_slot_settings.png){class="glboxshadow"}

SIM 카드가 두 개 삽입되어 있다면 **Auto Switch**를 활성화할 수 있습니다.

![듀얼 SIM 자동 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/auto_switch.png){class="glboxshadow"}

- **Auto Switch**: SIM 1과 SIM 2 간 자동 전환을 활성화합니다. SIM 자동 전환의 네트워크 감지 방식은 Multi-WAN 페이지에 설정된 방식과 같습니다.

- **Preferred SIM Card Slot**: 우선 사용할 SIM 카드를 SIM 1 또는 SIM 2로 설정하세요.

- **Failover Interval**: 설정 가능한 값은 5분에서 24시간까지입니다.

    장애 조치 후에도 인터넷 연결을 사용할 수 없으면 장치는 우선 SIM 슬롯으로 다시 전환하고, 이 간격만큼 기다린 후 장애 조치를 다시 시도합니다.

    이 옵션은 우선 SIM 카드와 백업 SIM 카드에 모두 신호가 없을 때 적용됩니다. 장치는 둘 중 하나가 유효한 신호를 수신할 때까지 SIM 카드 간 전환을 반복합니다.

    ![장애 조치 간격](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/sim_failover_interval.png){class="glboxshadow"}

- **Checking Preferred Slot Status Scheduled**

    활성화하면 장치는 매일 설정된 시간에 우선 SIM 슬롯을 확인하고, 우선 SIM이 인터넷 액세스를 복구한 경우 해당 SIM으로 다시 전환을 시도합니다.

    이렇게 하면 백업 SIM의 과도한 데이터 사용을 방지할 수 있습니다. 우선 SIM에 여전히 신호가 없으면 장치는 백업 SIM을 계속 사용합니다.

    ![예약된 우선 슬롯 상태 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/check_preferred_slot_status.png){class="glboxshadow"}

**참고**: Auto Switch 기능은 다른 SIM 카드로 즉시 전환하지 않습니다. 먼저 장치가 현재 SIM으로 인터넷에 액세스할 수 없는지 확인하는 데 시간이 필요합니다. 또한 다른 SIM은 대기 모드가 아니므로 활성화하는 데 시간이 필요합니다.

## 트래픽 통계 {#traffic-statistics}

Cellular 섹션에서 **Traffic Statistics**를 클릭하세요.

![트래픽 통계 옵션](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/traffic_statistics_option.png){class="glboxshadow gl-90-desktop"}

Traffic Statistics 페이지로 이동합니다.

![트래픽 통계](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/traffic_statistics.png){class="glboxshadow gl-90-desktop"}

## SMS {#sms}

[SMS](../tutorials/sms.md)를 참조하세요.

## SMS 전달 {#sms-forwarding}

[SMS 전달](../tutorials/sms_forwarding.md)을 참조하세요.

## 모뎀 관리 {#modem-management}

Cellular 섹션에서 오른쪽 상단의 **Tool** 버튼을 클릭하여 Modem Management 페이지로 이동하세요.

![모뎀 관리 버튼](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/modem_management_button.png){class="glboxshadow"}

이 페이지에는 **Modem Info**와 **AT Command**의 두 섹션이 있습니다.

![모뎀 관리](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/modem_management.png){class="glboxshadow"}

AT 명령은 셀룰러 모뎀과 통신하는 데 사용하는 표준 명령입니다.

Shortcut이 **Manual command**로 설정되어 있으면 AT Command 필드에 원하는 명령을 입력하여 모뎀 상태를 확인하세요.

Shortcut 드롭다운을 클릭하여 **사전 설정 명령** 목록에서 선택할 수도 있습니다.

![AT 명령 바로가기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/at_command_1.png){class="glboxshadow"}

다음 명령이 사전 설정으로 제공됩니다.

* Request IMEI
* Request QCCID
* Request IMSI
* Check Signal Quality
* Reset modem
* Operator Names
* Request SIM card status

여기서는 예로 "Request IMEI" 바로가기를 선택합니다. "Send"를 클릭하면 아래와 같은 결과가 표시됩니다.

![AT 명령 바로가기 예시](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/at_command_2.png){class="glboxshadow"}

## 통신사 프로필 {#carrier-profile}

동일한 통신사 또는 서로 다른 통신사의 프로필을 여러 개 저장할 수 있습니다.

Cellular 섹션에서 오른쪽 상단의 **Profile** 버튼을 클릭하여 프로필을 관리하세요.

![통신사 프로필 관리](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/manage_profile.jpg){class="glboxshadow"}

새 프로필을 추가하거나 현재 프로필을 저장하세요.

![프로필 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/add_profile.jpg){class="glboxshadow"}

통신사의 요구 사항에 따라 프로필을 생성하세요.

![프로필 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/create_profile.jpg){class="glboxshadow"}

다음에 저장된 프로필을 선택할 수 있습니다.

![저장된 프로필 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/select_profile.jpg){class="glboxshadow"}

필요한 프로필을 선택하세요.

![프로필 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/choose_profile.jpg){class="glboxshadow"}

## 기지국 고정 {#lock-tower}

이 기능은 GL-X3000, GL-XE3000, GL-X2000(펌웨어 v4.7 이상) 등 일부 모델에서만 사용할 수 있습니다.

고품질 신호를 수신하고 안정적인 셀룰러 연결을 확보하려면 기지국 고정을 시도해 볼 수 있습니다.

**참고:** 고정한 기지국은 통신사와 장치가 지원하는 주파수 대역과 일치해야 합니다. 그렇지 않으면 연결이 실패할 수 있습니다.

Cellular 섹션에서 오른쪽 상단의 **Tower** 아이콘을 클릭하세요.

![기지국 고정 아이콘](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_1.jpg){class="glboxshadow"}

사용 가능한 기지국이 표시됩니다.

![사용 가능한 기지국 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_2.jpg){class="glboxshadow"}

기지국을 클릭하여 세부 정보를 확인하고 해당 기지국에 고정하세요.

![기지국 세부 정보 및 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_3.jpg){class="glboxshadow"}

상단에 기지국 상태(예: Locked/Unlocked)가 표시됩니다.

![기지국 고정 상태](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_4.jpg){class="glboxshadow"}

**참고**:

1. Cellular 인터페이스가 활성화되어 있으면 장치가 모든 기지국을 검색하지 못할 수 있습니다.

2. 고정한 기지국이 셀룰러 설정의 대역 마스킹 또는 APN 매개변수와 일치하지 않으면 라우터가 셀룰러 네트워크에 연결할 수 없습니다.

3. 기지국을 고정한 후 라우터를 다른 위치로 이동하면 재부팅 후에도 고정한 기지국에 다시 연결을 시도합니다. 이로 인해 새 위치에서 라우터가 셀룰러 네트워크에 자동으로 연결되지 않을 수 있습니다. 이 경우 현재 기지국 고정을 해제하거나 새 기지국에 수동으로 고정해야 합니다.

## 신호 기록 {#historical-signal-record}

Cellular 섹션에서 오른쪽 상단의 **Signal** 아이콘을 클릭하여 과거 신호 강도를 확인하세요.

![신호 기록 아이콘](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/historical_signal_record_1.jpg){class="glboxshadow"}

이를 통해 셀룰러 연결 품질을 판단할 수 있습니다. 신호가 약하면 더 나은 신호를 위해 기지국을 전환해 보세요.

다른 시간 범위를 선택하여 셀룰러 신호 강도 기록을 확인할 수 있습니다.

![시간 범위별 신호 강도 기록](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/historical_signal_record_2.jpg){class="glboxshadow"}

## 대역 마스킹 {#band-masking}

Cellular 섹션에서 **View More**를 클릭하고 **Cells Info**를 선택하여 셀 세부 정보를 확인하세요.

현재 사용 중인 대역과 신호 상태가 표시됩니다.

![셀 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/band_masking/cell_info.jpg){class="glboxshadow"}

신호가 약하면 대역 마스킹을 활성화하여 특정 대역을 차단할 수 있습니다. 또는 신호가 양호하면 라우터가 특정 셀룰러 대역만 사용하도록 허용할 수 있습니다.

**Manual Setup**을 클릭하여 Cellular Settings 페이지로 이동한 다음 **Band Masking**을 활성화하세요.

![대역 마스킹 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/band_masking/band_masking.jpg){class="glboxshadow"}

**Masking Mode**(Block 또는 Open)를 선택한 다음 LTE Bands, 5G NSA Bands, 5G SA Bands를 선택하세요.

## 문제 해결 {#troubleshooting}

셀룰러 연결을 설정하지 못하면 아래 오류 메시지를 클릭하여 관련 해결 방법을 확인하세요.

??? note "No SIM / Your SIM card has not been detected"

    1. 페이지를 새로 고치고 몇 분간 기다린 후 SIM 카드가 감지되는지 확인하세요.

    2. SIM 카드가 올바르게 장착되어 있는지 확인하세요. SIM 카드의 홈을 카드 슬롯의 해당 표시에 맞춰 올바른 방향으로 삽입되었는지 확인하세요.

    3. 라우터의 전원을 끄고 SIM 카드를 뺐다가 다시 삽입한 다음 라우터의 전원을 다시 켜세요.

    4. 다른 SIM 카드가 있다면 사용해 보세요.

    문제가 지속되면 로그를 다운로드하여 [support@gl-inet.com](mailto:support@gl-inet.com)으로 보내세요.

??? note "SIM card not registered / The interface is connected, but the Internet can't be accessed"

    1. 페이지를 새로 고치고 몇 분간 기다린 후 오류가 사라지는지 확인하세요.

    2. **Disconnect**/**Abort**를 클릭한 다음 **Connect**를 클릭하여 다시 연결을 시도하세요.

    3. 라우터를 다시 시작하세요.

    4. SIM 카드 상태를 확인하고 활성화되어 있는지 확인하세요. SIM 카드를 스마트폰에 삽입하여 유효한 모바일 데이터 요금제로 인터넷에 정상적으로 액세스할 수 있는지 테스트하거나, 통신사에 문의하여 확인하세요.

    5. 일부 통신사는 네트워크 연결에 3G 프로토콜을 요구할 수 있습니다. **Manual Setup** -> **Cellular Settings** -> **Protocol**로 이동하여 **3G**를 선택한 다음 **Apply**를 클릭하세요.

        ![수동 설정의 SIM 프로토콜](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/cellular_settings.png){class="glboxshadow"}

        장치가 자동으로 다시 연결됩니다. 몇 분간 기다린 후 연결에 성공했는지 확인하세요.

    6. 일부 SIM 카드에는 특별한 사용 제한이 있을 수 있습니다(예: 특정 APN 요구). SIM 카드 등록에 실패하면 통신사에 제한 사항이 있는지 문의하세요.

        필요한 경우 **Manual Setup** -> **Cellular Settings** -> **APN**으로 이동하여 라우터에 올바른 APN을 설정한 다음 **Apply**를 클릭하세요.

    7. **View More**를 클릭하고 **Cells Info**를 선택하여 셀룰러 신호 강도를 확인하세요. 신호가 약하면 안테나가 올바르게 장착되어 있는지 확인하세요. 신호 수신 상태를 개선하려면 라우터를 장애물이 없는 탁 트인 곳으로 이동하세요.

    8. **Band Masking** 또는 **Lock Tower**가 활성화되어 있는지 확인하세요. 활성화되어 있다면 해당 기능을 비활성화하고 다시 연결을 시도하세요.

    문제가 지속되면 로그를 다운로드하여 [support@gl-inet.com](mailto:support@gl-inet.com)으로 보내세요.

## IoT 인증 {#iot-certification}

### AT&T 인증 {#att-certification}

[AT&T 장치 인증](https://iotdevices.att.com/certified-devices.aspx#) 링크를 클릭하고 장치 이름을 입력하여 확인할 수 있습니다.

![AT&T 인증 장치 검색](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/at&t_certification.png){class="glboxshadow"}

![AT&T 인증 장치 검색 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/at&t_certification_2.png){class="glboxshadow"}

### T-Mobile 인증 {#t-mobile-certification}

[T-Mobile 장치 인증](https://www.t-mobile.com/business/solutions/iot/device-certification){target="_blank"} 링크를 클릭하고 **Filter**에서 5G를 선택하여 확인할 수 있습니다.

![T-Mobile 인증 장치 검색](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/t-mobile_certification.png){class="glboxshadow"}


---

관련 문서

- [인터넷 페이지](internet.md)
- [각 인터넷 접속 방식의 우선순위를 설정하는 방법](multi-wan.md)
- [여러 인터넷 접속 방식을 동시에 사용할 때 부하 분산을 설정하는 방법](multi-wan.md)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
