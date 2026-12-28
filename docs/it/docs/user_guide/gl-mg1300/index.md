# Guida utente di Mango 2 (GL-MG1300) {#mango-2-gl-mg1300-user-guide}

## Panoramica del prodotto {#product-overview}

Mango 2 (GL-MG1300) è il primo mini router da viaggio Wi-Fi 5 dual-band di GL.iNet, caratterizzato da un design ultrasottile e portatile. Offre velocità teoriche di 400 Mbps (2,4 GHz) e 866 Mbps (5 GHz), con configurazione MIMO 2×2. Inoltre, include OpenVPN e WireGuard preinstallati, supporta oltre 30 servizi VPN per crittografare il traffico di rete quando il client VPN è abilitato e consente la gestione remota tramite GoodCloud, coniugando prestazioni, praticità e sicurezza.

![mg1300 illustration](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/mg1300_overview.jpg){class="glboxshadow"}

## Contenuto della confezione {#package-contents}

- 1 x Mango 2 (GL-MG1300)
- 1 x Manuale utente
- 1 x Cavo di alimentazione da USB-C a USB-C
- 1 x Biglietto di ringraziamento

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/unboxing.png){class="glboxshadow"}

Guarda il video di unboxing di Mango 2 qui sotto.

<iframe width="560" height="315" src="https://www.youtube.com/embed/xwHgLdWPwPc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Come configurare Mango 2 {#how-to-set-up-mango-2}

Guarda questo video di configurazione o segui i passaggi qui sotto.

<iframe width="560" height="315" src="https://www.youtube.com/embed/-dct81JynMY" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Accendi il router {#1-power-on}

Collega il cavo di alimentazione USB Type-C alla porta di alimentazione del router. Collega l'altra estremità a un alimentatore da 5 V/2 A (non incluso), quindi inseriscilo in una presa elettrica.

### 2. Collega un dispositivo {#2-connect-device}

Collega un dispositivo (ad esempio computer, laptop o smartphone) al router tramite Wi-Fi o Ethernet.

- Ethernet

    Collega il dispositivo alla porta LAN del router utilizzando un cavo Ethernet.

- Wi-Fi

    Sul dispositivo, apri Settings -> WLAN, individua il nome della rete Wi-Fi del router nell'elenco delle reti disponibili e inserisci la password. Il nome e la password predefiniti sono riportati sull'etichetta nella parte inferiore del router.

### 3. Accedi al pannello di amministrazione web {#3-log-in-to-web-admin-panel}

Apri un browser web, inserisci `192.168.8.1` nella barra degli indirizzi ed effettua l'accesso. Scegli la lingua, imposta la password amministratore, quindi fai clic su **Apply**.

Se modifichi le informazioni Wi-Fi, dovrai riconnettere il dispositivo alla rete Wi-Fi del router utilizzando le credenziali aggiornate.

### 4. Configurazione della connessione Internet {#4-internet-setup}

**Nota:** Le seguenti istruzioni si applicano agli utenti che configurano il router tramite il GL.iNet Web Admin Panel. Se preferisci utilizzare l'app GL.iNet, [scarica l'app](https://www.gl-inet.com/app/){target="_blank"} e segui le istruzioni visualizzate.

Configura Mango 2 utilizzando uno dei metodi di connessione Internet supportati: Ethernet, Repeater, Tethering o Cellular. Per utilizzare [Multi-WAN](../../interface_guide/multi-wan.md), configura più di una connessione Internet.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_ethernet.png){class="glboxshadow"}

    Collega la porta WAN di Mango 2 a un dispositivo upstream, ad esempio un modem, tramite un cavo Ethernet.

    Quando la connessione a Internet va a buon fine, nella sezione Ethernet della pagina INTERNET compare un punto verde.

    Per istruzioni dettagliate, fai riferimento a [Collegarsi a Internet tramite cavo Ethernet](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_repeater.png){class="glboxshadow"}

    1. Nella pagina INTERNET del pannello di amministrazione web, individua la sezione Repeater e fai clic su **Connect**.
    2. Seleziona una rete Wi-Fi tra quelle disponibili.
    3. Inserisci la password, quindi fai clic su **Apply**.

    Quando la connessione a Internet va a buon fine, nella sezione Repeater della pagina INTERNET compare un punto verde.

    Per istruzioni dettagliate, fai riferimento a [Collegarsi a Internet tramite una rete Wi-Fi esistente](../../interface_guide/internet_repeater.md).

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_tethering.png){class="glboxshadow"}

    1. Collega il dispositivo mobile, ad esempio uno smartphone o un dongle USB, alla porta USB di Mango 2 tramite un cavo USB.
    2. Sul dispositivo mobile, apri Settings e abilita **USB Tethering** o **Personal Hotspot**. Su iPhone, tocca **Trust This Device** se richiesto.
    3. Nella pagina INTERNET del pannello di amministrazione web, fai clic su **Connect** nella sezione Tethering.

    Quando la connessione a Internet va a buon fine, nella sezione Tethering della pagina INTERNET compare un punto verde.

    Per istruzioni dettagliate, fai riferimento a [Collegarsi a Internet tramite USB tethering](../../interface_guide/internet_tethering.md).

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_cellular.png){class="glboxshadow"}

    Con Mango 2 puoi collegare direttamente un modem USB-C oppure utilizzare un adattatore da USB-C a USB-A per collegare un modem USB-A.

    Inserisci un modem USB cellulare nella porta USB di Mango 2. Questo metodo è utile per condividere la connessione Internet di un modem USB con tutti i dispositivi collegati.

    Quando la connessione a Internet va a buon fine, nella sezione Cellular della pagina INTERNET compare un punto verde.

    Per istruzioni dettagliate, fai riferimento a [Collegarsi a Internet tramite rete cellulare](../../interface_guide/internet_cellular.md).

---

Le sezioni seguenti descrivono ogni menu nella barra di navigazione sinistra del pannello di amministrazione web di Mango 2.

## Internet {#internet}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **INTERNET**.

Questa pagina mostra lo stato della connessione Internet del router, lo stato del Wi-Fi e il numero di dispositivi collegati. Consente inoltre di configurare fino a quattro metodi di accesso a Internet: Ethernet, Repeater, Tethering e Cellular, a seconda del modello di router. Puoi utilizzare Setup Wizard per farti guidare nella configurazione dell’accesso a Internet. Per ulteriori informazioni, consulta [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **DNS**.

Le impostazioni DNS del router controllano la risoluzione dei nomi di dominio in indirizzi IP. Questa pagina consente di utilizzare i server DNS ottenuti automaticamente dai dispositivi a monte o di impostarne di personalizzati. Puoi anche configurare le opzioni DNS e modificare le regole degli host statici. Per ulteriori informazioni, consulta [DNS](../../interface_guide/dns_v4.11.md).

## Wireless {#wireless}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **WIRELESS**.

La pagina Wireless consente di configurare le reti Wi-Fi di Mango 2, incluse Main Network, Guest Network e IoT Network. Ogni rete supporta le bande a 2.4 GHz e 5 GHz, che puoi configurare separatamente. Per ulteriori informazioni, consulta [Wireless](../../interface_guide/wireless.md).

## Client {#clients}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLIENTS**.

La pagina Clients mostra informazioni sui dispositivi collegati. Per ogni client visualizza nome, indirizzi IP e MAC, velocità di download e upload, traffico totale e offre la possibilità di bloccare il client o eseguire altre azioni. Per ulteriori informazioni, consulta [Clients](../../interface_guide/clients.md).

## Servizi cloud {#cloud-services}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account consente di collegare e gestire dispositivi e servizi cloud. Puoi accedere agevolmente sia a GoodCloud sia alla glinet App, gestendo la rete in modo sicuro e pratico ovunque e in qualsiasi momento. Per ulteriori informazioni, consulta [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} consente di accedere e gestire da remoto i router GL.iNet in modo semplice. Per ulteriori informazioni, consulta [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS è una funzione di rete progettata per l’accesso remoto e la gestione dei dispositivi senza interruzioni. Utilizza il protocollo AmneziaWG con offuscamento del traffico per ridurre la probabilità che le connessioni VPN vengano rilevate e intercettate. Con GoodPAS puoi stabilire connessioni sicure tra un Main Node e uno o più Client Nodes. Mango 2 può agire come Client Node e connettersi a un Main Node. Configurando un Main Node sulla rete domestica, i dispositivi connessi a Mango 2 possono accedere da remoto a tale rete e instradarvi il traffico Internet. Per ulteriori informazioni, consulta [GoodPAS](../../interface_guide/goodpas_4.11.md).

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

    Mango 2, come gli altri router GL.iNet, supporta il protocollo OpenVPN e può essere configurato come server OpenVPN. Per ulteriori informazioni, consulta [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® è una VPN semplice, veloce e moderna che utilizza crittografia all'avanguardia. Mira a essere più veloce, semplice, leggera e utile di IPSec, evitandone la complessità.

    Mango 2, come gli altri router GL.iNet, supporta il protocollo WireGuard e può essere configurato come server WireGuard. Per ulteriori informazioni, consulta [WireGuard Server](../../interface_guide/wireguard_server.md).

## Rete {#network}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **NETWORK**.

=== "Multi-WAN"

    Multi-WAN è una funzione di rete che consente di configurare il router con più connessioni Internet, ad esempio cellular, repeater ed ethernet, contemporaneamente. Se la connessione Internet attuale si interrompe, il router passerà automaticamente a un'altra connessione Internet. In questo modo l'accesso a Internet rimane fluido e ininterrotto. Per ulteriori informazioni, consulta [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    La pagina LAN centralizza la configurazione e la gestione di Main Network, Guest Network, IoT Network e delle reti VLAN personalizzate. Puoi creare e gestire più sottoreti per isolare diversi tipi di dispositivi o traffico. Per ulteriori informazioni, consulta [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    La pagina Ethernet Port consente di visualizzare lo stato di connessione di ogni porta, gestire i ruoli delle porte Ethernet (WAN/LAN) e consultare dettagli come indirizzo MAC e velocità negoziata. Puoi anche assegnare le porte fisiche a qualsiasi sottorete che hai creato. Per ulteriori informazioni, consulta [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

<br>

=== "IPv6"

    IPv6, o Internet Protocol version 6, è la versione più recente del protocollo Internet progettata per sostituire IPv4. Offre uno spazio di indirizzamento molto più ampio, permettendo un numero virtualmente illimitato di indirizzi IP univoci, elemento essenziale per il crescente numero di dispositivi collegati a Internet. Per ulteriori informazioni, consulta [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping è una tecnica di ottimizzazione della rete usata negli switch Ethernet per gestire e controllare il traffico multicast. Per ulteriori informazioni, consulta [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    La pagina Network Mode consente di configurare il ruolo operativo del router in base a diverse esigenze di distribuzione della rete. È possibile scegliere varie modalità, dalla copertura Wi-Fi domestica alle reti multi-link aziendali; ciascuna modalità abilita o disabilita funzioni specifiche del router per ottimizzare le prestazioni. Per ulteriori informazioni, consulta [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    Network acceleration può ridurre il carico della CPU e accelerare l'inoltro dei pacchetti di traffico. Per ulteriori informazioni, consulta [Network Acceleration](../../interface_guide/network_acceleration.md).

## Controllo del flusso {#flow-control}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **FLOW CONTROL**. Qui puoi abilitare Parental Control.

Questa funzione consente di impostare gli orari di blocco dell'accesso a Internet per i dispositivi utilizzati abitualmente dai tuoi figli, ad esempio smartphone e tablet, e di bloccare app e siti web inappropriati, per proteggere la qualità del sonno e l'ambiente online dei tuoi figli. Per ulteriori informazioni, consulta [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Sicurezza {#security}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SECURITY**.

=== "Port Forwarding"

    Il port forwarding consente a server remoti e dispositivi su Internet di accedere a dispositivi all'interno di una rete privata. Per ulteriori informazioni, consulta [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Admin Access consente di configurare diverse impostazioni di sicurezza progettate per proteggere la rete e il router da accessi non autorizzati. Per ulteriori informazioni, consulta [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    La pagina NAT Settings consente di abilitare o disabilitare le funzioni Full Cone NAT e SIP ALG. Per ulteriori informazioni, consulta [NAT Settings](../../interface_guide/nat_settings.md).

## Applicazioni {#applications}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in è un componente software che aggiunge funzioni o funzionalità specifiche a un programma informatico esistente, consentendo personalizzazione e ampliamento delle sue capacità. Per ulteriori informazioni, consulta [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) rileva automaticamente e aggiorna in tempo reale l'indirizzo IP associato a un dominio. Collega un nome di dominio all'indirizzo IP pubblico dinamico del router, consentendo l'accesso remoto alla rete senza un indirizzo IP statico. Per ulteriori informazioni, consulta [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Network storage indica una soluzione centralizzata di archiviazione dati che consente a più utenti e dispositivi di accedere e condividere file tramite una rete. Per ulteriori informazioni, consulta [Network Storage](../../interface_guide/network_storage.md).

=== "Tailscale"

    Tailscale è un servizio VPN che consente di accedere ai dispositivi e alle applicazioni ovunque. Per ulteriori informazioni, consulta [Tailscale](../../interface_guide/tailscale.md).

## Sistema {#system}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SYSTEM**.

=== "Overview"

    La pagina Overview fornisce una panoramica completa dello stato attuale del router e delle relative metriche di prestazione. In questa pagina puoi visualizzare:

    * CPU Average Load: monitora il carico medio della CPU del router per valutare le prestazioni e individuare eventuali colli di bottiglia.
    * Memory Usage: controlla quanta memoria del router è in uso, facilitando la gestione delle risorse.
    * LED Control: attiva o disattiva i LED del router, personalizzando gli indicatori visivi del dispositivo.
    * Flash: visualizza l'utilizzo della memoria flash del router, assicurandoti che ci sia spazio sufficiente per firmware e dati di configurazione.
    * Device Info: accedi a informazioni dettagliate sul sistema del router, tra cui uptime, hostname, modello, architettura, versione OpenWrt, versione del kernel, ID dispositivo, MAC del dispositivo e numero di serie.
    * External Storage: controlla lo stato di eventuali dispositivi di archiviazione esterni collegati al router, ad esempio unità USB o schede TF.

    Queste funzioni offrono informazioni e controlli essenziali per gestire e monitorare in modo efficace il funzionamento del router. Per ulteriori informazioni, consulta [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La pagina Admin Password consente di impostare o modificare la password dell'interfaccia di amministrazione del router. La password deve soddisfare i seguenti requisiti:

    * Minimo 10 caratteri e massimo 63 caratteri.
    * Sono consentiti lettere (con distinzione tra maiuscole e minuscole), numeri e i simboli `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ ``.
    * Sono richiesti almeno due tipi tra lettere maiuscole, lettere minuscole, numeri e simboli.

    Per ulteriori informazioni, consulta [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La pagina Upgrade viene usata per aggiornare il firmware del router alla versione più recente, garantendo prestazioni migliori, maggiore sicurezza e nuove funzioni. Questa pagina offre due opzioni di aggiornamento:

    * Firmware Online Upgrade: verifica automaticamente sul server del produttore la disponibilità della versione firmware più recente. Se disponibile online, è possibile installarla.
    * Firmware Local Upgrade: consente di caricare manualmente un file firmware dal computer per aggiornare il router, offrendo controllo sulla versione e sul momento dell'aggiornamento.

    Queste opzioni permettono di mantenere il router aggiornato con gli ultimi miglioramenti e le ultime correzioni. Per ulteriori informazioni, consulta [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    La pagina Scheduled Tasks consente di automatizzare diverse funzioni del router in base a una pianificazione predefinita, migliorando praticità ed efficienza. Le funzioni principali di questa pagina includono:

    * LED Control: attiva o disattiva i LED del router, personalizzando gli indicatori visivi del dispositivo.
    * Schedule Reboot: configura il riavvio automatico del router a intervalli specifici per mantenere prestazioni e stabilità ottimali.
    * Wi-Fi Status Schedule: imposta una pianificazione per controllare la banda Wi-Fi a 5 GHz / 2,4 GHz , gestendo meglio disponibilità della rete e consumo energetico.

    Queste opzioni di pianificazione offrono maggiore controllo sul funzionamento del router, garantendo che soddisfi esigenze e preferenze specifiche. Per ulteriori informazioni, consulta [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Time Zone"

    La pagina Time Zone consente di impostare il fuso orario corretto per il router, assicurando che tutte le attività pianificate, i log e gli eventi di sistema riportino timestamp accurati in base all'ora locale. Questa impostazione è essenziale per mantenere registrazioni precise e per la corretta esecuzione delle configurazioni basate sull'orario. Per ulteriori informazioni, consulta [Time Zone](../../interface_guide/time_zone.md).

=== "Toggle Button Settings"

    La pagina Toggle Button Settings consente di configurare il pulsante fisico del router, permettendo di assegnargli funzioni specifiche per un accesso e un controllo rapidi. Questa funzione offre scorciatoie pratiche per attività e impostazioni comuni, migliorando l'esperienza d'uso e semplificando la gestione del router. Per ulteriori informazioni, consulta [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

---

=== "Reset Firmware"

    La pagina Reset Firmware consente di ripristinare le impostazioni predefinite della versione firmware attualmente installata sul router, cancellando tutte le configurazioni personalizzate. Questo processo riporta il router alle impostazioni di default della versione firmware corrente. Può essere utile per risolvere problemi persistenti o per ricominciare da zero con la configurazione predefinita del firmware attuale. Per ulteriori informazioni, consulta [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La pagina Log offre accesso a vari registri che memorizzano attività ed eventi del router, aiutando nella risoluzione dei problemi e nel monitoraggio delle prestazioni. Questa pagina include:

    * System Log: log dettagliati relativi a eventi e attività a livello di sistema.
    * Kernel Log: log relativi alle operazioni e agli eventi del kernel.
    * Crash Log: registrazioni di arresti anomali ed errori di sistema, utili per diagnosticare problemi critici.
    * Cloud Log: log delle interazioni e delle attività legate ai servizi GoodCloud integrati nel router.
    * Nginx Log: log del server web Nginx, se usato dal router, che riportano traffico web e operazioni del server.

    Inoltre, la pagina include il pulsante Export Log, che consente di esportare tutti i log raccolti per l'analisi da parte del supporto tecnico. Questa funzione è molto utile per diagnosticare problemi complessi e ottenere assistenza professionale. Per ulteriori informazioni, consulta [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    La pagina Advanced Settings offre accesso a opzioni di configurazione avanzata tramite l'interfaccia OpenWrt LuCI, consentendo agli utenti esperti di regolare in modo dettagliato impostazioni e funzioni del router oltre a quelle disponibili nell'interfaccia di base. Include configurazioni di rete dettagliate, impostazioni firewall e altre personalizzazioni avanzate del sistema. Per ulteriori informazioni, consulta [Advanced Settings](../../interface_guide/advanced_settings.md).
