# Magazyn sieciowy {#network-storage}

## Wprowadzenie {#introduction}

Magazyn sieciowy umożliwia udostępnianie plików z dysku USB lub karty microSD podłączonej do routera. Urządzenia w sieci mogą uzyskiwać dostęp do udostępnionych folderów za pomocą obsługiwanego protokołu udostępniania plików, zgodnie ze skonfigurowanymi uprawnieniami dostępu.

W zależności od modelu routery GL.iNet mają gniazdo karty microSD (TF), port USB do podłączania pamięci USB i przenośnych zewnętrznych dysków twardych lub oba te złącza. Pliki można udostępniać przez Samba, WebDAV lub DLNA, w zależności od usług obsługiwanych przez dany model. Obsługiwane systemy plików obejmują NTFS, FAT32 i ext4.

!!! Note 

    1. Dyski twarde USB mogą wymagać więcej energii, niż może dostarczyć port USB routera. Użyj zewnętrznego zasilacza, jeśli dysk tego wymaga.

    2. Niektóre modele mają port USB, ale nie obsługują magazynu sieciowego z powodu ograniczonej pojemności wewnętrznej pamięci flash.

    3. Panel administratora WWW umożliwia konfigurowanie udostępnionych folderów, ale nie zarządzanie plikami. Do zarządzania plikami na urządzeniu pamięci masowej użyj zgodnego klienta opisanego poniżej lub [aplikacji mobilnej](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Obsługiwane modele {#supported-models}

Poniższa tabela zawiera modele obsługujące magazyn sieciowy oraz usługi dostępne w każdym z nich.

Magazyn sieciowy nie jest obsługiwany w modelach z wewnętrzną pamięcią flash o pojemności 32 MB lub mniejszej.

| Model routera                          | Samba | WebDAV | DLNA | Port USB | Karta MicroSD |
| :------------------------------------- | :---: | :---: | :---: | :------: | :----------: |
| GL-MT6000 (Fortify) | √ | √ | √ | √ | - |
| GL-MG1300 (Mango 2) | √ | - | - | √ | - |
| GL-BE14000 (Flint 4) | √ | √ | √ | √ | - |
| GL-BE10000 (Slate 7 Pro)               | √     | √     | √     | √        | -            |
| GL-E5800 (Mudi 7)                      | √     | √     | √     | √        | -            |
| GL-MT3600BE (Beryl 7)                  | √     | √     | √     | √        | -            |
| GL-MT5000 (Brume 3)                    | √     | √     | √     | √        | -            |
| GL-BE9300 (Flint 3)                    | √     | √     | √     | √        | -            |
| GL-BE6500 (Flint 3e)                   | √     | √     | √     | √        | -            |
| GL-BE3600 (Slate 7)                    | √     | √     | √     | √        | -            |
| GL-X2000 (Spitz Plus)                  | √     | √     | √     | √        | -            |
| GL-MT6000 (Flint2)                    | √     | √     | √     | √        | -            |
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

## Podłączanie urządzenia pamięci masowej {#connect-storage-device}

Aby włożyć kartę microSD (TF), wyłącz router, włóż kartę, a następnie ponownie włącz router.

Podłącz dysk USB do portu USB routera. Jeśli dysk wymaga zewnętrznego zasilacza, podłącz również zasilacz.

Zaloguj się do panelu administratora routera i przejdź do **APPLICATIONS** -> **Network Storage**.

![network storage](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Gdy router wykryje urządzenie pamięci masowej, na stronie pojawią się jego szczegóły, jak pokazano poniżej.

![network storage, disk found](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Konfiguracja Samba {#set-up-samba}

1. Włącz przełącznik **Enable Samba** i kliknij **Apply**.

    ![enable samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}


    * **Allow Access Samba from WAN**: Włącz tę opcję, aby umożliwić urządzeniom w sieci po stronie WAN routera dostęp do usługi Samba.

2. Kliknij **Quick Setup Share**, aby skonfigurować udostępniony folder.

    ![samba quick setup share](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Dodaj użytkownika i kliknij **Next**. Ten krok jest pomijany, jeśli istnieje już konto użytkownika do udostępniania plików.

    ![samba quick setup share, add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Kliknij ikonę trójkąta, aby rozwinąć listę folderów. Wybierz folder do udostępnienia, a następnie kliknij **Next**. Aby udostępnić wszystkie foldery w danej pozycji pamięci masowej, wybierz jej nazwę (na przykład `disk1_part1`).

    ![samba quick setup share, add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Skonfiguruj folder udostępniony.

    Ze względów bezpieczeństwa pozostaw opcję **Anonymous Access** wyłączoną.

    Nowy użytkownik jest domyślnie dodawany do **Read-Only User**. Aby umożliwić mu modyfikowanie lub usuwanie plików, usuń go z **Read-Only User** i dodaj do **Read-Write User**. Kliknij **Apply**, aby zapisać ustawienia.

    ![samba quick setup share, shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Skopiuj łącze dostępu do folderu.

    Strona wyświetla łącza dostępu dla systemu Windows oraz systemów uniksopodobnych, w tym macOS, Linux, Android i iOS.
    
    Użyj odpowiedniego łącza, aby uzyskać dostęp do udostępnionego folderu. Instrukcje znajdziesz w sekcji [Klient Samba](#samba-client).

    ![samba quick setup share, folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Uwaga:** Jeśli opcja **Allow Access Samba from WAN** jest włączona i uzyskujesz dostęp do udostępnionego folderu z sieci po stronie WAN routera, zastąp adres IP LAN w łączu dostępu (domyślnie 192.168.8.1) adresem IP WAN routera, wyświetlanym na stronie **INTERNET** w panelu administratora WWW.

---

## Konfiguracja WebDAV {#set-up-webdav}

1. Włącz przełącznik **Enable WebDAV** i kliknij **Apply**.

    ![enable webdav](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: Włącz tę opcję, aby umożliwić urządzeniom w sieci po stronie WAN routera dostęp do usługi WebDAV.

    * **WebDAV Protocol**: **HTTP** nie szyfruje ruchu. **HTTPS** szyfruje ruch i używa certyfikatu z podpisem własnym.

    * **WebDAV Port**: Zachowaj domyślny port, chyba że koliduje z inną usługą. Jeśli go zmienisz, użyj portu z zalecanego zakresu 1024–65535.


2. Kliknij **Quick Setup Share**, aby skonfigurować udostępniony folder.

    ![Szybka konfiguracja udostępniania przez WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Dodaj użytkownika i kliknij **Next**. Ten krok jest pomijany, jeśli istnieje już konto użytkownika do udostępniania plików.

    ![webdav quick setup share, add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Kliknij ikonę trójkąta, aby rozwinąć listę folderów. Wybierz folder do udostępnienia, a następnie kliknij **Next**. Aby udostępnić wszystkie foldery w danej pozycji pamięci masowej, wybierz jej nazwę (na przykład `disk1_part1`).

    ![webdav quick setup share, add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Skonfiguruj folder udostępniony.

    Ze względów bezpieczeństwa pozostaw opcję **Anonymous Access** wyłączoną.

    Nowy użytkownik jest domyślnie dodawany do **Read-Only User**. Aby umożliwić mu modyfikowanie lub usuwanie plików, usuń go z **Read-Only User** i dodaj do **Read-Write User**. Kliknij **Apply**, aby zapisać ustawienia.

    ![webdav quick setup share, shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Skopiuj łącze dostępu do folderu.

    Strona wyświetla łącza dostępu dla systemu Windows oraz systemów uniksopodobnych, w tym macOS, Linux, Android i iOS.
    
    Użyj odpowiedniego łącza, aby uzyskać dostęp do udostępnionego folderu. Instrukcje znajdziesz w sekcji [Klient WebDAV](#webdav-client).

    ![webdav quick setup share, folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Uwaga:** Jeśli opcja **Allow Access WebDAV from WAN** jest włączona i uzyskujesz dostęp do udostępnionego folderu z sieci po stronie WAN routera, zastąp adres IP LAN w łączu dostępu (domyślnie 192.168.8.1) adresem IP WAN routera, wyświetlanym na stronie **INTERNET** w panelu administratora WWW.

---

## Konfiguracja DLNA {#set-up-dlna}

1. Włącz **Enable DLNA** i kliknij **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. W razie potrzeby zmień **Share Path**.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Podłącz telewizor Smart TV zgodny z DLNA do sieci routera, a następnie użyj odtwarzacza multimedialnego telewizora, aby znaleźć serwer DLNA.

---

## Klient Samba {#samba-client}

=== "Windows"

    Poniższy przykład dotyczy systemu Windows 11. Kroki są podobne w systemie Windows 10, choć opcje menu mogą się różnić.

    Otwórz Eksplorator plików i kliknij prawym przyciskiem myszy **Ten komputer** (w lewym panelu). Z wyświetlonego menu kontekstowego wybierz **Pokaż więcej opcji** -> **Dodaj lokalizację sieciową**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Kliknij **Wybierz niestandardową lokalizację sieciową**, a następnie kliknij **Dalej**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Wprowadź łącze dostępu dla systemu Windows wyświetlone w ustawieniach Samba, a następnie kliknij **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Wprowadź nazwę tej lokalizacji sieciowej, a następnie kliknij **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Kliknij **Zakończ**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Jeśli pojawi się monit, wprowadź nazwę użytkownika i hasło do udostępniania plików, a następnie kliknij **OK**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Użyj Findera, aby uzyskać dostęp do udostępnionego folderu przez SMB.

    Otwórz Findera i wybierz **Go** -> **Connect to Server** z paska menu. Wklej łącze dostępu dla systemów uniksopodobnych wyświetlone w ustawieniach Samba.

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Gdy pojawi się monit, wprowadź nazwę użytkownika i hasło utworzone podczas konfiguracji udostępnionego folderu.
    
    Jeśli opcja **Anonymous Access** jest włączona, wybierz zamiast tego **Guest**.

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Kliknij **Continue**. Połączony serwer pojawi się na pasku bocznym Findera.

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Wiele aplikacji na Androida obsługuje udostępnianie plików SMB. Poniższy przykład wykorzystuje [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    Na ekranie głównym stuknij **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Stuknij **New Location**.
    
    ![Nowa lokalizacja w Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Stuknij **SMB**.

    ![Wybór usługi SMB w Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Wprowadź **Host**, **Username**, **Password**. Jeśli korzystasz z dostępu anonimowego, zaznacz pole wyboru **Anonymous**.

    ![Ustawienia połączenia SMB w Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    Aplikacja iOS [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} obsługuje udostępnianie plików SMB. Możesz też użyć innych aplikacji, takich jak [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Poniższe przykłady pokazują, jak uzyskać dostęp do udostępnionego folderu za pomocą każdej z aplikacji.

    - Przewodnik połączenia z serwerem Samba za pomocą aplikacji [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"}.

        Otwórz aplikację **Files**. Jeśli została wcześniej usunięta, zainstaluj ją ponownie z App Store.

        ![search files on iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Stuknij kartę **Browse** u dołu ekranu, a następnie przycisk **More** (trzy kropki) w prawym górnym rogu.
        
        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Stuknij **Connect to Server**. Wprowadź łącze dostępu dla systemów uniksopodobnych uzyskane w sekcji [Konfiguracja Samba](#set-up-samba), a następnie stuknij **Connect**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Wybierz **Registered User** i wprowadź nazwę użytkownika i hasło do udostępniania plików w polach **Name** i **Password**. Jeśli opcja **Anonymous Access** jest włączona, wybierz zamiast tego **Guest**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Stuknij **Next**, aby połączyć się z serwerem i wyświetlić dostępne udostępnione foldery.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        Połączony serwer pojawi się w sekcji **Shared** na karcie **Browse**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Przewodnik połączenia z serwerem Samba za pomocą aplikacji [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

        Stuknij przycisk plus w prawym dolnym rogu.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Stuknij **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Stuknij **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Wprowadź nazwę połączenia w polu **Title**, łącze dostępu w polu **URL** oraz nazwę użytkownika i hasło do udostępniania plików w polach **Login** i **Password**. Jeśli opcja **Anonymous Access** jest włączona, pozostaw pola **Login** i **Password** puste.

        Stuknij **Done**, aby zapisać połączenie.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## Klient WebDAV {#webdav-client}

=== "Windows"

    Istnieje wiele programów obsługujących WebDAV, np. [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}, [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.
    
    Poniżej przedstawiono przykład z użyciem RaiDrive.

    Kliknij przycisk **Add** u góry.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    W obszarze **Storage** kliknij **NAS** -> **WebDAV**.

    W obszarze **Address** zaznacz lub odznacz pole wyboru obok **Address**, aby wybrać HTTPS lub HTTP, a następnie wprowadź adres. Użyj protokołu skonfigurowanego w ustawieniach WebDAV routera.

    W obszarze **Account** wprowadź nazwę użytkownika i hasło do udostępniania plików. Jeśli opcja **Anonymous Access** jest włączona na routerze, wybierz zamiast tego **Anonymous**.

    Kliknij **Connect**. Udostępniony folder pojawi się w Eksploratorze plików pod wybraną literą dysku.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    Istnieje wiele aplikacji obsługujących WebDAV, np. [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    Poniżej przedstawiono przykład z użyciem FE File Explorer.

    Kliknij przycisk **Add** u góry.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Wybierz **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Wprowadź ustawienia połączenia. Jeśli opcja **Anonymous Access** jest włączona na routerze, pozostaw pola **User Name** i **Password** puste. Kliknij **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    Podczas łączenia przez HTTPS może pojawić się ostrzeżenie dotyczące certyfikatu, ponieważ router używa certyfikatu z podpisem własnym. Przed zaakceptowaniem certyfikatu upewnij się, że adres serwera jest zgodny z adresem routera.

=== "Android"

    Istnieje wiele aplikacji Android obsługujących WebDAV; poniżej przedstawiono przykład z użyciem [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Uwaga:** Cx File Explorer nie obsługuje dostępu anonimowego w połączeniach WebDAV.

    Na ekranie głównym stuknij **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Stuknij **New Location**.
    
    ![Nowa lokalizacja w Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Stuknij **WebDAV**.

    ![Wybór usługi WebDAV w Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Wprowadź **Host**, **Port**, **Username**, **Password**.

    ![Ustawienia połączenia WebDAV w Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Istnieje wiele aplikacji iOS obsługujących WebDAV; poniżej przedstawiono przykład z użyciem [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Stuknij przycisk plus w prawym dolnym rogu.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Stuknij **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Stuknij **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Wprowadź nazwę połączenia w polu **Title**, łącze dostępu w polu **URL** oraz nazwę użytkownika i hasło do udostępniania plików w polach **Login** i **Password**.

    Stuknij **Done**, aby zapisać połączenie.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Korzystanie z aplikacji mobilnej {#using-mobile-app}

Panel administratora WWW umożliwia konfigurowanie udostępnionych folderów, ale nie zarządzanie plikami. Możesz używać [aplikacji mobilnej](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} do zarządzania plikami po połączeniu z routerem przez sieć lokalną.

- Po połączeniu z routerem przez aplikację za pośrednictwem **sieci lokalnej** możesz wyświetlać urządzenie pamięci masowej i jego pojemność oraz odczytywać i zapisywać pliki.

- Po połączeniu z routerem przez aplikację za pośrednictwem **chmury** możesz wyświetlać urządzenie pamięci masowej i jego pojemność, ale nie możesz odczytywać ani zapisywać plików.

---

Powiązane artykuły:

- [macOS nie może zapisywać do udziału Samba](../faq/macos_cannot_write_samba.md)
- [Używanie WinSCP do uzyskiwania dostępu do udostępnionych plików](../tutorials/winscp_share_file.md)

Masz pytania? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
