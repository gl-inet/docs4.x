# Velica 7 Mesh Node (GL-VB3600BE) User Guide {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Product overview {#product-overview}

Velica 7 Mesh Node (GL-VB3600BE) is a dual-band Wi-Fi 7 add-on for the Velica 7 Mesh Hub (GL-VB7200BE) or any compatible GL.iNet router that supports the Mesh feature. Available separately, it lets you expand an existing network when you need Wi-Fi coverage in more rooms or on another floor. Each Node delivers combined Wi-Fi speeds of up to 3.6 Gbps and includes two 2.5GbE Ethernet ports for wired backhaul or client connections. It supports wired or wireless backhaul and syncs the main router's Wi-Fi name and password after joining the Mesh network.

![gl-vb3600be interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## How to set up Velica 7 Node {#how-to-set-up-velica-7-node}

> **Using the Velica 7 Mesh System kit?** Its Hub and two included Nodes are factory-paired. Follow [Set up the Mesh System](../gl-vb7200be/index.md#set-up-the-mesh-system) for first-time setup.

The following steps apply to the case that you need to add a separately purchased Node to your main router's network. The main router can be the Velica 7 Mesh Hub, or any compatible GL.iNet router that supports the Mesh feature.

### Before you begin {#before-you-begin}

1. Make sure the main router is powered on, has completed initial setup, and is connected to the internet.
2. Place the Node near the main router for pairing.
3. Power on the Node using the included **5V/3A** USB-C power adapter.
4. Wait until the Node's status LED **slowly blinks blue**, indicating that it is ready to pair.

### Start pairing {#start-pairing}

Choose one of the following methods to pair your Node with the main router.

??? note "Method 1: Using the Mesh buttons"

    This method applies only when your main router is the Velica 7 Mesh Hub (GL-VB7200BE).

    1. Press the **Mesh** button once on the GL-VB7200BE Hub to initiate pairing. The Hub stays in pairing mode for 2 minutes.
    2. Press the **Mesh** button once on the GL-VB3600BE Node within 2 minutes to initiate pairing.
    3. Keep both devices powered on and close to each other. Wait for the Node to join the Mesh network and synchronize the Hub's Wi-Fi settings.
    4. Check the Hub's touchscreen or open the **MESH** page in the web Admin Panel to confirm that the Node is online.

??? note "Method 2: Scan from the main router"

    1. Connect a device (e.g., computer, laptop or smartphone) to the main router's network.
    2. On your connected device, open a web browser and enter the main router's admin address, [http://192.168.8.1](http://192.168.8.1) by default. Log in with the admin password. If you have changed its address, use the updated address.
    3. After logging in, go to the **MESH** page. Select the mode as **Main Router** and click **Start Scanning**.

        ![wifi scan 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Select your GL-VB3600BE Node and click **Add**.
        
        ![wifi scan 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Wait for the Node to join and synchronize its configuration. Once your Node is added to the main router's network, it appears online in the Mesh topology, as shown below.

        ![mesh topology](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Optional) If you need to add more GL-VB3600BE Nodes, click the **Add** button and select **Wi-Fi Scan** to start scanning.

        ![add node](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Method 3: Wired Backhaul"

    In the main router's web Admin Panel, go to **MESH** and select **Main Router** if that mode is not already active. Connect one of the main router's LAN ports to either of the Node's two Ethernet ports using a Cat6/Cat6A or higher-grade cable. Wait for configuration synchronization and check the Mesh topology in the main router's web Admin Panel.
    
    The remaining port can connect a wired client.

> **Node not found?** Make sure it is near the main router and slowly blinking blue, then scan again. 

> If it is solid blue or rapidly blinking blue, wait for startup, pairing, or a firmware update to finish. 

> If it was paired with another router, press and hold the **Reset** button at the Node's bottom for **10 seconds** when it is powered on. This clears all data, including its pairing information. Wait until it slowly blinks blue, then try adding it again.

### Place the Node {#place-the-node}

Once pairing is complete, move the Node to the area where you need more coverage. For wireless backhaul, keep it within the existing Mesh network's Wi-Fi range and move it closer to the main router if the connection is weak. For wired backhaul, reconnect the Ethernet cable to a LAN connection back to the main router. Reconnect the Node to power and confirm that it comes back online.

After joining, the Node uses the same Wi-Fi name and password as the main router. Connect your devices to the existing network to enjoy the whole-home Mesh network.

## Manage your Node {#manage-your-node}

On a device connected to the Mesh network, log in to the main router's web Admin Panel. Open the **MESH** page to view the Node's online status, backhaul method, and connection quality.

![manage node 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Click a Mesh Node on the topology to view the Node details and perform available management actions.

![manage node 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}

## Regulatory Statements {#regulatory-statements}

**FCC Compliance Statement**

1. This device complies with Part 15 of the FCC Rules. Operation is subject to the following two conditions:  
(1) This device may not cause harmful interference, and  
(2) This device must accept any interference received, including interference that may cause undesired operation.

2. Changes or modifications not expressly approved by the party responsible for compliance could void the user's authority to operate the equipment.

3. **Note**: This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference in a residential installation. This equipment generates, uses, and can radiate radio frequency energy and, if not installed and used in accordance with the instructions, may cause harmful interference to radio communications. However, there is no guarantee that interference will not occur in a particular installation. If this equipment does cause harmful interference to radio or television reception, which can be determined by turning the equipment off and on, the user is encouraged to try to correct the interference by one or more of the following measures:  
    - Reorient or relocate the receiving antenna.  
    - Increase the separation between the equipment and receiver.  
    - Connect the equipment into an outlet on a circuit different from that to which the receiver is connected.  
    - Consult the dealer or an experienced radio/TV technician for help.

**FCC Radiation Exposure Statement**

This equipment complies with FCC radiation exposure limits set forth for an uncontrolled environment. This equipment should be installed and operated with a minimum distance of 30 cm between the radiator and your body. This transmitter must not be co-located or operating in conjunction with any other antenna or transmitter.

Hereby, GL TECHNOLOGIES (HONG KONG) LIMITED declares that the radio equipment type [Velica 7 Mesh Node, GL-VB3600BE] is in compliance with the essential requirements and other relevant provisions of Directive 2014/53/EU. The full text of the EU declaration of conformity is available at [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.

For EU:  
Maximum output power:  
CE: ≤20dBm EIRP (2.412GHz–2.472GHz); ≤23dBm EIRP(5.15GHz–5.35GHz);  
≤30dBm EIRP(5.47GHz–5.725GHz); ≤13.98dBm(5.725GHz–5.85GHz);

**IC Compliance Statements**

This device contains licence-exempt transmitter(s)/receiver(s) that comply with Innovation, Science and Economic Development Canada's licence-exempt RSS(s). Operation is subject to the following two conditions:  
(1) This device may not cause interference.  
(2) This device must accept any interference, including interference that may cause undesired operation of the device.

The device for operation in the band 5150–5250 MHz is only for indoor use to reduce the potential for harmful interference to co-channel mobile satellite systems.

RF Exposure Compliance  
This equipment complies with IC RSS-102 radiation exposure limits set forth for an uncontrolled environment. This equipment should be installed and operated with minimum distance 30 cm between the radiator and your body. This transmitter must not be co-located or operating in conjunction with any other antenna or transmitter.

**CE Statement**

Wireless Access Systems including Radio Local Area Networks (WAS/RLANs) within the band 5150–5250 MHz for this device are restricted to indoor use only within all European Union countries.