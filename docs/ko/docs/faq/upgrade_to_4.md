# 펌웨어 4.x로 업그레이드하는 방법 {#how-to-upgrade-to-firmware-4x}

**이 문서는 오래되었으며 더 이상 유지 관리되지 않습니다. 최신 업그레이드 가이드는 [여기](../interface_guide/upgrade.md)를 클릭하세요.**

---

아래 단계에 따라 라우터의 펌웨어를 3.x에서 4.x로 업그레이드하세요.

참고: v3.x에서 v4.x로 업그레이드할 때는 설정을 유지하지 마세요. 설정을 유지하면 불안정한 동작이 발생할 수 있습니다. 업그레이드 전에 중요한 설정을 백업하세요.

GL-B1300과 GL-S1300은 펌웨어 v4.x에서 메시 기능을 지원하지 않습니다.

---

## 방법 1. 로컬 업그레이드 {#method-1-local-upgrade}

웹 관리 패널에서 펌웨어를 업그레이드할 수 있습니다.

1. 먼저 펌웨어를 3.x 계열의 최신 안정 버전으로 업그레이드하세요.

2. [여기](https://dl.gl-inet.com){target="_blank"}에서 4.x 펌웨어를 다운로드하세요. 반드시 **일반 업그레이드용 펌웨어를 다운로드하세요**.

3. 웹 관리 패널에 로그인한 다음 **Upgrade** -> **Local Upgrade**로 이동하세요. 방금 다운로드한 펌웨어 파일을 업로드하세요.

    **참고:** 4.x 펌웨어는 3.x 펌웨어와 호환되지 않습니다. 3.x 펌웨어에서 업그레이드할 때는 설정을 **유지하지 마세요**.

    ![로컬 업그레이드 화면](https://static.gl-inet.com/docs/router/en/4/faq/upgrade_to_4/ax1800_upgrade_4.png){class="glboxshadow gl-90-desktop"}

## 방법 2. U-Boot 업그레이드 {#method-2-u-boot-upgrade}

1. [여기](https://dl.gl-inet.com){target="_blank"}에서 4.x 펌웨어를 다운로드하세요. 반드시 **U-Boot용 펌웨어를 다운로드하세요**.

2. [U-Boot](debrick.md) 가이드를 참고하여 펌웨어를 설치하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
