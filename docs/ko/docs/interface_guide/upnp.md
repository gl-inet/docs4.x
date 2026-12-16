# UPnP {#upnp}

**참고**: 이 기능은 펌웨어 v4.11에서 도입되었습니다.

---

웹 관리 패널의 왼쪽에서 **SECURITY** -> **UPnP**로 이동하세요.

UPnP(Universal Plug and Play)를 사용하면 호환되는 LAN 기기와 애플리케이션이 GL.iNet 라우터에 포트 매핑을 자동으로 요청할 수 있습니다. 이 매핑은 수신 WAN 트래픽을 지정된 LAN IP 주소와 포트로 전달하여, 수동으로 포트 포워딩 규칙을 설정하지 않고도 외부 클라이언트가 로컬 서비스에 연결할 수 있게 합니다.

UPnP는 [포트 포워딩](./port_forwarding.md) 및 [DMZ](./port_forwarding.md#dmz)와 다릅니다. UPnP는 기기의 요청에 따라 매핑을 자동으로 생성합니다. 포트 포워딩은 선택한 포트를 노출하고, DMZ는 LAN 호스트의 모든 포트를 노출합니다. 포트 포워딩과 DMZ는 모두 수동 설정이 필요합니다. 이러한 기능을 활성화하기 전에 작동 방식과 관련 보안 위험을 충분히 이해하세요.

**참고**:

1. UPnP가 활성화되면 호환되는 LAN 기기와 애플리케이션이 요청별 승인 없이 포트 매핑을 요청할 수 있습니다.

2. 침해된 기기나 악성 애플리케이션이 UPnP를 사용하여 로컬 서비스를 인터넷에 노출할 수 있습니다. 신뢰할 수 있는 네트워크에서만 UPnP를 활성화하고, 필요하지 않을 때는 비활성화하세요.

3. 인터넷에서 들어오는 연결을 수신하려면 라우터의 WAN 인터페이스에 공인 IP 주소가 있어야 합니다. ISP가 CGNAT를 사용하면 UPnP가 작동하지 않습니다.

UPnP의 일반적인 사용 사례는 다음과 같습니다.

- **온라인 게임**: 호환되는 게임과 콘솔(예: Steam 멀티플레이어 게임, Xbox Series X|S, PlayStation 5, Nintendo Switch)은 포트 매핑을 자동으로 생성하여 다른 플레이어와의 연결을 지원할 수 있습니다.

- **피어 간 파일 공유**: BitTorrent 클라이언트 및 기타 호환되는 P2P 애플리케이션은 수신 대기 포트를 자동으로 매핑하여 피어의 수신 연결을 받아들일 수 있습니다.

- **원격 액세스**: 일부 NAS 기기, IP 카메라 및 미디어 서버처럼 UPnP 포트 매핑을 지원하는 기기와 애플리케이션은 로컬 네트워크 외부에서 액세스할 수 있도록 매핑을 자동으로 설정할 수 있습니다.

## 빠른 설정 {#quick-setup}

스위치를 켜서 UPnP를 활성화하세요. 그러면 호환되는 기기와 애플리케이션이 필요에 따라 포트 매핑을 요청할 수 있습니다. 아래 예시를 참고하세요.

![UPnP 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/upnp/upnp.png){class="glboxshadow"}

- **Client / Application**: 클라이언트 또는 애플리케이션에 대한 설명과 요청 기기의 LAN IP 주소입니다.

- **Protocol**: `TCP` 또는 `UDP` 등 매핑에 사용되는 전송 프로토콜입니다.

- **External Port**: 수신 연결에 사용하는 WAN 포트입니다.

- **Internal Target**: 대상 LAN IP 주소와 포트입니다.

- **Lease**: 매핑이 만료되기까지 남은 시간입니다. 기본 임대 기간은 7일입니다.

- **Action**: 휴지통 아이콘을 클릭하여 매핑을 삭제하세요. 클라이언트 또는 애플리케이션이 계속 실행 중이면 매핑을 다시 요청할 수 있습니다.

활성 포트 매핑은 클라이언트가 해제하거나 임대 기간이 만료되면 제거됩니다. **Refresh**를 클릭하여 최신 포트 매핑을 확인하세요.

![포트 매핑 새로 고침](https://static.gl-inet.com/docs/router/en/4/interface_guide/upnp/refresh_upnp_information.png){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
