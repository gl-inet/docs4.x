# Set Up WireGuard Client on GL.iNet Routers {#set-up-wireguard-client-on-glinet-routers}

The content on this page applies to firmware v4.7 and later. If your device is running a different firmware version, use the selector below to switch to the corresponding guide.

<div class="gl-link-select" data-label="Firmware version" data-placeholder="Firmware v4.7 and later" markdown="1">

- [Firmware v4.6 and earlier](wireguard_client_v4.6.md)

</div>

---

WireGuard® is an extremely simple yet fast and modern VPN that utilizes state-of-the-art cryptography. It aims to be faster, simpler, leaner, and more useful than IPsec, while avoiding the massive headache. It intends to be considerably more performant than OpenVPN.

To set up WireGuard client on a GL.iNet router, watch this video or refer to the steps below.

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

On the left side of the web Admin Panel, go to **VPN** -> **VPN Client Profile** and select the **WireGuard** tab in the upper right corner. On firmware v4.7 or v4.8, go to **VPN** -> **WireGuard Client**.

GL.iNet routers offer built-in WireGuard support for the following VPN providers. If you have an active subscription, select your VPN provider below to quickly locate the step-by-step instructions.

* [Set Up AzireVPN](#set-up-azirevpn)
* [Set Up Hide.me](#set-up-hideme)
* [Set Up IPVanish](#set-up-ipvanish)
* [Set Up Mullvad](#set-up-mullvad)
* [Set Up NordVPN](#set-up-nordvpn)
* [Set Up PIA (Private Internet Access)](#set-up-pia-private-internet-access)
* [Set up PureVPN](#set-up-purevpn)
* [Set Up Surfshark](#set-up-surfshark)
* [Set Up Windscribe](#set-up-windscribe)
* [Set Up X-VPN](#set-up-x-vpn)

If you subscribe to another WireGuard service provider, download a configuration file from its website, then upload it to your router to connect to the VPN. See the step-by-step instructions below.

* [Set Up WireGuard Client Manually (for other providers)](#set-up-wireguard-client-manually-for-other-providers)

## Set Up AzireVPN {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} is privacy-minded VPN service providing secure, modern and robust tunnels such as WireGuard.

Watch this video to set up AzireVPN on GL.iNet routers via the web Admin Panel or mobile app.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

Or follow the steps below to set up AzireVPN via web Admin Panel.

In the web Admin Panel, go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **AzireVPN**.

1. Enter your AzireVPN **Username** and **Password** (i.e., the credentials you use to sign in to AzireVPN), then click **Save and Continue**. It will generate configuration files for each server.

    ![azirevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![azirevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![azirevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}
    
    You can also check the VPN connection details on the **VPN Dashboard**.

3. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![azirevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. Go renew.

    If you click **Go Renew**, you will be directed to the official website to renew your subscription.

    ![azirevpn go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. Delete configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![azirevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials if necessary.

    ![azirevpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. Log out.

    Click the gear icon on the right and select **Logout** to log out of your AzireVPN account.

    ![azirevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Set Up Hide.me {#set-up-hideme}

[Official Website](https://hide.me/en/){target="_blank"}

In the web Admin Panel, go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **Hide.me**.

1. Enter your Hide.me **Username** and **Password** (i.e., the credentials you use to sign in to Hide.me), then click **Save and Continue**. It will generate configuration files for each server.

    ![hideme login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![hideme start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![hideme connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

3. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![hideme update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. Delete configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![hide.me delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials if necessary.

    ![hideme edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. Log out.

    Click the gear icon on the right and select **Logout** to log out of your Hide.me account.

    ![hide.me logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## Set Up IPVanish {#set-up-ipvanish}

[Official Website](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

In the web Admin Panel, go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **IPVanish**.

1. Enter your IPVanish **Username** and **Password** (i.e., the credentials you use to sign in to IPVanish), then click **Save and Continue**. It will generate configuration files for each server.

    ![ipvanish login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. Select servers.

    Select the server(s) you want to connect to, and click **Apply**.

    ![ipvanish select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![ipvanish start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![ipvanish connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

4. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![ipvanish update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. Delete Configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![ipvanish delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials if necessary.

    ![ipvanish edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. Log out.

    Click the gear icon on the right and select **Logout** to log out of your IPVanish account.

    ![ipvanish logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Set Up Mullvad {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"} is a VPN service that helps keep your online activity, identity, and location private.

In the web Admin Panel, go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **Mullvad**.

1. Enter your Mullvad **Account** (16-digit number), then click **Save and Continue**. It will generate configuration files for each server.

    ![mullvad login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. Select servers.

    Select the server(s) you want to connect to, and click **Apply**.

    ![mullvad select server](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![mullvad start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}
    
    Once connected, a green dot will appear next to the configuration file.

    ![mullvad connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

4. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![mullvad update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. Go renew.

    If you click **Go Renew**, you will be directed to the official website to renew your subscription.

    ![mullvad go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. Delete Configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![mullvad delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials if necessary.

    ![mullvad edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. Log out.

    Click the gear icon on the right and select **Logout** to log out of your Mullvad account.

    ![mullvad logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## Set Up NordVPN {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"} is an online VPN service that combines speed and security.

1. Click [here](https://my.nordaccount.com/){target="_blank"} to log in to your NordVPN web account.

    ![nordvpn](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}
    
    After logging in to the Nord dashboard, click **NordVPN** in the left menu, find the **Access Token** section, then click **Get Access token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    On the next page, click **Generate new token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    In the pop-up window, select token expiration date, then click **Generate token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    You will then get the access token, as shown below. Copy the token for later use. 
    
    **Note**: The access token is only displayed once. Make sure you copy and use it now. After closing this window, the token will no longer be visible. If you fail to save it, you will need to generate a new one.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. Log in to the router's web Admin Panel, and go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **NordVPN**.

    Enter **Token**, then click **Save and Continue**. It will generate configuration files for each server.

    ![nordvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. Select servers.

    Select the server(s) you want to connect to, and click **Apply**.

    ![nordvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![nordvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![nordvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

5. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![nordvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. Delete Configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![nordvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to update your NordVPN token.

    ![nordvpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. Log out.

    Click the gear icon on the right and select **Logout** to log out of your NordVPN account.

    ![nordvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## Set Up PIA (Private Internet Access) {#set-up-pia-private-internet-access}

[Official Website](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

In the web Admin Panel, go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **PIA**.

1. Enter your PIA **Username** and **Password** (i.e., the credentials you use to sign in to PIA), then click **Save and Continue**. It will generate configuration files for each server.

    ![pia login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. Select servers.

    Select the server(s) you want to connect to, and click **Apply**.

    ![pia select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![pia start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![pia connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

4. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![pia update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. Delete Configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![pia delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials.

    ![pia edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. Log out.

    Click the gear icon on the right and select **Logout** to log out of your PIA account.

    ![pia logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## Set Up PureVPN {#set-up-purevpn}

[Official Website](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[PureVPN 15-days free trial](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. Click [here](https://www.purevpn.com/){target="_blank"} to log in to your PureVPN dashboard.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}
    
    After logging in, click **Subscriptions** in the left menu, scroll to the bottom to find your **credentials**. Copy the username and password for later use.

    ![purevpn credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. Log in to the router's web Admin Panel, and go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **PureVPN**.

    Enter the copied **Username** and **Password**, then click **Save and Continue**.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    It will generate all available configuration files.

    ![purevpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![purevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![purevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

4. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![purevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. Delete Configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![purevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials.

    ![purevpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. Log out.

    Click the gear icon on the right and select **Logout** to log out of your PureVPN account.

    ![purevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Set Up Surfshark {#set-up-surfshark}

[Official Website](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

In the web Admin Panel, go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **Surfshark**.

1. Enter your Surfshark **Username** and **Password** (i.e., the credentials you use to sign in to Surfshark), then click **Save and Continue**. It will generate configuration files for each server.

    ![surfshark login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. Select servers.

    Select the server(s) you want to connect to, and click **Apply**.

    ![surfshark select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![surfshark start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![surfshark connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

4. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![surfshark update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. Refresh.

    You can click **Refresh** to update the public key if you cannot connect to the VPN server.

    ![surfshark refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. Delete Configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![surfshark delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials.

    ![surfshark edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. Log out.

    Click the gear icon on the right and select **Logout** to log out of your Surfshark account.

    ![surfshark logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Set Up Windscribe {#set-up-windscribe}

[Official Website](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

In the web Admin Panel, go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **Windscribe**.

1. Enter your Windscribe **Username** and **Password** (i.e., the credentials you use to sign in to Windscribe), then click **Save and Continue**. It will generate configuration files for each server.

    ![windscribe login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. Select servers.

    Select the server(s) you want to connect to, and click **Apply**.

    ![windscribe select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    Then you will get a list of configuration files corresponding to the selected server.

    ![windscribe config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![windscribe start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![windscribe connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    You can also check the VPN connection details on the **VPN Dashboard**.

4. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![windscribe update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. Refresh.

    You can click **Refresh** to update the public key if you cannot connect to the VPN server.

    ![windscribe refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. Delete Configurations.

    Click the gear icon on the right and select **Delete Configurations** to enter selection mode. You can select specific configuration files or all configuration files, then click **Delete** to remove them.

    ![windscribe delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. Modify Authentication Information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login credentials.

    ![windscribe edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. Log out.

    Click the gear icon on the right and select **Logout** to log out of your Windscribe account.

    ![windscribe logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## Set Up X-VPN {#set-up-x-vpn}

[Official Website](https://xvpn.io/){target="_blank"}

**Note**: X-VPN is integrated into GL.iNet routers starting from firmware v4.11.

1. First, obtain X-VPN token on the official website.

    Click [here](https://xvpn.io/login){target="_blank"} to log in to your X-VPN web account.

    ![xvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    After logging in, click **Settings** in the left menu. Find **Login Token** and click **Generate**.

    ![xvpn settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    The page will generate a token that is valid for 15 minutes. Copy the token for later use.

    ![xvpn generate token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. Log in to your GL.iNet router's web Admin Panel, and go to **VPN** -> **VPN Client Profile**. Select the **WireGuard** tab and click **X-VPN**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    Enter the token and click **Save and Continue**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. Select the server(s) you want to connect to, and click **Apply**.

    ![xvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    Then you will get a list of configuration files corresponding to the selected server.

    ![xvpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. Start a connection.

    Click the three-dot icon next to your preferred server and select **Start** to establish a connection.

    ![xvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.

    ![xvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    You can also check the VPN connection details, create and manage VPN tunnels and policies on the **VPN Dashboard**.

5. Update servers.

    You can click **Update Servers** to obtain the latest available server list, avoiding connection failures caused by server maintenance or shutdown.

    ![xvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. Go renew.

    If you click **Go Renew**, you will be directed to the official website to renew your subscription.

    ![xvpn renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. Delete configurations.

    Click the gear icon on the right and select **Delete Configurations** to delete specific or all configuration files with one click.

    ![xvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. Modify authentication information.

    Click the gear icon on the right and select **Modify Authentication Information** to edit your login token if necessary.

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. Log out.

    Click the gear icon on the right and select **Logout** to sign out if necessary. It will delete the account credential, associated public key, private key and configuration files stored on the router. Please proceed with caution.

    ![xvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## Set Up WireGuard Client Manually (for other providers) {#set-up-wireguard-client-manually-for-other-providers}

If you subscribe to other WireGuard service provider, download a configuration file from their website, then follow the steps below to set up the WireGuard Client. If you don't know how to download the configuration files, refer to [this guide](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md) or contact their support.

In the web Admin Panel, go to **VPN** -> **VPN Client Profile** and select the **WireGuard** tab in the upper right corner. On firmware v4.7 or v4.8, go to **VPN** -> **WireGuard Client**.

1. Click **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. It will create a group on the left sidebar.

    ![add a new group](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. Set a descriptive name for the group (e.g., azirevpn). Then upload a configuration file (supported formats: zip, tar, gz, conf, txt) or manually add configuration details (in text form).

    ![set the new group name](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **Upload a configuration file**.

        Click on the upload area to upload your WireGuard configuration file, then click **Apply**.

        ![upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![after upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **Manually add configuration**.
    
        Click on **Manually Add Configuration** at the bottom of the upload area.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        Set a descriptive name, and paste the configuration into the text box. Then click **Apply**.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Text Mode)</small>

        If you want to verify each item, you can switch to the Item mode and check the config details. Then click **Apply**.

        ![add wireguard by item mode](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Item Mode)</small>

4. Click the three-dot icon on the right side to start the connection.

    ![start the profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    Once connected, a green dot will appear next to the configuration file.
    
    You can also check the VPN connection details on the **VPN Dashboard**.

## Set Up WireGuard Client via Mobile App {#set-up-wireguard-client-via-mobile-app}

You can also set up a WireGuard client via the [mobile app](https://www.gl-inet.com/app/#download-app-glinet). 

The mobile app integrates some WireGuard service providers, such as AzireVPN, Mullvad VPN, OVPN, StrongVPN, and PIA VPN. You can easily set up a WireGuard client by entering the login credentials of the WireGuard service you subscribed to. 

Install the app and follow the on-screen instructions to set up as needed.

## Set Up WireGuard Server on GL.iNet Router {#set-up-wireguard-server-on-glinet-router}

Do not want to subscribe to third-party VPN services? You may purchase two GL.iNet routers – set one as WireGuard server and the other as WireGuard client.

This is especially suitable for scenarios where your home network's ISP provides a Public IP, and you want to connect to your home network via VPN when away from home to ensure security and access to internal network resources. This eliminates the cost and hassle of continuously subscribing to commercial VPN services.

For WireGuard server setup, please check [here](wireguard_server.md).

---

WireGuard® is a registered trademark of Jason A.Donenfeld.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
