# GL.iNet 라우터에서 특정 클라이언트 기기를 차단하는 방법 {#how-to-block-specific-client-devices-on-a-glinet-router}

이 튜토리얼에서는 GL.iNet 라우터에서 특정 클라이언트 기기를 차단하는 방법을 설명합니다. 클라이언트 기기를 차단하면 네트워크에 대한 무단 액세스를 방지할 수 있습니다. 이를 통해 네트워크 보안을 강화하거나 가족의 인터넷 액세스를 제어할 수 있습니다.

GL.iNet 라우터는 MAC 주소(네트워크의 개별 기기에 할당되는 고유한 12자리 식별자)를 기준으로 클라이언트 기기를 차단합니다. 이 방법을 MAC 주소 필터링이라고도 합니다.

GL.iNet 라우터에서 클라이언트 기기를 차단하는 방법은 [라우터 관리 패널](#block-client-devices-via-the-admin-panel)을 이용하는 방법과 [GL.iNet 모바일 앱](#block-client-devices-via-the-glinet-mobile-app)을 이용하는 방법의 두 가지입니다.

## 관리 패널에서 클라이언트 기기 차단 {#block-client-devices-via-the-admin-panel}

### 1. 관리 패널에 로그인 {#1-sign-in-to-the-admin-panel}

웹 브라우저에서 `192.168.8.1`을 입력하세요. 비밀번호를 입력한 다음 **Login**을 클릭하세요.

### 2. 클라이언트 기기 차단 {#2-block-client-devices}

기기의 MAC 주소를 알고 있는지에 따라 두 가지 방법으로 클라이언트 기기를 차단할 수 있습니다.

* MAC 주소를 모르는 경우: 목록에 표시되는 기기를 차단할 수 있는 [첫 번째 방법](#method-1-block-devices-without-their-mac-addresses)을 사용하세요.
* MAC 주소를 아는 경우: [두 번째 방법](#method-2-block-devices-with-their-mac-addresses)을 사용하세요.

#### 방법 1: MAC 주소를 모르는 기기 차단 {#method-1-block-devices-without-their-mac-addresses}

1. 왼쪽 사이드바에서 **Clients**를 클릭하세요.
![Clients 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/click-clients.jpeg){class="glboxshadow"}

2. 기기 옆의 스위치를 켜세요.
![차단 스위치 켜기](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/toggle-block.jpeg){class="glboxshadow"}

차단하려는 기기가 목록에 표시되지 않으면 [차단 목록에 MAC 주소를 추가](#method-2-block-devices-with-their-mac-addresses)하여 차단해야 합니다.

#### 방법 2: MAC 주소를 아는 기기 차단 {#method-2-block-devices-with-their-mac-addresses}

이 방법을 사용하려면 기기의 MAC 주소를 확인해야 합니다. 기기 제조업체가 제공하는 안내를 참고하세요.
기기의 MAC 주소를 확인한 후 다음 단계를 따르세요.

1. 왼쪽 사이드바에서 **Clients**를 클릭하세요.
2. 위쪽의 **Blocklist**를 클릭하세요.
![Blocklist 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/click-blocklist.jpeg){class="glboxshadow"}
3. 다음 중 한 가지 방법으로 기기를 차단하세요.
    - MAC 주소를 개별적으로 입력하려면 빈 필드에 입력하세요.
    - MAC 주소 목록을 가져오려면 **Import Clients**를 클릭하세요. 파일을 가져온 다음 **Import**를 클릭하세요.
4. **Apply**를 클릭하세요.
![Apply 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/click-apply.jpeg){class="glboxshadow"}

## GL.iNet 모바일 앱에서 클라이언트 기기 차단 {#block-client-devices-via-the-glinet-mobile-app}

**참고:** 시작하기 전에 기기에 GL.iNet 모바일 앱을 설치하고 설정하세요.

기기의 MAC 주소를 알고 있는지에 따라 두 가지 방법으로 클라이언트 기기를 차단할 수 있습니다.

* MAC 주소를 모르는 경우: 목록에 표시되는 기기를 차단할 수 있는 [첫 번째 방법](#mobile-1)을 사용하세요.
* MAC 주소를 아는 경우: [두 번째 방법](#mobile-2)을 사용하세요.

### 방법 1: MAC 주소를 모르는 기기 차단 {#mobile-1}

1. 앱 메인 화면의 **Connected Clients** 및 **Offline Clients**에서 차단할 기기를 탭하세요.
![기기 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/tap-a-device.jpeg){class="glboxshadow"}

2. **Settings**에서 **Block** 스위치를 켜세요.
![Block 스위치 켜기](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/settings-toggle-block-to-on.jpeg){class="glboxshadow"}

차단하려는 기기가 목록에 표시되지 않으면 [차단 목록에 MAC 주소를 추가](#mobile-2)하여 차단해야 합니다.

### 방법 2: MAC 주소를 아는 기기 차단 {#mobile-2}

이 방법을 사용하려면 차단할 기기의 MAC 주소를 확인해야 합니다. 제조업체가 제공하는 안내를 참고하세요.
기기의 MAC 주소를 확인한 후 다음 단계를 따르세요.

1. 앱 메인 화면에서 설정 아이콘 > **Access Control**을 탭하세요.
![Access Control 탭](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/tap-access-control.jpeg){class="glboxshadow"}

2. **Block**을 탭하세요.
![Block 탭](https://static.gl-inet.com/docs/router/en/4/tutorials/how-to-block-client-devices/tap-block.jpeg){class="glboxshadow"}

3. 다음 중 한 가지 방법으로 기기를 차단하세요.
    - MAC 주소를 개별적으로 입력하려면 **Add MAC address**를 탭하세요. MAC 주소를 입력한 다음 **Done**을 탭하세요.
    - MAC 주소 목록을 가져오려면 **Import Clients** > **Import Clients**를 클릭하세요. 파일을 탭하세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
