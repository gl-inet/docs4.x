# DNS {#dns}

**참고**: 이 페이지의 내용은 펌웨어 v4.11 및 이후 버전에 적용됩니다. 기기에서 다른 펌웨어 버전을 사용 중이라면 아래 선택기에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.11 및 이후 버전" markdown="1">

- [펌웨어 v4.10 및 이전 버전](dns.md)

</div>

---

웹 관리 패널의 왼쪽에서 **DNS**로 이동하세요.

라우터의 DNS 설정은 도메인 이름을 IP 주소로 변환하는 방식을 제어합니다. 이 페이지에서는 업스트림 기기에서 자동으로 받은 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 설정할 수 있습니다. DNS 옵션을 구성하고 정적 호스트 규칙을 편집할 수도 있습니다.

![DNS 설정 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/dns_v4.11.png){class="glboxshadow"}

기본적으로 VPN 정책과 일치하는 트래픽의 DNS 쿼리는 VPN 터널에서 제공하는 DNS 서버를 사용합니다. VPN을 사용하지 않는 DNS 쿼리는 활성 WAN 인터페이스에서 받은 DNS 서버를 사용합니다. 사용자 지정 DNS 서버를 설정하면 VPN 터널, 라우터 자체 또는 둘 다에 적용할 수 있습니다. 해당 옵션을 활성화하면 선택한 범위의 DNS 쿼리는 관련 네트워크 인터페이스에서 받은 서버 대신 지정한 서버를 통해 처리됩니다. 사용자 지정 DNS 서버를 설정하지 않으면 라우터는 관련 네트워크 인터페이스에서 받은 DNS 서버를 사용합니다.

## WAN DNS {#wan-dns}

WAN DNS에는 이더넷, 리피터, 테더링, 셀룰러를 포함한 각 WAN 업링크에서 받은 DNS 서버가 표시됩니다.

![WAN DNS 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/wan_dns_1.png){class="glboxshadow" width=550}

WAN 업링크가 활성 상태이면 아래와 같이 해당 DNS 서버 주소가 오른쪽에 표시됩니다.

![활성 WAN 업링크의 DNS 서버 주소](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/wan_dns_2.png){class="glboxshadow" width=550}

## VPN DNS {#vpn-dns}

VPN DNS에는 활성 상태인 각 VPN 터널에서 받은 DNS 서버가 표시됩니다.

![VPN DNS 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/vpn_dns_1.png){class="glboxshadow" width=550}

VPN 터널이 실행 중이면 아래와 같이 VPN 트래픽의 DNS 쿼리에 VPN DNS 구성이 적용됩니다.

![실행 중인 VPN 터널의 DNS 구성](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/vpn_dns_2.png){class="glboxshadow" width=550}

## 수동 DNS {#manual-dns}

수동 DNS는 **Static DNS**와 **Encrypted DNS**의 두 가지 구성 유형을 지원합니다.

![수동 DNS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/manual_dns.png){class="glboxshadow" width=550}

- **Apply Manual DNS to VPN tunnels**: 이 옵션을 활성화하면 VPN 터널을 통과하는 패킷에 VPN의 DNS 설정 대신 사용자 지정 수동 DNS가 사용됩니다.

- **Apply Manual DNS to Router Itself**: 이 옵션은 기본적으로 활성화되어 있습니다. 이 옵션을 켜면 라우터의 기본 제공 서비스(예: GoodCloud)에 사용자 지정 수동 DNS 설정이 적용됩니다.

### 고정 DNS {#static-dns}

고정 DNS를 사용하면 IPv4 또는 IPv6 DNS 서버 주소를 수동으로 입력할 수 있습니다. 주소를 직접 입력하거나 드롭다운 목록에서 사전 설정된 공개 DNS 서버를 선택하여 라우터의 DNS 서버를 구성할 수 있습니다.

![고정 DNS 서버 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/static_dns_1.png){class="glboxshadow" width=550}

DNS 서버 주소는 최대 네 개까지 입력할 수 있습니다. **Apply**를 클릭하여 변경 사항을 저장하세요.

![고정 DNS 서버 주소 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/static_dns_2.png){class="glboxshadow" width=550}

### 암호화된 DNS {#encrypted-dns}

암호화된 DNS 모드는 Control D, NextDNS, Quad9, CleanBrowsing, Cloudflare, AdGuard DNS, Google DNS, OpenDNS를 비롯한 여러 DNS 제공업체를 지원합니다. 필요에 따라 암호화된 DNS 서버를 수동으로 지정할 수도 있습니다.

먼저 DNS Provider를 선택하세요. 선택한 제공업체에 따라 나머지 옵션이 달라집니다.

![DNS 제공업체 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/dns_provider.png){class="glboxshadow"}

- 특정 DNS 제공업체(예: NextDNS)를 선택한 경우, DNS over TLS (DoT), DNS over HTTPS (DoH), DNS over QUIC (DoQ) 중에서 암호화 유형을 선택하세요. DNS over QUIC (DoQ)는 펌웨어 v4.9에서 도입되었으며, DNS 제공업체로 Control D, NextDNS 또는 AdGuard DNS를 사용할 때만 이용할 수 있습니다.

    ![NextDNS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/nextdns.png){class="glboxshadow" width=550}

- DNS 제공업체로 Manual을 선택한 경우, DNS over TLS (DoT), DNS over HTTPS (DoH), DNS over QUIC (DoQ), Oblivious DNS over HTTPS, DNSCrypt 중에서 암호화 유형을 선택하세요.

    ![암호화된 DNS 수동 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/encrypted_manual_1.png){class="glboxshadow"}

    다음으로 **Add a Server**를 클릭하여 DNS 서버를 하나 이상 추가하세요. 암호화된 DNS의 URL 또는 스탬프 형식을 직접 입력할 수 있습니다. 공개 서버 목록은 [https://dnscrypt.info/public-servers](https://dnscrypt.info/public-servers){target="_blank"}를 참고하세요.

    ![암호화된 DNS 수동 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/encrypted_manual_2.png){class="glboxshadow" width=550}

!!! tip "암호화 유형 비교"

    1. **DNS over TLS (DoT)**

        전용 TLS 포트를 통해 DNS 쿼리를 암호화합니다. DNS 트래픽을 일반 웹 트래픽과 분리하므로 네트워크 운영자가 쉽게 식별할 수 있습니다.

    2. **DNS over HTTPS (DoH)**

        표준 HTTPS 트래픽 안에서 DNS 데이터를 전송합니다. DNS 요청을 일반 웹 트래픽과 혼합하여 개인정보를 강력하게 보호하고 단순한 트래픽 필터링을 우회합니다.

    3. **DNS over QUIC (DoQ)**
        
        QUIC 프로토콜을 통해 DNS를 캡슐화합니다. 지연 시간이 짧고 재연결이 빠르며 불안정한 네트워크에서도 안정적인 성능을 제공합니다.

    4. **Oblivious DNS over HTTPS (ODoH)**

        DoH의 향상된 버전입니다. 사용자 IP를 DNS 쿼리와 분리하여 서버 제공업체와 네트워크 제공업체 모두가 사용자의 웹 탐색 활동을 추적하지 못하도록 합니다.

    5. **DNSCrypt**

        DNS를 위한 성숙한 암호화 프로토콜입니다. DNS 트래픽을 인증하고 암호화하며, 변조 방지와 기존 네트워크 환경과의 호환성에 중점을 둡니다.

## DNS 옵션 {#dns-options}

오른쪽 위의 **Options**를 클릭하여 고급 DNS 설정을 구성하세요.

![DNS 옵션 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/dns_options_1.png){class="glboxshadow"}

필요에 따라 다음 옵션을 켜거나 끌 수 있습니다.

![DNS 옵션 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/dns_options_2.png){class="glboxshadow" width=550}

- **DNS Rebinding Attack Protection**: 이 옵션을 켜면 사설 DNS 조회에 실패할 수 있습니다. 네트워크에 캡티브 포털이 있다면 이 옵션을 비활성화하세요.

- **Override DNS Settings of All Clients**: 이 옵션을 활성화하면 라우터가 모든 클라이언트의 암호화되지 않은 DNS 설정을 재정의합니다.

## 호스트 편집 {#edit-hosts}

오른쪽 위의 **Edit Hosts** 버튼을 클릭하여 정적 호스트 규칙을 직접 설정할 수 있습니다.

![호스트 편집 버튼](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/edit_host_1.png){class="glboxshadow"}

라우터는 연결된 클라이언트의 요청을 처리할 때 이 호스트 규칙을 우선 적용합니다.

![정적 호스트 규칙 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns_v4.11/edit_hosts_2.png){class="glboxshadow" width=550}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
