# 기기의 모든 MAC 주소를 확인하려면 어떻게 해야 하나요? {#how-can-i-find-all-mac-addresses-of-my-device}

## 사용 시나리오 {#usage-scenario}

GL.iNet 기기의 MAC 주소는 WAN 1, WAN 2, LAN 포트, 2.4G Wi-Fi, 5G Wi-Fi 등 각 네트워크 인터페이스마다 고유합니다.

일부 호텔, 캠핑장 또는 캠퍼스의 네트워크에 연결할 때는 인터넷에 액세스하기 전에 네트워크 관리자가 허용 목록에 등록할 기기의 MAC 주소를 요청할 수 있습니다.

다음 방법으로 기기의 정확한 MAC 주소를 확인할 수 있습니다.

## 방법 1. 제품 라벨에서 확인(WAN MAC만 해당) {#method-1-via-product-label-for-wan-mac-only}

기기 바닥의 라벨에서 **WAN MAC 주소**를 확인하세요.

예를 들어, 아래 이미지의 WAN MAC은 E4:95:6E:40:DB:A9입니다.

![WAN, LAN 및 Wi-Fi MAC 주소 라벨](https://static.gl-inet.com/docs/router/en/4/faq/how_can_i_know_the_lan_wifi_mac/wan_lan_wifi.png){class="glboxshadow"}

## 방법 2. SSH로 확인 {#method-2-via-ssh}

SSH 사용 방법은 [여기](../tutorials/ssh_log_in_to_the_router.md)를 참고하세요.

SSH에서 **ifconfig**를 입력하면 br-lan, ethx, wlanx 등의 인터페이스가 순서대로 표시된 데이터가 출력됩니다.

### 이더넷 포트의 MAC 주소 확인 {#find-the-mac-of-ethernet-ports}

아래 이미지를 예로 들어 설명합니다.

![ifconfig의 WAN 및 LAN 인터페이스 정보](https://static.gl-inet.com/docs/router/en/4/faq/how_can_i_know_the_lan_wifi_mac/ifcongwan.jpg){class="glboxshadow"}

- **eth0**는 WAN 포트이며 MAC 주소는 **94:83:C4:19:19:08**입니다.

    WAN 포트가 하나 더 있는 경우(예: GL-MT6000) WAN MAC 주소도 하나 더 있습니다.

- **eth1**, **eth2** 등은 LAN 포트이며 MAC 주소는 **94:83:C4:19:19:09**입니다.

    LAN 포트가 여러 개 있더라도 MAC 주소는 하나뿐입니다.

### 무선 포트의 MAC 주소 확인 {#find-the-mac-of-wireless-ports}

아래 이미지를 예로 들어 설명합니다.

![ifconfig의 Wi-Fi 인터페이스 정보](https://static.gl-inet.com/docs/router/en/4/faq/how_can_i_know_the_lan_wifi_mac/ifcongwifi.jpg){class="glboxshadow"}

- **wlan0-1**은 2.4G Wi-Fi이며 MAC 주소는 **96:83:C4:19:19:0B**입니다.

- **wlan1**은 5G Wi-Fi이며 MAC 주소는 **94:83:C4:19:19:0A**입니다.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
