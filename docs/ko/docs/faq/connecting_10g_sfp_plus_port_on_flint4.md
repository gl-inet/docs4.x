# Flint 4의 10G SFP+ 포트 연결 {#connecting-the-10g-sfp-port-on-flint-4}

Flint 4 (GL-BE14000)에는 WAN 또는 LAN 모드로 작동할 수 있는 10G SFP+ 포트가 있습니다. 이 포트는 장거리 광 링크, 일반적인 연선 케이블, 고급 PON 광 회선 종단 연결을 비롯하여 광 및 구리 이더넷 연결에 사용되는 여러 유형의 SFP+ 모듈과 케이블을 지원합니다.

이 문서에서는 Flint 4 (GL-BE14000)의 SFP+ 포트에 사용할 수 있는 세 가지 연결 방식을 소개하고, 각 방식의 사용 사례, 연결 구성, 장단점, 주의 사항 및 호환 모델을 설명합니다.

## 방식 1. 광 트랜시버 + 광케이블 {#solution-1-optical-transceiver-fiber-cable}

### 1.1 사용 사례 {#11-scenarios}

이 방식은 안정적인 장거리 10G 이더넷 연결을 위한 것입니다. 대표적인 용도는 다음과 같습니다.

- ISP의 10G 광 이더넷 업링크에 연결하여 가정용 또는 상업용 고속 광대역 인터넷에 액세스합니다.
- Flint 4를 멀리 떨어진 10G 스위치에 연결하거나, 주택의 층간 배선을 구성하거나, 소규모 사무실의 백본 네트워크를 구축하는 등 실내외 장거리 네트워크 링크를 구성합니다.

### 1.2 연결 구성 {#12-topology}

Flint 4 10G SFP+ 포트 → 표준 10G SFP+ 광 트랜시버 (SR/MR/LR) → 광케이블 → 원격 10G 네트워크 스위치 / ISP 광 이더넷 단말

![](https://static.gl-inet.com/docs/router/en/4/faq/connecting_10g_sfp+_port_on_flint4/topology1.png){class="glboxshadow"}

### 1.3 장단점 {#13-pros-and-cons}

아래 표는 광 트랜시버와 광케이블을 사용하는 방식의 주요 성능 및 사용 편의성을 평가한 것입니다. 참고할 수 있도록 별점과 상세 설명을 함께 제공합니다.

|평가 항목|별점|설명|
|---|---|---|
|전송 거리|★★★★★|멀티모드 광섬유에서는 최대 300 m, 싱글모드 광섬유에서는 10 km를 초과하는 거리를 지원하므로 장거리 연결에 적합합니다.|
|간섭 내성|★★★★★|광 전송은 전자기 간섭, 정전기 및 누화의 영향을 받지 않아 복잡한 환경에서도 안정적으로 작동합니다.|
|에너지 효율|★★★★★|전력 소비와 발열이 적습니다. 검증된 칩셋 설계로 최대 부하에서도 과열 없이 장시간 안정적으로 작동합니다.|
|호환성|★★★★★|공식적으로 지원되며 표준 10G 이더넷 프로토콜을 준수합니다. 별도의 펌웨어 조정이 필요하지 않습니다.|
|설치 편의성|★★★☆☆|광 연결의 기본 요구 사항을 알아야 합니다. 잘못 취급하면 신호 감쇠가 발생할 수 있어 구리 케이블보다 설치가 복잡합니다.|
|비용|★★★☆☆|광 트랜시버와 광케이블을 추가로 구매해야 하므로 일반적인 연선 방식보다 전체 비용이 높습니다.|

### 1.4 주의 사항 {#14-precautions}

- 이 방식에는 PON 모듈을 사용할 수 없습니다.

- 네트워크 속도 저하나 링크 연결 실패를 방지하려면 필요한 전송 거리에 맞는 싱글모드 또는 멀티모드 광 모듈과 광케이블을 선택하세요.

- 이 방식은 ISP의 10G 광 이더넷 서비스만 지원하며, 일반적인 GPON/XGS-PON 가정용 광 회선에 직접 연결할 수 없습니다.

### 1.5 호환 모델 {#15-compatible-models}

다음은 GL.iNet 또는 커뮤니티 회원이 테스트하여 Flint 4와 호환되는 것으로 확인한 표준 광 트랜시버입니다. 이 목록은 참고용입니다.

|모델|테스트 수행자|
|---|---|
|ipolex AXS85-192-M3 10GBase-SR 850nm 300m|GL.iNet|
|ipolex CAB-10GSFP-P1.5M 10G SFP+ DAC 1.5m, 30AWG|커뮤니티 회원|
|QSFPTEK QT-SFP+SR CO SFP+ 10G 850nm 300m|GL.iNet|
|QSFPTEK QT-SFP-2.5G-0401D SFP 2.5G 850nm 300m|GL.iNet|
|QSFPTEK QT-SFP+-SR CO SFP+ 10G 850nm 300m|커뮤니티 회원|
|QINIYEK BJ-SFP+SR AR 10G 850nm 300m|GL.iNet|
|QINIYEK BJ-SFP+-SR CI SFP+ 10G 850nm 300m|커뮤니티 회원|
|XZSNET SFP10G-SR|GL.iNet|
|10Gtek AXS85-192-M3 10GBase-SR 850nm 300m|GL.iNet|
|10Gtek AZS85-192-M1 25G SFP28-SR 850nm 100m|GL.iNet|
|10Gtek ASF85-24-X2-D 1000Base-SX 850nm 550m|GL.iNet|
|10Gtek ASF85-24-X2-D 1.25G SFP-SX 850nm 550m|GL.iNet|
|FS Cisco SFP-10G-SR Compatible 10GBASE-SR|GL.iNet|
|FS Juniper EX-SFP-10GE-SR 10GBASE-SR SFP+|GL.iNet|
|FS Arista SFP-10G-SR 10GBASE-SR SFP+|GL.iNet|
|FS Brocade 10G-SFPP-SR 10GBASE-SR SFP+|GL.iNet|
|HUAWEI 6G-850nm-120m-MM-SFP+ MTRS-6A11-01|GL.iNet|
|HUAWEI 2.5G-1310nm-SM-ESFP MXPD-483II|GL.iNet|
|netLINK 10G/850nm/300m/DDM HTB-10G-SR|GL.iNet|
|H!Fiber ASF85-24-X2-D 1000Base-SX 850nm 550m|GL.iNet|
|Cisco GLC-SX-MMD 10-2626-01 CLASS 1 21CFR1040.10 LN#50|커뮤니티 회원|

## 방식 2. SFP+ to RJ45 모듈 (SFP-10G-T) {#solution-2-sfp-to-rj45-module-sfp-10g-t}

### 2.1 사용 사례 {#21-scenarios}

SFP-10G-T 모듈은 SFP+ 슬롯을 표준 RJ45 연선 인터페이스로 변환하므로 일반 이더넷 케이블을 사용하는 단거리 10G 네트워크에 적합합니다. 대표적인 용도로는 Flint 4를 가까운 10G 스위치나 NAS에 연결하는 경우, 광케이블을 설치하지 않고 10G RJ45 포트를 추가하는 경우, 기존 연선 케이블로 고속 가정용 또는 SOHO LAN을 구축하는 경우가 있습니다. 이 방식은 10G 이더넷이 필요하지만 광케이블이 설치되어 있지 않은 사용자에게 적합합니다.

### 2.2 연결 구성 {#22-topology}

Flint 4 10G SFP+ 포트 → SFP+ to RJ45 모듈 (SFP-10G-T) → CAT6A/CAT7 연선 케이블 → 10G 스위치 / 10G 유선 단말 장치

![](https://static.gl-inet.com/docs/router/en/4/faq/connecting_10g_sfp+_port_on_flint4/topology2.png){class="glboxshadow"}

### 2.3 장단점 {#23-pros-and-cons}

아래 표는 SFP+ to RJ45 (SFP-10G-T) 모듈을 사용하는 방식의 주요 성능 및 사용 편의성을 평가한 것입니다. 참고할 수 있도록 별점과 상세 설명을 함께 제공합니다.

|평가 항목|별점|설명|
|---|---|---|
|전송 거리|★★☆☆☆|PHY의 한계로 안정적인 전송 거리가 30 m로 제한되므로 장거리 배선에는 적합하지 않습니다.|
|간섭 내성|★★★☆☆|복잡한 배선 환경에서는 연선 연결이 전자기 간섭과 누화의 영향을 받을 수 있습니다.|
|에너지 효율|★★☆☆☆|전력 소비가 더 많고 높은 부하가 지속되면 상당한 열이 발생합니다. 장시간 작동하려면 충분한 방열이 필요합니다.|
|호환성|★★★★☆|표준 10G RJ45 장치와 호환됩니다. 안정적인 10G 전송을 위해 CAT6A 또는 CAT7 케이블이 필요합니다.|
|설치 편의성|★★★★★|광 경로 설정 없이 플러그 앤 플레이로 설치할 수 있으며 일반 이더넷 케이블을 사용할 수 있습니다.|
|비용|★★★★☆|별도의 10GBASE-T 모듈이 필요하지만 광케이블을 설치하지 않고 기존 RJ45 배선을 재사용할 수 있습니다.|

### 2.4 주의 사항 {#24-precautions}

- 안정적인 10G 전송을 위해 CAT6A 이상의 이더넷 케이블을 사용하세요. 하위 등급 케이블을 사용하면 속도가 저하되거나 패킷 손실이 발생할 수 있습니다.

- 케이블 길이는 30 m 이내로 유지하세요. 더 긴 케이블을 사용하면 링크 불안정, 속도 저하 또는 연결 끊김이 발생할 수 있습니다.

- 과열로 인한 고장을 방지하려면 SFP-10G-T 모듈 주변에 충분한 공기 흐름을 확보하세요.

### 2.5 호환 모델 {#25-compatible-models}

다음은 GL.iNet 또는 커뮤니티 회원이 테스트하여 Flint 4와 호환되는 것으로 확인한 SFP+ to RJ45 모듈입니다. 이 목록은 참고용입니다.

|모델|테스트 수행자|
|---|---|
|ipolex 10G Base-T RJ45 30m|GL.iNet|
|ipolex ASF-GE-T 1000Base-T SFP RJ-45 100m|GL.iNet|
|QSFPTEK QT-SFP-10G-T UB RJ45 30m|GL.iNet|
|XZSNET-SFP10G-T RJ45 30m|GL.iNet|
|10Gtek ASF-10G-T RJ45 30m|GL.iNet|
|10Gtek ASF-2G-T 2.5GBase-T SFP RJ-45 100m|GL.iNet|
|10Gtek ASF-10G2-T 1G/2.5G/5G/10GBase-T RJ-45 30m|커뮤니티 회원|
|HUAWEI SFP-1000BASE-T-RJ45-100m SFP-1000Base-T|커뮤니티 회원|
|Xicom SFP-2.5G-T 100/1000M/2.5G RJ45 100m|커뮤니티 회원|
|ONTI OBT-C2GE-R10 SFP 2500Base-TX RJ45 100m|커뮤니티 회원|
|H!Fiber ASF-GE2-T 10/100/1000Base-T SFP SGMII RJ-45 100m|GL.iNet|

## 방식 3. PON-ONU SFP+ 스틱 {#solution-3-pon-onu-sfp-stick}

### 3.1 사용 사례 {#31-scenarios}

PON-ONU SFP+ 스틱은 ONU 광 모뎀의 기능을 제공하여 Flint 4의 SFP+ 포트에 일반적인 GPON/XGS-PON 가정용 광 회선을 직접 종단 연결할 수 있게 합니다. 이 방식은 광 회선 액세스와 라우팅을 하나의 장치에 통합하므로 별도의 외장 광 모뎀이 필요하지 않습니다. 고급 사용자와 매니아를 위한 구성으로, 특히 가정용 네트워크의 장치 수를 줄이고 라우터를 ISP의 PON 광 회선에 직접 연결하려는 사용자에게 적합합니다.

### 3.2 연결 구성 {#32-topology}

Flint 4 10G SFP+ 포트 → PON-ONU SFP+ 스틱 → ISP GPON/XGS-PON 광 회선 (인입 케이블, PON 분배기 및 ISP OLT 포함)

![](https://static.gl-inet.com/docs/router/en/4/faq/connecting_10g_sfp+_port_on_flint4/topology3.png){class="glboxshadow"}

### 3.3 장단점 {#33-pros-and-cons}

아래 표는 PON-ONU SFP+ 스틱을 사용하는 방식의 주요 성능 및 사용 편의성을 평가한 것입니다. 참고할 수 있도록 별점과 상세 설명을 함께 제공합니다.

|평가 항목|별점|설명|
|---|---|---|
|전송 거리|★★★★★|가정용 및 일반적인 상업용 광 액세스에 사용되는 표준 PON 전송 거리를 지원합니다.|
|간섭 내성|★★★★★|광 전송은 일반적인 PON 광 액세스 표준에 따라 높은 간섭 내성과 신호 안정성을 제공합니다.|
|에너지 효율|★★☆☆☆|고속 작동 시 상당한 열이 발생합니다. 성능 저하와 연결 끊김을 방지하려면 보조 냉각이 필요합니다.|
|호환성|★★☆☆☆|이 방식은 매니아를 위한 비공식 구성입니다. 호환성은 ISP의 허용 목록과 스틱 모델에 따라 달라지며, 장시간 작동 시 불안정할 수 있습니다.|
|설치 편의성|★★☆☆☆|ISP의 사전 확인, SN/PLOAM 인증 설정 및 충분한 냉각이 필요합니다. 구성이 비교적 복잡합니다.|
|비용|★★★☆☆|별도의 광 모뎀 비용은 들지 않지만 IPTV와 음성 통화 같은 서비스에 영향을 줄 수 있으며, 공식 기술 지원은 제공되지 않습니다.|

### 3.4 주의 사항 {#34-precautions}

- **ISP의 허용 여부를 사전에 확인하세요**: ISP의 PON 네트워크에서 고객 소유의 타사 ONU 하드웨어를 사용할 수 있는지 문의하고, SN 등록 코드와 PLOAM 비밀번호를 비롯한 필수 인증 매개변수를 확보하세요.

- **방열은 필수입니다**: 고온으로 인한 성능 저하, 패킷 손실 및 연결 끊김을 방지하려면 PON-ONU 스틱에 보조 냉각을 제공하세요.

- **서비스를 보장하지 않습니다**: GL.iNet은 이 방식에 대한 기술 지원을 제공하지 않습니다. 네트워크 불안정, 속도 변동 또는 부가 서비스 관련 문제는 공식 펌웨어 또는 사후 지원의 대상이 아닙니다.

- 모듈 허용 목록 규칙은 ISP마다 다릅니다. 구매 전에 ISP가 지원하는 PON 스틱 모델을 확인하세요.

### 3.5 호환 모델 {#35-compatible-models}

다음은 GL.iNet 또는 커뮤니티 회원이 테스트하여 Flint 4와 호환되는 것으로 확인한 PON-ONU SFP+ 스틱입니다. 이 목록은 참고용입니다.

|모델|테스트 수행자|
|---|---|
|HUAWEI MA5671A 2.5G ONU stick|GL.iNet|
|NOKIA GPON ONT SFP Class I Laser G-010S-A|커뮤니티 회원|

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의해 주세요](https://www.gl-inet.com/contacts/){target="_blank"}.
