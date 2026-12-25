# Slate 7 Pro (GL-BE10000) User Guide {#slate-7-pro-gl-be10000-user-guide}

## Product overview {#product-overview}

Slate 7 Pro (GL-BE10000) is a tri‑band Wi‑Fi 7 portable travel router. As an upgraded version of Slate 7 (GL-BE3600), it features a larger touchscreen on the top, and is equipped with 1GB DDR4 RAM and 512MB NAND flash storage for stable performance and plugin compatibility. It delivers high VPN speeds of up to 1,100 Mbps for WireGuard® and 1,000 Mbps for OpenVPN-DCO. With 2× 2.5G Ethernet ports (1 WAN + 1 LAN), 1× USB-C 3.0 port and PD power support, it provides strong connectivity and convenience for travel and mobile use.

![gl-be10000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/hardware/be10000_interface.png){class="glboxshadow"}

## Package contents {#package-contents}

The package includes:

- 1 x Slate 7 Pro (GL-BE10000)
- 1 x User manual
- 1 x Thank you card
- 1 x Ethernet cable
- 1 x Power cable
- 1 x Power Adapter
- 4 x Converters (US, EU, UK, and AU Plugs)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/unboxing.png){class="glboxshadow"}

Check out Slate 7 Pro's unboxing video below.

<iframe width="560" height="315" src="https://www.youtube.com/embed/zNxb5gl2tfg" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Touchscreen {#touchscreen}

| Screen Display                    | Description         |
| :-------------------------------- | :------------------ |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/power_on.png){width="500"} | Starting up |
| ![set admin password](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_admin.png){width="400"} | Set admin password |
| ![set Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_wifi.png){width="400"} | Set Wi-Fi |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/home.png){width="400"} | Home screen<br>**Left**: System time, network speed, and shortcuts for Wi-Fi, Clients, VPN, and other functions.<br>**Right**: Four connection modes: Ethernet, Repeater, Tethering, and Cellular. |
| ![internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/internet.png){width="400"} | Network status<br>**Blue**: Active / Connected to the internet.<br>**Yellow**: Connecting / Network Failure.<br>**White**: Inactive connection.

## How to set up Slate 7 Pro {#how-to-set-up-slate-7-pro}

### 1. Power on {#1-power-on}

Put the two-piece power adapter together. Connect it to your router and plug it into an outlet. It will start up automatically.

### 2. Connect device {#2-connect-device}

Connect a device (e.g., computer, laptop or smartphone) to the router using Wi-Fi or Ethernet.

- Ethernet

    Connect your device to the router's LAN port using an ethernet cable. 

- Wi-Fi

    On your device, locate your router's Wi-Fi network name in the available networks list, and enter the password to join the network. You can find the default network name (SSID) and password printed on the router's label.

### 3. Log in to web Admin Panel {#3-log-in-to-web-admin-panel}

Open a web browser, enter `192.168.8.1` in the address bar and log in. Choose a language and set your admin password, then click **Apply**. 

### 4. Internet setup {#4-internet-setup}

Configure your Slate 7 Pro using one of the supported internet connection methods: Ethernet, Repeater, Tethering, and Cellular. If you want to use the [Multi-WAN](../../interface_guide/multi-wan.md) feature, please set up more than one internet connection.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_ethernet.jpg){class="glboxshadow"}
    
    1. Connect the Slate 7 Pro's WAN port to an upstream device (e.g., ISP modem, network switch, or wall Ethernet jack) using an Ethernet cable. 
    2. Slate 7 Pro will automatically attempt to obtain network parameters, such as IP address, gateway, and DNS server, to establish an Ethernet connection.
    3. Once successfully connected to the internet, the Ethernet section on the touchscreen homepage will turn blue (active). You can either tap Ethernet on the touchscreen or log in to the web admin panel to check the connection details.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_repeater.jpg){class="glboxshadow"}

    1. Tap **Repeater** on the touchscreen. It will start scanning for available Wi-Fi networks.
    2. Select the Wi-Fi network you want Slate 7 Pro to extend. 
    3. Enter the password and tap **Apply**.
    4. Once successfully connected to the internet, the Repeater section on the touchscreen homepage will turn blue (active). You can either tap Repeater on the touchscreen or log in to the web admin panel to check the connection details.

=== "Tethering" 

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_tethering.jpg){class="glboxshadow"}

    1. Connect your mobile device (e.g., smartphone or USB dongle) to the router's USB port using a USB cable. 
    2. On your mobile device, go to Settings and enable **USB Tethering** or **Personal Hotspot**. For iPhone, tap **Trust This Device** if prompted. 
    3. On the Slate 7 Pro's touchscreen, select **Tethering** and tap **Connect**. It will then connect to your device.
    4. Once successfully connected to the internet, the Tethering section on the touchscreen homepage will turn blue (active). You can either tap Tethering on the touchscreen or log in to the web admin panel to check the connection details.

    **Note**: If the connection fails, make sure you are using a USB PD adapter that supports 9V/3A or 12V/2.5A, as insufficient power may prevent the USB port from properly powering the connected device. Then repeat the steps above, or log in to the web admin panel to check the Tethering connection status.

=== "Cellular"

    ![cellular connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_cellular.jpg){class="glboxshadow"}

    1. Plug a cellular USB modem into the Slate 7 Pro's USB port. This is useful for sharing internet from a USB modem to all connected devices.
    2. Once successfully connected to the internet, the Cellular section on the touchscreen homepage will turn blue (active). You can either tap Cellular on the touchscreen or log in to the web admin panel to check the connection details.

---

The following sections describe each menu in the left navigation bar of the Slate 7 Pro web Admin Panel.

## Internet {#internet}

On the left side of the web Admin Panel, go to **INTERNET**.

This page displays your router's internet connection status, Wi-Fi status, and the number of connected devices. It also allows you to configure up to four internet access methods: Ethernet, Repeater, Tethering, and Cellular, depending on your router model. You can use the Setup Wizard to guide you through configuring internet access. See [Internet](../../interface_guide/internet.md) for details.

## Wireless {#wireless}

On the left side of the web Admin Panel, go to **WIRELESS**.

The Wireless page allows you to configure settings for the 6GHz, 5 GHz and 2.4 GHz Wi-Fi networks, including enabling Wi-Fi, setting TX power, specifying the Wi-Fi name (SSID), enabling randomized BSSID, selecting Wi-Fi security mode and password, configuring SSID visibility, choosing the Wi-Fi mode, bandwidth, and channel. 
    
In addition, Slate 7 Pro supports MLO Wi-Fi, i.e. Multi-Link Operation, combining multiple wireless networks simultaneously to achieve higher bandwidth and more reliable connections. See [Wireless](../../interface_guide/wireless.md) for details.

## Clients {#clients}

On the left side of the web Admin Panel, go to **CLIENTS**.

The Clients page displays information about connected devices. For each client, it shows the name, IP and MAC addresses, download and upload speeds, total traffic, and provides the ability to block the client or perform other actions. See [Clients](../../interface_guide/clients.md) for details.

## Cloud Services {#cloud-services}

On the left side of the web Admin Panel, go to **CLOUD SERVICES**.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} provides an easy and simple way to remotely access and manage GL.iNet routers. See [GoodCloud](../../interface_guide/cloud.md) for details.

=== "AstroWarp"

    AstroWarp is an advanced networking feature integrated into GL.iNet routers. It enables seamless remote access to your home network without registration or login. Using the AmneziaWG protocol with built-in traffic obfuscation, it keeps your connection stable and secure, making it ideal for reliable remote access wherever you go. Users can set up an AstroWarp network directly through the GL.iNet router admin panel. Simply pair your routers using an access code and you can securely connect your travel router to your home network in seconds. See [AstroWarp](../../interface_guide/astrowarp.md) for details.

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

## Network {#network}

On the left side of the web Admin Panel, go to **NETWORK**.

=== "Multi-WAN"

    Multi-WAN is a networking feature that allows you to set up your router with multiple internet connections (e.g., cellular, repeater, and ethernet) at the same time. If your current internet connection fails, the router will automatically switch to another internet connection. This ensures smooth and uninterrupted internet access. See [Multi-WAN](../../interface_guide/multi-wan.md) for details.

=== "LAN"

    LAN, or Local Area Network, is a network that connects computers and devices within a limited geographical area, such as a home or office. It enables high-speed data transfer and resource sharing, allowing devices to communicate with each other efficiently. See [LAN](../../interface_guide/lan.md) for details.

=== "Guest Network"

    It allows you to set a subnet within the IPv4 private address ranges 192.168.0.0/16, 172.16.0.0/12, or 10.0.0.0/8, specify the gateway and netmask IP addresses, and configure security settings like AP isolation for the guest network. See [Guest Network](../../interface_guide/guest_network.md) for details.

<br>

=== "DNS"

    The DNS page allows you to set custom DNS servers, enable DNS rebinding attack protection, override the DNS settings of all clients, and allow custom DNS to override VPN DNS. You can use DNS servers automatically obtained from upstream devices or manually specify custom DNS servers. See [DNS](../../interface_guide/dns.md) for details.

=== "Ethernet Port"

    The Ethernet Port page allows you to manage Ethernet port role (WAN/LAN), specify the MAC mode and MAC address for the WAN interface, and view the negotiated network port rate. See [Ethernet Port](../../interface_guide/ethernet_port.md) for details.

=== "IPv6"

    IPv6, or Internet Protocol version 6, is the most recent version of the Internet Protocol designed to replace IPv4. It provides a vastly larger address space, allowing for a virtually unlimited number of unique IP addresses, which is essential for accommodating the growing number of devices connected to the internet. See [IPV6](../../interface_guide/ipv6.md) for details.

<br>

=== "IGMP Snooping"

    IGMP snooping is a network optimization technique used in Ethernet switches to manage and control multicast traffic. See [IGMP Snooping](../../interface_guide/igmp_snooping.md) for details.

=== "Network Mode"

    Network mode refers to the various operational roles and functions that a router can assume to meet different network deployment needs. Common network modes for router include router mode, extender mode, and access point mode. See [Network Mode](../../interface_guide/network_mode.md) for details.

=== "Drop-in Gateway"

    Drop-in Gateway is a flexible feature that enables capability expansion for an existing main router without replacing or reconfiguring it. By setting a GL.iNet router as the Drop-in Gateway, you can add advanced features onto the existing network infrastructure, such as AdGuard Home, VPN, encrypted DNS, etc. See [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) for details.

=== "Network Acceleration"

    Network acceleration can reduce CPU load and speeds up traffic packet forwarding. See [Network Acceleration](../../interface_guide/network_acceleration.md) for details.

## Flow Control {#flow-control}

On the left side of the web Admin Panel, go to **FLOW CONTROL**.

=== "DPI Engine"

    DPI (Deep Packet Inspection) is a core capability of intelligent network management. It can overcome the limitation of traditional routers (which only identify source or destination addresses), analyze data packet payloads in depth, and accurately identify user-accessed applications and websites through feature library comparison, enabling refined traffic classification and control. 
    
    Integrated with [Netify](https://www.netify.ai/){target="_blank"}, GL.iNet DPI feature adopts a lightweight embedded plug-in for efficient deployment. With Netify online-updated signature database, it enables reliable management, making network control more accurate and efficient. See [DPI Engine](../../interface_guide/dpi_engine.md) for details.

=== "Data Statistics"

    Data Statistics offers an intelligent traffic insight dashboard that categorizes and visualizes network usage by applications, helping you monitor real-time and historical traffic for better network awareness and control. See [Data Statistics](../../interface_guide/data_statistics.md) for details.

=== "Content Filter"

    Content Filter provides smart online safety powered by DPI-based classification, automatically blocking harmful or malicious websites to keep your network clean and secure. See [Content Filter](../../interface_guide/content_filter.md) for details.

<br>

=== "Parental Control"

    Parental Control is designed to help you manage and control your children's devices. It includes limiting their screen time and restricting their access to certain content. See [Parental Control](../../interface_guide/parental_control.md) for details.

=== "QoS"

    QoS (Quality of Service) optimizes bandwidth allocation by prioritizing critical activities (e.g., video calls, gaming) during network congestion, reducing latency and improving overall network performance. Note that this applies to local client traffic and VPN Client tunnel traffic, but not to traffic received when the router functions as a VPN Server. See [QoS](../../interface_guide/qos.md) for details.

=== "SQM"

    SQM (Smart Queue Management) intelligently manages your router's network traffic to minimize latency and "bufferbloat", ensuring smoother gaming and voice calls. See [SQM](../../interface_guide/sqm.md) for details.

## Security {#security}

On the left side of the web Admin Panel, go to **SECURITY**.

=== "Port Forwarding"

    Port Forwarding allows remote servers and devices on the internet to access devices on a private network. See [Port Forwarding](../../interface_guide/port_forwarding.md) for details.

=== "Admin Access"

    Admin Access allows you to configure various security settings to protect your network and router from unauthorized access. This page includes the following options:

    * Local Access Control: Manage and restrict access to the router's interface from devices connected to your local network.
    * Remote Access Control: Configure and restrict access to the router's interface from remote locations over the internet, enhancing security against external threats.
    * Open Ports on Router: Control which ports are open on the router, limiting potential vulnerabilities and unauthorized access.

    See [Admin Access](../../interface_guide/admin_access.md) for details.

=== "NAT Mode"

    NAT Mode page allows you to enable or disable Full Cone NAT and SIP ALG (Application Layer Gateway) functionality. See [NAT Mode](../../interface_guide/nat_settings.md) for details.

## Applications {#applications}

On the left side of the web Admin Panel, go to **APPLICATIONS**.

=== "Plug-ins"

    A plug-in is a software component that adds specific features or functionalities to an existing computer program, allowing for customization and enhancement of its capabilities. See [Plug-ins](../../interface_guide/plugins.md) for details.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatically detects and updates the IP address associated with a domain in real-time. It maps a domain name to your router's dynamic public IP address, so you can access your network remotely without a static IP address. See [Dynamic DNS](../../interface_guide/ddns.md) for details.

=== "Network Storage"

    Network storage refers to a centralized data storage solution that allows multiple users and devices to access and share files over a network. See [Network Storage](../../interface_guide/network_storage.md) for details.

<br>

=== "AdGuard Home"

    AdGuard Home is a network-wide ad and tracker blocking solution that acts as a DNS server to filter unwanted content across all devices connected to a home network. See [AdGuard Home](../../interface_guide/adguardhome.md) for details.

=== "Tailscale"

    Tailscale is a VPN service that allows you to access your devices and applications anywhere. See [Tailscale](../../interface_guide/tailscale.md) for details.

=== "ZeroTier"

    ZeroTier is a software-defined networking solution that enables users to create secure, virtual networks over the internet, connecting devices as if they were on the same local network. See [ZeroTier](../../interface_guide/zerotier.md) for details.

=== "Tor"

    Tor, short for The Onion Router, is a privacy-focused network that enables anonymous communication over the internet. It routes internet traffic through a series of volunteer-operated servers (nodes) to obscure the user's location and usage, making it difficult to trace online activities. See [Tor](../../interface_guide/tor.md) for details.

## System {#system}

On the left side of the web Admin Panel, go to **SYSTEM**.

=== "Overview"

    The Overview page provides a comprehensive snapshot of your router's current status and performance metrics. On this page, you can view:

    * CPU Average Load: Monitor the average load on your router's CPU, helping to assess performance and identify potential bottlenecks.
    * Memory Usage: Check how much of your router's memory is in use, aiding in the management of resources.
    * Flash Usage: View the utilization of the router's flash storage, ensuring there's sufficient space for firmware and configuration data.
    * Device Info: Access detailed information about your router's system, including uptime, hostname, model, architecture, OpenWrt version, kernel version, device ID, device MAC and device S/N.
    * External Storage: Check the status of any external storage devices connected to the router, such as USB drives or TF cards.
    
    These features provide essential insights and controls, helping you to effectively manage and monitor your router's operation. See [Overview](../../interface_guide/system_overview.md) for details.

=== "Admin Password"

    The Admin Password page enables you to manage the password for the router's administrative interface to ensure only authorized users can modify settings. See [Admin Password](../../interface_guide/admin_password.md) for details.

=== "Upgrade"

    The Upgrade page is used to update your router's firmware to the latest version, ensuring enhanced performance, security, and new features. This page offers two options for upgrading:

    * Firmware Online Upgrade: Automatically check for the latest firmware version from the manufacturer's server. You can install the latest one if available online.
    * Firmware Local Upgrade: Manually upload a firmware file from your computer to update the router, providing control over the upgrade version and timing.

    See [Upgrade](../../interface_guide/upgrade.md) for details.

<br>

=== "Scheduled Tasks"

    The Scheduled Tasks page allows you to automate various router functions based on a predefined schedule, enhancing convenience and efficiency. Key features on this page include:

    * LCD Display Schedule: Set a schedule to automatically turn the router's LCD display on or off, reducing light pollution during specific times.
    * Schedule Reboot: Configure your router to reboot automatically at specified intervals, helping to maintain optimal performance and stability.
    * Wi-Fi Status Schedule: Set a schedule to control the 6GHz / 5GHz / 2.4GHz / MLO Wi-Fi band, managing network availability and reducing power consumption.
    
    These scheduling options provide you with greater control over your router's operations, ensuring it meets your specific needs and preferences. See [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) for details.
    
=== "Display Management"

    The Display Management page offers you a full-range of functions to manage the touchscreen display and related settings.

    ‒ Wallpaper: Customize the wallpaper and wake display style.
    ‒ Brightness: Adjust the touchscreen brightness. Use the slider or enter a specific percentage to fit different lighting conditions.
    ‒ Auto Lock: Set the time delay for the screen to auto-lock when there is no activity. The range is 1 minute to 30 minutes.
    ‒ Screen Always On: Toggle this option to decide if the touchscreen stays on continuously or turns off after inactivity.
    ‒ Enable Screen Passcode: Set a passcode for the touchscreen for an extra layer of security.

    See [Display Management](../../interface_guide/display_management.md) for details.

=== "Time Zone"

    The Time Zone page allows you to set the correct time zone for your router, ensuring that all scheduled tasks, logs, and system events are accurately timestamped according to your local time. This setting is crucial for maintaining precise records and for the proper execution of time-based configurations. See [Time Zone](../../interface_guide/time_zone.md) for details.

<br>

=== "Toggle Button Settings"

    The Toggle Button Settings page allows you to configure the physical toggle button on your router, enabling you to assign specific functions to the button for quick access and control. This feature provides convenient shortcuts for common tasks and settings, enhancing the user experience and simplifying router management. See [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) for details.

=== "Reset Firmware"

    The Reset Firmware page allows you to reset your router's current firmware version to its default settings, erasing all custom configurations. This process will restore the router to the default settings of the currently installed firmware version. This can be useful for troubleshooting persistent issues or starting fresh with the current firmware's default configuration. See [Reset Firmware](../../interface_guide/reset_firmware.md) for details.

=== "Log"

    The Log page provides access to various logs that record the router's activities and events, aiding in troubleshooting and performance monitoring. This page includes:

    * System Log: Detailed logs of system-level events and activities.
    * Kernel Log: Logs related to the kernel's operations and events.
    * Crash Log: Records of system crashes and errors, useful for diagnosing critical issues.
    * Cloud Log: Logs of interactions and activities related to GoodCloud services integrated with the router.
    * Nginx Log: Logs from the Nginx web server, if used by the router, detailing web traffic and server operations.
    
    Additionally, the page features an Export Log button, allowing you to export all collected logs for technical support analysis. This function is invaluable for diagnosing complex issues and obtaining professional assistance. See [Log](../../interface_guide/log.md) for details.

=== "Advanced Settings"

    The Advanced Settings page provides access to advanced configuration options through the OpenWrt LuCI interface, allowing experienced users to fine-tune their router's settings and functionalities beyond the basic interface options. This includes detailed network configurations, firewall settings, and other advanced system customizations. See [Advanced Settings](../../interface_guide/advanced_settings.md) for details.

## Regulatory Statements {#regulatory-statements}

**Canadian Compliance Statement**

This device contains licence-exempt transmitter(s)/receiver(s) that comply with Innovation, Science and Economic Development Canada's licence-exempt RSS(s).  
Operation is subject to the following two conditions:  
(1) This device may not cause interference.  
(2) This device must accept any interference, including interference that may cause undesired operation of the device.  

**IC Statement**  
Devices shall not be used for control of or communications with unmanned aircraft systems.  
Devices shall not be used on oil platforms.  
Devices shall not be used on aircraft, except for the low-power indoor access points, indoor subordinate devices, low-power client devices, and very low-power devices operating in the 5925-6425 MHz band, that may be used on large aircraft as defined in the Canadian Aviation Regulations, while flying above 3,048 metres (10,000 feet).  
Devices shall not be used on automobiles.  
Devices shall not be used on trains.  
Devices shall not be used on maritime vessels.  
Low-power indoor access points and indoor subordinate devices shall bear a statement acknowledging the following restriction in the user manual and, where feasible, in a conspicuous location on the device: Operation shall be limited to indoor use only.

Déclaration d'IC:  
L'équipement ne doit pas être utilisé pour contrôler ou communiquer avec les systèmes d'aéronefs sans pilote.  
L'équipement ne doit pas être utilisé sur une plate-forme pétrolière.  
L'équipement ne doit pas être utilisé à bord d'un aéronef, à l'exception des points d'accès intérieurs de faible puissance, de l'équipement esclave intérieur, de l'équipement client de faible puissance et de l'équipement de très faible puissance fonctionnant dans la bande 5925 - 6425 MHz qui peuvent être utilisés sur de gros aéronefs tels que définis dans le règlement de l'aviation canadien et volant à des altitudes supérieures à 3,048 m (10,000 FT).  
L'équipement ne doit pas être utilisé dans la voiture.  
L'équipement ne doit pas être utilisé à bord du train.  
L'équipement ne doit pas être utilisé à bord des navires en mer.  
Les points d'accès intérieurs de faible consommation d'énergie et les dispositifs d'asservissement intérieurs doivent indiquer les limites suivantes dans le manuel de l'utilisateur et, si possible, à un endroit bien en vue de l'appareil: le fonctionnement doit être limité à un usage intérieur.

The functions of Wireless Access Systems including Radio Local Area Networks(WAS/RLANs) within the band 5150-5350 MHz and 5945-6425 MHz for this device are restricted to indoor use only within all European Union countries.

<br>

L'émetteur/récepteur exempt de licence contenu dans le présent appareil est conforme aux CNR d'Innovation, Sciences et Développement économique Canada applicables aux appareils radio exempts de licence.  
L'exploitation est autorisée aux deux conditions suivantes:  
(1) L'appareil ne doit pas produire de brouillage;  
(2) L'appareil doit accepter tout brouillage radioélectrique subi, même si le brouillage est susceptible d'en compromettre le fonctionnement.

This equipment complies with IC RSS-102 radiation exposure limits set forth for an uncontrolled environment.  
This equipment should be installed and operated with minimum distance 20 cm between the radiator and your body.

Cet équipement est conforme aux limites d'exposition aux radiations IC CNR-102 établies pour un environnement non contrôlé.  
Cet équipement doit être installé et utilisé avec une distance minimale de 20 cm entre le radiateur et votre corps.

<br>

The user manual for LE-LAN devices shall contain instructions related to the restrictions mentioned in the above sections, namely that:  
i. the device for operation in the band 5150-5250 MHz is only for indoor use to reduce the potential for harmful interference to co-channel mobile satellite systems;  
i. le dispositif utilisé dans la bande 5150-5250 MHz est réservé à une utilisation en intérieur afin de réduire le risque de brouillage préjudiciable aux systèmes mobiles par satellite dans le même canal.

Hereby, GL TECHNOLOGIES (HONG KONG) LIMITED declares that the radio equipment type [BE10000 Wi-Fi 7 Router, GL-BE10000] is in compliance with the essential requirements and other relevant provisions of Directive 2014/53/EU. The full text of the EU declaration of conformity is available at [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.

For EU:  
Maximum output power:  
CE: ≤20dBm EIRP (2.412GHz–2.472GHz); ≤23dBm EIRP (5.15GHz–5.35GHz); ≤30dBm EIRP (5.47GHz–5.725GHz); ≤13.98dBm EIRP (5.725GHz–5.85GHz); ≤23dBm EIRP (5.925GHz–6.425 GHz)  
