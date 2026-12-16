# 예약 작업 {#scheduled-tasks}

웹 관리 패널의 왼쪽 메뉴에서 **SYSTEM** -> **Scheduled Tasks**로 이동하세요.

예약 작업을 사용하면 LED 켜기/끄기, 라우터 재시작, Wi-Fi 활성화/비활성화, 송신 전력 수준 전환 등의 기본 동작을 매일 실행하도록 예약할 수 있습니다.

**참고**: 이 기능을 사용하기 전에 먼저 [시간대](time_zone.md)에서 시간을 동기화하세요. 예약된 시각에 장치의 전원이 꺼져 있으면 작업이 실행되지 않습니다.

## LED 표시등 예약 {#led-display-schedule}

이 기능을 사용하면 라우터의 LED 표시등을 켜고 끄는 일정을 설정할 수 있습니다.

기능을 활성화한 후 켜는 시각과 끄는 시각을 설정하고, 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![LED 표시등 예약](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/led_display_schedule.png){class="glboxshadow gl-90-desktop"}

터치스크린이 있는 모델(예: GL-BE3600 Slate 7)에서는 LCD 화면 예약 기능으로 터치스크린을 켜고 끄는 일정을 설정할 수 있습니다.

![LCD 화면 예약](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/lcd_display_schedule.png){class="glboxshadow"}

## 재부팅 예약 {#schedule-reboot}

이 기능을 사용하면 라우터를 자동으로 재시작하는 일정을 설정할 수 있습니다.

기능을 활성화한 후 재부팅 시각을 설정하고, 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![재부팅 예약](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/schedule_reboot.png){class="glboxshadow gl-90-desktop"}

## Wi-Fi 예약 {#wi-fi-schedule}

이 기능을 사용하면 라우터가 지원하는 Wi-Fi 주파수 대역(예: 2.4 GHz, 5 GHz, 6 GHz 및 MLO Wi-Fi)에 따라 Wi-Fi 일정을 설정할 수 있습니다.

켜기/끄기 예약 모드만 지원하는 MLO Wi-Fi를 제외한 모든 Wi-Fi 주파수 대역은 Turn On/Off와 Switch TX Power의 두 가지 예약 모드를 지원합니다.

- **Turn On/Off**: 지정한 시각에 무선 네트워크를 자동으로 활성화하거나 비활성화하여 연결 편의성과 에너지 절약 사이의 균형을 맞출 수 있습니다(예: 취침 시간에 네트워크를 꺼서 불필요한 전력 소비 줄이기).

- **Switch TX Power**: 지정한 시각에 무선 송신 전력(신호 강도와 커버리지를 결정하는 요소)을 자동으로 조정하여 성능과 에너지 효율 사이의 균형을 맞추는 모드입니다(예: 사용량이 적을 때 전력 낮추기).

### MLO Wi-Fi 예약 {#mlo-wi-fi-schedule}

| 지원 모델                 |         |
| :----------------------- | :-----: |
| GL-BE14000 (Flint 4)     |    √    |
| GL-BE10000 (Slate 7 Pro) |    √    |
| GL-MT3600BE (Beryl 7)    |    √    |
| GL-BE6500 (Flint 3e)     |    √    |
| GL-BE9300 (Flint 3)      |    √    |
| GL-BE3600 (Slate 7)      |    √    |

MLO 기본 Wi-Fi와 게스트 Wi-Fi 모두 켜기/끄기 일정을 설정할 수 있습니다.

기본 Wi-Fi 또는 게스트 Wi-Fi의 예약 기능을 활성화하고, 켜는 시각과 끄는 시각을 설정하세요. 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![MLO Wi-Fi 켜기/끄기](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/mlo_turn_on_off.png){class="glboxshadow"}

### 6 GHz Wi-Fi 예약 {#6-ghz-wi-fi-schedule}

| 지원 모델                 |         |
| :----------------------- | :-----: |
| GL-BE14000 (Flint 4)     |    √    |
| GL-BE10000 (Slate 7 Pro) |    √    |
| GL-E5800 (Mudi 7)        |    √    |
| GL-BE9300 (Flint 3)      |    √    |

Wi-Fi 예약 모드가 **Turn On/Off**일 때는 6 GHz 기본 Wi-Fi와 게스트 Wi-Fi 모두 켜기/끄기 일정을 설정할 수 있습니다.

기본 Wi-Fi 또는 게스트 Wi-Fi의 예약 기능을 활성화하고, 켜는 시각과 끄는 시각을 설정하세요. 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![6GHz Wi-Fi 켜기/끄기](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/6g_turn_on_off.png){class="glboxshadow"}

Wi-Fi 예약 모드가 **Switch TX Power**일 때는 6 GHz 기본 Wi-Fi의 송신 전력 전환 일정을 설정할 수 있습니다. 6 GHz 게스트 Wi-Fi는 이 예약 모드를 지원하지 않습니다.

기본 Wi-Fi의 예약 기능을 활성화하고, 송신 전력을 전환할 두 가지 예약 동작을 설정하세요. 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![6GHz Wi-Fi 송신 전력 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/6g_switch_tx_power.png){class="glboxshadow"}

- **Switch**: 지정한 시각(예: 22:00)에 TX Power를 특정 수준(예: Low)으로 설정합니다.
- **Restore**: 다른 시각(예: 07:00)에 TX Power를 다른 수준(예: Max)으로 복원합니다.
- **days**: 이 설정을 적용할 요일을 선택합니다.

### 5 GHz Wi-Fi 예약 {#5-ghz-wi-fi-schedule}

Wi-Fi 예약 모드가 **Turn On/Off**일 때는 5 GHz 기본 Wi-Fi와 게스트 Wi-Fi 모두 켜기/끄기 일정을 설정할 수 있습니다.

기본 Wi-Fi 또는 게스트 Wi-Fi의 예약 기능을 활성화하고, 켜는 시각과 끄는 시각을 설정하세요. 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![5GHz Wi-Fi 켜기/끄기](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/5g_turn_on_off.png){class="glboxshadow"}

Wi-Fi 예약 모드가 **Switch TX Power**일 때는 5 GHz 기본 Wi-Fi의 송신 전력 전환 일정을 설정할 수 있습니다. 5 GHz 게스트 Wi-Fi는 이 예약 모드를 지원하지 않습니다.

기본 Wi-Fi의 예약 기능을 활성화하고, 송신 전력을 전환할 두 가지 예약 동작을 설정하세요. 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![5GHz Wi-Fi 송신 전력 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/5g_switch_tx_power.png){class="glboxshadow"}

- **Switch**: 지정한 시각(예: 22:00)에 TX Power를 특정 수준(예: Low)으로 설정합니다.
- **Restore**: 다른 시각(예: 07:00)에 TX Power를 다른 수준(예: Max)으로 복원합니다.
- **days**: 이 설정을 적용할 요일을 선택합니다.

### 2.4 GHz Wi-Fi 예약 {#24-ghz-wi-fi-schedule}

Wi-Fi 예약 모드가 **Turn On/Off**일 때는 2.4 GHz 기본 Wi-Fi와 게스트 Wi-Fi 모두 켜기/끄기 일정을 설정할 수 있습니다.

기본 Wi-Fi 또는 게스트 Wi-Fi의 예약 기능을 활성화하고, 켜는 시각과 끄는 시각을 설정하세요. 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![2.4GHz Wi-Fi 켜기/끄기](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/2.4g_turn_on_off.png){class="glboxshadow"}

Wi-Fi 예약 모드가 **Switch TX Power**일 때는 2.4 GHz 기본 Wi-Fi의 송신 전력 전환 일정을 설정할 수 있습니다. 2.4 GHz 게스트 Wi-Fi는 이 예약 모드를 지원하지 않습니다.

기본 Wi-Fi의 예약 기능을 활성화하고, 송신 전력을 전환할 두 가지 예약 동작을 설정하세요. 적용할 요일을 선택한 다음 Apply를 클릭하세요.

![2.4GHz Wi-Fi 송신 전력 전환](https://static.gl-inet.com/docs/router/en/4/interface_guide/scheduled_tasks/2.4g_switch_tx_power.png){class="glboxshadow"}

- **Switch**: 지정한 시각(예: 22:00)에 TX Power를 특정 수준(예: Low)으로 설정합니다.
- **Restore**: 다른 시각(예: 07:00)에 TX Power를 다른 수준(예: Max)으로 복원합니다.
- **days**: 이 설정을 적용할 요일을 선택합니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
