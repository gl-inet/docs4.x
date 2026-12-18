# 브라우저 경고: 연결이 비공개로 설정되어 있지 않습니다 {#warning-from-your-browser-your-connection-is-not-private}

GL.iNet 라우터를 처음 설정할 때 브라우저에 "연결이 비공개로 설정되어 있지 않습니다"라는 경고가 표시될 수 있습니다.

![브라우저의 연결 보안 경고](https://static.gl-inet.com/docs/router/en/4/faq/warning_from_your_browser/alert.jpg){class="glboxshadow"}

이는 브라우저가 신뢰할 수 있는 SSL/TLS 인증서가 없는 웹사이트를 감지했을 때 표시하는 표준 보안 경고입니다.

브라우저는 일반적으로 타사 인증 기관(CA)이 발급한 인증서를 신뢰하도록 설계되어 있습니다. 하지만 GL.iNet 라우터는 CA가 발급하지 않은 자체 서명 인증서를 사용합니다. 따라서 브라우저는 이를 안전하지 않은 것으로 표시하고 이 경고를 보여 줍니다.

## 192.168.8.1에 접속해도 안전한가요? {#is-it-safe-to-browse-19216881}

GL.iNet은 네트워크 보안을 중요하게 생각합니다. 초기 설정은 전적으로 로컬에서 진행되므로 인터넷 연결이 필요하지 않습니다.

설정 중 GL.iNet 라우터의 Wi-Fi에 연결하면 **"Connected, No internet"**이 표시될 수 있습니다. 구성 중에는 라우터가 독립적인 로컬 네트워크에서 작동하므로 정상적인 현상입니다.

![인터넷 연결이 없는 Wi-Fi 연결 상태](https://static.gl-inet.com/docs/router/en/4/faq/warning_from_your_browser/nointernet.jpg){class="glboxshadow"}

마찬가지로 IP **192.168.8.1**은 라우터 자체에 할당된 사설 로컬 IP 주소입니다. 공개 웹사이트가 아니라 기기의 로컬 관리 패널에 접속하는 데 사용됩니다.

연결이 전적으로 로컬에서 이루어지고 설정 중에는 인터넷 액세스가 필요하지 않으므로 **개인정보가 유출될 위험이 없습니다**. 따라서 안전하고 격리된 환경에서 라우터를 구성할 수 있습니다.

## 경고가 계속 표시되는 이유는 무엇인가요? {#why-do-i-still-get-a-warning}

브라우저는 일반적으로 사전 설정된 설정용 IP 주소와 일반 웹사이트를 구분하지 않습니다. 모든 IP 주소를 웹사이트로 취급하며, HTTPS 연결이 SSL/TLS 인증서로 보호되어 있을 것으로 기대합니다.

GL.iNet 라우터도 SSL/TLS 인증서를 사용하지만, 타사 인증 기관(CA)이 발급한 인증서가 아닌 자체 서명 인증서입니다. 이 IP는 사설 로컬 네트워크에 있으므로 안전하게 접속할 수 있지만, 브라우저는 여전히 이를 "안전하지 않음"으로 판단하기 때문에 경고를 표시합니다.

## 이 경고가 표시되면 어떻게 해야 하나요? {#what-can-i-do-with-this-warning}

**Advanced**를 클릭한 다음 **Continue to 192.168.8.1**을 클릭하세요.

![고급 옵션에서 192.168.8.1로 계속 이동](https://static.gl-inet.com/docs/router/en/4/faq/warning_from_your_browser/continue.jpg){class="glboxshadow"}

그러면 웹 관리 패널로 이동합니다.

![웹 관리 패널 설정 화면](https://static.gl-inet.com/docs/router/en/4/faq/warning_from_your_browser/setup.jpg){class="glboxshadow"}

## 라우터에 SSL 인증서를 추가할 수 있나요? {#can-i-add-an-ssl-certificate-in-the-router}

예, GLiNet 라우터에 SSL 인증서를 추가할 수 있습니다.

[SSL 인증서 추가 방법](../faq/use_https_for_adh.md)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
