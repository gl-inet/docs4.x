# 시스템 개요 {#system-overview}

웹 관리 패널의 왼쪽 메뉴에서 **SYSTEM** -> **Overview**로 이동하세요.

Overview 페이지에는 일부 하드웨어의 상태가 표시되며, 다음과 같은 간단한 제어 기능을 사용할 수 있습니다.

- CPU, 메모리, 플래시 및 외부 저장 장치의 상태
- 팬, 배터리 등의 하드웨어 상태
- LED 및 팬 제어
- 장치 정보

다음은 GL-MT3000의 예시입니다.

![시스템 개요](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/overview.png){class="glboxshadow"}

## CPU 평균 부하 {#cpu-average-load}

팬이 없는 대부분의 모델에서는 CPU 평균 부하가 다음과 같이 표시됩니다.

![시스템 개요, CPU 평균 부하, 팬 없음](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/cpu_average_load_no_fan.jpg){class="glboxshadow"}

내장 팬이 있는 일부 모델에서는 CPU 평균 부하가 다음과 같이 표시됩니다.

![시스템 개요, CPU 평균 부하, 팬 있음](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/cpu_average_load.png){class="glboxshadow gl-70-desktop"}

그래프 위에 마우스를 올리면 구체적인 값이 표시됩니다.

오른쪽의 온도를 클릭하면 섭씨와 화씨 사이를 전환할 수 있습니다.

오른쪽 위의 팬 아이콘을 클릭하면 Fan Settings로 이동합니다.

![시스템 개요, 팬 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/fan_settings.png){class="glboxshadow gl-70-desktop"}

!!! note "내장 팬이 있는 모델"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-BE9300 (Flint 3)
    - GL-BE6500 (Flint 3e)
    - GL-MT3600BE (Beryl 7)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-BE3600 (Slate 7)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)

## 메모리 사용량 {#memory-usage}

그래프 위에 마우스를 올리면 구체적인 값이 표시됩니다.

**참고**: 여기에 표시되는 메모리는 Linux 시스템에서 사용할 수 있는 메모리입니다. 메모리의 일부가 Wi-Fi 하위 시스템 또는 기타 부팅 영역에 할당되므로 여기에 표시되는 총 메모리는 실제 물리 메모리보다 적습니다.

![시스템 개요, 메모리 사용량](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/memory_usage.png){class="glboxshadow gl-70-desktop"}

## LED {#led}

톱니바퀴 아이콘을 클릭하면 LED의 [Scheduled Tasks](scheduled_tasks.md)로 이동합니다.

![시스템 개요, 메모리 사용량](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/led.png){class="glboxshadow gl-70-desktop"}

## 플래시 {#flash}

시스템에서 사용 중인 공간, 앱에서 사용 중인 공간 및 남은 사용 가능 공간을 포함한 전체 플래시 메모리가 표시됩니다.

![시스템 개요, 플래시](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/flash.png){class="glboxshadow"}

## 장치 정보 {#device-info}

이 섹션에는 장치의 기본 정보가 표시됩니다.

펌웨어 v4.7 이상에서는 장치 ID, 장치 MAC 주소 및 장치 S/N이 추가되었습니다.

![시스템 개요, 장치 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/device_info.jpg){class="glboxshadow gl-80-desktop"}

## 외부 저장 장치 {#external-storage}

v4.5부터 제공되는 이 섹션에는 USB 디스크의 전체 용량과 사용 가능한 용량이 표시됩니다.

펌웨어 v4.7 이상을 사용하는 일부 모델은 USB 프로토콜 전환을 지원합니다.

![시스템 개요, 외부 저장 장치](https://static.gl-inet.com/docs/router/en/4/interface_guide/system_overview/external_storage.jpg){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
