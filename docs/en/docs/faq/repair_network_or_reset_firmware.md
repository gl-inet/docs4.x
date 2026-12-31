# How to repair network or factory reset? {#how-to-repair-network-or-factory-reset}

All GL.iNet routers are equipped with a physical reset mechanism (either a reset button or a pinhole). Pressing the button or poking the pinhole has the same effect: restoring network connectivity or resetting the router to factory defaults. 

For models with a pinhole, use a pin, straightened paperclip or similar tool to perform the action.  

Ensure the router has fully booted up before performing a reset. **Do NOT** press the reset button immediately after power-up, as this may trigger U-Boot failsafe mode.

## Network repair {#network-repair}

This operation restarts the Internet (WAN) interface and returns it to default settings, e.g., if your WAN connection is Ethernet, the connection protocol will be reset to DHCP, and any static IP, PPPoE credentials, custom DNS, and MTU values are cleared (if any). Wi-Fi settings, VPN settings, and other system settings are preserved.

Press and hold the Reset button for **4 seconds**, then release.

**Note**: 

1. **About WAN**: The current Internet connection will drop. Any VPN tunnel that uses the WAN connection will disconnect, whether the router is acting as a VPN client or a VPN server, and remote clients may need to reconnect once the WAN is restored. If the WAN interface obtains a new IP address, remote VPN clients configured with a fixed IP will need to be updated; clients using DDNS may take a few minutes to reconnect.

2. **About LAN and VLAN**: The custom VLAN subnets created in the web Admin Panel will be deleted, including their bridges, DHCP settings, static DHCP bindings, and associated firewall rules. All physical LAN ports return to Main LAN (VLAN 1, untagged), and their custom VLAN assignments are cleared. The Main LAN IP address is preserved, but DHCP is re-enabled with the default address pool settings and lease time.

3. Wi-Fi settings are kept, but if Wi-Fi was disabled it will be re-enabled.  

4. This can also be used to quickly switch the device from AP/Extender/WDS/Bridge mode back to Router mode.

## Factory reset {#factory-reset}

A factory reset erases all user configuration, credentials (including the admin password), and logs, and returns the device to its out-of-the-box state.

**For models without a touchscreen**, firmware reset can be performed in two ways: via the reset button or the web admin panel. 

Watch this video or follow the steps below.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Method 1: Using the physical reset mechanism (button or pinhole)**

    Press and hold the reset button (or insert a pin into the pinhole) for **10 seconds** then release to reset the router to factory settings. All user data will be cleared.

    **Note:** If the factory reset does not work, you might need to follow the [Uboot tutorial](debrick.md) to unbrick your router.

- **Method 2: Reset firmware in the web admin panel**

    Log in to your router's web admin panel, and navigate to **SYSTEM** -> **Reset Firmware**. Click on the button to reset firmware.

    **Note:** All your current settings and data will be lost. The process will take about 2 minutes. DO NOT power off the router during this process.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**For models with a touchscreen**, firmware reset can be performed in three ways: via the touchscreen, reset button, or the web admin panel. 

The following video demonstrates these methods using the Mudi 7 (GL-E5800). The same steps apply to all touchscreen models.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small></small>

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
