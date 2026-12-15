# Guida all'uso di Velica 7 Mesh Node (GL-VB3600BE) {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Panoramica del prodotto {#product-overview}

Velica 7 Mesh Node (GL-VB3600BE) è un dispositivo di espansione Wi-Fi 7 dual band per Velica 7 Mesh Hub (GL-VB7200BE) o per qualsiasi router GL.iNet compatibile che supporti la funzione Mesh. Si acquista separatamente e consente di estendere la copertura Wi-Fi di una rete esistente ad altre stanze o a un altro piano. Ogni nodo offre una velocità Wi-Fi combinata fino a 3,6 Gbps e due porte Ethernet 2.5GbE per il backhaul cablato o il collegamento dei client. Supporta il backhaul cablato o wireless e, una volta connesso alla rete mesh, sincronizza il nome e la password della rete Wi-Fi con quelli del router principale.

![Porte di GL-VB3600BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Configurare Velica 7 Node {#how-to-set-up-velica-7-node}

> **Usi il kit Velica 7 Mesh System?** L'hub e i due nodi inclusi sono già abbinati in fabbrica. Per la configurazione iniziale, segui le istruzioni in [Configurare il sistema mesh](../gl-vb7200be/index.md#set-up-the-mesh-system).

Segui questi passaggi per aggiungere un nodo acquistato separatamente alla rete del router principale. Come router principale puoi usare Velica 7 Mesh Hub o qualsiasi router GL.iNet compatibile che supporti la funzione Mesh.

### Prima di iniziare {#before-you-begin}

1. Assicurati che il router principale sia acceso e connesso a Internet e che la configurazione iniziale sia stata completata.
2. Posiziona il nodo vicino al router principale per l'abbinamento.
3. Accendi il nodo con l'alimentatore USB-C da **5V/3A** in dotazione.
4. Attendi che il LED di stato del nodo **lampeggi lentamente in blu**. Il nodo è pronto per l'abbinamento.

### Avviare l'abbinamento {#start-pairing}

Scegli uno dei seguenti metodi per abbinare il nodo al router principale.

??? note "Metodo 1 – Pulsanti Mesh"

    Questo metodo è disponibile solo se il router principale è Velica 7 Mesh Hub (GL-VB7200BE).

    1. Premi una volta il pulsante **Mesh** sull'hub GL-VB7200BE per avviare l'abbinamento. L'hub rimane in modalità di abbinamento per 2 minuti.
    2. Entro 2 minuti, premi una volta il pulsante **Mesh** sul nodo GL-VB3600BE per avviare l'abbinamento.
    3. Lascia entrambi i dispositivi accesi e vicini tra loro. Attendi che il nodo si connetta alla rete mesh e sincronizzi le impostazioni Wi-Fi con quelle dell'hub.
    4. Verifica che il nodo sia online sul touchscreen dell'hub o nella pagina **MESH** del pannello di amministrazione web.

??? note "Metodo 2 – Ricerca dal router principale"

    1. Collega un dispositivo (ad esempio un computer, un portatile o uno smartphone) alla rete del router principale.
    2. Sul dispositivo collegato, apri un browser e inserisci l'indirizzo di amministrazione del router principale. L'indirizzo predefinito è [http://192.168.8.1](http://192.168.8.1). Se lo hai modificato, usa il nuovo indirizzo. Accedi con la password di amministrazione.
    3. Dopo l'accesso, vai alla pagina **MESH**. Seleziona la modalità **Main Router** e fai clic su **Start Scanning**.

        ![Avvio della ricerca Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Seleziona il nodo GL-VB3600BE e fai clic su **Add**.

        ![Selezione del nodo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Attendi che il nodo si connetta e sincronizzi la configurazione. Una volta aggiunto alla rete del router principale, il nodo appare online nella topologia mesh, come mostrato di seguito.

        ![Topologia mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Facoltativo) Per aggiungere altri nodi GL-VB3600BE, fai clic su **Add** e seleziona **Wi-Fi Scan** per avviare la ricerca.

        ![Aggiunta di un nodo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Metodo 3 – Backhaul cablato"

    Nel pannello di amministrazione web del router principale, vai a **MESH** e seleziona **Main Router** se questa modalità non è già attiva. Collega una porta LAN del router principale a una delle due porte Ethernet del nodo con un cavo Cat6/Cat6A o di categoria superiore. Attendi che la configurazione venga sincronizzata e controlla la topologia mesh nel pannello di amministrazione web del router principale.

    Puoi usare la porta libera per collegare un client via cavo.

> **Nodo non trovato?** Assicurati che sia vicino al router principale e che il LED lampeggi lentamente in blu, quindi ripeti la ricerca.

> Se il LED è blu fisso o lampeggia rapidamente in blu, attendi il completamento dell'avvio, dell'abbinamento o dell'aggiornamento del firmware.

> Se il nodo era abbinato a un altro router, con il nodo acceso tieni premuto per **10 secondi** il pulsante **Reset** sulla base. Questa operazione cancella tutti i dati, comprese le informazioni di abbinamento. Attendi che il LED lampeggi lentamente in blu, quindi prova di nuovo ad aggiungere il nodo.

### Posizionare il nodo {#place-the-node}

Una volta completato l'abbinamento, sposta il nodo nella zona in cui desideri migliorare la copertura. Se usi il backhaul wireless, mantieni il nodo entro la portata del Wi-Fi della rete mesh esistente e avvicinalo al router principale se il segnale è debole. Se usi il backhaul cablato, ricollega il cavo Ethernet a una presa collegata alla LAN del router principale. Ricollega il nodo all'alimentazione e verifica che torni online.

Una volta connesso, il nodo usa lo stesso nome e la stessa password della rete Wi-Fi del router principale. Collega i dispositivi alla rete esistente per utilizzare la rete mesh in tutta la casa.

## Gestire il nodo {#manage-your-node}

Da un dispositivo connesso alla rete mesh, accedi al pannello di amministrazione web del router principale. Apri la pagina **MESH** per controllare se il nodo è online e visualizzare il tipo di backhaul e la qualità della connessione.

![Gestione dei nodi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Fai clic su un nodo mesh nella topologia per visualizzarne i dettagli ed eseguire le operazioni di gestione disponibili.

![Dettagli del nodo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
