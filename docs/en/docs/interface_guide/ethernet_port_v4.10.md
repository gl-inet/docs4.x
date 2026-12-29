# Ethernet Port {#ethernet-port}

**Note**: The content on this page applies to firmware v4.10 and later. If your device is running a different firmware version, use the selector below to switch to the corresponding guide.

<div class="gl-link-select" data-label="Firmware version" data-placeholder="Firmware v4.10 and later" markdown="1">

- [Firmware v4.9 and earlier](ethernet_port.md)

</div>

---

On the left side of the web Admin Panel, go to **NETWORK** -> **Ethernet Port**.

This page displays all router interfaces. You can view the connection status of each interface, manage Ethernet port roles (WAN or LAN), and view port details such as MAC address and negotiated speed. Additionally, you can assign physical interfaces to any subnets you have created.

The following example uses Slate 7 (GL-BE3600). The available ports may vary by model.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: When the port icon is highlighted in blue, the physical link is active.

- **Link Down**: When the port icon is gray, the physical link is inactive.

- **Speed**: Negotiated transmission rate of the Ethernet port.

- **MAC**: MAC address of the port.

- **VLAN Mode**: The working mode of LAN ports can be set to either Standard or Multiple VLANs Mode.

- **Native Network**:  Default untagged subnet assigned to the LAN port.

- **Allowed VLANs**: Specifies tagged VLANs permitted to pass through this port under Multiple VLANs Mode.

- **Settings**: Click to access the configuration page for each individual port.

## WAN {#wan}

This section displays the Port Mode (WAN or LAN), MAC address, and negotiated rate.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: The current operating mode of the physical WAN port. You can set it to LAN as needed.

- **MAC Mode**: Defaults to Factory Mode. You can switch it to Clone Mode or Random Mode.

- **MAC Address**: The MAC address of the WAN interface.

- **Negotiated Network Port Rate**: The negotiated link speed of the WAN interface, displayed only when a valid link is detected.

## LAN {#lan}

This section allows you to view the LAN port's negotiated link speed and configure its VLAN mode and network assignments.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: Specifies the operating role of the physical LAN port. The default is **LAN**.

    On supported models, a designated LAN port can be configured as a secondary WAN port. See [Dual-Ethernet WAN](#dual-ethernet-wan) for details.

- **Negotiated Network Port Rate**: The negotiated link speed of the LAN interface, displayed only when a valid link is detected.

- **Mode**: You can choose between two VLAN modes (**Standard Mode** and **Multiple VLANs Mode**) as needed. See below for details.

    ??? "Standard Mode"

        Standard Mode allows a port to carry untagged traffic for a single VLAN and is typically used to connect end devices, such as computers, printers, and IP cameras.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: Specifies the network to which untagged traffic received on this port is assigned. Traffic belonging to the selected VLAN is sent through this port without VLAN tags. You can select a network for this port from the drop-down list, either one of the default networks (`main (1)`, `guest (9)`, or `iot (10)`) or a subnet you have created.

            For example, if you select `guest (9)` as the Native Network for this LAN port and connect a computer to it, untagged traffic received from the computer will be assigned to `VLAN 9`. The computer will join the Guest Network and follow that network's access control rules.

    ??? "Multiple VLANs Mode"

        Multiple VLANs Mode allows a port to carry tagged traffic for multiple VLANs and, optionally, untagged traffic for a native network. It is typically used to connect VLAN-capable switches or access points.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: Specifies the default network for untagged traffic on this port. You can select a network from the drop-down list or choose **Drop Untagged Packets** to discard all incoming traffic without VLAN tags.

        - **Allowed Tagged Networks**: Specifies the VLANs allowed to pass through this port in tagged mode. You can select VLAN networks from the list, and only matching traffic will be forwarded.

            For example, set Native Network to `main (1)` and select `guest (9)` and `iot (10)` under Allowed Tagged Networks. The port will carry untagged traffic for the Main Network and tagged traffic for the Guest and IoT networks through a single Ethernet cable.

## Dual-Ethernet WAN {#dual-ethernet-wan}

The Dual-Ethernet WAN feature lets you switch a default LAN Ethernet port to a secondary WAN port for dual Ethernet internet access, providing reliable backup connectivity and supporting bandwidth aggregation (where compatible) for bandwidth-heavy workloads. It also lets you connect to two independent networks (e.g., work and personal) simultaneously, enhancing flexibility without extra hardware.

??? "Supported Models"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **Note**: GL-E5800 (Mudi 7) is equipped with one Ethernet port (default LAN, can be switched to WAN) and an **OTG-enabled USB-C port**. To add a second Ethernet port for Dual-Ethernet WAN, please connect a separately sold USB‑C‑to‑Ethernet adapter to the USB‑C port.

??? "Unsupported Models"
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

Follow the steps below to switch a LAN port to a WAN port, using the Slate 7 (GL-BE3600) as an example.

1. On the **Ethernet Port** page, click **Settings** for the LAN port you want to configure.

    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    Then, switch the port role to **WAN** and click **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2.  You can return to the Ethernet Port page to verify that the port role has switched to WAN.
   
    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. The selected port will now operate as a WAN port. You may proceed to configure Multi-WAN [here](multi-wan.md).

## VLAN {#vlan}

### What is VLAN? {#what-is-vlan}

VLAN (Virtual Local Area Network) is a technology that divides a physical network into multiple logical networks. It helps separate traffic from different groups of devices and allows you to manage their network access permissions independently.

Devices connected to the same switch can be assigned to different VLANs. Devices in the same VLAN can normally communicate directly, while different VLANs are isolated at Layer 2. Communication between VLANs requires Layer 3 routing and must be permitted by the applicable firewall or access control rules.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### VLAN Use Cases {#vlan-use-cases}

VLANs are recommended in the following scenarios:

- **Separate office and guest networks**: Assign office and guest devices to different VLANs. Allow guests to access the Internet while using access control rules to restrict their access to internal resources, such as office computers and NAS devices.

- **Manage IoT devices separately**: Place cameras, smart home devices, and other IoT devices on a separate network with their own access permissions.

- **Carry multiple networks over one Ethernet cable**: Connect a VLAN-capable switch or AP to carry office, guest, and other networks over a single cable, reducing cabling.

### VLAN ID vs. VLAN Tag {#vlan-id-vs-vlan-tag}

Network devices use **VLAN IDs** to distinguish VLANs and **VLAN Tags** to carry VLAN information in Ethernet frames.

- **VLAN ID** is a numeric identifier for a VLAN, ranging from **1** to **4094**, such as `VLAN 8` or `VLAN 20`.

- **VLAN Tag** is a field inserted into an Ethernet frame that carries the VLAN ID, enabling network devices to determine the VLAN membership of the traffic.

Traffic can be **untagged** or **tagged**, depending on whether it carries a VLAN tag:

- **Untagged traffic**: Traffic without a VLAN tag. End devices, such as computers and printers, typically send untagged traffic. The receiving port assigns it to a VLAN based on the port’s configuration. For example, setting a port's Native Network to a network with VLAN ID 20 assigns incoming untagged traffic to `VLAN 20`.

- **Tagged traffic**: Traffic that carries a VLAN tag. It is commonly used on links between routers, switches, or APs to carry multiple VLANs over a single Ethernet cable. The VLAN ID in each tag distinguishes the traffic, and the connected devices must be configured to handle the corresponding VLANs.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
