# Guida utente di HaLowLink 2 {#halowlink-2-user-guide}

## Panoramica del prodotto {#product-overview}

HaLowLink 2 è un router Wi-Fi HaLow a lungo raggio progettato per la connettività IoT in abitazioni, aziende agricole, magazzini ed edifici separati. Basato su IEEE 802.11ah, Wi-Fi HaLow opera nella banda inferiore a 1 GHz per offrire una portata maggiore e una migliore penetrazione attraverso pareti e altri ostacoli rispetto al Wi-Fi convenzionale a frequenze più elevate. HaLowLink 2 combina Wi-Fi HaLow con Wi-Fi a 2.4 GHz e connettività Ethernet WAN/LAN. Utilizzalo per collegare dispositivi compatibili con HaLow oppure abbina due unità per estendere la rete a dispositivi Wi-Fi standard e cablati in una posizione remota.

![Panoramica di HaLowLink 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## Come configurare HaLowLink 2 {#how-to-set-up-halowlink-2}

### 1. Installa l'antenna {#1-install-the-antenna}

1. Collega l'antenna HaLow al connettore per l'antenna sul router.
2. Inserisci il router nel supporto e mantieni l'antenna in posizione verticale.
3. Accendi il router con un alimentatore da 5V/2A e attendi che si avvii.

![Installazione dell'antenna](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Collega il dispositivo {#2-connect-your-device}

Collega il tuo dispositivo, ad esempio un computer o uno smartphone, all'unità HaLowLink 2 che stai configurando utilizzando uno dei metodi seguenti.

- **Ethernet:** Collega il dispositivo alla porta **LAN** del router con un cavo Ethernet.
- **Wi-Fi:** Sul dispositivo, vai su Settings -> WLAN e cerca il nome della rete Wi-Fi di HaLowLink 2 (**SSID**) nell'elenco delle reti disponibili. Inserisci la **Wi-Fi Key** per connetterti. Il nome della rete e la password predefiniti sono stampati sull'etichetta inferiore di HaLowLink 2.

!!! Tip

    Telefoni e portatili standard si collegano a HaLowLink 2 tramite il Wi-Fi a 2.4 GHz o la porta LAN. Per collegarti alla rete Wi-Fi HaLow Sub-1 GHz, è necessario un dispositivo compatibile con HaLow.

### 3. Accedi al pannello di amministrazione web {#3-log-in-to-web-admin-panel}

Apri un browser web sul dispositivo collegato e inserisci [http://192.168.8.1](http://192.168.8.1) nella barra degli indirizzi. Segui le istruzioni sullo schermo per impostare una password di amministratore, configurare le reti Wi-Fi e completare la configurazione iniziale.

![Accesso web: password di amministratore](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Imposta la password di amministratore)</small>

![Accesso web: reti Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Configura le reti Wi-Fi)</small>

### 4. Configura l'accesso a Internet del router {#4-router-internet-setup}

Collega il router HaLowLink 2 a Internet tramite una connessione Ethernet o Repeater. Se vuoi utilizzare la funzione Multi-WAN per il failover o il bilanciamento del carico della connessione Internet, configura sia Ethernet sia Repeater.

=== "Ethernet"

    1. Collega la porta **WAN** di HaLowLink 2 a un modem o a un router a monte con un cavo Ethernet.
    2. Se la connessione è attiva, l'indicatore LED di stato dell'unità HaLowLink 2 diventa verde fisso.
    3. Accedi al pannello di amministrazione web di HaLowLink 2 e vai alla sezione **INTERNET** -> **Ethernet**. Se la connessione è attiva, qui vengono visualizzati i dettagli Ethernet, come l'indirizzo IP e il gateway.

=== "Repeater"

    1. Accedi al pannello di amministrazione web di HaLowLink 2 e vai alla sezione **INTERNET** -> **Repeater**.
    2. Fai clic su **Connect** per cercare le reti Wi-Fi nelle vicinanze.
    3. Seleziona la rete Wi-Fi del router a monte dall'elenco delle reti disponibili, inserisci la password corretta e connettiti.
    4. Se la connessione è attiva, l'indicatore LED di stato dell'unità HaLowLink 2 diventa verde fisso e i dettagli Repeater, come l'indirizzo IP e il gateway, vengono visualizzati nella pagina INTERNET.

### 5. Collega i dispositivi a HaLowLink 2 {#5-connect-to-halowlink-2}

Collega la telecamera, il sensore, il computer o un altro dispositivo a HaLowLink 2 tramite un **cavo Ethernet**, **Wi-Fi a 2.4 GHz** o **Wi-Fi HaLow Sub-1 GHz**.

Verifica che i dispositivi collegati possano accedere alla rete. Se il collegamento HaLow è debole o instabile, avvicina il dispositivo e tieni le unità lontane da ostacoli di grandi dimensioni e armadi metallici.

*La portata del Wi-Fi HaLow può raggiungere 1 km (0.6 miglia), a seconda degli ostacoli, delle interferenze e dell'ambiente di installazione.*

## Estendere la copertura con una sola unità {#using-a-single-unit-to-extend-coverage}

Se il router principale non supporta il Wi-Fi Sub-1 GHz, la sua portata potrebbe essere insufficiente per raggiungere dispositivi IoT lontani. Aggiungi un router HaLowLink 2 per estendere la copertura su lunghe distanze con la radio Sub-1 GHz (HaLow), che raggiunge fino a 1 km (0.6 miglia), mantenendo connessi telecamere remote, sensori e altri dispositivi intelligenti.

![Topologia con una sola unità](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

Come mostrato sopra, **HaLowLink 2** `192.168.20.0/24` si collega al router principale **GL-BE9300 Flint 3** `192.168.8.0/24` a monte tramite un cavo Ethernet o Wi-Fi, configurandolo cioè come ripetitore. In questo modo, dispositivi come telecamere e sensori possono continuare a collegarsi al Wi-Fi tramite 2.4 GHz o Sub-1 GHz, anche se si trovano lontano.

## Coprire distanze maggiori con due unità {#using-two-units-for-further-distance}

Se le telecamere, i sensori e gli altri dispositivi IoT si trovano troppo lontano dall'edificio principale, puoi installare una coppia di unità HaLowLink 2. L'unità principale si collega a Internet tramite Ethernet, mentre l'unità remota si collega alla principale tramite una connessione Wi-Fi Sub-1 GHz (HaLow) a lungo raggio, fino a 1 km*, e fornisce Wi-Fi a 2.4 GHz nella posizione remota.

![Topologia con due unità](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*La portata del Wi-Fi HaLow può raggiungere 1 km (0.6 miglia), a seconda degli ostacoli, delle interferenze e dell'ambiente di installazione.*

!!! note "Verifica eventuali conflitti di sottorete"

    Quando utilizzi due unità HaLowLink 2, assicurati che il router a monte, se presente, l'unità principale HaLowLink 2 e l'unità remota HaLowLink 2 utilizzino sottoreti LAN separate. Se un'unità segnala un conflitto, apri **NETWORK** -> **Subnet** su tale unità, fai clic su **Edit** in **Main Network** e modifica **Router IP Address** impostando una sottorete non utilizzata.

    Ad esempio, modifica l'IP predefinito `192.168.8.1` in `192.168.20.1` solo se la sottorete `192.168.20.0/24` non è già utilizzata da un altro router in questa configurazione. Applica la modifica, ricollega il dispositivo e accedi al nuovo indirizzo. Utilizza tale indirizzo per i passaggi di configurazione successivi.

## Accesso locale alle telecamere {#local-camera-access}

Questa sezione descrive come accedere a una telecamera collegata al router HaLowLink 2 da un NVR o un PC sulla LAN del router principale. Scegli uno dei metodi seguenti.

![Topologia per l'accesso locale alle telecamere](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Prima di iniziare {#before-you-begin}

- Accedi sia al router principale sia al router HaLowLink 2.
- Annota l'indirizzo IP WAN assegnato a HaLowLink 2 dal router principale. Potrebbe servirti più avanti nella configurazione.
- Annota l'indirizzo MAC e l'indirizzo IP attuale della telecamera.
- Verifica le porte utilizzate dalla telecamera. La tabella seguente elenca quelle più comuni.

    | Porta | Protocollo | Scopo |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | Flusso video RTSP |
    | 80 / 8080 | TCP | Controllo HTTP / ONVIF |
    | 8000 | TCP | Streaming del produttore (dipende dal modello) |
    | 3702 | UDP | ONVIF WS-Discovery (multicast `239.255.255.250`) |

### Metodo 1. Modalità Access Point {#method-1-access-point-mode}

In questa configurazione, il router HaLowLink 2 funziona come punto di accesso con le funzioni NAT e DHCP disabilitate, mentre il router principale esegue il NAT e funge da server DHCP. Tutti i dispositivi collegati al router principale e a HaLowLink 2 ricevono gli indirizzi dal router principale e condividono una sola sottorete.

**Nota**: Dopo il passaggio alla modalità Access Point, il pannello di amministrazione web di HaLowLink 2 non sarà più disponibile tramite l'indirizzo IP LAN originale. Dovrai accedere al router a monte per trovare l'indirizzo IP assegnato a HaLowLink 2 e utilizzarlo per accedere al suo pannello di amministrazione web. Se non hai accesso al router a monte, tieni premuto il pulsante Reset su HaLowLink 2 per **4 secondi** per ripristinare la modalità Router predefinita.

Segui questi passaggi per configurare HaLowLink 2 come punto di accesso.

1. Collega una porta LAN del router principale alla porta WAN di HaLowLink 2 con un cavo Ethernet. Lascia scollegata la porta LAN del router HaLow.

2. Accedi al pannello di amministrazione web di HaLowLink 2 e vai su **NETWORK** -> **Network Mode**. Seleziona la modalità **Access Point** e fai clic su **Apply**.

3. Accedi al router principale e crea una prenotazione DHCP per la telecamera remota. Assegnale un indirizzo IP statico nella sottorete principale, ad esempio `192.168.8.100`, per evitare cambiamenti di IP al riavvio del router o della telecamera.

4. Aggiungi la telecamera all'NVR, automaticamente tramite rilevamento oppure manualmente tramite l'indirizzo IP.

**Nota:** Questo metodo mantiene il rilevamento automatico ONVIF e mDNS, perché tutti i dispositivi rimangono nello stesso dominio di broadcast.

### Metodo 2. Doppio NAT con port forwarding {#method-2-double-nat-with-port-forwarding}

Utilizza questo metodo se vuoi mantenere la sottorete separata di HaLowLink 2, ad esempio per isolare il traffico broadcast.

Sia HaLowLink 2 sia il router principale mantengono le funzioni NAT e DHCP, creando un doppio NAT in questa configurazione di rete.

1. Collega una porta LAN del router principale alla porta WAN di HaLowLink 2 con un cavo Ethernet. Lascia scollegata la porta LAN del router HaLow.

    Se preferisci un collegamento Wi-Fi tra il router principale e HaLowLink 2, configura HaLowLink 2 come ripetitore.

2. Accedi al pannello di amministrazione web di HaLowLink 2 e vai su **NETWORK** -> **Subnet**. Fai clic su **Edit** in **Main Network** e individua **Address Reservation**.

3. Crea una prenotazione DHCP per la telecamera e assegnale un indirizzo IP statico, ad esempio `192.168.20.100`, per evitare cambiamenti di IP al riavvio del router o della telecamera.

4. Apri **SECURITY** -> **Port Forwarding**. Crea regole di port forwarding per ogni porta necessaria all'NVR.

    Ad esempio, inoltra `HaLowLink 2's WAN IP:554` a `Camera's IP:554`. Ripeti per le porte HTTP, ONVIF e di streaming del produttore. Non inoltrare le porte della telecamera su Internet.

5. Nell'NVR, aggiungi manualmente la telecamera utilizzando l'indirizzo inoltrato, ad esempio `rtsp://HaLowLink 2's WAN IP:554/...`.

### Verifica la connessione {#verify-connection}

Se utilizzi il metodo 1, esegui `ping <camera-ip>` dall'NVR o dal PC collegato al router principale.

Se utilizzi il metodo 2, verifica la porta RTSP inoltrata dall'NVR o dal PC collegato al router principale, ad esempio con `nc -vz <halowlink2-wan-ip> 554`. Apri l'URL RTSP inoltrato in VLC per confermare che il flusso venga riprodotto.

## Internet {#internet}

Le sezioni seguenti descrivono ogni menu nella barra di navigazione sinistra del pannello di amministrazione web di HaLowLink 2.

Nel menu laterale sinistro del pannello di amministrazione web, vai su **INTERNET**.

Questa pagina mostra lo stato della connessione Internet del router, lo stato del Wi-Fi e il numero di dispositivi collegati. Consente inoltre di configurare due connessioni Internet: Ethernet e Repeater. Puoi utilizzare Setup Wizard per farti guidare nella configurazione dell'accesso a Internet. Per ulteriori informazioni, consulta [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **WIRELESS**.

La pagina Wireless consente di configurare varie reti Wi-Fi, incluse Main network, HaLow network (Sub-1 GHz), Guest network e IoT network. Le bande Wi-Fi supportate variano in base al modello. Per ulteriori informazioni, consulta [Wireless](../../interface_guide/wireless.md).

## Client {#clients}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLIENTS**.

La pagina Clients mostra informazioni sui dispositivi collegati. Per ogni client visualizza nome, indirizzi IP e MAC, velocità di download e upload, traffico totale e offre la possibilità di bloccare il client o eseguire altre azioni. Per ulteriori informazioni, consulta [Clients](../../interface_guide/clients.md).

## Servizi cloud {#cloud-services}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account consente di collegare e gestire i dispositivi e i servizi cloud. Puoi accedere agevolmente sia a GoodCloud sia alla glinet App, con un'esperienza sicura e migliorata. In questo modo puoi gestire la rete più comodamente, ovunque e in qualsiasi momento. Per ulteriori informazioni, consulta [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un modo semplice per accedere da remoto e gestire i router GL.iNet. Per ulteriori informazioni, consulta [GoodCloud](../../interface_guide/cloud.md).

## VPN {#vpn}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **VPN**.

Una VPN (rete privata virtuale) crea un tunnel sicuro e crittografato tra il dispositivo e il server VPN. Offre un ulteriore livello di privacy e sicurezza al client VPN e consente di accedere a una rete remota sul lato del server VPN.

Fai clic sulle schede seguenti per conoscere le funzioni VPN dei router GL.iNet.

=== "VPN Dashboard"

    La dashboard VPN mostra i dettagli della connessione VPN, come le regole di instradamento, il server connesso, le statistiche del traffico, l'IP virtuale del client e il registro di connessione, e consente di configurare impostazioni avanzate come il Kill Switch della VPN, il mascheramento IP e la MTU. Per ulteriori informazioni, consulta [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    La pagina VPN Client Profile semplifica la gestione delle connessioni del client VPN. Consente di accedere ad alcuni servizi VPN integrati e scaricarne facilmente i profili per la connessione VPN, oppure caricare manualmente i file di configurazione esportati dal sito web di un altro provider VPN. Per ulteriori informazioni, consulta [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Per configurare il router come client OpenVPN, consulta [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Per configurare il router come client WireGuard, consulta [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN è un protocollo VPN open source che utilizza tecniche di rete privata virtuale per stabilire connessioni sicure site-to-site o punto a punto.

    HaLowLink 2, come gli altri router GL.iNet, supporta il protocollo OpenVPN e può essere configurato come server OpenVPN. Per ulteriori informazioni, consulta [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® è una VPN semplice, veloce e moderna che utilizza crittografia all'avanguardia. Mira a essere più veloce, semplice, leggera e utile di IPSec, evitandone la complessità.

    HaLowLink 2, come gli altri router GL.iNet, supporta il protocollo WireGuard e può essere configurato come server WireGuard. Per ulteriori informazioni, consulta [WireGuard Server](../../interface_guide/wireguard_server.md).

## Rete {#network}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **NETWORK**.

=== "Multi-WAN"

    Multi-WAN consente di configurare le connessioni Internet Ethernet e Repeater. In modalità Failover, se la connessione attiva si interrompe, il router passa automaticamente all'altra connessione disponibile. Per ulteriori informazioni, consulta [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    La pagina Subnet centralizza la configurazione e la gestione di Main Network, Guest Network, IoT Network e delle reti VLAN personalizzate. Puoi creare e gestire più sottoreti per isolare diversi tipi di dispositivi o traffico. Per ulteriori informazioni, consulta [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    La pagina Ethernet Port visualizza tutte le interfacce del router. Puoi consultare lo stato di connessione di ogni interfaccia, gestire i ruoli delle porte Ethernet (WAN o LAN) e visualizzare dettagli delle porte come indirizzo MAC, velocità negoziata e stato attuale del collegamento. Puoi inoltre assegnare le interfacce fisiche a qualsiasi sottorete che hai creato. Per ulteriori informazioni, consulta [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "DNS"

    La pagina DNS consente di impostare server DNS personalizzati, abilitare la protezione dagli attacchi DNS rebinding, sovrascrivere le impostazioni DNS di tutti i client e consentire ai DNS personalizzati di sovrascrivere i DNS della VPN. Puoi utilizzare i server DNS ottenuti automaticamente dai dispositivi a monte oppure specificare manualmente server DNS personalizzati. Per ulteriori informazioni, consulta [DNS](../../interface_guide/dns.md).

<br>

=== "IPv6"

    IPv6, o Internet Protocol version 6, è la versione più recente del protocollo Internet progettata per sostituire IPv4. Offre uno spazio di indirizzamento molto più ampio, consentendo un numero virtualmente illimitato di indirizzi IP univoci, essenziale per il crescente numero di dispositivi connessi a Internet. Per ulteriori informazioni, consulta [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping è una tecnica di ottimizzazione della rete utilizzata negli switch Ethernet per gestire e controllare il traffico multicast. Per ulteriori informazioni, consulta [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    La modalità di rete determina come un dispositivo si connette a una rete e comunica con altri dispositivi. Per ulteriori informazioni, consulta [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    L'accelerazione di rete può ridurre il carico della CPU e accelerare l'inoltro dei pacchetti di traffico. Per ulteriori informazioni, consulta [Network Acceleration](../../interface_guide/network_acceleration.md).

## Controllo del traffico {#flow-control}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **FLOW CONTROL**. Qui puoi abilitare Parental Control.

Consente di impostare gli orari di blocco dell'accesso a Internet per i dispositivi utilizzati abitualmente dai tuoi figli, ad esempio smartphone e tablet, e di bloccare app e siti web inappropriati, per proteggere la qualità del sonno e l'ambiente online dei tuoi figli. Per ulteriori informazioni, consulta [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Sicurezza {#security}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SECURITY**.

=== "Port Forwarding"

    Il port forwarding consente a server remoti e dispositivi su Internet di accedere a dispositivi all'interno di una rete privata. Per ulteriori informazioni, consulta [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Admin Access consente di configurare varie impostazioni di sicurezza per proteggere la rete e il router da accessi non autorizzati. Questa pagina include le seguenti opzioni:

    * Local Access Control: gestisci e limita l'accesso all'interfaccia del router dai dispositivi collegati alla rete locale.
    * Remote Access Control: configura e limita l'accesso all'interfaccia del router da posizioni remote su Internet, migliorando la sicurezza contro le minacce esterne.
    * Open Ports on Router: controlla quali porte sono aperte sul router, limitando potenziali vulnerabilità e accessi non autorizzati.

    Per ulteriori informazioni, consulta [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    La pagina NAT Mode consente di abilitare o disabilitare le funzioni Full Cone NAT e SIP ALG. Per ulteriori informazioni, consulta [NAT Mode](../../interface_guide/nat_settings.md).

## Applicazioni {#applications}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in è un componente software che aggiunge funzioni o funzionalità specifiche a un programma esistente, consentendone la personalizzazione e l'ampliamento delle capacità. Per ulteriori informazioni, consulta [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) rileva automaticamente e aggiorna in tempo reale l'indirizzo IP associato a un dominio. Collega un nome di dominio all'indirizzo IP pubblico dinamico del router, consentendo l'accesso remoto alla rete senza un indirizzo IP statico. Per ulteriori informazioni, consulta [Dynamic DNS](../../interface_guide/ddns.md).

## Sistema {#system}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SYSTEM**.

=== "Overview"

    La pagina Overview fornisce una panoramica completa dello stato attuale del router e delle metriche di prestazione. In questa pagina puoi visualizzare:

    * CPU Average Load: monitora il carico medio della CPU del router per valutarne le prestazioni e identificare potenziali colli di bottiglia.
    * Memory Usage: verifica quanta memoria del router è in uso per agevolare la gestione delle risorse.
    * LED Control: accendi o spegni i LED del router per personalizzare gli indicatori visivi del dispositivo.
    * Flash Usage: visualizza l'utilizzo della memoria flash del router per assicurarti che ci sia spazio sufficiente per il firmware e i dati di configurazione.
    * Device Info: accedi alle informazioni dettagliate sul sistema del router, tra cui tempo di attività, nome host, modello, architettura, versione di OpenWrt, versione del kernel, ID del dispositivo, MAC del dispositivo e S/N del dispositivo.
    * External Storage: verifica lo stato dei dispositivi di archiviazione esterna collegati al router, come unità USB o schede TF.

    Queste funzioni offrono informazioni e controlli essenziali per gestire e monitorare il funzionamento del router in modo efficace. Per ulteriori informazioni, consulta [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La pagina Admin Password consente di gestire la password dell'interfaccia di amministrazione del router per garantire che solo gli utenti autorizzati possano modificare le impostazioni. Per ulteriori informazioni, consulta [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La pagina Upgrade consente di aggiornare il firmware del router alla versione più recente, con miglioramenti delle prestazioni, della sicurezza e nuove funzioni. Questa pagina offre due opzioni di aggiornamento:

    * Firmware Online Upgrade: verifica automaticamente la disponibilità della versione più recente del firmware sul server del produttore. Puoi installarla se è disponibile online.
    * Firmware Local Upgrade: carica manualmente un file del firmware dal computer per aggiornare il router, mantenendo il controllo sulla versione e sul momento dell'aggiornamento.

    Queste opzioni consentono di mantenere il router aggiornato con le migliorie e le correzioni più recenti. Per ulteriori informazioni, consulta [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    La pagina Scheduled Tasks consente di automatizzare varie funzioni del router secondo una pianificazione predefinita, migliorando praticità ed efficienza. Le funzioni principali di questa pagina includono:

    * LED Display Schedule: imposta un orario per accendere o spegnere automaticamente i LED del router, riducendo l'inquinamento luminoso in determinati momenti.
    * Schedule Reboot: configura il router per riavviarsi automaticamente a intervalli specificati, contribuendo a mantenere prestazioni e stabilità ottimali.
    * Wi-Fi Status Schedule: imposta un orario per controllare il Wi-Fi a 2.4GHz e gestire meglio la disponibilità della rete e il consumo energetico.

    Queste opzioni di pianificazione offrono un maggiore controllo sul funzionamento del router per adattarlo alle tue esigenze e preferenze. Per ulteriori informazioni, consulta [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    La pagina Time Zone consente di impostare il fuso orario corretto del router, in modo che tutte le attività pianificate, i registri e gli eventi di sistema abbiano data e ora precise secondo l'ora locale. Questa impostazione è essenziale per mantenere registrazioni accurate e per la corretta esecuzione delle configurazioni basate sull'orario. Per ulteriori informazioni, consulta [Time Zone](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    La pagina Reset Firmware consente di ripristinare le impostazioni predefinite della versione attuale del firmware del router, eliminando tutte le configurazioni personalizzate. Questa procedura ripristina il router alla configurazione predefinita della versione del firmware attualmente installata. Può essere utile per risolvere problemi persistenti o per ricominciare con la configurazione predefinita del firmware attuale. Per ulteriori informazioni, consulta [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La pagina Log consente di accedere a vari registri delle attività e degli eventi del router, utili per la risoluzione dei problemi e il monitoraggio delle prestazioni. Questa pagina include:

    * System Log: registrazioni dettagliate degli eventi e delle attività a livello di sistema.
    * Kernel Log: registrazioni delle operazioni e degli eventi del kernel.
    * Crash Log: registrazioni di arresti anomali ed errori del sistema, utili per diagnosticare problemi critici.
    * Cloud Log: registrazioni delle interazioni e delle attività relative ai servizi GoodCloud integrati nel router.
    * Nginx Log: registrazioni del server web Nginx, se utilizzato dal router, con dettagli sul traffico web e sulle operazioni del server.

    La pagina include inoltre un pulsante Export Log che consente di esportare tutti i registri raccolti per l'analisi da parte dell'assistenza tecnica. Questa funzione aiuta a diagnosticare problemi complessi e a ottenere assistenza professionale. Per ulteriori informazioni, consulta [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    La pagina Advanced Settings consente di accedere alle opzioni di configurazione avanzate tramite l'interfaccia OpenWrt LuCI, permettendo agli utenti esperti di modificare le impostazioni e le funzioni del router oltre alle opzioni dell'interfaccia di base. Include configurazioni di rete dettagliate, impostazioni del firewall e altre personalizzazioni avanzate del sistema. Per ulteriori informazioni, consulta [Advanced Settings](../../interface_guide/advanced_settings.md).
