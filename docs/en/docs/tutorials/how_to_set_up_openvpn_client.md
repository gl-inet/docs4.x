# How to set up OpenVPN client on GL.iNet routers {#how-to-set-up-openvpn-client-on-glinet-routers}

This tutorial shows how to set up an OpenVPN client on GL.iNet routers. 

Watch this video or refer to the steps below.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Before you start, ensure you have an active subscription with a VPN service provider that supports OpenVPN manual configuration. If you don't know how to get the configuration file, refer to [this link](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) or contact their support.

Below are steps to set up an OpenVPN client via the router's web Admin Panel.

1. Log in to your router.

    Open a web browser and access the router's web Admin Panel (default IP: 192.168.8.1). Log in with your admin password.

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Navigate to **VPN** -> **VPN Client Profile** and select the **OpenVPN** tab in the upper right corner. On firmware v4.8 and earlier, go to **VPN** -> **OpenVPN Client**.

    If you have a NordVPN subscription, click **NordVPN** to log in; otherwise, click **Add Manually** to upload the OpenVPN configuration files.

    ![openvpn client initial](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}
    
    Refer to the corresponding instruction below based on the VPN service provider you subscribed to.

    ??? "NordVPN"

        1. Click **NordVPN**.

            ![nordvpn 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Enter your service credentials, then click **Save and Continue**. 

            Note: Use the service credentials obtained from your NordVPN Dashboard on the NordVPN website. Do not use your account email address and password.

            ![nordvpn 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Select the locations of the VPN servers you want to connect to, then click **Apply**. You will then get a list of the configuration files.

            ![nordvpn 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Select the VPN server you want to connect to, click the three-dot icon on the right, and select **Start**.

            ![nordvpn 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Other OpenVPN service providers"

        1. Click **Add Manually**. 

            ![add manually 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. A group will be created automatically on the left sidebar. Set a descriptive name for the group, then click the check icon. 

            ![add manually 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Ensure you have downloaded the configuration file provided by your VPN service provider, and the credentials if any. If you don't know how to get the configuration file, refer to [this link](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) or contact their support.
        
        4. Upload the configuration file you downloaded. Enter the credentials if required, then click **Apply**. 

            ![add manually 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Click the three-dot icon on the right and click **Start** to start a connection.

            ![add manually 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Verify VPN connection.

    Open a web browser and search for your IP address and location. If they match the VPN server's IP (instead of your Internet service provider's IP) and location, the VPN connection is successful.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
