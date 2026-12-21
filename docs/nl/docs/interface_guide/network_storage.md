# Network Storage {#network-storage}

## Inleiding {#introduction}

Met netwerkopslag kun je bestanden delen vanaf een USB-station of microSD-kaart die op je router is aangesloten. Apparaten op het netwerk kunnen gedeelde mappen openen via een ondersteund protocol voor bestandsdeling en volgens de ingestelde toegangsrechten.

Afhankelijk van het model hebben GL.iNet-routers een microSD (TF)-kaartsleuf, een USB-poort voor USB-flashstations en draagbare externe harde schijven, of beide. Je kunt bestanden delen via Samba, WebDAV of DLNA, afhankelijk van de diensten die je model ondersteunt. Ondersteunde bestandssystemen zijn onder andere NTFS, FAT32 en ext4.

!!! Note

    1. USB-harde schijven kunnen meer stroom nodig hebben dan de USB-poort van de router kan leveren. Gebruik een externe voeding als de schijf dit vereist.

    2. Sommige modellen hebben een USB-poort, maar ondersteunen geen netwerkopslag vanwege de beperkte interne flashopslag.

    3. Via het webbeheerpaneel kun je gedeelde mappen instellen, maar geen bestanden beheren. Gebruik hiervoor een geschikte client zoals hieronder beschreven of de [mobiele app](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Ondersteunde modellen {#supported-models}

De volgende tabel toont de modellen die netwerkopslag ondersteunen en de beschikbare diensten per model.

Netwerkopslag wordt niet ondersteund op modellen met 32 MB of minder interne flashopslag.

| Routermodel                           | Samba | WebDAV | DLNA | USB-poort | MicroSD-kaart |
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

## Opslagapparaat aansluiten {#connect-storage-device}

Schakel de router uit voordat je een microSD (TF)-kaart plaatst. Plaats de kaart en schakel de router weer in.

Sluit een USB-station aan op de USB-poort van de router. Sluit ook een externe voeding aan als het station die vereist.

Meld je aan bij het webbeheerpaneel en ga naar **APPLICATIONS** -> **Network Storage**.

![network storage](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Zodra de router het opslagapparaat detecteert, toont de pagina de details ervan, zoals hieronder weergegeven.

![network storage, disk found](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Samba instellen {#set-up-samba}

1. Schakel **Enable Samba** in en klik op **Apply**.

    ![enable samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN**: schakel deze optie in om apparaten op het netwerk aan de WAN-zijde van de router toegang tot de Samba-dienst te geven.

2. Klik op **Quick Setup Share** om een gedeelde map in te stellen.

    ![samba quick setup share](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Voeg een gebruiker toe en klik op **Next**. Deze stap wordt overgeslagen als er al een gebruikersaccount voor bestandsdeling bestaat.

    ![samba add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Klik op het driehoekpictogram om de mappenlijst uit te vouwen. Selecteer een map om te delen en klik op **Next**. Selecteer de naam van een opslagitem (bijvoorbeeld `disk1_part1`) om alle onderliggende mappen te delen.

    ![samba add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Stel de gedeelde map in.

    De nieuwe gebruiker wordt standaard toegevoegd aan **Read-Only User**. Verwijder de gebruiker uit **Read-Only User** en voeg deze toe aan **Read-Write User** om het wijzigen of verwijderen van bestanden toe te staan. Klik op **Apply** om de instellingen op te slaan.

    Laat **Anonymous Access** om veiligheidsredenen uitgeschakeld.

    ![samba shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Kopieer de toegangslink voor de map.

    De pagina toont toegangslinks voor Windows en Unix-achtige besturingssystemen, waaronder macOS, Linux, Android en iOS.

    Gebruik de juiste link om de gedeelde map te openen. Zie [Samba-client](#samba-client) voor instructies.

    ![samba folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Opmerking:** als **Allow Access Samba from WAN** is ingeschakeld en je de gedeelde map opent vanaf het netwerk aan de WAN-zijde van de router, vervang je het LAN-IP-adres in de toegangslink (standaard 192.168.8.1) door het WAN-IP-adres van de router. Dit staat op de pagina **INTERNET** van het webbeheerpaneel.

---

## WebDAV instellen {#set-up-webdav}

1. Schakel **Enable WebDAV** in en klik op **Apply**.

    ![enable webdav](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: schakel deze optie in om apparaten op het netwerk aan de WAN-zijde van de router toegang tot de WebDAV-dienst te geven.

    * **WebDAV Protocol**: **HTTP** versleutelt het verkeer niet. **HTTPS** versleutelt het verkeer en gebruikt een zelfondertekend certificaat.

    * **WebDAV Port**: behoud de standaardpoort tenzij deze conflicteert met een andere dienst. Gebruik bij een wijziging een poort binnen het aanbevolen bereik van 1024–65535.

2. Klik op **Quick Setup Share** om een gedeelde map in te stellen.

    ![Snel delen via WebDAV instellen](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Voeg een gebruiker toe en klik op **Next**. Deze stap wordt overgeslagen als er al een gebruikersaccount voor bestandsdeling bestaat.

    ![webdav add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Klik op het driehoekpictogram om de mappenlijst uit te vouwen. Selecteer een map om te delen en klik op **Next**. Selecteer de naam van een opslagitem (bijvoorbeeld `disk1_part1`) om alle onderliggende mappen te delen.

    ![webdav add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Stel de gedeelde map in.

    De nieuwe gebruiker wordt standaard toegevoegd aan **Read-Only User**. Verwijder de gebruiker uit **Read-Only User** en voeg deze toe aan **Read-Write User** om het wijzigen of verwijderen van bestanden toe te staan. Klik op **Apply** om de instellingen op te slaan.

    Laat **Anonymous Access** om veiligheidsredenen uitgeschakeld.

    ![webdav shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Kopieer de toegangslink voor de map.

    De pagina toont toegangslinks voor Windows en Unix-achtige besturingssystemen, waaronder macOS, Linux, Android en iOS.

    Gebruik de juiste link om de gedeelde map te openen. Zie [WebDAV-client](#webdav-client) voor instructies.

    ![webdav folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Opmerking:** als **Allow Access WebDAV from WAN** is ingeschakeld en je de gedeelde map opent vanaf het netwerk aan de WAN-zijde van de router, vervang je het LAN-IP-adres in de toegangslink (standaard 192.168.8.1) door het WAN-IP-adres van de router. Dit staat op de pagina **INTERNET** van het webbeheerpaneel.

---

## DLNA instellen {#set-up-dlna}

1. Schakel **Enable DLNA** in en klik op **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. Wijzig **Share Path** indien nodig.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Verbind een DLNA-compatibele smart-tv met het netwerk van de router en gebruik vervolgens de mediaspeler van de tv om de DLNA-server te zoeken.

---

## Samba-client {#samba-client}

=== "Windows"

    In het volgende voorbeeld wordt Windows 11 gebruikt. De stappen zijn vergelijkbaar in Windows 10, maar menuopties kunnen verschillen.

    Open File Explorer, klik links met de rechtermuisknop op **This PC** en kies **Show more options** -> **Add a network location**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Klik op **Choose a custom network location** en vervolgens op **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Voer de Windows-toegangslink uit de Samba-instellingen in en klik op **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Voer een naam in voor deze netwerklocatie en klik op **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Klik op **Finish**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Voer desgevraagd je gebruikersnaam en wachtwoord voor bestandsdeling in en klik op **OK**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Gebruik Finder om de gedeelde map via SMB te openen.

    Open Finder en selecteer **Go** -> **Connect to Server** in de menubalk. Plak de Unix-achtige toegangslink uit de Samba-instellingen.

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Voer desgevraagd de gebruikersnaam en het wachtwoord in die je tijdens het instellen van de gedeelde map hebt aangemaakt.

    Selecteer in plaats daarvan **Guest** als **Anonymous Access** is ingeschakeld.

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Klik op **Continue**. De verbonden server verschijnt in de zijbalk van Finder.

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Veel Android-apps ondersteunen bestandsdeling via SMB. In het volgende voorbeeld wordt [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"} gebruikt.

    Tik op het beginscherm op **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Tik op **New Location**.

    ![Nieuwe locatie in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Tik op **SMB**.

    ![SMB kiezen in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Voer **Host**, **Username** en **Password** in. Selecteer bij anonieme toegang het selectievakje **Anonymous**.

    ![SMB-verbindingsinstellingen in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    De iOS-app [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} ondersteunt bestandsdeling via SMB. Je kunt ook andere apps gebruiken, zoals [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    De volgende voorbeelden laten zien hoe je de gedeelde map met elke app opent.

    - Via de app [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} met Samba verbinden.

        Open de app **Files**. Als je deze eerder hebt verwijderd, installeer je de app opnieuw via de App Store.

        ![search files on iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Tik op het tabblad **Browse** onderaan het scherm en vervolgens op de knop **More** (drie puntjes) rechtsboven.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Tik op **Connect to Server**. Voer de Unix-achtige toegangslink uit [Samba instellen](#set-up-samba) in en tik op **Connect**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Selecteer **Registered User** en voer je gebruikersnaam en wachtwoord voor bestandsdeling in bij **Name** en **Password**. Selecteer in plaats daarvan **Guest** als **Anonymous Access** is ingeschakeld.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Tik op **Next** om verbinding te maken met de server en de beschikbare gedeelde mappen te bekijken.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        De verbonden server verschijnt onder **Shared** op het tabblad **Browse**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Via de app [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} met Samba verbinden.

        Tik rechtsonder op de plusknop.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Tik op **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Tik op **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Voer een naam voor de verbinding in bij **Title**, de toegangslink bij **URL** en je gebruikersnaam en wachtwoord voor bestandsdeling bij **Login** en **Password**. Laat **Login** en **Password** leeg als **Anonymous Access** is ingeschakeld.

        Tik op **Done** om de verbinding op te slaan.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV-client {#webdav-client}

=== "Windows"

    Veel Windows-toepassingen ondersteunen WebDAV, waaronder [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} en [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.

    In het volgende voorbeeld wordt RaiDrive gebruikt.

    Klik bovenaan op de knop **Add**.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    Klik onder **Storage** op **NAS** -> **WebDAV**.

    Schakel onder **Address** het selectievakje naast **Address** in of uit om HTTPS of HTTP te kiezen en voer vervolgens het adres in. Gebruik het protocol dat is ingesteld in de WebDAV-instellingen van de router.

    Voer onder **Account** je gebruikersnaam en wachtwoord voor bestandsdeling in. Selecteer in plaats daarvan **Anonymous** als **Anonymous Access** op de router is ingeschakeld.

    Klik op **Connect**. De gedeelde map verschijnt in File Explorer onder de geselecteerde stationsletter.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    Veel apps ondersteunen WebDAV, zoals [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"} en [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    In het volgende voorbeeld wordt FE File Explorer gebruikt.

    Klik bovenaan op de knop **Add**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Selecteer **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Voer de verbindingsinstellingen in. Laat **User Name** en **Password** leeg als **Anonymous Access** op de router is ingeschakeld. Klik op **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    Bij verbinding via HTTPS kan een certificaatwaarschuwing verschijnen omdat de router een zelfondertekend certificaat gebruikt. Controleer of het serveradres overeenkomt met je router voordat je het certificaat accepteert.

=== "Android"

    Veel Android-apps ondersteunen WebDAV. In het volgende voorbeeld wordt [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"} gebruikt.

    **Opmerking:** Cx File Explorer ondersteunt geen anonieme toegang voor WebDAV-verbindingen.

    Tik op het beginscherm op **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Tik op **New Location**.

    ![Nieuwe locatie in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Tik op **WebDAV**.

    ![WebDAV kiezen in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Voer **Host**, **Port**, **Username** en **Password** in.

    ![WebDAV-verbindingsinstellingen in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Veel iOS-apps ondersteunen WebDAV. In het volgende voorbeeld wordt [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} gebruikt.

    Tik rechtsonder op de plusknop.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Tik op **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Tik op **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Voer een naam voor de verbinding in bij **Title**, de toegangslink bij **URL** en je gebruikersnaam en wachtwoord voor bestandsdeling bij **Login** en **Password**.

    Tik op **Done** om de verbinding op te slaan.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Mobiele app gebruiken {#using-mobile-app}

Via het webbeheerpaneel kun je gedeelde mappen instellen, maar geen bestanden beheren. Met de [mobiele app](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} kun je bestanden beheren wanneer je via het lokale netwerk met de router bent verbonden.

- Wanneer je via het **lokale netwerk** met de app verbinding maakt met de router, kun je het opslagapparaat en de capaciteit bekijken en bestanden lezen en schrijven.

- Wanneer je via de **cloud** met de app verbinding maakt met de router, kun je het opslagapparaat en de capaciteit bekijken, maar geen bestanden lezen of schrijven.

---

Gerelateerde artikelen:

- [macOS kan niet schrijven naar een Samba-share](../faq/macos_cannot_write_samba.md)
- [Gedeelde bestanden openen met WinSCP](../tutorials/winscp_share_file.md)

Heb je nog vragen? Bezoek ons [Community Forum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
