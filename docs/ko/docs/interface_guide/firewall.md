# 방화벽 {#firewall}

이 가이드는 펌웨어 v4.5 이하에 적용됩니다.

펌웨어 v4.6부터 Firewall 페이지가 두 페이지로 나뉘었습니다. Port Forwarding과 DMZ는 [포트 포워딩](port_forwarding.md) 페이지로, Open Ports는 [보안](security.md) 페이지로 이동했습니다.

---

웹 관리 패널의 왼쪽에서 **NETWORK** -> **Firewall**로 이동하세요.

Firewall 페이지에서는 **Port Forwarding**, **Open Ports on Router**, **DMZ**와 같은 방화벽 규칙을 설정할 수 있습니다.

## 포트 포워딩 {#port-forwards}

포트 포워딩을 사용하면 원격 컴퓨터가 라우터의 방화벽 뒤에 있는 LAN의 로컬 컴퓨터나 서버(예: 웹 서버, FTP 서버)에 연결할 수 있습니다.

포트 포워딩을 설정하려면 **Port Forwards** 탭을 클릭한 다음 **Add**를 클릭하세요.

![방화벽 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/firewall/firewall.png){class="glboxshadow"}

팝업 창에서 포트 포워딩 규칙을 추가하고 **Apply**를 클릭하세요.

![새 포트 포워딩 규칙 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/firewall/add_new_port_forward_rule.png){class="glboxshadow"}

**Name:** 규칙의 이름을 입력하세요.

**Protocol:** TCP, UDP 또는 둘 다를 선택하세요.

**External Zone:** 트래픽이 들어오는 인터페이스를 선택하세요. 외부 영역 옵션은 `LAN`, `WAN`, `guest`, `ovpnclient`, `ovpnserver`, `wgclient`, `wgserver`입니다. VPN 관련 옵션은 VPN 연결을 구성한 후에만 표시됩니다.

**External Port:** 외부 포트 번호를 입력하세요.

**Internal Zone:** 트래픽을 전달할 인터페이스를 선택하세요. 내부 영역 옵션은 `LAN`, `WAN`, `guest`, `ovpnclient`, `ovpnserver`, `wgclient`, `wgserver`입니다. VPN 관련 옵션은 VPN 연결을 구성한 후에만 표시됩니다.

**Internal IP:** 원격으로 액세스하려는 기기의 LAN IP 주소를 입력하세요.

**Internal Port:** 기기의 내부 포트 번호를 입력하세요. 외부 포트와 같으면 비워 두세요.

**Enable:** 규칙을 활성화하거나 비활성화하도록 전환하세요.

## 라우터 포트 열기 {#open-ports-on-router}

웹 및 FTP와 같은 라우터 서비스에 외부에서 액세스할 수 있도록 하려면 라우터에서 해당 서비스의 포트를 열어야 합니다.

포트를 열려면 **Open Ports on Router** 탭으로 전환한 다음 **Add**를 클릭하세요.

![라우터에서 열린 포트 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/firewall/open_ports_on_router.png){class="glboxshadow"}

팝업 창에서 새 포트를 열고 **Apply**를 클릭하세요.

![라우터에서 열 포트의 새 규칙 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/firewall/add_new_open_port.png){class="glboxshadow"}

**Name:** 사용자가 지정할 수 있는 규칙의 이름입니다.

**Protocol:** 사용할 프로토콜입니다. TCP, UDP 또는 TCP와 UDP 둘 다를 선택할 수 있습니다.

**Port:** 열려는 포트 번호입니다.

**Enable:** 규칙을 활성화하거나 비활성화하세요.

## DMZ {#dmz}

DMZ를 사용하면 컴퓨터 한 대를 인터넷에 노출할 수 있으며, 모든 인바운드 패킷이 이 컴퓨터로 전달됩니다.

**Enable DMZ**를 켜세요. 모든 인바운드 패킷을 수신할 호스트 기기의 내부 IP 주소를 선택하세요.

![DMZ 활성화 및 인바운드 패킷을 수신할 호스트의 내부 IP 주소 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/firewall/dmz.png){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
