# LAN {#lan}

**참고**: 이 페이지의 내용은 펌웨어 v4.11 이상에 적용됩니다. 장치에서 다른 펌웨어 버전을 사용 중인 경우 아래 선택기에서 해당 버전의 가이드로 전환하세요.

<div class="gl-link-select" data-label="펌웨어 버전" data-placeholder="펌웨어 v4.11 이상" markdown="1">

- [펌웨어 v4.9 이하](lan.md)
- [펌웨어 v4.10](subnet.md)

</div>

---

웹 관리 패널 왼쪽에서 **NETWORK** -> **LAN**으로 이동하세요.

이 페이지에서는 **Main Network**, **Guest Network**, **IoT Network**, 사용자 지정 **VLAN Networks**를 한곳에서 설정하고 관리할 수 있습니다. 여러 서브넷을 생성하고 관리하여 서로 다른 유형의 장치나 트래픽을 격리할 수 있습니다.

## 기본 네트워크 {#main-network}

**Main Network**는 장치가 기본 Wi-Fi 또는 이더넷 케이블을 통해 연결되는 네트워크입니다.

Main Network에서 모든 인터페이스의 상태, VLAN ID, 라우터 IP 주소, DHCP 범위를 바로 확인할 수 있습니다.

![기본 네트워크 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/main-network-1.png){class="glboxshadow"}

오른쪽 아래의 **Edit**를 클릭하여 Main Network를 설정하세요.

![기본 네트워크 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/main-network-2.png){class="glboxshadow"}

설정 페이지에는 기본 설정, DHCP 서버 설정, 주소 예약이 포함됩니다.

### 기본 설정 {#basic-settings}

IPv4 사설 주소 범위인 `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8` 내에서 서브넷을 설정할 수 있습니다.

![기본 네트워크 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/main-network-basic.png){class="glboxshadow" width=700}

- **Router IP Address**

    라우터 관리 페이지에 접속할 때 브라우저 주소 표시줄에 입력하는 주소입니다.
    
    기본값은 **192.168.8.1**입니다. 네트워크와 충돌하는 경우 변경할 수 있습니다.

- **Netmask**
    
    기본값은 **255.255.255.0**입니다. 더 많은 IP 주소를 포함하는 큰 서브넷이 필요한 경우 **255.255.0.0**을 선택할 수도 있습니다.

- **VLAN ID**
  
    Main Network의 기본 VLAN ID는 **1**이며 변경할 수 없습니다.

- **AP Isolation**

    클라이언트 장치를 별도의 네트워크 세그먼트로 격리할 수 있습니다. 격리된 장치는 같은 네트워크의 다른 장치와 통신할 수 없습니다.

    **참고:** AP Isolation은 Wi-Fi 클라이언트에만 적용되며 유선 장치에는 적용되지 않습니다.

### DHCP 서버 {#dhcp-server}

**DHCP Server**는 기본적으로 활성화되어 있습니다. DHCP 서버는 각 클라이언트 장치에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다.

DHCP 서버가 비활성화된 경우 클라이언트 장치의 네트워크 설정을 수동으로 구성해야 합니다. 고정 IP를 수동으로 설정하는 방법은 [여기](../tutorials/manually_configure_static_ip.md)를 참고하세요.

네트워크 규모가 커지거나 작아지는 경우, IP 주소 충돌이 발생하는 경우, 서브넷 마스크 범위가 변경되는 경우 등 필요에 따라 시작 IP 주소와 끝 IP 주소를 변경할 수 있습니다.

![기본 네트워크 DHCP 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/main-network-dhcp-server-1.png){class="glboxshadow" width=700}

추가 설정이 필요한 경우 **Advanced**를 클릭하세요.

![기본 네트워크 DHCP 고급 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/main-network-dhcp-server-2.png){class="glboxshadow" width=700}

![기본 네트워크 DHCP 고급 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/main-network-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP로 할당된 IP 주소가 장치에서 유효하게 유지되는 기간입니다.

- **Gateway**: 로컬 네트워크와 인터넷 등의 외부 네트워크 간에 트래픽을 라우팅하는 장치입니다.

- **DNS Server 1**: 도메인 이름을 IP 주소로 변환하는 기본 서버입니다.

- **DNS Server 2**: 기본 DNS 서버를 사용할 수 없을 때 도메인 이름 확인에 사용되는 보조 서버입니다.

- **LPR Server** (Line Printer Remote Server): 인쇄 작업을 관리하고 네트워크 장치가 원격 프린터에 인쇄 요청을 보낼 수 있도록 하는 서비스입니다. 여러 LPR 프린터 포트를 설정할 수 있습니다.

### 주소 예약 {#address-reservation}

LAN 내 클라이언트에 예약 IP 주소를 지정하면 해당 클라이언트는 라우터의 DHCP 서버에 접속할 때마다 항상 같은 IP 주소를 받습니다. 고정된 IP 설정이 필요한 컴퓨터나 서버에 예약 IP 주소를 할당할 수 있습니다.

**참고:** 주소 예약이 적용되려면 예약 주소가 지정된 클라이언트를 라우터에 다시 연결해야 합니다.

**Add**를 클릭하여 IP 주소를 예약하세요.

![기본 네트워크 주소 예약 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/address-reservation-1.png){class="glboxshadow" width=700}

팝업 창이 나타납니다.

![기본 네트워크 주소 예약 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/address-reservation-2.png){class="glboxshadow" width=600}

드롭다운 목록에서 **MAC**을 선택하세요. 해당하는 사용 가능한 **IP**가 자동으로 입력됩니다. 쉽게 식별할 수 있도록 **hostname**과 사용자 지정 **name**을 선택적으로 입력할 수 있습니다. 그런 다음 **Submit**을 클릭하세요.

![기본 네트워크 주소 예약 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/address-reservation-3.png){class="glboxshadow" width=600}

새 IP 주소 예약을 추가한 후 아래와 같은 페이지가 나타나면 설정이 완료된 것입니다.

![기본 네트워크 주소 예약 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/address-reservation-4.png){class="glboxshadow" width=700}

## 게스트 네트워크 {#guest-network}

**Guest Network**는 방문자 전용 Wi-Fi 네트워크를 제공합니다. 기본 네트워크와 격리되어 보안을 강화하면서 편리한 인터넷 접속을 제공합니다.

**참고**: 일부 모델(예: GL-MT5000, GL-MT2500/GL-MT2500A)에는 Wi-Fi 기능이 없으므로 웹 관리 패널에서 Guest Network 설정을 사용할 수 없습니다.

Guest Network에서 인터페이스 상태, VLAN ID, 게이트웨이, DHCP 범위를 바로 확인할 수 있습니다.

![게스트 네트워크 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/guest-network-1.png){class="glboxshadow"}

오른쪽 아래의 **Edit**를 클릭하면 페이지 오른쪽에 Guest Network 설정 패널이 열립니다.

![게스트 네트워크 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/guest-network-2.png){class="glboxshadow"}

설정 페이지에는 기본 설정과 DHCP 서버 설정이 포함됩니다.

### 기본 설정 {#guest-network-basic-settings}

IPv4 사설 주소 범위인 `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8` 내에서 서브넷을 설정할 수 있습니다.

![게스트 네트워크 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/guest-network-basic.png){class="glboxshadow" width=700}

- **Gateway**

    Guest Network의 **기본 게이트웨이**는 **192.168.9.1**입니다. 로컬 네트워크와 충돌하는 경우 다른 주소로 변경하세요.

- **Netmask**
    
    기본값은 **255.255.255.0**입니다. 더 많은 IP 주소를 포함하는 큰 서브넷이 필요한 경우 **255.255.0.0**을 선택할 수도 있습니다.

- **VLAN ID**
  
    Guest Network의 기본 VLAN ID는 **9**이며 필요에 따라 변경할 수 있습니다.

- **Associated LAN Ports**

    이 서브넷에 할당할 LAN 포트를 선택하세요. 해당 포트에 연결된 유선 장치는 이 네트워크에 속하게 됩니다.

- **AP Isolation**

    클라이언트 장치를 별도의 네트워크 세그먼트로 격리할 수 있습니다. 격리된 장치는 같은 네트워크의 다른 장치와 통신할 수 없습니다.

    **참고:** AP Isolation은 Wi-Fi 클라이언트에만 적용되며 유선 장치에는 적용되지 않습니다.

- **WAN Access Control**
  
    WAN Access Control은 인터넷과 다른 WAN 서브넷을 포함한 WAN 측 네트워크에 대한 로컬 서브넷의 액세스를 관리합니다.
    
    다음 세 가지 WAN 액세스 제어 모드를 사용할 수 있습니다:

    - **Unrestricted**: 이 서브넷이 인터넷과 다른 WAN 측 서브넷에 제한 없이 액세스하도록 허용합니다.
  
    - **Block WAN Subnet**: 다른 WAN 측 서브넷에 대한 액세스를 차단합니다. 인터넷 접속은 계속 사용할 수 있습니다.
  
    - **Block Internet Access**: 인터넷과 WAN 측 서브넷을 포함한 모든 아웃바운드 액세스를 차단합니다.

### DHCP 서버 {#guest-network-dhcp-server}

**DHCP Server**는 기본적으로 활성화되어 있습니다. DHCP 서버는 각 클라이언트 장치에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다.

DHCP 서버가 비활성화된 경우 클라이언트 장치의 네트워크 설정을 수동으로 구성해야 합니다. 고정 IP를 수동으로 설정하는 방법은 [여기](../tutorials/manually_configure_static_ip.md)를 참고하세요.

네트워크 규모가 커지거나 작아지는 경우, IP 주소 충돌이 발생하는 경우, 서브넷 마스크 범위가 변경되는 경우 등 필요에 따라 시작 IP 주소와 끝 IP 주소를 변경할 수 있습니다.

![게스트 네트워크 DHCP 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/guest-network-dhcp-server-1.png){class="glboxshadow" width=700}

추가 설정이 필요한 경우 **Advanced**를 클릭하세요.

![게스트 네트워크 DHCP 고급 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/guest-network-dhcp-server-2.png){class="glboxshadow" width=700}

![게스트 네트워크 DHCP 고급 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/guest-network-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP로 할당된 IP 주소가 장치에서 유효하게 유지되는 기간입니다.

- **Gateway**: 로컬 네트워크와 인터넷 등의 외부 네트워크 간에 트래픽을 라우팅하는 장치입니다.

- **DNS Server 1**: 도메인 이름을 IP 주소로 변환하는 기본 서버입니다.

- **DNS Server 2**: 기본 DNS 서버를 사용할 수 없을 때 도메인 이름 확인에 사용되는 보조 서버입니다.

- **LPR Server** (Line Printer Remote Server): 인쇄 작업을 관리하고 네트워크 장치가 원격 프린터에 인쇄 요청을 보낼 수 있도록 하는 서비스입니다. 여러 LPR 프린터 포트를 설정할 수 있습니다.

## IoT 네트워크 {#iot-network}

IoT Network는 IoT 장치 전용 Wi-Fi 네트워크를 생성합니다. 기본 네트워크와 격리되어 호환성과 보안을 향상합니다.

**참고**: 일부 모델(예: GL-MT5000, GL-MT2500/GL-MT2500A)에는 Wi-Fi 기능이 없으므로 웹 관리 패널에서 IoT Network 설정을 사용할 수 없습니다.

IoT Network에서 인터페이스 상태, VLAN ID, 게이트웨이, DHCP 범위를 바로 확인할 수 있습니다.

![IoT 네트워크 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/iot-network-1.png){class="glboxshadow"}

오른쪽 아래의 **Edit**를 클릭하면 페이지 오른쪽에 IoT Network 설정 패널이 열립니다. 이 패널에서 기본 설정과 DHCP 서버 설정을 구성할 수 있습니다.

![IoT 네트워크 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/iot-network-2.png){class="glboxshadow"}

### 기본 설정 {#iot-network-basic-settings}

IPv4 사설 주소 범위인 `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8` 내에서 서브넷을 설정할 수 있습니다.

![IoT 네트워크 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/iot-network-basic.png){class="glboxshadow" width=700}

- **Gateway**

    IoT Network의 **기본 게이트웨이**는 **192.168.10.1**입니다. 로컬 네트워크와 충돌하는 경우 다른 주소로 변경하세요.

- **Netmask**
    
    기본값은 **255.255.255.0**입니다. 더 많은 IP 주소를 포함하는 큰 서브넷이 필요한 경우 **255.255.0.0**을 선택할 수도 있습니다.

- **VLAN ID**
  
    IoT Network의 기본 VLAN ID는 **10**이며 필요에 따라 변경할 수 있습니다.

- **Associated LAN Ports**

    이 서브넷에 할당할 LAN 포트를 선택하세요. 해당 포트에 연결된 유선 장치는 이 네트워크에 속하게 됩니다.

- **AP Isolation**

    클라이언트 장치를 별도의 네트워크 세그먼트로 격리할 수 있습니다. 격리된 장치는 같은 네트워크의 다른 장치와 통신할 수 없습니다.

    **참고:** AP Isolation은 Wi-Fi 클라이언트에만 적용되며 유선 장치에는 적용되지 않습니다.

- **WAN Access Control**
  
    WAN Access Control은 인터넷과 다른 WAN 서브넷을 포함한 WAN 측 네트워크에 대한 로컬 서브넷의 액세스를 관리합니다.
    
    다음 세 가지 WAN 액세스 제어 모드를 사용할 수 있습니다:

    - **Unrestricted**: 이 서브넷이 인터넷과 다른 WAN 측 서브넷에 제한 없이 액세스하도록 허용합니다.
  
    - **Block WAN Subnet**: 다른 WAN 측 서브넷에 대한 액세스를 차단합니다. 인터넷 접속은 계속 사용할 수 있습니다.
  
    - **Block Internet Access**: 인터넷과 WAN 측 서브넷을 포함한 모든 아웃바운드 액세스를 차단합니다.

### DHCP 서버 {#iot-network-dhcp-server}

**DHCP Server**는 기본적으로 활성화되어 있습니다. DHCP 서버는 각 클라이언트 장치에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다.

DHCP 서버가 비활성화된 경우 클라이언트 장치의 네트워크 설정을 수동으로 구성해야 합니다. 고정 IP를 수동으로 설정하는 방법은 [여기](../tutorials/manually_configure_static_ip.md)를 참고하세요.

네트워크 규모가 커지거나 작아지는 경우, IP 주소 충돌이 발생하는 경우, 서브넷 마스크 범위가 변경되는 경우 등 필요에 따라 시작 IP 주소와 끝 IP 주소를 변경할 수 있습니다.

![IoT 네트워크 DHCP 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/iot-network-dhcp-server-1.png){class="glboxshadow" width=700}

추가 설정이 필요한 경우 **Advanced**를 클릭하세요.

![IoT 네트워크 DHCP 고급 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/iot-network-dhcp-server-2.png){class="glboxshadow" width=700}

![IoT 네트워크 DHCP 고급 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/iot-network-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP로 할당된 IP 주소가 장치에서 유효하게 유지되는 기간입니다.

- **Gateway**: 로컬 네트워크와 인터넷 등의 외부 네트워크 간에 트래픽을 라우팅하는 장치입니다.

- **DNS Server 1**: 도메인 이름을 IP 주소로 변환하는 기본 서버입니다.

- **DNS Server 2**: 기본 DNS 서버를 사용할 수 없을 때 도메인 이름 확인에 사용되는 보조 서버입니다.

- **LPR Server** (Line Printer Remote Server): 인쇄 작업을 관리하고 네트워크 장치가 원격 프린터에 인쇄 요청을 보낼 수 있도록 하는 서비스입니다. 여러 LPR 프린터 포트를 설정할 수 있습니다.

## VLAN 네트워크 {#vlan-networks}
 
기본 페이지 상단에서 필요에 따라 **VLAN 네트워크**를 추가로 생성하여 서로 다른 유형의 장치나 방문자 트래픽을 격리할 수 있습니다.

![VLAN 네트워크 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/vlan-networks-1.png){class="glboxshadow"}

페이지 오른쪽의 **+ Add** 버튼을 클릭하여 새 네트워크를 설정하세요.

![VLAN 네트워크 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/vlan-networks-2.png){class="glboxshadow"}

### 기본 설정 {#vlan-networks-basic-settings}

이 페이지에서 **VLAN Networks**의 기본 정보를 설정할 수 있습니다.

![VLAN 네트워크 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/vlan-networks-basic-settings.png){class="glboxshadow" width=700}

- **Name**
    
    새로 생성한 서브넷을 식별할 수 있도록 이름을 지정하세요.
  
- **Gateway**

    새 서브넷의 게이트웨이를 수동으로 설정하세요. 기존 LAN 세그먼트와 충돌하는 경우 이 게이트웨이를 변경하세요.

- **Netmask**
    
    기본값은 **255.255.255.0**입니다. 더 많은 IP 주소를 포함하는 큰 서브넷이 필요한 경우 **255.255.0.0**을 선택할 수도 있습니다.

- **VLAN ID**
  
    서브넷을 생성할 때는 **9**에서 **4000** 사이의 VLAN ID를 반드시 할당해야 합니다. 네트워크 충돌을 방지하려면 이미 사용 중인 VLAN ID를 사용하지 마세요.

- **Associated LAN Ports**

    이 서브넷에 할당할 LAN 포트를 선택하세요. 해당 포트에 연결된 유선 장치는 이 네트워크에 속하게 됩니다.

- **AP Isolation**

    클라이언트 장치를 별도의 네트워크 세그먼트로 격리할 수 있습니다. 격리된 장치는 같은 네트워크의 다른 장치와 통신할 수 없습니다.

    **참고:** AP Isolation은 Wi-Fi 클라이언트에만 적용되며 유선 장치에는 적용되지 않습니다.

- **WAN Access Control**
  
    WAN Access Control은 인터넷과 다른 WAN 서브넷을 포함한 WAN 측 네트워크에 대한 로컬 서브넷의 액세스를 관리합니다.
    
    다음 세 가지 WAN 액세스 제어 모드를 사용할 수 있습니다:

    - **Unrestricted**: 이 서브넷이 인터넷과 다른 WAN 측 서브넷에 제한 없이 액세스하도록 허용합니다.
  
    - **Block WAN Subnet**: 다른 WAN 측 서브넷에 대한 액세스를 차단합니다. 인터넷 접속은 계속 사용할 수 있습니다.
  
    - **Block Internet Access**: 인터넷과 WAN 측 서브넷을 포함한 모든 아웃바운드 액세스를 차단합니다.

### DHCP 서버 {#vlan-networks-dhcp-server}

**DHCP Server**는 기본적으로 활성화되어 있습니다. DHCP 서버는 각 클라이언트 장치에 IP 주소와 기타 통신 매개변수를 자동으로 할당합니다.

DHCP 서버가 비활성화된 경우 클라이언트 장치의 네트워크 설정을 수동으로 구성해야 합니다. 고정 IP를 수동으로 설정하는 방법은 [여기](../tutorials/manually_configure_static_ip.md)를 참고하세요.

네트워크 규모가 커지거나 작아지는 경우, IP 주소 충돌이 발생하는 경우, 서브넷 마스크 범위가 변경되는 경우 등 필요에 따라 시작 IP 주소와 끝 IP 주소를 변경할 수 있습니다.

![VLAN 네트워크 DHCP 기본 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/vlan-networks-dhcp-server-1.png){class="glboxshadow" width=700}

추가 설정이 필요한 경우 **Advanced**를 클릭하세요.

![VLAN 네트워크 DHCP 고급 설정 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/vlan-networks-dhcp-server-2.png){class="glboxshadow" width=700}

![VLAN 네트워크 DHCP 고급 설정 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan_4.11/vlan-networks-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP로 할당된 IP 주소가 장치에서 유효하게 유지되는 기간입니다.

- **Gateway**: 로컬 네트워크와 인터넷 등의 외부 네트워크 간에 트래픽을 라우팅하는 장치입니다.

- **DNS Server 1**: 도메인 이름을 IP 주소로 변환하는 기본 서버입니다.

- **DNS Server 2**: 기본 DNS 서버를 사용할 수 없을 때 도메인 이름 확인에 사용되는 보조 서버입니다.

- **LPR Server** (Line Printer Remote Server): 인쇄 작업을 관리하고 네트워크 장치가 원격 프린터에 인쇄 요청을 보낼 수 있도록 하는 서비스입니다. 여러 LPR 프린터 포트를 설정할 수 있습니다.

설정이 완료되면 현재 페이지에 새 VLAN 네트워크가 나타나고 서브넷 정보가 표시됩니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
