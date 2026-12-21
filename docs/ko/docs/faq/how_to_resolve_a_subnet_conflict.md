# LAN 서브넷 충돌을 해결하는 방법 {#how-to-resolve-a-lan-subnet-conflict}

가정용 라우터에서 GL.iNet 라우터의 WAN 포트로 이더넷 케이블을 연결하면 다음 메시지가 표시될 수 있습니다.

**"LAN subnet is in conflict with the WAN subnet. Please Change LAN Subnet to a different address."**

![LAN 서브넷 충돌 메시지](https://static.gl-inet.com/docs/router/en/4/faq/what_should_i_do_with_subnet_conflict/conflict.jpg){class="glboxshadow"}

이는 가정용 라우터가 GL.iNet 라우터와 동일한 LAN IP 주소를 사용하기 때문이며, 이를 LAN 충돌이라고 합니다.

다음 단계에 따라 LAN 서브넷을 변경하세요.

## 1. LAN 서브넷 변경하기 {#1-change-lan-subnet}

**Change LAN Subnet** 링크를 클릭하면 **LAN** 설정 페이지로 이동합니다.

![LAN IP 주소 변경](https://static.gl-inet.com/docs/router/en/4/faq/what_should_i_do_with_subnet_conflict/change_lan_ip.png){class="glboxshadow"}

두 번째 점 뒤의 숫자(기본값은 **8**)를 다른 숫자로 변경하세요. 예를 들어 192.168.10.1로 변경한 다음 **Apply**를 클릭하세요.

변경 후 몇 초 동안 기다리면 페이지가 새로고침되고 변경된 IP 주소인 **192.168.10.1**로 자동 이동합니다. 서브넷 충돌 메시지가 사라진 것을 확인할 수 있습니다.

페이지가 자동으로 이동하지 않으면 다음 단계로 진행하세요.

## 2. 새 LAN IP 주소로 로그인하기 {#2-login-with-new-lan-ip}

주소 표시줄에 변경된 LAN IP 주소를 직접 입력하고 Enter 키를 누르세요.

![새 LAN IP 주소로 로그인](https://static.gl-inet.com/docs/router/en/4/faq/what_should_i_do_with_subnet_conflict/login.png){class="glboxshadow gl-90-desktop"}

관리자 비밀번호로 로그인하면 서브넷 충돌 메시지가 사라집니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
