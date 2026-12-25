# Marble (GL-B3000) User Guide {#marble-gl-b3000-user-guide}

## Product overview {#product-overview}

The Marble (GL-B3000) router is an art of its own, cleverly displayed as a photo frame to house your favorite art piece and elevate your living space. Not just a visual delight to the eye, the Marble (GL-B3000) router delivers top-notch performance by featuring Wi-Fi 6 and supporting VPN capabilities.

![gl-b3000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/hardware_info/b3000_interface.png){class="glboxshadow"}

## Package contents {#package-contents}

- 1 x Marble (GL-B3000)
- 1 x User manual
- 1 x Thank you card
- 1 x Ethernet cable
- 1 x Wall mount kit
- 1 x Adhesive pad
- 1 x Router stand
- 1 x Photo frame (Optional)
- 1 x Power adapter
- 1 x Converter (Based on your shipping country)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/first_time_setup/b3000_unboxing.jpg){class="glboxshadow"}

## How to set up Marble {#how-to-set-up-marble}

Watch these installation and setup videos or follow the steps below. 

<iframe width="560" height="315" src="https://www.youtube.com/embed/AiIC_HdJfws" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<iframe width="560" height="315" src="https://www.youtube.com/embed/-U2WTVYRkPU" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Power on {#1-power-on}

Put the two-piece power adapter together. Connect it to your router and plug it into an outlet. It will start up automatically.

### 2. Connect device {#2-connect-device}

Connect a device (e.g., computer, laptop or smartphone) to the router using Wi-Fi or ethernet cable.

- Ethernet

    Connect your device to the router's LAN port using an ethernet cable. 

- Wi-Fi

    On your device, go to Settings -> WLAN, locate your router's Wi-Fi network name in the list of available networks and enter the password. (You can find the default network name and password printed on your router's label.)

### 3. Log in to web Admin Panel {#3-log-in-to-web-admin-panel}

Open a web browser, enter `192.168.8.1` in the address bar and log in. Choose your language and set your admin password, then click **Apply**.

### 4. Internet setup {#4-internet-setup}

**Note:** The following instructions apply to users configuring the router via the GL.iNet Web Admin Panel. If you prefer using the GL.iNet app, [download the app](https://www.gl-inet.com/app/){target="_blank"} and follow the on-screen instructions.

Configure your Marble using one of the supported internet connection methods: Ethernet, and Repeater. If you want to use the [Multi-WAN](../../interface_guide/multi-wan.md) feature, please set up two internet connections. 

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/internet/b3000_ethernet.jpg){class="glboxshadow"}
    
    Connect an ethernet cable between your router's WAN port and an upstream device, such as a modem. 
    
    Once successfully connected to the internet, a green dot will appear in the Ethernet section on the INTERNET page. See [Connect to the Internet via an Ethernet cable](../../interface_guide/internet_ethernet.md) for details.

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/internet/b3000_repeater.jpg){class="glboxshadow"}

    1. On the INTERNET page of the web admin panel, locate the Repeater section and click **Connect**.
    2. Select a Wi-Fi network from the available networks. 
    3. Enter the network password, then click **Apply**.
    
    Once successfully connected to the internet, a green dot will appear in the Repeater section on the INTERNET page. See [Connect to the Internet via an existing Wi-Fi network](../../interface_guide/internet_repeater.md) for details.

---

The following sections describe each menu in the left navigation bar of the Marble web Admin Panel.

## Internet {#internet}

On the left side of the web Admin Panel, go to **INTERNET**.

This page displays your router's internet connection status, Wi-Fi status, and the number of connected devices. It also allows you to configure up to two internet access methods: Ethernet and Repeater, depending on your router model. See [Internet](../../interface_guide/internet.md) for details.

## Wireless {#wireless}

On the left side of the web Admin Panel, go to **WIRELESS**.

The Wireless page allows you to configure settings for both 5 GHz and 2.4 GHz Wi-Fi networks, including enabling/disabling Wi-Fi, setting TX power, specifying the Wi-Fi name (SSID), selecting Wi-Fi security mode, setting Wi-Fi password, configuring SSID visibility, choosing the Wi-Fi mode, bandwidth, and channel. See [Wireless](../../interface_guide/wireless_v4.8.md) for details.

## Clients {#clients}

On the left side of the web Admin Panel, go to **CLIENTS**.

The Clients page displays information about connected devices. For each client, it shows the device name, connection type (i.e., via ethernet or Wi-Fi), IP and MAC addresses, download and upload speeds, total traffic, and provides the ability to block the client or perform other actions. See [Clients](../../interface_guide/clients.md) for details.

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

    Tor is a privacy-focused service that allows you to access the internet anonymously. See [How to set up Tor](../../interface_guide/tor.md) for details.

## Applications {#applications}

On the left side of the web Admin Panel, go to **APPLICATIONS**.

=== "Plug-ins"

    Plug-ins are add-on features that enhance the functionality of your router. See [Plug-ins](../../interface_guide/plugins.md) for details.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatically detects and updates the IP address associated with a domain in real-time. It maps a domain name to your router's dynamic public IP address, so you can access your network remotely without a static IP address. See [Dynamic DNS](../../interface_guide/ddns.md) for details.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} service provides an easy and simple way to remotely access and manage GL.iNet routers. See [GoodCloud](../../interface_guide/cloud.md) for details.

=== "AdGuard Home"

    AdGuard Home is a third-party tool that blocks ads and tracking to keep you safe. See [AdGuard Home](../../interface_guide/adguardhome.md) for details.

<br>

=== "Parental Control"

    Parental control is a group of settings designed to help you manage and control your children's devices. It includes limiting their screen time and restricting their access to certain content. Marble offers two options for parental control: the local version developed by GL.iNet and the integrated version from Bark, a parental control app. See [Parental controls](../../interface_guide/parental_control.md) for details.

=== "ZeroTier"

    ZeroTier is a VPN service that allows you to connect your devices to a virtual network. See [ZeroTier](../../interface_guide/zerotier.md) for details.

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

    Multi-WAN is a networking feature that allows you to set up your router with multiple internet connections (e.g., ethernet and repeater) at the same time. If your current internet connection fails, the router will automatically switch to another internet connection. This ensures smooth and uninterrupted internet access. See [Multi-WAN](../../interface_guide/multi-wan.md) for details.

=== "LAN"

    The LAN page allows you to manage and configure your router's local area network settings. Key features available on this page include:

    * Router IP Address: Modify the IP address of your router to better fit your network configuration.
    * Netmask: Set the subnet mask for your network, which determines the network's size and range of IP addresses.
    * DHCP: Enable or configure the Dynamic Host Configuration Protocol, which automatically assigns IP addresses to devices on your network.
    * Address Reservation: Reserve specific IP addresses for particular devices, ensuring they always receive the same IP address from the DHCP server.

    See [LAN](../../interface_guide/lan.md) for details.

=== "Guest Network"

    The Guest Network page allows you to create and manage a separate network for your guests, providing them with internet access while keeping your main network secure. Key functionalities on this page include:

    * Gateway: Set the gateway IP address for the guest network.
    * DHCP: Configure the Dynamic Host Configuration Protocol for the guest network, automatically assigning IP addresses to devices that connect to it.

    The guest network provides guests with internet access and isolates guest traffic from your primary network to reduce potential impacts on its security and performance. See [Guest Network](../../interface_guide/guest_network.md) for details.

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

=== "MAC Address"

    The MAC Address page allows you to view and manage the Media Access Control (MAC) addresses associated with your router. Key features available on this page include:

    * Factory Default: Display the default MAC addresses for the router’s Ethernet and Repeater modes, providing a reference for original hardware settings.
    * Clone: Clone the MAC address of a specific client device. This is particularly useful in scenarios where network access is restricted to certain devices.
    * Manual: Manually specify a custom MAC address for your router. Additionally, you can use the Random button to generate a random MAC address, providing flexibility and enhanced privacy.

    These features enable you to manage your router's MAC addresses effectively, ensuring compatibility and flexibility within various network environments. See [MAC Address](../../interface_guide/mac_address.md) for details.

<br>

=== "Drop-in Gateway"

    Drop-in Gateway extends the functionality of your main router with features it may not have, including AdGuard Home, encrypted DNS, and VPN. See [How to set up Drop-in Gateway](../../tutorials/how_to_set_up_drop_in_gateway.md) for details.

=== "IGMP Snooping"

    The IGMP Snooping page allows you to configure settings that optimize multicast traffic management within your network. IGMP Snooping listens to and extracts information from IGMP protocol packets, establishing and maintaining Layer 2 multicast forwarding tables. This ensures that multicast group data is forwarded only to hosts that have joined the multicast group, preventing unwanted multicast traffic from reaching other hosts.

    These settings help optimize network performance and efficiency, particularly in environments with significant multicast traffic, such as streaming video or online gaming. See [IGMP Snooping](../../interface_guide/igmp_snooping.md) for details.

=== "Network Acceleration"

    The Network Acceleration page allows you to enable features that reduce CPU load and speed up traffic packet forwarding, enhancing overall network performance. However, enabling network acceleration can conflict with certain features. See [Network Acceleration](../../interface_guide/network_acceleration.md) for details.

=== "NAT Settings"

    The NAT Settings page allows you to configure Network Address Translation (NAT) settings to optimize specific applications and improve network performance. See [NAT Settings](../../interface_guide/nat_settings.md) for details.

## System {#system}

On the left side of the web Admin Panel, go to **SYSTEM**.

=== "Overview"

    The Overview page provides a comprehensive snapshot of your router's current status and performance metrics. On this page, you can view:

    * CPU Average Load: Monitor the average load on your router’s CPU, helping to assess performance and identify potential bottlenecks.
    * Memory Usage: Check how much of your router's memory is in use, aiding in the management of resources.
    * Flash Usage: View the utilization of the router's flash storage, ensuring there's sufficient space for firmware and configuration data.
    * System Info: Access detailed information about your router's system, including firmware version, uptime, and network status.
    * LED Control: Toggle the router's LED lights on or off, allowing for customization of the device's visual indicators.
    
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
    * 5GHz Wi-Fi Status Schedule: Create a schedule to enable or disable the 5GHz Wi-Fi band at certain times, optimizing network usage and energy efficiency.
    * 2.4GHz Wi-Fi Status Schedule: Set a schedule to control the 2.4GHz Wi-Fi band, allowing for better management of network availability and power consumption.
    
    These scheduling options provide you with greater control over your router's operations, ensuring it meets your specific needs and preferences. See [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) for details.

=== "Time Zone"

    The Time Zone page allows you to set the correct time zone for your router, ensuring that all scheduled tasks, logs, and system events are accurately timestamped according to your local time. This setting is crucial for maintaining precise records and for the proper execution of time-based configurations. See [Time Zone](../../interface_guide/time_zone.md) for details.

<br>

=== "Log"

    The Log page provides access to various logs that record the router's activities and events, aiding in troubleshooting and performance monitoring. This page includes:

    * System Log: Detailed logs of system-level events and activities.
    * Kernel Log: Logs related to the kernel's operations and events.
    * Crash Log: Records of system crashes and errors, useful for diagnosing critical issues.
    * Cloud Log: Logs of interactions and activities related to GoodCloud services integrated with the router.
    * Nginx Log: Logs from the Nginx web server, if used by the router, detailing web traffic and server operations.
    
    Additionally, the page features an Export Log button, allowing you to export all collected logs for technical support analysis. This function is invaluable for diagnosing complex issues and obtaining professional assistance. See [Log](../../interface_guide/log.md) for details.

=== "Security"

    The Security page allows you to configure various security settings to protect your network and router from unauthorized access. This page includes options for:

    * Admin Password: Set or change the password for the router's administrative interface to ensure only authorized users can modify settings.
    * Local Access Control: Manage and restrict access to the router's interface from devices connected to your local network.
    * Remote Access Control: Configure and restrict access to the router's interface from remote locations over the internet, enhancing security against external threats.

    These settings help you maintain a secure network environment, safeguarding both your router and connected devices. See [Security](../../interface_guide/security.md) for details.

=== "Reset Firmware"

    The Reset Firmware page allows you to reset your router's current firmware version to its default settings, erasing all custom configurations. This process will restore the router to the default settings of the currently installed firmware version. This can be useful for troubleshooting persistent issues or starting fresh with the current firmware's default configuration. See [Reset Firmware](../../interface_guide/reset_firmware.md) for details.

=== "Advanced Settings"

    The Advanced Settings page provides access to advanced configuration options through the OpenWrt LuCI interface, allowing experienced users to fine-tune their router's settings and functionalities beyond the basic interface options. This includes detailed network configurations, firewall settings, and other advanced system customizations. See [Advanced Settings](../../interface_guide/advanced_settings.md) for details.