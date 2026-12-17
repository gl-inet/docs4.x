# How to enable OpenVPN TAP-S2S mode on GL.iNet routers? {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

OpenVPN TAP-S2S (site-to-site) mode connects the LANs of two GL.iNet routers through an OpenVPN tunnel.

TAP-S2S is useful when you need to:

- Connect two separate LANs so that devices on either LAN can communicate with devices on the other LAN.
- Route internet traffic from the client LAN through the server router.

In this tutorial, the **GL-MT6000** serves as the OpenVPN server router, and the **GL-X3000** serves as the OpenVPN client router.

## TAP-S2S vs. TUN mode {#tap-s2s-vs-tun-mode}

In OpenVPN, TAP uses Layer 2 Ethernet bridging, whereas TUN uses Layer 3 IP routing.

Their network topologies are as follows:

![tap_s2s_topology](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(TAP-S2S network topology)</small>

![tun_topology](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(TUN network topology)</small>

The main differences are shown below.

| Behavior | TAP-S2S mode | TUN mode |
|---|---|---|
| Access the GL-MT6000 Admin Panel from the GL-X3000 LAN | Does not use a virtual IP address | Uses a virtual IP address |
| Access the GL-X3000 Admin Panel from the GL-X3000 LAN | Uses a virtual IP address | Does not use a virtual IP address |
| Access a device on the GL-MT6000 LAN from the GL-X3000 LAN using the target device's IP | Direct access | Additional routing or configuration is required |
| Internet access from the GL-X3000 network | Traffic passes through the GL-MT6000 | Traffic uses the GL-X3000's internet connection directly |
| VPN policy applied to the client network | The GL-MT6000 policy applies | The GL-X3000 policy can apply |

Choose TAP-S2S when you need direct communication between the two LANs. Choose TUN mode when you need routed VPN access and independent client-side network policies.

## Prerequisites {#prerequisites}

Before you begin:

- Both routers must run firmware v4.5 or later. For best compatibility and access to the latest fixes, update both routers to the latest firmware.
- The server router must have a public IP address.
- The server router must run the OpenVPN server.
- The client router must run the OpenVPN client.
- Make sure both routers are connected to the internet.

## Set up OpenVPN server {#set-up-openvpn-server}

1. Log in to the GL-MT6000 web Admin Panel and go to **VPN** -> **OpenVPN Server**. 

2. Select **TAP-S2S** as the device mode, then click **Apply**.

    ![select tap-s2s mode](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Click **Export Client Configuration** at the bottom of the OpenVPN Server page. 

    ![export config 1](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    In the pop-up window, click **Export** to download a client configuration file for later use.

    ![export config 2](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip
    
        1. The address displayed above is the server address used in the VPN configuration. It can be the server's public IP address, DDNS domain, or current WAN IP.
        
        2. If your server's public IP changes frequently, you can enable DDNS to use DDNS domain as the server address.
        
        3. Since firmware v4.8, you can specify the server address from among the public IP, DDNS domain, and current WAN IP. Once changed, the server address in the configuration file will be updated simultaneously.

4. Click **Start** in the upper right corner to start the server.

    ![start server](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## Set up OpenVPN client {#set-up-openvpn-client}

1. Log in to the GL-X3000 web Admin Panel, go to **VPN** -> **VPN Client Profile** and select the **OpenVPN** tab in the upper right corner. On firmware v4.8 and earlier, go to **VPN** -> **OpenVPN Client**.

2. Click **Add Manually**.

    ![client add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. A group will be created automatically on the left sidebar. Set a descriptive name for the group, and click the check icon.

    Upload the configuration file in the upload area on the right.

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Wait for the configuration file to pass verification, then click **Apply**.

    ![upload config apply](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. Your configuration file will be uploaded into this client router. Click the three-dot icon on the right and click **Start** to start a connection.

    ![start connection](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## Verify the connection {#verify-the-connection}

After the TAP-S2S connection is established, the client router's main LAN is bridged to the server router's LAN. Devices configured to obtain an IP address automatically should receive an address from the server router's DHCP server.

You can verify the connection by the following methods.

??? note "Check the VPN status"

    On the client router, go to **VPN** -> **VPN Dashboard** and confirm that the OpenVPN connection is active.

??? note "Check the client router's IP address"

    The client router's IP address changes when TAP-S2S is connected. To find its new IP address, log in to the server router's web Admin Panel and go to **Clients**. 

    Locate the client router and check its assigned IP address, as shown below.

    ![client new ip](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    If any of the following situations occur, the client router will return to its previous network state and its original IP address is restored.

    - The server router loses its network connection.
    - The OpenVPN server is turned off in the server router's web Admin Panel.
    - The OpenVPN client is turned off in the client router's web Admin Panel.

??? note "Check a connected device's network settings"

    On a computer connected to the client router's main LAN, check the IP address, subnet mask, and default gateway.

    The computer should have an IP address in the server router's LAN subnet and use the server router's LAN IP address as its default gateway.

    If the computer still has an address from the client router's original subnet, reconnect it to the network or renew its DHCP lease.

??? note "Test access between the two sites"

    From a device connected to the client router's LAN, access a device on the server router's LAN using the target device's IP address. For example, open a NAS web interface or another available local service.

    Repeat the test in the opposite direction to verify bidirectional access.

    You can also use `ping` if the target device allows ICMP echo requests. A failed ping alone does not necessarily indicate a VPN problem, as the target device's firewall may block these requests.

## Limitations {#limitations}

TAP-S2S supports only **Global Proxy** mode. VPN policies configured on the client router do not apply while TAP-S2S is enabled. Internet traffic from the client network follows the VPN policy configured on the server router.

When the OpenVPN tunnel is established in TAP-S2S mode, the following features are unavailable on the client router:

- OpenVPN Server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.