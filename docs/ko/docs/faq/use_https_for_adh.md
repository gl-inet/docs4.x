# HTTPS로 GL.iNet 라우터와 Adguard Home에 접속하기 {#access-glinet-router-and-adguard-home-via-https}

HTTPS로 GL.iNet 라우터와 Adguard Home에 접속하려면 다음 단계를 따르세요.

## 1. GL.iNet 라우터의 인증서와 키 업데이트 {#1-update-certificate-and-key-in-glinet-router}

먼저 SSL 인증서를 발급받거나 자체 서명 SSL 인증서를 사용하세요.

그런 다음 SSH로 GL.iNet 라우터에 접속하거나 WinSCP를 사용하여 업데이트된 인증서와 키를 GL.iNet 라우터에 업로드하세요. 경로는 다음과 같습니다.

`/etc/nginx/nginx.cer`

`/etc/nginx/nginx.key`

## 2. AdGuard Home 활성화 {#2-enable-adguard-home}

GL.inet 웹 관리 패널에 로그인하고 APPLICATIONS -> AdGuard Home으로 이동하여 AdGuard Home을 활성화하세요.

![AdGuard Home 활성화](https://static.gl-inet.com/docs/router/en/4/faq/SSL/enableadh.jpg){class="glboxshadow"}

그런 다음 이 페이지 상단의 **Settings Page**를 클릭하면 Adguard Home 설정 페이지로 이동합니다.

![Adguard Home 설정 페이지로 이동](https://static.gl-inet.com/docs/router/en/4/faq/SSL/gosettings.jpg){class="glboxshadow"}

## 3. 암호화 설정 편집 {#3-edit-encryption-settings}

Adguard Home 설정 페이지에서 Settings -> Encryption settings로 이동하세요.

![암호화 설정](https://static.gl-inet.com/docs/router/en/4/faq/SSL/encryption.jpg){class="glboxshadow"}

왼쪽 상단의 Enable Encryption 확인란을 선택하고 HTTPS 포트에 3001을 입력하세요.

![HTTPS 포트에 3001 입력](https://static.gl-inet.com/docs/router/en/4/faq/SSL/3001.jpg){class="glboxshadow"}

업데이트된 인증서와 키의 경로를 추가하고 Save를 클릭하세요.

![인증서와 키 경로 추가](https://static.gl-inet.com/docs/router/en/4/faq/SSL/addcertpath.jpg){class="glboxshadow"}

이제 HTTPS로 **192.168.8.1** 또는 **192.168.8.1:3001**에 접속할 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
