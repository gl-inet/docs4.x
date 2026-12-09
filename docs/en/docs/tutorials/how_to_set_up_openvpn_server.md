# How to set up OpenVPN server on GL.iNet routers {#how-to-set-up-openvpn-server-on-glinet-routers}

This tutorial will show you how to set up an OpenVPN server on GL.iNet routers. A VPN server allows you to establish a secure connection to your home or office network remotely. With a GL.iNet router, you can set up an OpenVPN server in a few minutes.

!!! note "Before you start, make sure you meet the following requirements"
    
    - **Public IP address**

        Setting up an OpenVPN server requires a public IP address. To check if you have one, see [Check if you have a public IP address](how_to_check_if_isp_assigns_you_a_public_ip_address.md).

    - **Port forwarding**

        If your GL.iNet router is connected behind a primary router, port forwarding is required. To set it up, see [Set up port forwarding on the primary router](how_to_set_up_port_forwarding.md).

## 1. Log in to your router {#1-log-in-to-your-router}

Open a web browser and access the router's web Admin Panel (default IP: 192.168.8.1). Log in with your admin password.

![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/router-login.png){class="glboxshadow"}

## 2. Enable Dynamic DNS (Optional) {#2-enable-dynamic-dns-optional}

Setting up an OpenVPN server typically requires a **static public IP address**, which provides a fixed endpoint for other devices to access your VPN server. 

However, if you do not have a static public IP address, e.g., a dynamic one instead, you may need to enable **Dynamic DNS (DDNS)** on your GL.iNet router. This allows persistent connectivity to the OpenVPN server even when your public IP address changes dynamically.

Follow the steps below to enable Dynamic DNS.

1. In the router's web Admin Panel, go to **APPLICATIONS** -> **Dynamic DNS**.

2. Toggle on **Enable DDNS**, read and agree to the **Terms of Service & Privacy Policy**, then click **Apply**. 

    ![apply](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/dynamic-dns-click-apply.png){class="glboxshadow" width=600}

## 3. Download configuration file {#3-download-configuration-file}

1. In the router's web Admin Panel, go to **VPN** -> **OpenVPN Server**.

2. Click **Generate Configuration**. 

3. Keep the default settings as-is, then click **Export Client Configuration**. 

    ![click export](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/click-export-client-configuration.png){class="glboxshadow"}

4. In the pop-up window, toggle the switch **Use DDNS Domain** to on if you have set up **Dynamic DNS** previously. 

5. Click **Download**, then save the file. 

6. At the top of the **OpenVPN Server** page, click **Start**.

    ![click start](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/openvpn-server-click-start.png){class="glboxshadow"}

??? "(Optional) To access the local network of the VPN server, enable these settings:"
    
    **For firmware v4.7 and earlier**:

    1. In the left sidebar, click **VPN** -> **VPN Dashboard**. 

    2. Click the Options icon.

    3. Toggle the switch to on for **Remote Access LAN**.

    4. Click **Apply**.

        ![remote access lan](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/toggle-enable-remote-access-lan.png){class="glboxshadow"}

    **For firmware v4.8 and higher**:

    1. In the left sidebar, click **VPN** -> **OpenVPN Server**.

    2. Click **Options** in the upper right.

    3. Toggle the switch to on for **Allow Remote Access to the LAN Subnet**.

    4. Click **Apply**.

        ![remote access lan](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/enable-remote-access-lan-4.9.png){class="glboxshadow"}

## 4. Connect to OpenVPN server {#4-connect-to-openvpn-server}

To connect to the OpenVPN server, you will need an OpenVPN client. You can set it up by using one of these methods below: 

??? "Method 1: A third-party OpenVPN client app (Use this method if you don't have an additional router that supports setting up an OpenVPN client)" 

    In this tutorial, we will use the **OpenVPN Connect** app, the official app developed by OpenVPN Inc., as an example. 

    1. On another device, connect to a different Wi-Fi network (or connect to cellular if you are using a mobile device).

    2. Send the configuration file you downloaded earlier (e.g., by email) to the device, then download the file to it. 

    3. Download **OpenVPN Connect** for your device's operating system:

        * [Windows](https://openvpn.net/client/)
        * [Mac](https://openvpn.net/client/)
        * [Android](https://play.google.com/store/apps/details?id=net.openvpn.openvpn&hl=en&gl=US&pli=1)
        * [iOS](https://apps.apple.com/us/app/openvpn-connect-openvpn-app/id590379981)
        * [Linux](https://openvpn.net/client/)

    4. In the app, read the terms and conditions, then select **Agree**. 

    5. Select **Upload File**.

        ![upload file](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-upload-file.png){class="glboxshadow"}

    6. Select **Browse**, then select the configuration file you downloaded previously. 

    7. Click **OK**.

        ![tap ok](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-ok.png){class="glboxshadow"} 

    8. Select **Connect** -> **OK** -> **Allow**. 

        You will see the word "Connected" at the top of the VPN profile.

        ![connected status](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/connected-status.png){class="glboxshadow"} 

??? "Method 2: A router that supports setting up an OpenVPN client"

    You can use any router that supports OpenVPN client manual configuration. In this tutorial, we will use GL.iNet's travel router [Beryl AX (GL-MT3000)](../user_guide/gl-mt3000/index.md){target="_blank"} as an example. 

    1. Connect Beryl AX to a network other than your OpenVPN server's network (e.g., a phone's hotspot or a different Wi-Fi network), and connect another device (e.g., a computer or mobile device) to Beryl AX via Wi-Fi or Ethernet.

        In this example, we use a laptop connected to Beryl AX.

    2. On the laptop, open a web browser and enter Beryl AX's IP address (e.g., 192.168.8.1) in the address bar. Then log in with your admin password.

    3. In the Beryl AX web Admin Panel, go to **VPN** -> **VPN Client Profile** and select the **OpenVPN** tab in the upper right corner. On firmware v4.8 and earlier, go to **VPN** -> **OpenVPN Client**. Then click **Add Manually**. 

        ![click add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload1.png){class="glboxshadow"} 

    4. Create a name for this group and upload the configuration file.

        ![select a file](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload2.png){class="glboxshadow"} 

        Once the file is uploaded successfully, click **Apply**.

        ![apply](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload3.png){class="glboxshadow"}

    5. Click the three-dot icon and select **Start** to establish a connection.

        ![start client](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_start.png){class="glboxshadow"}

        Wait for about 1 minute. If the status indicator turns green, it means the VPN connection is successful.
 
        ![ovpnclient connected](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_connected.png){class="glboxshadow"}

## 5. Verify VPN connection {#5-verify-vpn-connection}

Open a web browser and search for your IP address and location. If they match the VPN server's IP (instead of your Internet service provider's IP) and location, the VPN connection is successful.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
