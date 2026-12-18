# 펌웨어 v4.11 {#firmware-v411}

이번 릴리스는 네트워크 품질 모니터링과 보안 평가를 개선하여 연결 문제와 잠재적인 보안 위험을 파악하는 데 중점을 둡니다. 또한 DNS, QoS, SQM, 데이터 통계 기능을 향상하여 네트워크 관리와 트래픽 제어를 더욱 유연하게 수행할 수 있습니다.

[펌웨어 다운로드 센터](https://dl.gl-inet.com/){target="_blank"}에서 최신 펌웨어를 받으세요.

## 네트워크 품질 {#network-quality}

[네트워크 품질](../interface_guide/network_quality.md)은 인터넷 연결을 실시간으로 모니터링하는 새로운 기능입니다. 응답성, 지연 시간, DNS 성능을 평가하고 연결 끊김과 패킷 손실을 감지하여, 대역폭 테스트만으로는 드러나지 않을 수 있는 네트워크 불안정과 연결 문제를 파악하는 데 도움을 줍니다.

![네트워크 품질 모니터링](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/network_quality.png){class="glboxshadow"}

## 보안 검사 {#security-scan}

[보안 검사](../interface_guide/security_scan.md)는 라우터의 보안 설정을 평가하고 보안 점수, 위험 알림, 최적화 제안을 제공하는 새로운 기능입니다. Wi-Fi 보안, WAN ping, 원격 SSH, 포트 포워딩, DPI 콘텐츠 보호 등의 항목을 검사하여 잠재적인 보안 위험을 파악하고 해결하는 데 도움을 줍니다. 페이지를 열면 검사가 자동으로 시작됩니다. 점수 아이콘을 클릭하여 검사를 초기화하고 다시 실행할 수도 있습니다.

![보안 검사 결과](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/security_scan.png){class="glboxshadow"}

## UPnP {#upnp}

[UPnP](../interface_guide/upnp.md)를 사용하면 호환되는 LAN 기기와 애플리케이션이 수동 포트 포워딩 설정 없이 포트 매핑을 자동으로 요청할 수 있습니다. 이를 통해 온라인 게임, P2P 파일 공유, 원격 액세스를 위한 연결이 간소화됩니다. UPnP 페이지에서 활성 매핑을 확인하고, 남은 임대 시간을 조회하며, 필요에 따라 매핑을 삭제할 수 있습니다.

![UPnP 포트 매핑](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/upnp.png){class="glboxshadow"}

## DNS {#dns}

이번 릴리스에서는 WAN DNS, VPN DNS, Manual DNS를 한 페이지에 모아 [DNS](../interface_guide/dns_v4.11.md) 구성을 개선했습니다. 각 연결 유형의 DNS 상태를 쉽게 확인하고, 사용자 지정 DNS 서버를 구성하며, 수동 DNS 설정을 VPN 터널에 적용할지 라우터 자체에 적용할지 선택할 수 있습니다.

![DNS 설정](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/dns.png){class="glboxshadow"}

## QoS {#qos}

[QoS](../interface_guide/qos.md)(서비스 품질)는 WAN 대역폭에 대한 **Run Speedtest** 옵션을 제공하여 다운로드 및 업로드 속도를 측정하고 관련 필드를 자동으로 채웁니다. 스케줄링 정책에는 기존 Application Priority 외에 **Device Priority**와 **Advanced QoS**의 두 가지 옵션이 추가되었습니다.

![QoS 설정](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/qos.png){class="glboxshadow" width=600}

- **Device Priority**: WAN 혼잡 시 선택한 로컬 클라이언트에 더 높은 네트워크 우선순위를 부여합니다.

- **Application Priority**: 애플리케이션별로 우선순위를 직접 설정하면 라우터가 그에 따라 대역폭을 할당합니다.

- **Advanced QoS**: 우선순위가 높은 트래픽을 위한 고급 QoS 규칙을 생성합니다.

## SQM {#sqm}

[SQM](../interface_guide/sqm.md)(스마트 큐 관리)은 WAN 대역폭에 대한 **Run Speedtest** 옵션을 제공하여 다운로드 및 업로드 속도를 측정하고 관련 필드를 자동으로 채웁니다. **cake**와 **fq_codel**의 두 가지 큐 관리 방식을 사용할 수 있습니다.

![SQM 설정](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/sqm.png){class="glboxshadow" width=600}

- **cake**: 전반적으로 가장 뛰어난 지연 시간 제어를 제공하는 지능형 자동 트래픽 셰이핑 방식입니다(권장).

    이 큐 관리 방식에 새로 추가된 **Cake Autorate**는 프로브 RTT를 기반으로 설정된 대역폭을 동적으로 조정합니다. 실제 속도 테스트 대신 경량 ping을 사용하며, 대역폭이 변동하는 WAN 연결에 권장됩니다.

    ![SQM Cake Autorate 설정](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/sqm_cake_autorate.png){class="glboxshadow" width=600}

- **fq_codel**: 기본적인 지연 시간 감소 기능을 갖춘 간단하고 효율적인 공정 큐잉 방식입니다.

## 데이터 통계 {#data-statistics}

[데이터 통계](../interface_guide/data_statistics.md)는 이제 클라이언트별 트래픽 필터링을 지원하며, 막대 차트와 원형 차트를 비롯한 새로운 차트 보기를 제공합니다. App Traffic Statistics를 볼 때 특정 클라이언트를 선택하고 차트 보기를 전환하여 트래픽 사용량을 더 명확하게 분석할 수 있습니다.

![데이터 통계 차트](https://static.gl-inet.com/docs/router/en/4/features_update/4.11/data_statistics.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
