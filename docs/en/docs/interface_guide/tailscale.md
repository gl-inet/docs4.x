# Tailscale {#tailscale}

Tailscale is a VPN service that makes the devices and applications you own accessible anywhere in the world, securely and effortlessly. For more information about Tailscale, see [Tailscale's official website](https://tailscale.com/){target="_blank"}.

The Tailscale feature on GL.iNet routers, available since firmware v4.2, allows the router to join a Tailscale virtual network. Once connected, you can access the router remotely, including its WAN and LAN resources.

**Note**: 

1. Since Tailscale is based on WireGuard, it is not recommended to use Tailscale simultaneously with any of the following features or services, as this may cause routing conflicts: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp, GoodPAS.

2. This feature is currently in beta, and may have some bugs.

3. Some models, although running firmware v4.2 or higher, do not support Tailscale due to insufficient memory.

## Supported Models {#supported-models}

??? "Supported Models"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Unsupported Models"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Set up Tailscale network {#set-up-tailscale-network}

The following is an example of the GL-MT3000.

1. Bind your devices.

    Please register a Tailscale account first, then bind one or two devices (e.g., smartphone, laptop) to your Tailscale account for testing purposes. 

    After binding, you will be able to see your devices and their status in the Tailscale Admin console.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Enable Tailscale on GL.iNet router.

    Log in to your router's web Admin Panel, and navigate to **APPLICATIONS** -> **Tailscale**.

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Toggle to enable Tailscale, then click **Apply**.

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. After a short while, the interface will show a **Device Bind Link**. Click the Device Bind Link.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    It will show a Tailscale link in the pop-up window. Click the link to redirect to the Tailscale website and log in.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    Once logged in, you will be asked to confirm the device you want to connect to. Click **Connect**.

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    When the connection is successful, you will be automatically redirected to the Tailscale Admin console. You can see that the IP address of the GL-MT3000 is `100.91.130.16`. Now you can use this IP to access the router.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Test connectivity.

    On devices connected to the same Tailscale network, you can test the connectivity in the following three ways.

    * Use the ping command

        ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * SSH into the router

        ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Access web Admin Panel

        ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Enable Tailscale via SSH {#enable-tailscale-via-ssh}

Use this procedure when the router's web Admin Panel is inaccessible but you already have SSH access to the router—for example, through a Raspberry Pi on the home network when you are away, or through another secure remote access method. This procedure does not require GoodCloud or create an SSH access path. Do not expose SSH directly to the WAN or open additional firewall ports.

This procedure was tested on a GL-MT6000 (Flint 2) running stock GL.iNet firmware. Behavior may vary on other firmware versions.

**Prerequisites:**

- A supported GL.iNet router with Tailscale installed.
- An active internet connection.
- Existing SSH access to the router with root privileges. See [SSH Log in to the Router](../tutorials/ssh_log_in_to_the_router.md) for SSH instructions.
- A Tailscale account.

1. Connect to the router via SSH.

2. Check the current Tailscale configuration:

    ```sh
    uci show tailscale
    ```

    The configuration may contain a `tailscale.settings` section without an `enabled` option. The GL.iNet Tailscale init script treats a missing `enabled` option as disabled. If the `tailscale.settings` section is missing, verify the firmware and Tailscale support for your router before proceeding.

3. Enable Tailscale and register the service for startup:

    ```sh
    uci set tailscale.settings.enabled='1'
    uci commit tailscale
    /etc/init.d/tailscale enable
    /etc/init.d/tailscale restart
    sleep 3
    tailscale up
    ```

    The UCI commands save GL.iNet's Tailscale setting. `/etc/init.d/tailscale enable` registers the OpenWrt service to start at boot; this autostart registration is separate from the UCI setting.

4. If authentication is required, open the URL shown in the terminal in a web browser and sign in to your Tailscale account.

5. Verify the connection:

    ```sh
    tailscale status
    tailscale ip -4
    ```

    Confirm that the router appears as a connected device in `tailscale status` and that `tailscale ip -4` returns its Tailscale IPv4 address. To check whether service autostart is registered, run:

    ```sh
    /etc/init.d/tailscale enabled && echo "Enabled" || echo "Disabled"
    ```

!!! note
    If `tailscale up` returns `failed to connect to local tailscaled; it doesn't appear to be running`, the local daemon may not have started. On the tested firmware, `/etc/init.d/tailscale` reads the `enabled` option with a default of `0` and starts the daemon only when it is `1`:

    ```sh
    config_get enabled "settings" enabled 0
    if [ "$enabled" -eq "1" ];then
    ```

    When Tailscale is disabled or the option is absent, `/etc/init.d/tailscale start` may return without launching `tailscaled`.

### Advertise the Router as an Exit Node {#advertise-the-router-as-an-exit-node}

To advertise the router as an exit node from the command line, run:

```sh
tailscale set --advertise-exit-node
```

Approve the exit node in the Tailscale Admin Console unless automatic approval is configured. See [Run Exit Node](#run-exit-node) for the existing setup instructions.

The warning `Some peers are advertising routes but --accept-routes is false` does not prevent the router from advertising itself as an exit node. Accepting subnet routes advertised by other devices is a separate setting; do not enable `--accept-routes` just to suppress this warning.

### Disable Tailscale {#disable-tailscale}

To disable Tailscale and stop the current service, run:

```sh
uci set tailscale.settings.enabled='0'
uci commit tailscale
/etc/init.d/tailscale stop
```

These commands set the GL.iNet Tailscale option to `0` and stop the current daemon. They leave OpenWrt's autostart registration unchanged.

!!! warning
    Disabling Tailscale disconnects users who are currently accessing the router through Tailscale.

## Advertise WAN Subnets {#advertise-wan-subnets}

**Note**: In firmware v4.8 and earlier, this feature is named **Allow Remote Access WAN**.

If this option is enabled, resources on the device's WAN side can be accessed through the Tailscale virtual network. Routes take effect only after approval in the Tailscale Admin Console.

For example, as shown in the topology below, when enabled, you can access the `GL-BE9300` using its IP address (`192.168.8.1`) from holly's laptop `gl-inet-07`. This is because the `GL-BE9300` is the upstream device of the `GL-MT3000`, and the latter is connected to the same Tailscale network as `gl-inet-07`.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Here are the steps to set up Advertise WAN Subnets.

1. Log in to your router's web Admin Panel, and navigate to **APPLICATIONS** -> **Tailscale**. 

    Enable **Advertise WAN Subnets**, and click **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Go to Tailscale Admin console, and it will display an alert that GL-MT3000 has subnets. 

    Click the three-dot icon on the right of GL-MT3000 and select **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    In the pop-up window, select the router's WAN subnet (`192.168.8.0/24` in this example), then click **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    Then, the **Subnets** label under **GL-MT3000** will turn blue.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Now you can access the GL-BE9300 via its IP address (`192.168.8.1`) on other devices. In fact, you can access all devices within the `192.168.8.0/24` subnet.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Advertise LAN Subnets {#advertise-lan-subnets}

**Note**: In firmware v4.8 and earlier, this feature is named **Allow Remote Access LAN**.

If this option is enabled, resources on the device's LAN side can be accessed through the Tailscale virtual network. Routes take effect only after approval in the Tailscale Admin Console.

For example, as shown in the topology below, when this option is enabled, you can access `GL-MT3000` via its IP address (`192.168.8.165`) from holly's laptop `gl-inet-07`. This is because `GL-BE9300` and `gl-inet-07` are connected to the same Tailscale network.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Here are the steps to set up Advertise LAN Subnets.

1. Log in to your router's web Admin Panel, and navigate to **APPLICATIONS** -> **Tailscale**. 

    Enable **Advertise LAN Subnets**, and click **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Go to Tailscale Admin console, and it will display an alert that GL-BE9300 has subnets. 

    Click the three-dot icon on the right of GL-BE9300 and select **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    In the pop-up window, select the router's LAN subnet (`192.168.8.0/24` in this example), then click **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    Then, the **Subnets** label under **GL-BE9300** will turn blue.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. After the subnet route is approved, you can access devices in the `192.168.8.0/24` subnet from another device on the same Tailscale network, provided that the target device allows the requested service.

    For example, you can connect to the GL-MT3000 via SSH at `192.168.8.165`, as shown below.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Custom Exit Nodes {#custom-exit-nodes}

By default, Tailscale acts as an overlay network: it only routes traffic between devices running Tailscale, and does not process your public Internet traffic — such as when browsing websites like Google.

However, there might be times when you want Tailscale to route your public Internet traffic. For example, when you are away from home or traveling abroad, if you need to access online services (such as banking) that are only available in your home country, you can set your home laptop (`gl-inet-07`) with a public IP as an Exit node, and configure other devices on the same Tailnet — such as the `GL-BE9300` and `GL-MT3000` shown in the image below — to send their traffic through it. This enables all your public Internet traffic to be forwarded via the Exit Node.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

When all traffic is routed through an Exit Node, you are effectively using the default routes (0.0.0.0/0, ::/0), which works similarly to a regular VPN connection.

In summary, an Exit node routes outbound Internet traffic from your Tailnet devices, effectively acting as a VPN server. When connected to an Exit node, all your non-Tailscale Internet traffic appears to originate from its location, helping you access geo-restricted content and enhance your online privacy. The device handling this traffic forwarding is referred to as an "exit node".

**Note**: If the router's DNS server uses a private IP address accessible only within the local network, you may lose Internet connectivity when running an exit node. To resolve this, log in to the router, go to **NETWORK** -> **DNS**, and manually set a public DNS server such as 8.8.8.8.

---

In the following example, a GL.iNet router **GL-MT3000** and a home laptop **gl-inet-07** are on the same Tailnet. 

Here are the steps to set gl-inet-07 as an Exit Node. For an alternative custom Exit Nodes setup method, please refer to [IP Masquerading](#ip-masquerading).

1. Enable and approve the router's LAN subnet routes.

    In the GL-MT3000 web Admin Panel, go to **APPLICATIONS** -> **Tailscale**, enable **Advertise LAN Subnets**, and click **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Open the Tailscale admin console, click the three-dot icon next to GL-MT3000, and select **Edit route settings**. 

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    In the pop-up window, approve the router's LAN subnet routes and click **Save**.

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. On the device you want to use as an exit node, such as gl-inet-07 in this example, select **Run exit node**. Here's an example on Windows OS.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    Then click **Yes**.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. In the Tailscale Admin console, click the three-dot icon on the right of gl-inet-07 and select **Edit exit node**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    In the pop-up window, select **Allow exit node routing for gl-inet-07** and click **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Log in to the GL-MT3000's web Admin Panel, go to **APPLICATIONS** -> **Tailscale** and enable **Custom Exit Node**. 

    Click the refresh button, and select the IP address of the gl-inet-07 from the drop-down menu, then click **Apply**.

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    Devices connected to the router will then route their traffic through the Exit Node to access the Internet, and all your Internet traffic will appear to originate from the Exit Node's location.

5. **Troubleshooting**: After enabling Custom Exit Node, if devices connected to the GL.iNet router cannot access the internet, check whether the router's LAN subnet routes are enabled in the Tailscale Admin console. 

    A corresponding prompt may appear in the router's web Admin Panel as shown below.

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    To resolve this, enable the router's subnet routes in the Tailscale Admin console as outlined in **Step 1** above.

## Run Exit Node {#run-exit-node}

**Note**: This feature was introduced in firmware v4.9.

Running an exit node on your router allows other devices within your tailnet to route all outbound internet traffic via this router's public IP.

In the topology shown below, a laptop is situated in Boston, while the GL-MT3000 router is deployed in Hong Kong. Both have been added into the same Tailscale tailnet. If you set the GL-MT3000 as an exit node, all outbound traffic from the laptop will exit through this Hong Kong router to access the internet, and the laptop's external public IP will resolve to a Hong Kong IP address instead of a Boston IP address. 

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Tip**: We recommend disabling key expiry for the exit node to prevent connectivity interruptions when the node authentication key expires.*

Here are the steps to set the GL-MT3000 as an Exit Node.

1. Enroll both the GL-MT3000 and travel laptop to the same Tailscale tailnet.

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. In the GL-MT3000 web Admin Panel, enable **Run Exit Node** and click **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. Go to the Tailscale Admin Console, and you will see a tag "Exit Node" under the GL-MT3000.

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Click the three-dot icon on the right of GL-MT3000 and select **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. In the pop-up window, select **Allow exit node routing for gl-mt3000** and click **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    Once the changes are applied, the Exit Node label under the GL-MT3000 will turn blue.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Disable key expiry. 

    As a security feature, users need to periodically reauthenticate on each of their devices. To avoid connectivity interruptions when the exit node authentication key expires, we recommend disabling key expiry for your exit node. Click [here](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"} for more details about key expiry.

    Click the three-dot icon on the right of GL-MT3000 and select **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    Once applied, a tag "Expiry disabled" will appear under the GL-MT3000.

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Select GL-MT3000 as the exit node for your travel laptop.

    Run Tailscale on your travel laptop. The Tailscale icon will appear in the system tray at the bottom right corner.
        
    Right-click the icon, click **Exit nodes** and select **gl-mt3000**.

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    Now, all outbound traffic from this travel laptop will exit through GL-MT3000 to access the internet.

8. Test connectivity.

    1. On your travel laptop, open a web browser and visit [ipcheck.ing](https://ipcheck.ing/){target="_blank"} or any other IP lookup website. The page will display the public IP address belonging to your Tailscale exit node, confirming the laptop is accessing the internet via the exit node (the GL-MT3000 located in Hong Kong, in this example).

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Press `Win+R`, type `cmd` to launch Command Prompt, then run `tracert google.com` to trace the outbound traffic routes. The command output lists all routing hops for your internet traffic.  If configured correctly, the first hop should display `100.79.239.16` (the MT3000 Tailscale IP address), as shown below, indicating that your outbound Internet traffic is being routed through this router.

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Disconnect the exit node for a comparative test.

        Right-click the Tailscale icon in the system tray at the bottom-right corner, click **Exit nodes** then select **None** to stop using the exit node.

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Open a new browser tab and visit [ipcheck.ing](https://ipcheck.ing/){target="_blank"} or any IP lookup service. It will now show your laptop's native public IP address, proving the device is using your local internet connection instead (Boston, in this example).

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

For more information, you can refer to [Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}.

## IP Masquerading {#ip-masquerading}

**Note**: This feature was introduced in firmware v4.9.

IP Masquerading is a network address masquerading mechanism. When you enable this option on the router, the source IP addresses of packets from LAN clients are automatically rewritten to the router's Tailscale interface IP address. This means other nodes within the Tailscale network will recognize all traffic forwarded by the subnet router as originating from the router itself, rather than the original LAN client.

IP Masquerading is recommended in the following scenarios:

- When setting up a custom exit node, if you prefer not to configure subnet routes in the Tailscale Admin console and want the router to forward all client traffic in a simpler way.

- When your LAN devices cannot install Tailscale but need to access Tailscale networks through the router.

In the example below, the GL.iNet routers GL‑BE9300 and GL-MT3000 are on the same Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Follow the steps below to configure a **custom exit node** on the GL‑BE9300.

1. Log in to the GL-BE9300's web Admin Panel, go to **APPLICATIONS** -> **Tailscale**, enable **IP Masquerading**, then click **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    When IP Masquerading is enabled, subnet routes do not need to be configured in the Tailscale Admin console. LAN clients connected to the router can access the Tailscale network directly via the router's Tailscale virtual IP. 
    
    In this example, the GL-BE9300 (100.90.133.4) and GL-MT3000 (100.79.239.16) have Tailscale virtual IP addresses. If a PC is connected to the GL‑BE9300, it can directly access GL‑MT3000's web Admin Panel using GL‑BE9300's Tailscale interface IP as the source address.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Select the device you want to use as an exit node, such as the GL-MT3000 in this example, enable **Run exit node**.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    Then click **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. In the Tailscale Admin console, set up the GL-MT3000 as an Exit node.

    Click the three-dot icon on the right of GL-MT3000 and select **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    In the pop-up window, select **Allow exit node routing for gl-mt3000** and click **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    Once the changes are applied, the Exit Node label under the GL-MT3000 will turn blue.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. To avoid connectivity interruptions when the exit-node authentication key expires, you can enable **Disable Key Expiry**.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    Once applied, a tag "Expiry disabled" will appear under the GL-MT3000.

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Return to the GL-BE9300's web Admin Panel, go to **APPLICATIONS** -> **Tailscale** and enable **Custom Exit Nodes**. Click the refresh button, and select the IP address of the GL-MT3000 from the drop-down menu, then click **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

After configuring, devices connected to the router GL-BE9300 will route their traffic through the exit node GL-MT3000 to access the Internet, and all your Internet traffic will appear to originate from the exit node's location.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
