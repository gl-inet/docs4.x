# GoodPAS {#goodpas}

**Note**: The content on this page applies to firmware **v4.11.1** and later. If your device is running a different firmware version, use the selector below to switch to the corresponding guide.

<div class="gl-link-select" data-label="Firmware version" data-placeholder="Firmware v4.11.1 and later" markdown="1">

- [Firmware v4.11 and earlier](goodpas.md)

</div>

---

On the left side of the web Admin Panel, go to the **CLOUD SERVICES** -> **GoodPAS**.

GoodPAS is an advanced private remote access solution from GL.iNet that combines hardware and software. On GL.iNet routers, GoodPAS uses the AmneziaWG protocol with built-in traffic obfuscation to provide stable, secure connections for remote access anytime, anywhere.

GoodPAS establishes secure connections between a Main Node and one or more Client Nodes for seamless remote access. The Main Node provides access to its local network and serves as the Internet exit node for Client Nodes. Internet traffic from Client Nodes exits through the Main Node's network using its public IP.

Home routers and GoodPAS dongles can operate only as Main Nodes. Travel routers and devices running the GoodPAS App can operate only as Client Nodes. Both types of Client Nodes can connect to a Main Node (a home router or GoodPAS dongle).

You can pair Client Nodes with the Main Node using a temporary Access Code provided by the Main Node, with no account registration or login required. This makes it easy to access your home network while traveling or working remotely.

**Note**:

1. In firmware versions that supported GoodPAS before v4.11.1, routers could be configured as either Main Nodes or Client Nodes, regardless of router type.

2. If you want to connect a device running the GoodPAS App (Client Node) to a router (Main Node), the router must be running firmware v4.11.1 or later. Earlier versions do not support pairing with the GoodPAS App.

3. It is not recommended to use GoodPAS with any of the following features at the same time, as this may cause routing conflicts: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale, Tor.

4. When GoodPAS is enabled, the Network Mode cannot be used.

5. When enabled, GoodPAS has the highest routing priority and cannot be cascaded with VPN Client. 
    
    For example, if Router A and Router B establish a GoodPAS network with Router B as the exit node, traffic forwarded through GoodPAS will exit to the Internet via Router B's WAN public IP, even when VPN Client is enabled on Router B. This traffic will not be forwarded through Router B's VPN Client tunnel.

## Quick setup {#quick-setup}

In the following example, we'll use **Flint 2 (GL-MT6000)** and **Beryl AX (GL-MT3000)** to set up a GoodPAS network.

Flint 2 will act as the home router (Main Node), while Beryl AX will act as the travel router (Client Node) that routes network traffic back to Flint 2 for Internet access.

![topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Configure Flint 2 for Internet.

    Log in to Flint 2's web Admin Panel and navigate to the **INTERNET** page. Connect it to the Internet using one of the supported internet connection methods: Ethernet, Repeater, Tethering, and Cellular.

    As shown below, the Flint 2 is connected to the ISP modem (Hong Kong Broadband Network Ltd) via an Ethernet cable.

    ![home internet](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Generate an Access Code.

    On the Flint 2's web Admin Panel, navigate to **CLOUD SERVICES** -> **GoodPAS**. Click **Get started**.

    ![main node](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    Under **Client Invitations**, click **Generate Access Code**. 

    ![generate access code 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    An access code will be generated. You can use this code to connect a GL.iNet travel router or a device running the GoodPAS App to this Main Node. 
    
    If you are using the GoodPAS App on a mobile device, you can also scan the QR code to connect.
    
    **Note**: The Access Code is valid for **30** minutes. Once it expires, you need to generate a new one. Up to 5 pending Access Codes can exist at a time. If the limit is reached, delete an unused code before generating a new one.

    ![generate access code 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Configure Beryl AX for Internet.

    Log in to Beryl AX's web Admin Panel and navigate to the **INTERNET** page. Connect it to the Internet using one of the supported internet connection methods: Ethernet, Repeater, Tethering, and Cellular.

    As shown below, the Beryl AX is connected to the personal hotspot of an iPhone 17 (located in Shenzhen, using the China Unicom Guangdong Province network).

    ![travel network](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Enter the Access Code.

    On the Beryl AX's web Admin Panel, navigate to **CLOUD SERVICES** -> **GoodPAS**. Click **Get started**.

    ![client node](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Enter the Access Code obtained in Step 2.

    ![enter access code](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Wait for the verification to complete.

    ![verifying](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX will then connect to the Flint 2 successfully. Now you can browse the Internet securely through your home network. 

5. Check and manage the GoodPAS connection.

    On the travel router, you can view the connection status, run a link speed test, sync wireless settings, and enable Visible on LAN.

    ![connected success 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    To rename a Main Node, click **Edit**, enter a custom name, and click **Apply**.

    ![edit main node name](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/edit-main-node-name.png){class="glboxshadow" width=500}

    On the home router, you can also view connected devices and their connection durations, disconnect devices, and manage expired Access Codes, as shown below.
    
    ![connected success 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

    To rename a Client, click its pencil icon, enter a custom name, and click **Apply**.

    ![edit client node name](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/edit-client-node-name.png){class="glboxshadow" width=500}

## Test Connectivity {#test-connectivity}

1. Connect a laptop or smartphone to the Wi-Fi of the Beryl AX.

2. Open a browser and visit [ipcheck.ing](https://ipcheck.ing/){target="_blank"} or any other IP address lookup website.

    It will show the public IP address used by Flint 2, indicating that Beryl AX is accessing the Internet through your Flint 2.

    ![ipcheck hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Disconnect the GoodPAS connection on Beryl AX, then refresh the webpage to resubmit the IP query request. 

    It will show the public IP address used by Beryl AX, indicating that Beryl AX is accessing the Internet through its local network.

    ![ipcheck sz](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Link Speed Test {#link-speed-test}

You can use **Link Speed Test** to measure the connection speed between the Main Node and the Client Node over the GoodPAS link.

**Note**: This test measures the throughput of the GoodPAS link, not your actual Internet speed.

![link speed test 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Click **Run Speedtest** and wait for the results, as shown below.

![link speed test 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency**: The connection delay, measured in milliseconds (ms).

- **Link Speed**: The connection speed, measured in megabits per second (Mbps).

- **Last Time**: The date and time of the most recent test.

## Sync Wireless Settings {#sync-wireless-settings}

**Sync Wireless Settings** lets your travel router (Client Node) get Wi-Fi names (SSIDs) and passwords from your home router (Main Node). Devices that have saved those credentials can connect without you entering a new Wi-Fi name or password.

**Note**: This feature is only available on routers configured as Client Nodes.

In this section, click **Get Now** to retrieve the available Wi-Fi networks from the home network.

![sync wireless settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Select one or more networks to sync. For example, select only the home router's 5 GHz network to apply its Wi-Fi name and password to the travel router's 5 GHz network. Click **Sync**.

![sync wireless settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

Then you will see the synced Wi-Fi network in this section, as shown below.

![sync wireless settings 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

You can also go to the **WIRELESS** page on the travel router to check the updated Wi-Fi settings. Unselected networks retain their existing settings.

![sync wireless settings 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. Syncing changes the selected Wi-Fi networks on the travel router, not the home router's settings. Devices connected to an affected network may disconnect and need to reconnect using the synced credentials. 

    2. Disconnecting from GoodPAS or resetting GoodPAS on the travel router does not automatically restore the previous Wi-Fi settings. To restore them, go to the **WIRELESS** page and change them manually.

## Access Mode {#access-mode}

On the travel router, expand **Access Mode** to enable or disable **Visible on LAN** as needed.

![visible on lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Enabled**: Your devices can communicate directly with local devices, while all Internet traffic still goes through the secure tunnel. However, access to the local network of the Main Node (home router or GoodPAS dongle) may be unavailable.

- **Disabled**: Your devices are hidden from other devices on the local network where the Client Node is located. Local services such as CarPlay, screen sharing, and smart home connectivity may not work. You can access the local network of the Main Node (home router or GoodPAS dongle), and all Internet traffic goes through the secure tunnel.

## FAQ {#faq}

1. **Q: What is the format of the dynamic access code, and how long is it valid?**

    A: It is an 8-character code consisting of uppercase letters only, valid for **30** minutes.

2. **Q: Can I share the same Access Code with multiple devices?**

    A: No. Each Access Code can be used to connect only one device. If you need to connect another device, generate a new Access Code.

3. **Q: What happens to the travel router if I terminate the GoodPAS connection on the Main Node (home router or  GoodPAS dongle)?**

    A: The travel router will disconnect from GoodPAS and resume accessing the Internet through its local network. To reconnect to GoodPAS, generate a new Access Code on the Main Node and enter it on the travel router.

4. **Q: In what scenarios will the travel router enter a pending state?**
    
    A: The travel router will enter a pending state if the Main Node (home router or GoodPAS dongle) loses Internet access.

5. **Q: What does the Reset button in the top right corner of the travel router's GoodPAS page do?**

    A: It will erase all current GoodPAS configurations on the travel router and disconnect the secure link. The travel router will return to the **GoodPAS** page. Note that this action cannot be undone.

    ![client node reset](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Q: What happens to the travel router if I reset GoodPAS on the home router?**

    A: When GoodPAS is reset on the home router, connected clients will be removed and will access the Internet via their local networks. The home router will return to the **GoodPAS** page.

    ![main node reset](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Q: Why can't devices running the GoodPAS App connect to my home router?**

    A: Make sure the home router is running firmware v4.11.1 or later and that the Access Code is unused and has not expired. If the code has already been used or has expired, generate a new one.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
