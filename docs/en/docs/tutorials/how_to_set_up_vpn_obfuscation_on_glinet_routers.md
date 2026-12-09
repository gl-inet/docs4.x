# How to set up VPN Obfuscation on GL.iNet routers {#how-to-set-up-vpn-obfuscation-on-glinet-routers}

**Note**: GL.iNet routers support AmneziaWG when running firmware v4.9 or later. Please upgrade your router to a supported firmware version first.

This tutorial introduces two scenarios for setting up AmneziaWG obfuscation on GL.iNet routers.

## Using two GL.iNet routers {#using-two-glinet-routers}

This scenario uses two GL.iNet routers to establish a VPN obfuscation connection via the AmneziaWG protocol.

- Brume 3 (GL-MT5000): A VPN Server for home use.
- Beryl AX (GL-MT3000): A portable VPN Client for on-the-go use. 

### Set up VPN server {#set-up-vpn-server}

1. Log in to the Brume 3's web Admin Panel. 

    Connect a device (e.g., your laptop or PC) to the Brume 3's LAN port via an Ethernet cable. Open a browser and enter the default admin address (usually `192.168.8.1`), then log in with your admin password.

2. Complete the Brume 3 initial setup for internet access.

    If the Brume 3 is used as the primary router, connect its WAN port to the upstream network such as an ISP modem. 
    
    If it is not the primary router (i.e., there is another upstream device, such as an ISP router, acting as the primary router), a **port forwarding** setup is required on your primary router. Please refer to [How to set up port forwarding on your primary router](how_to_set_up_port_forwarding.md).

3. Enable DDNS (Optional).

    Enable the DDNS function if your Public IP is not static but dynamic.
    
    From the left sidebar, navigate to **APPLICATIONS** -> **Dynamic DNS**. Toggle on **Enable DDNS**, agree to the **Terms of Service & Privacy Policy**, then click **Apply**.

    ![enable ddns](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/enable_ddns.png){class="glboxshadow"}

4. Enable Obfuscation. 

    From the left sidebar, navigate to **VPN** > **WireGuard Server** -> **Configurations** tab, toggle on **Enable Obfuscation**, then click **Apply**.

    ![enable obfuscation](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation1.png){class="glboxshadow"}

    If you need to set the obfuscation parameters manually, click **Set Obfuscation Parameters** to expand the parameter fields, adjust the values as needed, and click **Apply**. We recommend keeping the default settings and changing them only if you are familiar with these parameters. See [AmneziaWG Obfuscation on GL.iNet routers](../faq/amneziawg_obfuscation.md).
    
    ![enable obfuscation](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation2.jpg){class="glboxshadow"}

    Starting with firmware v4.11.1, you can also switch the obfuscation version: select the version you need from the drop-down list, click **Regenerate**, and then click **Apply**. 
    
    The video below shows how to do this.

    <video src="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4"
        controls playsinline preload="metadata" width="800" style="max-width:100%;height:auto">
    Your browser does not support embedded video. Open the demonstration in a new tab: <a href="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4" target="_blank" rel="noopener">select_version.mp4</a>.
    </video>

5. Export configuration file.

    On the **WireGuard Server** page, switch to **Profiles** tab, click the **Add** button to create a configuration file for Beryl AX to connect.

    ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles1.png){class="glboxshadow"}

    Set a descriptive name (e.g., Travel Router), then click **Apply**.

    ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles2.png){class="glboxshadow"}

    In the pop-up window, click **Export** to download the configuration file to your device for later use.

    ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/wg_config_qrcode.png){class="glboxshadow"}

6. Start the VPN server. 

    At the top of the **WireGuard Server** page, click the **Start** button to run the server. 

    ![server start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start1.png){class="glboxshadow"}

    Then your VPN server with AmneziaWG obfuscation is enabled. You can now connect to this VPN server Brume 3 via the AmneziaWG app, or a GL.iNet router running firmware that supports AmneziaWG obfuscation. 
    
    **Note: Clients that do not support AmneziaWG obfuscation will be unable to connect.**

    ![server start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start2.png){class="glboxshadow"}

### Set up VPN client {#set-up-vpn-client}

1. Log in to the Beryl AX's web Admin Panel. 

    Connect a device (e.g., your laptop or PC) to the Beryl AX's Wi-Fi or LAN port via an Ethernet cable. Open a browser and enter the default admin address (usually `192.168.8.1`), then log in with your admin password.

2. Complete the Beryl AX initial setup for internet access.

    **Tips**: Please connect the Beryl AX to a network different from Brume 3. For example, you can enable mobile hotspot for Beryl AX to connect.

3. Upload configuration file. 

    From the left sidebar, navigate to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab in the upper-right corner and click **Add Manually**. On firmware v4.8 and earlier, navigate to **VPN** -> **WireGuard Client** and click **+ New Group**. 

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    A new group will appear in the left sidebar. You can set a descriptive name (e.g., Home Router).

    ![client add a group](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_add_group.png){class="glboxshadow"}

    Upload the previously exported configuration file on the right side.

    ![client upload file](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_upload_file.png){class="glboxshadow"}

    After uploading the configuration file and passing verification, click **Apply**.

    ![client uploaded](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_uploaded.png){class="glboxshadow"}

    The page will refresh, with one configuration file displayed in the list. 
    
4. Start VPN connection.

    Click the three-dot icon and then select **Start**.

    ![client start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_start.png){class="glboxshadow"}

    Wait for about 1 minute. If the status indicator turns green, it means the VPN connection is successful.

    ![client connected](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_connected.png){class="glboxshadow"}

    Turn to the **VPN Dashboard**, you will see that the Beryl AX has been connected to the Home router Brume 3.

    ![client dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_home.png){class="glboxshadow"}

5. Double Check (Optional).

    Log in to the Brume 3's web Admin Panel, navigate to **VPN** -> **WireGuard Server**. You will also see an online client, which is Beryl AX, currently connected to this VPN server Brume 3.

    ![server online client](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_online_client.png){class="glboxshadow"}

    The VPN connection is complete. All devices on the Beryl AX now access the internet via the Brume 3's gateway, enabling a VPN obfuscation connection.

## Using a single GL.iNet router {#using-a-single-glinet-router}

This scenario uses a single GL.iNet router **Brume 3 (GL-MT5000)** as a VPN client to connect to an AmneziaVPN server. 

In this case, you don't need to deploy your own server. Simply download an AmneziaWG configuration file from the [official Amnezia website](https://amnezia.org/){target="_blank"} or any VPN service provider that integrates AmneziaWG, then upload the file to your GL.iNet router. You will then be able to establish a VPN connection with obfuscation enabled.

### Download configuration {#download-configuration}

<u>Option 1</u>: Download a config from Amnezia Official (Premium subscription required).

1. Log in to the [Amnezia Premium Dashboard](https://cp.amnezia.org/en/login){target="_blank"} with your Subscription Key.

    ![amnezia login](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_login.png){class="glboxshadow"}

2. On the Amnezia Dashboard, turn to the **Connection Assets** -> **Configuration Files**, select a country and download a configuration file to your local for later use.

    ![amnezia config](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_config.png){class="glboxshadow"}

<u>Option 2</u>: Download a config from other VPN provider that integrates AmneziaWG.

Take StarVPN as an example.

1. Head on over to StarVPN [pricing plans](https://www.starvpn.com/#pricing){target="_blank"} and choose a VPN plan that suits your needs. You can register a StarVPN account on checkout or directly [here](https://www.starvpn.com/dashboard/register.php){target="_blank"}.

2. Log in to the [StarVPN Dashboard](https://www.starvpn.com/dashboard){target="_blank"}, locate the **VPN Configuration** and click **AmneziaWG Config** to download the configuration file.
    
    ![starvpn amneziawg config download](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_starvpn.png){class="glboxshadow"}

3. The config may contain IPv6 address. To avoid compatibility and connectivity issues, open the .conf file and remove IPv6 address, as shown below.

    ![starvpn remove ipv6](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_remove_ipv6.png){class="glboxshadow"}

    Then follow the steps below to set up VPN client.

### Set up VPN client {#using-a-single-glinet-router-set-up-vpn-client}

1. Log in to the Brume 3's web Admin Panel. 

    Connect a device (e.g., your laptop or PC) to the Brume 3's LAN port via an Ethernet cable. Open a browser and enter the default admin address (usually `192.168.8.1`), then log in with your admin password.

2. Complete the Brume 3 initial setup for internet access.

3. Upload configuration file. 

    From the left sidebar, navigate to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab in the upper-right corner and click **Add Manually**. On firmware v4.8 and earlier, navigate to **VPN** -> **WireGuard Client** and click **+ New Group**. 

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    A new group will appear in the left sidebar. You can set a descriptive name (e.g., AmneziaVPN).

    ![client amnezia add a group](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_add_group.png){class="glboxshadow"}

    Upload the previously exported AmneziaVPN configuration file on the right side.

    ![client amnezia upload](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_upload.png){class="glboxshadow"}

    After uploading the configuration file and passing verification, click **Apply**.

    ![client amnezia uploaded](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_uploaded.png){class="glboxshadow"}

    The page will refresh, with one configuration file displayed in the list. 
    
4. Start VPN connection.

    Click the three-dot icon and then select **Start**.

    ![client amnezia start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_start.png){class="glboxshadow"}

    Wait for about 1 minute. If the status indicator turns green, it means the VPN connection is successful.

    ![client amnezia connected](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_connected.png){class="glboxshadow"}

    Go to the **VPN Dashboard**. You will see that the Brume 3 is connected to an AmneziaVPN server.

    ![client amnezia dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_amnezia.png){class="glboxshadow"}
    
    The VPN connection is complete. All devices on the Brume 3 now access the internet via the AmneziaVPN server, enabling a VPN obfuscation connection.

---

Related Article:

- [AmneziaWG Official Documentation](https://docs.amnezia.org/documentation/amnezia-wg/){target="_blank"}
- [AmneziaWG Obfuscation on GL.iNet routers](../faq/amneziawg_obfuscation.md)

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
