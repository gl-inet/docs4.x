# 포트 포워딩 {#port-forwarding}

**참고**: 이 가이드는 펌웨어 v4.6 이상에 적용됩니다. 이전 펌웨어 버전은 [방화벽](https://docs.gl-inet.com/router/en/4/interface_guide/firewall/)을 참고하세요.

---

웹 관리 패널의 왼쪽에서 **NETWORK** -> **Port Forwarding** 또는 **SECURITY** -> **Port Forwarding**(펌웨어 v4.9 이상)으로 이동하세요.

이 페이지에서 DMZ와 포트 포워딩을 포함한 방화벽 규칙을 구성할 수 있습니다.

## DMZ {#dmz}

DMZ를 사용하면 컴퓨터 한 대를 인터넷에 노출하여 모든 인바운드 패킷이 해당 컴퓨터로 리디렉션되도록 할 수 있습니다.

**Enable DMZ**를 켜세요. 모든 인바운드 패킷을 수신할 호스트 기기의 내부 IP 주소를 선택하세요.

DMZ의 우선순위를 설정할 수 있습니다. DMZ의 우선순위가 포트 포워딩 규칙보다 높으면 모든 포트 포워딩 규칙이 무효화됩니다. 그렇지 않으면 액세스한 포트에 해당하는 포트 포워딩 규칙이 없는 경우에만 요청이 DMZ 호스트 기기로 전달됩니다.

![DMZ 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/port_forwarding/dmz.png){class="glboxshadow"}

## 포트 포워딩 {#port-forwarding_1}

포트 포워딩을 사용하면 원격 컴퓨터가 라우터 방화벽 뒤의 LAN에 있는 로컬 컴퓨터나 서버(예: 웹 서버, FTP 서버 등)에 연결할 수 있습니다.

포트 포워딩을 설정하려면 **Port Forwarding** 섹션에서 **Add**를 클릭하세요.

![포트 포워딩 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/port_forwarding/port_forwarding_add1.png){class="glboxshadow"}

팝업 창에서 새 포트 포워딩 규칙을 추가하고 **Apply**를 클릭하세요.

![새 포트 포워딩 규칙 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/port_forwarding/port_forwarding_add2.png){class="glboxshadow"}

- **Protocol:** 이 규칙에 사용할 `TCP`, `UDP` 또는 두 프로토콜을 모두 사용하는 `TCP and UDP`를 선택하세요.

- **External Zone:** 외부 영역의 옵션은 `WAN`, `WireGuard Client`, `WireGuard Server`, `OpenVPN Client`, `OpenVPN Server`, `LAN`, `Guest`입니다.

- **External Port:** 외부 포트 번호입니다. 특정 포트 번호를 입력할 수 있습니다. 포트 범위는 1부터 65535까지입니다. 단일 포트를 설정하거나, 첫 번째 포트 번호와 마지막 포트 번호를 - 기호로 연결하여 포트 범위(예: 501-510)를 설정할 수 있습니다.

- **Internal Zone:** 내부 영역의 옵션은 `LAN`, `Guest`, `WireGuard Client`, `WireGuard Server`, `OpenVPN Client`, `OpenVPN Server`, `WAN`입니다.

- **Internal IP:** 원격으로 액세스해야 하는 기기에 라우터가 할당한 IP 주소입니다.

- **Internal Port:** 기기의 내부 포트 번호입니다. 특정 포트 번호를 입력할 수 있습니다. **External Port**에 단일 포트를 설정했다면 여기에도 단일 포트를 설정하세요. **External Port**에 포트 범위를 설정했다면 여기에도 해당 포트 범위를 설정하세요. 외부 포트와 같으면 비워 두세요.

- **Description:** 이 규칙의 사용자 지정 이름을 설정하거나 설명을 추가하세요(선택 사항).

- **Enable:** 이 규칙을 활성화하거나 비활성화하는 토글입니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
