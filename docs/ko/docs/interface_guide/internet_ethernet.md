# 이더넷 케이블로 인터넷에 연결하기 {#connect-to-the-internet-via-an-ethernet-cable}

WAN 포트에 이더넷 케이블을 연결하여 라우터를 광대역 네트워크에 연결하세요. 일반적으로 IP 주소를 자동으로 받습니다(DHCP). 고정 IP 또는 PPPoE를 수동으로 설정할 수도 있습니다. 이 방식은 안정성이 높고 속도가 빨라 고정 광대역 연결을 사용하는 가정 및 사무실 환경에 적합합니다.

아래 단계에 따라 이더넷 케이블로 라우터를 인터넷에 연결하세요.

1. 이더넷 케이블로 라우터의 WAN 포트를 업스트림 기기(예: ISP 모뎀, 라우터, 네트워크 스위치 또는 이더넷 단자)에 연결하세요.

2. 라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Ethernet** 영역으로 이동하세요.

    연결에 성공하면 Ethernet 영역에 프로토콜, IP 주소, 게이트웨이, DNS 서버를 비롯한 네트워크 세부 정보가 표시됩니다.

    ![이더넷](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/ethernet_1.png){class="glboxshadow"}

**팁**: 필요에 따라 WAN 포트의 역할을 LAN 포트로 전환할 수 있습니다. 라우터를 [리피터](internet_repeater.md)로 사용할 때는 물리적 WAN 포트를 사용하지 않으므로 이 기능이 유용합니다. WAN을 LAN으로 전환하면 LAN 포트를 하나 더 사용할 수 있습니다.

## 프로토콜 {#protocol}

DHCP, Static, PPPoE의 3가지 프로토콜이 있습니다. 변경하려면 **Modify**를 클릭하세요.

![프로토콜 변경](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/ethernet_2.png){class="glboxshadow"}

* DHCP

    DHCP는 기본 프로토콜이자 가장 일반적인 프로토콜로, IP 네트워크의 클라이언트-서버 구조를 통해 네트워크 기기에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다.

    ![이더넷 DHCP](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/ethernet_3.png){class="glboxshadow"}

* Static

    ISP(인터넷 서비스 제공업체)가 고정 IP 주소를 제공하거나 IP 주소, 게이트웨이, 서브넷 마스크 등의 네트워크 정보를 수동으로 설정하려는 경우 Static이 필요합니다.

    ![이더넷 고정 IP](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/ethernet_4.png){class="glboxshadow"}

* PPPoE

    PPPoE는 대부분의 ISP에서 사용하는 프로토콜입니다. 일반적으로 ISP는 모뎀과 함께 인터넷 설정에 필요한 사용자 이름 및 비밀번호를 제공합니다.

    ![이더넷 PPPoE](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/ethernet_5.png){class="glboxshadow"}

## 고급 설정 {#advanced}

위의 세 프로토콜에는 필수 설정 외에도 선택적으로 구성할 수 있는 고급 설정이 있습니다.

* **VLAN ID**: 제공업체의 서버가 인터페이스에 특정 태그 VLAN ID를 사용하도록 요구하는 경우에만 이 설정이 필요합니다.

* **TTL**: TTL(Time To Live)은 패킷이 네트워크에서 유지될 수 있는 최대 시간을 정의합니다. 기본적으로 라우터는 클라이언트 기기에서 수신한 패킷의 TTL을 1 감소시킨 후 전달합니다. TTL 설정은 IPv4에만 적용됩니다.

    **참고**: TTL을 재정의하거나 스푸핑해야 하는 경우 여기에 고정 값을 설정하세요. 대부분의 모델에서는 자동 감소를 보정하기 위해 원하는 실제 TTL 값에 1을 더한 값을 입력해야 합니다. Mudi 7 (GL‑E5800)은 입력한 값을 변경하지 않고 적용합니다.

* **HL**: IPv6의 HL(Hop Limit) 필드는 네트워크에서 데이터 패킷의 전송 홉 수를 제한하며, IPv4의 TTL과 같은 역할을 합니다.

* **MTU**: 기본 MTU 값은 1500바이트입니다.

## 이더넷 포트 {#ethernet-port}

오른쪽 상단의 톱니바퀴 아이콘을 클릭하면 라우터의 이더넷 포트를 관리할 수 있는 [이더넷 포트](ethernet_port.md) 페이지로 이동합니다.

![이더넷 포트 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/ethernet_6.png){class="glboxshadow"}

**WAN** 페이지에는 포트 역할(WAN 또는 LAN으로 사용), MAC 모드 및 MAC 주소, 협상된 네트워크 포트 속도가 표시됩니다.

![이더넷 포트 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/wan.png){class="glboxshadow"}

**LAN** 페이지에는 포트 역할과 협상된 네트워크 포트 속도가 표시됩니다.

![이더넷 포트 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/lan.png){class="glboxshadow"}

자세한 내용은 [이더넷 포트](ethernet_port.md)를 참조하세요.

## 문제 해결 {#troubleshooting}

WAN 포트에 이더넷 케이블이 연결되어 있지만 인터넷을 사용할 수 없는 경우 아래와 같은 노란색 메시지가 표시됩니다.

**"The interface is connected, but the Internet can't be accessed."**

![이더넷 경고](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_ethernet/ethernet_9.jpg){class="glboxshadow gl-90-desktop"}

이 문제를 해결하려면 다음을 수행하세요.

1. 업스트림 기기가 인터넷에 연결되어 있는지 확인하세요.

2. [Multi-WAN](multi-wan.md) 페이지로 이동하여 이더넷 인터페이스 상태를 확인하세요.

---

관련 문서

- [인터넷 페이지](internet.md)
- [각 인터넷 연결 방식의 우선순위를 설정하는 방법](multi-wan.md)
- [여러 인터넷 연결 방식을 동시에 사용할 때 부하 분산을 설정하는 방법](multi-wan.md)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
