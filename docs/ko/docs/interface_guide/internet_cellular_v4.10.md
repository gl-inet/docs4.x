# 셀룰러로 인터넷에 연결하기 (v4.10) {#connect-to-the-internet-via-cellular-v410}

이 페이지의 내용은 펌웨어 v4.10 이상에 적용됩니다. 기기에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택기에서 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.10 이상" markdown="1">

- [펌웨어 v4.8 - v4.9](internet_cellular.md)
- [펌웨어 v4.7 이하](internet_cellular_v4.7.md)

</div>

---

대부분의 GL.iNet 라우터는 셀룰러 연결을 지원합니다. 이 가이드에서는 다음 두 유형의 라우터에서 셀룰러에 연결하는 방법을 설명합니다.

1. **셀룰러 라우터**

    GL.iNet 셀룰러 라우터에는 4G/5G 모듈과 SIM 카드 슬롯 1개 또는 2개가 내장되어 있습니다. Spitz AX (GL-X3000)와 Mudi 7 (GL-E5800)이 이에 해당합니다. 웹 관리 패널의 셀룰러 설정은 모델과 펌웨어 버전에 따라 약간 다를 수 있습니다. 이러한 모델의 셀룰러 연결 설정 방법은 [셀룰러 라우터](#cellular-routers)를 참고하세요.

2. **비셀룰러 라우터**

    비셀룰러 라우터는 가정용/여행용/미니 라우터와 보안 게이트웨이 등을 의미합니다. 일반적으로 USB 포트가 있어 USB 동글(별도 구매)을 연결하여 셀룰러 연결을 사용할 수 있습니다. 이러한 모델의 셀룰러 연결 설정 방법은 [비셀룰러 라우터](#non-cellular-routers)를 참고하세요.

**참고:** 일부 SIM 카드는 처음 사용하기 전에 활성화해야 합니다. 호환성을 확보하려면 라우터에 삽입하기 전에 스마트폰에서 SIM 카드를 활성화하세요.

## 셀룰러 라우터 {#cellular-routers}

이 섹션에서는 **Mudi 7 (GL-E5800)**을 예로 들어 셀룰러 설정 단계와 관련 기능을 설명합니다.

Mudi 7에는 eSIM과 Nano-SIM 슬롯 2개가 내장되어 있으며 듀얼 SIM 듀얼 대기를 지원합니다. 따라서 웹 관리 패널이 다른 셀룰러 라우터, 특히 SIM 슬롯이 하나인 모델과 약간 다를 수 있습니다.

### 네트워크 설정 {#network-setup}

라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Cellular**로 이동하세요.

1. SIM 카드가 삽입되어 있지 않으면 페이지에 "Your SIM card has not been detected"가 표시됩니다.

    ![SIM 카드 없음](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/nosim.png){class="glboxshadow"}

2. SIM 카드를 삽입하면 라우터가 자동으로 연결을 시작합니다. 연결되면 페이지에 SIM 통신사, 신호 강도, 대역, 데이터 사용량 및 추가 옵션이 표시됩니다.

    ![SIM 활성화됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/sim1_active.png){class="glboxshadow"}

    SIM 카드가 감지되지 않으면 라우터에 다시 삽입하거나 라우터를 다시 시작한 후 재시도하세요.

3. 네트워크 세부 정보를 확인하려면 **Details & Configuration**을 클릭하세요.

    ![세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/details.png){class="glboxshadow"}

    **Network Information**에서 SIM Operator, Phone Number, ICCID, APN, Max Bit Rate, IPv4 Address 및 IPv4 DNS Server를 확인할 수 있습니다.

    ![네트워크 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/network_info.png){class="glboxshadow"}

    !!! note "Max Bit Rate (AMBR)란?"

        Max Bit Rate (AMBR)는 Aggregate Maximum Bit Rate(총 최대 비트 전송률)를 의미합니다. 통신사에서 제공하는 모든 비GBR 베어러의 합산 비트 전송률 상한을 정의합니다. 이 매개변수는 이동통신사가 설정합니다.

4. 네트워크를 수동으로 설정하려면 **Details & Configuration**을 클릭하세요.

    ![세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/details.png){class="glboxshadow"}

    **Network Settings**에서 APN 등의 네트워크 매개변수를 설정할 수 있습니다.

    ![네트워크 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/network_settings_advanced.png){class="glboxshadow"}

    - **APN**: APN 설정은 일반적으로 SIM 카드에서 자동으로 가져옵니다. 일부 SIM 카드는 특정 APN이 필요합니다. 올바른 APN을 모르면 통신사에 문의하세요.

    - **IP Type**: 자동으로 감지됩니다. IP 유형을 IPv4, IPv6 또는 둘 다로 지정할 수 있습니다. 선택한 옵션이 SIM 카드에서 지원하는 IP 유형과 일치하는지 확인하세요. SIM 카드가 현재 IP 유형을 지원하지 않거나, 여기에서 IPv6를 선택했지만 라우터에서 IPv6가 비활성화되어 있으면 접속 문제가 발생할 수 있습니다.

    - **International Data Roaming**: 해외여행 중 데이터를 쉽게 사용할 수 있도록 기본적으로 활성화되어 있습니다. 필요하지 않거나 통신사의 높은 로밍 요금이 발생하는 것을 방지하려면 이 기능을 비활성화할 수 있습니다.

    - **TTL**: 일부 ISP는 TTL 값을 읽어 SIM 카드가 라우터에서 사용되는지 판단합니다. SIM 카드를 라우터에서 사용할 수 없으면 TTL을 64 및 128 이외의 값(예: 65)으로 설정해 볼 수 있습니다.

    - **HL**: IPv6에서 HL(Hop Limit) 필드는 네트워크 내 데이터 패킷의 전송 홉 수를 제한하는 데 사용되며, IPv4의 TTL에 해당합니다.

    - **MTU**: 사용 환경에 맞게 MTU 값을 설정하세요. 잘못 설정하면 인터넷 연결이 끊어질 수 있습니다. MTU를 변경한 경우 적용하려면 기기를 재부팅하세요.

    - **Authentication**: 자격 증명이 필요하지 않으면 일반적으로 NONE으로 설정합니다. 인증을 PAP, CHAP 또는 PAP/CHAP로 설정할 수 있습니다.

### 트래픽 통계 {#traffic-statistics}

트래픽 통계를 확인하려면 **Data Usage**를 클릭하세요.

![트래픽 통계 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/traffic_statistics1.png){class="glboxshadow"}

SIM의 데이터 한도(Data Cap Amount)를 설정하거나 SIM 데이터 사용량을 주기적으로 초기화하는 일정을 설정하려면 **SIM Limit Settings**를 활성화하세요.

![트래픽 통계 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/traffic_statistics2.jpg){class="glboxshadow"}

Data Cap Amount, Data Reset Period, Start Day 및 Start Hour를 설정한 다음 **Apply**를 클릭하세요.

![트래픽 통계 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/traffic_statistics3.png){class="glboxshadow"}

**참고**:

1. Data Used가 Data Cap Amount를 초과하면 Data Cap Amount 또는 Data Used를 수정하세요. 그렇지 않으면 네트워크 연결이 끊어지거나 라우터가 다른 SIM으로 전환될 수 있습니다([SIM 장애 조치](#sim-failover)가 활성화된 경우에만 해당).

2. SIM 1의 Data Cap Amount가 설정되어 있고 SIM Auto Switch가 활성화되어 있으면, SIM 1의 데이터 사용량이 Data Cap Amount를 초과할 때 자동으로 SIM 2로 전환되며 SIM 1은 비활성화됩니다.

3. Start Day: 선택할 수 있는 최대 일수는 현재 월의 실제 마지막 날짜에 따라 결정됩니다.

### 셀룰러 세부 정보 {#cellular-details}

셀룰러 세부 정보를 확인하려면 **Details & Configuration**을 클릭하세요.

![세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/details.png){class="glboxshadow"}

**Cellular Information**에서 Network Type, TAC, Cell ID, Band 및 Signal History를 확인할 수 있습니다.

![셀룰러 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/cellular_info.png){class="glboxshadow"}

- **Network Type**: 자동으로 감지됩니다. 직접 지정하려면 **Cellular Settings** 탭으로 전환하고 드롭다운 목록에서 네트워크 유형을 선택하세요.

    ![네트워크 유형 지정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/specify_network_type.png){class="glboxshadow"}

    더 빠른 속도를 원하면 5G(5G 신호 필요)를, 안정성을 원하면 4G를 선택하세요.

    기지국을 고정하면 네트워크 유형이 고정되어 변경할 수 없습니다.

- **TAC**: Tracking Area Code의 약자로, 셀룰러 네트워크 내 이동성 관리를 위한 추적 영역을 나타내는 네트워크 할당 식별자입니다. 셀룰러 기지국에서 자동으로 감지됩니다.

- **Cell ID**: 개별 셀룰러 기지국 셀을 구분하는 고유 식별자입니다. 이 값도 셀룰러 기지국에서 자동으로 감지됩니다.

- **Band Information**: 클릭하면 셀룰러 대역과 관련된 추가 매개변수를 확인할 수 있습니다.

    ![대역 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/band_info.png){class="glboxshadow"}

- **Signal History**: 클릭하면 신호 강도 이력을 확인할 수 있습니다. 이를 사용하여 셀룰러 연결 품질을 모니터링할 수 있습니다.

    ![신호 이력](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/signal_history.png){class="glboxshadow"}

### 대역 마스킹 {#band-masking}

대역 마스킹을 사용하면 특정 셀룰러 대역을 사용하여 셀룰러 신호를 개선할 수 있습니다.

대역 마스킹을 활성화하려면 **Details & Configuration**을 클릭하세요.

![세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/details.png){class="glboxshadow"}

**Cellular Settings**에서 **Band Masking**을 활성화하고 사용할 대역을 선택한 다음 **Apply**를 클릭하세요.

![대역 마스킹](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/band_masking.png){class="glboxshadow"}

### 통신사 고정 {#lock-operator}

!!! note "지원 모델"

    - GL-E5800 (Mudi 7)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-X2000 (Spitz Plus)*

    *GL-X2000 (Spitz Plus)는 펌웨어 v4.8 이상에서 이 기능을 지원합니다.

특정 이동통신사로 고정하면 라우터가 해당 통신사의 네트워크만 사용하므로 연결을 안정적으로 유지하고 의도하지 않은 로밍 요금을 방지할 수 있습니다. 특히 기기가 외국 네트워크에 연결될 수 있는 국경 지역에서 유용합니다.

통신사를 고정하려면 **Details & Configuration**을 클릭하세요.

![세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/details.png){class="glboxshadow"}

**Cellular Settings**에서 **Lock Operator**를 클릭하세요.

![통신사 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_operator1.png){class="glboxshadow"}

네트워크를 검색하기 전에 **Lock Mode**를 선택할 수 있습니다.

![고정 모드](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_mode.png){class="glboxshadow"}

- **Manual**: 특정 통신사로 수동 고정합니다.

- **Manual-Auto**: 수동 고정에 실패하면 사용 가능한 통신사 네트워크로 자동 전환합니다.

그런 다음 **Scan Networks**를 클릭하세요.

![통신사 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_operator2.png){class="glboxshadow"}

1분 정도 기다리면 사용 가능한 통신사가 표시됩니다. 하나를 선택하고 **Lock**을 클릭하세요.

![통신사 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_operator3.png){class="glboxshadow"}

그러면 셀룰러 신호가 선택한 통신사로 고정됩니다.

![통신사 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_operator4.jpg){class="glboxshadow"}

### 기지국 고정 {#lock-tower}

!!! note "지원 모델"

    - GL-E5800 (Mudi 7)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-X2000 (Spitz Plus)*

    *GL-X2000 (Spitz Plus)는 펌웨어 v4.7 이상에서 이 기능을 지원합니다.

고품질 신호를 수신하고 안정적인 셀룰러 연결을 유지하려면 기지국 고정을 시도해 볼 수 있습니다. 단, 고정한 기지국은 통신사와 기기가 지원하는 주파수 대역과 일치해야 합니다. 그렇지 않으면 연결에 실패할 수 있습니다.

기지국을 고정하려면 **Details & Configuration**을 클릭하세요.

![세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/details.png){class="glboxshadow"}

**Cellular Settings**에서 **Lock Tower**를 클릭하세요.

![기지국 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_tower1.png){class="glboxshadow"}

팝업 창에서 **Scan Networks**를 클릭하세요.

![기지국 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_tower2.png){class="glboxshadow"}

1분 정도 기다리면 사용 가능한 기지국이 표시됩니다.

![기지국 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_tower3.png){class="glboxshadow"}

하나를 선택하여 세부 정보를 확인한 다음 **Lock**을 클릭하세요.

![기지국 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_tower4.png){class="glboxshadow"}

그러면 셀룰러 신호가 선택한 기지국으로 고정됩니다.

![기지국 고정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/lock_tower5.png){class="glboxshadow"}

**참고**:

1. Cellular 인터페이스가 활성화되어 있으면 기기가 모든 기지국을 검색하지 못할 수 있습니다.

2. 고정한 기지국이 셀룰러 설정의 대역 마스킹(활성화된 경우) 또는 APN 매개변수와 일치하지 않으면 라우터가 셀룰러 네트워크에 연결하지 못합니다.

3. 기지국을 고정한 후 라우터를 다른 위치로 옮기면 재부팅 후에도 고정한 기지국에 다시 연결을 시도합니다. 이로 인해 새 위치에서 라우터가 셀룰러 네트워크에 자동으로 연결되지 않을 수 있습니다. 이 경우 현재 기지국 고정을 해제하거나 새 기지국으로 수동 고정해야 합니다.

### SMS {#sms}

[SMS](../tutorials/sms.md)를 참고하세요.

### SMS 전달 {#sms-forwarding}

[SMS 전달](../tutorials/sms_forwarding.md)을 참고하세요.

### 비행기 모드 {#airplane-mode}

비행기 모드를 활성화하려면 오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **Airplane Mode**를 켜세요.

![설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/settings.png){class="glboxshadow"}

### 모뎀 정보 {#modem-information}

모뎀 세부 정보를 확인하려면 오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **Modem Information**을 선택하세요.

![설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/settings.png){class="glboxshadow"}

![모뎀 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/modem_info.png){class="glboxshadow"}

### SIM 장애 조치 {#sim-failover}

이 기능은 듀얼 SIM을 지원하는 셀룰러 라우터에서만 사용할 수 있습니다.

SIM 장애 조치를 사용하면 라우터가 SIM 1과 SIM 2 사이에서 자동으로 전환할 수 있습니다. 최우선 SIM의 데이터 사용량이 Data Cap Amount를 초과하거나 인터넷에 연결하지 못하면 라우터가 백업 SIM으로 전환하여 끊김 없는 네트워크 사용을 지원합니다.

SIM 장애 조치를 활성화하려면 오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **SIM Failover**를 선택하세요.

![설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/settings.png){class="glboxshadow"}

팝업 창에서 **Auto Switch**를 활성화하세요. 오른쪽 버튼을 드래그하여 SIM 우선순위를 조정할 수 있습니다.

![SIM 자동 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/sim_auto_switch.png){class="glboxshadow"}

매일 특정 시간에 라우터가 우선 SIM으로 다시 전환하도록 하려면 **Scheduled Switch to Preferred SIM**을 활성화하고 **Daily Execution Time**을 설정한 다음 **Apply**를 클릭하세요.

![SIM 장애 조치](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/sim_failover.png){class="glboxshadow"}

### AT 명령 {#at-command}

AT 명령은 셀룰러 모뎀과 통신하는 데 사용하는 표준 명령입니다. 이 기능으로 명령을 보내고 모뎀 상태를 확인할 수 있습니다.

오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **AT Command**를 선택하세요.

![설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/settings.png){class="glboxshadow"}

![AT 명령](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/atcommand.png){class="glboxshadow"}

- **Shortcut**: Shortcut이 **Manual command**로 설정되어 있으면 **AT Command** 필드에 원하는 명령을 입력하고 하단의 **Send**를 클릭하세요. 시스템이 아래 출력 상자에 결과를 표시합니다.

    상자를 클릭하고 드롭다운 목록에서 **사전 설정 명령**을 선택할 수도 있습니다.

    ![명령 바로 가기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/command_shortcut1.png){class="glboxshadow"}

    예를 들어 바로 가기에서 "Request SIM card status"를 선택하고 SIM 슬롯을 SIM1으로 선택한 다음 "Send"를 클릭하면 아래와 같은 결과를 확인할 수 있습니다.

    ![명령 바로 가기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/command_shortcut2.png){class="glboxshadow"}

- **SIM Slot**: 명령을 SIM1에 적용할지 SIM2에 적용할지 선택하세요. 사용 가능한 옵션은 셀룰러 라우터의 SIM 슬롯 수에 따라 다릅니다.

- **AT Command**: Shortcut이 "Manual command"일 때 이 필드에 원하는 명령을 입력하세요.

## 비셀룰러 라우터 {#non-cellular-routers}

다음 단계는 SIM 카드 슬롯이 내장되어 있지 않지만 USB 포트를 통해 외장 USB 모뎀(별도 구매)을 연결하여 셀룰러 연결을 사용할 수 있는 모델에 적용됩니다.

**시작하기 전에**:

1. 라우터에 포함된 전원 어댑터가 있으면 해당 어댑터를 사용하세요. 그렇지 않으면 라우터의 지정 입력 전압과 일치하고 필요한 정격 전류 이상을 공급하는 어댑터를 사용하세요. DC 배럴 커넥터의 경우 플러그 크기와 극성도 일치해야 합니다. 그렇지 않으면 라우터가 USB 포트에 충분한 전원을 공급하지 못해 USB 모뎀 연결에 실패하거나 연결이 불안정해질 수 있습니다.

2. 먼저 라우터의 전원을 끄고, 활성화된 SIM을 USB 모뎀에 삽입한 다음, 모뎀을 라우터의 USB 포트에 연결하고 라우터의 전원을 켜는 것이 좋습니다. 라우터가 부팅된 후 USB 모뎀을 연결하면 웹 관리 패널이 자동으로 갱신되지 않을 수 있습니다. 이 경우 페이지를 새로 고치거나 라우터를 다시 시작하세요.

3. USB 동글/모뎀에 따라 표준 USB 모뎀 모드 또는 호스트리스 모드로 작동할 수 있습니다.

    - **표준 USB 모뎀 모드**: 이 모드에서는 라우터가 USB 호스트로 작동하고 동글은 USB 슬레이브 모뎀으로 작동합니다. 동글은 명령 인터페이스(AT/QMI/MBIM)와 가상 USB 이더넷 포트를 모두 제공하므로 라우터의 기본 Cellular WAN을 통해 관리할 수 있습니다. 라우터는 ICCID, 신호 강도, 대역 등의 하위 수준 셀룰러 지표를 읽을 수 있으며, 사용자는 라우터 웹 UI에서 SIM 설정을 직접 구성할 수 있습니다.

    - **호스트리스 모드**: 이 모드에서는 동글이 내부적으로 셀룰러 접속을 완료하고 라우터에 가상 USB 이더넷 인터페이스를 제공합니다. 라우터는 이를 제어 가능한 모뎀이 아닌 테더링 WAN으로 인식하므로 Cellular 인터페이스 대신 Tethering 인터페이스를 통해 연결됩니다. 라우터에서는 하위 수준 셀룰러 지표를 확인할 수 없으며, 모든 APN 및 SIM 관련 설정은 동글 자체의 내장 웹 UI에서 완료해야 합니다.

    USB 동글의 작동 모드에 따라 해당 섹션을 참고하세요.

### 표준 USB 모뎀 {#standard-usb-modem}

이 섹션에서는 **Mango 2 (GL-MG1300)**와 5G 개발 보드 [GL-M2](https://www.gl-inet.com/products/gl-m2){target="_blank"}(5G NR 모듈: RM520N-GL)를 예로 들어 셀룰러 설정 단계와 관련 기능을 설명합니다.

1. GL-M2 보드에 SIM 카드를 삽입한 다음 GL-M2를 라우터의 USB 포트에 연결하세요.

2. 라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Cellular**로 이동하세요.

    라우터가 자동으로 인터넷 연결을 시도합니다. 연결되면 페이지에 네트워크 세부 정보와 연결 성공을 나타내는 녹색 점이 표시됩니다.

    ![M2 SIM 활성화됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_sim_active.png){class="glboxshadow"}

3. SIM 카드 설정.

    SIM 설정을 확인하려면 **SIM Card Settings**를 클릭하세요.

    ![M2 SIM 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_sim_settings1.png){class="glboxshadow"}

    APN, IP 유형, 네트워크 유형 등 자동으로 감지된 SIM 설정을 확인할 수 있습니다. 이 설정을 변경하면 다시 접속합니다.

    ![M2 SIM 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_sim_settings2.png){class="glboxshadow"}

4. SIM 정보.

    SIM 세부 정보를 확인하려면 **SIM Information**을 클릭하세요.

    ![M2 SIM 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_sim_info1.png){class="glboxshadow"}

    ICCID, IP 주소, DNS, 셀룰러 대역, 신호 강도 등의 SIM 네트워크 세부 정보를 확인할 수 있습니다.

    ![M2 SIM 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_sim_info2.png){class="glboxshadow gl-80-desktop"}

5. SMS 및 SMS 전달.

    SMS 및 SMS 전달 사용 방법은 [SMS](../tutorials/sms.md)와 [SMS 전달](../tutorials/sms_forwarding.md)을 참고하세요.

6. 셀룰러 프로필 관리.

    SIM 프로필을 관리하려면 오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **Manage Cellular Profiles**를 선택하세요.

    ![M2 셀룰러 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_cellular_settings.png){class="glboxshadow"}

    현재 사용 중인 프로필을 확인할 수 있습니다.

    ![M2 프로필 관리](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_manage_profiles.png){class="glboxshadow"}

    필요하면 **Add a New Profile**을 클릭하여 프로필을 추가하세요.

    ![M2 프로필 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_add_profile1.png){class="glboxshadow"}

    필요한 매개변수를 입력한 다음 **Apply**를 클릭하세요.

    ![M2 프로필 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_add_profile2.png){class="glboxshadow"}

7. 모뎀 AT 명령.

    AT 명령은 셀룰러 모뎀과 통신하는 데 사용하는 표준 명령입니다. 이 기능으로 명령을 보내고 모뎀 상태를 확인할 수 있습니다.

    AT 명령을 실행하려면 오른쪽 상단의 톱니바퀴 아이콘을 클릭하고 **Modem AT Command**를 선택하세요.

    ![M2 셀룰러 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_cellular_settings.png){class="glboxshadow"}

    ![M2 AT 명령](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/m2_atcommand.png){class="glboxshadow"}

    - **Shortcut**: Shortcut이 **Manual command**로 설정되어 있으면 **AT Command** 필드에 원하는 명령을 입력하고 하단의 **Send**를 클릭하세요. 시스템이 아래 출력 상자에 결과를 표시합니다.

        상자를 클릭하고 드롭다운 목록에서 **사전 설정 명령**을 선택할 수도 있습니다.

        ![명령 바로 가기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/command_shortcut1.png){class="glboxshadow"}

        예를 들어 바로 가기에서 "Request SIM card status"를 선택하고 SIM 슬롯을 SIM1으로 선택한 다음 "Send"를 클릭하면 아래와 같은 결과를 확인할 수 있습니다.

        ![명령 바로 가기](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/command_shortcut2.png){class="glboxshadow"}

    - **SIM Slot**: 명령을 SIM1에 적용할지 SIM2에 적용할지 선택하세요. 사용 가능한 옵션은 라우터에 연결된 외장 USB 모뎀의 SIM 슬롯에 따라 다릅니다.

    - **AT Command**: Shortcut이 "Manual command"일 때 이 필드에 원하는 명령을 입력하세요.

### 호스트리스 동글 {#hostless-dongle}

이 섹션에서는 **Flint 3 (GL-BE9300)**와 외장 USB 동글 [SIMPoYo uFi](https://www.gl-inet.com/products/simpoyo-ufi){target="_blank"}를 예로 들어 셀룰러 설정 단계를 설명합니다.

1. USB 동글을 라우터의 USB 포트에 연결하세요.

2. 라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Tethering**으로 이동한 다음 **Connect**를 클릭하세요.

    ![테더링 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/tethering1.png){class="glboxshadow"}

    고급 설정(예: TTL, HL, MTU)이 필요하면 **Connect**를 클릭하기 전에 **Advanced**를 클릭하여 설정을 조정하세요.

    ![테더링 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/tethering2.png){class="glboxshadow"}

3. 연결되면 페이지에 네트워크 세부 정보와 연결 성공을 나타내는 녹색 점이 표시됩니다.

    ![테더링 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.10/tethering3.png){class="glboxshadow"}

4. SIMPoYo uFi에 삽입된 SIM 카드의 APN 및 SIM 관련 설정이 필요하면 [SIMPoYo uFi 관리](../user_guide/simpoyo-4g-ufi/index.md#manage-simpoyo-ufi)를 참고하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
