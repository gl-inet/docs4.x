# 모든 데이터를 VPN을 통해 전송하려면 어떻게 해야 하나요? {#how-to-let-all-data-go-through-vpn}

라우터의 모든 네트워크 트래픽을 VPN을 통해 라우팅하고 VPN 연결이 실패할 때 모든 인터넷 연결을 차단하려면, 아래 단계에 따라 **VPN 킬 스위치**를 활성화하세요.

**참고**: VPN 킬 스위치를 활성화하기 전에 먼저 GL.iNet 라우터에서 VPN 클라이언트를 설정하세요.

## 펌웨어 v4.7 이하 {#for-firmware-v47-or-earlier}

라우터의 웹 관리 패널에 로그인하고 **VPN** -> **VPN Dashboard** -> **VPN Client** 섹션으로 이동한 다음 **Global Options**를 클릭하세요.

![전역 옵션 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.7-global-options-1.png){class="glboxshadow"}

**Block Non-VPN Traffic**(일부 펌웨어 버전에서는 Kill Switch라고 함)을 켠 다음 **Apply**를 클릭하세요.

![전역 옵션 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.7-global-options-2.png){class="glboxshadow gl-80-desktop"}

**참고:** Block Non-VPN Traffic / Kill Switch가 활성화된 상태에서 VPN이 비활성화되거나 연결이 끊어지면, DNS 유출을 방지하기 위해 라우터에 연결된 모든 장치의 인터넷 액세스가 제한됩니다.

## 펌웨어 v4.8 {#for-firmware-v48}

펌웨어 v4.8에서는 VPN 킬 스위치가 두 가지 모드로 나뉩니다.

- **터널 킬 스위치**: 해당 VPN 터널을 활성화하면 기본적으로 활성화됩니다.

- **향상된 킬 스위치(정책 모드)**: 위의 VPN 터널 및 정책에 해당하지 않는 모든 트래픽이 계속 인터넷에 액세스할 수 있도록 기본적으로 비활성화되어 있습니다. 즉, 비VPN 트래픽의 정상적인 인터넷 액세스를 유지합니다.

### 터널 킬 스위치 {#tunnel-kill-switch}

라우터의 웹 관리 패널에서 **VPN** -> **VPN Dashboard**로 이동하세요.

라우터를 VPN 클라이언트로 설정한 경우, VPN을 활성화하면 해당 VPN 터널의 킬 스위치가 기본적으로 활성화됩니다.

![전역 모드 킬 스위치](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-global-mode-killswitch.png){class="glboxshadow"}
<small>(VPN 전역 모드)</small>

![정책 모드 킬 스위치](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-policy-mode-killswitch.png){class="glboxshadow"}
<small>(VPN 정책 모드)</small>

터널 이름 옆의 톱니바퀴 아이콘을 클릭하여 **Tunnel Options**로 들어가세요.

![터널 옵션 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-global-mode-options1.png){class="glboxshadow"}

이 터널의 킬 스위치는 기본적으로 활성화되어 있습니다.

![터널 옵션 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-global-mode-options2.png){class="glboxshadow"}

### 향상된 킬 스위치 {#enhanced-kill-switch}

이 기능은 정책 모드에서 사용할 수 있습니다.

라우터의 웹 관리 패널에서 **VPN** -> **VPN Dashboard**로 이동하고 VPN 모드를 **Policy Mode**로 전환한 다음, 하단에서 **All Other Traffic** 섹션을 찾으세요. 이 섹션은 펌웨어 버전에 따라 약간 다를 수 있습니다.

![기타 모든 트래픽](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-all-other-traffic.png){class="glboxshadow"}

All Other Traffic은 기본 터널 역할을 하며, 위의 VPN 터널이나 정책에 일치하지 않는 트래픽과 VPN 장애 조치에 의해 이 터널로 다시 라우팅된 트래픽에 정상적인 인터넷 액세스를 제공합니다. 기본적으로 활성화되어 있습니다. 이 기능을 끄면 VPN 연결에서 장애 조치로 전환될 트래픽을 포함하여 이러한 모든 트래픽이 차단되므로, 설정된 VPN 터널에서 처리하는 트래픽만 인터넷에 액세스할 수 있습니다. 이는 향상된 킬 스위치와 동일한 보호 기능입니다.

**참고**: All Other Traffic 설정은 각 터널의 개별 킬 스위치 설정보다 우선하지 않습니다.

## 펌웨어 v4.9 이상 {#for-firmware-v49-and-above}

펌웨어 v4.9 이상에서는 **터널 킬 스위치**와 **향상된 킬 스위치**의 두 가지 VPN 킬 스위치를 사용할 수 있습니다.

### 터널 킬 스위치 {#for-firmware-v49-and-above-tunnel-kill-switch}

라우터의 웹 관리 패널에서 **VPN** -> **VPN Dashboard**로 이동하세요.

라우터를 VPN 클라이언트로 설정한 경우, VPN을 활성화하면 해당 VPN 터널의 킬 스위치가 기본적으로 활성화됩니다.

![터널 킬 스위치](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-tunnel-kill-switch.png){class="glboxshadow"}

터널 이름 옆의 톱니바퀴 아이콘을 클릭하여 **Tunnel Options**로 들어가세요.

![터널 옵션 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-tunnel-options-1.png){class="glboxshadow"}

이 터널의 킬 스위치는 기본적으로 활성화되어 있습니다.

![터널 옵션 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-tunnel-options-2.png){class="glboxshadow" width=600}

### 향상된 킬 스위치 {#for-firmware-v49-and-above-enhanced-kill-switch}

라우터의 웹 관리 패널에서 **VPN** -> **VPN Dashboard**로 이동한 다음 오른쪽 상단의 톱니바퀴 아이콘을 클릭하세요.

![기타 모든 트래픽 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-all-other-traffic-1.png){class="glboxshadow"}

트래픽 정책 제어에는 **Allow Non-VPN Traffic**과 **Enhanced Kill Switch**의 두 가지 옵션이 있습니다.

![기타 모든 트래픽 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-all-other-traffic-2.png){class="glboxshadow" width=600}

- **Allow Non-VPN Traffic**: 기본적으로 활성화되어 있습니다. 위의 VPN 터널이나 정책에 일치하지 않는 트래픽과 VPN 장애 조치에 의해 이곳으로 다시 라우팅된 트래픽에 정상적인 인터넷 액세스를 허용합니다.

- **Enhanced Kill Switch**: 활성화하면 모든 장치가 반드시 VPN을 통해 인터넷에 액세스하도록 합니다. VPN 터널에 일치하지 않는 모든 트래픽은 차단됩니다. 이 설정은 개별 VPN 터널에 설정된 킬 스위치보다 우선하지 않습니다.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
