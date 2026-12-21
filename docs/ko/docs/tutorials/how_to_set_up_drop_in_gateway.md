# GL.iNet 라우터에서 Drop-in Gateway를 설정하는 방법 {#how-to-set-up-drop-in-gateway-on-a-glinet-router}

GL.iNet은 기본 라우터에 AdGuard Home, 암호화된 DNS 및 VPN 등 기본 라우터에 없을 수 있는 기능을 추가하는 Drop-in Gateway 기능을 제공합니다. 이 기능을 사용하면 기본 라우터를 평소처럼 계속 사용하면서 추가 기능을 이용할 수 있습니다. 

기본 라우터에 연결된 [모든 기기](#enable-drop-in-gateway-for-all-devices) 또는 [특정 기기](#enable-drop-in-gateway-for-specific-devices)에 Drop-in Gateway를 활성화할 수 있습니다. 설정에 맞는 섹션을 따르세요.

**참고**: v4.5.0 미만의 펌웨어 버전을 사용하는 모델은 모든 기기에 대해서만 Drop-in Gateway를 활성화할 수 있습니다. Drop-in Gateway가 활성화되면 모든 클라이언트 기기가 Drop-in Gateway를 통해 네트워크에 연결되며, 연결된 클라이언트의 모든 트래픽이 먼저 이 라우터에서 처리됩니다.

---

## 모든 기기에 Drop-in Gateway 활성화 {#enable-drop-in-gateway-for-all-devices}

### 1. GL.iNet 라우터를 기본 라우터에 연결 {#1-connect-glinet-router-to-the-main-router}

이더넷 케이블로 GL.iNet 라우터의 WAN 포트를 기본 라우터의 LAN 포트에 연결하세요.

### 2. Drop-in Gateway 활성화 {#2-enable-drop-in-gateway}

Drop-in Gateway를 활성화하는 방법은 라우터 관리자 패널 또는 GL.iNet 모바일 앱을 통한 두 가지가 있습니다. 

??? "웹 관리 패널 사용"

    1. 웹 브라우저에 `192.168.8.1`을 입력하세요.  

    2. 비밀번호를 입력한 다음 **Login**을 클릭하세요. 

    3. 왼쪽 사이드바에서 **Network** > **Drop-in Gateway**를 클릭하세요. 

        ![Drop-in Gateway 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/click-drop-in-gateway.jpeg){class="glboxshadow"}

    4. **Enable Drop-in Gateway Mode** 옆의 토글 스위치를 켜세요. 

    5. **All devices are networked through drop-in gateway**를 선택하세요. 

        ![모든 기기 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/select-all-devices.jpeg){class="glboxshadow"}

    6. **Apply**를 클릭하세요. 

??? "GL.iNet 모바일 앱 사용"

    **참고:** 시작하기 전에 기기에 GL.iNet 모바일 앱을 설치하세요. 

    1. 앱의 기본 화면에서 **System** 탭 > **Drop-in Gateway**를 누르세요.

        ![Drop-in Gateway 누르기](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/tap-drop-in-gateway.jpeg){class="glboxshadow"}

    2. **Enable**을 누르세요. 

    3. **Devices are networked via drop-in gateway**에서 **All**을 누르세요.

        ![All 누르기](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/drop-in-gateway-tap-all.jpeg){class="glboxshadow"}

    4. **Done**을 누르세요. 

### 3. 기본 라우터에서 DHCP 서버 비활성화 {#3-disable-dhcp-server-on-the-main-router}

기본 라우터에 로그인하여 DHCP 서버를 비활성화하세요. 라우터 제조업체가 제공하는 지침을 참조하거나 지원 센터에 문의할 수 있습니다. 

### 4. AdGuard, DNS, VPN 및 기타 기능 설정 {#4-set-up-adguard-dns-vpn-and-other-features}

GL.iNet 라우터에서 원하는 기능을 활성화하려면 다음 가이드를 따르세요.

* [AdGuard Home](../interface_guide/adguardhome.md){target="_blank"}
* [암호화된 DNS](../interface_guide/dns.md){target="_blank"}
* [자녀 보호](../interface_guide/parental_control.md){target="_blank"}
* [WireGuard Client](../interface_guide/wireguard_client.md){target="_blank"}
* [OpenVPN Client](../interface_guide/openvpn_client.md){target="_blank"}

---

## 특정 기기에 Drop-in Gateway 활성화 {#enable-drop-in-gateway-for-specific-devices}

### 1. GL.iNet 라우터를 기본 라우터에 연결 {#1-connect-glinet-router-to-the-main-router_1}

이더넷 케이블로 GL.iNet 라우터의 WAN 포트를 기본 라우터의 LAN 포트에 연결하세요.

### 2. Drop-in Gateway 활성화 {#2-enable-drop-in-gateway_1}

Drop-in Gateway를 활성화하는 방법은 라우터 관리자 패널 또는 GL.iNet 모바일 앱을 통한 두 가지가 있습니다. 

??? "웹 관리 패널 사용"

    1. 웹 브라우저에 `192.168.8.1`을 입력하세요. 

    2. 비밀번호를 입력한 다음 **Login**을 클릭하세요. 

    3. 왼쪽 사이드바에서 **Network** > **Drop-in Gateway**를 클릭하세요. 

        ![Drop-in Gateway 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/click-drop-in-gateway.jpeg){class="glboxshadow"}

    4. **Enable Drop-in Gateway Mode** 옆의 토글 스위치를 켜세요. 
    
    5. **Some devices select their own networking gateway**를 선택하세요. 

        ![일부 기기 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/select-some-devices.jpeg){class="glboxshadow"}

    6. **Apply**를 클릭하세요. 

    **참고:** 이 탭을 닫지 마세요. 다음 단계에서 화면에 표시된 IP 주소를 입력해야 합니다.

??? "GL.iNet 모바일 앱 사용"

    **참고:** 시작하기 전에 기기에 GL.iNet 모바일 앱을 설치하세요. 

    1. 앱의 기본 화면에서 **System** 탭 > **Drop-in Gateway**를 누르세요.
    
        ![Drop-in Gateway 누르기](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/tap-drop-in-gateway.jpeg){class="glboxshadow"}
    
    2. **Enable**을 누르세요. 
    
    3. **Devices are networked via drop-in gateway**에서 **part**를 누르세요.
    
        ![part 누르기](https://static.gl-inet.com/docs/router/en/4/tutorials/how_to_set_up_drop_in_gateway/drop-in-gateway-tap-part.jpeg){class="glboxshadow"}

    4. **Done**을 누르세요. 

    **참고:** 이 탭을 닫지 마세요. 다음 단계에서 화면에 표시된 IP 주소를 입력해야 합니다. 

### 3. 특정 기기에서 게이트웨이 및 DNS 설정 {#3-set-gateway-and-dns-on-specific-device}

??? "Windows"
    
    1. 기기를 기본 라우터에 연결하세요. 
    2. Windows에서 **Settings** > **Network & Internet**을 여세요.
    3. 연결 방법에 따라 다음 단계를 따르세요. 
        * Ethernet: **Ethernet**을 클릭하세요. 
        * Wi-Fi: **Wi-Fi**를 클릭한 다음 Wi-Fi 네트워크 이름을 클릭하세요. 
    4. IPv4 주소를 복사하세요. **IP assignment** 옆의 **Edit**를 클릭하세요. 
    5. **Manual**을 클릭하세요. 
    6. **IPv4**를 켜세요.
    7. 다음 정보를 입력하세요. 
        * **IP address:** 4단계에서 복사한 IP 주소를 붙여 넣으세요. 
        * **Subnet mask:** **255.255.255.0**을 입력하세요. 
        * **Gateway:** **Drop-in Gateway** 페이지에 표시된 IP 주소를 입력하세요. 
        * **Preferred DNS:** **Drop-in Gateway** 페이지에 표시된 IP 주소를 입력하세요. 
    8. **Save**를 클릭하세요. 

??? "Android"
    1. 기기를 기본 라우터에 연결하세요. 
    2. Android에서 **Settings**를 여세요. 
    3. **Connections** > **Wi-Fi**를 누르세요.
    4. 연결된 네트워크 옆의 **Settings** 아이콘을 누르세요. 
    5. **View more**를 누르세요. 
    6. **IP settings** > **Static**을 누르세요. 
    7. **Gateway** 및 **DNS 1**에 **Drop-in Gateway** 화면에 표시된 IP 주소를 입력하세요. 
    8. **Save**를 누르세요. 

??? "iOS"
    1. 기기를 기본 라우터에 연결하세요. 
    2. iOS에서 **Settings**를 여세요.
    3. **Wi-Fi**를 누르세요.
    4. 연결된 Wi-Fi 네트워크를 누르세요. 
    5. **IPv4 Address**에서 **IP Address**와 **Subnet Mask**를 기록해 두세요.
    6. **Configure IP** > **Manual**을 누르세요. 
    7. 다음 정보를 입력하세요. 
        * **IP Address:** 5단계에서 확인한 IP Address를 입력하세요. 
        * **Subnet Mask:** 5단계에서 확인한 Subnet Mask를 입력하세요. 
        * **Router:** **Drop-in Gateway** 화면에 표시된 IP 주소를 입력하세요. 
    8. **Save**를 누르세요.
    9. **Configure DNS**를 누른 다음 **Manual**을 누르세요. 
    10. **Add Server**를 누른 다음 **Drop-in Gateway** 화면에 표시된 IP 주소를 입력하세요.
    11. **Save**를 누르세요.

??? "Mac"
    1. 기기를 기본 라우터에 연결하세요.
    2. Mac에서 Apple 아이콘 > **System Settings**를 클릭하세요.
    3. 왼쪽 사이드바에서 **Network**를 클릭하세요.
    4. 연결된 네트워크 옆의 **Details**를 클릭하세요.
    5. **TCP/IP**를 클릭하세요.
    6. **IP Address**와 **Subnet Mask**를 기록해 두세요.
    7. **Configure IPv4** 옆의 **Manually**를 클릭하세요.
    8. 다음 정보를 입력하세요. 
        * **IP address:** 6단계에서 확인한 IP Address를 입력하세요. 
        * **Subnet mask:** 6단계에서 확인한 Subnet Mask를 입력하세요. 
        * **Router:** **Drop-in Gateway** 페이지에 표시된 IP 주소를 입력하세요. 
    9. **OK** > **OK**를 클릭하세요. 

### 4. AdGuard, DNS, VPN 및 기타 기능 설정 {#4-set-up-adguard-dns-vpn-and-other-features_1}

GL.iNet 라우터에서 원하는 기능을 활성화하려면 다음 가이드를 따르세요.

* [AdGuard Home](../interface_guide/adguardhome.md){target="_blank"}
* [암호화된 DNS](../interface_guide/dns.md){target="_blank"}
* [자녀 보호](../interface_guide/parental_control.md){target="_blank"}
* [WireGuard Client](../interface_guide/wireguard_client.md){target="_blank"}
* [OpenVPN Client](../interface_guide/openvpn_client.md){target="_blank"}

---

관련 문서:

- [Drop-in Gateway](../interface_guide/drop-in_gateway.md)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
