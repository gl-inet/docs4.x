# IoT 네트워크 {#iot-network}

**참고**: IoT 네트워크 기능은 펌웨어 v4.9에 도입되었습니다.

펌웨어 v4.10에서는 IoT 네트워크가 [서브넷](subnet.md) 페이지에 있으며, 펌웨어 v4.11 이상에서는 [LAN](lan_4.11.md) 페이지에 있습니다.

---

웹 관리 패널 왼쪽에서 **NETWORK** -> **IoT Network**로 이동하세요.

이 페이지에서는 IoT 기기 전용 Wi-Fi 네트워크를 만들 수 있습니다. 기본 네트워크와 분리되어 있어 호환성과 보안이 향상됩니다.

**참고**: 일부 모델(예: GL-MT5000, GL-MT2500/GL-MT2500A)에는 Wi-Fi 기능이 없으므로 웹 관리 패널에서 IoT 네트워크 설정을 사용할 수 없습니다. GL-E5800도 IoT 네트워크를 지원하지 않습니다.

이 페이지는 기본 설정과 DHCP 서버 설정의 두 섹션으로 구성됩니다.

## 기본 설정 {#basic-settings}

IPv4 사설 주소 범위인 `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8` 내에서 서브넷을 설정할 수 있습니다.

![IoT 네트워크 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot1.png){class="glboxshadow"}

- **Gateway**

    IoT 네트워크의 **기본 게이트웨이**는 **192.168.10.1**입니다. 로컬 네트워크와 충돌하는 경우 다른 주소로 변경하세요.

- **Netmask**

    기본값은 **255.255.255.0**입니다. 더 많은 IP 주소를 포함하는 더 큰 서브넷이 필요한 경우 **255.255.0.0**을 선택할 수도 있습니다.

- **AP Isolation**

    이 기능은 펌웨어 v4.5부터 사용할 수 있습니다.

    클라이언트 기기를 별도의 네트워크 세그먼트로 격리할 수 있습니다. 이렇게 격리된 기기는 동일한 네트워크의 다른 기기와 통신할 수 없습니다.

    **참고:** AP 격리는 Wi-Fi 클라이언트에만 적용되며 유선 기기에는 적용되지 않습니다.

- **Block WAN Subnets**

    이 기능은 펌웨어 v4.8부터 사용할 수 있습니다.

    활성화하면 IoT 네트워크에서 업스트림 네트워크와 해당 서브넷에 액세스할 수 없습니다.

## DHCP 서버 {#dhcp-server}

IoT 네트워크를 활성화하면 해당 DHCP 서버도 함께 활성화됩니다.

DHCP 서버는 IoT 네트워크에 연결된 각 클라이언트 기기에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다. DHCP 서버를 비활성화하면 클라이언트 기기의 네트워크 설정을 수동으로 구성해야 합니다. 고정 IP를 수동으로 구성하는 방법은 [여기](../tutorials/manually_configure_static_ip.md)를 클릭하세요.

필요에 따라 시작 및 끝 IP 주소를 변경할 수 있습니다. 예를 들어 네트워크 규모가 커지거나 작아지는 경우, IP 주소 충돌이 발생하는 경우 또는 서브넷 마스크 범위가 변경되는 경우에 변경할 수 있습니다.

![IoT 네트워크 DHCP 서버 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot2.png){class="glboxshadow"}

필요에 따라 **Advanced**를 클릭하여 추가로 설정하세요.

![IoT 네트워크 고급 설정 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot3.png){class="glboxshadow"}

![IoT 네트워크 DHCP 고급 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot4.png){class="glboxshadow"}

- **Lease Time**: DHCP로 기기에 할당된 IP 주소가 유효한 기간입니다.

- **Gateway**: IoT 네트워크와 인터넷 등의 외부 네트워크 사이에서 트래픽을 라우팅하는 기기입니다.

- **DNS Server 1**: 도메인 이름을 IP 주소로 변환하는 기본 서버입니다.

- **DNS Server 2**: 기본 DNS 서버를 사용할 수 없을 때 도메인 이름 확인에 사용되는 보조 서버입니다.

- **LPR Server**: (Line Printer Remote Server) 인쇄 작업을 관리하고 네트워크 기기에서 원격 프린터로 인쇄 요청을 보낼 수 있도록 하는 서비스입니다. 여러 LPR 프린터 포트를 구성할 수 있습니다.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
