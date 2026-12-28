# Guida all'uso di Velica 7 Mesh Hub (GL-VB7200BE) {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## Panoramica del prodotto {#product-overview}

Velica 7 Mesh Hub (GL-VB7200BE) è un router Wi-Fi 7 dual band che funge da router principale di Velica 7 Mesh System. Offre una velocità Wi-Fi combinata fino a 7,2 Gbps, cinque porte Ethernet 2.5GbE, una porta USB 3.0 e un touchscreen da 1,47 pollici per controllare lo stato della rete e gestire la configurazione di base della rete mesh. Puoi usarlo da solo o abbinarlo ai nodi Velica 7 Mesh Node per estendere la copertura Wi-Fi, scegliendo il backhaul cablato o wireless più adatto alla tua casa.

![Porte di GL-VB7200BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## Touchscreen {#touchscreen}

Scorri in orizzontale con il mouse o con il dito per esplorare le schermate del touchscreen.

<div class="gl-touchscreen-gallery" role="region" aria-label="Schermate del touchscreen" tabindex="0" markdown="1">

<figure markdown="1">

![Avvio](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>Avvio</figcaption>
</figure>

<figure markdown="1">

![Selezione della lingua](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>Seleziona la lingua</figcaption>
</figure>

<figure markdown="1">

![Connessione del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Collega un dispositivo all'hub tramite Wi-Fi o cavo Ethernet per completare la configurazione iniziale.</figcaption>
</figure>

<figure markdown="1">

![Internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>Stato delle quattro connessioni Internet</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>Numero di nodi connessi all'hub. Tocca <strong>Scan Nodes</strong> per cercare i nodi mesh nelle vicinanze.</figcaption>
</figure>

<figure markdown="1">

![Test di velocità](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>Esegui il test di velocità per verificare la velocità di download e upload, il ping e il bufferbloat.</figcaption>
</figure>

<figure markdown="1">

![Qualità della rete](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Puoi attivare Network Quality per monitorare in tempo reale la latenza della rete, il DNS e la perdita di pacchetti.</figcaption>
</figure>

<figure markdown="1">

![Altre impostazioni](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Gestisci altre impostazioni, tra cui quelle relative a Wi-Fi, client, VPN e porte.</figcaption>
</figure>

<figure markdown="1">

![Blocco schermo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>Scorri verso il basso dal bordo superiore dello schermo per regolare la luminosità o bloccare lo schermo.</figcaption>
</figure>

<figure markdown="1">

![Schermata di riattivazione](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>Per impostazione predefinita, alla riattivazione lo schermo mostra il giorno della settimana, la data e l'ora. Puoi personalizzare questa schermata nel pannello di amministrazione web.</figcaption>
</figure>

<figure markdown="1">

![Riparazione della rete](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption>Tieni premuto il pulsante <strong>Reset</strong> per 4 secondi, quindi rilascialo per riparare la rete. Non spegnere l'hub durante l'operazione.</figcaption>
</figure>

<figure markdown="1">

![Ripristino delle impostazioni di fabbrica](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption>Tieni premuto il pulsante <strong>Reset</strong> per 10 secondi, quindi rilascialo per ripristinare le impostazioni di fabbrica dell'hub. Non spegnere l'hub durante il ripristino.</figcaption>
</figure>

</div>

## Configurare Velica 7 Hub {#how-to-set-up-velica-7-hub}

Scegli le istruzioni di configurazione in base alla confezione acquistata.

- **Un solo Velica 7 Mesh Hub** – Segui le istruzioni in [Configurare un singolo hub](#set-up-a-single-hub).
- **Velica 7 Mesh System** – Per il kit con un hub GL-VB7200BE e due nodi GL-VB3600BE, segui le istruzioni in [Configurare il sistema mesh](#set-up-the-mesh-system).

### Configurare un singolo hub {#set-up-a-single-hub}

1. Collega Velica 7 Mesh Hub alla sorgente della connessione Internet, quindi accendilo.

    Se usi un modem, scollega il suo alimentatore e attendi da 1 a 2 minuti. Ricollega il modem all'alimentazione e attendi circa 2 minuti per consentirne l'avvio.

    Collega la porta LAN del modem alla porta **WAN** predefinita dell'hub con un cavo Ethernet. Se la connessione Internet proviene da una presa Ethernet a muro, collega la presa direttamente alla porta WAN predefinita dell'hub.

    Accendi quindi l'hub con l'alimentatore da 12V/3A in dotazione.

    ![Collegamento del modem e accensione](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. Collega un dispositivo (ad esempio un computer, un portatile o uno smartphone) all'hub con uno dei metodi seguenti. Puoi anche seguire le istruzioni sul touchscreen dell'hub.

    - **Ethernet** – Collega il dispositivo a una porta LAN dell'hub con un cavo Ethernet.<br>
        ![Connessione Ethernet del client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Codice QR Wi-Fi** – Scansiona il codice QR sull'etichetta alla base dell'hub e tocca **Join** quando richiesto.<br>
        ![Connessione Wi-Fi tramite codice QR](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Connessione Wi-Fi manuale** – Cerca la rete Wi-Fi predefinita nell'elenco delle reti del dispositivo. Connettiti con la password Wi-Fi riportata sull'etichetta alla base dell'hub. Sull'etichetta trovi anche il nome esatto della rete dell'hub.<br>
        ![Connessione Wi-Fi manuale](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. Sul dispositivo collegato, apri un browser e inserisci [http://192.168.8.1](http://192.168.8.1){target="_blank"} nella barra degli indirizzi per accedere al pannello di amministrazione web.

    Scegli la lingua che preferisci nell'angolo in alto a destra e crea la password di amministrazione.

    ![Password di amministrazione](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    Configura quindi le reti Wi-Fi e completa la configurazione iniziale.

    ![Configurazione del Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    In alternativa, installa l'[app GL.iNet](https://www.gl-inet.com/app/){target="_blank"}, collega il telefono alla rete Wi-Fi dell'hub e accedi al tuo account. Aggiungi un nuovo dispositivo e segui le istruzioni di configurazione nell'app.

4. Verifica la connessione Internet.

    Apri un sito web sul dispositivo collegato per verificare l'accesso a Internet. Puoi anche controllare lo stato della connessione sul touchscreen dell'hub o nel pannello di amministrazione web.

    Se la connessione non viene stabilita, verifica il modem e il cavo Ethernet, quindi controlla le impostazioni di connessione nella pagina INTERNET del pannello di amministrazione web. Per i dettagli, consulta [Configurare la connessione Ethernet](../../interface_guide/internet_ethernet.md).

5. (Facoltativo) Se preferisci altri tipi di connessione Internet, come ripetitore, tethering o rete cellulare, consulta le istruzioni corrispondenti di seguito.

    - [Configurare la connessione tramite ripetitore](../../interface_guide/internet_repeater.md)

    - [Configurare il tethering](../../interface_guide/internet_tethering.md)

    - [Configurare la connessione cellulare](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Configurare il sistema mesh {#set-up-the-mesh-system}

Velica 7 Mesh System include **un hub GL-VB7200BE e due nodi GL-VB3600BE**. I tre dispositivi sono già abbinati in fabbrica, quindi i nodi inclusi possono connettersi automaticamente all'hub.

1. Completa prima la configurazione iniziale dell'hub seguendo le istruzioni in [Configurare un singolo hub](#set-up-a-single-hub). Verifica che l'hub sia online prima di accendere i nodi.

2. Scegli il tipo di backhaul più adatto alla tua configurazione.

    - **Backhaul wireless** (consigliato) – Non serve un cavo Ethernet. Posiziona ciascun nodo entro la portata del Wi-Fi dell'hub, in un'area in cui desideri migliorare la copertura.

    - **Backhaul cablato** (facoltativo) – Collega una porta LAN dell'hub a una delle due porte Ethernet del nodo con un cavo Cat6/Cat6A o di categoria superiore. Se usi una presa Ethernet a muro, assicurati che sia collegata alla LAN dell'hub.

3. Accendi ciascun nodo con il relativo alimentatore USB-C da 5V/3A in dotazione.

    I nodi si connetteranno automaticamente alla rete mesh e sincronizzeranno il nome e la password della rete Wi-Fi con quelli dell'hub. Verifica che entrambi i nodi siano online sul touchscreen dell'hub o nella pagina MESH del suo pannello di amministrazione web.

4. Collega i dispositivi al sistema mesh tramite Wi-Fi o cavi Ethernet. Ora puoi usare la rete mesh Wi-Fi 7 in tutta la casa.

## Accedere al pannello di amministrazione web {#log-in-to-web-admin-panel}

Accedi al pannello di amministrazione web di Velica 7 per gestire altre impostazioni.

Per prima cosa, collega un dispositivo (ad esempio un computer, un portatile o uno smartphone) alla rete mesh di Velica 7 tramite Wi-Fi o cavo Ethernet.

Apri quindi un browser e inserisci `192.168.8.1` nella barra degli indirizzi per aprire la pagina di accesso. Inserisci la password di amministrazione per accedere al pannello di amministrazione web di Velica 7.

Le sezioni seguenti descrivono ciascun menu della barra di navigazione a sinistra del pannello di amministrazione web.

## Internet {#internet}

Nel menu a sinistra del pannello di amministrazione web, vai a **INTERNET**.

Questa pagina mostra lo stato della connessione Internet del router, lo stato del Wi-Fi e il numero di dispositivi connessi. A seconda del modello di router, puoi configurare fino a quattro modalità di accesso a Internet tramite Ethernet, ripetitore, tethering e rete cellulare. Puoi usare la procedura guidata per configurare l'accesso a Internet. Per i dettagli, consulta [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Nel menu a sinistra del pannello di amministrazione web, vai a **DNS**.

Il DNS (Domain Name System) traduce i nomi di dominio in indirizzi IP per consentire ai dispositivi di raggiungere le risorse Internet. Il router inoltra le richieste DNS dei dispositivi connessi a un resolver a monte, restituisce i risultati e può memorizzarli nella cache locale.

In questa pagina puoi usare i server DNS assegnati automaticamente dalla rete a monte o specificare server DNS personalizzati. Puoi anche configurare le opzioni DNS e aggiungere voci statiche per gli host. Per i dettagli, consulta [DNS](../../interface_guide/dns_v4.11.md).

## Wireless {#wireless}

Nel menu a sinistra del pannello di amministrazione web, vai a **WIRELESS**.

Questa pagina consente di configurare la rete Wi-Fi MLO, la rete principale, la rete ospite e la rete IoT. Quando crei una rete Wi-Fi MLO, seleziona entrambe le bande a 2,4 GHz e 5 GHz. Per le reti principale, ospite e IoT puoi configurare ciascuna banda separatamente. Per i dettagli, consulta [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Nel menu a sinistra del pannello di amministrazione web, vai a **MESH**.

Mesh è una funzionalità basata sullo standard Wi-Fi EasyMesh™ che estende la copertura Wi-Fi a tutta la casa e consente il roaming senza interruzioni. I due nodi inclusi in Velica 7 Mesh System sono già abbinati all'hub in fabbrica e si connettono automaticamente durante la [configurazione del sistema mesh](#set-up-the-mesh-system). Per informazioni generali sulla gestione dei nodi, consulta [Mesh](../../interface_guide/mesh.md#manage-nodes).

## Client {#clients}

Nel menu a sinistra del pannello di amministrazione web, vai a **CLIENTS**.

Questa pagina mostra informazioni sui dispositivi connessi. Per ogni client puoi visualizzare il nome, gli indirizzi IP e MAC, le velocità di download e upload e il traffico totale. Puoi anche bloccare il client o eseguire altre operazioni. Per i dettagli, consulta [Clients](../../interface_guide/clients.md).

## Servizi cloud {#cloud-services}

Nel menu a sinistra del pannello di amministrazione web, vai a **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account consente di collegare e gestire dispositivi e servizi cloud. Puoi accedere agevolmente sia a GoodCloud sia alla glinet App, gestendo la rete in modo sicuro e pratico ovunque e in qualsiasi momento. Per i dettagli, consulta [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    Il servizio GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un modo semplice e immediato per accedere da remoto e gestire i router GL.iNet. Per i dettagli, consulta [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS è una funzione di rete avanzata progettata per offrire accesso remoto e gestione dei dispositivi senza interruzioni. Sviluppato appositamente per l'integrazione con i router GL.iNet, GoodPAS utilizza il protocollo AmneziaWG con offuscamento del traffico integrato per garantire connessioni sicure e stabili. GoodPAS consente di accedere da remoto alla rete domestica. Quando il router di casa funge da nodo di uscita GoodPAS, il traffico Internet inviato tramite GoodPAS utilizza l’indirizzo IP pubblico WAN di quel router. Per i dettagli, consulta [GoodPAS](../../interface_guide/goodpas.md).

## VPN {#vpn}

Nel menu a sinistra del pannello di amministrazione web, vai a **VPN**.

Una VPN (rete privata virtuale) crea un tunnel di traffico sicuro e crittografato tra il dispositivo e il server VPN. Offre un ulteriore livello di privacy e sicurezza al client VPN e consente di accedere a una rete remota sul lato del server VPN.

Fai clic sulle schede seguenti per conoscere le funzioni VPN dei router GL.iNet.

=== "VPN Dashboard"

    La dashboard VPN mostra i dettagli della connessione VPN, come le regole di instradamento, il server connesso, le statistiche del traffico, l'IP virtuale del client e il registro di connessione, e consente di configurare impostazioni avanzate come il Kill Switch della VPN, il mascheramento IP e la MTU. Per ulteriori informazioni, consulta [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    La pagina VPN Client Profile semplifica la gestione delle connessioni del client VPN. Consente di accedere ad alcuni servizi VPN integrati e scaricarne facilmente i profili per la connessione VPN, oppure caricare manualmente i file di configurazione esportati dal sito web di un altro provider VPN. Per ulteriori informazioni, consulta [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Per configurare il router come client OpenVPN, consulta [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Per configurare il router come client WireGuard, consulta [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN è un protocollo VPN open source che utilizza tecniche di rete privata virtuale per stabilire connessioni sicure site-to-site o punto a punto.

    Velica 7 Mesh Hub, come gli altri router GL.iNet, supporta il protocollo OpenVPN e può essere configurato come server OpenVPN. Per ulteriori informazioni, consulta [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® è una VPN semplice, veloce e moderna che utilizza crittografia all'avanguardia. Mira a essere più veloce, semplice, leggera e utile di IPSec, evitandone la complessità.

    Velica 7 Mesh Hub, come gli altri router GL.iNet, supporta il protocollo WireGuard e può essere configurato come server WireGuard. Per ulteriori informazioni, consulta [WireGuard Server](../../interface_guide/wireguard_server.md).

## Rete {#network}

Nel menu a sinistra del pannello di amministrazione web, vai a **NETWORK**.

=== "Multi-WAN"

    Multi-WAN consente di configurare più connessioni Internet, ad esempio Ethernet, ripetitore, tethering USB e rete cellulare. In modalità failover, se la connessione attiva si interrompe, il router passa a un'altra connessione disponibile. In modalità Load Balance puoi usare più connessioni contemporaneamente per aumentare la larghezza di banda e migliorare la velocità di trasmissione complessiva. Per i dettagli, consulta [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Una LAN (Local Area Network) collega i dispositivi in un'area geografica limitata, come una casa o un ufficio. Consente di trasferire dati ad alta velocità e condividere risorse, facilitando la comunicazione tra i dispositivi.

    La pagina LAN centralizza la configurazione e la gestione della rete principale, della rete ospite, della rete IoT e delle reti VLAN personalizzate. Puoi creare e gestire più sottoreti per isolare diversi tipi di dispositivi o traffico. Per i dettagli, consulta [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    In questa pagina puoi controllare lo stato della connessione di ogni interfaccia, gestire il ruolo delle porte Ethernet (WAN o LAN) e visualizzare i dettagli delle porte, tra cui indirizzo MAC, velocità negoziata e stato attuale del collegamento. Puoi inoltre assegnare le interfacce fisiche alle sottoreti che hai creato. Per i dettagli, consulta [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6, o Internet Protocol version 6, è la versione più recente del protocollo Internet progettata per sostituire IPv4. Offre uno spazio di indirizzamento molto più ampio, permettendo un numero virtualmente illimitato di indirizzi IP univoci, elemento essenziale per il crescente numero di dispositivi collegati a Internet. Per i dettagli, consulta [IPv6](../../interface_guide/ipv6.md).

---

=== "IGMP Snooping"

    IGMP snooping è una tecnica di ottimizzazione della rete usata negli switch Ethernet per gestire e controllare il traffico multicast. Per i dettagli, consulta [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    La modalità di rete determina il ruolo e le funzioni del router in base alle esigenze della rete. Le modalità più comuni sono Router, Extender e Access Point. Per i dettagli, consulta [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway consente di estendere le funzionalità del router principale esistente senza sostituirlo o riconfigurarlo. Impostando un router GL.iNet come Drop-in Gateway, puoi aggiungere alla rete funzioni avanzate come AdGuard Home, VPN e DNS crittografato.

    Per configurare Drop-in Gateway, consulta le guide seguenti.

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [Come configurare Drop-in Gateway](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    L'accelerazione di rete può ridurre il carico della CPU e velocizzare l'inoltro dei pacchetti. Per i dettagli, consulta [Network Acceleration](../../interface_guide/network_acceleration.md).

## Controllo del traffico {#flow-control}

Nel menu a sinistra del pannello di amministrazione web, vai a **FLOW CONTROL**.

=== "Network Quality"

    La dashboard Network Quality monitora la qualità della connessione Internet in tempo reale. Valuta la reattività, la latenza e le prestazioni DNS, rilevando interruzioni della connessione e perdite di pacchetti. Queste metriche aiutano a identificare instabilità della rete e problemi di connettività che i soli test della larghezza di banda potrebbero non rilevare. Per i dettagli, consulta [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Data Statistics offre un pannello intelligente di analisi del traffico che classifica e visualizza l'utilizzo della rete per applicazione, consentendo di monitorare il traffico in tempo reale e quello storico. Per i dettagli, consulta [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter offre una protezione online intelligente basata sulla classificazione DPI e blocca automaticamente i siti web dannosi o malevoli per mantenere la rete sicura. Per i dettagli, consulta [Content Filter](../../interface_guide/content_filter.md).

---

=== "QoS"

    QoS (Quality of Service) ottimizza l'assegnazione della larghezza di banda dando priorità alle attività critiche, come videochiamate e giochi, durante la congestione della rete. Riduce la latenza e migliora le prestazioni complessive. Si applica al traffico dei client locali e dei tunnel del client VPN, ma non al traffico ricevuto quando il router funziona come server VPN. Per i dettagli, consulta [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) gestisce in modo intelligente il traffico di rete del router per ridurre al minimo la latenza e il "bufferbloat", rendendo più fluidi i giochi e le chiamate vocali. Per i dettagli, consulta [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control consente di gestire le attività online dei tuoi figli tramite orari flessibili e restrizioni dei contenuti. Puoi bloccare app e siti web inappropriati con un clic oppure inserire manualmente i domini in base alle necessità. Per i dettagli, consulta [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Sicurezza {#security}

Nel menu a sinistra del pannello di amministrazione web, vai a **SECURITY**.

=== "Security Scan"

    Security Scan esegue un controllo di sicurezza del router. Valuta le impostazioni di sicurezza e genera un punteggio di sicurezza, insieme ad avvisi sui rischi e suggerimenti di ottimizzazione. Puoi modificare la configurazione in base ai risultati della scansione per migliorare la sicurezza del router. Per i dettagli, consulta [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    ACL, acronimo di Access Control List, consente di creare regole per gestire il traffico di rete in base a protocolli di connessione, indirizzi dei dispositivi e porte. Le regole stabiliscono se consentire o bloccare l'accesso alla rete. In caso di conflitto tra più regole ACL, il sistema applica quella con priorità più alta. Per i dettagli, consulta [ACL](../../interface_guide/acl.md).

=== "Port Forwarding"

    Il port forwarding consente a server remoti e dispositivi su Internet di accedere a dispositivi all'interno di una rete privata. Per i dettagli, consulta [Port Forwarding](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    UPnP (Universal Plug and Play) consente ai dispositivi e alle applicazioni LAN compatibili di richiedere automaticamente mappature delle porte sui router GL.iNet. Queste mappature inoltrano il traffico WAN in ingresso a indirizzi IP e porte LAN specifici, consentendo ai client esterni di connettersi ai servizi locali senza configurare manualmente regole di port forwarding. Per i dettagli, consulta [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Admin Access consente di configurare diverse impostazioni di sicurezza per proteggere la rete e il router dagli accessi non autorizzati. La pagina include le opzioni seguenti:

    * Local Access Control – Gestisci e limita l'accesso all'interfaccia del router dai dispositivi collegati alla rete locale.
    * Remote Access Control – Configura e limita l'accesso all'interfaccia del router da postazioni remote su Internet, migliorando la sicurezza contro le minacce esterne.
    * Open Ports on Router – Controlla quali porte sono aperte sul router, limitando potenziali vulnerabilità e accessi non autorizzati.

    Per ulteriori informazioni, consulta [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    La pagina NAT Mode consente di attivare o disattivare Full Cone NAT e SIP ALG (Application Layer Gateway). Per i dettagli, consulta [NAT Mode](../../interface_guide/nat_settings.md).

## Applicazioni {#applications}

Nel menu a sinistra del pannello di amministrazione web, vai a **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in è un componente software che aggiunge funzioni specifiche a un programma esistente, consentendo di personalizzarlo ed estenderne le funzionalità. Per i dettagli, consulta [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Il DNS dinamico (DDNS) associa un nome di dominio all'indirizzo IP pubblico variabile del router. Per l'accesso remoto servono un indirizzo IP pubblico e un protocollo di accesso remoto attivo. Per i dettagli, consulta [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    L'archiviazione di rete è una soluzione centralizzata che consente a più utenti e dispositivi di accedere ai file e condividerli tramite la rete. Per i dettagli, consulta [Network Storage](../../interface_guide/network_storage.md).

---

=== "AdGuard Home"

    AdGuard Home è una soluzione di blocco di annunci e tracker a livello di rete che agisce come server DNS per filtrare contenuti indesiderati su tutti i dispositivi collegati alla rete domestica. Per i dettagli, consulta [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale è un servizio VPN che consente di accedere ai dispositivi e alle applicazioni ovunque. Per i dettagli, consulta [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier è una soluzione di rete software-defined che consente agli utenti di creare reti virtuali sicure su Internet, collegando i dispositivi come se fossero sulla stessa rete locale. Per i dettagli, consulta [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor, abbreviazione di The Onion Router, consente al router di instradare automaticamente attraverso la rete Tor il traffico TCP dei dispositivi connessi diretto a Internet. Non occorre configurare un proxy sui singoli dispositivi. I siti web pubblici visitati tramite Tor vedono l'indirizzo IP del nodo di uscita Tor anziché il tuo indirizzo IP pubblico. Per i dettagli, consulta [Tor](../../interface_guide/tor.md).

## Sistema {#system}

Nel menu a sinistra del pannello di amministrazione web, vai a **SYSTEM**.

=== "Overview"

    La pagina Overview fornisce una panoramica completa dello stato attuale del router e delle relative metriche di prestazione. In questa pagina puoi visualizzare:

    * CPU Average Load – Monitora il carico medio della CPU del router per valutare le prestazioni e individuare eventuali colli di bottiglia.
    * Memory Usage – Controlla quanta memoria del router è in uso, aiutando nella gestione delle risorse.
    * Flash Usage – Visualizza l'utilizzo della memoria flash del router, assicurando che ci sia spazio sufficiente per firmware e dati di configurazione.
    * Device Info – Accedi a informazioni dettagliate sul sistema del tuo router, inclusi tempo di attività, nome host, modello, architettura, versione OpenWrt, versione del kernel, ID dispositivo, MAC dispositivo e S/N dispositivo.
    * External Storage – Controlla lo stato di eventuali dispositivi di archiviazione esterni collegati al router, come unità USB o schede TF.

    Queste funzioni offrono informazioni e controlli essenziali per gestire e monitorare il funzionamento del router. Per i dettagli, consulta [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La pagina Admin Password consente di gestire la password dell'interfaccia di amministrazione, in modo che solo gli utenti autorizzati possano modificare le impostazioni. Per i dettagli, consulta [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La pagina Upgrade consente di aggiornare il firmware del router alla versione più recente per migliorare le prestazioni e la sicurezza e aggiungere nuove funzioni.

    * Firmware Online Upgrade – Il router verifica automaticamente sul server del produttore se è disponibile una nuova versione del firmware. Se disponibile, puoi installarla online.
    * Firmware Local Upgrade – Carica manualmente un file del firmware dal computer per scegliere la versione da installare e il momento dell'aggiornamento.
    * DPI Online Upgrade – Verifica la disponibilità di aggiornamenti per il motore DPI e il relativo database delle firme e li aggiorna per garantire l'identificazione accurata del traffico in Data Statistics, Content Filter e altre funzioni basate su DPI.

    Per ulteriori informazioni, consulta [Upgrade](../../interface_guide/upgrade.md).

---

=== "Scheduled Tasks"

    Nella pagina Scheduled Tasks puoi automatizzare varie funzioni del router in base a una pianificazione predefinita. Di seguito sono descritte le funzioni principali.

    * LCD Display Schedule – Imposta gli orari di accensione e spegnimento automatici dello schermo LCD del router per ridurre l'inquinamento luminoso in determinate fasce orarie.
    * Schedule Reboot – Configura il router in modo che si riavvii automaticamente a intervalli specificati, contribuendo a mantenere prestazioni e stabilità ottimali.
    * Wi-Fi Status Schedule – Pianifica l'attivazione delle bande Wi-Fi a 5 GHz e 2,4 GHz e del Wi-Fi MLO per gestire la disponibilità della rete e ridurre il consumo energetico.

    Con queste opzioni puoi controllare meglio il funzionamento del router e adattarlo alle tue esigenze. Per i dettagli, consulta [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    Nella pagina Display Management puoi gestire il touchscreen e le relative impostazioni.

    - Function Management – Scegli quali funzioni visualizzare sul touchscreen in base alle tue esigenze.
    - Wallpaper – Personalizza lo sfondo e lo stile della schermata di riattivazione.
    - Brightness – Regola la luminosità del touchscreen con il cursore o inserisci una percentuale specifica in base alle condizioni di luce.
    - Auto Lock – Imposta il tempo di inattività dopo il quale lo schermo si blocca automaticamente. Puoi scegliere un intervallo da 1 a 30 minuti.
    - Screen Always On – Scegli se mantenere il touchscreen sempre acceso o spegnerlo dopo un periodo di inattività.
    - Enable Screen Passcode – Imposta un codice di accesso per proteggere ulteriormente il touchscreen.

    Per ulteriori informazioni, consulta [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    Nella pagina Time Zone puoi impostare il fuso orario corretto del router, in modo che tutte le attività pianificate, i registri e gli eventi di sistema riportino l'ora locale corretta. Questa impostazione è essenziale per mantenere registrazioni precise ed eseguire le operazioni pianificate all'ora prevista.

    Per ulteriori informazioni, consulta [Time Zone](../../interface_guide/time_zone.md).

---

=== "Reset Firmware"

    La pagina Reset Firmware consente di ripristinare le impostazioni predefinite della versione del firmware installata sul router, cancellando tutte le configurazioni personalizzate. Può essere utile per risolvere problemi persistenti o ripartire dalla configurazione predefinita del firmware attuale. Per i dettagli, consulta [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La pagina Log offre accesso a vari registri che memorizzano attività ed eventi del router, aiutando nella risoluzione dei problemi e nel monitoraggio delle prestazioni. Questa pagina include:

    * System Log – Registri dettagliati di eventi e attività a livello di sistema.
    * Kernel Log – Registri relativi alle operazioni e agli eventi del kernel.
    * Crash Log – Registrazioni di arresti anomali ed errori del sistema, utili per diagnosticare problemi critici.
    * Cloud Log – Registri di interazioni e attività relative ai servizi GoodCloud integrati con il router.
    * Nginx Log – Registri dal server Web Nginx, se utilizzato dal router, che descrivono in dettaglio il traffico Web e le operazioni del server.

    Il pulsante Export Log consente di esportare tutti i registri raccolti per l'analisi da parte del supporto tecnico. Questa funzione aiuta a diagnosticare problemi complessi e a ottenere assistenza professionale.

    Per ulteriori informazioni, consulta [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    La pagina Advanced Settings offre accesso a opzioni di configurazione avanzata tramite l'interfaccia OpenWrt LuCI, consentendo agli utenti esperti di regolare in modo dettagliato impostazioni e funzioni del router oltre a quelle disponibili nell'interfaccia di base. Include configurazioni di rete dettagliate, impostazioni firewall e altre personalizzazioni avanzate del sistema. Per i dettagli, consulta [Advanced Settings](../../interface_guide/advanced_settings.md).
