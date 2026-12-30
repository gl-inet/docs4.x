# Upgrade {#upgrade}

On the left side of the web Admin Panel, go to **SYSTEM** -> **Upgrade** to update your router's firmware.

For some cellular models, you can also upgrade the module version. See [Modem Upgrade](#modem-upgrade).

!!! Warning

    Please keep the power on during the upgrade. Do **NOT** power off the router. The device will automatically reboot after upgrade, which may take a few minutes.

## Firmware Upgrade {#firmware-upgrade}

### Online Upgrade {#online-upgrade}

Online Upgrade automatically checks for the latest official firmware over the internet and completes downloading and flashing directly on the router, which is convenient for one-click official firmware updates as long as the router is connected to the Internet.

You can find the current firmware version in the **Firmware Online Upgrade**.

![upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_upgrade.png){class="glboxshadow"}

- **Accept Preview Plan**

    If enabled, you can try new features before the final version is issued and provide us with feedback. Note that these upgrades may not be stable.

**Note**: When trying to perform an online upgrade, if it displays **Download Failed**, please go to **SYSTEM** -> **Time Zone**, and fix the time zone error (sync to browser).

![online download failed](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_download_failed.jpg){class="glboxshadow" width="360"}

![time zone](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/time_zone.png){class="glboxshadow"}

### Local Upgrade {#local-upgrade}

Local Upgrade supports manual firmware file upload for flashing, enabling users to upgrade, downgrade, or install beta firmware of specific versions to test newly added features.

Download the firmware file from our [download center](https://dl.gl-inet.com){target="_blank"} first, then go to **Firmware Local Upgrade**.

![local upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade.png){class="glboxshadow"}

Select the file or drag and drop it into the upload area. The system will verify the firmware.

![local upgrade uploaded](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade_uploaded.png){class="glboxshadow"}

- **Keep Settings:** If this option is enabled, your current settings will be retained. Do NOT check this option when downgrading firmware.

    **Note**: If you installed additional packages before upgrading, ensure the router is connected to the Internet after the upgrade. Then open **APPLICATIONS** -> **Plug-ins** to trigger their automatic download and reinstallation.

Click **Install** to upgrade. 

## Modem Upgrade {#modem-upgrade}

GL.iNet cellular routers allow users to upgrade the cellular modem firmware through the web Admin Panel. 

You may try a cellular module upgrade when cellular networking fails or experiences instability. We recommend contacting technical support for troubleshooting before performing the modem upgrade.

### Online Upgrade {#online-upgrade_1}

You can find the current cellular modem version here. If your router is connected to the Internet, it will automatically check for the latest cellular modem version from the manufacturer's server, simplifying the update process.

![modem online upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_online_upgrade.png){class="glboxshadow"}

### Local Upgrade {#local-upgrade_1}

Manually upload a modem firmware file from your computer to update the cellular modem if needed.

![modem local upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_local_upgrade.png){class="glboxshadow"}

## DPI Online Upgrade {#dpi-online-upgrade}

**Note**: This feature was introduced in firmware v4.11.

The DPI Online Upgrade checks for and updates the DPI engine and its signature database, ensuring accurate traffic identification for Data Statistics, Content Filter, and other DPI-related features.

When a new DPI database version becomes available, it is shown on this page. Click **Upgrade** to update to the latest version.

![dpi upgrade available](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/dpi_upgrade111.png){class="glboxshadow"}

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
