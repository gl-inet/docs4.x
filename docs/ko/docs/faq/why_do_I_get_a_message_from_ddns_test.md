# DDNS 테스트에서 메시지가 표시되는 이유는 무엇인가요? {#why-do-i-get-a-message-from-ddns-test}

Dynamic DNS 페이지에서 DDNS 테스트를 실행하면 아래와 같은 메시지가 표시될 수 있습니다.

**"The IP address from DDNS domain resolution is not the same as the WAN IP of the device."**

**"You need an Internet Public IP address to use Dynamic DNS."**

![DDNS 테스트 결과에 표시된 네트워크 상태 안내 메시지](https://static.gl-inet.com/docs/router/en/4/faq/warning_on_ddns_test/ddnstest.jpg){class="glboxshadow"}

이 메시지는 **경고**나 **오류**가 아니라 라우터의 네트워크 상태를 알려 주는 안내입니다.

이 결과는 일반적으로 네트워크 내에서 라우터가 놓인 위치를 나타냅니다. 예를 들어 GL.iNet 라우터가 홈 네트워크의 보조 라우터로 구성되어 있으면 이 메시지가 표시됩니다.

주 라우터에서 포트 포워딩을 설정했더라도 이 메시지는 사라지지 않습니다. 단지 라우터가 NAT 뒤에 있음을 나타내기 때문입니다.

NAT를 통해 서비스를 외부에 공개해야 하는 경우(예: 원격 액세스)에는 추가 설정이 필요합니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
