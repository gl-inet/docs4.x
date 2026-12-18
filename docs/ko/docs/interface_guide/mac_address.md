# MAC 주소 {#mac-address}

이 가이드는 펌웨어 v4.5 이하에 적용됩니다.

MAC Address 페이지의 이전 이름은 MAC Clone이며, v4.2부터 MAC Address로 변경되었습니다.

v4.6부터 Ethernet 및 Repeater 인터페이스의 MAC 주소 설정은 각각 [이더넷 포트](ethernet_port.md) 및 [리피터](internet_repeater.md) 페이지로 이동했습니다.

---

웹 관리 패널 왼쪽에서 **NETWORK** -> **MAC Address**로 이동하세요.

라우터의 기본 MAC 주소를 확인하거나, 클라이언트의 MAC 주소를 복제하거나, MAC 주소를 직접 입력하거나, 임의의 MAC 주소를 생성할 수 있습니다.

장치에서 여러 이더넷 포트를 WAN 포트로 설정할 수 있는 경우, 각 포트의 MAC 주소를 개별적으로 설정할 수 있습니다. MAC 주소 설정은 해당 이더넷 포트를 WAN 포트로 사용할 때만 적용됩니다.

![기본 MAC 주소](https://static.gl-inet.com/docs/router/en/4/interface_guide/mac_address/mac_address.png){class="glboxshadow"}

* 공장 출하 시 기본 MAC 주소입니다.

    ![공장 출하 시 기본 MAC 주소](https://static.gl-inet.com/docs/router/en/4/interface_guide/mac_address/factory_default.png){class="glboxshadow"}

* 클라이언트의 MAC 주소를 복제합니다.

    ![MAC 주소 복제](https://static.gl-inet.com/docs/router/en/4/interface_guide/mac_address/clone.png){class="glboxshadow"}

    **참고:** 최근의 많은 장치는 서로 다른 Wi-Fi에 연결할 때 각각 다른 임의의 MAC 주소를 사용하므로, 여기에 표시되는 MAC 주소가 사용자 장치의 실제 MAC 주소가 아닐 수 있습니다. 장치에 따라 임의로 생성된 MAC 주소를 비공개 Wi-Fi 주소 또는 임의 하드웨어 주소라고 부르기도 합니다.

* MAC 주소를 직접 입력하거나 임의의 MAC 주소를 생성합니다.

    ![MAC 주소 직접 입력 또는 임의의 MAC 주소 생성](https://static.gl-inet.com/docs/router/en/4/interface_guide/mac_address/manual.png){class="glboxshadow"}

## 사용 시나리오 {#usage-scenarios}

공용 핫스팟에 연결할 때 핫스팟이 실제 MAC 주소를 파악하거나 이를 기준으로 인터넷 액세스를 제한하지 못하도록 하려면 임의의 MAC 주소를 사용하세요. [캡티브 포털이 있는 핫스팟에 연결하기](../faq/connect_to_a_hotspot_with_captive_portal.md) 가이드를 참고하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
