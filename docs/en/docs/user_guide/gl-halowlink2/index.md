# HaLowLink 2 User Guide {#halowlink-2-user-guide}

## Product overview {#product-overview}

HaLowLink 2 is a long-range Wi-Fi HaLow router designed for IoT connectivity across homes, farms, warehouses, and detached buildings. Based on IEEE 802.11ah, Wi-Fi HaLow operates in the sub-1 GHz band to provide longer range and better penetration through walls and other obstacles than conventional higher-frequency Wi-Fi. HaLowLink 2 combines Wi-Fi HaLow with 2.4 GHz Wi-Fi and WAN/LAN Ethernet connectivity. Use it to connect HaLow-enabled devices, or pair two units to extend your network to standard Wi-Fi and wired devices in a remote location.

![HaLowLink 2 overview](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## How to set up HaLowLink 2 {#how-to-set-up-halowlink-2}

### 1. Install the antenna {#1-install-the-antenna}

1. Attach the HaLow antenna to the antenna connector on the router.
2. Fit the router into its stand and keep the antenna upright.
3. Power on the router with a 5V/2A power adapter and wait for it to start up.

![install antenna](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Connect your device {#2-connect-your-device}

Connect your device (e.g., a computer or smartphone) to the HaLowLink 2 you are setting up using either method below.

- **Ethernet:** Connect your device to the router's **LAN** port using an Ethernet cable.
- **Wi-Fi:** On your device, go to Settings -> WLAN and find the HaLowLink 2 Wi-Fi network name (**SSID**) from the available network list. Enter the **Wi-Fi Key** to join it. You can find the default network name and password printed on the HaLowLink 2 bottom label.

!!! Tip

    Standard phones and laptops connect to HaLowLink 2 through its 2.4 GHz Wi-Fi or LAN port. If you want to connect to its Sub-1 GHz Wi-Fi HaLow network, a HaLow-enabled device is required.

### 3. Log in to web Admin Panel {#3-log-in-to-web-admin-panel}

Open a web browser on your connected device and enter [http://192.168.8.1](http://192.168.8.1) in the address bar. Follow the on-screen instructions to set an admin password, set up your Wi-Fi networks and complete initial setup.

![web login 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Set up your admin password)</small>

![web login 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Set up your Wi-Fi networks)</small>

### 4. Router internet setup {#4-router-internet-setup}

Connect your HaLowLink 2 router to the Internet via Ethernet or Repeater connection. If you want to use the Multi-WAN feature for Internet failover or load balance, set up both Ethernet and Repeater connections.

=== "Ethernet"

    1. Connect the **WAN** port of HaLowLink 2 to a modem or an upstream router using an Ethernet cable.
    2. If the connection is active, the Status LED indicator on the HaLowLink 2 unit turns solid green.
    3. Log in to your HaLowLink 2 web Admin Panel and go to **INTERNET** -> **Ethernet** section. If the connection is active, the Ethernet details such as IP address, Gateway will be displayed here.

=== "Repeater"

    1. Log in to your HaLowLink 2 web Admin Panel and go to **INTERNET** -> **Repeater** section. 
    2. Click **Connect** and scan for nearby Wi-Fi networks.
    3. Select your upstream router's Wi-Fi from the available network list, enter the correct password and connect.
    4. If the connection is active, the Status LED indicator on the HaLowLink 2 unit turns solid green, and the Repeater details such as IP address, Gateway will be displayed on the INTERNET page.

### 5. Connect to HaLowLink 2 {#5-connect-to-halowlink-2}

Connect your camera, sensor, computer, or other device to the HaLowLink 2 over an **Ethernet cable**, **2.4 GHz Wi-Fi** or **HaLow Sub-1 GHz Wi-Fi**.

Check that the connected devices can access the network. If the HaLow link is weak or unstable, move the device closer and keep them away from large obstructions and metal cabinets.

*Wi-Fi HaLow range can reach up to 1 km (0.6 miles), depending on obstacles, interference, and the installation environment.*

## Using a single unit to extend coverage {#using-a-single-unit-to-extend-coverage}

If your existing main router does not support Sub-1 GHz Wi-Fi, its range may be too limited to reach distant IoT devices. Add a HaLowLink 2 router to extend coverage over long distances with its Sub-1 GHz (HaLow) radio, which reaches up to 1 km (0.6 miles), keeping remote cameras, sensors, and other smart devices connected.

![topology 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

As shown above, **HaLowLink 2** `192.168.20.0/24` connects to a main router **GL-BE9300 Flint 3** `192.168.8.0/24` in the upstream through an Ethernet cable or Wi-Fi (i.e., set it as a repeater). As a result, devices such as cameras and sensors can still connect to Wi-Fi either over 2.4 GHz or Sub-1 GHz, even if they are located far away.

## Using two units for further distance {#using-two-units-for-further-distance}

If your cameras, sensors, and other IoT devices are located too far from your main property, you can deploy a pair of HaLowLink 2 units. The Main unit connects to the Internet via Ethernet, while the Remote unit links back over a long-range Sub-1 GHz (HaLow) Wi-Fi connection—up to 1 km*—and provides 2.4 GHz Wi-Fi for the remote site.

![topology 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*Wi-Fi HaLow range can reach up to 1 km (0.6 miles), depending on obstacles, interference, and the installation environment.*

!!! note "Check for subnet conflicts"

    When using two HaLowLink 2 units, make sure your upstream router (if any), HaLowLink 2 main unit, and HaLowLink 2 remote unit use separate LAN subnets. If a unit reports a conflict, open **NETWORK** -> **Subnet** on that unit, click **Edit** under **Main Network**, and change **Router IP Address** to an unused subnet.
    
    For example, change the default IP `192.168.8.1` to `192.168.20.1` only if the `192.168.20.0/24` subnet is not already used by another router in this setup. Apply the change, reconnect your device, and log in at the new address. Use that address for subsequent setup steps.

## Local camera access {#local-camera-access}

This section describes how to reach a camera connected to the HaLowLink 2 router from an NVR or PC on the main router's LAN. Choose one of the methods below.

![topology 3](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Before you begin {#before-you-begin}

- Log in to both the main router and the HaLowLink 2 router.
- Record the WAN IP address of the HaLowLink 2 as assigned by the main router. You may need it later in the setup.
- Record the camera's MAC address and current IP address.
- Confirm the ports the camera uses. The table below lists the common set.

    | Port | Protocol | Purpose |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | RTSP video stream |
    | 80 / 8080 | TCP | HTTP / ONVIF control |
    | 8000 | TCP | Vendor streaming (model-dependent) |
    | 3702 | UDP | ONVIF WS-Discovery (multicast `239.255.255.250`) |

### Method 1. Access Point mode {#method-1-access-point-mode}

In this setup, the HaLowLink 2 router acts as an Access Point that disables its NAT and DHCP functionality, and the main router does the NAT and serves as the DHCP server. All devices connected to both the main router and HaLowLink 2 receive addresses from the main router and share one subnet.

**Note**: After switching to Access Point mode, the HaLowLink 2 web Admin Panel will be unavailable through its original LAN IP address. Instead, you need to log in to the upstream router to find the IP address it assigns to the HaLowLink 2, then use this IP address to access the latter's web Admin Panel. If you do not have access to the upstream router, press and hold the Reset button on your HaLowLink 2 for **4 seconds** to revert it to the default Router mode.

Follow the steps below to set the HaLowLink 2 as an Access Point.

1. Connect a LAN port of the main router to the WAN port of the HaLowLink 2 using an Ethernet cable. Leave the HaLow router's LAN port unconnected.

2. Log in to the HaLowLink 2 web Admin Panel and go to **NETWORK** -> **Network Mode**. Select the **Access Point** mode and click **Apply**.

3. Log in to the main router and create a DHCP reservation for the remote camera. Assign it a static IP address in the main subnet, such as `192.168.8.100`, to avoid IP changes in case of router or camera restarts.

4. Add the camera to the NVR, either automatically by discovery or manually by IP address.

**Note:** This method preserves ONVIF and mDNS auto-discovery, because all devices remain in the same broadcast domain.

### Method 2. Double NAT with Port Forwarding {#method-2-double-nat-with-port-forwarding}

Use this method if you want to keep the HaLowLink 2 separate subnet, for example to isolate broadcast traffic.

Both HaLowLink 2 and the main router retain their NAT and DHCP functionality, resulting in double NAT in this network setup.

1. Connect a LAN port of the main router to the WAN port of the HaLowLink 2 using an Ethernet cable. Leave the HaLow router's LAN port unconnected.
    
    If you prefer a Wi-Fi link between the main router and the HaLowLink 2, set up the HaLowLink 2 as a repeater.

2. Log in to the HaLowLink 2 web Admin Panel and go to **NETWORK** -> **Subnet**. Click **Edit** under **Main Network**, and locate **Address Reservation**.

3. Create a DHCP reservation for the camera and assign it a static IP address, such as `192.168.20.100`, to avoid IP changes in case of router or camera restarts.

4. Open **SECURITY** -> **Port Forwarding**. Create port forwarding rules for each port the NVR needs.
    
    For example, forward `HaLowLink 2's WAN IP:554` to `Camera's IP:554`. Repeat for the HTTP, ONVIF, and vendor streaming ports. Do not forward camera ports to the internet.

5. In the NVR, add the camera manually using the forwarded address, for example `rtsp://HaLowLink 2's WAN IP:554/...`.

### Verify connection {#verify-connection}

If you use method 1, `ping <camera-ip>` from the NVR or PC connected to the main router.

If you use method 2, test the forwarded RTSP port from the NVR or PC connected to the main router, for example `nc -vz <halowlink2-wan-ip> 554`. Open the forwarded RTSP URL in VLC to confirm the stream plays.

## Internet {#internet}

The following sections describe each menu in the left navigation bar of the HaLowLink 2 web Admin Panel.

On the left side of the web Admin Panel, go to **INTERNET**.

This page displays your router's internet connection status, Wi-Fi status, and the number of connected devices. It also allows you to configure two internet connections: Ethernet and Repeater. You can use the Setup Wizard to guide you through configuring internet access. See [Internet](../../interface_guide/internet.md) for details.

## Wireless {#wireless}

On the left side of the web Admin Panel, go to **WIRELESS**.

The Wireless page allows you to configure various Wi-Fi networks, including Main network, HaLow network (Sub-1 GHz), Guest network, and IoT network. The supported Wi-Fi bands vary by model. See [Wireless](../../interface_guide/wireless.md) for details.

## Clients {#clients}

On the left side of the web Admin Panel, go to **CLIENTS**.

The Clients page displays information about connected devices. For each client, it shows the name, IP and MAC addresses, download and upload speeds, total traffic, and provides the ability to block the client or perform other actions. See [Clients](../../interface_guide/clients.md) for details.

## Cloud Services {#cloud-services}

On the left side of the web Admin Panel, go to **CLOUD SERVICES**.

=== "GL.iNet Account"

    The GL.iNet Account allows you to connect and manage your devices and cloud services. You can access both GoodCloud and the glinet App seamlessly, ensuring a secure and improved experience. This provides you a more convenient way to manage your network from anywhere, at any time. See [GL.iNet Account](../../interface_guide/glinet_account.md) for details.

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} provides an easy and simple way to remotely access and manage GL.iNet routers. See [GoodCloud](../../interface_guide/cloud.md) for details.

## VPN {#vpn}

On the left side of the web Admin Panel, go to **VPN**.

A VPN (virtual private network) creates a secure, encrypted tunnel between your device and the VPN server. It provides an additional layer of privacy and security for the VPN client, and allows you to access a remote network on the VPN server side.

Click the following tabs to learn VPN features on GL.iNet routers.

=== "VPN Dashboard"

    The VPN Dashboard displays VPN connection details, such as routing rules, connected server, traffic statistics, client virtual IP, and connection log, and allows users to configure advanced settings such as the VPN Kill Switch, IP Masquerading, and MTU. See [VPN Dashboard](../../interface_guide/vpn_dashboard.md) for details.

=== "VPN Client Profile"

    The VPN Client Profile page provides a more streamlined management for VPN client connection. It allows you to log in to some integrated VPN services and download their profiles easily for VPN connection, or manually upload your configuration files exported from other VPN provider's website. See [VPN Client Profile](../../interface_guide/vpn_client_profile.md) for details.

    - To set your router as an OpenVPN client, see [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - To set your router as a WireGuard client, see [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server" 

    OpenVPN is an open-source VPN protocol that uses virtual private network techniques to establish secure site-to-site or point-to-point connections.
    
    HaLowLink 2 (and other GL.iNet routers) support the OpenVPN protocol and can be set as an OpenVPN server. See [OpenVPN Server](../../interface_guide/openvpn_server.md) for details.

=== "WireGuard Server"
    
    WireGuard® is an extremely simple yet fast and modern VPN that utilizes state-of-the-art cryptography. It aims to be faster, simpler, leaner, and more useful than IPSec, while avoiding the massive headache.
    
    HaLowLink 2 (and other GL.iNet routers) support the WireGuard protocol and can be set as a WireGuard server. See [WireGuard Server](../../interface_guide/wireguard_server.md) for details.

## Network {#network}

On the left side of the web Admin Panel, go to **NETWORK**.

=== "Multi-WAN"

    Multi-WAN allows you to configure Ethernet and Repeater internet connections. In Failover mode, if the active connection fails, the router automatically switches to the other available connection. See [Multi-WAN](../../interface_guide/multi-wan.md) for details.

=== "Subnet"

    The Subnet page provides centralized configuration and management of the Main Network, Guest Network, IoT Network, and custom VLAN Networks. You can create and manage multiple subnets to isolate different types of devices or traffic. See [Subnet](../../interface_guide/subnet.md) for details. 

=== "Ethernet Port"

    The Ethernet Port page displays all of the router's interfaces. You can view the connection status of each interface, manage Ethernet port roles (WAN or LAN), and view port details such as MAC address, negotiated speed, and current link status. Additionally, you can assign physical interfaces to any subnets you have created. See [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md) for details.

=== "DNS"

    The DNS page allows you to set custom DNS servers, enable DNS rebinding attack protection, override the DNS settings of all clients, and allow custom DNS to override VPN DNS. You can use DNS servers automatically obtained from upstream devices or manually specify custom DNS servers. See [DNS](../../interface_guide/dns.md) for details.

<br>

=== "IPv6"

    IPv6, or Internet Protocol version 6, is the most recent version of the Internet Protocol designed to replace IPv4. It provides a vastly larger address space, allowing for a virtually unlimited number of unique IP addresses, which is essential for accommodating the growing number of devices connected to the internet. See [IPV6](../../interface_guide/ipv6.md) for details.

=== "IGMP Snooping"

    IGMP snooping is a network optimization technique used in Ethernet switches to manage and control multicast traffic. See [IGMP Snooping](../../interface_guide/igmp_snooping.md) for details.

=== "Network Mode"

    Network mode refers to the configuration settings that determine how a device connects to a network and communicates with other devices. See [Network Mode](../../interface_guide/network_mode.md) for details.

=== "Network Acceleration"

    Network acceleration can reduce CPU load and speed up traffic packet forwarding. See [Network Acceleration](../../interface_guide/network_acceleration.md) for details.

## Flow Control {#flow-control}

On the left side of the web Admin Panel, go to **FLOW CONTROL**. You can enable Parental Control in here.

It allows you to set the internet-blocking time for your child's commonly used devices (e.g., smartphones and tablets), as well as to block inappropriate apps and websites, safeguarding your child's sleep quality and online environment. See [Parental Control](../../interface_guide/parental_control_v4.9.md) for details.

## Security {#security}

On the left side of the web Admin Panel, go to **SECURITY**.

=== "Port Forwarding"

    Port forwarding allows remote servers and devices on the internet to access devices on a private network. See [Port Forwarding](../../interface_guide/port_forwarding.md) for details.

=== "Admin Access"

    Admin Access allows you to configure various security settings to protect your network and router from unauthorized access. This page includes the following options:

    * Local Access Control: Manage and restrict access to the router's interface from devices connected to your local network.
    * Remote Access Control: Configure and restrict access to the router's interface from remote locations over the internet, enhancing security against external threats.
    * Open Ports on Router: Control which ports are open on the router, limiting potential vulnerabilities and unauthorized access.

    See [Admin Access](../../interface_guide/admin_access.md) for details.

=== "NAT Mode"

    The NAT Mode page allows you to enable or disable Full Cone NAT and SIP ALG functionality. See [NAT Mode](../../interface_guide/nat_settings.md) for details.

## Applications {#applications}

On the left side of the web Admin Panel, go to **APPLICATIONS**.

=== "Plug-ins"

    A plug-in is a software component that adds specific features or functionalities to an existing computer program, allowing for customization and enhancement of its capabilities. See [Plug-ins](../../interface_guide/plugins.md) for details.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatically detects and updates the IP address associated with a domain in real-time. It maps a domain name to your router's dynamic public IP address, so you can access your network remotely without a static IP address. See [Dynamic DNS](../../interface_guide/ddns.md) for details. 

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
    
    These features provide essential insights and controls, helping you to effectively manage and monitor your router's operation. See [Overview](../../interface_guide/system_overview.md) for detail.

=== "Admin Password"

    The Admin Password page enables you to manage the password for the router's administrative interface to ensure only authorized users can modify settings. See [Admin Password](../../interface_guide/admin_password.md) for details.

=== "Upgrade"

    The Upgrade page is used to update your router's firmware to the latest version, ensuring enhanced performance, security, and new features. This page offers two options for upgrading:

    * Firmware Online Upgrade: Automatically check for the latest firmware version from the manufacturer's server. You can install the latest one if available online.
    * Firmware Local Upgrade: Manually upload a firmware file from your computer to update the router, providing control over the upgrade version and timing.

    These options allow you to keep your router up-to-date with the latest improvements and fixes. See [Upgrade](../../interface_guide/upgrade.md) for details.

=== "Scheduled Tasks"

    The Scheduled Tasks page allows you to automate various router functions based on a predefined schedule, enhancing convenience and efficiency. Key features on this page include:

    * LED Display Schedule: Set a schedule to automatically turn the router's LED lights on or off, reducing light pollution during specific times.
    * Schedule Reboot: Configure your router to reboot automatically at specified intervals, helping to maintain optimal performance and stability.
    * Wi-Fi Status Schedule: Set a schedule to control the 2.4GHz Wi-Fi for better network availability and power consumption.
    
    These scheduling options provide you with greater control over your router's operations, ensuring it meets your specific needs and preferences. See [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) for details.

<br>

=== "Time Zone"

    The Time Zone page allows you to set the correct time zone for your router, ensuring that all scheduled tasks, logs, and system events are accurately timestamped according to your local time. This setting is crucial for maintaining precise records and for the proper execution of time-based configurations. See [Time Zone](../../interface_guide/time_zone.md) for details.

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

**FCC ID: 2A740-F24F90**

1. This device complies with Part 15 of the FCC Rules. Operation is subject to the following two conditions:  
   (1) This device may not cause harmful interference, and  
   (2) This device must accept any interference received, including interference that may cause undesired operation.

2. Changes or modifications not expressly approved by the party responsible for compliance could void the user's authority to operate the equipment.

3. Note: This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to Part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference in a residential installation. This equipment generates, uses and can radiate radio frequency energy and, if not installed and used in accordance with the instructions, may cause harmful interference to radio communications. However, there is no guarantee that interference will not occur in a particular installation. If this equipment does cause harmful interference to radio or television reception, which can be determined by turning the equipment off and on, the user is encouraged to try to correct the interference by one or more of the following measures:

    - Reorient or relocate the receiving antenna.
    - Increase the separation between the equipment and receiver.
    - Connect the equipment into an outlet on a circuit different from that to which the receiver is connected.
    - Consult the dealer or an experienced radio/TV technician for help with important announcements.

**FCC Radiation Exposure Statement**  
This equipment complies with FCC radiation exposure limits set forth for an uncontrolled environment. This equipment should be installed and operated with a minimum distance of 20 cm between the radiator and your body. This transmitter must not be co-located or operating in conjunction with any other antenna or transmitter.

This device contains licence-exempt transmitter(s)/receiver(s) that comply with Innovation, Science and Economic Development Canada's licence-exempt RSS(s). Operation is subject to the following two conditions:  
(1) This device may not cause interference;  
(2) This device must accept any interference, including interference that may cause undesired operation of the device.

L'émetteur/récepteur exempt de licence contenu dans le présent appareil est conforme aux CNR d'Innovation, Sciences et Développement économique Canada applicables aux appareils radio exempts de licence. L'exploitation est autorisée aux
deux conditions suivantes:  
(1) L'appareil ne doit pas produire de brouillage;  
(2) L'appareil doit accepter tout brouillage radioélectrique subi, même si le brouillage est susceptible d'en compromettre le fonctionnement.

This equipment complies with IC RSS-102 radiation exposure limits set forth for an uncontrolled environment. This equipment should be installed and operated with minimum distance of 20 cm between the radiator and your body.

Cet équipement est conforme aux limites d'exposition aux radiations IC CNR-102 établis pour un environnement non contrôlé. Cet équipement doit être installé et utilisé avec une distance minimale de 20 cm entre le radiateur et votre corps.

Hereby, Morse Micro PTY. LTD. declares that the radio equipment type [Wi-Fi HaLow Router, HaLowLink 2] is in compliance with the essential requirements and other relevant provisions of Directive 2014/53/EU. The full text of the EU declaration of conformity is available at [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.

Maximum output power:  
CE: ≤20 dBm EIRP (2.412GHz-2.472GHz); ≤13.69 dBm ERP (863.5MHz-867.5MHz);