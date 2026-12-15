# Connect to the Internet via USB tethering {#connect-to-the-internet-via-usb-tethering}

Using a USB cable to share network from your smartphone to the router is called Tethering. Host-less modem works in Tethering during the setup of the modem as well.

**Note:** 

- Some mobile carriers limit or charge extra for tethering. We recommend checking with your carrier.
- If you use a USB dongle (not included) to connect your router to the Internet, go to **INTERNET** -> **Tethering** for a host-less dongle or **INTERNET** -> **Cellular** for a dongle in standard USB modem mode. For setup instructions, see the [USB dongle setup guide](./internet_cellular_v4.10.md#non-cellular-routers).
- Use the power adapter included with your router. If you need to use a different adapter, make sure its output voltage matches that of the original one and its current rating is at least as high (for example, 5V/3A, 9V/3A, or 12V/2A). The DC plug must also match in size and polarity. Otherwise the router may not be able to supply enough power over its USB port, and USB tethering may fail or disconnect.

## Setup {#setup}

Select the instructions for your operating system below.

=== "iPhone"

    1. Connect an iPhone to the router's USB port using a USB cable. A system dialog will appear asking whether to trust the device. Tap **Trust** to proceed. 

        ![ios trust device](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/iphone_trust_this_computer.png){class="glboxshadow"}

    2. Go to iPhone **Settings** -> **Personal Hotspot**. Enable **Allow Others to Join**.

        ![ios allow others to join](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/iphone_hotspot_allow_others_to_join.png){class="glboxshadow" width=400}

    3. Connect a computer or another phone to the router, then log in to your router's web Admin Panel, go to **INTERNET** -> **Tethering** section and click **Connect**.

        ![ios connect](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_connect.png){class="glboxshadow"}

        If you need to set advanced settings such as TTL, HL, and MTU, click **Advanced** to customize these settings, then click **Connect**.

        ![ios advanced](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_advanced.png){class="glboxshadow"}

        It will start connecting.

        ![ios connecting](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_connecting.png){class="glboxshadow"}

    4. Once connected, the personal hotspot status (such as the number of connected devices) appears in the status bar at the top of the phone screen.

        ![personal hotspot status](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/iphone_hotspot_1_connection.png){class="glboxshadow" width=400}

        The web admin panel will also display the Tethering connection status.

        ![ios tethering connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/ios_connected.png){class="glboxshadow"}

=== "Android"

    1. Connect an Android phone to the router's USB port using a USB cable. A system dialog may appear asking USB preferences. Select **USB Tethering** or **File Transfer** if prompted. 

        ![android usb purpose](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_usb_preference.png){class="glboxshadow" width=400}

    2. Go to your phone's **Settings** -> **Network & Internet** -> **Personal Hotspot**. Enable **Personal Hotspot** or **USB Tethering**.
    
        (The steps to enable USB Tethering vary by brand. Check your device's settings for the exact location, and contact your manufacturer's support if needed.)

        ![android personal hotspot](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_personal_hotspot.png){class="glboxshadow"}

    3. Connect a computer or another phone to the router, then log in to your router's web admin panel, go to **INTERNET** -> **Tethering** section and click **Connect**.

        ![android connect](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_connect.png){class="glboxshadow"}

        If you need to set advanced settings such as TTL, HL, and MTU, click **Advanced** to customize these settings, then click **Connect**.

        ![android advanced](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_advanced.png){class="glboxshadow"}

        It will start connecting.

        ![android connecting](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_connecting.png){class="glboxshadow"}

    4. Once connected, the personal hotspot status (such as the number of connected devices) appears in the status bar at the top of the phone screen. 
    
        The web admin panel will also display the Tethering connection status.

        ![android connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_tethering/android_connected.png){class="glboxshadow"}

    For the Android official documentation, refer to [Share a mobile connection by hotspot or tethering on Android](https://support.google.com/android/answer/9059108?hl=en#zippy=%2Ctether-by-usb-cable){target="_blank"}

## Troubleshooting {#troubleshooting}

If there's a prompt saying "The interface is connected, but the Internet can't be accessed", check your device and make sure your smartphone has internet access.

If the connection fails, follow these troubleshooting tips:
    
- Use the original power supply for your router.  
    If you use a different adapter, make sure its output voltage matches that of the original one exactly and its current rating is at least as high (for example, 5V/3A or 12V/2A). The DC plug must also match in size and polarity. Otherwise the router may not be able to supply enough power over its USB port, and USB tethering may fail or disconnect.
- Unplug the USB cable and plug it back in, then try again.
- Use another USB cable. Ensure it supports data transfer (not just charging).
- Turn off and turn on "USB Tethering" for a few times (for Android Phone).
- Turn off and turn on "Allow Others to Join" for a few times (for iPhone).
- Restart your smartphone and try again.

---

Related Articles

- [Internet page](internet.md)
- [How to set the priority of each Internet access method?](multi-wan.md)
- [How to set the load balance when multiple Internet access methods are used at the same time?](multi-wan.md)

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.