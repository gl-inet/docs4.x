# 네트워크 품질 {#network-quality}

**참고**: 이 기능은 펌웨어 v4.11에서 도입되었습니다.

---

웹 관리 패널의 왼쪽에서 **FLOW CONTROL** -> **Network Quality**로 이동하세요.

Network Quality 대시보드는 인터넷 연결 품질을 실시간으로 모니터링합니다. 응답성, 지연 시간 및 DNS 성능을 평가하고 연결 끊김과 패킷 손실을 감지합니다. 이러한 지표는 대역폭 테스트만으로는 드러나지 않을 수 있는 네트워크 불안정 및 연결 문제를 파악하는 데 도움이 됩니다.

이 페이지에서는 Network Quality Score로 인터넷 연결을 평가하고 필요에 따라 라우터에서 속도 테스트를 실행할 수 있습니다.

**참고**:

1. GL.iNet의 전체 Network Quality Score는 다음 가중치 공식으로 계산됩니다.

    `Overall Score = Response Score × 60% + Reliable Score × 40%`.

2. Speedtest는 라우터에서 실행되는 로컬 속도 테스트이며 SQM, QoS 등의 기능에 설정된 속도 제한 규칙의 적용을 받습니다.

## 네트워크 품질 점수 {#network-quality-score}

이 섹션에는 Response Score와 Reliable Score로 계산된 전체 Network Quality Score가 표시됩니다. 각 점수를 개별적으로 확인할 수 있습니다. 패널에는 지연 시간, 지터 및 패킷 손실 등의 관련 지표와 함께 실시간 다운로드 및 업로드 속도가 KB/s 단위로 표시됩니다. 기본적으로 대시보드는 인터넷 연결 확인 및 DNS 확인 테스트의 대상으로 `google.com`을 사용합니다.

설정 아이콘을 클릭하여 검사 대상을 설정하세요.

![검사 대상 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_quality/probe_targets_setting1.png){class="glboxshadow"}

Internet Reachability와 DNS Resolution의 검사 대상으로 Baidu, Tencent, Alibaba, Google, Microsoft 또는 Cloudflare를 선택할 수 있습니다. 사용자 지정 도메인을 직접 입력할 수도 있습니다.

설정한 대상은 연결 및 DNS 테스트를 실행하고 Network Quality Score를 계산하는 데 사용됩니다.

![검사 대상 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_quality/probe_targets_setting2.png){class="glboxshadow"}

- **Internet Reachability Target**: 인터넷 연결을 검사하고 종단 간 지연 시간을 측정하는 데 사용됩니다(Hop2 ping 대상).

- **DNS Resolution Target**: DNS 조회 검사에서 확인할 도메인입니다. A(IPv4) 및 AAAA(IPv6) 레코드를 모두 조회합니다.

## Speedtest {#speedtest}

이 내장 속도 테스트는 Cloudflare Speed Test를 사용하여 다운로드 및 업로드 속도, ping 지연 시간 및 버퍼블로트를 측정합니다. 테스트 중에는 실시간 속도 그래프가 표시됩니다.

**Run Speedtest**를 클릭하여 속도 테스트를 시작하세요.

![속도 테스트 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_quality/speedtest_1.png){class="glboxshadow"}

테스트가 완료되면 페이지에 결과가 표시됩니다.

![속도 테스트 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_quality/speedtest_2.png){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
