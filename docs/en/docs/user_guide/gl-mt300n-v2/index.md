# Mango (GL-MT300N-V2) User Guide {#mango-gl-mt300n-v2-user-guide}

## Product overview {#product-overview}

Mango (GL-MT300N-V2) is a pocket-size mini router, designed to be Portable and Travel-Friendly, supporting up to 300Mbps wireless transmission rate. Mango offers advanced security features, including support for OpenVPN, WireGuard®, and a DNS server. It not only allows you to convert a public network to a private Wi-Fi for secure surfing, but also allows you to upload vpn configuration files from over 30 VPN service providers, set it as vpn client, providing an added layer of privacy and security to create an encrypted traffic between your device and the VPN server.

![mt300n-v2 illustration](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/product_info/mt300n_v2_overview.png){class="glboxshadow"}

## How to set up Mango {#how-to-set-up-mango}

To set up Mango, you will use one of the four supported internet connection methods: Ethernet, Repeater, Tethering, and Cellular. Follow the steps below. 

### 1. Power on {#1-power-on}

Plug the Micro USB power cable into the router's power port, then connect the other end to a 5V/2A power adapter (not included) and plug it into a power outlet. 

### 2. Connect device {#2-connect-device}

Connect a device (e.g., computer, laptop or smartphone) to the router using Wi-Fi or Ethernet.

- Ethernet

    Connect your device to the router's LAN port using an Ethernet cable. 

- Wi-Fi

    On your device, go to Settings -> WLAN, locate your router's Wi-Fi network name in the available networks list and enter the password. You can find the default network name and password printed on the router's bottom label.

### 3. Log in to web Admin Panel {#3-log-in-to-web-admin-panel}

Open a web browser, enter `192.168.8.1` in the address bar and log in. Choose your language and set your admin password, then click **Apply**. 

Please note that if you change the Wi‑Fi information, you will need to reconnect your device to the router's Wi‑Fi using the updated credentials.

### 4. Internet setup {#4-internet-setup}

**Note:** The following instructions apply to users configuring the router via the GL.iNet Web Admin Panel. If you prefer using the GL.iNet app, [download the app](https://www.gl-inet.com/app/){target="_blank"} and follow the on-screen instructions.

Configure your Mango using one of the supported internet connection methods: Ethernet, Repeater, Tethering, and Cellular. If you want to use the [Multi-WAN](../../interface_guide/multi-wan.md) feature, please set up more than one internet connection.

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/ethernet.png){class="glboxshadow"}
    
    Connect an ethernet cable between your router's WAN port and an upstream device such as a modem. 
    
    Once successfully connected to the internet, a green dot will appear in the Ethernet section on the INTERNET page. See [Connect to the Internet via an Ethernet cable](../../interface_guide/internet_ethernet.md) for details.

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/repeater.png){class="glboxshadow"}

    1. On the INTERNET page of the web Admin Panel, locate the Repeater section and click **Connect**.
    2. Select a Wi-Fi network from the available networks. 
    3. Enter the password, then click **Apply**.
    
    Once successfully connected to the internet, a green dot will appear in the Repeater section on the INTERNET page. See [Connect to the Internet via an existing Wi-Fi network](../../interface_guide/internet_repeater.md) for details.

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/tethering.png){class="glboxshadow"}

    1. Connect your mobile device (e.g., smartphone or USB dongle) to the router's USB port via a USB cable. 
    2. On your mobile device, go to Settings and enable USB Tethering. 
    3. On the INTERNET page of the web Admin Panel, click **Connect** in the Tethering section. 
    
    Once successfully connected to the internet, a green dot will appear in the Tethering section on the INTERNET page. See [Connect to the Internet via USB tethering](../../interface_guide/internet_tethering.md) for details.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/usb_modem.png){class="glboxshadow"}

    This method is useful for sharing internet from a USB modem to all connected devices.

    1. Insert a cellular-enabled USB modem into the router's USB port.
    2. On the INTERNET page of the web admin panel, locate the Cellular section and click **Connect**.
    3. Once successfully connected to the internet, a green dot will appear in the Cellular section on the INTERNET page.

    See [Connect to the Internet via a USB modem](../../interface_guide/internet_cellular.md) for details.

---

The following sections describe each menu in the left navigation bar of the Mango web Admin Panel.

## Internet {#internet}

On the left side of the web Admin Panel, go to **INTERNET**.

This page displays your router's internet connection status, Wi-Fi status, and the number of connected devices. It also allows you to configure up to four internet access methods: Ethernet, Repeater, Tethering, and Cellular, depending on your router model. See [Internet](../../interface_guide/internet.md) for details.

## Wireless {#wireless}

On the left side of the web Admin Panel, go to **WIRELESS**.

The Wireless page allows you to configure settings for the 2.4 GHz Wi-Fi networks, including enabling Wi-Fi, setting TX power, specifying the Wi-Fi name (SSID), selecting Wi-Fi security mode and password, configuring SSID visibility, choosing the Wi-Fi mode, bandwidth, and channel. See [Wireless](../../interface_guide/wireless_v4.8.md) for details.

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

## Applications {#applications}

On the left side of the web Admin Panel, go to **APPLICATIONS**.

=== "Plug-ins"

    Plug-ins are add-on features that enhance the functionality of your router. See [Plug-ins](../../interface_guide/plugins.md) for details.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatically detects and updates the IP address associated with a domain in real-time. It maps a domain name to your router's dynamic public IP address, so you can access your network remotely without a static IP address. See [Dynamic DNS](../../interface_guide/ddns.md) for details.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} cloud management service provides an easy and simple way to remotely access and manage GL.iNet routers. See [GoodCloud](../../interface_guide/cloud.md) for details.

## Network {#network}

On the left side of the web Admin Panel, go to **NETWORK**.

=== "Firewall"

    The Firewall page provides essential security enhancements for your network. It includes features such as Port Forwarding, Open Ports, and DMZ. These tools allow you to manage and customize your network's traffic flow and enhance its security.

    * Port Forwarding: Redirect specific traffic from the internet to designated devices within your network, enabling access to services like gaming servers or web servers.
    * Open Ports: Monitor and control which ports on your router are open, helping to prevent unauthorized access and potential security threats.
    * DMZ (Demilitarized Zone): Expose one device to the Internet by forwarding all inbound traffic to it.

    See [Firewall](../../interface_guide/firewall.md) for details.

=== "Multi-WAN"

    Multi-WAN is a networking feature that allows you to set up your router with multiple internet connections (e.g., cellular, repeater, and ethernet) at the same time. If your current internet connection fails, the router will automatically switch to another internet connection. This ensures smooth and uninterrupted internet access. See [Multi-WAN](../../interface_guide/multi-wan.md) for details.

=== "LAN"

    The LAN page allows you to manage and configure your router's local area network settings. Key features available on this page include:

    * Router IP Address: Modify the IP address of your router to better fit your network configuration.
    * Netmask: Set the subnet mask for your network, which determines the network's size and range of IP addresses.
    * DHCP: Enable or configure the Dynamic Host Configuration Protocol, which automatically assigns IP addresses to devices on your network.
    * Address Reservation: Reserve specific IP addresses for particular devices, ensuring they always receive the same IP address from the DHCP server.

    See [LAN](../../interface_guide/lan.md) for details.

<br>

=== "DNS"

    The DNS page provides options to customize your router's Domain Name System settings, enhancing both security and performance. Key features available on this page include:

    * Encrypted DNS: Configure encrypted DNS to protect your browsing data from being monitored or tampered with, ensuring privacy and security.
    * Manual DNS: Manually set DNS servers of your choice, allowing for customized control over DNS queries and potentially faster resolution times.
    * DNS Proxy: Enable DNS proxy to route DNS requests from your devices through a specified DNS server, providing an additional layer of control over DNS traffic.

    These settings allow you to optimize your network's DNS performance and security according to your specific needs. See [DNS](../../interface_guide/dns.md) for details.

=== "Network Mode"

    The Network Mode page allows you to configure your router to operate in different modes, providing flexibility to meet various networking needs. The available modes include:

    * Router: Operate as a standard router, managing traffic between your local network and the internet, and providing features like NAT, firewall, and DHCP.
    * Access Point: Function as an access point, extending your existing wired network by providing wireless connectivity without routing traffic.
    * Extender: Work as a range extender, boosting the signal of your existing wireless network to cover a larger area and eliminate dead zones.
    * WDS (Wireless Distribution System): Similar to Extender, please choose WDS if your main router supports WDS mode.

    See [Network Mode](../../interface_guide/network_mode.md) for details.

=== "IPv6"

    The IPv6 page enables you to configure IPv6 settings for your network, providing support for the latest internet protocol. On this page, you can enable IPv6 and select from four different modes to suit your network requirements:

    * Native: Obtain an IPv6 address directly from your ISP, allowing for straightforward and efficient native IPv6 connectivity.
    * Passthrough: Allow IPv6 traffic to pass through the router to the devices on your network, effectively bridging the connection without the router handling IPv6 routing itself.
    * NAT6: Utilize Network Address Translation for IPv6 (NAT6) to translate between internal and external IPv6 addresses, similar to how NAT works for IPv4.
    * Static IPv6: Manually configure a static IPv6 address for your router, providing a fixed address for consistent connectivity and easier management of network services.

    These modes provide flexible IPv6 configuration options to suit different network environments. See [IPv6](../../interface_guide/ipv6.md) for details.

<br>

=== "MAC Address"

    The MAC Address page allows you to view and manage the MAC addresses associated with your router. Key features available on this page include:

    * Factory Default: Display the default MAC addresses for the router’s Ethernet and Repeater modes, providing a reference for original hardware settings.
    * Clone: Clone the MAC address of a specific client device. This is particularly useful in scenarios where network access is restricted to certain devices.
    * Manual: Manually specify a custom MAC address for your router. Additionally, you can use the Random button to generate a random MAC address, providing flexibility and enhanced privacy.

    These features enable you to manage your router's MAC addresses effectively, ensuring compatibility and flexibility within various network environments. See [MAC Address](../../interface_guide/mac_address.md) for details.

=== "Drop-in Gateway"

    Drop-in Gateway extends the functionality of your main router with features it may not have, including AdGuard Home, encrypted DNS, and VPN. See [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) for details.

=== "IGMP Snooping"

    The IGMP Snooping page allows you to configure settings that optimize multicast traffic management within your network. IGMP Snooping listens to and extracts information from IGMP protocol packets, establishing and maintaining Layer 2 multicast forwarding tables. This ensures that multicast group data is forwarded only to hosts that have joined the multicast group, preventing unwanted multicast traffic from reaching other hosts.

    These settings help optimize network performance and efficiency, particularly in environments with significant multicast traffic, such as streaming video or online gaming. See [IGMP Snooping](../../interface_guide/igmp_snooping.md) for details.

## System {#system}

On the left side of the web Admin Panel, go to **SYSTEM**.

=== "Overview"

    The Overview page provides a comprehensive snapshot of your router's current status and performance metrics. On this page, you can view:

    * CPU Average Load: Monitor the average load on your router’s CPU, helping to assess performance and identify potential bottlenecks.
    * Memory Usage: Check how much of your router's memory is in use, aiding in the management of resources.
    * Flash Usage: View the utilization of the router's flash storage, ensuring there's sufficient space for firmware and configuration data.
    * LED Control: Toggle the router's LED lights on or off, allowing for customization of the device's visual indicators.
    * System Info: Access detailed information about your router's system, including firmware version, uptime, and network status.
    
    These features provide essential insights and controls, helping you to effectively manage and monitor your router's operation. See [Overview](../../interface_guide/system_overview.md) for details.

=== "Upgrade"

    The Upgrade page is used to update your router's firmware to the latest version, ensuring enhanced performance, security, and new features. This page offers two options for upgrading:

    * Online Upgrade: Automatically check for the latest firmware version from the manufacturer's server. You can install the latest one if available online.
    * Local Upgrade: Manually upload a firmware file from your computer to update the router, providing control over the upgrade version and timing.

    These options allow you to keep your router up-to-date with the latest improvements and fixes. See [Upgrade](../../interface_guide/upgrade.md) for details.

=== "Scheduled Tasks"

    The Scheduled Tasks page allows you to automate various router functions based on a predefined schedule, enhancing convenience and efficiency. Key features on this page include:

    * LED Display Schedule: Set a schedule to automatically turn the router's LED lights on or off, reducing light pollution during specific times.
    * Schedule Reboot: Configure your router to reboot automatically at specified intervals, helping to maintain optimal performance and stability.
    * 2.4GHz Wi-Fi Status Schedule: Set a schedule to control the 2.4GHz Wi-Fi band, allowing for better management of network availability and power consumption.
    
    These scheduling options provide you with greater control over your router's operations, ensuring it meets your specific needs and preferences. See [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) for details.

<br>

=== "Admin Password"

    The Admin Password page allows you to set or change the password for your router's administrative interface, ensuring that only authorized users can access and modify the router's settings. This password is crucial for maintaining the security and integrity of your network, protecting against unauthorized access and configuration changes. See [Admin Password](../../interface_guide/admin_password.md) for details.

=== "Time Zone"

    The Time Zone page allows you to set the correct time zone for your router, ensuring that all scheduled tasks, logs, and system events are accurately timestamped according to your local time. This setting is crucial for maintaining precise records and for the proper execution of time-based configurations. See [Time Zone](../../interface_guide/time_zone.md) for details.

=== "Toggle Button Settings"

    The Toggle Button Settings page allows you to configure the physical toggle button on your router, enabling you to assign specific functions to the button for quick access and control. This feature provides convenient shortcuts for common tasks and settings, enhancing the user experience and simplifying router management. See [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) for details.

<br>

=== "Log"

    The Log page provides access to various logs that record the router's activities and events, aiding in troubleshooting and performance monitoring. This page includes:

    * System Log: Detailed logs of system-level events and activities.
    * Kernel Log: Logs related to the kernel's operations and events.
    * Crash Log: Records of system crashes and errors, useful for diagnosing critical issues.
    * Cloud Log: Logs of interactions and activities related to GoodCloud services integrated with the router.
    * Nginx Log: Logs from the Nginx web server, if used by the router, detailing web traffic and server operations.
    
    Additionally, the page features an Export Log button, allowing you to export all collected logs for technical support analysis. This function is invaluable for diagnosing complex issues and obtaining professional assistance. See [Log](../../interface_guide/log.md) for details.

=== "Reset Firmware"

    The Reset Firmware page allows you to reset your router's current firmware version to its default settings, erasing all custom configurations. This process will restore the router to the default settings of the currently installed firmware version. This can be useful for troubleshooting persistent issues or starting fresh with the current firmware's default configuration. See [Reset Firmware](../../interface_guide/reset_firmware.md) for details.

=== "Advanced Settings"

    The Advanced Settings page provides access to advanced configuration options through the OpenWrt LuCI interface, allowing experienced users to fine-tune their router's settings and functionalities beyond the basic interface options. This includes detailed network configurations, firewall settings, and other advanced system customizations. See [Advanced Settings](../../interface_guide/advanced_settings.md) for details.