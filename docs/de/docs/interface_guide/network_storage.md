# Network Storage {#network-storage}

## Einführung {#introduction}

Mit Network Storage können Sie Dateien von einem an den Router angeschlossenen USB-Laufwerk oder einer microSD-Karte freigeben. Geräte im Netzwerk können über ein unterstütztes Dateifreigabeprotokoll und entsprechend den konfigurierten Zugriffsberechtigungen auf freigegebene Ordner zugreifen.

Je nach Modell verfügen GL.iNet-Router über einen microSD-(TF)-Kartensteckplatz, einen USB-Port für USB-Sticks und tragbare externe Festplatten oder beides. Sie können Dateien über Samba, WebDAV oder DLNA freigeben, abhängig davon, welche Dienste Ihr Modell unterstützt. Unterstützte Dateisysteme sind NTFS, FAT32 und ext4.

!!! Note 

    1. USB-Festplatten benötigen möglicherweise mehr Strom, als der USB-Port des Routers liefern kann. Verwenden Sie eine externe Stromversorgung, falls das Laufwerk diese benötigt.

    2. Einige Modelle besitzen einen USB-Port, unterstützen jedoch wegen des begrenzten internen Flash-Speichers kein Network Storage.

    3. Im webbasierten Admin Panel können Sie freigegebene Ordner konfigurieren, aber keine Dateien verwalten. Verwenden Sie zur Dateiverwaltung einen kompatiblen Client wie unten beschrieben oder die [mobile App](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Unterstützte Modelle {#supported-models}

Die folgende Tabelle zeigt die Modelle, die Network Storage unterstützen, und die jeweils verfügbaren Dienste.

Modelle mit 32 MB internem Flash-Speicher oder weniger unterstützen Network Storage nicht.

| Routermodell                           | Samba | WebDAV | DLNA | USB-Port | MicroSD-Karte |
| :------------------------------------- | :---: | :---: | :---: | :------: | :-----------: |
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

## Speichergerät anschließen {#connect-storage-device}

Schalten Sie zum Einsetzen einer microSD-(TF)-Karte den Router aus, setzen Sie die Karte ein und schalten Sie den Router anschließend wieder ein.

Schließen Sie ein USB-Laufwerk an den USB-Port des Routers an. Falls das Laufwerk eine externe Stromversorgung benötigt, schließen Sie diese ebenfalls an.

Melden Sie sich am webbasierten Admin Panel des Routers an und gehen Sie zu **APPLICATIONS** -> **Network Storage**.

![network storage](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Sobald der Router das Speichergerät erkennt, zeigt die Seite dessen Details wie unten dargestellt an.

![network storage, disk found](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Samba einrichten {#set-up-samba}

1. Aktivieren Sie **Enable Samba** und klicken Sie auf **Apply**.

    ![samba 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN**: Aktivieren Sie diese Option, damit Geräte im Netzwerk auf der WAN-Seite des Routers auf den Samba-Dienst zugreifen können.


2. Klicken Sie auf **Quick Setup Share**, um einen freigegebenen Ordner einzurichten.

    ![samba 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Fügen Sie einen Benutzer hinzu und klicken Sie auf **Next**. Dieser Schritt wird übersprungen, wenn bereits ein Benutzerkonto für die Dateifreigabe vorhanden ist.

    ![samba 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Klicken Sie auf das Dreiecksymbol, um die Ordnerliste aufzuklappen. Wählen Sie einen Ordner zur Freigabe aus und klicken Sie auf **Next**. Um alle Ordner unter einem Speichereintrag freizugeben, wählen Sie dessen Namen aus (zum Beispiel `disk1_part1`).

    ![samba 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Richten Sie den freigegebenen Ordner ein.

    Der neue Benutzer wird standardmäßig zu **Read-Only User** hinzugefügt. Damit er Dateien ändern oder löschen kann, entfernen Sie ihn aus **Read-Only User** und fügen Sie ihn zu **Read-Write User** hinzu. Klicken Sie auf **Apply**, um die Einstellungen zu speichern.

    Lassen Sie **Anonymous Access** aus Sicherheitsgründen deaktiviert.

    ![samba 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Kopieren Sie den Zugriffslink für den Ordner.

    Die Seite zeigt Zugriffslinks für Windows und Unix-ähnliche Betriebssysteme an, darunter macOS, Linux, Android und iOS.

    Verwenden Sie den passenden Link, um auf den freigegebenen Ordner zuzugreifen. Eine Anleitung finden Sie unter [Samba-Client](#samba-client).

    ![samba 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Hinweis:** Wenn **Allow Access Samba from WAN** aktiviert ist und Sie aus dem Netzwerk auf der WAN-Seite des Routers auf den freigegebenen Ordner zugreifen, ersetzen Sie die LAN-IP-Adresse im Zugriffslink (standardmäßig 192.168.8.1) durch die WAN-IP-Adresse des Routers. Diese wird auf der Seite **INTERNET** im webbasierten Admin Panel angezeigt.

---

## WebDAV einrichten {#set-up-webdav}

1. Aktivieren Sie **Enable WebDAV** und klicken Sie auf **Apply**.

    ![webdav 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: Aktivieren Sie diese Option, damit Geräte im Netzwerk auf der WAN-Seite des Routers auf den WebDAV-Dienst zugreifen können.

    * **WebDAV Protocol**: **HTTP** verschlüsselt den Datenverkehr nicht. **HTTPS** verschlüsselt den Datenverkehr und verwendet ein selbstsigniertes Zertifikat.

    * **WebDAV Port**: Behalten Sie den Standardport bei, sofern kein Konflikt mit einem anderen Dienst besteht. Wenn Sie ihn ändern, verwenden Sie einen Port im empfohlenen Bereich von 1024–65535.


2. Klicken Sie auf **Quick Setup Share**, um einen freigegebenen Ordner einzurichten.

    ![Schnelleinrichtung einer WebDAV-Freigabe](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Fügen Sie einen Benutzer hinzu und klicken Sie auf **Next**. Dieser Schritt wird übersprungen, wenn bereits ein Benutzerkonto für die Dateifreigabe vorhanden ist.

    ![webdav 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Klicken Sie auf das Dreiecksymbol, um die Ordnerliste aufzuklappen. Wählen Sie einen Ordner zur Freigabe aus und klicken Sie auf **Next**. Um alle Ordner unter einem Speichereintrag freizugeben, wählen Sie dessen Namen aus (zum Beispiel `disk1_part1`).

    ![webdav 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Richten Sie den freigegebenen Ordner ein.

    Der neue Benutzer wird standardmäßig zu **Read-Only User** hinzugefügt. Damit er Dateien ändern oder löschen kann, entfernen Sie ihn aus **Read-Only User** und fügen Sie ihn zu **Read-Write User** hinzu. Klicken Sie auf **Apply**, um die Einstellungen zu speichern.

    Lassen Sie **Anonymous Access** aus Sicherheitsgründen deaktiviert.

    ![webdav 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Kopieren Sie den Zugriffslink für den Ordner.

    Die Seite zeigt Zugriffslinks für Windows und Unix-ähnliche Betriebssysteme an, darunter macOS, Linux, Android und iOS.

    Verwenden Sie den passenden Link, um auf den freigegebenen Ordner zuzugreifen. Eine Anleitung finden Sie unter [WebDAV-Client](#webdav-client).

    ![webdav 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Hinweis:** Wenn **Allow Access WebDAV from WAN** aktiviert ist und Sie aus dem Netzwerk auf der WAN-Seite des Routers auf den freigegebenen Ordner zugreifen, ersetzen Sie die LAN-IP-Adresse im Zugriffslink (standardmäßig 192.168.8.1) durch die WAN-IP-Adresse des Routers. Diese wird auf der Seite **INTERNET** im webbasierten Admin Panel angezeigt.

---

## DLNA einrichten {#set-up-dlna}

1. Aktivieren Sie **Enable DLNA** und klicken Sie auf **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. Ändern Sie bei Bedarf den **Share Path**.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Verbinden Sie einen DLNA-kompatiblen Smart-TV mit dem Netzwerk des Routers und suchen Sie anschließend mit dessen Mediaplayer nach dem DLNA-Server.

---

## Samba-Client {#samba-client}

=== "Windows"

    Das folgende Beispiel verwendet Windows 11. Die Schritte sind unter Windows 10 ähnlich, die Menüoptionen können jedoch abweichen.

    Öffnen Sie den Datei-Explorer und klicken Sie dann mit der rechten Maustaste auf **This PC** (im linken Bereich). Wählen Sie im Kontextmenü **Show more options** -> **Add a network location**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Klicken Sie auf **Choose a custom network location** und dann auf **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Geben Sie den in den Samba-Einstellungen angezeigten Windows-Zugriffslink ein und klicken Sie auf **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Geben Sie einen Namen für diesen Netzwerkspeicherort ein und klicken Sie auf **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Klicken Sie auf **Finish**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Geben Sie bei Aufforderung Ihren Benutzernamen und Ihr Passwort für die Dateifreigabe ein und klicken Sie auf **OK**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Verwenden Sie den Finder, um über SMB auf den freigegebenen Ordner zuzugreifen.

    Öffnen Sie den Finder und wählen Sie in der Menüleiste **Go** -> **Connect to Server**. Fügen Sie den in den Samba-Einstellungen angezeigten Unix-Zugriffslink ein.

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Geben Sie bei Aufforderung den Benutzernamen und das Passwort ein, die Sie beim Einrichten des freigegebenen Ordners erstellt haben.

    Wenn **Anonymous Access** aktiviert ist, wählen Sie stattdessen **Guest**.

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Klicken Sie auf **Continue**. Der verbundene Server erscheint in der Seitenleiste des Finders.

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Viele Android-Apps unterstützen die Dateifreigabe über SMB. Das folgende Beispiel verwendet [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    Tippen Sie auf der Startseite auf **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Tippen Sie auf **New Location**.

    ![Neuer Speicherort in Cx File Explorer](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Tippen Sie auf **SMB**.

    ![Auswahl des SMB-Dienstes in Cx File Explorer](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Geben Sie **Host**, **Username** und **Password** ein. Wenn Sie anonymen Zugriff verwenden, aktivieren Sie das Kontrollkästchen **Anonymous**.

    ![SMB-Verbindungseinstellungen in Cx File Explorer](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    Die iOS-App [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} unterstützt die Dateifreigabe über SMB. Sie können auch andere Apps wie [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} verwenden.

    Die folgenden Beispiele zeigen, wie Sie mit den beiden Apps auf den freigegebenen Ordner zugreifen.

    - Anleitung zum Verbinden mit einem Samba-Server über die [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"}-App.

        Öffnen Sie die **Files**-App. Falls Sie sie zuvor entfernt haben, installieren Sie sie erneut aus dem App Store.

        ![search files on iphone](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Tippen Sie unten auf die Registerkarte **Browse** und anschließend oben rechts auf **More** (drei Punkte).

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Tippen Sie auf **Connect to Server**. Geben Sie den unter [Samba einrichten](#set-up-samba) erhaltenen Unix-Zugriffslink ein und tippen Sie auf **Connect**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Wählen Sie **Registered User** und geben Sie Ihren Benutzernamen und Ihr Passwort für die Dateifreigabe in die Felder **Name** und **Password** ein. Wenn **Anonymous Access** aktiviert ist, wählen Sie stattdessen **Guest**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Tippen Sie auf **Next**, um sich mit dem Server zu verbinden und die verfügbaren freigegebenen Ordner anzuzeigen.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        Der verbundene Server erscheint unter **Shared** auf der Registerkarte **Browse**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Anleitung zum Verbinden mit einem Samba-Server über die [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}-App.

        Tippen Sie unten rechts auf die Plus-Schaltfläche.

        ![documents samba](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Tippen Sie auf **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Tippen Sie auf **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Geben Sie in **Title** einen Namen für die Verbindung, in **URL** den Zugriffslink und in **Login** und **Password** Ihre Zugangsdaten für die Dateifreigabe ein. Wenn **Anonymous Access** aktiviert ist, lassen Sie **Login** und **Password** leer.

        Tippen Sie auf **Done**, um die Verbindung zu speichern.

        ![documents samba](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV-Client {#webdav-client}

=== "Windows"

    Es gibt viele Programme mit WebDAV-Unterstützung, zum Beispiel [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} und [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.

    Das folgende Beispiel verwendet RaiDrive.

    Klicken Sie oben auf die Schaltfläche **Add**.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    Klicken Sie im Bereich **Storage** auf **NAS** -> **WebDAV**.

    Aktivieren oder deaktivieren Sie im Bereich **Address** das Kontrollkästchen neben **Address**, um HTTPS oder HTTP auszuwählen, und geben Sie die Adresse ein. Verwenden Sie das in den WebDAV-Einstellungen des Routers konfigurierte Protokoll.

    Geben Sie im Bereich **Account** Ihren Benutzernamen und Ihr Passwort für die Dateifreigabe ein. Wenn **Anonymous Access** auf dem Router aktiviert ist, wählen Sie stattdessen **Anonymous**.

    Klicken Sie auf **Connect**. Der freigegebene Ordner erscheint im Datei-Explorer unter dem ausgewählten Laufwerksbuchstaben.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    Es gibt viele Apps mit WebDAV-Unterstützung, zum Beispiel [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"} und [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    Das folgende Beispiel verwendet FE File Explorer.

    Klicken Sie oben auf die Schaltfläche **Add**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Wählen Sie **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Geben Sie die Verbindungseinstellungen ein. Wenn **Anonymous Access** auf dem Router aktiviert ist, lassen Sie **User Name** und **Password** leer. Klicken Sie auf **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    Beim Verbinden über HTTPS kann eine Zertifikatswarnung erscheinen, weil der Router ein selbstsigniertes Zertifikat verwendet. Prüfen Sie vor dem Akzeptieren des Zertifikats, ob die Serveradresse mit der Adresse Ihres Routers übereinstimmt.

=== "Android"

    Es gibt viele Android-Apps mit WebDAV-Unterstützung. Hier ist ein Beispiel mit [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Hinweis:** Cx File Explorer unterstützt bei WebDAV-Verbindungen keinen anonymen Zugriff.

    Tippen Sie auf der Startseite auf **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Tippen Sie auf **New Location**.

    ![Neuer Speicherort in Cx File Explorer](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Tippen Sie auf **WebDAV**.

    ![Auswahl des WebDAV-Dienstes in Cx File Explorer](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Geben Sie **Host**, **Port**, **Username** und **Password** ein.

    ![WebDAV-Verbindungseinstellungen in Cx File Explorer](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Es gibt viele iOS-Apps mit WebDAV-Unterstützung. Hier ist ein Beispiel mit [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Tippen Sie unten rechts auf die Plus-Schaltfläche.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Tippen Sie auf **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Tippen Sie auf **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Geben Sie in **Title** einen Namen für die Verbindung, in **URL** den Zugriffslink und in **Login** und **Password** Ihre Zugangsdaten für die Dateifreigabe ein.

    Tippen Sie auf **Done**, um die Verbindung zu speichern.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/de/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Mobile App verwenden {#using-mobile-app}

Im webbasierten Admin Panel können Sie freigegebene Ordner konfigurieren, aber keine Dateien verwalten. Mit der [mobilen App](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} können Sie Dateien verwalten, wenn Sie über das lokale Netzwerk mit dem Router verbunden sind.

- Wenn Sie über die App im **lokalen Netzwerk** eine Verbindung zum Router herstellen, können Sie das Speichergerät und dessen Kapazität anzeigen sowie Dateien lesen und schreiben.

- Wenn Sie über die App über die **Cloud** eine Verbindung zum Router herstellen, können Sie das Speichergerät und dessen Kapazität anzeigen, aber keine Dateien lesen oder schreiben.

---

Weiterführende Artikel:

- [macOS kann nicht auf eine Samba-Freigabe schreiben](../faq/macos_cannot_write_samba.md)
- [Mit WinSCP auf freigegebene Dateien zugreifen](../tutorials/winscp_share_file.md)

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
