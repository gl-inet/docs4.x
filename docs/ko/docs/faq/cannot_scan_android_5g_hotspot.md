# Android 5G 핫스팟을 검색할 수 없음 {#cannot-scan-android-5g-hotspot}

GL.iNet 라우터를 리피터로 사용하여 Android 휴대폰의 5G 핫스팟에 연결하는 것은 인터넷에 액세스하는 일반적인 방법 중 하나입니다.

그러나 Android 휴대폰의 5G 핫스팟을 검색할 수 없다면 Wi-Fi 채널과 관련된 문제일 수 있습니다.

일부 Android 휴대폰은 기본적으로 5G 핫스팟을 미국 채널로 설정합니다. GL.iNet 라우터를 처음 구매한 국가가 미국이 아니라면 이 문제가 발생할 수 있습니다.

아래 단계에 따라 LuCI 인터페이스에서 GL.iNet 라우터의 Wi-Fi 국가 코드를 변경할 수 있습니다.

1. GL.iNet 라우터에 로그인하고 **SYSTEM** -> **Advanced Settings** -> **Go to LuCI**로 이동하세요. 동일한 관리자 비밀번호로 LuCI에 로그인하세요.

2. Wi-Fi 설정을 수정하세요.

    **Network** -> **Wireless**로 이동하여 5G Wi-Fi를 찾은 다음 오른쪽의 **Edit**를 클릭하세요.

    ![LuCI에서 5G Wi-Fi 설정 수정](https://static.gl-inet.com/docs/router/en/4/faq/cannot_scan_android_5g_hotspot/5gwifi.jpg){class="glboxshadow"}

3. 국가 코드로 US를 선택하세요.

    Wireless 페이지의 **Device Configuration**에서 **Advanced Settings** 탭을 클릭하세요. 5GHz Wi-Fi의 국가 코드로 US (United States)를 선택하세요.

    ![5GHz Wi-Fi 국가 코드를 US로 설정](https://static.gl-inet.com/docs/router/en/4/faq/cannot_scan_android_5g_hotspot/5gus.jpg){class="glboxshadow"}

4. 로그아웃하기 전에 **Save & Apply**를 클릭하세요.

    ![Wi-Fi 설정 저장 및 적용](https://static.gl-inet.com/docs/router/en/4/faq/cannot_scan_android_5g_hotspot/saveapply.jpg){class="glboxshadow"}

    그런 다음 Android 휴대폰의 5G 핫스팟을 다시 검색해 보세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
