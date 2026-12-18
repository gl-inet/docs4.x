# DNS {#dns}

**참고**: 이 페이지의 내용은 펌웨어 v4.10 및 이전 버전에 적용됩니다. 기기에서 다른 펌웨어 버전을 사용 중이라면 아래 선택기에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.10 및 이전 버전" markdown="1">

- [펌웨어 v4.11 및 이후 버전](dns_v4.11.md)

</div>

---

웹 관리 패널의 왼쪽에서 **NETWORK** -> **DNS**로 이동하세요.

라우터의 DNS 설정은 도메인 이름을 IP 주소로 변환하는 방식을 제어합니다. 이 페이지에서는 업스트림 기기에서 자동으로 받은 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 설정하고, DNS 우선순위를 구성할 수 있습니다.

사용자 지정 DNS 서버를 설정하면 모든 DNS 쿼리는 개별 네트워크 인터페이스를 통해 받은 DNS 서버 대신 지정한 서버를 통해 처리됩니다. 설정하지 않으면 각 인터페이스에 구성된 DNS 설정을 사용합니다.

![DNS 설정 페이지](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/dns_page.png){class="glboxshadow"}

- **DNS Rebinding Attack Protection:** 이 옵션을 켜면 사설 DNS 조회에 실패할 수 있습니다. 네트워크에 캡티브 포털이 있다면 이 옵션을 비활성화하세요.

- **Override DNS Settings for All Clients:** 활성화하면 라우터가 모든 클라이언트의 암호화되지 않은 DNS 설정을 재정의합니다.

- **Allow Custom DNS to Override VPN DNS:** 활성화하고 사용자 지정 DNS를 설정하면, VPN 터널을 통해 전송되는 패킷의 DNS 조회에 VPN 연결의 DNS 서버 설정 대신 사용자 지정 DNS 설정이 사용됩니다.

## DNS 서버 설정 {#dns-server-settings}

Automatic, Encrypted DNS, Manual DNS, DNS Proxy의 네 가지 모드가 있습니다.

### 자동 DNS {#automatic}

이 모드에서는 라우터가 업스트림 기기(예: ISP 모뎀, 기본 라우터)에서 제공하는 DNS 서버 또는 각 네트워크 인터페이스에 해당하는 DNS 설정을 자동으로 사용합니다.

![자동 DNS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/dns_auto.png){class="glboxshadow"}

### 암호화된 DNS {#encrypted-dns}

펌웨어 버전에 따라 아래 안내를 참고하세요.

#### 펌웨어 v4.8 및 이전 버전 {#for-firmware-v48-and-earlier}
    
DNS over TLS, DNSCrypt-Proxy, DNS over HTTPS, Oblivious DNS over HTTPS의 네 가지 암호화 유형을 사용할 수 있습니다.

먼저 **Encryption Type**을 선택하세요. 선택한 유형에 따라 나머지 옵션이 달라집니다.

![암호화된 DNS 유형](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/encrypted_types.png){class="glboxshadow"}

- **DNS over TLS (DoT)의 경우**, **Control D**, **NextDNS**, **Cloudflare** 중에서 DNS 제공업체를 선택하세요.

    ![DNS over TLS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/encrypted_tls.png){class="glboxshadow"}

- **나머지 세 가지(DNSCrypt-Proxy, DNS over HTTPS, Oblivious DNS over HTTPS)의 경우**, 저장소에서 DNS 서버를 하나 이상 선택하세요.

    ![DNSCrypt-Proxy 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/dnscrypt-proxy.png){class="glboxshadow"}

#### 펌웨어 v4.9~v4.10 {#for-firmware-v49-to-v410}

암호화된 DNS 모드에서 Control D, NextDNS, Cloudflare 외에도 **Quad9**, **CleanBrowsing**, **AdGuard DNS**, **Google DNS**, **OpenDNS** 등 더 많은 DNS 제공업체를 사용할 수 있습니다. 필요에 따라 암호화된 DNS 서버를 수동으로 지정할 수도 있습니다.

먼저 **DNS Provider**를 선택하세요. 선택한 제공업체에 따라 나머지 옵션이 달라집니다.

![암호화된 DNS 제공업체](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/dns_providers.png){class="glboxshadow"}

- 특정 DNS 제공업체(예: NextDNS)를 선택한 경우, **DNS over TLS (DoT)**, **DNS over HTTPS (DoH)**, **DNS over QUIC (DoQ)** 중에서 암호화 유형을 선택하세요. DNS over QUIC (DoQ)는 펌웨어 v4.9에서 도입되었으며, DNS 제공업체로 Control D, NextDNS 또는 AdGuard DNS를 사용할 때만 이용할 수 있습니다.

    ![NextDNS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/nextdns.png){class="glboxshadow"}

- DNS 제공업체로 **Manual**을 선택한 경우, **DNS over TLS (DoT)**, **DNS over HTTPS (DoH)**, **DNS over QUIC (DoQ)**, **Oblivious DNS over HTTPS**, **DNSCrypt** 중에서 암호화 유형을 선택하세요.

    ![암호화된 DNS 수동 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/encrypted_manual1.png){class="glboxshadow"}

    다음으로 **Add a Server**를 클릭하여 DNS 서버를 하나 이상 추가하세요. 암호화된 DNS의 URL 또는 스탬프 형식을 직접 입력할 수 있습니다. 공개 서버 목록은 [https://dnscrypt.info/public-servers](https://dnscrypt.info/public-servers){target="_blank"}를 참고하세요.

    ![암호화된 DNS 수동 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/encrypted_manual2.png){class="glboxshadow"}

#### 암호화 유형 비교 {#encryption-type-comparison}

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

### 수동 DNS {#manual-dns}

이 모드에서는 라우터의 DNS 서버를 직접 지정할 수 있습니다. 드롭다운 목록에서 라우터에 사용할 DNS 서버를 하나 이상 선택하세요.

![수동 DNS 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/manual_dns.png){class="glboxshadow"}

### DNS 프록시 {#dns-proxy}

이 모드에서는 라우터가 모든 LAN DNS 쿼리를 지정한 프록시 서버 주소(예: 8.8.8.8#53)로 전달합니다. 네트워크에서 별도의 DNS 서버나 Pi-hole을 실행하는 경우 유용할 수 있습니다.

![DNS 프록시 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/dns_proxy.png){class="glboxshadow"}

## 호스트 편집 {#edit-hosts}

오른쪽 위의 **Edit Hosts** 버튼을 클릭하여 정적 호스트 규칙을 직접 설정할 수 있습니다.

![호스트 편집 버튼](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/edit_hosts1.png){class="glboxshadow"}

라우터는 연결된 클라이언트의 요청을 처리할 때 이 호스트 규칙을 우선 적용합니다.

![정적 호스트 규칙 편집](https://static.gl-inet.com/docs/router/en/4/interface_guide/dns/edit_hosts2.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
