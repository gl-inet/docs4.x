# IPv6 {#ipv6}

IPv6(인터넷 프로토콜 버전 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜입니다. 더 많은 고유 IP 주소를 제공하여 IPv4의 주소 고갈 문제를 해결하고 전 세계적으로 증가하는 연결 기기를 지원합니다.

웹 관리 패널의 왼쪽에서 **NETWORK** -> **IPv6**로 이동하세요.

이 페이지에서 라우터의 IPv6를 활성화하고 구성할 수 있습니다.

![IPv6 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/ipv6/ipv6.png){class="glboxshadow"}

IPv6를 활성화하면 이더넷과 같은 WAN 인터페이스가 DHCPv6를 통해 IPv6 주소를 할당받습니다. 이더넷 설정 페이지에서 IPv6 주소를 수동으로 변경할 수도 있습니다.

**참고**: 일부 기능(예: 포트 포워딩, GoodCloud, GoodPAS)은 아직 IPv6를 지원하지 않습니다. 이러한 기능을 IPv6와 동시에 사용하면 연결 문제가 발생할 가능성이 높습니다.

**Enable IPv6**를 켜고 기본 네트워크의 모드와 DNS 획득 방식을 선택한 다음 **Apply**를 클릭하세요.

![IPv6 활성화됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/ipv6/ipv6_enabled.png){class="glboxshadow"}

**Mode**: **Native**, **Passthrough**, **NAT6**, **Static IPv6**의 네 가지 모드를 사용할 수 있습니다.

- Native: 라우터가 공인 IPv6 주소를 직접 할당받는 경우에 적합한 모드입니다. 라우터는 온라인으로 연결된 기기에 IPv6 주소를 자동으로 할당합니다. 대부분의 사용자에게 필요한 IPv6 액세스를 제공할 수 있습니다.

- Passthrough: 처리나 변환 없이 IPv6 패킷을 직접 통과시켜야 하는 경우에 적합한 모드입니다. 예를 들어 일부 특정 네트워크 애플리케이션이나 서비스에서는 추가 처리나 분석을 위해 IPv6 패킷의 내용을 완전히 보존해야 할 수 있으며, 기술 담당자는 이를 네트워크 디버깅이나 보안 분석에 활용합니다.

- NAT6: 라우터를 관리 게이트웨이로 사용하여 네트워크의 각 기기에 동적 내부 IPv6 주소를 할당하는 경우에 적합한 모드입니다. 이 모드에서는 단말 기기가 광 네트워크 단말(Optical Network Terminal)을 통해 연결되어 로컬 네트워크 IPv6 주소를 할당받습니다.

- Static IPv6: 서버나 네트워크 프린터처럼 고정 IPv6 주소가 필요한 기기나 서비스에 적합한 모드입니다. 기기가 항상 동일한 IPv6 주소를 사용하도록 하여 관리와 액세스를 용이하게 합니다.

**DNS acquisition method**: 라우터가 IPv6 DNS 서버 주소를 획득하는 방식을 결정합니다. **Automatic**과 **Manual**의 두 가지 옵션이 있습니다.

- Automatic: 라우터가 IPv6 DNS 서버 주소를 동적으로 획득합니다(예: DHCPv6를 통해).

- Manual: 사용자 지정 IPv6 DNS 서버 주소를 입력합니다. 다만 DNS는 도메인 이름을 해당 IP 주소로 변환하는 데 사용되므로, DNS 서버를 수동으로 구성하면 DNS 조회가 실패할 수 있습니다. 주의해서 사용하세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
