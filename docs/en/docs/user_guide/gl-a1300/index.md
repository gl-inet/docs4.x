# Slate Plus (GL-A1300) User Guide {#slate-plus-gl-a1300-user-guide}

## Product overview {#product-overview}

Slate Plus (GL-A1300) is a pocket-sized travel router with a powerful CPU optimized for network stability and processing VPN encryption efficiently. It includes our latest security features and runs on the latest OpenWrt operating system. It is designed for frequent travelers who have a heavy demand on using VPN networks.

![GL-A1300 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/hardware_info/gl-a1300_interface.jpg){class="glboxshadow"}

## Package contents {#package-contents}

Please note that the adapter within the package depends on your shipping country.

The package includes:

- 1 x User manual
- 1 x Slate Plus (GL-A1300)
- 1 x Ethernet Cable
- 1 x Thank you card
- 1 x Power adapter
- 1 x Converter (Based on your shipping country)

![gl-a1300 unboxing](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/first_time_setup/gl-a1300_unboxing.png){class="glboxshadow"}

## How to set up Slate Plus {#how-to-set-up-slate-plus}

Watch this setup video or follow the steps below. 

<iframe width="560" height="315" src="https://www.youtube.com/embed/zhY7AqmKJAc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

See [First time setup](../../faq/first_time_setup.md) for details.

### 1. Power on {#1-power-on}

Put the two-piece power adapter together. Connect it to your router and plug it into an outlet. It will start up automatically.

### 2. Connect device {#2-connect-device}

Connect a device (e.g., computer, laptop or smartphone) to the router using Wi-Fi or Ethernet.

- Ethernet

    Connect your device to the router's LAN port using an Ethernet cable. 

- Wi-Fi

    On your device, go to Settings -> WLAN, locate your router's Wi-Fi network name in the available networks list and enter the password. You can find the default network name and password printed on the router's bottom label.

### 3. Log in to web Admin Panel {#3-log-in-to-web-admin-panel}

Open a web browser, enter `192.168.8.1` in the address bar and log in. Choose your language and set your admin password, then click **Apply**. 

When confirming the Wi‑Fi details, please note that if you change the Wi‑Fi information, you will need to reconnect your device to the router's Wi‑Fi using the updated credentials.

### 4. Internet setup {#4-internet-setup}

**Note:** The following instructions apply to users configuring the router via the GL.iNet Web Admin Panel. If you prefer using the GL.iNet app, [download the app](https://www.gl-inet.com/app/){target="_blank"} and follow the on-screen instructions.

Configure your Slate Plus using one of the supported internet connection methods: Ethernet, Repeater, Tethering, and Cellular. If you want to use the [Multi-WAN](../../interface_guide/multi-wan.md) feature, please set up more than one internet connection.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_ethernet.png){class="glboxshadow"}

    Connect an ethernet cable between your router's WAN port and an upstream device such as a modem. 
    
    Once successfully connected to the internet, a green dot will appear in the Ethernet section on the INTERNET page. See [Connect to the Internet via an Ethernet cable](../../interface_guide/internet_ethernet.md) for details.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_repeater.png){class="glboxshadow"}

    1. On the INTERNET page of the web Admin Panel, locate the Repeater section and click **Connect**.
    2. Select a Wi-Fi network from the available networks. 
    3. Enter the password, then click **Apply**.
    
    Once successfully connected to the internet, a green dot will appear in the Repeater section on the INTERNET page. See [Connect to the Internet via an existing Wi-Fi network](../../interface_guide/internet_repeater.md) for details.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_tethering.png){class="glboxshadow"}

    1. Connect your mobile device (e.g., smartphone or USB dongle) to the router's USB port using a USB cable. 
    2. On your mobile device, go to Settings and enable USB Tethering. 
    3. On the INTERNET page of the web Admin Panel, click **Connect** in the Tethering section. 
    
    Once successfully connected to the internet, a green dot will appear in the Tethering section on the INTERNET page. See [Connect to the Internet via USB tethering](../../interface_guide/internet_tethering.md) for details.

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-a1300/internet/a1300_cellular.png){class="glboxshadow"}

    Plug a cellular USB modem into the router's USB port. This is useful for sharing internet from a USB modem to all connected devices.

    Once successfully connected to the internet, a green dot will appear in the Cellular section on the INTERNET page. See [Connect to the Internet via cellular](../../interface_guide/internet_cellular.md) for details.

---

The following sections describe each menu in the left navigation bar of the Slate Plus web Admin Panel.

## Internet {#internet}

On the left side of the web Admin Panel, go to **INTERNET**.

This page displays your router's internet connection status, Wi-Fi status, and the number of connected devices. It also allows you to configure up to four internet access methods: Ethernet, Repeater, Tethering, and Cellular, depending on your router model. See [Internet](../../interface_guide/internet.md) for details.

## Wireless {#wireless}

On the left side of the web Admin Panel, go to **WIRELESS**.

The Wireless page allows you to configure settings for the 5 GHz and 2.4 GHz Wi-Fi networks, including enabling Wi-Fi, setting TX power, specifying the Wi-Fi name (SSID), selecting Wi-Fi security mode and password, configuring SSID visibility, choosing the Wi-Fi mode, bandwidth, and channel. See [Wireless](../../interface_guide/wireless_v4.8.md) for details.

## Clients {#clients}

On the left side of the web Admin Panel, go to **CLIENTS**.

The Clients page displays information about connected devices. For each client, it shows the name, IP and MAC addresses, download and upload speeds, total traffic, and provides the ability to block the client or perform other actions. See [Clients](../../interface_guide/clients.md) for details.

## VPN {#vpn}

On the left side of the web Admin Panel, go to **VPN**.

A VPN (virtual private network) creates a secure, encrypted tunnel between your device and the VPN server. It provides an additional layer of privacy and security for the VPN client, and allows you to access a remote network on the VPN server side.

OpenVPN is an open-source VPN protocol that uses virtual private network techniques to establish secure site-to-site or point-to-point connections. 

WireGuard® is a simple yet fast and modern VPN that utilizes state-of-the-art cryptography. It aims to be faster, simpler, leaner, and more useful than IPSec, while avoiding the massive headache.

Click the following tabs to learn VPN features on GL.iNet routers.

=== "VPN Dashboard"

    The VPN Dashboard displays VPN connection details, such as routing rules, connected server, traffic statistics, client virtual IP, and connection log, and allows users to configure advanced settings such as the VPN Kill Switch, IP Masquerading, and MTU. See [VPN Dashboard](../../interface_guide/vpn_dashboard.md) for details.

=== "OpenVPN Client"

    The OpenVPN Client page allows you to log in to an integrated VPN service NordVPN and download their profiles easily for VPN connection. You can also manually upload your configuration files if you subscribed to other VPN services. See [OpenVPN Client](../../interface_guide/openvpn_client.md) for details.

=== "OpenVPN Server"

    The OpenVPN Server page lets you set your router as an OpenVPN server. If you want to change some parameters, such as tunnel IP, transmission protocol, listen port, authentication method, etc., you can also directly set them on the page before exporting the configuration file for your client to connect to. See [OpenVPN Server](../../interface_guide/openvpn_server.md) for details.

=== "WireGuard Client"

    The WireGuard Client page allows you to log in to some integrated VPN services and download their profiles easily for VPN connection. You can also manually upload your configuration files if you subscribed to other VPN services. See [WireGuard Client](../../interface_guide/wireguard_client.md) for details.

=== "WireGuard Server"

    The WireGuard Server page lets you set your router as a WireGuard server. If you want to change some parameters, such as Tunnel IP, Listen Port, PrivateKey&PublicKey, etc., you can also directly set them on the page before exporting the configuration file for your client to connect to. See [WireGuard Server](../../interface_guide/wireguard_server.md) for details.

=== "Tor"

    Tor, short for The Onion Router, is a privacy-focused network that enables anonymous communication over the internet. It routes internet traffic through a series of volunteer-operated servers (nodes) to obscure the user's location and usage, making it difficult to trace online activities. See [How to set up Tor](../../interface_guide/tor.md) for details.

## Applications {#applications}

On the left side of the web Admin Panel, go to **APPLICATIONS**.

=== "Plug-ins"

    A plugin is a software component that adds specific features or functionalities to an existing computer program, allowing for customization and enhancement of its capabilities. See [Plug-ins](../../interface_guide/plugins.md) for details.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatically detects and updates the IP address associated with a domain in real-time. It maps a domain name to your router's dynamic public IP address, so you can access your network remotely without a static IP address. See [Dynamic DNS](../../interface_guide/ddns.md) for details.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} cloud management service provides an easy and simple way to remotely access and manage GL.iNet routers. See [GoodCloud](../../interface_guide/cloud.md) for details.

=== "Network Storage"

    Network storage refers to a centralized data storage solution that allows multiple users and devices to access and share files over a network. See [Network Storage](../../interface_guide/network_storage.md) for details.

<br>

=== "AdGuard Home"

    AdGuard Home is a network-wide ad and tracker blocking solution that acts as a DNS server to filter unwanted content across all devices connected to a home network. See [AdGuard Home](../../interface_guide/adguardhome.md) for details.

=== "Parental Control"

    Parental Control is designed to help you manage and control your children's devices. It includes limiting their screen time and restricting their access to certain content. See [Parental Control](../../interface_guide/parental_control.md) for details.

=== "ZeroTier"

    ZeroTier is a software-defined networking solution that enables users to create secure, virtual networks over the internet, connecting devices as if they were on the same local network. See [ZeroTier](../../interface_guide/zerotier.md) for details.

=== "Tailscale"

    Tailscale is a VPN service that allows you to access your devices and applications anywhere. See [Tailscale](../../interface_guide/tailscale.md) for details.

## Network {#network}

On the left side of the web Admin Panel, go to **NETWORK**.

=== "Firewall" 

    The Firewall page provides essential security enhancements for your network. It includes features such as Port Forwarding, Open Ports, and DMZ. These tools allow you to manage and customize your network's traffic flow and enhance its security.

    * Port Forwarding: Redirect specific traffic from the internet to designated devices within your network, enabling access to services like gaming servers or web servers.
    * Open Ports: Monitor and control which ports on your router are open, helping to prevent unauthorized access and potential security threats.
    * DMZ (Demilitarized Zone): Expose one device to the Internet by forwarding all inbound traffic to it.

    See [Firewall](../../interface_guide/firewall.md) for details.

=== "Multi-WAN"

    Multi-WAN is a networking feature that allows you to set up your router with multiple internet connections (e.g., ethernet, repeater, and tethering) at the same time. If your current internet connection fails, the router will automatically switch to another internet connection. This ensures smooth and uninterrupted internet access. See [Multi-WAN](../../interface_guide/multi-wan.md) for details.

=== "LAN"

    LAN, or Local Area Network, is a network that connects computers and devices within a limited geographical area, such as a home or office. It enables high-speed data transfer and resource sharing, allowing devices to communicate with each other efficiently. See [LAN](../../interface_guide/lan.md) for details.

=== "Guest Network"

    It allows you to set a subnet within the IPv4 private address ranges 192.168.0.0/16, 172.16.0.0/12, or 10.0.0.0/8, specify the gateway and netmask IP addresses, and configure security settings like AP isolation for the guest network. See [Guest Network](../../interface_guide/guest_network.md) for details.

<br>

=== "DNS"

    The DNS page allows you to set custom DNS servers, enable DNS rebinding attack protection, override the DNS settings of all clients, and allow custom DNS to override VPN DNS. You can use DNS servers automatically obtained from upstream devices or manually specify custom DNS servers. See [DNS](../../interface_guide/dns.md) for details.

=== "Network Mode" 

    Network mode refers to the configuration settings that determine how a device connects to a network and communicates with other devices. See [Network Mode](../../interface_guide/network_mode.md) for details.

=== "IPv6"

    IPv6, or Internet Protocol version 6, is the most recent version of the Internet Protocol designed to replace IPv4. It provides a vastly larger address space, allowing for a virtually unlimited number of unique IP addresses, which is essential for accommodating the growing number of devices connected to the internet. See [IPV6](../../interface_guide/ipv6.md) for details.

=== "MAC Address"

    The MAC Address page allows you to view and manage the Media Access Control (MAC) addresses associated with your router. Key features available on this page include:

    * Factory Default: Display the default MAC addresses for the router’s Ethernet and Repeater modes, providing a reference for original hardware settings.
    * Clone: Clone the MAC address of a specific client device. This is particularly useful in scenarios where network access is restricted to certain devices.
    * Manual: Manually specify a custom MAC address for your router. Additionally, you can use the Random button to generate a random MAC address, providing flexibility and enhanced privacy.

    These features enable you to manage your router's MAC addresses effectively, ensuring compatibility and flexibility within various network environments. See [MAC Address](../../interface_guide/mac_address.md) for details.

<br>

=== "Drop-in Gateway"

    Drop-in gateway extends the functionality of your main router, including AdGuard Home, encrypted DNS, and VPN client. See [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) for details.

=== "IGMP Snooping"

    IGMP snooping is a network optimization technique used in Ethernet switches to manage and control multicast traffic. See [IGMP Snooping](../../interface_guide/igmp_snooping.md) for details.

=== "NAT Settings"

    The NAT Settings page allows you to enable or disable Full Cone NAT and SIP ALG (Application Layer Gateway) functionality. See [NAT Settings](../../interface_guide/nat_settings.md) for details.

## System {#system}

On the left side of the web Admin Panel, go to **SYSTEM**.

=== "Overview"

    The Overview page provides a comprehensive snapshot of your router's current status and performance metrics. On this page, you can view:

    * CPU Average Load: Monitor the average load on your router's CPU, helping to assess performance and identify potential bottlenecks.
    * Memory Usage: Check how much of your router's memory is in use, aiding in the management of resources.
    * LED Control: Toggle the router's LED lights on or off, allowing for customization of the device's visual indicators.
    * Flash Usage: View the utilization of the router's flash storage, ensuring there's sufficient space for firmware and configuration data.
    * Device Info: Access detailed information about your router's system, including uptime, hostname, model, architecture, OpenWrt version, kernel version, device ID, device MAC and device S/N.
    * External Storage: Check the status of any external storage devices connected to the router, such as USB drives or TF cards.
    
    These features provide essential insights and controls, helping you to effectively manage and monitor your router's operation. See [Overview](../../interface_guide/system_overview.md) for details.

=== "Upgrade"

    The Upgrade page is used to update your router's firmware to the latest version, ensuring enhanced performance, security, and new features. This page offers two options for upgrading:

    * Firmware Online Upgrade: Automatically check for the latest firmware version from the manufacturer's server. You can install the latest one if available online.
    * Firmware Local Upgrade: Manually upload a firmware file from your computer to update the router, providing control over the upgrade version and timing.

    These options allow you to keep your router up-to-date with the latest improvements and fixes. See [Upgrade](../../interface_guide/upgrade.md) for details.

=== "Scheduled Tasks"

    The Scheduled Tasks page allows you to automate various router functions based on a predefined schedule, enhancing convenience and efficiency. Key features on this page include:

    * LED Display Schedule: Set a schedule to automatically turn the router's LED lights on or off, reducing light pollution during specific times.
    * Schedule Reboot: Configure your router to reboot automatically at specified intervals, helping to maintain optimal performance and stability.
    * Wi-Fi Status Schedule: Set a schedule to control the 5GHz / 2.4GHz Wi-Fi band, allowing for better management of network availability and power consumption.
    
    These scheduling options provide you with greater control over your router's operations, ensuring it meets your specific needs and preferences. See [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) for details.

<br>

=== "Time Zone"

    The Time Zone page allows you to set the correct time zone for your router, ensuring that all scheduled tasks, logs, and system events are accurately timestamped according to your local time. This setting is crucial for maintaining precise records and for the proper execution of time-based configurations. See [Time Zone](../../interface_guide/time_zone.md) for details.

=== "Toggle Button Settings"

    The Toggle Button Settings page allows you to configure the physical toggle button on your router, enabling you to assign specific functions to the button for quick access and control. This feature provides convenient shortcuts for common tasks and settings, enhancing the user experience and simplifying router management. See [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) for details.

=== "Log"

    The Log page provides access to various logs that record the router's activities and events, aiding in troubleshooting and performance monitoring. This page includes:

    * System Log: Detailed logs of system-level events and activities.
    * Kernel Log: Logs related to the kernel's operations and events.
    * Crash Log: Records of system crashes and errors, useful for diagnosing critical issues.
    * Cloud Log: Logs of interactions and activities related to GoodCloud services integrated with the router.
    * Nginx Log: Logs from the Nginx web server, if used by the router, detailing web traffic and server operations.
    
    Additionally, the page features an Export Log button, allowing you to export all collected logs for technical support analysis. This function is invaluable for diagnosing complex issues and obtaining professional assistance. See [Log](../../interface_guide/log.md) for details.

<br>

=== "Security"

    **Note**: This feature is available since v4.5.

    The Security page allows you to configure various security settings to protect your network and router from unauthorized access. This page includes options for:

    * Admin Password: Set or change the password for the router's administrative interface to ensure only authorized users can modify settings.
    * Local Access Control: Manage and restrict access to the router's interface from devices connected to your local network.
    * Remote Access Control: Configure and restrict access to the router's interface from remote locations over the internet, enhancing security against external threats.

    These settings help you maintain a secure network environment, safeguarding both your router and connected devices. See [Security](../../interface_guide/security.md) for details.

=== "Reset Firmware"

    The Reset Firmware page allows you to reset your router's current firmware version to its default settings, erasing all custom configurations. This process will restore the router to the default settings of the currently installed firmware version. This can be useful for troubleshooting persistent issues or starting fresh with the current firmware's default configuration. See [Reset Firmware](../../interface_guide/reset_firmware.md) for details.

=== "Advanced Settings"

    The Advanced Settings page provides access to advanced configuration options through the OpenWrt LuCI interface, allowing experienced users to fine-tune their router's settings and functionalities beyond the basic interface options. This includes detailed network configurations, firewall settings, and other advanced system customizations. See [Advanced Settings](../../interface_guide/advanced_settings.md) for details.
