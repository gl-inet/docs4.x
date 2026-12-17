# How to connect to NordVPN with a dedicated IP on GL.iNet routers? {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

This article explains how to set up a NordVPN connection with a dedicated IP on GL.iNet routers. 

The following steps use the Slate AX (GL-AXT1800) as an example. The menus may vary slightly due to different firmware versions.

1. Log in to your Nord account and check the dedicated IP details. 

    As shown below, the assigned IP is **193.32.211.142**, and the server is **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Go to [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} and find the configuration file for **United Kingdom 1625**. Download the UDP or TCP configuration file.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Return to your Nord account page, go to **Manual Setup** and click **Set up NordVPN Manually** to get your **service credentials**.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    The service credentials are as follows.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Log in to your router's web Admin Panel, go to **VPN** -> **VPN Client Profile** and select the **OpenVPN** tab in the upper right corner. On firmware v4.8 and earlier, go to **VPN** -> **OpenVPN Client**. Then click **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. A group will be created automatically on the left sidebar. You may set a descriptive name for the group, then click the check icon.

    Upload the configuration file downloaded in Step 2, enter the service credentials obtained in Step 3, then click **Apply**.

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Click the three-dot icon on the right and click **Start** to start a connection. 

    ![start connection](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    You may also go to **VPN Dashboard**, select the configuration file and set your VPN policy before establishing a connection.

7. Once your router connects to NordVPN, open a browser and visit [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} or any other IP address lookup website. If your current IP matches the dedicated IP from NordVPN, the VPN connection is successful.

    ![verify ip address](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
