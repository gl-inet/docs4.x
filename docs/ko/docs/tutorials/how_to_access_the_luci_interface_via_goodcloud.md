# GoodCloud를 통해 LuCI 인터페이스에 액세스하는 방법 {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"}를 사용하면 장소에 구애받지 않고 편리하게 라우터를 원격 관리할 수 있습니다. GoodCloud를 통해 언제 어디서나 라우터의 LuCI 인터페이스에 액세스하여 다양한 라우터 설정을 변경하고 네트워크를 손쉽게 관리할 수 있습니다.

## 준비 사항 {#preparation}

- 하드웨어: 인터넷 연결이 설정되어 있고 정상적으로 작동하는 GL.iNet 라우터가 필요합니다.
- 네트워크 환경: 라우터가 연결된 네트워크가 안정적이고 인터넷에 정상적으로 접속할 수 있어야 합니다.
- 장치 연결: [GL.iNet 라우터를 GoodCloud 계정에 연결](../interface_guide/cloud.md#bind-devices-to-cloud)하세요. GoodCloud 계정이 없으면 먼저 [등록](https://www.goodcloud.xyz/){target="_blank"}하세요.

**참고**: 계속하기 전에 라우터에 LuCI가 설치되어 있는지 확인하세요. 설치되어 있지 않으면 **SYSTEM** -> **Advanced Settings**로 이동하여 설치하세요.

## 액세스 단계 {#access-steps}

### 펌웨어 v4.7 이상 {#for-firmware-v47-and-later}

v4.7부터는 라우터의 웹 관리 패널을 거치지 않고 GoodCloud 플랫폼에서 LuCI 페이지에 바로 액세스할 수 있습니다.

1. [여기](https://www.goodcloud.xyz/){target="_blank"}에서 GoodCloud 계정에 로그인하세요.

2. 왼쪽 사이드바에서 **Devices** -> **Bound Devices**를 선택하세요. 액세스할 장치의 이름을 클릭하면 오른쪽 위에 **Remote GUI** 버튼이 표시됩니다.

    ![원격 GUI 버튼](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    **Remote GUI**를 클릭하고 **HTTP** 또는 **HTTPS**를 선택한 다음 해당 포트를 입력하세요.

    - **HTTP**: 포트를 `8080`으로 설정한 다음 **Apply**를 클릭하세요.

        ![HTTP 포트 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS**(펌웨어 v4.8 이상): 포트를 `8443`으로 설정한 다음 **Apply**를 클릭하세요.

        ![HTTPS 포트 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. LuCI 로그인 페이지로 이동합니다. 관리자 비밀번호를 입력하여 로그인하세요.

    ![LuCI 로그인 화면](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. LuCI에 정상적으로 로그인됩니다.

    ![로그인 후 LuCI 인터페이스](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### 펌웨어 v4.6 이하 {#for-firmware-v46-and-earlier}

1. [여기](https://www.goodcloud.xyz/){target="_blank"}에서 GoodCloud 계정에 로그인하세요.

2. 왼쪽 사이드바에서 **Devices** -> **Bound Devices**를 선택하세요. 액세스할 장치의 이름을 클릭하면 오른쪽 위에 **Remote Web Access** 버튼이 표시됩니다.

    ![연결된 장치의 원격 웹 액세스 아이콘](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    **Remote Web Access**를 클릭하세요. 팝업 창에 포트 `80`이 표시됩니다. **Apply**를 클릭하세요.

    ![포트 80으로 웹 접속 적용](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. GL.iNet 관리 패널 로그인 페이지로 이동합니다. 관리자 비밀번호를 입력하여 로그인하세요.

    ![관리 패널 로그인 화면](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. 로그인한 후 왼쪽 사이드바에서 **SYSTEM** -> **Advanced Settings**를 선택하세요. 하이퍼링크를 클릭하여 LuCI 인터페이스로 이동하세요.

    ![LuCI 링크가 있는 고급 설정 화면](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    LuCI 로그인 페이지로 이동합니다. 동일한 관리자 비밀번호를 입력하여 로그인하세요.

    ![LuCI 로그인 화면](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. LuCI에 정상적으로 로그인됩니다.

    ![로그인 후 LuCI 인터페이스 예시](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
