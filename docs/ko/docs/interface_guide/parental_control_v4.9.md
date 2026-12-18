# 자녀 보호 기능 {#parental-control}

이 페이지의 내용은 펌웨어 v4.9 이상에 적용됩니다. 기기에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택기를 사용하여 해당 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.9 이상" markdown="1">

- [펌웨어 v4.8 이하](parental_control.md)

</div>

---

웹 관리 패널 왼쪽에서 **FLOW CONTROL** -> **Parental Control**로 이동하세요.

자녀 보호 기능은 부적절한 웹사이트를 차단하고 화면 사용 시간을 제한하여 온라인에서 자녀를 보호합니다. 유해 콘텐츠를 필터링하고 책임감 있는 인터넷 사용을 돕습니다.

GL.iNet 자녀 보호 기능은 유연한 일정 설정을 통해 자녀가 자주 사용하는 기기의 인터넷 접속을 제한합니다. 클릭 한 번으로 부적절한 앱과 웹사이트를 차단할 수 있습니다. 또한 필요에 따라 도메인을 직접 입력하여 온라인 보호 범위를 넓힐 수 있습니다.

---

아래 단계에 따라 자녀 보호 기능을 설정하세요.

1. 라우터의 웹 관리 패널에 로그인하고 **FLOW CONTROL** -> **Parental Control**로 이동하세요. 라우터의 시간이 정확한지 확인하세요.

    ![라우터 시간](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/router_time.png){class="glboxshadow"}

    시간이 정확하지 않으면 먼저 **SYSTEM** -> **Time Zone**으로 이동하여 동기화하세요.
    
2. 자녀 보호 기능을 활성화하고 **Apply**를 클릭하세요.

    ![자녀 보호 기능 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/enable.png){class="glboxshadow"}

3. 다음과 같은 규칙 목록이 표시됩니다. **Add a New Rule**을 클릭하세요.

    ![새 규칙 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/add_rules.png){class="glboxshadow"}

4. 팝업 창에서 규칙을 만들고 원하는 이름을 지정한 다음 **Next**를 클릭하세요.

    ![규칙 만들기](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/create_rule.png){class="glboxshadow gl-90-desktop"}

5. 자녀의 기기를 선택한 다음 **Next**를 클릭하세요.

    기기는 Wi-Fi 또는 이더넷으로 라우터에 연결된 경우에만 이 페이지에 표시됩니다. 청록색은 온라인 상태를, 회색은 오프라인 상태를 나타냅니다.
    
    ![기기 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/select_device.png){class="glboxshadow gl-90-desktop"}

    **팁**: 연결된 기기를 구분하려면 **CLIENTS** 페이지로 이동하여 기기 이름을 원하는 대로 지정하세요.

6. 자녀의 기기에 적용할 취침 시간을 설정한 다음 **Next**를 클릭하세요.

    이 시간 동안 선택한 기기는 인터넷을 사용할 수 없습니다. 기본적으로 모든 요일에 동일한 취침 시간이 적용됩니다.

    ![매일 동일한 취침 시간 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/bedtime1.png){class="glboxshadow gl-90-desktop"}

    요일별로 다른 취침 시간을 설정하려면 **Customize Days**를 선택하고 각각의 취침 시간을 설정한 다음 **Next**를 클릭하세요.

    ![요일별 취침 시간 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/bedtime2.png){class="glboxshadow gl-90-desktop"}

7. 콘텐츠 필터를 선택하세요.

    기본적으로 **Gambling**, **Malicious Content**, **Sexual Content**의 세 가지 범주가 선택되어 있습니다. 필요에 따라 **Games**, **Shopping**, **Social Media**, **Entertainment** 등의 다른 범주를 선택할 수 있습니다.

    ![콘텐츠 필터](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/filter.png){class="glboxshadow gl-90-desktop"}

    차단하려는 앱을 찾기 어려우면 상단에서 검색하여 빠르게 찾을 수 있습니다.

    ![앱 검색](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/search_app.png){class="glboxshadow gl-90-desktop"}

8. 특정 도메인을 차단해야 하는 경우 오른쪽 하단의 **Advanced Settings**를 클릭하세요.

    ![도메인 차단을 위한 고급 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/block_domain1.png){class="glboxshadow gl-90-desktop"}

    도메인을 직접 입력한 다음 **Finish**를 클릭하세요.

    ![차단할 도메인 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/block_domain2.png){class="glboxshadow gl-90-desktop"}

9. 규칙이 추가되었습니다. 목록에는 규칙 이름, 연결된 기기 수, 취침 시간 일정, 필터링 대상 콘텐츠, 규칙 상태(활성화됨/비활성화됨)가 표시됩니다.

    ![추가된 규칙](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/rules_added.png){class="glboxshadow"}

    기존 규칙에 대해 수정(Modify), 복사(Copy), 삭제(Delete) 등의 기본 작업을 수행할 수 있습니다.

    ![규칙 작업](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/action.png){class="glboxshadow"}

    - **Modify**: 선택한 기기, 취침 시간, 콘텐츠 필터 규칙을 변경합니다.

        ![규칙 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/action_modify.png){class="glboxshadow"}

    - **Copy**: 기존 규칙의 사본을 만들어 직접 다시 설정할 필요가 없도록 합니다.

        ![규칙 복사](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control_v4.9/action_copy.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
