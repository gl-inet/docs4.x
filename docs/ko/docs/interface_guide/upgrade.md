# 업그레이드 {#upgrade}

웹 관리 패널 왼쪽에서 **SYSTEM** -> **Upgrade**로 이동하여 라우터 펌웨어를 업데이트하세요.

일부 셀룰러 모델에서는 필요한 경우 모듈 버전도 업그레이드할 수 있습니다. [모뎀 업그레이드](#modem-upgrade)를 참조하세요.

!!! Warning

    업그레이드 중에는 전원을 계속 켜 두세요. 라우터의 전원을 **절대로 끄지 마세요**. 업그레이드가 완료되면 장치가 자동으로 재부팅되며, 이 과정은 몇 분 정도 걸릴 수 있습니다.

## 펌웨어 업그레이드 {#firmware-upgrade}

### 온라인 업그레이드 {#online-upgrade}

온라인 업그레이드는 인터넷을 통해 최신 공식 펌웨어를 자동으로 확인하고 라우터에서 직접 다운로드와 플래싱을 완료합니다. 라우터가 인터넷에 연결되어 있으면 클릭 한 번으로 공식 펌웨어를 편리하게 업데이트할 수 있습니다.

**Firmware Online Upgrade**에서 현재 펌웨어 버전을 확인할 수 있습니다.

![펌웨어 온라인 업그레이드](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_upgrade.png){class="glboxshadow"}

- **Accept Preview Plan**

    이 옵션을 활성화하면 정식 버전이 출시되기 전에 새로운 기능을 사용해 보고 피드백을 제공할 수 있습니다. 이러한 업그레이드 버전은 불안정할 수 있습니다.

**참고**: 온라인 업그레이드 시 **Download Failed**가 표시되면 **SYSTEM** -> **Time Zone**으로 이동하여 시간대 오류를 수정하세요(브라우저와 동기화).

![온라인 업그레이드 다운로드 실패](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_download_failed.jpg){class="glboxshadow" width="360"}

![시간대 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/time_zone.png){class="glboxshadow"}

### 로컬 업그레이드 {#local-upgrade}

로컬 업그레이드는 펌웨어 파일을 수동으로 업로드하여 플래싱하는 기능입니다. 이를 통해 특정 버전으로 업그레이드하거나 다운그레이드할 수 있으며, 베타 펌웨어를 설치하여 새로 추가된 기능을 테스트할 수도 있습니다.

먼저 [다운로드 센터](https://dl.gl-inet.com){target="_blank"}에서 펌웨어 파일을 다운로드한 다음 **Firmware Local Upgrade**로 이동하세요.

![펌웨어 로컬 업그레이드](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade.png){class="glboxshadow"}

파일을 선택하거나 업로드 영역으로 끌어다 놓으세요. 시스템이 펌웨어를 검증합니다.

![업로드한 펌웨어 검증 결과](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade_uploaded.png){class="glboxshadow"}

- **Keep Settings:** 이 옵션을 활성화하면 현재 설정이 유지됩니다. 펌웨어를 다운그레이드할 때는 이 옵션을 선택하지 마세요.

    **참고**: 업그레이드 전에 추가 패키지를 설치했다면 업그레이드 후 라우터가 인터넷에 연결되어 있는지 확인하세요. 그런 다음 **APPLICATIONS** -> **Plug-ins**를 열어 패키지의 자동 다운로드 및 재설치를 시작하세요.

**Install**을 클릭하여 업그레이드하세요.

## 모뎀 업그레이드 {#modem-upgrade}

GL.iNet 셀룰러 라우터에서는 웹 관리 패널을 통해 셀룰러 모뎀 펌웨어를 업그레이드할 수 있습니다.

셀룰러 네트워크 연결에 실패하거나 연결이 불안정할 때 셀룰러 모듈 업그레이드를 시도할 수 있습니다. 모뎀 업그레이드를 진행하기 전에 기술 지원팀에 문의하여 문제를 진단하는 것이 좋습니다.

### 온라인 업그레이드 {#online-upgrade_1}

여기에서 현재 셀룰러 모뎀 버전을 확인할 수 있습니다. 라우터가 인터넷에 연결되어 있으면 제조업체 서버에서 최신 셀룰러 모뎀 버전을 자동으로 확인하여 업데이트 과정을 간소화합니다.

![모뎀 온라인 업그레이드](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_online_upgrade.png){class="glboxshadow"}

### 로컬 업그레이드 {#local-upgrade_1}

필요한 경우 컴퓨터에서 모뎀 펌웨어 파일을 수동으로 업로드하여 셀룰러 모뎀을 업데이트하세요.

![모뎀 로컬 업그레이드](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_local_upgrade.png){class="glboxshadow"}

## DPI 온라인 업그레이드 {#dpi-online-upgrade}

**참고**: 이 기능은 펌웨어 v4.11에서 도입되었습니다.

DPI 온라인 업그레이드는 DPI 엔진과 시그니처 데이터베이스의 업데이트를 확인하고 적용하여 Data Statistics, Content Filter 및 기타 DPI 관련 기능에서 트래픽을 정확하게 식별할 수 있도록 합니다.

새 DPI 데이터베이스 버전을 사용할 수 있게 되면 이 페이지에 표시됩니다. **Upgrade**를 클릭하여 최신 버전으로 업데이트하세요.

![dpi upgrade available](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/dpi_upgrade111.png){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
