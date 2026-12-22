# Network Storage {#network-storage}

## Introduction {#introduction}

L'archiviazione di rete consente di condividere file da un'unità USB o una scheda microSD collegata al router. I dispositivi della rete possono accedere alle cartelle condivise utilizzando un protocollo di condivisione file supportato e in base alle autorizzazioni di accesso configurate.

A seconda del modello, i router GL.iNet dispongono di uno slot per schede microSD (TF), una porta USB per chiavette USB e dischi rigidi esterni portatili, oppure entrambi. Puoi condividere file tramite Samba, WebDAV o DLNA, a seconda dei servizi supportati dal modello. I file system supportati includono NTFS, FAT32 ed ext4.

!!! Note

    1. I dischi rigidi USB possono richiedere più energia di quella fornita dalla porta USB del router. Usa un alimentatore esterno se richiesto dall'unità.

    2. Alcuni modelli hanno una porta USB ma non supportano l’archiviazione di rete a causa della capacità limitata della memoria flash interna.

    3. Il pannello di amministrazione web consente di configurare le cartelle condivise, ma non di gestire i file. Per gestire i file sul dispositivo di archiviazione, usa un client compatibile come descritto di seguito oppure l’[app mobile](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Supported Models {#supported-models}

La tabella seguente elenca i modelli che supportano l’archiviazione di rete e i servizi disponibili per ciascun modello.

L’archiviazione di rete non è supportata sui modelli con 32 MB o meno di memoria flash interna.

| Modello di router                           | Samba | WebDAV | DLNA | Porta USB | Scheda MicroSD |
| :------------------------------------- | :---: | :---: | :---: | :------: | :----------: |
| GL-MT6000 (Fortify)                    | √     | √     | √     | √        | -            |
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

## Collegare il dispositivo di archiviazione {#connect-storage-device}

Per inserire una scheda microSD (TF), spegni il router, inserisci la scheda e riaccendi il router.

Collega un’unità USB alla porta USB del router. Se l’unità richiede un alimentatore esterno, collega anche quest’ultimo.

Accedi al pannello di amministrazione web del router e vai su **APPLICATIONS** -> **Network Storage**.

![network storage](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Quando il router rileva il dispositivo di archiviazione, la pagina ne mostra i dettagli, come illustrato di seguito.

![network storage, disk found](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Configurare Samba {#set-up-samba}

1. Attiva **Enable Samba** e fai clic su **Apply**.

    ![enable samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}


    * **Allow Access Samba from WAN**: abilita questa opzione per consentire ai dispositivi sulla rete lato WAN del router di accedere al servizio Samba.

2. Fai clic su **Quick Setup Share** per configurare una cartella condivisa.

    ![samba quick setup share](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Aggiungi un utente e fai clic su **Next**. Questo passaggio viene saltato se esiste già un account utente per la condivisione file.

    ![samba quick setup share, add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Fai clic sull’icona a triangolo per espandere l’elenco delle cartelle. Seleziona una cartella da condividere, quindi fai clic su **Next**. Per condividere tutte le cartelle di una voce di archiviazione, selezionane il nome (ad esempio, `disk1_part1`).

    ![samba quick setup share, add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Configura la cartella condivisa.

    Per sicurezza, lascia **Anonymous Access** disabilitato.

    Il nuovo utente viene aggiunto a **Read-Only User** per impostazione predefinita. Per consentirgli di modificare o eliminare file, rimuovilo da **Read-Only User** e aggiungilo a **Read-Write User**. Fai clic su **Apply** per salvare le impostazioni.

    ![samba quick setup share, shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Copia il link di accesso alla cartella.

    La pagina mostra i link di accesso per Windows e per i sistemi operativi di tipo Unix, inclusi macOS, Linux, Android e iOS.

    Usa il link appropriato per accedere alla cartella condivisa. Per le istruzioni, consulta [Client Samba](#samba-client).

    ![samba quick setup share, folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Nota:** se **Allow Access Samba from WAN** è abilitato e accedi alla cartella condivisa dalla rete lato WAN del router, sostituisci l’indirizzo IP LAN nel link di accesso (192.168.8.1 per impostazione predefinita) con l’indirizzo IP WAN del router, mostrato nella pagina **INTERNET** del pannello di amministrazione web.

---

## Configurare WebDAV {#set-up-webdav}

1. Attiva **Enable WebDAV** e fai clic su **Apply**.

    ![enable webdav](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: abilita questa opzione per consentire ai dispositivi sulla rete lato WAN del router di accedere al servizio WebDAV.

    * **WebDAV Protocol**: **HTTP** non crittografa il traffico. **HTTPS** crittografa il traffico e utilizza un certificato autofirmato.

    * **WebDAV Port**: mantieni la porta predefinita, salvo conflitti con altri servizi. Se la cambi, usa una porta nell’intervallo consigliato di 1024–65535.


2. Fai clic su **Quick Setup Share** per configurare una cartella condivisa.

    ![Configurazione rapida della condivisione WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Aggiungi un utente e fai clic su **Next**. Questo passaggio viene saltato se esiste già un account utente per la condivisione file.

    ![webdav quick setup share, add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Fai clic sull’icona a triangolo per espandere l’elenco delle cartelle. Seleziona una cartella da condividere, quindi fai clic su **Next**. Per condividere tutte le cartelle di una voce di archiviazione, selezionane il nome (ad esempio, `disk1_part1`).

    ![webdav quick setup share, add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Configura la cartella condivisa.

    Per sicurezza, lascia **Anonymous Access** disabilitato.

    Il nuovo utente viene aggiunto a **Read-Only User** per impostazione predefinita. Per consentirgli di modificare o eliminare file, rimuovilo da **Read-Only User** e aggiungilo a **Read-Write User**. Fai clic su **Apply** per salvare le impostazioni.

    ![webdav quick setup share, shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Copia il link di accesso alla cartella.

    La pagina mostra i link di accesso per Windows e per i sistemi operativi di tipo Unix, inclusi macOS, Linux, Android e iOS.

    Usa il link appropriato per accedere alla cartella condivisa. Per le istruzioni, consulta [Client WebDAV](#webdav-client).

    ![webdav quick setup share, folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Nota:** se **Allow Access WebDAV from WAN** è abilitato e accedi alla cartella condivisa dalla rete lato WAN del router, sostituisci l’indirizzo IP LAN nel link di accesso (192.168.8.1 per impostazione predefinita) con l’indirizzo IP WAN del router, mostrato nella pagina **INTERNET** del pannello di amministrazione web.

---

## Configurare DLNA {#set-up-dlna}

1. Attiva **Enable DLNA** e fai clic su **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. Modifica **Share Path** se necessario.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Collega una smart TV compatibile con DLNA alla rete del router, quindi usa il lettore multimediale della TV per trovare il server DLNA.

---

## Samba Client {#samba-client}

=== "Windows"

    L’esempio seguente utilizza Windows 11. I passaggi sono simili in Windows 10, anche se le opzioni dei menu possono variare.

    Apri Esplora file e fai clic con il pulsante destro su **This PC** nel pannello sinistro. Seleziona **Show more options** -> **Add a network location**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Fai clic su **Choose a custom network location** e poi su **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Inserisci il link di accesso per Windows mostrato nelle impostazioni di Samba, quindi fai clic su **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Inserisci un nome per questa posizione di rete, quindi fai clic su **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Fai clic su **Finish**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Se richiesto, inserisci il nome utente e la password per la condivisione file, quindi fai clic su **OK**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Usa Finder per accedere alla cartella condivisa tramite SMB.

    Apri Finder e seleziona **Go** -> **Connect to Server** dalla barra dei menu. Incolla il link di accesso per sistemi di tipo Unix mostrato nelle impostazioni di Samba.

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Quando richiesto, inserisci il nome utente e la password creati durante la configurazione della cartella condivisa.

    Se **Anonymous Access** è abilitato, seleziona invece **Guest**.

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Fai clic su **Continue**. Il server connesso compare nella barra laterale di Finder.

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Molte app Android supportano la condivisione file tramite SMB. L’esempio seguente utilizza [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    Nella schermata iniziale, tocca **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Tocca **New Location**.

    ![Nuova posizione in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Tocca **SMB**.

    ![Selezione del servizio SMB in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Inserisci **Host**, **Username** e **Password**. Se usi l’accesso anonimo, seleziona la casella **Anonymous**.

    ![Impostazioni della connessione SMB in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    L’app iOS [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} supporta la condivisione file tramite SMB. Puoi anche usare altre app, come [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Gli esempi seguenti mostrano come accedere alla cartella condivisa con ciascuna app.

    - Connessione a un server Samba con l'app [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"}.

        Apri l’app **Files**. Se l’hai rimossa in precedenza, reinstallala dall’App Store.

        ![search files on iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Tocca la scheda **Browse** nella parte inferiore dello schermo, quindi il pulsante **More** (tre puntini) nell’angolo superiore destro.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Tocca **Connect to Server**. Inserisci il link di accesso per sistemi di tipo Unix ottenuto in [Configurare Samba](#set-up-samba), quindi tocca **Connect**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Seleziona **Registered User** e inserisci il nome utente e la password per la condivisione file nei campi **Name** e **Password**. Se **Anonymous Access** è abilitato, seleziona invece **Guest**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Tocca **Next** per connetterti al server e visualizzare le cartelle condivise disponibili.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        Il server connesso compare in **Shared** nella scheda **Browse**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Connessione a un server Samba con l'app [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

        Tocca il pulsante più nell’angolo inferiore destro.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Tocca **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Tocca **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Inserisci un nome per la connessione in **Title**, il link di accesso in **URL** e il nome utente e la password per la condivisione file in **Login** e **Password**. Se **Anonymous Access** è abilitato, lascia vuoti **Login** e **Password**.

        Tocca **Done** per salvare la connessione.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV Client {#webdav-client}

=== "Windows"

    Molte applicazioni Windows supportano WebDAV, tra cui [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} e [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.

    L’esempio seguente utilizza RaiDrive.

    Fai clic sul pulsante **Add** in alto.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    Nell'area **Storage**, fai clic su **NAS** -> **WebDAV**.

    Nell’area **Address**, seleziona o deseleziona la casella accanto a **Address** per scegliere HTTPS o HTTP, quindi inserisci l’indirizzo. Usa il protocollo configurato nelle impostazioni WebDAV del router.

    Nell’area **Account**, inserisci il nome utente e la password per la condivisione file. Se **Anonymous Access** è abilitato sul router, seleziona invece **Anonymous**.

    Fai clic su **Connect**. La cartella condivisa compare in Esplora file con la lettera di unità selezionata.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    Esistono molte app che supportano WebDAV, ad esempio [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    L’esempio seguente utilizza FE File Explorer.

    Fai clic sul pulsante **Add** in alto.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Seleziona **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Inserisci le impostazioni di connessione. Se **Anonymous Access** è abilitato sul router, lascia vuoti **User Name** e **Password**. Fai clic su **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    Quando ti connetti tramite HTTPS, potrebbe comparire un avviso sul certificato perché il router utilizza un certificato autofirmato. Verifica che l’indirizzo del server corrisponda al router prima di accettare il certificato.

=== "Android"

    Molte app Android supportano WebDAV. L’esempio seguente utilizza [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Nota:** Cx File Explorer non supporta l’accesso anonimo per le connessioni WebDAV.

    Nella schermata iniziale, tocca **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Tocca **New Location**.

    ![Nuova posizione in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Tocca **WebDAV**.

    ![Selezione del servizio WebDAV in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Inserisci **Host**, **Port**, **Username** e **Password**.

    ![Impostazioni della connessione WebDAV in Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Molte app iOS supportano WebDAV. L’esempio seguente utilizza [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Tocca il pulsante più nell’angolo inferiore destro.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Tocca **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Tocca **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Inserisci un nome per la connessione in **Title**, il link di accesso in **URL** e il nome utente e la password per la condivisione file in **Login** e **Password**.

    Tocca **Done** per salvare la connessione.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Using Mobile App {#using-mobile-app}

Il pannello di amministrazione web consente di configurare le cartelle condivise, ma non di gestire i file. Puoi usare l’[app mobile](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} per gestire i file quando sei connesso al router tramite la rete locale.

- Quando ti connetti al router tramite l’app sulla **rete locale**, puoi visualizzare il dispositivo di archiviazione e la sua capacità, nonché leggere e scrivere file.

- Quando ti connetti al router tramite l’app attraverso il **cloud**, puoi visualizzare il dispositivo di archiviazione e la sua capacità, ma non puoi leggere o scrivere file.

---

Articoli correlati:

- [macOS non riesce a scrivere su una condivisione Samba](../faq/macos_cannot_write_samba.md)
- [Usare WinSCP per accedere ai file condivisi](../tutorials/winscp_share_file.md)

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
