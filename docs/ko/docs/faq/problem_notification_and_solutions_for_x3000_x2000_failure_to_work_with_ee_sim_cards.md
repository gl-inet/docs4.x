# GL-X3000/GL-XE3000/GL-X2000의 EE SIM 카드 연결 문제 안내 및 해결 방법 {#problem-notification-and-solutions-for-gl-x3000gl-xe3000gl-x2000-failure-to-work-with-ee-sim-cards}

GL.iNet 고객 여러분께,

최근 일부 고객이 GL-X3000/GL-XE3000/GL-X2000에서 EE SIM 카드를 사용할 때 연결에 실패하는 현상을 확인했습니다. 추가 조사 결과, 일부 EE SIM 카드는 IPv4 프로토콜만 지원하는 것으로 확인되었습니다. 그러나 GL.iNet 셀룰러 라우터의 기본 설정에서는 IPv4와 IPv6를 동시에 활성화하므로 이 문제가 발생합니다.

## 해결 방법 및 임시 조치 {#solutions-workarounds}

1. **펌웨어 업데이트**

    이 문제를 해결하기 위해 기본 프로토콜을 IPv4로 변경한 새 펌웨어 업데이트를 출시했습니다. IPv6가 필요한 고객은 관리 패널에서 설정을 IPv4 및 IPv6로 변경할 수 있습니다.

    | 라우터 모델                  |                       |
    | :---------------------------- | :-------------------: |
    | GL-X3000 (Spitz AX)           | [펌웨어 다운로드](https://dl.gl-inet.com/router/x3000/stable)     |
    | GL-XE3000 (Puli AX)           | [펌웨어 다운로드](https://dl.gl-inet.com/router/xe3000/stable)    |
    | GL-X2000 (Spitz Plus)         | [펌웨어 다운로드](https://dl.gl-inet.com/router/x2000/stable)   |

2. **다른 모델의 임시 조치**

    다른 모델을 사용하거나 위 펌웨어를 사용하지 않으려면 셀룰러 연결을 시작한 후 다음 AT 명령을 순서대로 실행하세요.

    ```
    AT+CGDCONT=1,"IP","User_APN"
    AT+CFUN=0
    AT+CFUN=1
    ```

    **참고**: EE SIM 카드의 경우 "User_APN"은 일반적으로 "everywhere"입니다. 라우터를 재시작할 때마다 이 절차를 반복하세요.

    ??? note "AT 명령은 어떻게 실행하나요?"

        1. 웹 관리 패널에서 INTERNET -> Cellular 섹션으로 이동하고 오른쪽 위의 점 3개 아이콘을 클릭한 다음 **Modem AT Command**를 선택하세요.

            ![모뎀 AT 명령](https://static.gl-inet.com/docs/router/en/4/faq/ee_sim_failure/at_command_0.jpg){class="glboxshadow"}

            이전 펌웨어에서는 오른쪽 위의 도구 버튼을 클릭하여 모뎀 관리 페이지로 이동하세요.

            ![모뎀 관리](https://static.gl-inet.com/docs/router/en/4/faq/ee_sim_failure/modem_management_button.png){class="glboxshadow"}

        2. 아래와 같이 AT 명령 입력란을 찾으세요.

            ![AT 명령](https://static.gl-inet.com/docs/router/en/4/faq/ee_sim_failure/at_command_1.png){class="glboxshadow"}

추가 문제가 발생하면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 지원팀에 문의하세요.

<br>

감사합니다.

GL.iNet 기술 지원팀

2025년 6월 17일
