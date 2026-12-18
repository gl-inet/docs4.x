# VPN 속도가 예상보다 느린 이유는 무엇인가요? {#why-is-my-vpn-speed-slower-than-expected}

VPN 연결 속도가 이론적인 최대 속도(이상적인 근거리 통신망에서 테스트한 속도)보다 낮더라도 실제 사용 환경에서는 정상적인 현상입니다.

VPN은 보안과 개인정보 보호를 우선하도록 설계되어 있어 본질적으로 속도에 영향을 줍니다. 일반적인 네트워크 조건에서 VPN 속도가 명시된 최대 속도의 30-50% 수준인 것은 정상입니다. 이러한 차이는 성능에 영향을 주는 여러 요인 때문에 발생합니다. 아래에서 이러한 요인과 사용 환경을 최적화하는 몇 가지 팁을 설명합니다.

**참고**: 아래 방법은 VPN 속도 향상에 도움이 될 수 있지만, 실제 성능은 여러 요인에 따라 달라지므로 명시된 속도에 도달한다고 보장할 수는 없습니다.

## 라우터 CPU 속도 {#router-cpu-speed}

VPN은 개인정보를 보호하기 위해 데이터를 암호화하므로 추가 데이터 처리가 필요합니다. 이러한 암호화와 복호화는 연결 속도를 저하시킬 수 있습니다. VPN 속도를 높이려면 CPU가 더 빠른 라우터를 선택하세요.

모든 모델의 VPN 테스트 속도는 [제품 페이지](https://www.gl-inet.com/products/)에 나와 있습니다. 다만 다음 사항에 유의하세요.

* 테스트는 로컬 네트워크에서 수행됩니다. 실제 속도는 네트워크 구성에 따라 다를 수 있습니다.
* 라우터를 서버로 사용하면 OpenVPN 및 WireGuard 속도가 더 느려집니다. 위 결과는 클라이언트 모드에서 측정한 것입니다.

## 서버와의 거리 {#server-distance}

VPN 서버가 실제 위치에서 멀리 떨어져 있으면 데이터가 더 먼 거리를 이동해야 하므로 지연 시간이 늘어나고 속도가 느려집니다.

아래 예시는 하루 중 같은 시간대에 서로 다른 위치의 서버에 연결했을 때의 클라이언트 속도를 보여 줍니다.

![홍콩 서버](https://static.gl-inet.com/docs/router/en/4/faq/vpn_speed/hkserver.jpg){class="glboxshadow"}

![캐나다 서버](https://static.gl-inet.com/docs/router/en/4/faq/vpn_speed/canadaserver.jpg){class="glboxshadow"}

## 서버 부하 {#server-load}

많은 사용자가 동일한 VPN 서버에 연결하면 혼잡이 발생하여 모든 사용자의 속도가 느려질 수 있습니다.

## 서버 업로드 속도 {#server-upload-speed}

사설 VPN 터널을 사용하는 경우 VPN 클라이언트가 서버를 통해 데이터를 다운로드하므로, 서버 측 인터넷 서비스 제공업체(ISP)의 업로드 속도가 클라이언트 측 다운로드 속도의 병목이 됩니다.

![VPN 터널](https://static.gl-inet.com/docs/router/en/4/faq/vpn_speed/tunnel.png){class="glboxshadow"}

## 프로토콜 차이 {#protocol-differences}

OpenVPN이나 WireGuard와 같은 VPN 프로토콜은 보안과 속도 면에서 차이가 있습니다. 일부 프로토콜은 암호화 방식 때문에 더 느릴 수 있습니다.

## ISP의 속도 제한 {#isp-throttling}

일부 인터넷 서비스 제공업체(ISP)는 VPN을 사용하는 사용자, 특히 데이터 사용량이 많다고 판단되는 사용자의 속도를 제한할 수 있습니다. 이는 많은 사용자가 제한된 인터넷 인프라를 공유하는 일부 개발도상국이나 소도시에서 특히 흔합니다.

## DNS {#dns}

일부 인터넷 서비스 제공업체(ISP)는 VPN 도메인을 확인하지 못할 수 있습니다. 라우터의 네트워크 설정에서 [암호화 DNS](../interface_guide/dns.md#dns-server-settings)를 사용해 보세요.

## MTU {#mtu}

일부 인터넷 서비스 제공업체(ISP), 특히 이동통신사는 데이터 패킷 크기를 제한할 수 있습니다. VPN 클라이언트 옵션에서 기본 MTU를 1420에서 1380 또는 1280으로 변경해 보세요.

펌웨어 v4.9 이상은 [여기](../interface_guide/vpn_dashboard.md#tunnel-options)를 참조하세요.

펌웨어 v4.8은 [여기](../interface_guide/vpn_dashboard_v4.8.md#tunnel-options)를 참조하세요.

펌웨어 v4.7 이하는 [여기](../interface_guide/vpn_dashboard_v4.7.md#client-options)를 참조하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
