# Network Storage {#network-storage}

## Introduction {#introduction}

Med nätverkslagring kan du dela filer från en USB-enhet eller ett microSD-kort som är anslutet till routern. Enheter i nätverket kan öppna delade mappar med ett kompatibelt fildelningsprotokoll och enligt de konfigurerade åtkomstbehörigheterna.

Beroende på modell har GL.iNet-routrar en microSD (TF)-kortplats, en USB-port för USB-minnen och bärbara externa hårddiskar eller båda. Du kan dela filer via Samba, WebDAV eller DLNA, beroende på vilka tjänster modellen stöder. Filsystem som stöds är bland annat NTFS, FAT32 och ext4.

!!! Note

    1. USB-hårddiskar kan behöva mer ström än routerns USB-port kan leverera. Använd extern strömförsörjning om hårddisken kräver det.

    2. Vissa modeller har en USB-port men stöder inte nätverkslagring på grund av begränsat internt flashminne.

    3. I webbadministrationspanelen kan du konfigurera delade mappar, men inte hantera filer. Använd en kompatibel klient enligt beskrivningen nedan eller [mobilappen](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} för att hantera filer på lagringsenheten.

## Supported Models {#supported-models}

Följande tabell visar vilka modeller som stöder nätverkslagring och vilka tjänster som är tillgängliga för varje modell.

Nätverkslagring stöds inte på modeller med 32 MB eller mindre internt flashminne.

| Routermodell                           | Samba | WebDAV | DLNA | USB-port | MicroSD-kort |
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

Stäng av routern, sätt i microSD (TF)-kortet och slå sedan på routern igen.

Anslut en USB-enhet till routerns USB-port. Anslut även extern strömförsörjning om enheten kräver det.

Logga in och öppna **APPLICATIONS** -> **Network Storage**.

![network storage](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

När routern har identifierat lagringsenheten visar sidan dess information, som i bilden nedan.

![network storage, disk found](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Set Up Samba {#set-up-samba}

1. Aktivera **Enable Samba** och klicka på **Apply**.

    ![enable samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN**: Aktivera alternativet för att tillåta enheter i nätverket på routerns WAN-sida att komma åt Samba-tjänsten.

2. Klicka på **Quick Setup Share** för att konfigurera en delad mapp.

    ![samba quick setup share](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Lägg till en användare och klicka på **Next**. Steget hoppas över om ett användarkonto för fildelning redan finns.

    ![samba add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Klicka på triangelikonen för att visa mapplistan. Välj en mapp att dela och klicka på **Next**. Välj namnet på en lagringspost (till exempel `disk1_part1`) för att dela alla underliggande mappar.

    ![samba add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Set up the shared folder.

    Den nya användaren läggs som standard till i **Read-Only User**. Ta bort användaren från **Read-Only User** och lägg till användaren i **Read-Write User** för att tillåta ändring eller borttagning av filer. Klicka på **Apply** för att spara inställningarna.

    Låt **Anonymous Access** vara inaktiverat av säkerhetsskäl.

    ![samba shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Kopiera mappens åtkomstlänk.

    Sidan visar åtkomstlänkar för Windows och Unix-liknande operativsystem, inklusive macOS, Linux, Android och iOS.

    Använd rätt länk för att öppna den delade mappen. Se [Samba-klient](#samba-client) för instruktioner.

    ![samba folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Obs!** Om **Allow Access Samba from WAN** är aktiverat och du öppnar den delade mappen från nätverket på routerns WAN-sida ska du ersätta LAN-IP-adressen i åtkomstlänken (192.168.8.1 som standard) med routerns WAN-IP-adress. Den visas på sidan **INTERNET** i webbadministrationspanelen.

---

## Set Up WebDAV {#set-up-webdav}

1. Aktivera **Enable WebDAV** och klicka på **Apply**.

    ![enable webdav](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: Aktivera alternativet för att tillåta enheter i nätverket på routerns WAN-sida att komma åt WebDAV-tjänsten.

    * **WebDAV Protocol**: **HTTP** krypterar inte trafiken. **HTTPS** krypterar trafiken och använder ett självsignerat certifikat.

    * **WebDAV Port**: Behåll standardporten om den inte står i konflikt med en annan tjänst. Om du ändrar den ska du använda en port inom det rekommenderade intervallet 1024–65535.

2. Klicka på **Quick Setup Share** för att konfigurera en delad mapp.

    ![Snabbinställning av WebDAV-delning](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Lägg till en användare och klicka på **Next**. Steget hoppas över om ett användarkonto för fildelning redan finns.

    ![webdav add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Klicka på triangelikonen för att visa mapplistan. Välj en mapp att dela och klicka på **Next**. Välj namnet på en lagringspost (till exempel `disk1_part1`) för att dela alla underliggande mappar.

    ![webdav add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Set up the shared folder.

    Den nya användaren läggs som standard till i **Read-Only User**. Ta bort användaren från **Read-Only User** och lägg till användaren i **Read-Write User** för att tillåta ändring eller borttagning av filer. Klicka på **Apply** för att spara inställningarna.

    Låt **Anonymous Access** vara inaktiverat av säkerhetsskäl.

    ![webdav shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Kopiera mappens åtkomstlänk.

    Sidan visar åtkomstlänkar för Windows och Unix-liknande operativsystem, inklusive macOS, Linux, Android och iOS.

    Använd rätt länk för att öppna den delade mappen. Se [WebDAV-klient](#webdav-client) för instruktioner.

    ![webdav folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Obs!** Om **Allow Access WebDAV from WAN** är aktiverat och du öppnar den delade mappen från nätverket på routerns WAN-sida ska du ersätta LAN-IP-adressen i åtkomstlänken (192.168.8.1 som standard) med routerns WAN-IP-adress. Den visas på sidan **INTERNET** i webbadministrationspanelen.

---

## Set Up DLNA {#set-up-dlna}

1. Aktivera **Enable DLNA** och klicka på **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. Ändra **Share Path** vid behov.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Anslut en DLNA-kompatibel smart-tv till routerns nätverk och använd sedan tv:ns mediaspelare för att hitta DLNA-servern.

---

## Samba Client {#samba-client}

=== "Windows"

    Följande exempel använder Windows 11. Stegen är liknande i Windows 10, men menyalternativen kan skilja sig åt.

    Öppna Utforskaren, högerklicka på **This PC** och välj **Show more options** -> **Add a network location**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Klicka på **Choose a custom network location** och **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Ange åtkomstlänken för Windows som visas i Samba-inställningarna och klicka på **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Ange ett namn för nätverksplatsen och klicka på **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Click **Finish**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Ange användarnamn och lösenord för fildelning om du uppmanas till det och klicka på **OK**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Använd Finder för att öppna den delade mappen via SMB.

    Öppna Finder och välj **Go** -> **Connect to Server** i menyraden. Klistra in åtkomstlänken för Unix-liknande system som visas i Samba-inställningarna.

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Ange användarnamnet och lösenordet som du skapade när du konfigurerade den delade mappen när du uppmanas till det.

    Om **Anonymous Access** är aktiverat väljer du **Guest** i stället.

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Klicka på **Continue**. Den anslutna servern visas i Finders sidofält.

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Många Android-appar stöder fildelning via SMB. Följande exempel använder [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    Tryck på **NETWORK** på startskärmen.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Tryck på **New Location**.

    ![Ny plats i Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Tryck på **SMB**.

    ![Val av SMB i Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Ange **Host**, **Username** och **Password**. Markera **Anonymous** för anonym åtkomst.

    ![Anslutningsinställningar för SMB i Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    iOS-appen [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} stöder fildelning via SMB. Du kan också använda andra appar, till exempel [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Följande exempel visar hur du öppnar den delade mappen med respektive app.

    - Ansluta till en Samba-server med appen [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"}.

        Öppna appen **Files**. Om du tidigare har tagit bort den installerar du den igen från App Store.

        ![search files on iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Tryck på fliken **Browse** längst ned på skärmen och sedan på knappen **More** (tre punkter) i det övre högra hörnet.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Tryck på **Connect to Server**. Ange åtkomstlänken för Unix-liknande system från [Konfigurera Samba](#set-up-samba) och tryck på **Connect**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Välj **Registered User** och ange användarnamn och lösenord för fildelning i fälten **Name** och **Password**. Om **Anonymous Access** är aktiverat väljer du **Guest** i stället.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Tryck på **Next** för att ansluta till servern och visa de tillgängliga delade mapparna.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        Den anslutna servern visas under **Shared** på fliken **Browse**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Ansluta till en Samba-server med appen [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

        Tryck på plusknappen i det nedre högra hörnet.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Tryck på **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Tryck på **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Ange ett namn för anslutningen i **Title**, åtkomstlänken i **URL** och användarnamn och lösenord för fildelning i **Login** och **Password**. Om **Anonymous Access** är aktiverat lämnar du **Login** och **Password** tomma.

        Tryck på **Done** för att spara anslutningen.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV Client {#webdav-client}

=== "Windows"

    Många Windows-program stöder WebDAV, bland annat [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} och [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.

    Följande exempel använder RaiDrive.

    Klicka på knappen **Add** högst upp.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    Klicka på **NAS** -> **WebDAV** under **Storage**.

    Markera eller avmarkera kryssrutan bredvid **Address** under **Address** för att välja HTTPS eller HTTP och ange sedan adressen. Använd protokollet som är konfigurerat i routerns WebDAV-inställningar.

    Ange användarnamn och lösenord för fildelning under **Account**. Om **Anonymous Access** är aktiverat på routern väljer du **Anonymous** i stället.

    Klicka på **Connect**. Den delade mappen visas i Utforskaren under den valda enhetsbeteckningen.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    WebDAV stöds av appar som [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"} och [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    Följande exempel använder FE File Explorer.

    Klicka på knappen **Add** högst upp.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Select **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Ange anslutningsinställningarna. Om **Anonymous Access** är aktiverat på routern lämnar du **User Name** och **Password** tomma. Klicka på **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    När du ansluter via HTTPS kan en certifikatvarning visas eftersom routern använder ett självsignerat certifikat. Kontrollera att serveradressen stämmer överens med din router innan du accepterar certifikatet.

=== "Android"

    Många Android-appar stöder WebDAV. Följande exempel använder [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Obs!** Cx File Explorer stöder inte anonym åtkomst för WebDAV-anslutningar.

    Tryck på **NETWORK** på startskärmen.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Tryck på **New Location**.

    ![Ny plats i Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Tryck på **WebDAV**.

    ![Val av WebDAV i Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Ange **Host**, **Port**, **Username** och **Password**.

    ![Anslutningsinställningar för WebDAV i Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Många iOS-appar stöder WebDAV. Följande exempel använder [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Tryck på plusknappen i det nedre högra hörnet.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Tryck på **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Tryck på **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Ange ett namn för anslutningen i **Title**, åtkomstlänken i **URL** och användarnamn och lösenord för fildelning i **Login** och **Password**.

    Tryck på **Done** för att spara anslutningen.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Using Mobile App {#using-mobile-app}

I webbadministrationspanelen kan du konfigurera delade mappar, men inte hantera filer. Du kan använda [mobilappen](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} för att hantera filer när du är ansluten till routern via det lokala nätverket.

- När du ansluter till routern med appen via det **lokala nätverket** kan du visa lagringsenheten och dess kapacitet samt läsa och skriva filer.

- När du ansluter till routern med appen via **molnet** kan du visa lagringsenheten och dess kapacitet, men inte läsa eller skriva filer.

---

Relaterade artiklar:

- [macOS kan inte skriva till en Samba-resurs](../faq/macos_cannot_write_samba.md)
- [Använd WinSCP för att komma åt delade filer](../tutorials/winscp_share_file.md)

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
