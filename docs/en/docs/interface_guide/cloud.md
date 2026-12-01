# GL.iNet GoodCloud {#glinet-goodcloud}

## Introduction {#introduction}

GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} is a platform designed to simplify the remote deployment and management of connected devices. It provides an easy way to remotely access and manage GL.iNet routers. By centralizing network devices on the cloud, users can efficiently perform batch management tasks, such as deploying network configurations and performing software upgrades. They can also remotely access the router's web Admin Panel or connect to the router's terminal via SSH, achieving cross-regional and end-to-end network device management.

With GoodCloud, you can:

1. Check the router's real-time status
    - Monitor online-offline status
    - View real-time RAM usage and load average
    - Receive email alerts for online-offline status changes

2. Set up routers remotely
    - configure router settings (e.g. SSID and password)
    - Remote SSH access
    - Remote access to the WebUI
    - Share router access with others

3. Monitor connected clients remotely
    - View devices connected to your network
    - Monitor real-time traffic and block clients
    - Receive email alerts for new connections and block events

4. Perform batch operations
    - Batch reboot
    - Batch firmware upgrade

5. Establish Site-to-Site connectivity
    - Virtual Office: Extend your office network to other branch offices
    - Business Travel: Remotely access office systems (e.g., OA, CRM, MySQL)
    - Smart Home: Remotely access home devices (e.g., IP cameras, NAS)

If you need to manage multiple devices and unlock advanced features like bulk operations, multi-account management, and customized solutions, choose our value-added plans. Click [here](https://www.gl-inet.com/solutions/goodcloud/){target="_blank"} for details, and feel free to reach out to [support@gl-inet.com](mailto:support@gl-inet.com).

## Bind Devices to Cloud {#bind-devices-to-cloud}

Select the corresponding section for device binding steps based on the firmware version of your device.

### For firmware v4.10 and above {#for-firmware-v410-and-above}

1. Enable GoodCloud.

    Log in to your router's web Admin Panel, navigate to **CLOUD SERVICE** -> **GoodCloud** and click **Get Started**.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind1.png){class="glboxshadow"}

    You will be directed to the **GL.iNet Account** page. Click **Bind GL.iNet Account via URL**.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind2.png){class="glboxshadow"}

    In the pop-up window, click **Continue**. You will be redirected to the GoodCloud website to complete the binding.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind3.png){class="glboxshadow"}

2. Log in to bind your device.

    Log in to your GL.iNet account. If you don't have an account, sign up for one and log in.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind4.png){class="glboxshadow"}

    After logging in, confirm your account and device information, including Device ID, model and MAC address. Customize a device name and click **Bind**, then the router will be bound to your account. 

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind5.png){class="glboxshadow" width="423"}

    If you do not receive the verification email, check your spam folder or wait a few minutes and try again. Please email [support@gl-inet.com](mailto:support@gl-inet.com) for further assistance.

3. Binding details.

    After successful binding, return to the router's web Admin Panel and navigate to **CLOUD SERVICES** -> **GoodCloud**. This page displays a redirect entry to the GoodCloud platform, device identity details, and recent cloud logs.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind6.png){class="glboxshadow"}

4. Remote Access.

    In firmware v4.10, the remote access for router's web Admin Panel and terminal will be enabled by default once the router is bound to GoodCloud.  

5. Unbind device.

    If you want to unbind your router, log in to the router's web Admin Panel and go to **CLOUD SERVICES** -> **GL.iNet Account**. Click **Unbind**.

    ![unbind](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_unbind.png){class="glboxshadow"}

    Alternatively, you can remove the device from the Bound Devices list on the GoodCloud platform. The router web admin panel will synchronize to display the latest binding status.

    If you encounter any difficulties, please email [support@gl-inet.com](mailto:support@gl-inet.com) for assistance.

### For firmware v4.7 to v4.9 {#for-firmware-v47-to-v49}

1. Enable GoodCloud.

    Log in to your router's web Admin Panel and navigate to **CLOUD SERVICE** -> **GoodCloud**. 

    Click the **Get Started** button, and a Cloud Service pop-up window will appear in the upper right corner. Click **Enable**.

    ![enable cloud](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_cloud_service.png){class="glboxshadow"}

2. Log in to bind your device.

    ![log in goodcloud](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/goodcloud_login.png){class="glboxshadow"}

    If you don't have an account, sign up for one and log in. Once registration is complete, the router will be automatically bound to your account. 

    ![sign up goodcloud](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/sign_up.png){class="glboxshadow"}

    If you do not receive the verification email, check your spam folder or wait a few minutes and try again. Please email [support@gl-inet.com](mailto:support@gl-inet.com) for further assistance.

3. Binding details.

    After successful binding, return to the router's web Admin Panel, click on the Cloud icon in the upper right corner and you will see the binding details, including the username, binding time, Device ID, Device MAC and Device S/N.

    ![binding details](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/binding_details.png){class="glboxshadow"}

4. Enable Remote Access.

    In the web Admin Panel, navigate to **CLOUD SERVICES** -> **GoodCloud**, and you can enable the remote access for your router.

    ![enable remote access](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_remote_access.png){class="glboxshadow"}

    - **Remote SSH**: For remotely accessing the router's terminal over SSH from GoodCloud platform.

    - **Remote Web Access**: For remotely accessing the router's web Admin Panel over HTTP/HTTPS from GoodCloud platform.

    - **View Logs**: It will show API call logs by GoodCloud.

5. Unbind device.

    If you want to unbind your router, log in to the router's web Admin Panel. Click the cloud icon in the upper right corner, and click **Unbind**. 

    ![goodcloud unbind](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/unbind_router_2.png){class="glboxshadow"}

    Alternatively, you can remove the device from the Bound Devices list on the GoodCloud platform. The router web admin panel will synchronize to display the latest binding status.

    If you encounter any difficulties, please email [support@gl-inet.com](mailto:support@gl-inet.com) for assistance.

### For firmware v4.6 or earlier {#for-firmware-v46-or-earlier}

1. Enable GoodCloud.

    Log in to your router's web Admin Panel and navigate to **APPLICATIONS** -> **GoodCloud**. Toggle the switch to enable GoodCloud.

    ![enable goodcloud](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_goodcloud_1.png){class="glboxshadow"}

    Enable **Remote SSH** and **Remote Web Access** if needed, select the nearest server, read and agree the **Terms of Service & Privacy Policy**, then click **Apply**.

    ![enable goodcloud](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_goodcloud_2.png){class="glboxshadow"}

    - **Remote SSH**: For remotely accessing the router's terminal over SSH from GoodCloud platform.

    - **Remote Web Access**: For remotely accessing the router's web Admin Panel over HTTP/HTTPS from GoodCloud platform.

    - **Data Server**: Please choose the server nearest to your device's location. There are three options: Asia Pacific (Japan), America (Oregon), and Europe (Ireland).

2. Sign up an account.

    Visit the [GoodCloud](https://www.goodcloud.xyz){target="_blank"}, sign up and log in.

    If you do not receive the verification email, check your spam folder or wait a few minutes and try again. Please email [support@gl-inet.com](mailto:support@gl-inet.com) for further assistance.

3. Add devices.

    On the Cloud platform, navigate to **Devices** -> **Bound Devices** -> **Add Devices**. 

    ![add device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_1.png){class="glboxshadow"}

    There are three methods to bind device to your GoodCloud account: Auto Discover, Manually Add, and Bulk Import.

    ??? "Auto Discover"

        You may try **Auto discover** if your router and the device used to access GoodCloud website are on the same network.
        
        Select your device from the drop-down list, and input the **DDNS / Device ID**, which can be found at the bottom of your router, or on the GoodCloud page in the web Admin Panel. 

        ![add device, auto discover](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_auto.jpg){class="glboxshadow"}

        Please refer to [this link](../faq/where_to_find_the_device_id_mac_sn.md) to find the Device ID.

    ??? "Manually Add"

        If your device is not in the list, click **Manually add** and input the details of your router. All information requested can be found at the bottom of the router, or on the GoodCloud page in the web Admin Panel.

        ![manually add device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_manual.jpg){class="glboxshadow"}

    ??? "Bulk Import"

        **Bulk Import** is designed for users managing a large number of devices. You can import multiple devices via a Microsoft Excel file.

        ![bulk import](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/add_devices_bulk.jpg){class="glboxshadow"}

4. Binding details.

    After successful binding, return to the router's web Admin Panel and navigate to **APPLICATIONS** -> **GoodCloud**. This page displays the binding details, including username and binding time.

    ![goodcloud bound](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/bind_info.png){class="glboxshadow"}

5. Unbind device.

    If you want to unbind your router, log in to the router's web Admin Panel, navigate to **APPLICATION** -> **GoodCloud** and click **Unbind**. 

    ![goodcloud unbind](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/unbind_router_1.png){class="glboxshadow"}

    Alternatively, you can remove the device from the Bound Devices list on the GoodCloud platform. The router web admin panel will synchronize to display the latest binding status.

    If you encounter any difficulties, please email [support@gl-inet.com](mailto:support@gl-inet.com) for assistance.

## Manage Devices {#manage-devices}

### System info and actions {#system-info-and-actions}

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**, you can view the system information (e.g., model, version, MAC address, IP address) and status (e.g., online, offline) of all devices bound to your account.

![devices info](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/devices_info.png){class="glboxshadow"}

Select a device, then you can perform actions in the upper right corner, such as modifying settings, updating firmware, remote accessing the device, rebooting, or resetting.

![device actions1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_actions1.png){class="glboxshadow"}

![device actions2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_actions2.jpg){class="glboxshadow"}

Click the gear icon on the far right of the list header, and you can customize the display of columns and their order to focus on the device information that matters most.

![column display](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/column_display.png){class="glboxshadow"}

### Device details {#device-details}

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**, click a device name, and you will be redirected to the device details page, where it displays the router's basic info, statistical data, network settings, clients list, etc. 

![Device detail info](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_details.png){class="glboxshadow"}

#### Basic info {#basic-info}

![basic info](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/basic_info.png){class="glboxshadow"}

#### Statistics {#statistics}

![statistics](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/statistics.png){class="glboxshadow"}

#### Network settings {#network-settings}

This page displays your router's network configurations and Wi-Fi settings.

![status overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/device_overview.png){class="glboxshadow"}

#### Clients list {#clients-list}

![clients list](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/clients_list.png){class="glboxshadow"}

## Remote Access {#remote-access}

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**, click the name of the device you want to access to enter the details page, then you will see remote actions in the upper right corner.

![remote access](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/remote_access.png){class="glboxshadow"}

### Remote GUI {#remote-gui}

Click **Remote GUI** to remotely access your router's web Admin Panel.

![remote access web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/remote_web_admin_panel.png){class="glboxshadow"}

If this option is grayed out or unavailable, it is likely that this feature is disabled. Please enable it in the router's web Admin Panel first before accessing it via GoodCloud.

If this option is clickable but unresponsive, try using your browser's incognito/inPrivate mode.

### Remote SSH {#remote-ssh}

Click **Remote SSH** to remotely access your router's terminal over SSH.

![remote access device terminal](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/remote_terminal.png){class="glboxshadow"}

If this option is grayed out or unavailable, it is likely that this feature is disabled. Please enable it in the router's web Admin Panel first before accessing it via GoodCloud.

If this option is clickable but unresponsive, try using your browser's incognito/inPrivate mode.

## Modify Settings {#modify-settings}

You can configure multiple parameters for a single device or multiple devices.

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices**, select the device you want to configure, and in the upper right corner, click **Settings** -> **Modify Settings**.

![device settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/modify_settings_1.png){class="glboxshadow"}

Here you can check and modify the router's network settings, including wireless, Ethernet, security, port forwarding, LAN and system settings.

![device settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/modify_settings_2.png){class="glboxshadow"}

## Email Alarm {#email-alarm}

You can set up an email alarm when the device status changes (online/offline) or new clients connect.

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Notifications**, click the **Add Rule** button in the upper right corner.

![notifications 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications1.png){class="glboxshadow"}

Select the device you want to monitor, and click **Next**.

![notifications 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications2.png){class="glboxshadow"}

Select the trigger event, such as device online/offline status, and click **Next**.

![notifications 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications3.png){class="glboxshadow"}

![notifications 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications4.png){class="glboxshadow"}

Check the rule settings, and click **Apply**.

![notifications 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications5.png){class="glboxshadow"}

In the Notifications list, you can view the alert rules you've created. Individual users are limited to creating one alert rule. If you require bulk device management, feel free to contact us to upgrade your plan.

![notifications 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/notifications6.png){class="glboxshadow"}

## Upgrade Firmware {#upgrade-firmware}

**Note**: 

1. Standard firmware updates are only available for personal GoodCloud accounts that are not part of an organization. If your device is not up to date but no updates appear, try leaving the organization and checking again. Note that leaving an organization removes your account from it, so rejoining requires a new invitation.

2. Upgrade tasks can be submitted even when bound devices are offline. Unscheduled upgrades run once the devices come online. Scheduled upgrades run at the specified time if the devices are online; otherwise, they run once the devices come back online, with no need to resubmit the tasks.

You can upgrade the firmware on devices bound to GoodCloud, either individually or in batches.

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"}, go to **Devices** -> **Bound Devices**. An upgrade icon with a red dot appears next to the firmware version of devices with an available update.

![upgrade firmware 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-1.png){class="glboxshadow"}

Select the devices you want to upgrade, then click **Settings** and select **Upgrade Firmware**.

![upgrade firmware 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-2.png){class="glboxshadow"}

In the pop-up window, select a **Target Version** for each task. To schedule the upgrade for a later time, enable **Scheduled Running** and set the running time. Then click **Next**.

![upgrade firmware 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-3.png){class="glboxshadow" width=700}

Check the selected devices and firmware versions, then click **Apply**.

![upgrade firmware 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-4.png){class="glboxshadow" width=700}

## Site to Site {#site-to-site}

Please refer to [GoodCloud Site to Site](../tutorials/goodcloud_site_to_site.md).

## GoodCloud and VPN {#goodcloud-and-vpn}

If you enable **GoodCloud** and **VPN client** at the same time on your router, the connection between the router and the GoodCloud server will not go through the VPN by default. This ensures a more stable connection to GoodCloud services.

However, if you want the GoodCloud connection to go through the VPN, you can change this setting in the router's web Admin Panel. Navigate to VPN -> VPN Dashboard -> VPN Client -> Options, and enable the option "Services from GL.iNet Use VPN".

![Services from GL.iNet use VPN](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/goodcloud_vpn.png){class="glboxshadow"}

Note that routing GoodCloud through VPN may affect the stability of the cloud connection, especially if:

* The VPN connection is unstable
* The VPN provider filters or blocks GoodCloud traffic
* The VPN adds significant latency to the connection

It is generally recommended to keep the default settings where GoodCloud bypasses the VPN for optimal performance and reliability.

## View Logs {#view-logs}

You can view GoodCloud logs as needed, including Activity Logs, Device Logs, Upgrade Logs, Alert Logs, and Device Settings Logs. 

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Logs**, and select the logs you want to view from the drop-down list.

![View Logs](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/view_logs.png){class="glboxshadow"}

## Disable Cloud {#disable-cloud}

If you no longer wish to have your device connected to the cloud platform, you can disable cloud service in the router's web Admin Panel.

??? "For firmware v4.6 or earlier"

    Log in to your router's web Admin Panel, navigate to **APPLICATIONS** -> **GoodCloud**, toggle the switch to disable GoodCloud, and click **Apply**

    ![disable cloud 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disable_cloud_1.jpg){class="glboxshadow"}

    Once disabled, the interface will display as follows.

    ![disabled cloud 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disabled_cloud.png){class="glboxshadow"}

??? "For firmware v4.7 to v4.9"

    Log in to your router's web Admin Panel and click the cloud icon in the top right corner. In the **Cloud Service** pop-up, click the gear icon and select **Disable**.

    ![disable cloud 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disable_cloud_2.png){class="glboxshadow"}

    Once disabled, the interface will display as follows.

    ![disabled cloud 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/disabled_cloud_2.png){class="glboxshadow"}

??? "For firmware v4.10 and above"

    Log in to your router's web Admin Panel and click the cloud icon in the top right corner. You will be redirected to the **GL.iNet Account** page.

    ![disable cloud 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_disable_cloud_1.png){class="glboxshadow"}

    Click **Unbind** to unlink the router from your account, and the cloud service will be disabled automatically.

    ![disable cloud 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_disable_cloud_2.png){class="glboxshadow"}

## Delete Account {#delete-account}

For security reasons, you may delete your account if it is no longer in use. 

On the [GoodCloud](https://www.goodcloud.xyz){target="_blank"} platform, click the user name in the top right corner and select **Personal Center**. Scroll down to the bottom of the page and click **Delete Account**.

![delete account](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/delete_account.png){class="glboxshadow"}

!!! Note

    Deletion will permanently erase all related services, data, and personal information with no option for recovery. 
    
    If your account belongs to any organization, please leave all organizations first before deleting your account.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
