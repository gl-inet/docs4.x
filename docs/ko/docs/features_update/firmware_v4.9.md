# 펌웨어 v4.9 {#firmware-v49}

이번 릴리스는 더욱 정밀한 네트워크 제어, 개선된 트래픽 관리, 강화된 네트워크 보안, 새롭게 설계된 사용자 인터페이스를 통해 전반적인 사용자 경험을 개선하는 데 중점을 둡니다.

[펌웨어 다운로드 센터](https://dl.gl-inet.com/){target="_blank"}에서 최신 펌웨어를 다운로드하세요.

## 트래픽 제어 {#flow-control}

트래픽 제어는 네트워크 트래픽을 정밀하게 식별, 모니터링, 조절 및 필터링하는 핵심 네트워크 관리 모듈입니다. 네트워크 리소스 할당을 최적화하고 대역폭 혼잡을 해소하며 네트워크 액세스 동작을 표준화하여, 더욱 원활하고 안전하며 제어하기 쉬운 네트워크 환경을 제공합니다. 펌웨어 v4.9에서는 여러 실용적인 기능을 이 모듈에 통합하여 종합적인 트래픽 관리를 지원합니다.

트래픽 제어 모듈에는 DPI 엔진, 데이터 통계, 콘텐츠 필터, QoS, SQM, 자녀 보호 기능이 포함됩니다.

### DPI 엔진 {#dpi-engine}

출발지와 목적지 주소만 식별하는 기존 라우터와 달리, DPI(심층 패킷 검사)는 패킷 페이로드를 심층 분석하고 특징 매칭 라이브러리를 사용하여 애플리케이션과 웹사이트를 정확하게 식별합니다. 이를 통해 트래픽을 세밀하게 분류하고 제어할 수 있습니다.

![DPI](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/dpi.png){class="glboxshadow"}

GL.iNet DPI는 [Netify](https://www.netify.ai/){target="_blank"}와 통합되어 있으며, 효율적인 배포를 위해 경량 임베디드 플러그인을 사용합니다. 온라인으로 업데이트되는 Netify의 시그니처 데이터베이스를 통해 안정적인 관리를 지원하여 네트워크 제어의 정확성과 효율성을 높입니다.

### 데이터 통계 {#data-statistics}

[데이터 통계](../interface_guide/data_statistics.md)는 애플리케이션 및 프로토콜별 네트워크 사용량을 파악할 수 있는 직관적인 트래픽 대시보드를 제공합니다. 1시간, 1일, 7일간의 과거 추이를 조회하고, 사용량 순위를 표시하며, 장치별 트래픽을 모니터링하고, 원치 않는 앱을 클릭 한 번으로 차단할 수 있습니다.

![데이터 통계](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/data_statistics.png){class="glboxshadow"}

### 콘텐츠 필터 {#content-filter}

[콘텐츠 필터](../interface_guide/content_filter.md)는 DPI 분류를 기반으로 하는 지능형 온라인 안전 기능입니다. 유해하거나 악성인 웹사이트를 자동으로 차단하여 네트워크를 안전하고 깨끗하게 유지하며, 특정 앱, 도메인 또는 IP 주소를 차단하는 사용자 지정 규칙도 지원합니다.

![콘텐츠 필터](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/blocked_apps.png){class="glboxshadow"}

### QoS {#qos}

[QoS](../interface_guide/qos.md)(서비스 품질)는 네트워크가 혼잡할 때 영상 통화나 게임과 같은 중요한 활동에 우선순위를 부여하여 대역폭 할당을 최적화하고, 지연 시간을 줄이며, 전반적인 네트워크 성능을 개선합니다.

![QoS](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/qos.png){class="glboxshadow"}

### SQM {#sqm}

[SQM](../interface_guide/sqm.md)(스마트 큐 관리)은 라우터의 네트워크 트래픽을 지능적으로 관리하여 지연 시간과 버퍼블로트를 최소화하고, 더욱 원활한 게임과 음성 통화를 지원합니다.

![SQM](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/sqm.png){class="glboxshadow"}

### 자녀 보호 {#parental-control}

[자녀 보호](../interface_guide/parental_control_v4.9.md) 기능은 이전에 **Applications** 메뉴에 속해 있었습니다. 펌웨어 v4.9에서는 업그레이드된 DPI 엔진을 활용하여 부적절한 애플리케이션과 네트워크 콘텐츠를 정확하게 식별하고 차단하므로, **Flow Control** 메뉴로 이동했습니다. 이를 통해 더욱 전문적이고 정밀한 트래픽 기반 액세스 제한을 제공합니다.

![자녀 보호](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/parental_control.png){class="glboxshadow"}

## VPN {#vpn}

펌웨어 v4.9에서는 VPN 모듈의 기반 라우팅 로직과 사용자 인터페이스를 전반적으로 개선하여 잠재적인 라우팅 충돌을 해결하고, 구성 로직을 간소화하며, 조작을 더욱 직관적으로 만들었습니다.

자세한 변경 사항은 다음과 같습니다.

### 격리된 VPN 터널 {#isolated-vpn-tunnel}

각 VPN 터널은 독립적인 그룹으로 작동하며, 그룹 간 장애 조치는 수행하지 않습니다. 네트워크 트래픽이 특정 VPN 그룹에 일치하면 현재 터널에 장애가 발생하더라도 다른 VPN 그룹으로 자동 전환되지 않으므로, 안정적이고 예측 가능한 트래픽 라우팅이 유지됩니다.
**참고**: 펌웨어 v4.9에서는 기존의 "Not Use VPN" 정책이 제거되었습니다. 여러 복잡한 터널 규칙으로 인해 발생하는 라우팅 충돌을 방지하기 위해 중복 구성을 없앴습니다.

![VPN 터널](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/vpn_tunnels.png){class="glboxshadow"}

### VPN 프로필 장애 조치 {#vpn-profile-failover}

하나의 VPN 터널 그룹에 여러 구성 프로필을 추가할 수 있습니다. 사용자는 같은 그룹 내 각 프로필의 우선순위를 지정할 수 있으며, 프로필 하나에 장애가 발생하면 그룹 내부에서 자동으로 장애 조치를 수행하여 VPN 연결을 지속적으로 유지합니다.

![프로필 장애 조치](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/profile_failover.png){class="glboxshadow"}

### 새롭게 설계된 대시보드 {#redesigned-dashboard}

펌웨어 v4.9의 [VPN 대시보드](../interface_guide/vpn_dashboard.md)는 더욱 직관적인 레이아웃으로 완전히 새롭게 설계되었습니다. 터널 상태, 연결 세부 정보, 구성 항목을 더욱 명확하게 표시하여 일상적인 운영 및 관리 효율성을 크게 높입니다. 또한 새로운 구조에서는 모든 VPN 터널에 킬 스위치가 기본적으로 활성화되어 트래픽을 항상 보호합니다.

![VPN 대시보드](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/vpn_dashboard.png){class="glboxshadow"}

## AmneziaWG 2.0 {#amneziawg-20}

펌웨어 v4.9에서는 여러 새로운 트래픽 난독화 매개변수를 갖춘 AmneziaWG 2.0 프로토콜을 정식으로 도입합니다. 업그레이드된 프로토콜은 DPI 및 기타 트래픽 식별 시스템이 VPN 트래픽을 인식하기 어렵도록 설계되었습니다. 이러한 개선 사항은 네트워크 제한이 있는 지역이나 복잡한 네트워크 환경에서 VPN 연결을 설정하고 유지하는 데 도움이 될 수 있습니다.

![AmneziaWG](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/amneziawg.png){class="glboxshadow"}

## IoT 네트워크 {#iot-network}

펌웨어 v4.9의 [IoT 네트워크](../interface_guide/iot_network.md)를 사용하면 IoT 장치 전용 Wi-Fi 네트워크를 만들 수 있습니다. 기본 네트워크와 논리적으로 분리되어 있어 IoT 장치가 기본 네트워크 보안에 미칠 수 있는 영향을 줄이는 데 도움이 됩니다. 네트워크 설정을 구성할 수 있어 IoT 장치를 더욱 유연하게 관리할 수 있습니다.

![IoT 네트워크](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/iot_network.png){class="glboxshadow"}

## ACL {#acl}

[ACL](../interface_guide/acl.md)은 액세스 제어 목록(Access Control List)의 약자로, 연결 프로토콜, 장치 IP 주소, 포트를 기준으로 내부 및 외부 네트워크 트래픽을 관리하는 사용자 지정 액세스 규칙을 만들 수 있는 핵심 네트워크 보안 관리 기능입니다. 정밀한 권한 제어를 통해 특정 네트워크 액세스 동작을 허용하거나 차단할 수 있습니다. 여러 ACL 규칙이 충돌하면 시스템은 우선순위가 더 높은 규칙을 자동으로 실행하여 정책이 정확하게 적용되도록 합니다.

![ACL](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/acl1.png){class="glboxshadow"}

![ACL](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/acl2.png){class="glboxshadow"}

ACL과 포트 포워딩은 핵심 목적이 다릅니다. ACL은 장치 및 트래픽의 액세스 권한을 제어하는 네트워크 보안 관리에 중점을 둡니다. 반면 포트 포워딩은 네트워크 리소스 리디렉션에 사용되며, 외부 네트워크 트래픽을 지정된 로컬 단말 장치로 전달하여 로컬 네트워크 서비스에 원격으로 액세스할 수 있도록 합니다.

## 무선 {#wireless}

[무선](../interface_guide/wireless.md) UI는 간결한 레이아웃과 통일된 시각적 스타일로 완전히 새롭게 설계되었습니다. 조작의 복잡성을 줄이고 인터페이스의 단순성과 사용 편의성을 크게 개선했습니다.

![무선](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/wireless.png){class="glboxshadow"}

## 암호화된 DNS {#encrypted-dns}

[암호화된 DNS](../interface_guide/dns.md#encrypted-dns)는 DoH, DoT, DoQ를 비롯한 더 많은 암호화 프로토콜을 지원하도록 확장되었습니다. 또한 더 많은 공식 DNS 서비스 제공업체가 통합되었으며, 사용자 지정 암호화 DNS 서버를 직접 구성하는 기능이 추가되어 다양한 보안 도메인 이름 확인 요구 사항을 충족합니다.

![DNS 제공업체](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/dns1.png){class="glboxshadow"}

![DNS 암호화 유형](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/dns2.png){class="glboxshadow"}

## Tailscale 출구 노드 {#tailscale-exit-node}

이제 GL.iNet 라우터를 Tailscale 출구 노드로 실행할 수 있습니다. Tailnet 내 장치의 모든 아웃바운드 인터넷 트래픽을 라우터의 공인 IP 주소를 통해 라우팅하여 전체 Tailscale 네트워크의 출구를 통합적이고 안전하게 관리할 수 있습니다. 자세한 내용은 [여기](../interface_guide/tailscale.md#run-exit-node)를 참고하세요.

![Tailscale 출구 노드](https://static.gl-inet.com/docs/router/en/4/features_update/4.9/tailscale_exit_node.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
