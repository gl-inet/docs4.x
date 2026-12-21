# Network Storage {#network-storage}

## Introduction {#introduction}

Network storage lets you share files from a USB drive or microSD card connected to your router. Devices on the network can access shared folders using a supported file-sharing protocol and the configured access permissions.

Depending on the model, GL.iNet routers have a microSD (TF) card slot, a USB port for USB flash drives and portable external hard drives, or both. You can share files using Samba, WebDAV, or DLNA, depending on which services your model supports. Supported file systems include NTFS, FAT32, and ext4.

!!! Note

    1. USB hard drives may require more power than the router's USB port can provide. Use an external power supply if required by the drive.

    2. Some models have a USB port but do not support network storage because of limited internal flash storage.

    3. The web Admin Panel lets you configure shared folders but does not provide file management. To manage files on your storage device, use a compatible client as described below or the [mobile app](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Supported Models {#supported-models}

The following table lists models that support network storage and the services available on each model.

Network storage is not supported on models with 32 MB or less of internal flash storage.

| Router Model                           | Samba | WebDAV | DLNA | USB Port | MicroSD Card |
| :------------------------------------- | :---: | :---: | :---: | :------: | :----------: |
| GL-MT6000 (Fortify)                    | √     | √     | √     | √        | -            |
| GL-MG1300 (Mango 2)                    | √     | -     | -     | √        | -            |
| GL-BE14000 (Flint 4)                   | √     | √     | √     | √        | -            |
| GL-BE10000 (Slate 7 Pro)               | √     | √     | √     | √        | -            |
| GL-E5800 (Mudi 7)                      | √     | √     | √     | √        | -            |
| GL-MT3600BE (Beryl 7)                  | √     | √     | √     | √        | -            |
| GL-MT5000 (Brume 3)                    | √     | √     | √     | √        | -            |
| GL-BE9300 (Flint 3)                    | √     | √     | √     | √        | -            |
| GL-BE6500 (Flint 3e)                   | √     | √     | √     | √        | -            |
| GL-BE3600 (Slate 7)                    | √     | √     | √     | √        | -            |
| GL-X2000 (Spitz Plus)                  | √     | √     | √     | √        | -            |
| GL-MT6000 (Flint 2)                    | √     | √     | √     | √        | -            |
| GL-XE3000 (Puli AX)                    | √     | √     | √     | √        | √            |
| GL-X3000 (Spitz AX)                    | √     | √     | √     | √        | √            |
| GL-MT3000 (Beryl AX)                   | √     | √     | √     | √        | -            |
| GL-MT2500/GL-MT2500A (Brume 2)         | √     | √     | √     | √        | -            |
| GL-AXT1800 (Slate AX)                  | √     | √     | √     | √        | √            |
| GL-AX1800 (Flint)                      | √     | √     | √     | √        | -            |
| GL-A1300 (Slate Plus)                  | √     | √     | √     | √        | -            |
| GL-S1300 (Convexa-S)                   | √     | √     | √     | √        | -            |
| GL-SFT1200 (Opal)<br>**FW 4.8+**     | √     | -     | -     | √        | -            |
| GL-E750V2 (Mudi V2)<br>**FW 4.8+**   | √     | -     | -     | √        | √            |
| GL-AR750S-EXT (Slate)<br>**FW 4.7+** | √     | -     | -     | √        | √            |

## Connect Storage Device {#connect-storage-device}

To insert a microSD (TF) card, power off the router, insert the card, then power the router back on.

Plug a USB drive into the router's USB port. If the drive requires an external power supply, connect it as well.

Log in to the router's web Admin Panel and go to **APPLICATIONS** -> **Network Storage**.

![network storage](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Once the router detects the storage device, the page displays its details, as shown below.

![network storage, disk found](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Set Up Samba {#set-up-samba}

1. Toggle on **Enable Samba** and click **Apply**.

    ![enable samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN**: Enable this option to allow devices on the router's WAN-side network to access the Samba service.

2. Click **Quick Setup Share** to set up a shared folder.

    ![samba quick setup share](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Add a user and click **Next**. This step is skipped if a file-sharing user account already exists.

    ![samba add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Click the triangle icon to expand the folder list. Select a folder to share, then click **Next**. To share all folders under a storage entry, select its name (for example, `disk1_part1`).

    ![samba add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Set up the shared folder.

    The new user is added to **Read-Only User** by default. To allow the user to modify or delete files, remove the user from **Read-Only User** and add the user to **Read-Write User**. Click **Apply** to save the settings.

    For security, leave **Anonymous Access** disabled.

    ![samba shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Copy the folder access link.

    The page displays access links for Windows and Unix-like operating systems, including macOS, Linux, Android, and iOS.

    Use the appropriate link to access the shared folder. For instructions, see [Samba Client](#samba-client).

    ![samba folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Note:** If **Allow Access Samba from WAN** is enabled and you access the shared folder from the router's WAN-side network, replace the LAN IP address in the access link (192.168.8.1 by default) with the router's WAN IP address, shown on the **INTERNET** page of the web Admin Panel.

---

## Set Up WebDAV {#set-up-webdav}

1. Toggle on **Enable WebDAV** and click **Apply**.

    ![enable webdav](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: Enable this option to allow devices on the router's WAN-side network to access the WebDAV service.

    * **WebDAV Protocol**: **HTTP** does not encrypt traffic. **HTTPS** encrypts traffic and uses a self-signed certificate.

    * **WebDAV Port**: Keep the default port unless it conflicts with another service. If you change it, use a port in the recommended range of 1024–65535.

2. Click **Quick Setup Share** to set up a shared folder.

    ![WebDAV quick sharing setup](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Add a user and click **Next**. This step is skipped if a file-sharing user account already exists.

    ![webdav add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Click the triangle icon to expand the folder list. Select a folder to share, then click **Next**. To share all folders under a storage entry, select its name (for example, `disk1_part1`).

    ![webdav add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Set up the shared folder.

    The new user is added to **Read-Only User** by default. To allow the user to modify or delete files, remove the user from **Read-Only User** and add the user to **Read-Write User**. Click **Apply** to save the settings.

    For security, leave **Anonymous Access** disabled.

    ![webdav shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Copy the folder access link.

    The page displays access links for Windows and Unix-like operating systems, including macOS, Linux, Android, and iOS.

    Use the appropriate link to access the shared folder. For instructions, see [WebDAV Client](#webdav-client).

    ![webdav folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Note:** If **Allow Access WebDAV from WAN** is enabled and you access the shared folder from the router's WAN-side network, replace the LAN IP address in the access link (192.168.8.1 by default) with the router's WAN IP address, shown on the **INTERNET** page of the web Admin Panel.

---

## Set Up DLNA {#set-up-dlna}

1. Toggle on **Enable DLNA** and click **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. Change the **Share Path** if needed.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Connect a DLNA-compatible smart TV to the router's network, then use the TV's media player to find the DLNA server.

---

## Samba Client {#samba-client}

=== "Windows"

    The following example uses Windows 11. The steps are similar on Windows 10, although menu options may differ.

    Open File Explorer and right-click **This PC** in the left pane. Select **Show more options** -> **Add a network location**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Click **Choose a custom network location** and then click **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Enter the Windows access link shown in the Samba settings, then click **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Enter a name for this network location, then click **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Click **Finish**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    If prompted, enter your file-sharing username and password, then click **OK**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Use Finder to access the shared folder over SMB.

    Open Finder and select **Go** -> **Connect to Server** from the menu bar. Paste the Unix-like access link shown in the Samba settings.

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    When prompted, enter the username and password you created during the shared folder setup.
    
    If **Anonymous Access** is enabled, select **Guest** instead.

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Click **Continue**. The connected server appears in the Finder sidebar.

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Many Android apps support SMB file sharing. The following example uses [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    On the home screen, tap **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Tap **New Location**.

    ![Cx File Explorer new location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Tap **SMB**.

    ![Cx File Explorer SMB service selection](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Enter the **Host**, **Username**, and **Password**. If you are using anonymous access, select the **Anonymous** checkbox.

    ![Cx File Explorer SMB connection settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    The iOS [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} app supports SMB file sharing. You can also use other apps, such as [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    The following examples show how to access the shared folder using each app.

    - Connecting to a Samba server with the [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} app.

        Open the **Files** app. If you previously removed it, reinstall it from the App Store.

        ![search files on iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Tap the **Browse** tab at the bottom of the screen, then tap the **More** (three dots) button in the top-right corner.
        
        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Tap **Connect to Server**. Enter the Unix-like access link obtained in [Set Up Samba](#set-up-samba), then tap **Connect**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Select **Registered User** and enter your file-sharing username and password in the **Name** and **Password** fields. If **Anonymous Access** is enabled, select **Guest** instead.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Tap **Next** to connect to the server and view the available shared folders.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        The connected server appears under **Shared** in the **Browse** tab.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Connecting to a Samba server with the [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} app.

        Tap the plus button in the bottom-right corner.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Tap **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Tap **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Enter a name for the connection in **Title**, the access link in **URL**, and your file-sharing username and password in **Login** and **Password**. If **Anonymous Access** is enabled, leave **Login** and **Password** empty.

        Tap **Done** to save the connection.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV Client {#webdav-client}

=== "Windows"

    Many Windows applications support WebDAV, including [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}, and [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.

    The following example uses RaiDrive.

    Click the **Add** button at the top.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    In the **Storage** area, click **NAS** -> **WebDAV**.

    In the **Address** area, select or clear the checkbox next to **Address** to choose HTTPS or HTTP, then enter the address. Use the protocol configured in the router's WebDAV settings.

    In the **Account** area, enter your file-sharing username and password. If **Anonymous Access** is enabled on the router, select **Anonymous** instead.

    Click **Connect**. The shared folder appears in File Explorer under the selected drive letter.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    Many apps on macOS support WebDAV, for example, [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"} and [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    The following example uses FE File Explorer.

    Click the **Add** button at the top.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Select **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Enter the connection settings. If **Anonymous Access** is enabled on the router, leave **User Name** and **Password** empty. Click **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    When connecting over HTTPS, a certificate warning may appear because the router uses a self-signed certificate. Confirm that the server address matches your router before accepting the certificate.

=== "Android"

    Many Android apps support WebDAV. The following example uses [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Note:** Cx File Explorer does not support anonymous access for WebDAV connections.

    On the home screen, tap **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Tap **New Location**.

    ![Cx File Explorer new location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Tap **WebDAV**.

    ![Cx File Explorer WebDAV service selection](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Enter the **Host**, **Port**, **Username**, and **Password**.

    ![Cx File Explorer WebDAV connection settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Many iOS apps support WebDAV. The following example uses [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Tap the plus button in the bottom-right corner.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Tap **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Tap **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Enter a name for the connection in **Title**, the access link in **URL**, and your file-sharing username and password in **Login** and **Password**.

    Tap **Done** to save the connection.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Using Mobile App {#using-mobile-app}

The web Admin Panel lets you configure shared folders but does not provide file management. You can use the [mobile app](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} to manage files when connected to the router over the local network.

- When you connect to the router through the app over the **local network**, you can view the storage device and its capacity, and read and write files.

- When you connect to the router through the app via the **cloud**, you can view the storage device and its capacity, but cannot read or write files.

---

Related Articles:

- [macOS cannot write to a Samba share](../faq/macos_cannot_write_samba.md)
- [Use WinSCP to access your share files](../tutorials/winscp_share_file.md)

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
