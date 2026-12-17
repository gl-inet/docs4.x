# 셀룰러 라우터의 반송파 집성 상태 확인 방법 {#how-to-check-the-carrier-aggregation-status-on-your-cellular-router}

반송파 집성은 여러 네트워크 대역을 결합하여 셀룰러 연결에 더 넓은 대역폭과 더 빠른 속도를 제공합니다.

이 기능은 SIM 카드 통신사의 지원 여부에 따라 달라지므로 라우터의 웹 관리 패널에서 활성화할 수 없습니다.

하지만 라우터의 웹 관리 패널에서 AT 명령을 사용하여 반송파 집성 상태를 확인할 수 있습니다.

!!! note "지원 모델"

    - GL-E5800 (Mudi 7)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-E750/GL-E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-XE300 (Puli)
    - GL-X300B (Collie)
    - GL-AP1300LTE (Cirrus)

아래 단계에 따라 반송파 집성 상태를 확인하세요.

1. 라우터에 SIM 카드를 삽입하세요.
2. 웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력한 다음 로그인하세요.
3. **INTERNET** -> **Cellular** 섹션으로 이동하여 오른쪽 상단의 점 3개 아이콘을 클릭한 다음 **Modem AT Command**를 클릭하세요.
    
    ![Modem AT Command](https://static.gl-inet.com/docs/router/en/4/tutorials/carrier_aggregation/modem-at-command.png){class="glboxshadow"}

4. 팝업 창에서 **AT+QCAINFO**를 입력하고 **Send**를 클릭하세요.

    반송파 집성이 활성화되어 있으면 목록에 여러 네트워크 대역이 표시됩니다.
    
    ![반송파 집성 정보](https://static.gl-inet.com/docs/router/en/4/tutorials/carrier_aggregation/carrier-aggregation-info.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
