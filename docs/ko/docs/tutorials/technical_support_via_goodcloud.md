# GoodCloud를 통한 기술 지원 {#technical-support-via-goodcloud}

GL.iNet의 기술 지원을 받으려면 GoodCloud를 통해 장치를 공유해야 하는 경우가 있습니다. 이 가이드에서는 GL.iNet 기술 지원팀과 장치를 공유하는 방법을 설명합니다.

## GoodCloud 및 원격 액세스 활성화 {#enable-goodcloud-and-remote-access}

GL.iNet 기술 지원팀과 장치를 공유하기 전에 안정적인 연결을 위해 라우터에 추가 인터넷 연결이 있는지 확인하세요. 이더넷 또는 리피터 연결을 장애 조치용 백업으로 설정하고 정상적으로 작동하는지 확인하세요.

그런 다음 라우터의 웹 관리 패널에 로그인하여 GoodCloud와 원격 액세스를 활성화하세요.

장치의 펌웨어 버전에 맞는 안내를 선택하여 GoodCloud와 원격 액세스를 활성화하세요.

??? "펌웨어 버전 4.10 이상"

    **CLOUD SERVICES** -> **GoodCloud**로 이동하여 **Get Started**를 클릭하세요.

    ![GoodCloud 4.10 시작 화면](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/goodcloud_v4.10_1.png){class="glboxshadow"}

    페이지에 URL이 표시됩니다. **링크**를 클릭하여 GL.iNet Account 페이지에서 로그인하거나, 원격으로 장치를 연결할 수 있도록 URL을 복사하세요. 계정이 없으면 먼저 등록하세요.

    ![GoodCloud 4.10 계정 연결 URL](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/goodcloud_v4.10_2.png){class="glboxshadow"}

    로그인하면 장치가 클라우드 계정에 자동으로 연결됩니다. GoodCloud 페이지에서 **Device Identity**와 **Recent Cloud Logs**를 확인할 수 있습니다. **Remote Web Access**와 **Remote SSH**도 기본적으로 활성화됩니다.

    ![GoodCloud 4.10 장치 정보 및 원격 액세스 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/goodcloud_v4.10_3.png){class="glboxshadow"}

??? "펌웨어 버전 4.7.x–4.9.x"

    **CLOUD SERVICES** -> **GoodCloud**로 이동하여 **Get Started**를 클릭한 다음 오른쪽 위에서 클라우드 계정에 로그인하세요. 계정이 없으면 먼저 등록하세요.

    ![GoodCloud 시작 및 로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/get_started_v4.7.x.png){class="glboxshadow"}

    로그인하면 장치가 클라우드 계정에 자동으로 연결됩니다.

    **GoodCloud** 페이지로 이동하여 **Remote SSH**와 **Remote Web Access**를 활성화하고 **Apply**를 클릭하세요.

    ![펌웨어 4.7의 원격 액세스 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/enable_goodcloud_v4.7.x.png){class="glboxshadow"}

??? "펌웨어 버전 4.6.x 이하"

    **APPLICATIONS** -> **GoodCloud**로 이동하여 **GoodCloud**, **Remote SSH**, **Remote Web Access**를 활성화하세요. **Terms of Service & Privacy Policy**에 동의하는 확인란을 선택한 다음 **Apply**를 클릭하세요.

    ![펌웨어 4.6의 GoodCloud 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/enable_goodcloud_v4.6.x.png){class="glboxshadow"}

## 클라우드 계정 로그인 및 장치 연결 {#log-in-cloud-account-and-bind-device}

라우터에서 펌웨어 v4.7 이상을 실행 중이면 라우터의 웹 관리 패널에서 계정을 등록하고 바로 로그인할 수 있습니다. 로그인하면 현재 장치가 클라우드 계정에 자동으로 연결됩니다.

라우터에서 펌웨어 v4.6 이하를 실행 중이면 아래 단계에 따라 계정에 로그인하고 장치를 연결하세요.

1. [GoodCloud](https://www.goodcloud.xyz){target="_blank"}에 접속하여 계정에 로그인하세요. 계정이 없으면 먼저 등록하세요.

2. 장치를 GoodCloud에 연결하세요. [클라우드에 장치 연결](../interface_guide/cloud.md#bind-devices-to-cloud)을 참고하세요.

## GL.iNet 기술 지원팀과 장치 공유 {#share-device-with-glinet-technical-support}

1. [GoodCloud](https://www.goodcloud.xyz){target="_blank"}에 접속하여 로그인한 다음 **Devices** -> **Bound Devices**로 이동하세요.

    ![계정에 연결된 장치 목록](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/bound_devices.png){class="glboxshadow"}

2. 공유할 장치를 선택하고 오른쪽 위의 **Settings** -> **Share Device**를 클릭하세요.

    ![장치 공유 메뉴](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/share_device.png){class="glboxshadow"}

3. **GL.iNet Technical Support**를 클릭하세요. 개인 네트워크를 보호하기 위해 **Auto Expire Sharing**을 활성화하고 7일 후에 공유가 만료되도록 설정하세요. 그런 다음 **Confirm**을 클릭하세요.

    ![GL.iNet 기술 지원팀과 장치 공유 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/share_device_confirm.png){class="glboxshadow" width=600}

**개인정보 보호 안내**

1. GL.iNet 기술 지원팀과 공유한 장치는 문제 해결 목적으로만 사용됩니다. GL.iNet 지원팀은 개인정보를 보관하거나 백업하거나 열람하지 않습니다.

2. 비밀번호 보안을 위해 GL.iNet 지원팀과 장치를 공유하기 전에 웹 관리 패널의 로그인 비밀번호를 임시 비밀번호로 변경하는 것이 좋습니다. 문제 해결이 완료되면 원래 사용하던 비밀번호로 다시 변경할 수 있습니다.

## GL.iNet 기술 지원팀에 정보 제공 {#provide-information-to-glinet-technical-support}

장치를 공유한 후 원격 문제 해결을 위해 라우터의 **MAC 주소**와 **관리자 비밀번호**를 이메일 또는 포럼 비공개 메시지로 담당 GL.iNet 기술 지원 직원에게 전달하세요.

**이메일과 비공개 메시지 두 가지 수단으로 동시에 정보를 보내지 마세요.**

- **이메일로 전달**: [support@gl-inet.com](mailto:support@gl-inet.com)으로 담당 GL.iNet 기술 지원 직원에게 정보를 보내세요.

- **공식 포럼 비공개 메시지로 전달**: [공식 포럼](https://forum.gl-inet.com){target="_blank"}에서 담당 GL.iNet 기술 지원 직원에게 비공개 메시지(PM)를 보내세요.

    포럼에서 비공개 메시지를 보내는 방법은 다음과 같습니다.

    1. [공식 포럼](https://forum.gl-inet.com){target="_blank"}으로 이동하세요.
    2. 연락 중인 GL.iNet 지원 직원의 사용자 이름을 클릭하세요.
    3. **Message** 버튼을 클릭하여 비공개 메시지를 보내세요.

        ![포럼에서 비공개 메시지를 보내는 방법](https://static.gl-inet.com/docs/router/en/4/tutorials/technical_support_via_goodcloud/PM_via_forum.gif){class="glboxshadow"}

신규 사용자는 GL.iNet 기술 지원팀에 비공개 메시지를 보내지 못하는 경우가 있습니다. 이 경우 현재 대화 중인 게시글에 답글을 달아 기술 지원 직원에게 먼저 비공개 메시지를 보내 달라고 요청할 수 있습니다.

장치 세부 정보를 공개된 곳에 **절대 공유하지 마세요**. GL.iNet 기술 지원팀에 비공개 메시지로만 공유하세요.

문제가 해결되면 공유를 취소하고 라우터의 관리자 비밀번호를 변경하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
