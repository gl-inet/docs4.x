# eSIM 프로필 설치에 실패하면 어떻게 해야 하나요? {#what-should-i-do-if-esim-profile-installation-fails}

GL.iNet 라우터에 eSIM 프로필을 추가하려고 할 때 설치에 실패하면 다음 단계에 따라 문제를 해결하세요.

1. 라우터가 인터넷에 연결되어 있는지 확인하세요.

    라우터가 인터넷에 정상적으로 연결되어 있는지 확인하세요. 네트워크가 불안정하면 eSIM 프로필 업로드에 영향을 주어 라우터가 프로필을 가져오거나 설치하지 못할 수 있습니다.

    가능하다면 라우터를 다른 네트워크(예: 스마트폰 핫스팟 또는 공용 Wi-Fi 네트워크)에 연결한 다음 eSIM 프로필을 다시 업로드하여 테스트하세요.

2. DNS 설정을 변경하세요.

    인터넷이 정상적으로 작동하면 라우터의 웹 관리 패널에 로그인하고 **NETWORK** -> **DNS**로 이동하세요.

    DNS Mode를 **Manual DNS**로 변경하고, 테스트를 위해 라우터의 DNS 서버를 Google DNS(`8.8.8.8`, `8.8.4.4`) 또는 Cloudflare DNS(`1.1.1.1`, `1.0.0.1`)와 같은 다른 공용 DNS 서버로 설정하세요.

    **Apply**를 클릭하여 변경 사항을 저장한 다음 eSIM 프로필을 다시 업로드하세요.

    ![수동 DNS 설정](https://static.gl-inet.com/docs/router/en/4/faq/esim_profile_installation_failed/manual_dns.jpg){class="glboxshadow"}

3. AdGuard Home을 비활성화하세요.

    라우터에서 AdGuard Home을 사용할 수 있고 활성화되어 있다면, 이를 비활성화한 다음 eSIM 프로필 설치를 다시 시도하세요.

4. eSIM 프로필을 사용할 수 있는지 확인하세요.

    해당 eSIM 프로필 또는 QR 코드가 다른 기기에서 이미 활성화되었거나 설치되었는지 확인하세요.

    대부분의 eSIM 프로필은 한 번만 설치할 수 있으며 여러 기기에서 활성화할 수 없습니다. 가능하다면 eSIM 서비스 제공업체에 문의하여 현재 eSIM 프로필을 사용할 수 있는지 확인하세요. eSIM QR 코드(또는 활성화 코드)가 만료되었다면 새 코드를 발급받은 다음 라우터에 다시 업로드하세요.

5. 활성화 코드를 확인하세요.

    올바른 형식의 QR 코드에는 **LPA:**로 시작하는 활성화 코드가 표시됩니다. 하지만 일부 비표준 QR 코드에는 LPA 접두사 없이 활성화 코드만 포함되어 있을 수 있습니다. 이 경우 코드 맨 앞에 `LPA:`를 직접 추가한 다음 Install 버튼을 클릭하세요.

    ![활성화 코드](https://static.gl-inet.com/docs/router/en/4/faq/esim_profile_installation_failed/activation_code.jpg){class="glboxshadow" width="600"}

6. 확인 코드가 필요한지 확인하세요.

    일부 eSIM 프로필(예: Smarty eSIM)은 설치 중에 확인 코드를 입력해야 합니다. eSIM 패키지 또는 설치 가이드에서 확인 코드가 필요한지 확인하세요. 필요한 경우 올바른 코드를 입력하세요.

    ![확인 코드](https://static.gl-inet.com/docs/router/en/4/faq/esim_profile_installation_failed/confirmation_code.jpg){class="glboxshadow" width="600"}

7. 위 단계로 문제가 해결되지 않으면 eSIM Management 페이지에서 eSIM 로그를 내보내세요.

    ![로그 내보내기](https://static.gl-inet.com/docs/router/en/4/faq/esim_profile_installation_failed/export_log.png){class="glboxshadow"}

    그런 다음 로그와 아래 주요 정보를 [support@gl-inet.com](mailto:support@gl-inet.com)으로 보내 추가 지원을 요청하세요.

    - 발생한 문제
    - 이미 시도한 문제 해결 방법(있는 경우)
    - 이용 중인 eSIM 제공업체

---
