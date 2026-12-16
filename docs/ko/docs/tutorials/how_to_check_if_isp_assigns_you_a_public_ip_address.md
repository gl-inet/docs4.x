# 공인 IP 주소가 있는지 확인하는 방법 {#how-to-check-if-you-have-a-public-ip-address}

공인 IP 주소는 사설 IP 주소와 달리 인터넷에 연결된 장치에 할당되는 고유한 숫자 식별자입니다. 웹사이트를 호스팅하거나 VPN 서버를 설정하거나 온라인 서비스를 제공하려면 공인 IP 주소가 필요합니다. 일반적으로 인터넷 서비스 제공업체에서 공인 IP 주소를 제공합니다.

공인 IP 주소가 있는지 확실하지 않다면 다음 방법 중 하나로 확인하세요.

**방법 1: 인터넷 서비스 제공업체에 직접 문의하기**

**방법 2: 라우터 웹 관리 패널과 인터넷에서 IP 주소 확인하기**

1. 라우터의 웹 관리 패널에 로그인하세요.
    * GL.iNet 라우터의 경우 웹 브라우저에 `192.168.8.1`을 입력한 다음 로그인하세요.
    * 여러 라우터를 사용하는 경우 기본 라우터의 웹 관리 패널에 로그인하세요.
2. 라우터 웹 관리 패널에서 WAN IP 주소(예: 42.XXX.XX.XXX)를 찾으세요.
![IP 주소 위치 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address/locate-ip-address.png){class="glboxshadow"}
3. 웹 브라우저에서 `what is my ip`를 검색하세요.
![what is my ip 검색](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address/search-what-is-my-ip.png){class="glboxshadow"}

두 IP 주소가 일치하면 공인 IP 주소가 있는 것입니다.
![두 IP 주소 일치](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address/two-ip-addresses-match.png){class="glboxshadow"}

공인 IP 주소가 없다면 인트라넷 터널링 도구 사용을 고려할 수 있습니다. 이 도구를 사용하면 공인 IP 주소가 없어도 인터넷에서 웹사이트, VPN 서버 또는 서비스에 액세스할 수 있습니다.

---

관련 문서

- [GL.iNet 라우터에서 WireGuard 서버 설정하기](../interface_guide/wireguard_server.md)
- [GL.iNet 라우터에서 OpenVPN 서버 설정하기](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
- [포트 포워딩](https://docs.gl-inet.com/router/en/4/interface_guide/port_forwarding/)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
