# 셀룰러로 인터넷에 연결하기 (v4.8-v4.9) {#connect-to-the-internet-via-cellular-v48-v49}

이 페이지의 내용은 펌웨어 v4.8부터 v4.9까지 적용됩니다. 기기에서 다른 펌웨어 버전을 사용하는 경우 아래 선택기에서 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.8 - v4.9" markdown="1">

- [펌웨어 v4.10 이상](internet_cellular_v4.10.md)
- [펌웨어 v4.7 이하](internet_cellular_v4.7.md)

</div>

---

대부분의 GL.iNet 라우터는 셀룰러 연결을 지원합니다. 이 가이드에서는 다음 세 가지 유형의 모델을 다룹니다.

1. **4G 모듈이 내장된 단일 SIM 모델**

    GL-E750 (Mudi)와 같은 일부 모델에는 4G 모듈과 단일 SIM 카드 슬롯이 내장되어 있습니다. [단일 SIM 모델 설정](#setup-for-single-sim-models)을 참고하세요.

2. **5G 모듈이 내장된 듀얼 SIM 모델**

    GL-X3000 (Spitz AX)와 같은 일부 모델에는 5G 모듈과 듀얼 SIM 카드 슬롯이 내장되어 있습니다. 웹 관리 패널의 셀룰러 설정은 약간 다를 수 있습니다. [듀얼 SIM 모델 설정](#setup-for-dual-sim-models)을 참고하세요.

3. **USB 모뎀 호환 모델**

    GL-MT3000 (Beryl AX)와 같은 일부 모델에는 내장 SIM 카드 슬롯이 없지만 USB 포트가 있으며, USB 모뎀을 통한 셀룰러 연결을 지원합니다. [USB 모뎀 설정](#setup-for-usb-modem)을 참고하세요.

**참고:** 일부 SIM 카드는 처음 사용하기 전에 개통해야 합니다. 호환성을 확보하려면 라우터에 삽입하기 전에 스마트폰에서 SIM 카드를 개통하세요.

## 단일 SIM 모델 설정 {#setup-for-single-sim-models}

다음 단계는 셀룰러 모뎀과 단일 SIM 카드 슬롯이 내장된 모델에 적용됩니다.

여기서는 **GL-E750 (Mudi)**를 예로 사용합니다.

먼저 라우터의 전원을 끄고, 개통된 SIM 카드를 슬롯에 삽입한 다음 전원을 켜는 것을 권장합니다. 라우터가 부팅된 후 SIM 카드를 삽입하면 웹 관리 패널이 자동으로 업데이트되지 않을 수 있습니다. 이 경우 페이지를 새로 고치거나 라우터를 다시 시작하세요.

### 자동 설정 {#auto-setup}

라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Cellular**로 이동하세요.

1. SIM 카드가 삽입되어 있지 않으면 페이지에 "Your SIM card has not been detected"라는 메시지가 표시됩니다.

    ![단일 SIM 모델의 SIM 카드 미감지 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_no_sim.png){class="glboxshadow"}

2. SIM 카드를 삽입하세요. 아래와 같이 기기가 연결을 시작합니다.

    ![단일 SIM 모델의 SIM 카드 연결 중 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_connecting.png){class="glboxshadow"}

    자동으로 연결되지 않으면 **Connect** 버튼이 있는 경우 클릭하세요.

    SIM 카드가 감지되지 않으면 라우터를 다시 시작하여 감지되는지 확인하세요.

3. 셀룰러 네트워크에 연결되면 페이지에 네트워크 세부 정보와 함께 녹색 점이 표시되어 연결 성공을 나타냅니다.

    ![단일 SIM 모델의 SIM 카드 연결 완료 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_connected.png){class="glboxshadow"}

자동 설정에 실패하면 [수동 설정](#manual-setup-single-sim)을 시도하세요.

### 수동 설정 {#manual-setup-single-sim}

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동한 다음 **SIM Card Settings**를 클릭하세요.

![SIM 카드 설정 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_settings_1.png){class="glboxshadow"}

현재 SIM 카드의 셀룰러 설정을 확인하거나 수정할 수 있습니다.

**참고**: 일부 SIM 카드는 특정 APN이 필요할 수 있습니다. SIM 카드가 네트워크에 등록되지 않으면 이동통신사에 문의하여 제한 사항이 있는지 확인하세요. 필요한 경우 라우터에 올바른 APN을 설정하세요.

변경 사항을 적용하면 다시 연결됩니다.

![단일 SIM 모델의 SIM 카드 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_settings_2.png){class="glboxshadow"}

- **APN**: APN (Access Point Name)은 셀룰러 네트워크 연결에 필요한 게이트웨이 매개변수입니다. 라우터가 이동통신사에서 제공하는 인터넷에 연결할 수 있도록 합니다. 기본 APN을 사용하거나 이동통신사에서 제공하는 사용자 지정 APN을 설정할 수 있습니다.

- **Protocol**: 셀룰러 통신 프로토콜입니다(예: 3G, QMI, QCM). 일반적으로 자동으로 감지되며, 모뎀 및 이동통신사의 요구 사항에 맞게 변경할 수 있습니다.

- **Port**: 셀룰러 모뎀과 통신하는 데 사용하는 직렬 포트입니다. 일반적으로 자동으로 감지되며 수동으로 조정할 필요가 없습니다.

- **TTL**: TTL (Time To Live)은 패킷이 네트워크에서 유지될 수 있는 최대 시간을 정의합니다. 기본적으로 라우터는 클라이언트 기기에서 수신한 패킷의 TTL을 1만큼 줄인 후 전달합니다. TTL 설정은 IPv4에만 적용됩니다.

    **참고**: TTL을 재정의하거나 스푸핑해야 하는 경우 여기에 고정값을 설정하세요. 대부분의 모델에서는 자동 감소를 보정하기 위해 원하는 실제 적용 TTL에 1을 더한 값을 입력하세요. Mudi 7 (GL‑E5800)은 입력한 값을 변경 없이 적용합니다.

- **HL**: IPv6에서 HL (Hop Limit)은 네트워크 내 데이터 패킷의 전송 홉 수를 제한하며, IPv4의 TTL과 같은 역할을 합니다.

- **MTU**: 기본 MTU 값은 1500바이트입니다.

- **Authentication**: 이동통신사에서 요구하는 인증 방식을 선택하세요(예: NONE, PAP, CHAP). 자격 증명이 필요하지 않으면 일반적으로 NONE으로 설정합니다.

- **Band Masking**: 라우터가 특정 대역을 차단하거나 특정 셀룰러 대역만 사용하도록 하려면 Band Masking을 활성화할 수 있습니다. 자세한 내용은 [여기](#band-masking)를 클릭하세요.

## 듀얼 SIM 모델 설정 {#setup-for-dual-sim-models}

다음 단계는 듀얼 SIM 카드를 지원하는 셀룰러 모뎀이 내장된 모델에 적용됩니다. 화면은 단일 SIM 모델과 약간 다를 수 있습니다.

여기서는 **GL-X3000 (Spitz AX)**를 예로 사용합니다. 이 모델은 듀얼 SIM, 단일 대기 방식을 지원합니다. 즉, 셀룰러 액세스를 위해 SIM 카드 두 개를 장착할 수 있지만 한 번에 하나의 SIM 카드만 활성화할 수 있습니다. 두 SIM 카드 간에 수동으로 전환할 수 있습니다.

먼저 라우터의 전원을 끄고, 개통된 SIM 카드를 슬롯에 삽입한 다음 전원을 켜는 것을 권장합니다. 라우터가 부팅된 후 SIM 카드를 삽입하면 웹 관리 패널이 자동으로 업데이트되지 않을 수 있습니다. 이 경우 페이지를 새로 고치거나 라우터를 다시 시작하세요.

### 자동 설정 {#auto-setup_1}

라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Cellular**로 이동하세요.

1. SIM 카드가 삽입되어 있지 않으면 페이지에 "Your SIM card has not been detected"라는 메시지가 표시됩니다.

    ![SIM 카드 미감지 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/no_sim.png){class="glboxshadow"}

2. SIM 카드가 삽입되면 페이지가 다음과 같이 표시됩니다. **Connect**를 클릭하세요.

    ![셀룰러 연결 전 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/cellular_unconnected.png){class="glboxshadow"}

    SIM 카드가 감지되지 않으면 라우터를 다시 시작하여 감지되는지 확인하세요.

3. 셀룰러 네트워크에 연결되면 페이지에 네트워크 세부 정보와 함께 녹색 점이 표시되어 연결 성공을 나타냅니다.

    ![셀룰러 연결 완료 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/cellular_connected.png){class="glboxshadow"}

4. **View More Information**을 클릭하면 모뎀 세부 정보, SIM 카드 세부 정보, 인터넷 세부 정보, 셀룰러 신호를 비롯한 추가 셀룰러 정보가 표시됩니다.

    ![추가 정보 보기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/view_more_info.png){class="glboxshadow"}

    ![셀룰러 세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/cellular_info.jpg){class="glboxshadow gl-90-desktop"}

자동 설정에 실패하면 [수동 설정](#manual-setup-dual-sim)을 시도하세요.

### 수동 설정 {#manual-setup-dual-sim}

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동한 다음 **SIM Card Settings**를 클릭하세요.

![SIM 카드 설정 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/sim_card_settings_1.png){class="glboxshadow"}

현재 SIM 카드의 셀룰러 설정을 확인하거나 수정할 수 있습니다.

**참고**: 일부 SIM 카드는 특정 APN이 필요할 수 있습니다. SIM 카드가 네트워크에 등록되지 않으면 이동통신사에 문의하여 제한 사항이 있는지 확인하세요. 필요한 경우 라우터에 올바른 APN을 설정하세요.

변경 사항을 적용하면 다시 연결됩니다.

![듀얼 SIM 모델의 SIM 카드 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/sim_card_settings_2.png){class="glboxshadow"}

- **APN**: APN (Access Point Name)은 셀룰러 네트워크 연결에 필요한 게이트웨이 매개변수입니다. 라우터가 이동통신사에서 제공하는 인터넷에 연결할 수 있도록 합니다. 기본 APN을 사용하거나 이동통신사에서 제공하는 사용자 지정 APN을 설정할 수 있습니다.

- **Protocol**: 모뎀과 이동통신사에 따라 자동으로 감지되는 셀룰러 통신 프로토콜입니다(예: QMI, QCM).

- **Port**: 셀룰러 모뎀과 통신하기 위해 자동으로 감지되는 직렬 포트입니다.

- **TTL**: TTL (Time To Live)은 패킷이 네트워크에서 유지될 수 있는 최대 시간을 정의합니다. 기본적으로 라우터는 클라이언트 기기에서 수신한 패킷의 TTL을 1만큼 줄인 후 전달합니다. TTL 설정은 IPv4에만 적용됩니다.

    **참고**: TTL을 재정의하거나 스푸핑해야 하는 경우 여기에 고정값을 설정하세요. 대부분의 모델에서는 자동 감소를 보정하기 위해 원하는 실제 적용 TTL에 1을 더한 값을 입력하세요. Mudi 7 (GL‑E5800)은 입력한 값을 변경 없이 적용합니다.

- **HL**: IPv6에서 HL (Hop Limit)은 네트워크 내 데이터 패킷의 전송 홉 수를 제한하며, IPv4의 TTL과 같은 역할을 합니다.

- **MTU**: 기본 MTU 값은 1500바이트입니다.

- **Authentication**: 이동통신사에서 요구하는 인증 방식을 선택하세요(예: NONE, PAP, CHAP). 자격 증명이 필요하지 않으면 일반적으로 NONE으로 설정합니다.

- **Band Masking**: 라우터가 특정 대역을 차단하거나 특정 셀룰러 대역만 사용하도록 하려면 Band Masking을 활성화할 수 있습니다. 자세한 내용은 [여기](#band-masking)를 클릭하세요.

### SIM 카드 슬롯 설정 {#sim-card-slot-settings}

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동한 다음 **SIM Card Switch**를 클릭하세요.

![SIM 카드 전환 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/slot_settings_0.png){class="glboxshadow"}

자동 전환 버튼, 활성 SIM 카드, ICCID 및 이동통신사가 표시됩니다.

![SIM 카드 슬롯 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/slot_settings_1.png){class="glboxshadow"}

SIM 카드 두 개가 삽입되어 있으면 **Auto Switch**를 활성화할 수 있습니다.

![SIM 카드 자동 전환 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/slot_settings_2.png){class="glboxshadow"}

- **Auto Switch**: SIM 1과 SIM 2 간 자동 전환을 활성화합니다. SIM 자동 전환의 네트워크 감지 방식은 Multi-WAN 페이지에서 설정한 방식과 같습니다.

- **Preferred SIM Card Slot**: 우선 사용할 SIM 카드를 SIM 1 또는 SIM 2로 설정하세요.

- **Failover Interval**: 5분부터 24시간까지 설정할 수 있습니다.

    장애 조치 후에도 인터넷 연결을 사용할 수 없으면 기기는 우선 SIM 슬롯으로 다시 전환하고, 이 간격만큼 기다린 후 장애 조치를 다시 시도합니다.

    이 옵션은 우선 SIM 카드와 백업 SIM 카드 모두 신호가 없는 경우에 적용됩니다. 기기는 두 SIM 카드 중 하나가 유효한 신호를 수신할 때까지 SIM 카드 간 전환을 반복합니다.

    ![장애 조치 간격](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/sim_failover_interval.png){class="glboxshadow"}

- **Checking Preferred Slot Status Scheduled**

    활성화하면 기기가 매일 설정된 시간에 우선 SIM 슬롯을 확인하고, 우선 SIM의 인터넷 액세스가 복구된 경우 다시 전환을 시도합니다.

    이를 통해 백업 SIM의 과도한 데이터 사용을 방지합니다. 우선 SIM에 여전히 신호가 없으면 기기는 백업 SIM을 계속 사용합니다.

    ![우선 슬롯 상태 예약 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/check_preferred_slot_status.png){class="glboxshadow"}

**참고**: Auto Switch 기능은 다른 SIM 카드로 즉시 전환하지 않습니다. 먼저 기기가 현재 SIM으로 인터넷에 액세스할 수 없는지 확인하는 데 시간이 필요합니다. 또한 다른 SIM은 대기 모드가 아니므로 활성화하는 데 시간이 필요합니다.

## USB 모뎀 설정 {#setup-for-usb-modem}

다음 단계는 내장 SIM 카드 슬롯이 없지만 USB 포트를 통해 외부 USB 모뎀에 연결할 수 있는 모델에 적용됩니다.

여기서는 **GL-MT3000 (Beryl AX)**와 외부 USB 모뎀 **SIMPoYo uFi**를 예로 사용합니다.

**시작하기 전에**:

1. 라우터에 전원 어댑터가 함께 제공된 경우 해당 어댑터를 사용하세요. 그렇지 않으면 라우터에 지정된 입력 전압과 일치하고 필요한 정격 전류 이상을 공급하는 어댑터를 사용하세요. DC 배럴 커넥터의 경우 플러그의 크기와 극성도 일치해야 합니다. 그렇지 않으면 라우터가 USB 포트를 통해 충분한 전원을 공급하지 못해 USB 모뎀 연결이 실패하거나 불안정해질 수 있습니다.

2. 먼저 라우터의 전원을 끄고, 개통된 SIM 카드를 USB 모뎀에 삽입한 다음 모뎀을 라우터의 USB 포트에 연결하고 라우터의 전원을 켜는 것을 권장합니다. 라우터가 부팅된 후 USB 모뎀을 연결하면 웹 관리 패널이 자동으로 업데이트되지 않을 수 있습니다. 이 경우 페이지를 새로 고치거나 라우터를 다시 시작하세요.

### 빠른 설정 {#quick-setup}

1. 먼저 라우터의 전원을 끄세요. SIM 카드를 USB 모뎀에 삽입하고, 모뎀을 라우터의 USB 포트에 연결한 다음 라우터의 전원을 켜세요.

2. 라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Tethering**으로 이동한 다음 **Connect**를 클릭하세요.

    ![USB 모뎀 연결 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_1.png){class="glboxshadow"}

    고급 설정(예: TTL, HL, MTU)이 필요하면 **Advanced**를 클릭하여 설정을 조정한 다음 **Connect**를 클릭하세요.

    ![USB 모뎀 고급 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_2.png){class="glboxshadow"}

    연결이 시작됩니다.

    ![USB 모뎀 연결 중](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_3.png){class="glboxshadow"}

3. 연결되면 페이지에 네트워크 세부 정보와 함께 녹색 점이 표시되어 연결 성공을 나타냅니다.

    ![USB 모뎀 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_4.png){class="glboxshadow"}

    **참고:** 초기 설정 후 USB 모뎀이 연결된 상태에서 라우터를 다시 시작하거나 모뎀을 분리했다가 다시 연결하면 모뎀이 자동으로 인식되며, 연결 버튼을 다시 클릭하지 않아도 네트워크에 연결됩니다.

### 호환 모뎀 {#compatible-modems}

다음은 이전에 테스트한 지원 모뎀 목록입니다.

**SIMPoYo uFi**는 어디서나 빠르고 안정적으로 연결할 수 있도록 설계된, Wi-Fi 핫스팟 기능이 있는 소형 플러그 앤 플레이 USB 동글입니다. 대부분의 GL.iNet 라우터뿐 아니라 노트북, 보조 배터리, 차량 USB 포트 및 기타 USB 전원과도 원활하게 작동합니다. 영국 및 유럽 34개국에서 30일 동안 사용할 수 있는 무료 데이터 10GB가 제공됩니다.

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

- **QMI**: 이 모뎀은 QMI 모드를 지원합니다. SIM 카드 설정에서 셀룰러 통신 프로토콜로 QMI를, 직렬 포트로 **/dev/cdc-wdm0**을 선택하세요.

- **Host-less**: 이 모뎀은 테더링 모드를 지원합니다. 라우터의 Cellular 인터페이스가 아닌 Tethering 인터페이스에서 연결을 관리하세요.

## 트래픽 통계 {#traffic-statistics}

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동한 다음 **Data Used**를 클릭하세요.

![트래픽 통계 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_0.png){class="glboxshadow"}

트래픽 통계 페이지로 이동합니다. 이 페이지에는 SIM 카드의 데이터 사용량이 표시되며 데이터 한도 설정이 제공됩니다.

![트래픽 통계 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_1.png){class="glboxshadow"}

Data Used가 Data Cap Amount를 초과하면 **Data Cap Amount** 또는 **Data Used**를 수동으로 수정하세요. 그렇지 않으면 네트워크 연결이 끊기거나 SIM 카드가 자동으로 전환될 수 있습니다(듀얼 SIM 모델).

- **데이터 사용량 수정**

    SIM 1/2 Data Used 오른쪽의 **Modify**를 클릭하세요.

    ![데이터 사용량 수정 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_2.jpg){class="glboxshadow"}

    그런 다음 데이터 사용량을 수정하거나 초기화할 수 있습니다.

    ![데이터 사용량 수정 또는 초기화](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_3_new.png){class="glboxshadow"}

- **SIM 데이터 한도 설정**

    SIM 데이터 한도를 설정하려면 먼저 **Save data when power off**를 활성화하세요. 이 설정을 사용하면 기기의 전원이 꺼진 후에도 데이터를 저장할 수 있습니다.

    ![전원 종료 시 데이터 저장 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_4.png){class="glboxshadow"}

    그런 다음 SIM 1 또는 SIM 2의 Limit Settings를 활성화하세요.

    ![SIM 데이터 한도 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_5.jpg){class="glboxshadow"}

듀얼 SIM 모델에서는 **SIM Card Slot Auto Switch**도 함께 활성화하는 것을 권장합니다. SIM 1의 Data Cap Amount가 설정되어 있고 SIM Card Slot Auto Switch가 활성화되어 있으면, SIM 1의 데이터 사용량이 Data Cap Amount를 초과할 때 자동으로 SIM 2로 전환되고 SIM 1은 비활성화됩니다.

## 신호 이력 {#historical-signal-record}

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동한 다음 **Historical Signal Record**를 클릭하세요.

![신호 이력 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_0.png){class="glboxshadow"}

여기에서 셀룰러 연결 품질을 확인할 수 있습니다. 신호가 약하면 더 나은 신호를 수신할 수 있도록 기지국을 전환해 보세요.

![신호 이력 화면 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_1.png){class="glboxshadow"}

![신호 이력 화면 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_2.png){class="glboxshadow"}

오른쪽 위에서 시간 범위를 선택하여 신호 강도 이력을 확인하세요.

![신호 이력 시간 범위 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_3.png){class="glboxshadow"}

## 대역 마스킹 {#band-masking}

대역 마스킹을 사용하면 특정 대역을 차단하거나 선호하는 셀룰러 대역만 사용하여 약한 셀룰러 신호를 개선할 수 있습니다.

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular** -> **SIM Card Settings**로 이동하고 **Enable Band Masking**을 켜세요.

![단일 SIM 모델의 대역 마스킹 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_band_masking.png){class="glboxshadow"}

**Masking Mode**를 선택한 다음(Block 또는 Open), LTE Bands, 5G NSA Bands 및 5G SA Bands를 선택하세요.

## SMS {#sms}

[SMS](../tutorials/sms.md)를 참고하세요.

## SMS 전달 {#sms-forwarding}

[SMS 전달](../tutorials/sms_forwarding.md)을 참고하세요.

## 기지국 고정 {#lock-tower}

!!! note "지원 모델"

    - GL-E5800 (Mudi 7)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-X2000 (Spitz Plus)*

    *GL-X2000 (Spitz Plus)는 펌웨어 v4.7 이상에서 이 기능을 지원합니다.

품질이 좋은 신호를 수신하고 안정적인 셀룰러 연결을 유지하려면 기지국 고정을 시도할 수 있습니다.

**참고:** 고정한 기지국은 이동통신사와 기기가 지원하는 주파수 대역과 일치해야 합니다. 그렇지 않으면 연결에 실패할 수 있습니다.

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동하세요. 오른쪽 위의 점 3개 아이콘을 클릭한 다음 **Lock Tower**를 선택하세요.

![기지국 고정 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_0.png){class="glboxshadow"}

**Scan**을 클릭하여 셀룰러 기지국 검색을 시작하세요. 몇 분 정도 걸립니다. 검색 중에는 페이지를 새로 고치지 마세요.

![셀룰러 기지국 검색](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_1.png){class="glboxshadow"}

사용 가능한 기지국이 표시됩니다.

![사용 가능한 기지국 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_2.png){class="glboxshadow"}

기지국을 클릭하여 세부 정보를 확인하고 해당 기지국으로 고정하세요.

![기지국 세부 정보 및 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_3.png){class="glboxshadow"}

**참고**:

1. Cellular 인터페이스가 활성화되어 있으면 기기가 모든 기지국을 검색하지 못할 수 있습니다.

2. 고정한 기지국이 셀룰러 설정의 대역 마스킹 또는 APN 매개변수와 일치하지 않으면 라우터가 셀룰러 네트워크에 연결할 수 없습니다.

3. 기지국을 고정한 후 라우터를 다른 위치로 이동하더라도 재부팅하면 고정된 기지국에 다시 연결을 시도합니다. 이로 인해 새 위치에서 라우터가 셀룰러 네트워크에 자동으로 연결되지 않을 수 있습니다. 이 경우 현재 기지국의 고정을 해제하거나 새 기지국으로 수동 고정해야 합니다.

## 이동통신사 고정 {#lock-operator}

!!! note "지원 모델"

    - GL-E5800 (Mudi 7)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-X2000 (Spitz Plus)*

    *GL-X2000 (Spitz Plus)는 펌웨어 v4.8 이상에서 이 기능을 지원합니다.

특정 이동통신사로 고정하면 라우터는 해당 통신사의 네트워크만 사용하므로 안정적인 연결을 유지하고 의도하지 않은 로밍 요금을 방지할 수 있습니다. 특히 기기가 해외 네트워크에 연결될 수 있는 국경 지역에서 유용합니다.

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동하세요. 오른쪽 위의 점 3개 아이콘을 클릭한 다음 **Lock Operator**를 선택하세요.

![이동통신사 고정 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_operator_0.png){class="glboxshadow"}

다음 세 가지 고정 모드가 있습니다.

- **Auto**: 사용 가능한 이동통신사 네트워크에 자동으로 연결합니다.
- **Manual**: 특정 이동통신사로 수동 고정합니다.
- **Manual-Auto**: 수동 고정에 실패하면 사용 가능한 이동통신사 네트워크로 자동 전환합니다.

![이동통신사 고정 모드](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_operator_1.png){class="glboxshadow"}

## 모뎀 AT 명령 {#modem-at-command}

모뎀 AT 명령은 셀룰러 모뎀과 통신하는 데 사용하는 표준 명령입니다. 이 기능으로 명령을 전송하고 모뎀 상태를 확인할 수 있습니다.

라우터의 웹 관리 패널에서 **INTERNET** -> **Cellular**로 이동하세요. 오른쪽 위의 점 3개 아이콘을 클릭한 다음 **Modem AT Command**를 선택하세요.

![모뎀 AT 명령 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_0.jpg){class="glboxshadow"}

AT Command 페이지로 이동합니다.

![AT 명령 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_1.png){class="glboxshadow"}

Shortcut이 **Manual command**로 설정되어 있으면 AT Command 필드에 원하는 명령을 입력할 수 있습니다.

Shortcut 드롭다운을 클릭하여 **미리 설정된 명령** 목록에서 선택할 수도 있습니다.

![미리 설정된 AT 명령 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_2.png){class="glboxshadow"}

다음 명령이 사전 설정으로 제공됩니다.

* Request IMEI
* Request QCCID
* Request IMSI
* Check Signal Quality
* Reset modem
* Operator Names
* Request SIM card status

여기서는 예로 "Request IMEI"를 선택합니다. "Send"를 클릭하면 아래와 같이 결과가 표시됩니다.

![AT 명령 실행 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_3.png){class="glboxshadow"}

오른쪽 아래의 **Export Debug Info**를 클릭하면 .json 파일을 다운로드할 수 있습니다.

![디버그 정보 내보내기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_4.png){class="glboxshadow"}

## 문제 해결 {#troubleshooting}

셀룰러 연결을 설정할 수 없으면 아래에서 해당 오류 메시지를 클릭하여 해결 방법을 확인하세요.

??? note "No SIM / Your SIM card has not been detected"

    ![SIM 카드 미감지 오류](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/no_sim.png){class="glboxshadow"}

    다음 방법으로 문제를 해결해 보세요.

    1. 페이지를 새로 고치고 몇 분 기다린 후 SIM 카드가 감지되는지 확인하세요.

    2. SIM 카드가 올바르게 장착되어 있는지 확인하세요. SIM 카드의 홈을 카드 슬롯의 해당 표시에 맞춰 삽입 방향이 올바른지 확인하세요.

    3. 라우터의 전원을 끄고 SIM 카드를 분리했다가 다시 삽입한 다음 라우터의 전원을 켜세요.

    4. 다른 SIM 카드가 있으면 사용해 보세요.

    문제가 계속되면 로그를 다운로드하여 [support@gl-inet.com](mailto:support@gl-inet.com)으로 보내세요.

??? note "SIM card not registered / The interface is connected, but the Internet can't be accessed"

    이 문제에는 다음 두 가지 오류 메시지가 있습니다.

    - **SIM card not registered**

        ![SIM 카드 네트워크 등록 실패](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/sim_not_registered.png){class="glboxshadow"}

    - **The interface is connected, but the Internet can't be accessed**

        ![연결되었으나 인터넷에 액세스할 수 없음](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/connected_no_internet.png){class="glboxshadow"}

    다음 방법으로 문제를 해결해 보세요.

    1. 페이지를 새로 고치고 몇 분 기다린 후 오류가 사라지는지 확인하세요.

    2. **Disconnect**/**Abort**를 클릭한 다음 **Connect**를 클릭하여 다시 연결해 보세요.

    3. 라우터를 다시 시작하세요.

    4. SIM 카드의 상태를 확인하고 개통되어 있는지 확인하세요. SIM 카드를 스마트폰에 삽입하여 활성 모바일 데이터 요금제로 인터넷에 정상적으로 액세스할 수 있는지 테스트하거나, 이동통신사에 문의하여 확인하세요.

    5. 일부 이동통신사는 네트워크 연결에 3G 프로토콜을 요구할 수 있습니다. **SIM Card Settings** -> **Protocol**로 이동하여 **3G**를 선택한 다음 **Apply**를 클릭하세요.

        ![SIM 카드 프로토콜 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/sim_settings_protocol.png){class="glboxshadow gl-80-desktop"}

        기기가 자동으로 다시 연결됩니다. 몇 분 기다린 후 연결에 성공했는지 확인하세요.

        ![셀룰러 다시 연결 중](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/connecting.png){class="glboxshadow"}

        연결에 성공하면 페이지가 다음과 같이 표시됩니다.

        ![셀룰러 다시 연결 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/connected.png){class="glboxshadow"}

    6. 일부 SIM 카드에는 특별한 사용 제한이 있을 수 있습니다(예: 특정 APN 필요). SIM 카드가 네트워크에 등록되지 않으면 이동통신사에 문의하여 제한 사항이 있는지 확인하세요.

        필요한 경우 **SIM Card Settings** -> **APN**으로 이동하여 라우터에 올바른 APN을 설정한 다음 **Apply**를 클릭하세요.

        ![SIM 카드 APN 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/sim_settings_apn.png){class="glboxshadow gl-80-desktop"}

    7. **View More Information**을 클릭하여 셀룰러 신호 강도를 확인하세요. 신호가 약하면 안테나가 올바르게 설치되어 있는지 확인하세요. 더 나은 신호를 수신할 수 있도록 라우터를 장애물이 없는 개방된 장소로 옮기세요.

        ![셀룰러 신호 강도](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/cells_info.png){class="glboxshadow gl-80-desktop"}

    8. **Band Masking** 또는 **Lock Tower**가 활성화되어 있는지 확인하세요. 활성화되어 있으면 해당 기능을 비활성화하고 다시 연결해 보세요.

    문제가 계속되면 로그를 다운로드하여 [support@gl-inet.com](mailto:support@gl-inet.com)으로 보내세요.

## IoT 인증 {#iot-certification}

### AT&T 인증 {#att-certification}

[AT&T 기기 인증](https://iotdevices.att.com/certified-devices.aspx#) 링크를 클릭하고 기기 이름을 입력하면 해당 기기를 찾을 수 있습니다.

![AT&T 기기 인증 검색](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/at&t_certification.png){class="glboxshadow"}

![AT&T 기기 인증 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/at&t_certification_2.png){class="glboxshadow"}

### T-Mobile 인증 {#t-mobile-certification}

[T-Mobile 기기 인증](https://www.t-mobile.com/business/solutions/iot/device-certification){target="_blank"} 링크를 클릭하고 **Filter**에서 5G를 선택하면 해당 기기를 찾을 수 있습니다.

![T-Mobile 기기 인증](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/t-mobile_certification.png){class="glboxshadow"}


---

관련 문서

- [인터넷 페이지](internet.md)
- [각 인터넷 접속 방식의 우선순위는 어떻게 설정하나요?](multi-wan.md)
- [여러 인터넷 접속 방식을 동시에 사용할 때 부하 분산은 어떻게 설정하나요?](multi-wan.md)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
