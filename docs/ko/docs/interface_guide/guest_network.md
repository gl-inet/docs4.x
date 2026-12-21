# 게스트 네트워크 {#guest-network}

**참고**: 이 페이지의 내용은 펌웨어 v4.5부터 v4.9까지 적용됩니다.

펌웨어 v4.10에서는 게스트 네트워크가 [서브넷](subnet.md) 페이지에 있으며, 펌웨어 v4.11 이상에서는 [LAN](lan_4.11.md) 페이지에 있습니다.

---

웹 관리 패널 왼쪽에서 **NETWORK** -> **Guest Network**으로 이동하세요.

이 페이지에서는 방문자 전용 Wi-Fi 네트워크를 생성할 수 있습니다. 기본 네트워크와 격리되어 보안을 강화하면서 편리한 인터넷 접속을 제공합니다.

**참고**: 일부 모델(예: GL-MT5000, GL-MT2500/GL-MT2500A)에는 Wi-Fi 기능이 없으므로 웹 관리 패널에서 Guest Network 설정을 사용할 수 없습니다.

기본 설정과 DHCP 서버 설정의 두 섹션으로 구성됩니다.

## 기본 설정 {#basic-settings}

IPv4 사설 주소 범위인 `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8` 내에서 서브넷을 설정할 수 있습니다.

![게스트 네트워크 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/guest_network/guest_network_1.png){class="glboxshadow"}

- **Gateway**

    게스트 네트워크의 **기본 게이트웨이**는 **192.168.9.1**입니다. 로컬 네트워크와 충돌하는 경우 다른 주소로 변경하세요.

- **Netmask**

    기본값은 **255.255.255.0**입니다. 더 많은 IP 주소를 포함하는 큰 서브넷이 필요한 경우 **255.255.0.0**을 선택할 수도 있습니다.

- **AP Isolation**

    이 기능은 펌웨어 v4.5부터 제공됩니다.

    클라이언트 장치를 별도의 네트워크 세그먼트로 격리할 수 있습니다. 격리된 장치는 같은 네트워크의 다른 장치와 통신할 수 없습니다.

    **참고:** AP Isolation은 Wi-Fi 클라이언트에만 적용되며 유선 장치에는 적용되지 않습니다.

- **Block WAN Subnets**

    이 기능은 펌웨어 v4.8부터 제공됩니다.

    활성화하면 게스트 네트워크에서 업스트림 네트워크와 해당 서브넷에 액세스할 수 없습니다.

## DHCP 서버 {#dhcp-server}

게스트 네트워크가 활성화되면 해당 DHCP 서버도 활성화됩니다.

DHCP 서버는 게스트 네트워크에 연결된 각 클라이언트 장치에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다. DHCP 서버가 비활성화된 경우 클라이언트 장치의 네트워크 설정을 수동으로 구성해야 합니다. 고정 IP를 수동으로 설정하는 방법은 [여기](../tutorials/manually_configure_static_ip.md)를 참고하세요.

네트워크 규모가 커지거나 작아지는 경우, IP 주소 충돌이 발생하는 경우, 서브넷 마스크 범위가 변경되는 경우 등 필요에 따라 시작 IP 주소와 끝 IP 주소를 변경할 수 있습니다.

![게스트 네트워크 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/guest_network/guest_network_2.png){class="glboxshadow"}

추가 설정이 필요한 경우 **Advanced**를 클릭하세요.

![DHCP 고급 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/guest_network/dhcp_advanced1.png){class="glboxshadow"}

![DHCP 고급 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/guest_network/dhcp_advanced2.png){class="glboxshadow"}

- **Lease Time**: DHCP로 할당된 IP 주소가 장치에서 유효하게 유지되는 기간입니다.

- **Gateway**: 게스트 네트워크와 인터넷 등의 외부 네트워크 간에 트래픽을 라우팅하는 장치입니다.

- **DNS Server 1**: 도메인 이름을 IP 주소로 변환하는 기본 서버입니다.

- **DNS Server 2**: 기본 DNS 서버를 사용할 수 없을 때 도메인 이름 확인에 사용되는 보조 서버입니다.

- **LPR Server**: (Line Printer Remote Server) 인쇄 작업을 관리하고 네트워크 장치가 원격 프린터에 인쇄 요청을 보낼 수 있도록 하는 서비스입니다. 여러 LPR 프린터 포트를 설정할 수 있습니다.

---

관련 문서:

- [GL.iNet 라우터에서 게스트 Wi-Fi 네트워크를 설정하는 방법](../tutorials/how_to_set_up_a_guest_network.md)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
