# How to access the LuCI interface via GoodCloud {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} breaks through geographical limitations and provides a convenient way for remote router management. Through GoodCloud, you can access the LuCI interface of the router anytime and anywhere, perform various settings on the router and easily manage the network.

## Preparation {#preparation}

- Hardware Equipment: A GL.iNet router that has been configured with Internet and is operating normally.
- Network Environment: The network to which the router is connected is stable and can access the Internet normally.
- Device Binding: [Bind your GL.iNet router to your GoodCloud account](../interface_guide/cloud.md#bind-devices-to-cloud). If you don't have a GoodCloud account, please [register](https://www.goodcloud.xyz/){target="_blank"} one.

**Note**: Ensure LuCI is installed on your router before proceeding. If it is not installed, go to **SYSTEM** -> **Advanced Settings** to install it.

## Access steps {#access-steps}

### For Firmware v4.7 and later {#for-firmware-v47-and-later}

Starting from v4.7, users can directly access the LuCI page from the GoodCloud platform without going through the router's web Admin Panel.

1. Log in to your GoodCloud account [here](https://www.goodcloud.xyz/){target="_blank"}.

2. From the left sidebar, select **Devices** -> **Bound Devices**. Click the name of the device you want to access, then you will see the **Remote GUI** button in the upper-right corner.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    Click **Remote GUI**, select **HTTP** or **HTTPS**, and enter the corresponding port.

    - **HTTP**: Set the port to `8080`, then click **Apply**.

        ![change port 1](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS** (firmware v4.8 and later): Set the port to `8443`, then click **Apply**.

        ![change port 2](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. You will be redirected to the LuCI login page. Enter your admin password to log in.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. You will then successfully log in to LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}    

### For Firmware v4.6 and earlier {#for-firmware-v46-and-earlier}

1. Log in to your GoodCloud account [here](https://www.goodcloud.xyz/){target="_blank"}.

2. From the left sidebar, select **Devices** -> **Bound Devices**. Click the name of the device you want to access, then you will see the **Remote Web Access** button in the upper-right corner.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    Click **Remote Web Access**. The pop-up window displays the port `80`. Click **Apply**.

    ![visit web apply](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. You will then be redirected to the login page of the GL.iNet Admin Panel. Enter your admin password to log in.

    ![admin panel login](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. After login, from the left sidebar, select **SYSTEM** -> **Advanced Settings**. Click the hyperlink to go to LuCI interface.

    ![advanced settings](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    You will be redirected to the LuCI login page. Enter the same admin password to log in.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. You will then successfully log in to LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
