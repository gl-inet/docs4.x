# LAN {#lan}

**참고**: 이 페이지의 내용은 펌웨어 v4.9 이하에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택기에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.9 이하" markdown="1">

- [펌웨어 v4.10](subnet.md)
- [펌웨어 v4.11 이상](lan_4.11.md)

</div>

---

웹 관리 패널 왼쪽에서 **NETWORK** -> **LAN**으로 이동하세요.

LAN은 장치가 기본 Wi-Fi 또는 이더넷 케이블을 통해 연결되는 네트워크입니다.

기본 설정, DHCP 서버 설정, 주소 예약이 포함됩니다.

## 기본 설정 {#basic-settings}

IPv4 사설 주소 범위인 `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8` 내에서 서브넷을 설정할 수 있습니다.

![LAN 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/basic_settings.jpg){class="glboxshadow"}

- **Router IP Address**

    라우터 관리 페이지에 접속할 때 브라우저 주소 표시줄에 입력하는 주소입니다.
    
    기본값은 **192.168.8.1**입니다. 네트워크와 충돌하는 경우 변경할 수 있습니다.

- **Netmask**
    
    기본값은 **255.255.255.0**입니다. 더 많은 IP 주소를 포함하는 큰 서브넷이 필요한 경우 **255.255.0.0**을 선택할 수도 있습니다.

- **AP Isolation**

    이 기능은 펌웨어 v4.5부터 제공됩니다.

    클라이언트 장치를 별도의 네트워크 세그먼트로 격리할 수 있습니다. 격리된 장치는 같은 네트워크의 다른 장치와 통신할 수 없습니다.

    **참고:** AP Isolation은 Wi-Fi 클라이언트에만 적용되며 유선 장치에는 적용되지 않습니다.

## DHCP 서버 {#dhcp-server}

**DHCP Server**는 기본적으로 활성화되어 있습니다. DHCP 서버는 각 클라이언트 장치에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다.

DHCP 서버가 비활성화된 경우 클라이언트 장치의 네트워크 설정을 수동으로 구성해야 합니다. 고정 IP를 수동으로 설정하는 방법은 [여기](../tutorials/manually_configure_static_ip.md)를 참고하세요.

네트워크 규모가 커지거나 작아지는 경우, IP 주소 충돌이 발생하는 경우, 서브넷 마스크 범위가 변경되는 경우 등 필요에 따라 시작 IP 주소와 끝 IP 주소를 변경할 수 있습니다.

![DHCP 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/dhcp_server.png){class="glboxshadow"}

추가 설정이 필요한 경우 **Advanced**를 클릭하세요.

![DHCP 고급 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/dhcp_advanced_1.png){class="glboxshadow"}

![DHCP 고급 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/dhcp_advanced_2.png){class="glboxshadow"}

- **Lease Time**: DHCP로 할당된 IP 주소가 장치에서 유효하게 유지되는 기간입니다.

- **Gateway**: 로컬 네트워크와 인터넷 등의 외부 네트워크 간에 트래픽을 라우팅하는 장치입니다.

- **DNS Server 1**: 도메인 이름을 IP 주소로 변환하는 기본 서버입니다.

- **DNS Server 2**: 기본 DNS 서버를 사용할 수 없을 때 도메인 이름 확인에 사용되는 보조 서버입니다.

- **LPR Server** (Line Printer Remote Server): 인쇄 작업을 관리하고 네트워크 장치가 원격 프린터에 인쇄 요청을 보낼 수 있도록 하는 서비스입니다. 여러 LPR 프린터 포트를 설정할 수 있습니다.

## 주소 예약 {#address-reservation}

LAN 내 클라이언트에 예약 IP 주소를 지정하면 해당 클라이언트는 라우터의 DHCP 서버에 접속할 때마다 항상 같은 IP 주소를 받습니다. 고정된 IP 설정이 필요한 컴퓨터나 서버에 예약 IP 주소를 할당할 수 있습니다.

**참고:** 설정을 적용하려면 해당 클라이언트를 라우터에 다시 연결해야 합니다.

**Add**를 클릭하여 IP 주소를 예약하세요.

![주소 예약 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_1.png){class="glboxshadow"}

팝업 창이 나타납니다.

![주소 예약 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_2.png){class="glboxshadow"}

드롭다운 목록에서 **MAC**을 선택하면 선택한 MAC에 해당하는 **IP**가 자동으로 입력됩니다. 알아보기 쉬운 이름을 지정한 다음 **Submit**을 클릭하세요.

![주소 예약 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_3.png){class="glboxshadow"}

새 IP 주소 예약을 추가한 후 아래와 같은 페이지가 나타나면 설정이 완료된 것입니다.

![주소 예약 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_4.jpg){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
