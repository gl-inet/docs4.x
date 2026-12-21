# Brume 2를 GLiNet 모바일 앱에 추가하려면 어떻게 하나요? {#how-to-add-brume-2-into-glinet-mobile-app}

Brume 2 (GL-MT2500/GL-MT2500A)는 Wi-Fi 기능이 없어도 GLiNet 모바일 앱에 추가할 수 있습니다. 메인 라우터 또는 보조 라우터로 설정할 수 있습니다.

다음 방법은 Brume (GL-MV1000)에도 적용됩니다.

## Brume 2를 보조 라우터로 사용하는 경우 {#brume-2-as-the-secondary-router}

**네트워크 구성**

이 예시에서는 Slate AX (GL-AXT1800)를 메인 라우터로, Brume 2 (GL-MT2500)를 보조 라우터로 사용합니다.

![Brume 2를 보조 라우터로 사용하는 네트워크 구성](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/top1.jpg){class="glboxshadow"}

1. Brume 2의 웹 관리 패널에 로그인한 후 **SYSTEM** -> **Security** -> **Open Ports on Router**로 이동하여 **80**번 포트를 여세요.

    ![Security에서 80번 포트 열기](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/open80.png){class="glboxshadow"}

    일부 이전 모델에서는 **Firewall** -> **Open Ports on Router**로 이동하여 **80**번 포트를 여세요.

    ![Firewall에서 80번 포트 열기](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/open80.jpg){class="glboxshadow"}

2. 메인 라우터에 로그인하여 Brume 2의 **WAN IP**를 기록하세요.

    ![Brume 2의 WAN IP 확인](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/assignip.jpg){class="glboxshadow"}

3. 휴대전화를 메인 라우터의 Wi-Fi에 연결하세요.

    ![라우터의 Wi-Fi에 휴대전화 연결](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/upperwifi.png){class="glboxshadow gl-50-desktop"}

4. glinet 앱을 실행하고 **Add New Device**를 클릭하세요.

    ![새 장치 추가](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/adddevice.png){class="glboxshadow gl-50-desktop"}

5. 이어서 **Initialized Devices**를 클릭하세요.

    ![초기 설정이 완료된 장치 선택](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/initdevice.png){class="glboxshadow gl-50-desktop"}

6. 앞서 메인 라우터에서 확인한 WAN IP를 입력하세요.

    ![WAN IP 입력](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/inputip.png){class="glboxshadow gl-50-desktop"}

7. Brume 2의 로그인 비밀번호를 입력하세요.

    ![로그인 비밀번호 입력](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/inputpw.png){class="glboxshadow gl-50-desktop"}

    이제 Brume 2가 glinet 모바일 앱에 표시됩니다.

    ![앱에 표시된 Brume 2](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/showup.png){class="glboxshadow gl-50-desktop"}

## Brume 2를 메인 라우터로 사용하는 경우 {#brume-2-as-the-main-router}

**네트워크 구성**

![Brume 2를 메인 라우터로 사용하는 네트워크 구성](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/top2.jpg){class="glboxshadow"}

1. 보조 라우터에 로그인하여 Access Point 모드로 설정하세요. 이 예시의 보조 라우터는 GL-AXT1800입니다.

    ![액세스 포인트 모드 설정](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/setrouteap.jpg){class="glboxshadow"}

2. 휴대전화를 보조 라우터의 Wi-Fi에 연결하세요.

    ![라우터의 Wi-Fi에 휴대전화 연결](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/upperwifi.png){class="glboxshadow gl-50-desktop"}

3. glinet 앱을 실행하고 **Add New Device**를 클릭하세요.

    ![새 장치 추가](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/adddevice.png){class="glboxshadow gl-50-desktop"}

4. 메인 라우터를 선택하세요.

    ![메인 라우터인 Brume 2 선택](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/selectbrume2.png){class="glboxshadow gl-50-desktop"}

5. **Next**를 클릭하세요.

    ![다음 단계로 진행](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/setupap.png){class="glboxshadow gl-50-desktop"}

6. 휴대전화가 보조 라우터의 Wi-Fi에 계속 연결되어 있다면 그대로 기다리세요. 연결되어 있지 않다면 보조 라우터의 Wi-Fi에 다시 연결하세요.

    ![보조 라우터의 Wi-Fi 연결 확인](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/connectap.png){class="glboxshadow gl-50-desktop"}

7. Brume 2의 로그인 비밀번호를 입력하세요.

    ![로그인 비밀번호 입력](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/inputpw.png){class="glboxshadow gl-50-desktop"}

    이제 Brume 2가 glinet 모바일 앱에 표시됩니다.

    ![앱에 표시된 Brume 2](https://static.gl-inet.com/docs/router/en/4/faq/add_brume2_into_app/showup.png){class="glboxshadow gl-50-desktop"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
