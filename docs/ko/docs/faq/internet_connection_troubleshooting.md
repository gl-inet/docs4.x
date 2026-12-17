# 인터넷 연결 문제 해결 FAQ {#internet-connection-troubleshooting-faq}

## Q1. 인터넷에 접속할 수 없으면 어떻게 해야 하나요? {#q1-what-should-i-do-if-i-cannot-access-the-internet}

다음 단계에 따라 기본적인 문제 해결을 진행하세요.

1. 물리적 연결을 확인하세요.

    라우터의 WAN 포트와 업스트림 장치(예: 모뎀, ONT 또는 이더넷 단자) 사이에 이더넷 케이블이 제대로 연결되어 있는지 확인하세요. 업스트림 장치의 LED를 확인하여 데이터가 전송되고 있는지 확인하세요.

2. 장치를 재부팅하세요.

    업스트림 장치(예: 모뎀)와 라우터의 전원을 끄세요. 1-2분 동안 기다리세요. 그런 다음 모뎀을 먼저 켜고 완전히 온라인 상태가 될 때까지 기다린 후 라우터의 전원을 켜세요.

3. WAN IP 주소를 확인하세요.

    라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Ethernet** 섹션으로 이동하세요. 아래와 같이 연결 중 상태에서 진행되지 않는다면 DHCP 문제, MAC 바인딩 또는 VLAN 요구 사항이 원인일 수 있습니다.

    ![연결 중 상태](https://static.gl-inet.com/docs/router/en/4/faq/internet_connection_troubleshooting_faq/connecting.png){class="glboxshadow"}

    ISP에 문의하여 인터넷 접속에 **PPPoE username**, **PPPoE password**, **VLAN ID**가 필요한지 확인하세요.

    또한 ISP가 이전에 모뎀/ONT에 **MAC binding**을 설정했는지 확인하세요.

## Q2. MAC 주소는 언제 복제해야 하나요? {#q2-when-should-i-clone-a-mac-address}

일부 ISP는 광대역 연결을 처음 연결된 장치의 MAC 주소에 바인딩합니다. 이 장치는 일반적으로 기존 라우터나 컴퓨터입니다. 이러한 경우 라우터를 교체하면 인터넷 접속을 복구하기 위해 MAC 주소를 복제해야 합니다.

다음 단계에 따라 GL.iNet 라우터에 MAC 주소를 복제하세요.

1. 기존 라우터(또는 이전에 광대역 연결에 바인딩된 컴퓨터)의 MAC 주소를 기록하세요.

2. 라우터의 웹 관리 패널에 로그인하고 **NETWORK** -> **Ethernet Port**(일부 펌웨어 버전에서는 **Port Management**)로 이동하세요. MAC Mode를 **Clone** 또는 **Manual**로 설정하고 MAC 주소를 수동으로 입력한 다음 **Apply**를 클릭하세요.

    ![MAC 주소 복제 설정](https://static.gl-inet.com/docs/router/en/4/faq/internet_connection_troubleshooting_faq/mac_clone.png){class="glboxshadow"}

3. 모뎀(즉, 업스트림 장치)을 재부팅하세요.

## Q3. VLAN ID는 언제 설정해야 하나요? {#q3-when-do-i-need-to-configure-a-vlan-id}

일부 ISP는 인터넷 인증이나 트래픽 분리를 위해 VLAN 태깅을 요구하며, 특히 광섬유 및 IPTV 연결에서 이러한 요구 사항이 있을 수 있습니다. ISP에 문의하여 VLAN ID가 필요한지 확인하세요.

다음 단계에 따라 VLAN ID를 설정하세요.

1. 라우터에 로그인하고 **INTERNET** -> **Ethernet** 섹션으로 이동하세요. **Modify**를 클릭하세요.

2. ISP에서 제공한 VLAN ID를 입력한 다음 **Apply**를 클릭하세요.

    ![VLAN ID 설정](https://static.gl-inet.com/docs/router/en/4/faq/internet_connection_troubleshooting_faq/vlan_id.png){class="glboxshadow"}

## Q4. 그래도 해결되지 않으면 어떻게 해야 하나요? {#q4-what-if-it-still-doesnt-work}

문제가 지속되면 PC나 노트북을 모뎀에 직접 연결하여 인터넷에 접속할 수 있는지 확인하세요.

인터넷에 접속할 수 없다면 ISP 측의 문제일 수 있습니다. ISP에 문의하여 추가 지원을 받으세요.

인터넷에 접속할 수 있다면 라우터 설정과 관련된 문제일 수 있습니다. 기술 지원팀에 [support@gl-inet.com](mailto:support@gl-inet.com)으로 문의하고 다음 정보를 제공하세요.

- 라우터 모델
- 시도한 문제 해결 단계
- 이용 중인 ISP 이름
- 지원에 도움이 될 만한 기타 정보

## ISP 정보 {#isp-information}

아래는 GL.iNet이 고객 피드백, 포럼 및 OpenWRT 자료를 바탕으로 정리한 지역별 ISP 정보이며, 참고용으로만 제공됩니다.

| 국가/지역 | ISP | 연결 유형 | VLAN ID | MAC 복제 필요 여부 | 추가 요구 사항 |
| :--------------- | :---- | :-------------- | :------ | :-------- | :---------------------- |
| 미국 | AT&T Fiber | DHCP (IP Passthrough) | N/A | 아니요 | IP Passthrough 활성화 필수; EAP 인증 우회 필요 |
| 미국 | Spectrum | DHCP | N/A | 예(일부 지역) | 강력한 MAC 바인딩 적용(모뎀 재부팅 필요) |
| 미국 | Verizon Fios | DHCP | N/A | 아니요 | |
| 미국 | Comcast Xfinity | DHCP | N/A | 예(일반적) | 라우터 교체 시 모뎀 재부팅 필수(MAC 바인딩 해제) |
| 미국 | Cox Communications | DHCP | N/A | 예 | 라우터 교체 시 모뎀 재부팅 필수(MAC 바인딩 해제) |
| 미국 | Frontier Fiber | DHCP | N/A | 아니요 | |
| 미국 | CenturyLink / Lumen | PPPoE | 201 | 아니요 | 특정 지역에서는 VLAN이 필요합니다. |
| 캐나다 | Bell Canada Fibe | PPPoE | 35 | 아니요 | |
| 독일 | Deutsche Telekom | PPPoE | 7 | 아니요 | 인터넷 접속에 VLAN 7 필수; PPPoE 자격 증명 필요 |
| 독일 | Vodafone (Kabel) | DHCP | N/A | 예(경우에 따라) | MAC 바인딩이 적용될 수 있음; 라우터 교체 후 모뎀 재부팅 |
| 독일 | 1&1 / O2 (Telekom line) | PPPoE | 7 | 아니요 | 인터넷 접속에 VLAN 7 필수 |
| 독일 | DNS:NET | PPPoE | 37 | 아니요 | |
| 독일 | o2(UGG) | PPPoE | 7 | 아니요 | |
| 영국 | BT Broadband | PPPoE | 101 | 아니요 | VLAN 101 필수; PPPoE 로그인 필요 |
| 영국 | Sky Broadband | DHCP (Option 61) | 101 | 아니요 | DHCP Option 61(클라이언트 식별자) 필요 |
| 영국 | Virgin | DHCP | N/A | 예 | 모뎀이 브리지 모드이며 MAC 복제가 필요합니다. |
| 프랑스 | Orange | DHCP / PPPoE | 832 | 아니요 | VLAN 832 필수; Option 90 인증이 필요할 수 있음 |
| 프랑스 | Free (Freebox) | DHCP | N/A | 아니요 | |
| 프랑스 | Bouygues Telecom | DHCP | 100 | 예 | Bbox MAC 주소 복제 |
| 스페인 | Movistar | PPPoE | 6 | 아니요 | VLAN 6(인터넷), VLAN 2(IPTV), VLAN 3(VoIP) |
| 스페인 | DIGI | PPPoE | 20 | 아니요 | |
| 스페인 | Orange | DHCP | 832/835 | 아니요 | 지역에 따라 VLAN이 다를 수 있음 |
| 이탈리아 | TIM | PPPoE | 835 | 아니요 | VLAN 835 필수 |
| 이탈리아 | Aruba | PPPoE | 835 | 아니요 | |
| 네덜란드 | KPN | DHCP | 6 | 아니요 | 인터넷 접속에 VLAN 6 필수 |
| 네덜란드 | Tweak | DHCP | 34 | 예 | Experia Box MAC 주소 복제 |
| 네덜란드 | Telfort / Oxxio / Tweak | DHCP (IPoE) | 34 | 아니요 | |
| 네덜란드 | Odido | DHCP | 300 | 아니요 | |
| 벨기에 | EDPnet | PPPoE | 10 | 아니요 | |
| 보스니아 헤르체고비나 | BH Telecom | PPPoE | 100 | 아니요 | |
| 크로아티아 | Terrakom | PPPoE | 905 | 아니요 | |
| 체코 | O2 | PPPoE | 848 | 아니요 | |
| 키프로스 | Epic | PPPoE | 35 | 아니요 | |
| 키프로스 | Cyta | PPPoE | 42 | 아니요 | |
| 키프로스 | Cablenet | PPPoE | 42 | 아니요 | |
| 키프로스 | Primetel | PPPoE | 42 | 아니요 | |
| 폴란드 | Orange Polska | PPPoE | 35 | 아니요 | VLAN 35 필수 |
| 폴란드 | T-mobile | PPPoE | 35 | 아니요 | |
| 아일랜드 | Vodafone SIRO | PPPoE | 10 | 아니요 | |
| 아일랜드 | Pure Telecom | PPPoE | 10 | 아니요 | |
| 오스트리아 | A1 Telekom | PPPoE | 2 | 아니요 | |
| 오스트리아 | Fonira | PPPoE | 31 | 아니요 | |
| 튀르키예 | Turknet | PPPoE | 35 | 아니요 | |
| 튀르키예 | Turk Telekom | PPPoE | 35 | 아니요 | |
| 튀르키예 | Turkcell Superonline | PPPoE | N/A | 예 | |
| 튀르키예 | Turksat Kablonet | DHCP/PPPoE | N/A | 아니요 | |
| 그리스 | Cosmote | PPPoE | 835 | 아니요 | |
| 그리스 | Nova | PPPoE | 835 | 예 | |
| 그리스 | DEI/PPC | DHCP | 835 | 아니요 | |
| 일본 | NTT (FLET'S) | PPPoE / IPoE (MAP-E) | N/A | 아니요 | IPoE에는 MAP-E/DS-Lite 호환 라우터 필요 |
| 일본 | SoftBank Hikari | PPPoE / IPoE | N/A | 아니요 | BBIX IPoE 서비스가 일반적으로 사용됨 |
| 인도 | Airtel | PPPoE / DHCP | N/A | 아니요 | 일부 지역에서는 PPPoE 필요 |
| 인도 | JioFiber | DHCP | N/A | 아니요 | 많은 경우 ONT가 잠겨 있음 |
| 싱가포르 | Singtel | PPPoE | 10 | 아니요 | VLAN 10 필수; IPTV는 별도 VLAN 사용 |
| 싱가포르 | StarHub | DHCP | N/A | 아니요 | DHCP 기반 연결 |
| 호주 | NBN (various ISPs) | PPPoE / DHCP | 2(일반적) | 예 | VLAN 2가 일반적이지만 ISP에 따라 다름 |
