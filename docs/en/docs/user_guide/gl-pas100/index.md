# PAS100 (GL-PAS100) User Guide {#pas100-gl-pas100-user-guide}

## Product overview {#product-overview}

PAS100 (GL-PAS100) is a private access dongle that provides remote access to your home or office network. It connects via Ethernet or Wi-Fi without requiring you to replace your router. The built-in touchscreen lets you configure the device and generate an Access Code without a web portal. When away, use the GoodPAS App to establish an encrypted connection to PAS100. You can then access files, internal web pages, NAS devices, and other resources normally available only on your home or office network.

![gl-pas100 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Package contents {#package-contents}

The package includes:

- 1 x PAS100 (GL-PAS100)
- 1 x User manual
- 1 x Thank you card
- 1 x Ethernet cable
- 1 x Power cable
- 1 x Power adapter
- 1 x Converter (Based on your shipping country)

## Touchscreen {#touchscreen}

| Screen Display                    | Description         |
| :-------------------------------- | :------------------ |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Starting up** |
| ![set up a screen lock passcode](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Set up a screen lock passcode**<br>Set a screen lock passcode for your PAS100 to protect your privacy. |
| ![set up network](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Network connection**<br>Set up an Internet connection via Ethernet or Wi-Fi. |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Home screen**<br>**Account**: Generate a binding code to bind PAS100 to your account for remote management via the GoodPAS App.<br>**Device**: Generate an Access Code for remote access and manage connected clients.<br>**Settings**: Manage the touchscreen passcode, firmware updates, and network settings.|
|![Basic settings](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Basic settings**<br>**Passcode**: Enable or disable the touchscreen lock, or change its passcode.<br>**Update**: Update the device firmware.<br>**Network**: Configure Internet connections and failover settings.|
| ![network settings](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Network settings**<br>**Ethernet**: Configure the wired network connection.<br>**Wi-Fi**: Connect to a Wi-Fi network.<br>**Failover**: When enabled, automatically switch to Wi-Fi if the Ethernet link is disconnected. |

## How to connect to PAS100 {#how-to-connect-to-pas100}

### 1. Power on {#1-power-on}

Put the two-piece power adapter together. Connect it to your PAS100 and plug it into an outlet. PAS100 will start up automatically.
    
### 2. Connect to the Internet {#2-connect-to-the-internet}

Set up an Internet connection for PAS100 via Ethernet or Wi-Fi.

- Ethernet

    Use an Ethernet cable to connect PAS100's Ethernet port to a router, network switch, or wall Ethernet jack that provides Internet access.

- Wi-Fi

    Tap the Wi-Fi icon on the touchscreen to scan for available networks. Select the network you want to connect to, enter its password, and tap **Apply**.

Once PAS100 connects to the network, its touchscreen will display "IP Obtained".

### 3. Set a screen lock passcode {#3-set-a-screen-lock-passcode}

For security, follow the on-screen prompt to set a touchscreen lock passcode for your PAS100. You can go to **Settings** -> **Passcode** to enable, disable, or change the passcode.

### 4. Download and install the GoodPAS App {#4-download-and-install-the-goodpas-app}

The GoodPAS App is available for Windows, macOS, Android, and iOS. You can scan the QR code on the touchscreen or visit the [GoodPAS App download page](https://www.gl-inet.com/pages/app-pas){target="_blank"} to download and install the app on your devices, such as phones or computers.

![download app](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

### 5. Set up remote access {#5-set-up-remote-access}

Follow the steps below to set up remote access. This example uses a laptop.

1. Tap the **Device** icon on your PAS100's touchscreen to generate an Access Code, as shown below.

    ![generate access code](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Note**: The Access Code is valid for **30** minutes. If it expires, you need to generate a new Access Code to connect.

2. Open the GoodPAS App on your laptop and enter the Access Code. The app will then connect to PAS100 automatically. If you are using the GoodPAS mobile app, you can also scan the QR code to connect without entering the Access Code manually.

    ![enter access code](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    Once the connection is established, the home page will show the exit IP address and connection status.

    ![control page](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/control-page.png){class="glboxshadow"} 

### 6. Test connectivity {#6-test-connectivity}

In this example, PAS100 is connected to your home network in Hong Kong, while you are using your laptop in Shenzhen. After connecting to PAS100 through the GoodPAS App, follow the steps below to verify that your Internet traffic is routed through your home network.

1. On your laptop, open a web browser and visit [ipcheck.ing](https://ipcheck.ing/){target="_blank"} or any other IP lookup website. The displayed public IP address should match that of your home network, confirming that your laptop is accessing the Internet through PAS100.

    ![ip Hong Kong](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/ipcheck_hk.png){class="glboxshadow" width=600}

2. Click the power button in the GoodPAS App to disconnect. Then refresh the IP lookup page. It should now display the public IP address of your current network.

    ![ip shenzhen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/ipcheck_sz.png){class="glboxshadow" width=600}

## Management in the GoodPAS App {#management-in-the-goodpas-app}

The GoodPAS App is an application developed by GL.iNet for remote access and device management. You can use it to view network status, manage networks, run speed tests, and configure advanced settings. With PAS100 bound to your account, you can also check its status and view, add, or remove clients remotely.

**Note**: Private access dongles and home routers can operate only as **Main Nodes**. Travel routers and devices running the GoodPAS App can operate only as **Client Nodes**.

### Manage Networks {#manage-networks}

You can add multiple networks to the GoodPAS App and switch between them to use a different exit node as needed. Follow the steps below.

1. On the home page, click the **+** button to open **My Networks**.

    ![manage network 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-1.png){class="glboxshadow"}

2. Click **Enter Access Code** and enter the Access Code provided by another Main Node to connect to its network.

    ![manage network 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-2.png){class="glboxshadow"}

    ![manage network 3](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-3.png){class="glboxshadow"}

    The newly added network will appear in the **My Networks** list.
    
    ![manage network 4](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-4.png){class="glboxshadow"}

3. Select a saved network from the list to switch to its exit node. In this example, select MT6000-787, as shown below.

    ![manage network 5](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-5.png){class="glboxshadow"}

    Return to the home page to check that the network has switched successfully.

    ![manage network 8](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-8.png){class="glboxshadow"}

4. You can also click the gear icon to rename or delete saved networks. Then click **Done**.

    ![manage network 6](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-6.png){class="glboxshadow"}

    ![manage network 7](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/manage-networks-7.png){class="glboxshadow"}

### Speed Test {#speed-test}

You can use Speed Test to check the connection speed between your client device and PAS100.

![speed test](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/speed-test.png){class="glboxshadow"}

### Advanced Settings {#advanced-settings}

You can go to **Advanced Settings** in the GoodPAS App and enable or disable **Visible on LAN** as needed.

![advanced settings](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/advanced-settings.png){class="glboxshadow"}

- **Enabled**: Your devices can communicate directly with local devices, while all Internet traffic still goes through the secure tunnel. However, access to the local network of the Main Node may be unavailable.

- **Disabled**: Your devices are hidden from other devices on the local network where the Client Node is located. Local services such as CarPlay, screen sharing, and smart home connectivity may not work. You can access the local network of the Main Node, and all Internet traffic goes through the secure tunnel.

### Sign In and Bind PAS100 {#sign-in-and-bind-pas100}

1. Go to the **Sign in** page in the GoodPAS App and log in with your GL.iNet account. If you don't have an account, sign up for one first. 

    ![log in](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Tap the **Account** icon on your PAS100's touchscreen to generate a binding code, as shown below.

    ![generate binding code](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Note**: The binding code is valid for **1** minute. If it expires, you need to generate a new binding code.

3. In the GoodPAS App, go to the **My Devices** page and enter the binding code to bind PAS100 to your account. You can also view the linked account on PAS100's touchscreen.

    ![enter binding code](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    If you have multiple PAS100 devices, click the **+** button in the bottom-right corner and enter each device's binding code to add it to your account.

    ![bind other devices](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    After binding PAS100 to your account, click the corresponding device to open its management page, where you can view its basic information, check client connection status, and add new clients.

### Manage Clients {#manage-clients}

The client list shows each client's connection status, along with its connection duration or last connection time. Click the pencil icon to rename a client or the trash icon to remove it.

**Note**: A green dot indicates a connected client, while a gray dot indicates a disconnected client. 

![client info](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

### Add Client {#add-client}

If you want to connect a new client device to your PAS100 while you are away, click **Add Client** at the top of the management page and enter a custom name for the client.

![add client 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

An Access Code will then be generated automatically. Click **Copy** to copy the code, **QR Code** to display its QR code, or **Share** to share it.

![add client 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Enter the Access Code on the new client device to connect to PAS100. Once connected, the client will appear in the client list, as shown below.

![add client 3](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

In this section, you can rename a client or remove it from the list.

### View PAS100 Information {#view-pas100-information}

Expand the **Basic info** section to view PAS100's name, device ID, MAC address, and firmware version.

![basic info](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

You can click the pencil icon next to the device name to set a custom name.

![edit device name](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Unbind PAS100 {#unbind-pas100}

To unbind PAS100 from your account, click **Unbind** at the bottom of the page. The account binding information will also be cleared from your PAS100.

![unbind](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## FAQ {#faq}

1. **Q: What is GoodPAS, and how does it relate to PAS100?**

    **A**: GoodPAS is a dedicated Private Access System (PAS) that combines hardware and software. It uses encrypted tunnels to let users access devices and services on their home or office network from an external network. 

    PAS100 is a standalone hardware device for deploying a GoodPAS server. Some GL.iNet routers also include a built-in GoodPAS feature, depending on the device model and firmware version.

2. **Q: Which devices and services can I access remotely through PAS100?**

    **A**: You can remotely access reachable devices and services on the home or office network connected to PAS100, such as NAS devices, IP cameras, printers, and internal systems. The accessible resources depend on your network configuration and access permissions.

3. **Q: Can PAS100 connect to Ethernet and Wi-Fi simultaneously? Can I manually select which connection to use?**

    **A**: PAS100 can connect to both Ethernet and Wi-Fi simultaneously, but it uses only one connection at a time for Internet access. Ethernet takes priority, and manual switching is not supported. When failover is enabled, PAS100 automatically switches to Wi-Fi if the Ethernet link is disconnected.

4. **Q: Can my router connect to PAS100 as a Client Node?**

    **A**: Yes. GL.iNet travel routers that support GoodPAS and run firmware v4.11.1 or later can connect to PAS100 as Client Nodes. Home routers cannot be used as Client Nodes.

## Regulatory Statements {#regulatory-statements}

**FCC ID: 2AFIW-PAS100**

**Warning**  

To assure continued compliance, any changes or modifications not expressly approved by the party responsible for compliance could void the user's authority to operate this equipment.

**FCC Statement**  

1. This device complies with Part 15 of the FCC Rules. Operation is subject to the following two conditions:   
    
    (1) This device may not cause harmful interference, and  
    (2) This device must accept any interference received, including interference that may cause undesired operation.  

2. Note: This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference in a residential installation. This equipment generates, uses and can radiate radio frequency energy and, if not installed and used in accordance with the instructions, may cause harmful interference to radio communications. However, there is no guarantee that interference will not occur in a particular installation. If this equipment does cause harmful interference to radio or television reception, which can be determined by turning the equipment off and on, the user is encouraged to try to correct the interference by one or more of the following measures:  
    - Reorient or relocate the receiving antenna.    
    - Increase the separation between the equipment and receiver.   
    - Connect the equipment into an outlet on a circuit different from that to which the receiver is connected.   
    - Consult the dealer or an experienced radio/TV technician for help. 
 
---

**IC Caution:**   
This device complies with Innovation, Science, and Economic Development Canada licence-exempt RSS standard(s).
Operation is subject to the following two conditions:   
(1) this device may not cause interference, and  
(2) this device must accept any interference, including interference that may cause undesired operation of the device.

Le présent appareil est conforme aux CNR d'Innovation, Sciences et Développement économique Canada applicables aux appareils radio exempts de licence. L'exploitation est autorisée aux deux conditions suivantes:    
(1) l'appareil ne doit pas produire de brouillage, et    
(2) l'utilisateur de l'appareil doit accepter tout brouillage radioélectrique subi, même si le brouillage est susceptible d'en compromettre le fonctionnement.  

--- 

The user manual for LE-LAN devices shall contain instructions related to the restrictions mentioned in the above sections, namely that:   
i. the device for operation in the band 5150-5250 MHz is only for indoor use to reduce the potential for harmful interference to co-channel mobile satellite systems;   
i. le dispositif utilisé dans la bande 5150-5250 MHz est réservé à une utilisation en intérieur afin de réduire le risque de brouillage préjudiciable aux systèmes mobiles par satellite dans le même canal.

**FCC/IC RF Radiation Exposure and SAR Statements**  

The device has been tested for body-worn Specific Absorption Rate (SAR) compliance. The FCC/IC has established detailed SAR requirements and has established that these requirements. RF Exposure Information The radio module has been evaluated under FCC Bulletin C95.1 and IEEE 1528 and found to be compliant to RF Exposure from radio frequency devices. This model meets the applicable government requirements for exposure to radio frequency waves. The highest reported SAR level for usage near the body (0mm) is 0.834 W/kg.    

Frequency band: 5150-5250 MHz:  
Indoor use: Inside buildings only, Installations and use inside road vehicles and train carriages are not permitted. Limited outdoor use: If used outdoors, equipment shall not be attached to a fixed installation or to the external body of road vehicles, a fixed infrastructure or a fixed outdoor antenna. Use by unmanned aircraft systems (UAS) is limited to within the 5170-5250 MHz band.

Frequency band: 5250-5350 MHz:  
Indoor use: Inside buildings only. Installations and use in road vehicles, trains and aircraft are not permitted. Outdoor use is not permitted.

Frequency band: 5470-5725 MHz:   
Installations and use in road vehicles, trains and aircraft and use for unmanned aircraft systems (UAS) are not permitted.   
1) Do not cover ventilation openings, this equipment is not intended to be used on soft support.    
2) The marking information is located at the bottom of apparatus.   

---

**Declaration of conformity**  

Hereby, GL TECHNOLOGIES (HONG KONG) LIMITED declares that the radio equipment type [Private Access Dongle, GL-PAS100] is in compliance with Directive 2014/53/EU, 2014/30/EU and 2011/65/EU. The full text of the EU declaration of conformity is available at the following internet address: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}. 

Wi-Fi Transmission Power:   
CE: ≤20dBm EIRP(2.4GHz); ≤23dBm EIRP(5.15GHz~5.35GHz); ≤30dBm EIRP(5.47GHz~5.725GHz); ≤13.98dBm(5.725GHz~5.85GHz)
