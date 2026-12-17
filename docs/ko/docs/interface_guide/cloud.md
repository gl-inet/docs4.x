# GL.iNet GoodCloud {#glinet-goodcloud}

## 소개 {#introduction}

GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}는 연결된 장치의 원격 배포와 관리를 간소화하도록 설계된 플랫폼입니다. GL.iNet 라우터에 원격으로 액세스하고 간편하게 관리할 수 있습니다. 네트워크 장치를 클라우드에서 중앙 관리하므로 네트워크 구성 배포, 소프트웨어 업그레이드 등의 일괄 관리 작업을 효율적으로 수행할 수 있습니다. 또한 라우터의 웹 관리 패널에 원격으로 액세스하거나 SSH를 통해 라우터 터미널에 연결하여 지역에 관계없이 네트워크 장치를 종단 간 관리할 수 있습니다.

GoodCloud로 다음 작업을 수행할 수 있습니다.

1. 라우터의 실시간 상태 확인
    - 온라인/오프라인 상태 모니터링
    - 실시간 RAM 사용량 및 평균 부하 확인
    - 온라인/오프라인 상태 변경 시 이메일 알림 수신

2. 라우터 원격 설정
    - 라우터 설정 구성(예: SSID 및 비밀번호)
    - 원격 SSH 액세스
    - WebUI 원격 액세스
    - 다른 사람과 라우터 액세스 공유

3. 연결된 클라이언트 원격 모니터링
    - 네트워크에 연결된 장치 확인
    - 실시간 트래픽 모니터링 및 클라이언트 차단
    - 새로운 연결 및 차단 이벤트 발생 시 이메일 알림 수신

4. 일괄 작업 수행
    - 일괄 재부팅
    - 일괄 펌웨어 업그레이드

5. 사이트 간 연결(site-to-site) 설정
    - 가상 사무실: 사무실 네트워크를 다른 지사로 확장
    - 출장: 사무실 시스템에 원격 액세스(예: OA, CRM, MySQL)
    - 스마트 홈: 가정 내 장치에 원격 액세스(예: IP 카메라, NAS)

여러 장치를 관리하면서 일괄 작업, 다중 계정 관리, 맞춤형 솔루션 등의 고급 기능을 사용하려면 부가 서비스 요금제를 선택하세요. 자세한 내용은 [여기](https://www.gl-inet.com/solutions/goodcloud/){target="_blank"}를 클릭하고, 문의 사항은 [support@gl-inet.com](mailto:support@gl-inet.com)으로 연락하세요.

## 클라우드에 장치 연결 {#bind-devices-to-cloud}

장치의 펌웨어 버전에 해당하는 섹션에서 장치 연결 단계를 확인하세요.

### 펌웨어 v4.10 이상 {#for-firmware-v410-and-above}

1. GoodCloud를 활성화하세요.

    라우터의 웹 관리 패널에 로그인하고 **CLOUD SERVICE** -> **GoodCloud**로 이동한 다음 **Get Started**를 클릭하세요.

    ![장치 연결 시작](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind1.png){class="glboxshadow"}

    **GL.iNet Account** 페이지로 이동합니다. **Bind GL.iNet Account via URL**을 클릭하세요.

    ![URL로 계정 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind2.png){class="glboxshadow"}

    팝업 창에서 **Continue**를 클릭하세요. 연결을 완료할 수 있도록 GoodCloud 웹사이트로 이동합니다.

    ![GoodCloud로 이동](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind3.png){class="glboxshadow"}

2. 로그인하여 장치를 연결하세요.

    GL.iNet 계정으로 로그인하세요. 계정이 없으면 가입한 후 로그인하세요.

    ![장치 연결을 위한 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind4.png){class="glboxshadow"}

    로그인한 후 Device ID, 모델, MAC 주소를 포함한 계정 및 장치 정보를 확인하세요. 장치 이름을 지정하고 **Bind**를 클릭하면 라우터가 계정에 연결됩니다.

    ![계정 및 장치 정보 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind5.png){class="glboxshadow" width="423"}

    인증 이메일을 받지 못한 경우 스팸 폴더를 확인하거나 몇 분 후에 다시 시도하세요. 추가 지원이 필요하면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 이메일을 보내세요.

3. 연결 정보를 확인하세요.

    연결이 완료되면 라우터의 웹 관리 패널로 돌아가 **CLOUD SERVICES** -> **GoodCloud**로 이동하세요. 이 페이지에는 GoodCloud 플랫폼으로 이동하는 항목, 장치 식별 정보, 최근 클라우드 로그가 표시됩니다.

    ![장치 연결 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind6.png){class="glboxshadow"}

4. 원격 액세스.

    펌웨어 v4.10에서는 라우터가 GoodCloud에 연결되면 라우터의 웹 관리 패널과 터미널에 대한 원격 액세스가 기본적으로 활성화됩니다.

5. 장치 연결을 해제하세요.

    라우터 연결을 해제하려면 라우터의 웹 관리 패널에 로그인하고 **CLOUD SERVICES** -> **GL.iNet Account**로 이동하세요. **Unbind**를 클릭하세요.

    ![장치 연결 해제](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_unbind.png){class="glboxshadow"}

    또는 GoodCloud 플랫폼의 Bound Devices 목록에서 장치를 제거할 수 있습니다. 라우터 웹 관리 패널도 동기화되어 최신 연결 상태를 표시합니다.

    문제가 발생하면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 이메일을 보내 지원을 요청하세요.

### 펌웨어 v4.7~v4.9 {#for-firmware-v47-to-v49}

1. GoodCloud를 활성화하세요.

    라우터의 웹 관리 패널에 로그인하고 **CLOUD SERVICE** -> **GoodCloud**로 이동하세요.

    **Get Started** 버튼을 클릭하면 오른쪽 위에 Cloud Service 팝업 창이 표시됩니다. **Enable**을 클릭하세요.

    ![클라우드 서비스 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_cloud_service.png){class="glboxshadow"}

2. 로그인하여 장치를 연결하세요.

    ![GoodCloud 로그인](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/goodcloud_login.png){class="glboxshadow"}

    계정이 없으면 가입한 후 로그인하세요. 가입이 완료되면 라우터가 계정에 자동으로 연결됩니다.

    ![GoodCloud 가입](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/sign_up.png){class="glboxshadow"}

    인증 이메일을 받지 못한 경우 스팸 폴더를 확인하거나 몇 분 후에 다시 시도하세요. 추가 지원이 필요하면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 이메일을 보내세요.

3. 연결 정보를 확인하세요.

    연결이 완료되면 라우터의 웹 관리 패널로 돌아가 오른쪽 위의 클라우드 아이콘을 클릭하세요. 사용자 이름, 연결 시간, Device ID, Device MAC, Device S/N을 포함한 연결 정보를 확인할 수 있습니다.

    ![연결 상세 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/binding_details.png){class="glboxshadow"}

4. 원격 액세스를 활성화하세요.

    웹 관리 패널에서 **CLOUD SERVICES** -> **GoodCloud**로 이동하면 라우터의 원격 액세스를 활성화할 수 있습니다.

    ![원격 액세스 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_remote_access.png){class="glboxshadow"}

    - **Remote SSH**: GoodCloud 플랫폼에서 SSH를 통해 라우터 터미널에 원격으로 액세스합니다.

    - **Remote Web Access**: GoodCloud 플랫폼에서 HTTP/HTTPS를 통해 라우터의 웹 관리 패널에 원격으로 액세스합니다.

    - **View Logs**: GoodCloud의 API 호출 로그를 표시합니다.

5. 장치 연결을 해제하세요.

    라우터 연결을 해제하려면 라우터의 웹 관리 패널에 로그인하세요. 오른쪽 위의 클라우드 아이콘을 클릭한 다음 **Unbind**를 클릭하세요.

    ![GoodCloud 장치 연결 해제](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/unbind_router_2.png){class="glboxshadow"}

    또는 GoodCloud 플랫폼의 Bound Devices 목록에서 장치를 제거할 수 있습니다. 라우터 웹 관리 패널도 동기화되어 최신 연결 상태를 표시합니다.

    문제가 발생하면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 이메일을 보내 지원을 요청하세요.

### 펌웨어 v4.6 이하 {#for-firmware-v46-or-earlier}

1. GoodCloud를 활성화하세요.

    라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **GoodCloud**로 이동하세요. 스위치를 켜서 GoodCloud를 활성화하세요.

    ![GoodCloud 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_goodcloud_1.png){class="glboxshadow"}

    필요하면 **Remote SSH**와 **Remote Web Access**를 활성화하고 가장 가까운 서버를 선택하세요. **Terms of Service & Privacy Policy**를 읽고 동의한 다음 **Apply**를 클릭하세요.

    ![GoodCloud 서비스 및 서버 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_goodcloud_2.png){class="glboxshadow"}

    - **Remote SSH**: GoodCloud 플랫폼에서 SSH를 통해 라우터 터미널에 원격으로 액세스합니다.

    - **Remote Web Access**: GoodCloud 플랫폼에서 HTTP/HTTPS를 통해 라우터의 웹 관리 패널에 원격으로 액세스합니다.

    - **Data Server**: 장치 위치에서 가장 가까운 서버를 선택하세요. 옵션은 Asia Pacific (Japan), America (Oregon), Europe (Ireland)의 세 가지입니다.

2. 계정을 만드세요.

    [GoodCloud](https://www.goodcloud.xyz){target="_blank"}에 방문하여 가입하고 로그인하세요.

    인증 이메일을 받지 못한 경우 스팸 폴더를 확인하거나 몇 분 후에 다시 시도하세요. 추가 지원이 필요하면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 이메일을 보내세요.

3. 장치를 추가하세요.

    클라우드 플랫폼에서 **Devices** -> **Bound Devices** -> **Add Devices**로 이동하세요.

    ![장치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_1.png){class="glboxshadow"}

    장치를 GoodCloud 계정에 연결하는 방법은 Auto Discover, Manually Add, Bulk Import의 세 가지입니다.

    ??? "Auto Discover"

        라우터와 GoodCloud 웹사이트에 접속하는 장치가 같은 네트워크에 있으면 **Auto discover**를 사용할 수 있습니다.

        드롭다운 목록에서 장치를 선택하고 **DDNS / Device ID**를 입력하세요. 이 정보는 라우터 밑면 또는 웹 관리 패널의 GoodCloud 페이지에서 확인할 수 있습니다.

        ![자동 검색으로 장치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_auto.jpg){class="glboxshadow"}

        Device ID를 찾으려면 [이 링크](../faq/where_to_find_the_device_id_mac_sn.md)를 참조하세요.

    ??? "Manually Add"

        장치가 목록에 없으면 **Manually add**를 클릭하고 라우터의 상세 정보를 입력하세요. 필요한 모든 정보는 라우터 밑면 또는 웹 관리 패널의 GoodCloud 페이지에서 확인할 수 있습니다.

        ![장치 수동 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_manual.jpg){class="glboxshadow"}

    ??? "Bulk Import"

        **Bulk Import**는 많은 장치를 관리하는 사용자를 위한 기능입니다. Microsoft Excel 파일을 통해 여러 장치를 가져올 수 있습니다.

        ![장치 일괄 가져오기](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_bulk.jpg){class="glboxshadow"}

4. 연결 정보를 확인하세요.

    연결이 완료되면 라우터의 웹 관리 패널로 돌아가 **APPLICATIONS** -> **GoodCloud**로 이동하세요. 이 페이지에는 사용자 이름과 연결 시간을 포함한 연결 정보가 표시됩니다.

    ![GoodCloud 연결 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/bind_info.png){class="glboxshadow"}

5. 장치 연결을 해제하세요.

    라우터 연결을 해제하려면 라우터의 웹 관리 패널에 로그인하고 **APPLICATION** -> **GoodCloud**로 이동한 다음 **Unbind**를 클릭하세요.

    ![GoodCloud 장치 연결 해제](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/unbind_router_1.png){class="glboxshadow"}

    또는 GoodCloud 플랫폼의 Bound Devices 목록에서 장치를 제거할 수 있습니다. 라우터 웹 관리 패널도 동기화되어 최신 연결 상태를 표시합니다.

    문제가 발생하면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 이메일을 보내 지원을 요청하세요.

## 장치 관리 {#manage-devices}

### 시스템 정보 및 작업 {#system-info-and-actions}

[GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**에서 계정에 연결된 모든 장치의 시스템 정보(예: 모델, 버전, MAC 주소, IP 주소)와 상태(예: 온라인, 오프라인)를 확인할 수 있습니다.

![장치 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/devices_info.png){class="glboxshadow"}

장치를 선택하면 오른쪽 위에서 설정 변경, 펌웨어 업데이트, 장치 원격 액세스, 재부팅, 초기화 등의 작업을 수행할 수 있습니다.

![장치 작업 메뉴 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_actions1.png){class="glboxshadow"}

![장치 작업 메뉴 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_actions2.jpg){class="glboxshadow"}

목록 머리글 맨 오른쪽의 톱니바퀴 아이콘을 클릭하면 표시할 열과 순서를 지정하여 중요한 장치 정보를 중심으로 확인할 수 있습니다.

![표시할 열 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/column_display.png){class="glboxshadow"}

### 장치 상세 정보 {#device-details}

[GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**에서 장치 이름을 클릭하면 장치 상세 페이지로 이동합니다. 여기에는 라우터의 기본 정보, 통계 데이터, 네트워크 설정, 클라이언트 목록 등이 표시됩니다.

![장치 상세 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_details.png){class="glboxshadow"}

#### 기본 정보 {#basic-info}

![기본 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/basic_info.png){class="glboxshadow"}

#### 통계 {#statistics}

![통계](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/statistics.png){class="glboxshadow"}

#### 네트워크 설정 {#network-settings}

이 페이지에는 라우터의 네트워크 구성과 Wi-Fi 설정이 표시됩니다.

![네트워크 상태 개요](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_overview.png){class="glboxshadow"}

#### 클라이언트 목록 {#clients-list}

![클라이언트 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/clients_list.png){class="glboxshadow"}

## 원격 액세스 {#remote-access}

[GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**에서 액세스하려는 장치의 이름을 클릭하여 상세 페이지로 이동하면 오른쪽 위에 원격 작업이 표시됩니다.

![원격 액세스 메뉴](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/remote_access.png){class="glboxshadow"}

### 원격 GUI {#remote-gui}

**Remote GUI**를 클릭하면 라우터의 웹 관리 패널에 원격으로 액세스할 수 있습니다.

![웹 관리 패널 원격 액세스](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/remote_web_admin_panel.png){class="glboxshadow"}

이 옵션이 회색으로 표시되거나 사용할 수 없으면 해당 기능이 비활성화되어 있을 가능성이 높습니다. GoodCloud로 액세스하기 전에 먼저 라우터의 웹 관리 패널에서 활성화하세요.

이 옵션을 클릭할 수 있지만 반응이 없으면 브라우저의 시크릿 모드/InPrivate 모드를 사용해 보세요.

### 원격 SSH {#remote-ssh}

**Remote SSH**를 클릭하면 SSH를 통해 라우터 터미널에 원격으로 액세스할 수 있습니다.

![장치 터미널 원격 액세스](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/remote_terminal.png){class="glboxshadow"}

이 옵션이 회색으로 표시되거나 사용할 수 없으면 해당 기능이 비활성화되어 있을 가능성이 높습니다. GoodCloud로 액세스하기 전에 먼저 라우터의 웹 관리 패널에서 활성화하세요.

이 옵션을 클릭할 수 있지만 반응이 없으면 브라우저의 시크릿 모드/InPrivate 모드를 사용해 보세요.

## 설정 변경 {#modify-settings}

하나 또는 여러 장치의 여러 매개변수를 설정할 수 있습니다.

[GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**에서 설정할 장치를 선택하고 오른쪽 위의 **Settings** -> **Modify Settings**를 클릭하세요.

![장치 설정 변경 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/modify_settings_1.png){class="glboxshadow"}

여기에서 무선, 이더넷, 보안, 포트 포워딩, LAN 및 시스템 설정을 포함한 라우터의 네트워크 설정을 확인하고 변경할 수 있습니다.

![장치 설정 변경 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/modify_settings_2.png){class="glboxshadow"}

## 이메일 알림 {#email-alarm}

장치 상태가 변경되거나(온라인/오프라인) 새로운 클라이언트가 연결될 때 이메일 알림을 받도록 설정할 수 있습니다.

[GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Notifications**에서 오른쪽 위의 **Add Rule** 버튼을 클릭하세요.

![알림 규칙 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications1.png){class="glboxshadow"}

모니터링할 장치를 선택하고 **Next**를 클릭하세요.

![모니터링할 장치 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications2.png){class="glboxshadow"}

장치 온라인/오프라인 상태 등의 트리거 이벤트를 선택하고 **Next**를 클릭하세요.

![트리거 이벤트 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications3.png){class="glboxshadow"}

![알림 이벤트 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications4.png){class="glboxshadow"}

규칙 설정을 확인하고 **Apply**를 클릭하세요.

![알림 규칙 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications5.png){class="glboxshadow"}

Notifications 목록에서 생성한 알림 규칙을 확인할 수 있습니다. 개인 사용자는 알림 규칙을 하나만 생성할 수 있습니다. 장치 일괄 관리가 필요하면 요금제 업그레이드를 위해 문의하세요.

![알림 규칙 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications6.png){class="glboxshadow"}

## 펌웨어 업그레이드 {#upgrade-firmware}

**참고**:

1. 표준 펌웨어 업데이트는 조직에 속하지 않은 개인 GoodCloud 계정에서만 사용할 수 있습니다. 장치가 최신 상태가 아닌데 업데이트가 표시되지 않으면 조직을 탈퇴한 후 다시 확인해 보세요. 조직을 탈퇴하면 해당 조직에서 계정이 제거되므로 다시 가입하려면 새로운 초대가 필요합니다.

2. 연결된 장치가 오프라인 상태여도 업그레이드 작업을 제출할 수 있습니다. 예약되지 않은 업그레이드는 장치가 온라인 상태가 되면 실행됩니다. 예약된 업그레이드는 지정한 시간에 장치가 온라인 상태이면 실행되며, 그렇지 않으면 장치가 다시 온라인 상태가 될 때 실행됩니다. 작업을 다시 제출할 필요는 없습니다.

GoodCloud에 연결된 장치의 펌웨어를 개별적으로 또는 일괄적으로 업그레이드할 수 있습니다.

[GoodCloud](https://www.goodcloud.xyz){target="_blank"}에서 **Devices** -> **Bound Devices**로 이동하세요. 업데이트가 있는 장치의 펌웨어 버전 옆에 빨간 점이 있는 업그레이드 아이콘이 표시됩니다.

![펌웨어 업데이트 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-1.png){class="glboxshadow"}

업그레이드할 장치를 선택한 다음 **Settings**를 클릭하고 **Upgrade Firmware**를 선택하세요.

![펌웨어 업그레이드 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-2.png){class="glboxshadow"}

팝업 창에서 각 작업의 **Target Version**을 선택하세요. 나중에 업그레이드하도록 예약하려면 **Scheduled Running**을 활성화하고 실행 시간을 설정하세요. 그런 다음 **Next**를 클릭하세요.

![대상 버전 및 예약 시간 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-3.png){class="glboxshadow" width=700}

선택한 장치와 펌웨어 버전을 확인하고 **Apply**를 클릭하세요.

![펌웨어 업그레이드 확인](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-4.png){class="glboxshadow" width=700}

## 사이트 간 연결 {#site-to-site}

[GoodCloud 사이트 간 연결](../tutorials/goodcloud_site_to_site.md)을 참조하세요.

## GoodCloud와 VPN {#goodcloud-and-vpn}

라우터에서 **GoodCloud**와 **VPN client**를 동시에 활성화하면 라우터와 GoodCloud 서버 간 연결은 기본적으로 VPN을 통과하지 않습니다. 이를 통해 GoodCloud 서비스에 더욱 안정적으로 연결할 수 있습니다.

GoodCloud 연결이 VPN을 통과하도록 하려면 라우터의 웹 관리 패널에서 이 설정을 변경할 수 있습니다. VPN -> VPN Dashboard -> VPN Client -> Options로 이동하고 "Services from GL.iNet Use VPN" 옵션을 활성화하세요.

![GL.iNet 서비스의 VPN 사용 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/goodcloud_vpn.png){class="glboxshadow"}

GoodCloud 트래픽을 VPN을 통해 라우팅하면 클라우드 연결의 안정성에 영향을 줄 수 있으며, 특히 다음과 같은 경우에 주의하세요.

* VPN 연결이 불안정한 경우
* VPN 제공업체가 GoodCloud 트래픽을 필터링하거나 차단하는 경우
* VPN으로 인해 연결 지연 시간이 크게 늘어나는 경우

일반적으로 최적의 성능과 안정성을 위해 GoodCloud가 VPN을 우회하는 기본 설정을 유지하는 것이 좋습니다.

## 로그 보기 {#view-logs}

필요에 따라 Activity Logs, Device Logs, Upgrade Logs, Alert Logs, Device Settings Logs를 포함한 GoodCloud 로그를 확인할 수 있습니다.

[GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Logs**에서 드롭다운 목록으로 확인할 로그를 선택하세요.

![로그 보기](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/view_logs.png){class="glboxshadow"}

## 클라우드 비활성화 {#disable-cloud}

장치를 더 이상 클라우드 플랫폼에 연결하지 않으려면 라우터의 웹 관리 패널에서 클라우드 서비스를 비활성화할 수 있습니다.

??? "펌웨어 v4.6 이하"

    라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **GoodCloud**로 이동하세요. 스위치를 꺼서 GoodCloud를 비활성화한 다음 **Apply**를 클릭하세요.

    ![클라우드 서비스 비활성화 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disable_cloud_1.jpg){class="glboxshadow"}

    비활성화하면 화면이 다음과 같이 표시됩니다.

    ![클라우드 비활성화 상태 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disabled_cloud.png){class="glboxshadow"}

??? "펌웨어 v4.7~v4.9"

    라우터의 웹 관리 패널에 로그인하고 오른쪽 위의 클라우드 아이콘을 클릭하세요. **Cloud Service** 팝업에서 톱니바퀴 아이콘을 클릭하고 **Disable**을 선택하세요.

    ![클라우드 서비스 비활성화 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disable_cloud_2.png){class="glboxshadow"}

    비활성화하면 화면이 다음과 같이 표시됩니다.

    ![클라우드 비활성화 상태 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disabled_cloud_2.png){class="glboxshadow"}

??? "펌웨어 v4.10 이상"

    라우터의 웹 관리 패널에 로그인하고 오른쪽 위의 클라우드 아이콘을 클릭하세요. **GL.iNet Account** 페이지로 이동합니다.

    ![계정 관리 페이지로 이동](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_disable_cloud_1.png){class="glboxshadow"}

    **Unbind**를 클릭하여 라우터와 계정의 연결을 해제하면 클라우드 서비스가 자동으로 비활성화됩니다.

    ![계정 연결 해제 및 클라우드 비활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_disable_cloud_2.png){class="glboxshadow"}

## 계정 삭제 {#delete-account}

더 이상 사용하지 않는 계정은 보안을 위해 삭제할 수 있습니다.

[GoodCloud](https://www.goodcloud.xyz){target="_blank"} 플랫폼에서 오른쪽 위의 사용자 이름을 클릭하고 **Personal Center**를 선택하세요. 페이지 맨 아래로 스크롤하여 **Delete Account**를 클릭하세요.

![계정 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/delete_account.png){class="glboxshadow"}

!!! Note

    삭제하면 관련 서비스, 데이터, 개인 정보가 모두 영구적으로 삭제되며 복구할 수 없습니다.

    계정이 조직에 속해 있으면 계정을 삭제하기 전에 먼저 모든 조직을 탈퇴하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
