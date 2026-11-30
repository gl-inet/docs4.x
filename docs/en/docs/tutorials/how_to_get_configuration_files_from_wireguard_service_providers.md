# How to get configuration files from WireGuard service providers {#how-to-get-configuration-files-from-wireguard-service-providers}

??? "AzireVPN"
    ### AzireVPN {#azirevpn}

    [Official Website](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"}

    1. Access [AzireVPN official website](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} and log in, then access the [WireGuard Configuration generator](https://www.azirevpn.com/cfg/wireguard){target="_blank"}

        ![azirevpn wireguard configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/azirevpn/azirevpn_wireguard_generator.png){class="glboxshadow"}

    2. At the IP option, please select **IPv4**. Then click **Download Configuration**.

        ![azirevpn wireguard configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/azirevpn/azirevpn_wireguard_generator_ip.png){class="glboxshadow"}

    3. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-azirevpn) to continue.

    4. You can also use [mobile app](../faq/mobile_app.md) to setup AzireVPN.

??? "Hide.me VPN"
    ### Hide.me VPN {#hideme-vpn}

    [Official Website](https://hide.me/?friend=glinet){target="_blank"}

    Hide.me VPN provides a simple way to use their WireGuard service in GL.iNet router.

    1. [SSH](https://docs.gl-inet.com/router/en/3/tutorials/ssh/){target="_blank"} to router.

    2. Copy the install url below, then paste it to the terminal, hit the Enter key. (Right click the mouse will paste it.)

        `curl -fsSL https://raw.githubusercontent.com/eventure/hide.client.routers/master/glinet_v4/hidemevpn | sh -s install`

    3. It will start installing, then ask for the username and password. When typing or pasting the password, no change is visible on the terminal. Hit the Enter key after typing.

    4. Once you finish, go to the web Admin Panel and you'll see that a hide.me VPN group has been created with configuration files already in it. Just connect as you would any other configuration file.

    **Note:** The key in the Hide.me VPN configuration file is regenerated before each connection and becomes invalid after disconnection, so copying this configuration file to other devices will not connect successfully.

    Reference: [hide.me VPN for Routers - GitHub](https://github.com/eventure/hide.client.routers){target="_blank"}

??? "Mullvad"
    ### Mullvad {#mullvad}

    [Official Website](https://mullvad.net/){target="_blank"}

    1. Access [Mullvad Official Website](https://mullvad.net/){target="_blank"} and log in, then access the [WireGuard configuration file generator](https://mullvad.net/en/account/#/wireguard-config){target="_blank"}

    2. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-mullvad) to continue.

    3. You can also use [mobile app](../faq/mobile_app.md) to setup Mullvad.

??? "PIA (Private Internet Access)"
    ### PIA (Private Internet Access) {#pia-private-internet-access}

    [Official Website](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

    It can't download the WireGuard configs from its website, please use [mobile app](../faq/mobile_app.md) to setup PIA VPN.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/Fc7NTdQ9QFo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

??? "PureVPN"
    ### PureVPN {#purevpn}

    [Official Website](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

    Refer to [this guide](https://support.purevpn.com/router/how-to-setup-purevpn-on-glinet-router){target="_blank"} or the steps below to get the PureVPN configuration file manually.

    1. Log in to the [PureVPN Member Area](https://my.puremember.com/){target="_blank"} with your account. After signing in, click **Manual Configuration** in the left menu.

        ![purevpn manual1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-1.png){class="glboxshadow"}

    2. Select the target city and click **Download** on the right.

        ![purevpn manual2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-2.png){class="glboxshadow"}

    3. In the pop-up window, select **WireGuard** as the protocol.

        ![purevpn manual3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-3.png){class="glboxshadow"}

    4. Select **Linux** as the device type, then click **Generate Configuration**. The configuration file will be downloaded to your local device.

        ![purevpn manual4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-4.png){class="glboxshadow"}

        **Note**: WireGuard Configuration expires in 30 minutes. Please activate the connection within the valid period. Otherwise, you will need to generate a new one.

    5. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to finish the setup.

    Reference: [How to set up PureVPN on GL.iNet router](https://support.purevpn.com/router/how-to-setup-purevpn-on-glinet-router){target="_blank"}

??? "Surfshark"
    ### Surfshark {#surfshark}

    [Official Website](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

    1. If you are using [Surfshark](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}, log in then go to [this](https://my.surfshark.com/vpn/manual-setup/router){target="_blank"} page, click on **Router**, and select **WireGuard**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_1.png){class="glboxshadow"}

    2. In the next window, select **I don't have a key pair**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_2.png){class="glboxshadow"}

    3. Select **Generate a new key pair**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_3.png){class="glboxshadow"}

    4. Once the key has been generated, select **Choose a location**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_4.png){class="glboxshadow"}

    5. Lastly, choose a location you would like to set up, and hit the **download** button next to the location. You will be able to download the configuration files.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_5.png){class="glboxshadow"}

    6. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-surfshark) to continue.

??? "Windscribe"
    ### Windscribe {#windscribe}

    [Official Website](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

    1. Log in to your Windscribe membership account [here](https://windscribe.com/login?auth_required){target="_blank"}, then access the [WireGuard Config Generator](https://windscribe.com/getconfig/wireguard){target="_blank"}. 
    
    2. Select the server location and port you'd like to use, then click **Download Config**.

        ![windscribe WireGuard Config Generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/windscribe/windscribe_01.jpg){class="glboxshadow"}

    3. Follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "X-VPN"
    ### X-VPN {#x-vpn}

    [Official Website](https://xvpn.io/go?aff_id=nk5bu995){target="_blank"}

    X-VPN is integrated into GL.iNet routers starting from firmware v4.11. 
    
    If your router runs firmware v4.11 and above, you can log in to X-VPN directly in the GL.iNet web Admin Panel using a login token. Click [here](../interface_guide/wireguard_client.md#set-up-x-vpn) for details.

    If your router runs firmware older than v4.11, or wish to download an X-VPN configuration file manually, follow the steps below.

    1. [Log in](https://xvpn.io/login){target="_blank"} to X-VPN, then go to **VPN** -> **VPN on Router**.

        ![xvpn wg config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn1.png){class="glboxshadow"}

    2. On the right side, locate **Step 1** and select **WireGuard** as the protocol.

        ![xvpn wg config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn2.png){class="glboxshadow"}

    3. In **Step 2**, choose your preferred **Region** and **State/City**, then click the **Search** button.

        ![xvpn wg config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn3.png){class="glboxshadow"}

    4. In the search results, click the download button to get the configuration file for the desired server.

    Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "AirVPN"
    ### AirVPN {#airvpn}

    [Official Website](https://airvpn.org/?referred_by=402389){target="_blank"}

    1. If you are using [AirVPN](https://airvpn.org/?referred_by=402389){target="_blank"}, sign in to their website, go to the [Client Area](https://airvpn.org/client/){target="_blank"}, click the [Config Generator](https://airvpn.org/generator/){target="_blank"}

        ![airvpn configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_config_generator.png){class="glboxshadow" width="400"}

    2. At the Config Generator page, select WireGuard at the Protocols sector.

        ![airvpn protocols](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_protocols.png){class="glboxshadow" width="600"}

    3. Select a server, then scroll down to the end, click **Generate** button. It will download the configuration file.

        ![airvpn select server](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_select_server.png){class="glboxshadow" width="600"}

    4. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "Amnezia"
    ### Amnezia {#amnezia}

    [Official Website](https://amnezia.org/){target="_blank"}

    Setting up an Amnezia VPN on a GL.iNet router requires AmneziaWG protocol support. Make sure your router is running firmware v4.9 or later, then follow the steps below.

    1. Log in to the [Amnezia Premium Dashboard](https://cp.amnezia.org/en/login){target="_blank"} using your active **Subscription Key**.

        ![amnezia1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia1.png){class="glboxshadow"}

    2. On the Amnezia Dashboard, go to the **Connection Assets** -> **Configuration Files**. Click **Open** on the right.

        ![amnezia2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia2.png){class="glboxshadow"}

    3. Select a country where the VPN server is located, then click the download button on the right.

        ![amnezia3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia3.png){class="glboxshadow"}

    4. In the pop-up window, select the connection source country (where you are located) and click **Yes** to download the corresponding configuration file to your device.

        ![amnezia4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia4.png){class="glboxshadow"}

    5. Then log in to your router's web Admin Panel and upload this configuration file. Follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "Astrill"
    ### Astrill {#astrill}

    [Official Website](https://www.astrill.com/a/dik2masnw6ig){target="_blank"}

    If you are using [Astrill](https://www.astrill.com/a/dik2masnw6ig){target="_blank"}, please log in then access [this page](https://www.astrill.com/member-zone/tools/wireguard-configuration){target="_blank"} to generate WireGuard configurations.

    Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "IVPN"
    ### IVPN {#ivpn}

    [Official Website](https://www.ivpn.net/){target="_blank"}

    If you are using [IVPN](https://www.ivpn.net/){target="_blank"}, you need to generate the WireGuard config manually. Follow the guide base on your OS.

    [Windows](https://www.ivpn.net/setup/windows-10-wireguard/){target="_blank"}, [macOS](https://www.ivpn.net/setup/macos-wireguard/){target="_blank"}, [Linux](https://www.ivpn.net/setup/linux-wireguard/){target="_blank"}

    Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "NVPN"
    ### NVPN {#nvpn}

    [Official Website](https://www.nvpn.net/){target="_blank"}

    Follow the guide [here](https://support.nvpn.net/Knowledgebase/Article/View/428/0/how-to-use-our-wireguard#windows){target="_blank"} to create the config.

    Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "OVPN"
    ### OVPN {#ovpn}

    [Official Website](https://www.ovpn.com/en?ref=glinet){target="_blank"}

    1. Login [www.ovpn.com](https://www.ovpn.com/en?ref=glinet){target="_blank"}, find the menu below to get WireGuard configuration files.

        ![ovpn dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/get_wireguard_configuration_files.jpg){class="glboxshadow"}

    2. Click **Generate WireGuard keys**, choose the server you wanted, then download the config.

        ![ovpn generate wireguard keys](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/download_wireguard_configuration_files.jpg){class="glboxshadow"}

    3. Open the config by text edit software, copy the content.

        The config may contain IPv6 address. To avoid compatibility and connectivity issues, open the .conf file and remove IPv6 address. The highlighted content is the IPv6 content, as shown below.

        ![remove wireguard ipv6 content](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/remove_wireguard_ipv6_content.jpg){class="glboxshadow"}
    
    4. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

    5. You can also use [mobile app](../faq/mobile_app.md) to setup OVPN.

??? "PrivateVPN"
    ### PrivateVPN {#privatevpn}

    [Official Website](https://affiliate.privatevpn.com/scripts/click.php?a_aid=5e3a511658bc3){target="_blank"}

    1. Login then access the [Control panel](https://privatevpn.com/control-panel){target="_blank"}
    
        ![PrivateVPN Control panel](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_1.jpg){class="glboxshadow"}
    
    2. Select a server
    
        ![select a server](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_2.jpg){class="glboxshadow"}
    
    3. Click **GENERATE CONFIG**, then copy the config.
    
        ![generate config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_3.jpg){class="glboxshadow"}

    4. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "PrivadoVPN"
    ### PrivadoVPN {#privadovpn}

    [Official Website](https://privadovpn.com/#a_aid=GLINET){target="_blank"}

    Access PrivadoVPN website and log in.

    At the dashboard, find the Manual Configuration section, click WireGuard. Select the server you want to connect to, then click Download Configuration.

    ![privadovpn wireguard manual configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privadovpn/privadovpn_wireguard_manual_configuration.png){class="glboxshadow"}

    ![privadovpn wireguard manual configuration download](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privadovpn/privadovpn_wireguard_manual_configuration_download.png){class="glboxshadow"}

    Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "Proton VPN"
    ### Proton VPN {#proton-vpn}

    [Official Website](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"}

    If you are using [Proton VPN](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"}, please follow the guide [here](https://protonvpn.com/support/wireguard-configurations/){target="_blank"} to generate the WireGuard configuration file.

    Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "SpiderVPN"
    ### SpiderVPN {#spidervpn}

    [Official Website](https://spidervpn.org/#a_aid=5ddfa0372e7ff){target="_blank"}

    1. Login [www.spidervpn.org](https://spidervpn.org/#a_aid=5ddfa0372e7ff), find the section to get your VPN configuration. Follow the steps to get the configuration.

        ![get spider vpn configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/spidervpn/spidervpn_config_1.jpg){class="glboxshadow"}

    2. Download the vpn configuration

        ![download spider vpn configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/spidervpn/spidervpn_config_2.jpg){class="glboxshadow"}

    3. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "StarVPN"
    ### StarVPN {#starvpn}

    [Official Website](https://www.starvpn.com/dashboard/aff.php?aff=91){target="_blank"}

    1. **Register an account with StarVPN**

        Head on over to their [pricing plan](https://www.starvpn.com/#pricing){target="_blank"} options and choose a VPN plan that suits your needs. You can register on checkout or directly [here](https://www.starvpn.com/dashboard/register.php){target="_blank"}.

    2. **Download WireGuard Configuration**

        Log in to the StarVPN member area [dashboard](https://www.starvpn.com/dashboard){target="_blank"}. Click on **WireGuard Config** to download the configuration file. Each slot will contain a unique wireguard configuration file.

        ![starvpn wireguard config download](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/wgconfigdl.png){class="glboxshadow"}

        **Tips**: If you want to use the AmneziaWG obfuscation techniques, click on **AmneziaWG Config** to download the configuration file. Each slot will contain a unique AmneziaWG configuration file. 
    
        ![starvpn amneziawg config download](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/amneziawgdl.png){class="glboxshadow"}

    3. **Edit configuration file (Optional)**
    
        The config may contain IPv6 address. To avoid compatibility and connectivity issues, open the .conf file and remove IPv6 address, as shown below.

        ![startvpn wireguard configuration remove ipv6 content](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/remove_ipv6.jpg){class="glboxshadow"}

    4. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to upload the configuration file to your GL.iNet router.

    References:
    
    - [WireGuard VPN Setup with StarVPN on GL.iNet Router](https://www.starvpn.com/wireguard-setup-on-gl-inet-router/){target="_blank"}
    - [AmneziaWG VPN Setup with StarVPN](https://www.starvpn.com/amnezia-vpn-setup-with-starvpn){target="_blank"}

??? "StrongVPN"
    ### StrongVPN {#strongvpn}

    [Official Website](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"}

    1. If you are using [StrongVPN](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"}, sign in at [https://wg.strongvpn.com](https://wg.strongvpn.com){target="_blank"}
    
    2. Select a location from the drop down menu, click **GENERATE**, open the downloaded text file.
    
        ![strongvpn wireguard configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/strongvpn/strongvpn_wireguard_configuration_generator.png){class="glboxshadow"}
    
    3. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

    4. You can also use [mobile app](../faq/mobile_app.md) to setup StrongVPN.

??? "TRUST.ZONE"
    ### TRUST.ZONE {#trustzone}

    [Official Website](https://trustzonevpn.info/r.php?RID=B-byr1v-MDAxNzE3NjgxMjM4){target="_blank"}

    1. Access [https://trust.zone/setup](https://trust.zone/setup) and log in.
    
    2. Scroll down to the WireGuard section, choose the port you want, then download a config of specific server or a zip file of all configs.

    3. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "VPN.AC"
    ### VPN.AC {#vpnac}

    [Official Website](https://vpn.ac/aff.php?aff=1424){target="_blank"}

    1. If you are using [VPN.AC](https://vpn.ac/aff.php?aff=1424){target="_blank"}, you need to log in to the control panel and find WireGuard Manager from the "Services" menu.
    
        ![VPN.AC WireGuard Manager](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnac/vpn.ac_wireguard_manager.jpg){class="glboxshadow"}
    
    2. Create the config and download.
    
        ![VPN.AC create wireguard profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnac/vpn.ac_create_wireguard_profiles.jpg){class="glboxshadow"}

    3. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

??? "VPN Safe"
    ### VPN Safe {#vpn-safe}

    [Official Website](https://secure.vpnsafe.net/aff.php?aff=6){target="_blank"}

    1. Log in to the **VPN Safe Dashboard** and click your active VPN service.

        ![vpnsafe1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe1.jpg){class="glboxshadow"}

    2. On the Product Details, scroll down to find **WireGuard Configuration**.

        ![vpnsafe2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe2.jpg){class="glboxshadow"}

    3. There are two ways to download VPN Safe WireGuard configurations, the difference being the number of configurations you need:
    
        - If you need to download a single configuration, select a server you want to connect to from the dropdown list, then click **Download Config**. You can also use the WireGuard app to scan the QR code on the right for quick connection.

            ![vpnsafe3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe3.jpg){class="glboxshadow"}

            ![vpnsafe4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe4.jpg){class="glboxshadow"}

        - If you need to download all configurations, click **Download All** and you will get a ZIP pack. Unzip it and you will get all the available configuration files.

            ![vpnsafe5](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe5.jpg){class="glboxshadow"}

    4. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

    Reference: [How to Add a VPN Safe WireGuard Config to a GL.iNet Router](https://www.youtube.com/watch?v=W-ycLZPeygA&list=PLY3TuHSEidyQ&index=12){target="_blank"}

??? "VPNUK"
    ### VPNUK {#vpnuk}

    [Official Website](https://www.vpnuk.net/){target="_blank"}

    1. Log in to the [WireGuard Config Manager](https://clientcp.vpnuk.info/vpnuk/clients/wireguard_v2.php){target="_blank"} using your active VPNUK username and password.

        ![vpnuk1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk1.png){class="glboxshadow"}
    
    2. Click **Add New Config** at the bottom to generate a WireGuard® configuration file.

        ![vpnuk2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk2.png){class="glboxshadow"}

    3. The system will fetch your WireGuard® configuration file from the VPNUK server. Click **Config** on the right to download it. If you want to connect with the WireGuard app, click the **QR** button and scan the QR code with the app.

        ![vpnuk3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk3.png){class="glboxshadow"}

    4. Then log in to your router's web Admin Panel and upload this configuration file. Follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

    Reference: [Setting up WireGuard® VPNUK on GL.iNet Routers](https://www.vpnuk.net/setup-wireguard-vpn-on-glinet-routers/){target="_blank"}

??? "VPN Unlimited(KeepSolid)"
    ### VPN Unlimited(KeepSolid) {#vpn-unlimitedkeepsolid}

    [Official Website](https://www.vpnunlimited.com/){target="_blank"}

    1. If you are using [VPN Unlimited](https://www.vpnunlimited.com/){target="_blank"}, sign in to your [User Office](https://my.keepsolid.com/){target="_blank"} > select the VPN Unlimited® application > click **Manage**.
    
        ![vpn unlimited setup on gl.inet router](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/01.jpg){class="glboxshadow"}
    
    2. Press the field under **Device** and click **Manually create a new device…** > set it's custom name, for example WireGuard > choose appropriate location of the **Server** > select the **WireGuard**® protocol from the dropdown menu > click **Generate**.
    
        ![vpn unlimited setup on gl.inet router](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/02.jpg){class="glboxshadow"}
    
    3. The configuration parameters will then appear below in the text format.
    
        ![vpn unlimited setup on gl.inet router](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/03.jpg){class="glboxshadow"}

        Combine the configuration as below.

        <p>
        [Interface]<br>
        PrivateKey = <i>paste the PrivateKey from your User Office</i><br>
        ListenPort = <i>paste the ListenPort details</i><br>
        Address = <i>paste Address information</i><br>
        DNS = <i>paste DNS details from the User Office</i><br>
        <br>
        [Peer]<br>
        PublicKey = <i>paste PublicKey from the User Office</i><br>
        PresharedKey = <i>paste PresharedKey details</i><br>
        AllowedIPs = <i>paste AllowedIPs details</i><br>
        Endpoint = <i>paste Endpoint information</i><br>
        </p>

    4. Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.
 
    Reference: [How to Configure WireGuard Client on GLiNet Router](https://www.vpnunlimited.com/help/manuals/wireguard-setup-on-glinet-router){target="_blank"}

??? "12VPX"
    ### 12VPX {#12vpx}

    [Official Website](https://12vpx.com/?aff=1174){target="_blank"}

    If you are using [12VPX](https://12vpx.com/?aff=1174){target="_blank"}, log in and access [this page](https://12vpx.com/setup/wireguard){target="_blank"}, you will see the configs of all servers.

    Then follow [this guide](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) to continue.

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
