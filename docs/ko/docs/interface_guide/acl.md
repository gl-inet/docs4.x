# ACL {#acl}

**참고**: ACL 기능은 펌웨어 v4.9에서 도입되었습니다.

---

ACL은 Access Control List(액세스 제어 목록)의 약자로, 연결 프로토콜, 기기 주소 및 포트를 기준으로 네트워크 트래픽을 관리하는 규칙을 만들 수 있습니다. 네트워크 액세스를 허용하거나 차단할지를 제어합니다. 여러 ACL 규칙이 충돌하면 시스템은 우선순위가 더 높은 규칙을 적용합니다.

ACL은 포트 포워딩과 다르게 작동합니다. ACL은 주로 보안을 위해 네트워크 액세스를 허용하거나 차단하는 반면, 포트 포워딩은 외부 트래픽을 로컬 네트워크의 특정 기기로 전달하여 로컬 서비스에 원격으로 액세스할 수 있게 합니다.

---

웹 관리 패널의 왼쪽에서 **SECURITY** -> **ACL**로 이동하세요.

오른쪽의 **Add Rule** 버튼을 클릭하세요.

![ACL 규칙 추가 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/acl/add_rule1.png){class="glboxshadow"}

팝업 창에서 ACL 규칙을 만든 다음 **Apply**를 클릭하세요.

![ACL 규칙 추가 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/acl/add_rule2.png){class="glboxshadow"}

- **Name**: 규칙의 사용자 지정 이름을 입력하세요.

- **Protocol**: 규칙을 적용할 네트워크 트래픽 유형을 지정하세요. `Any`, `TCP`, `UDP`, `TCP+UDP`, `ICMP` 중에서 연결 프로토콜을 선택하세요.

- **IP Type**: 네트워크 트래픽의 IP 주소 형식을 정의하세요. `IPv4 & IPv6`, `IPv4`, `IPv6` 중에서 IP 유형을 선택하세요.

- **Source Zone**: 트래픽이 시작되는 네트워크 영역을 선택하세요. 사용 가능한 옵션은 `LAN`, `Guest`, `IoT`, `WAN`입니다.

- **Source Address**: (선택 사항) 규칙을 특정 출발지 기기 또는 IP 주소에만 적용하도록 제한하세요. 드롭다운 목록에서 출발지 주소를 선택할 수 있습니다.

- **Destination Zone**: 네트워크 트래픽이 향하는 곳입니다. 대상 네트워크 영역을 선택하세요. 사용 가능한 옵션은 `LAN`, `Guest`, `IoT`, `WAN`입니다.

- **Destination Address**: (선택 사항) 규칙을 특정 목적지 기기 또는 IP 주소에만 적용하도록 제한하세요. 드롭다운 목록에서 목적지 주소를 선택할 수 있습니다.

- **Action**: 이 규칙과 일치하는 네트워크 트래픽을 `Accept` 또는 `Block`하도록 선택하세요.

- **Enable**: 이 규칙을 활성화하거나 비활성화하세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
