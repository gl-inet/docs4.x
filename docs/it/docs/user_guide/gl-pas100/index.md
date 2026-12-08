# Guida utente di PAS100 (GL-PAS100) {#pas100-gl-pas100-user-guide}

## Panoramica del prodotto {#product-overview}

PAS100 (GL-PAS100) è un dongle per l’accesso privato che ti permette di accedere da remoto alla rete di casa o dell’ufficio e di usare la connessione Internet di quella rete. Si collega tramite Ethernet o Wi-Fi senza dover sostituire il router. Il touchscreen integrato consente di configurare il dispositivo e generare un codice di accesso senza usare un portale web. Quando sei fuori sede, usa l’app GoodPAS o un router da viaggio GL.iNet compatibile per stabilire una connessione crittografata con PAS100. Puoi così accedere a file, pagine web interne, dispositivi NAS e altre risorse normalmente disponibili solo sulla rete di casa o dell’ufficio.

![Interfaccia di PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Contenuto della confezione {#package-contents}

La confezione include:

- 1 x PAS100 (GL-PAS100)
- 1 x Manuale utente
- 1 x Biglietto di ringraziamento
- 1 x Cavo Ethernet
- 1 x Cavo di alimentazione
- 1 x Alimentatore
- 1 x Adattatore per presa (in base al Paese di consegna)

## Touchscreen {#touchscreen}

| Schermata | Descrizione |
| :-------------------------------- | :------------------ |
| ![Avvio del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Avvio in corso** |
| ![Impostazione del codice di blocco](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Impostazione di un codice di blocco dello schermo**<br>Imposta un codice di blocco per proteggere la tua privacy. |
| ![Configurazione della rete](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Connessione di rete**<br>Configura una connessione Internet tramite Ethernet o Wi-Fi. |
| ![Schermata principale](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Schermata principale**<br>Con **Account** puoi generare un codice per associare PAS100 al tuo account e gestirlo da remoto tramite l’app GoodPAS.<br>Con **Device** puoi generare un codice per l’accesso remoto e gestire i client connessi.<br>In **Settings** puoi gestire il codice di blocco del touchscreen, gli aggiornamenti del firmware e le impostazioni di rete. |
| ![Impostazioni di base](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Impostazioni di base**<br>In **Passcode** puoi attivare o disattivare il blocco del touchscreen o modificare il codice di blocco.<br>Con **Update** puoi aggiornare il firmware del dispositivo.<br>In **Network** puoi configurare le connessioni Internet e le impostazioni di failover. |
| ![Impostazioni di rete](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Impostazioni di rete**<br>Con **Ethernet** puoi configurare la connessione di rete cablata.<br>Con **Wi-Fi** puoi connetterti a una rete Wi-Fi.<br>Quando **Failover** è attivo, il dispositivo passa automaticamente al Wi-Fi se la connessione Ethernet si interrompe. |

## Connessione a PAS100 {#how-to-connect-to-pas100}

### 1. Accensione {#1-power-on}

Assembla le due parti dell’alimentatore. Collegalo a PAS100 e inseriscilo in una presa elettrica. PAS100 si avvia automaticamente.

### 2. Connessione a Internet {#2-connect-to-the-internet}

Configura la connessione Internet di PAS100 tramite Ethernet o Wi-Fi.

- Ethernet

    Usa un cavo Ethernet per collegare la porta Ethernet di PAS100 a un router, uno switch di rete o una presa Ethernet a muro con accesso a Internet.

- Wi-Fi

    Tocca l’icona del Wi-Fi sul touchscreen per cercare le reti disponibili. Seleziona la rete a cui vuoi connetterti, inserisci la password e tocca **Apply**.

Quando PAS100 è connesso alla rete, sul touchscreen compare il messaggio “IP Obtained”.

### 3. Impostazione del codice di blocco dello schermo {#3-set-a-screen-lock-passcode}

Per proteggere il dispositivo, segui le istruzioni sullo schermo per impostare un codice di blocco del touchscreen. Vai a **Settings** -> **Passcode** per attivare, disattivare o modificare il codice.

### 4. Configurazione dell’accesso remoto {#4-set-up-remote-access}

In una rete GoodPAS, PAS100 opera solo come nodo principale (Main Node) e stabilisce connessioni sicure con uno o più nodi client (Client Nodes). I nodi client connessi possono accedere ai dispositivi e ai servizi della rete locale a cui è collegato PAS100 e usare l’indirizzo IP pubblico di quella rete per accedere a Internet.

Come nodo client puoi usare un router da viaggio GL.iNet compatibile o un dispositivo con l’app GoodPAS. Per configurare l’accesso remoto, segui una delle procedure seguenti.

#### Con l’app GoodPAS {#using-the-goodpas-app}

In questo esempio configuriamo una rete GoodPAS con PAS100 e un portatile su cui è installata l’app GoodPAS.

1. Installa l’app GoodPAS.

    L’app GoodPAS è disponibile per Windows, macOS, Android e iOS. Scansiona il codice QR sul touchscreen o visita la [pagina di download dell’app GoodPAS](https://www.gl-inet.com/pages/app-pas){target="_blank"} per scaricare e installare l’app su un dispositivo, ad esempio un telefono o un computer.

    ![Download dell’app](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Collega il portatile a una rete con accesso a Internet tramite Wi-Fi o Ethernet.

3. Genera un codice di accesso.

    Tocca l’icona **Device** sul touchscreen di PAS100 per generare un codice di accesso, come mostrato qui sotto.

    ![Generazione del codice di accesso](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Nota**: il codice di accesso è valido per **30** minuti. Se scade, genera un nuovo codice per connetterti.

4. Inserisci il codice di accesso.

    Apri l’app GoodPAS sul portatile e inserisci il codice di accesso. L’app si connette automaticamente a PAS100.

    Se usi l’app GoodPAS su un dispositivo mobile, puoi anche scansionare il codice QR per connetterti senza inserire manualmente il codice di accesso.

    ![Inserimento del codice di accesso](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    Quando la connessione è stabilita, la pagina principale dell’app GoodPAS mostra l’indirizzo IP di uscita e lo stato della connessione.

    ![Pagina principale dell’app](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### Con un router da viaggio GL.iNet {#using-a-glinet-travel-router}

In questo esempio configuriamo una rete GoodPAS con **PAS100** e **Beryl AX (GL-MT3000)**.

**Nota**: il router da viaggio deve supportare GoodPAS e usare il firmware v4.11.1 o successivo.

1. Tocca l’icona **Device** sul touchscreen di PAS100 per generare un codice di accesso, come mostrato qui sotto.

    ![Generazione del codice di accesso](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Nota**: il codice di accesso è valido per **30** minuti. Se scade, genera un nuovo codice per connetterti.

2. Accedi al pannello di amministrazione web di Beryl AX e apri la pagina **INTERNET**. Connetti il router a Internet tramite uno dei metodi supportati: Ethernet, ripetitore, tethering o rete cellulare.

    Nell’esempio qui sotto, Beryl AX è collegato all’hotspot personale di un iPhone 17 che si trova a Shenzhen e usa la rete China Unicom nella provincia del Guangdong.

    ![Connessione Internet del router da viaggio](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. Nel pannello di amministrazione web di Beryl AX, vai a **CLOUD SERVICES** -> **GoodPAS**. Fai clic su **Get Started**.

    ![Avvio della configurazione sul router da viaggio](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    Inserisci il codice di accesso ottenuto al passaggio 1.

    ![Inserimento del codice sul router da viaggio](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    Attendi il completamento della verifica. Beryl AX si connette quindi a PAS100. Ora puoi accedere a Internet tramite la rete a cui è collegato PAS100.

    ![Connessione GoodPAS attiva](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    Nella pagina GoodPAS del router da viaggio puoi controllare lo stato della connessione, misurarne la velocità e configurare la modalità di accesso. Per i dettagli, consulta la [guida di GoodPAS](../../interface_guide/goodpas_4.11.md).

## Gestione tramite l’app GoodPAS {#goodpas-app-management}

L’app GoodPAS è sviluppata da GL.iNet per l’accesso remoto e la gestione dei dispositivi PAS. Nell’app puoi associare PAS100 al tuo account per visualizzare le informazioni del dispositivo e gestirne i client da remoto.

### Accesso all’account e associazione di un dispositivo {#sign-in-and-bind-a-device}

1. Vai alla pagina **Sign in** dell’app GoodPAS e accedi con il tuo account GL.iNet. Se non hai un account, creane uno prima di proseguire.

    ![Accesso all’account](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Tocca l’icona **Account** sul touchscreen di PAS100 per generare un codice di associazione, come mostrato qui sotto.

    ![Generazione del codice di associazione](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Nota**: il codice di associazione è valido per **1** minuto. Se scade, genera un nuovo codice.

3. Nell’app GoodPAS, vai alla pagina **My Devices** e inserisci il codice di associazione per collegare PAS100 al tuo account. Puoi anche visualizzare l’account associato sul touchscreen di PAS100.

    ![Inserimento del codice di associazione](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    Se hai più dispositivi PAS100, fai clic sul pulsante **+** in basso a destra e inserisci il codice di associazione di ciascun dispositivo per aggiungerlo al tuo account.

    ![Associazione di altri dispositivi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    Dopo aver associato PAS100 al tuo account, seleziona il dispositivo per aprirne la pagina di gestione. Da qui puoi visualizzare le informazioni di base, controllare lo stato di connessione dei client e aggiungerne di nuovi.

### Gestione dei client {#manage-clients}

L’elenco dei client mostra lo stato di connessione di ciascun client e la durata della connessione o l’ora dell’ultima connessione. Da questa sezione puoi aggiungere altri client da remoto, rinominarli o rimuoverli.

**Nota**: un punto verde indica che il client è connesso. Un punto grigio indica che è disconnesso.

![Informazioni sui client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

Nell’elenco dei client, fai clic sull’icona della matita per rinominare un client o sull’icona del cestino per rimuoverlo.

Per connettere un nuovo client a PAS100 da remoto, fai clic su **Add Client** nella parte superiore della pagina di gestione e inserisci un nome per il client.

![Aggiunta di un client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

Il codice di accesso viene generato automaticamente. Fai clic su **Copy** per copiarlo, su **QR Code** per visualizzare il codice QR o su **Share** per condividerlo.

![Codice di accesso per il nuovo client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Inserisci il codice di accesso sul nuovo dispositivo client per connetterlo a PAS100. Una volta connesso, il client compare nell’elenco, come mostrato qui sotto.

![Nuovo client nell’elenco](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### Visualizzazione delle informazioni del dispositivo {#view-device-information}

Espandi la sezione **Basic info** per visualizzare il nome di PAS100, l’ID del dispositivo, l’indirizzo MAC e la versione del firmware.

![Informazioni di base del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

Per impostare un nome personalizzato, fai clic sull’icona della matita accanto al nome del dispositivo.

![Modifica del nome del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Rimozione dell’associazione del dispositivo {#unbind-the-device}

Per rimuovere l’associazione di PAS100 al tuo account, fai clic su **Unbind** in fondo alla pagina. Le informazioni sull’associazione all’account vengono cancellate anche da PAS100.

![Rimozione dell’associazione del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## Domande frequenti {#faq}

1. **Che cos’è GoodPAS e qual è il suo rapporto con PAS100?**

    GoodPAS è un sistema dedicato per l’accesso privato (Private Access System, PAS) che combina hardware e software. Usa tunnel crittografati per consentire l’accesso ai dispositivi e ai servizi della rete di casa o dell’ufficio da una rete esterna.

    PAS100 è un dispositivo autonomo che permette di configurare un server GoodPAS. Alcuni router GL.iNet integrano GoodPAS, a seconda del modello e della versione del firmware.

2. **A quali dispositivi e servizi posso accedere da remoto tramite PAS100?**

    Puoi accedere da remoto ai dispositivi e ai servizi raggiungibili sulla rete di casa o dell’ufficio a cui è collegato PAS100, ad esempio dispositivi NAS, telecamere IP, stampanti e sistemi interni. Le risorse accessibili dipendono dalla configurazione della rete e dalle autorizzazioni di accesso.

3. **PAS100 può connettersi contemporaneamente tramite Ethernet e Wi-Fi? Posso scegliere manualmente quale connessione usare?**

    PAS100 può connettersi contemporaneamente tramite Ethernet e Wi-Fi, ma usa una sola connessione alla volta per l’accesso a Internet. Ethernet ha la priorità. Non è possibile passare manualmente da una connessione all’altra. Se il failover è attivo, PAS100 passa automaticamente al Wi-Fi se la connessione Ethernet si interrompe.

4. **Il mio router può connettersi a PAS100 come nodo client?**

    Sì. I router da viaggio GL.iNet che supportano GoodPAS e usano il firmware v4.11.1 o successivo possono connettersi a PAS100 come nodi client. I router domestici non possono operare come nodi client.
