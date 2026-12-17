# WAN을 LAN으로 변경하기 {#change-wan-to-lan}

라우터의 WAN 포트를 LAN 포트로 변경할 수 있습니다. 이는 WAN 포트가 필요하지 않은 리피터 모드로 라우터를 사용할 때 특히 유용합니다. WAN 포트를 LAN 포트로 변경하면 LAN 포트가 하나 더 생겨 더 많은 장치를 연결할 수 있습니다.

다음 단계에 따라 WAN을 LAN으로 변경하세요.

## 펌웨어 4.10 {#for-firmware-410}

1. WAN 포트에는 아무것도 연결하지 마세요.

2. 장치를 라우터에 연결하고 라우터의 웹 관리 패널에 접속하세요.

3. 웹 관리 패널에서 **INTERNET** -> **Ethernet 1** 섹션으로 이동하고 오른쪽 상단의 톱니바퀴 아이콘을 클릭하세요.

	![이더넷 포트 설정 아이콘](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_port_1.png){class="glboxshadow"}

4. **Ethernet Port** 페이지로 이동합니다. WAN 포트 아래의 톱니바퀴 아이콘을 클릭하세요.

    ![WAN 포트 설정 아이콘](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_port_2.png){class="glboxshadow"}

5. **LAN**을 클릭하여 이더넷 포트 속성을 변경한 다음 **Apply**를 클릭하세요.

    ![이더넷 포트를 LAN으로 변경](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_port_3.png){class="glboxshadow"}

6. 이더넷 포트 페이지나 이더넷 섹션으로 돌아가면 WAN 포트가 이제 LAN 포트로 사용 중이라고 표시됩니다.

    ![LAN 포트로 변경된 WAN 포트](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_port_4.png){class="glboxshadow"}

	![이더넷 섹션에 표시된 LAN 포트 상태](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_port_5.png){class="glboxshadow"}

이더넷 포트 페이지에서 다시 WAN으로 변경하거나, RESET 버튼을 4초 동안 눌러 WAN 인터페이스를 다시 시작할 수 있습니다.

## 펌웨어 4.7-4.9 {#for-firmware-47-49}

1. WAN 포트에는 아무것도 연결하지 마세요.

2. 장치를 라우터에 연결하고 라우터의 웹 관리 패널에 접속하세요.

3. 웹 관리 패널에서 **INTERNET** -> **Ethernet** 섹션으로 이동하고 오른쪽 상단의 톱니바퀴 아이콘을 클릭하세요.

	![포트 관리 설정 아이콘](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_gear_icon.png){class="glboxshadow"}

	**Port Management** 페이지로 이동하면 WAN 포트가 WAN으로 사용 중이라고 표시됩니다.

	![포트 관리 페이지](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/port_management.jpg){class="glboxshadow"}

4. **LAN**을 클릭하여 이더넷 포트 속성을 변경한 다음 **Apply**를 클릭하세요.

	![LAN으로 변경하고 적용](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/switch_to_lan_apply.jpg){class="glboxshadow"}

	주의 팝업 창에서 **Apply**를 클릭하여 확인하세요.

	![포트 변경 주의 팝업 창](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/caution.png){class="glboxshadow"}

	**참고**: 이 과정에서 Wi-Fi 연결이 일시적으로 끊어질 수 있습니다. 완료되면 라우터에 다시 연결하세요.

5. 이더넷 섹션으로 돌아가면 WAN 포트가 이제 LAN 포트로 사용 중이라고 표시됩니다.

	![LAN으로 사용 중인 WAN 포트](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/wan_using_as_lan.png){class="glboxshadow"}

	**Port Management** 페이지에서 다시 WAN으로 변경하거나, RESET 버튼을 4초 동안 눌러 WAN 인터페이스를 다시 시작할 수 있습니다.

## 펌웨어 4.6 및 이전 버전 {#for-firmware-46-and-earlier}

1. WAN 포트에는 아무것도 연결하지 마세요.

2. 장치를 라우터에 연결하고 웹 관리 패널에 접속하세요.

3. 웹 관리 패널에서 **INTERNET** -> **Ethernet** 섹션으로 이동하면 WAN 포트 상태가 **Using as WAN**으로 표시됩니다. **Change to LAN**을 클릭하세요.

	![인터넷 페이지의 WAN 포트 상태](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_no_cable.png){class="glboxshadow"}

4. **Apply**를 클릭하여 확인하세요.

	![WAN을 LAN으로 변경할 때 표시되는 주의 창](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_change_to_lan_caution.png){class="glboxshadow"}

	**참고**: 이 과정에서 Wi-Fi 연결이 일시적으로 끊어질 수 있습니다. 완료되면 라우터에 다시 연결하세요.

5. 이더넷 섹션으로 돌아가면 `Using as LAN`이 표시됩니다.

	![LAN으로 사용 중인 상태](https://static.gl-inet.com/docs/router/en/4/faq/change_wan_to_lan/ethernet_using_as_lan.png){class="glboxshadow"}

	위 절차를 반복하면 설정을 되돌릴 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
