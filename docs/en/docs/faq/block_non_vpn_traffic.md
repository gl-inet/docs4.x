# How to let all data go through VPN? {#how-to-let-all-data-go-through-vpn}

If you want all network traffic on the router to be routed through the VPN, and block all Internet connections when the VPN fails, please follow the steps below to enable the **VPN Kill Switch**.

**Note**: Set up VPN client on your GL.iNet router first before enabling VPN Kill Switch.

## For firmware v4.7 or earlier {#for-firmware-v47-or-earlier}

Log in to your router's web Admin Panel, navigate to **VPN** -> **VPN Dashboard** -> **VPN Client** section, and click **Global Options**.

![global options 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.7-global-options-1.png){class="glboxshadow"}

Toggle on **Block Non-VPN Traffic** (also called Kill Switch in some firmware versions), then click **Apply**.

![global options 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.7-global-options-2.png){class="glboxshadow gl-80-desktop"}

**Note:** When Block Non-VPN Traffic / Kill Switch is enabled, if your VPN is disabled or disconnected, all devices connected to the router will be restricted from accessing the Internet to prevent DNS leaks.

## For firmware v4.8 {#for-firmware-v48}

In firmware v4.8, the VPN Kill Switch has been split into two modes.

- **Tunnel Kill Switch**: It is enabled by default when the corresponding VPN tunnel is activated.

- **Enhanced Kill Switch (in Policy Mode)**: It is disabled by default to ensure that all traffic not covered by the VPN tunnels and policies above can still access the Internet. In short, it maintains normal Internet access for non-VPN traffic.

### Tunnel Kill Switch {#tunnel-kill-switch}

On the router's web Admin Panel, navigate to **VPN** -> **VPN Dashboard**.

If you set your router as a VPN client, the Kill Switch for this VPN tunnel is enabled by default once the VPN is activated.

![global mode kill switch](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-global-mode-killswitch.png){class="glboxshadow"}
<small>(VPN Global Mode)</small>

![policy mode kill switch](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-policy-mode-killswitch.png){class="glboxshadow"}
<small>(VPN Policy Mode)</small>

Click the gear icon next to the tunnel name to enter the **Tunnel Options**.

![tunnel options 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-global-mode-options1.png){class="glboxshadow"}

The Kill Switch for this tunnel is enabled by default.

![tunnel options 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-global-mode-options2.png){class="glboxshadow"}

### Enhanced Kill Switch {#enhanced-kill-switch}

This is available in Policy Mode.

On the router's web Admin Panel, navigate to **VPN** -> **VPN Dashboard**, switch the VPN mode to **Policy Mode**, then find a section named **All Other Traffic** at the bottom. This section may vary slightly depending on the firmware version.

![all other traffic](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.8-all-other-traffic.png){class="glboxshadow"}

All Other Traffic serves as the default tunnel, ensuring normal Internet access for traffic that does not match any of the VPN tunnels or policies above, and for traffic rerouted here by VPN failover. It is enabled by default. Turning it off blocks all such traffic, including traffic that would otherwise fail over from a VPN connection, so only traffic handled by the configured VPN tunnels can reach the Internet — the same protection the Enhanced Kill Switch provides.

**Note**: The All Other Traffic setting does not override the individual Kill Switch for each tunnel.

## For firmware v4.9 and above {#for-firmware-v49-and-above}

In firmware v4.9 and above, two types of VPN Kill Switch are available: **Tunnel Kill Switch** and **Enhanced Kill Switch**.

### Tunnel Kill Switch {#for-firmware-v49-and-above-tunnel-kill-switch}

On the router's web Admin Panel, navigate to **VPN** -> **VPN Dashboard**.

If you set your router as a VPN client, the Kill Switch for this VPN tunnel is enabled by default once the VPN is activated.

![tunnel kill switch](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-tunnel-kill-switch.png){class="glboxshadow"}

Click the gear icon next to the tunnel name to enter the **Tunnel Options**.

![tunnel options 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-tunnel-options-1.png){class="glboxshadow"}

The Kill Switch for this tunnel is enabled by default.

![tunnel options 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-tunnel-options-2.png){class="glboxshadow" width=600}

### Enhanced Kill Switch {#for-firmware-v49-and-above-enhanced-kill-switch}

On the router's web Admin Panel, navigate to **VPN** -> **VPN Dashboard**, then click the gear icon in the upper-right corner.

![all other traffic 1](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-all-other-traffic-1.png){class="glboxshadow"}

The traffic policy control provides two options: **Allow Non-VPN Traffic** and **Enhanced Kill Switch**.

![all other traffic 2](https://static.gl-inet.com/docs/router/en/4/faq/block_non_vpn_traffic/4.9-all-other-traffic-2.png){class="glboxshadow" width=600}

- **Allow Non-VPN Traffic**: Enabled by default. It allows normal Internet access for traffic that does not match any of the VPN tunnels or policies above, and for traffic rerouted here by VPN failover.

- **Enhanced Kill Switch**: When enabled, it forces all devices to access the Internet through a VPN. Any traffic that does not match a VPN tunnel will be blocked. This setting does not override the Kill Switch configured for individual VPN tunnels.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
