# GoodPAS {#goodpas}

**Nota**: questa pagina si applica al firmware **v4.11.1** e successivi. Se il dispositivo usa un’altra versione del firmware, seleziona la guida corrispondente qui sotto.

<div class="gl-link-select" data-label="Versione del firmware" data-placeholder="Firmware v4.11.1 e successivi" markdown="1">

- [Firmware v4.11.0 e precedenti](goodpas.md)

</div>

---

Nel menu a sinistra del pannello di amministrazione web, vai a **CLOUD SERVICES** -> **GoodPAS**.

GoodPAS è una soluzione avanzata di GL.iNet per l’accesso remoto privato che combina hardware e software. Sui router GL.iNet, GoodPAS usa il protocollo AmneziaWG con offuscamento del traffico integrato per offrire connessioni sicure e stabili per l’accesso remoto ovunque ti trovi.

GoodPAS stabilisce connessioni sicure tra un nodo principale (Main Node) e uno o più nodi client (Client Nodes). Il nodo principale consente di accedere alla propria rete locale e funge da nodo di uscita verso Internet per i nodi client. Il traffico Internet dei nodi client passa attraverso la rete del nodo principale e usa il suo indirizzo IP pubblico.

I router domestici e i dongle GoodPAS possono operare solo come nodi principali. I router da viaggio e i dispositivi con l’app GoodPAS possono operare solo come nodi client.

Per associare un nodo client al nodo principale, usa il codice di accesso temporaneo generato dal nodo principale. Non serve creare un account né effettuare l’accesso. Puoi così accedere alla rete domestica quando sei in viaggio o lavori da remoto.

**Nota**:

1. Per collegare un dispositivo con l’app GoodPAS come nodo client a un router che funge da nodo principale, il router deve usare il firmware v4.11.1 o successivo.

2. Evita di usare GoodPAS contemporaneamente a una delle funzioni seguenti, poiché potrebbero verificarsi conflitti di instradamento: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale, Tor.

3. Quando GoodPAS è attivo, la modalità di rete non è disponibile.

4. Quando è attivo, GoodPAS ha la massima priorità di instradamento e non può essere usato in cascata con il client VPN.

    Ad esempio, se il router A e il router B formano una rete GoodPAS con il router B come nodo di uscita, il traffico inoltrato da GoodPAS accede a Internet attraverso l’indirizzo IP pubblico della WAN del router B, anche se il client VPN del router B è attivo. Il traffico non attraversa il tunnel del client VPN del router B.

## Configurazione rapida {#quick-setup}

In questo esempio configuriamo una rete GoodPAS con **Flint 2 (GL-MT6000)** e **Beryl AX (GL-MT3000)**.

Flint 2 funge da router domestico (nodo principale). Beryl AX funge da router da viaggio (nodo client) e instrada il traffico verso Flint 2 per accedere a Internet.

![Topologia della rete](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Connetti Flint 2 a Internet.

    Accedi al pannello di amministrazione web di Flint 2 e apri la pagina **INTERNET**. Connetti il router a Internet tramite uno dei metodi supportati: Ethernet, ripetitore, tethering o rete cellulare.

    Nell’esempio qui sotto, Flint 2 è collegato al modem dell’operatore Hong Kong Broadband Network Ltd tramite un cavo Ethernet.

    ![Connessione Internet del router domestico](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Genera un codice di accesso.

    Nel pannello di amministrazione web di Flint 2, vai a **CLOUD SERVICES** -> **GoodPAS**. Fai clic su **Get Started**.

    ![Configurazione del nodo principale](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    In **Client Invitations**, fai clic su **Generate Access Code**.

    ![Generazione del codice di accesso](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    Usa il codice generato per collegare a questo nodo principale un router da viaggio GL.iNet o un dispositivo con l’app GoodPAS.

    Se usi l’app GoodPAS su un dispositivo mobile, puoi anche eseguire la scansione del codice QR per connetterti.

    **Nota**: il codice di accesso è valido per **30** minuti. Dopo la scadenza, genera un nuovo codice. Possono essere presenti al massimo 5 codici di accesso in attesa. Se raggiungi il limite, elimina un codice inutilizzato prima di generarne uno nuovo.

    ![Codice di accesso generato](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Connetti Beryl AX a Internet.

    Accedi al pannello di amministrazione web di Beryl AX e apri la pagina **INTERNET**. Connetti il router a Internet tramite uno dei metodi supportati: Ethernet, ripetitore, tethering o rete cellulare.

    Nell’esempio qui sotto, Beryl AX è collegato all’hotspot personale di un iPhone 17 che si trova a Shenzhen e usa la rete China Unicom nella provincia del Guangdong.

    ![Connessione Internet del router da viaggio](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Inserisci il codice di accesso.

    Nel pannello di amministrazione web di Beryl AX, vai a **CLOUD SERVICES** -> **GoodPAS**. Fai clic su **Get Started**.

    ![Configurazione del nodo client](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Inserisci il codice di accesso ottenuto al passaggio 2.

    ![Inserimento del codice di accesso](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Attendi il completamento della verifica.

    ![Verifica in corso](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX si connette quindi a Flint 2. Ora puoi navigare in sicurezza tramite la rete domestica.

5. Gestisci la connessione GoodPAS.

    Sul router da viaggio puoi controllare lo stato della connessione, misurarne la velocità e sincronizzare le impostazioni Wi-Fi.

    ![Stato della connessione sul router da viaggio](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    Sul router domestico puoi anche vedere i dispositivi connessi e la durata delle loro connessioni, scollegare i dispositivi e gestire i codici di accesso scaduti.

    ![Stato della connessione sul router domestico](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## Verifica della connessione {#test-connectivity}

1. Collega un portatile o uno smartphone alla rete Wi-Fi di Beryl AX.

2. Apri un browser e visita [ipcheck.ing](https://ipcheck.ing/){target="_blank"} o un altro sito per verificare l’indirizzo IP.

    Il sito mostra l’indirizzo IP pubblico di Flint 2. Questo indica che Beryl AX accede a Internet tramite Flint 2.

    ![Indirizzo IP pubblico di Flint 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Disconnetti GoodPAS su Beryl AX e ricarica la pagina per ripetere la verifica dell’indirizzo IP.

    Il sito mostra l’indirizzo IP pubblico di Beryl AX. Questo indica che Beryl AX accede a Internet tramite la sua rete locale.

    ![Indirizzo IP pubblico di Beryl AX](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Test di velocità della connessione {#link-speed-test}

Usa **Link Speed Test** per misurare la velocità della connessione GoodPAS tra il nodo principale e il nodo client.

**Nota**: il test misura la capacità effettiva della connessione GoodPAS. La velocità della connessione Internet non viene misurata.

![Test di velocità della connessione](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Fai clic su **Run Speedtest** e attendi i risultati, come nell’immagine seguente.

![Risultati del test di velocità](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency** indica il ritardo della connessione, in millisecondi (ms).

- **Link Speed** indica la velocità della connessione, in megabit al secondo (Mbps).

- **Last Time** indica la data e l’ora dell’ultimo test.

## Sincronizzazione delle impostazioni Wi-Fi {#sync-wireless-settings}

Con **Sync Wireless Settings** il router da viaggio (nodo client) può acquisire i nomi delle reti Wi-Fi (SSID) e le password del router domestico (nodo principale). I dispositivi su cui sono già salvate queste credenziali possono connettersi senza dover inserire un nuovo nome di rete o una nuova password.

**Nota**: questa funzione è disponibile solo sui router configurati come nodi client.

In questa sezione, fai clic su **Get Now** per recuperare le reti Wi-Fi disponibili nella rete domestica.

![Recupero delle impostazioni Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Seleziona una o più reti da sincronizzare. Ad esempio, seleziona solo la rete a 5 GHz del router domestico per applicarne il nome e la password alla rete a 5 GHz del router da viaggio. Fai clic su **Sync**.

![Selezione delle reti Wi-Fi da sincronizzare](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

La rete Wi-Fi sincronizzata compare in questa sezione, come mostrato qui sotto.

![Rete Wi-Fi sincronizzata](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

Puoi verificare le impostazioni Wi-Fi aggiornate nella pagina **WIRELESS** del router da viaggio. Le reti non selezionate conservano le impostazioni precedenti.

![Impostazioni Wi-Fi aggiornate](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. La sincronizzazione modifica solo le reti Wi-Fi selezionate sul router da viaggio. I dispositivi collegati a una rete interessata potrebbero disconnettersi e dover usare le credenziali sincronizzate per riconnettersi.

    2. Disconnettere o ripristinare GoodPAS sul router da viaggio non ripristina automaticamente le impostazioni Wi-Fi precedenti. Per ripristinarle, vai alla pagina **WIRELESS** e modificale manualmente.

## Modalità di accesso {#access-mode}

Sul router da viaggio, espandi **Access Mode** per attivare o disattivare **Visible on LAN** secondo necessità.

![Visibilità sulla rete LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Attivata**: i tuoi dispositivi possono comunicare direttamente con gli altri dispositivi locali. Tutto il traffico Internet continua a passare attraverso il tunnel sicuro. L’accesso alla rete locale del nodo principale potrebbe non essere disponibile.

- **Disattivata**: i tuoi dispositivi sono nascosti agli altri dispositivi della rete locale a cui è collegato il nodo client. Alcuni servizi locali, come CarPlay, la condivisione dello schermo e le connessioni ai dispositivi per la domotica, potrebbero non funzionare. Puoi accedere alla rete locale del nodo principale e tutto il traffico Internet passa attraverso il tunnel sicuro.

## Domande frequenti {#faq}

1. **Qual è il formato del codice di accesso dinamico e per quanto tempo è valido?**

    Il codice è composto da 8 lettere maiuscole ed è valido per **30** minuti.

2. **Posso usare lo stesso codice di accesso per più dispositivi?**

    Ogni codice di accesso consente di connettere un solo dispositivo. Per connettere un altro dispositivo, genera un nuovo codice.

3. **Cosa succede a un nodo client se lo rimuovo dall’elenco dei client GoodPAS sul nodo principale?**

    Il nodo client si disconnette da GoodPAS e accede a Internet tramite la sua rete locale. Per riconnetterlo, genera un nuovo codice di accesso sul nodo principale e inseriscilo sul nodo client.

4. **Quando il router da viaggio entra nello stato di attesa?**

    Il router da viaggio entra nello stato di attesa se il nodo principale perde l’accesso a Internet.

5. **A cosa serve il pulsante di ripristino in alto a destra nella pagina GoodPAS del router da viaggio?**

    Elimina tutte le impostazioni GoodPAS correnti sul router da viaggio e interrompe la connessione sicura. Il router da viaggio torna alla pagina **GoodPAS**. Questa operazione è irreversibile.

    ![Ripristino del nodo client](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Cosa succede al router da viaggio se ripristino GoodPAS sul router domestico?**

    I client connessi vengono rimossi e accedono a Internet tramite le rispettive reti locali. Il router domestico torna alla pagina **GoodPAS**.

    ![Ripristino del nodo principale](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Perché i dispositivi con l’app GoodPAS non riescono a connettersi al router domestico?**

    Verifica che il router domestico usi il firmware v4.11.1 o successivo e che il codice di accesso sia ancora valido e inutilizzato. Se il codice è già stato usato o è scaduto, generane uno nuovo.

---

Per altre domande, visita il [forum della community](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
