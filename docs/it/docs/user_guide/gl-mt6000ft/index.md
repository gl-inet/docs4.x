# Guida per l'utente Fortify (GL-MT6000) {#fortify-gl-mt6000-user-guide}

## Panoramica del prodotto {#product-overview}

Fortify (GL-MT6000) è un router Wi-Fi 6 in co-branding rilasciato congiuntamente da GL.iNet ed ExpressVPN. Ogni unità viene fornita con un abbonamento ExpressVPN gratuito di un anno. Gli utenti possono riscattare l'abbonamento e connettere i propri account direttamente sul pannello di amministrazione web del router. Quando un tunnel ExpressVPN è connesso, il router crittografa e instrada il traffico attraverso quel tunnel in base alle impostazioni dei criteri VPN.

![fortify gl-mt6000](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000-fortify_interface.png){class="glboxshadow"}

## Contenuto della confezione {#package-contents}

- 1 x Fortify (GL-MT6000)
- 1 x Manuale utente
- 1 x Guida all'attivazione di ExpressVPN
- 1 x Cavo Ethernet
- 1 x Alimentatore
- 1 x Biglietto di ringraziamento
- 1 x Adattatore (in base al Paese di spedizione)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/unboxing.png){class="glboxshadow"}

Guarda il video di unboxing di Fortify qui sotto.

<iframe width="560" height="315" src="https://www.youtube.com/embed/IQEfj7Hff7U" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Come impostare Fortify {#how-to-set-up-fortify}

Guarda questo video di configurazione o segui i passaggi indicati di seguito.

<iframe width="560" height="315" src="https://www.youtube.com/embed/FymI3LCRMTA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Accendere {#1-power-on}

Metti insieme l'alimentatore in due pezzi. Collegalo al router Fortify e collegalo a una presa. Si avvierà automaticamente.

### 2. Connetti il dispositivo {#2-connect-device}

Collega un dispositivo (ad esempio un computer, un portatile o uno smartphone) al router tramite Wi-Fi o Ethernet.

- Ethernet

    Collega il tuo dispositivo alla porta LAN del router utilizzando un cavo Ethernet.

- Wi-Fi

    Sul tuo dispositivo, vai su Impostazioni -> WLAN, individua il nome della rete Wi-Fi del tuo router nell'elenco delle reti disponibili e inserisci la password per accedere alla rete. È possibile trovare il nome di rete e la password predefiniti stampati sull'etichetta del router.

### 3. Accedi al pannello di amministrazione web {#3-log-in-to-web-admin-panel}

Apri un browser web, inserisci `192.168.8.1` nella barra degli indirizzi ed effettua l'accesso. Scegli la lingua nell'angolo in alto a destra, imposta la password dell'amministratore, quindi fai clic su **Next**. La password deve contenere da 10 a 63 caratteri e contenere almeno due dei seguenti elementi: lettere maiuscole, lettere minuscole, numeri e simboli speciali.

![fortify login1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/login1.png){class="glboxshadow"}

Configura la tua connessione Wi-Fi. Tieni presente che se modifichi le informazioni Wi‑Fi, dovrai riconnettere il tuo dispositivo al Wi‑Fi del router utilizzando le credenziali aggiornate.

![fortify login2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/login2.png){class="glboxshadow"}

### 4. Configurazione di Internet {#4-internet-setup}

**Nota:** Le seguenti istruzioni si applicano agli utenti che configurano il router tramite il pannello di amministrazione web GL.iNet. Se preferisci l'[app GL.iNet](https://www.gl-inet.com/pages/app#download-app-glinet){target="_blank"}, scaricala e segui le istruzioni visualizzate sullo schermo.

Configura il tuo Fortify utilizzando uno dei metodi di connessione Internet supportati: Ethernet, Ripetitore, Tethering e Cellulare. Se desideri utilizzare la funzione [Multi-WAN](../../interface_guide/multi-wan.md), configura più di una connessione Internet.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_ethernet.png){class="glboxshadow"}

    Collega un cavo Ethernet tra la porta WAN del router Fortify e un dispositivo upstream come un modem.

    Una volta connesso correttamente a Internet, il LED del router diventa bianco fisso.

    Fare riferimento a [Connessione a Internet tramite cavo Ethernet](../../interface_guide/internet_ethernet.md) per istruzioni dettagliate.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_repeater.png){class="glboxshadow"}

    1. Nel pannello di amministrazione web, vai su INTERNET -> sezione Ripetitore e fai clic su **Connect**.
    2. Seleziona una rete Wi-Fi tra le reti disponibili.
    3. Immettere la password, quindi fare clic su **Apply**.

    Una volta connesso correttamente a Internet, il LED del router diventa bianco fisso.

    Fare riferimento a [Connessione a Internet tramite una rete Wi-Fi esistente](../../interface_guide/internet_repeater.md) per istruzioni dettagliate.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_tethering.png){class="glboxshadow"}

    1. Collega il tuo smartphone alla porta USB del router utilizzando un cavo USB.
    2. Sul tuo smartphone, vai su Impostazioni e attiva Tethering USB. Per iPhone, fidati di questo dispositivo e abilita l'Hotspot personale.
    3. Nel pannello di amministrazione web, vai su INTERNET -> sezione Tethering e fai clic su **Connect**.

    Una volta connesso correttamente a Internet, il LED del router diventa bianco fisso.

    Fare riferimento a [Connessione a Internet tramite tethering USB](../../interface_guide/internet_tethering.md) per istruzioni dettagliate.

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_cellular.png){class="glboxshadow"}

    Collega un modem USB cellulare alla porta USB del router. Ciò è utile per condividere Internet da un modem USB a tutti i dispositivi collegati.

    Una volta connesso correttamente a Internet, il LED del router diventa bianco fisso.

    Fare riferimento a [Connessione a Internet tramite cellulare](../../interface_guide/internet_cellular.md) per istruzioni dettagliate.

---

Le sezioni seguenti descrivono ogni menu nella barra di navigazione sinistra del pannello di amministrazione web di Fortify.

## Internet {#internet}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **INTERNET**.

Questa pagina mostra lo stato della connessione Internet del router, lo stato del Wi-Fi e il numero di dispositivi collegati. Consente inoltre di configurare fino a quattro metodi di accesso a Internet: Ethernet, Repeater, Tethering e Cellular, a seconda del modello di router. Puoi utilizzare Setup Wizard per farti guidare nella configurazione dell’accesso a Internet.

Per configurare Internet, consulta [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **DNS**.

Le impostazioni DNS del router controllano la risoluzione dei nomi di dominio in indirizzi IP. Questa pagina consente di utilizzare i server DNS ottenuti automaticamente dai dispositivi a monte o di impostarne di personalizzati. Puoi anche configurare le opzioni DNS e modificare le regole degli host statici.

Per configurare DNS, consulta [DNS](../../interface_guide/dns_v4.11.md).

## Senza fili {#wireless}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **WIRELESS**.

La pagina Wireless ti consente di configurare le reti Wi-Fi di Fortify, tra cui Rete principale, Rete ospite e Rete IoT. Ciascuna rete supporta entrambe le bande da 2,4 GHz e 5 GHz.

Per impostare la modalità wireless, fare riferimento a [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **MESH**.

Mesh è una funzionalità basata sullo standard Wi-Fi EasyMesh™ che estende la copertura Wi-Fi a tutta la casa e consente il roaming senza interruzioni. Se disponi di più router GL.iNet, configurane uno come router principale e gli altri come nodi Mesh per il roaming Wi-Fi senza interruzioni in tutta la casa.

Per configurare Mesh, consulta [Mesh](../../interface_guide/mesh.md).

## Clienti {#clients}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLIENTS**.

La pagina Client visualizza informazioni sui dispositivi connessi, inclusi nome del dispositivo, tipo di connessione, indirizzi IP e MAC, velocità di download e upload, traffico e offre la possibilità di bloccare client specifici con un clic o eseguire altre azioni.

Per i dettagli fare riferimento a [Clienti](../../interface_guide/clients.md).

## Servizi cloud {#cloud-services}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account consente di collegare e gestire i dispositivi e i servizi cloud. Puoi accedere agevolmente sia a GoodCloud sia alla glinet App, con un’esperienza sicura e migliorata. In questo modo puoi gestire la rete più comodamente, ovunque e in qualsiasi momento.

    Per ulteriori informazioni, consulta [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un modo semplice per accedere da remoto e gestire i router GL.iNet.

    Per configurare GoodCloud, consulta [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS è una funzione di rete avanzata progettata per semplificare l’accesso remoto e la gestione dei dispositivi. La funzione GoodPAS integrata nei router GL.iNet utilizza il protocollo AmneziaWG con offuscamento del traffico integrato per fornire connessioni sicure e stabili.

    GoodPAS stabilisce connessioni sicure tra un Main Node e uno o più Client Nodes. Consente a Fortify di funzionare come Main Node nella rete domestica. I Client Nodes collegati possono accedere da remoto alla rete domestica e instradare il traffico Internet attraverso di essa.

    Per configurare GoodPAS, consulta [GoodPAS](../../interface_guide/goodpas_4.11.md).

## VPN {#vpn}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **VPN**.

Una VPN (virtual private network) stabilisce tunnel di traffico sicuri e crittografati tra il tuo dispositivo locale e il server VPN. Aggiunge un ulteriore livello di privacy e sicurezza al client VPN e consente l'accesso alla rete di server VPN remota.

Fortify si integra con [ExpressVPN](https://www.expressvpn.com/){target="_blank"}, consentendoti di attivare una connessione ExpressVPN in pochi minuti. Ogni dispositivo Fortify viene fornito con un abbonamento ExpressVPN gratuito di un anno. Puoi riscattare l'abbonamento e connettere il tuo account ExpressVPN direttamente sul pannello di amministrazione web del router. Quando un tunnel ExpressVPN è connesso, il router crittografa e instrada il traffico attraverso quel tunnel in base alle impostazioni dei criteri VPN.

Per riscattare l'abbonamento gratuito e configurare il tunnel VPN, fare riferimento alla [Guida all'attivazione di ExpressVPN](../../interface_guide/expressvpn_activation_guide.md).

Per configurare un server OpenVPN, fare riferimento a [Server OpenVPN](../../interface_guide/openvpn_server.md).

Per configurare un server WireGuard, fare riferimento a [WireGuard Server](../../interface_guide/wireguard_server.md).

## Rete {#network}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **NETWORK**.

=== "Multi-WAN"

    Multi-WAN è una funzionalità di rete che consente di configurare il router con più connessioni Internet (ad esempio cellulare, ripetitore ed Ethernet) contemporaneamente. Se la tua attuale connessione Internet non funziona, il router passerà automaticamente a un'altra connessione Internet. Ciò garantisce un accesso a Internet fluido e ininterrotto.

    Per i dettagli fare riferimento a [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    La pagina LAN centralizza la configurazione e la gestione di Main Network, Guest Network, IoT Network e delle reti VLAN personalizzate. Puoi creare e gestire più sottoreti per isolare diversi tipi di dispositivi o traffico.

    Per ulteriori informazioni, consulta [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    La pagina Ethernet Port consente di visualizzare lo stato di connessione di ogni porta, gestire i ruoli delle porte Ethernet (WAN/LAN) e consultare dettagli come indirizzo MAC e velocità negoziata. Puoi anche assegnare le porte fisiche a qualsiasi sottorete che hai creato.

    Per ulteriori informazioni, consulta [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6, o Protocollo Internet versione 6, è la versione più recente del Protocollo Internet progettata per sostituire IPv4. Fornisce uno spazio di indirizzi molto più ampio, consentendo un numero virtualmente illimitato di indirizzi IP univoci, essenziale per accogliere il numero crescente di dispositivi connessi a Internet.

    Per i dettagli fare riferimento a [IPV6](../../interface_guide/ipv6.md).

<br>

=== "IGMP Snooping"

    Lo snooping IGMP è una tecnica di ottimizzazione della rete utilizzata negli switch Ethernet per gestire e controllare il traffico multicast.

    Fare riferimento a [Snooping IGMP](../../interface_guide/igmp_snooping.md) per i dettagli.

=== "Network Mode"

    La modalità di rete si riferisce alle impostazioni di configurazione che determinano il modo in cui un dispositivo si connette a una rete e comunica con altri dispositivi.

    Per impostare la modalità di rete, fare riferimento a [Modalità di rete](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway estende le funzionalità del tuo router principale con funzionalità che potrebbe non avere, tra cui AdGuard Home, DNS crittografato e VPN.

    Per impostare il gateway drop-in, fare riferimento a [Come impostare il gateway drop-in](../../tutorials/how_to_set_up_drop_in_gateway.md).

=== "Network Acceleration"

    L'accelerazione della rete può ridurre il carico della CPU e accelerare l'inoltro dei pacchetti di traffico.

    Per impostare l'accelerazione di rete, fare riferimento a [Accelerazione di rete](../../interface_guide/network_acceleration.md).

## Controllo del flusso {#flow-control}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **FLOW CONTROL**.

=== "Network Quality"

    La dashboard Network Quality monitora la qualità della connessione Internet in tempo reale. Valuta la reattività, la latenza e le prestazioni DNS, rilevando interruzioni della connessione e perdite di pacchetti. Queste metriche aiutano a identificare instabilità della rete e problemi di connettività che i soli test della larghezza di banda potrebbero non rilevare.

    Per ulteriori informazioni, consulta [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Data Statistics offre un dashboard intelligente per le informazioni sul traffico che classifica e visualizza l'utilizzo della rete da parte delle applicazioni, aiutandoti a monitorare il traffico storico e in tempo reale per una migliore consapevolezza e controllo della rete.

    Per i dettagli fare riferimento a [Statistiche dei dati](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Il filtro contenuti fornisce una sicurezza online intelligente basata sulla classificazione basata su DPI, bloccando automaticamente i siti Web dannosi per mantenere la rete pulita e sicura.

    Per i dettagli fare riferimento a [Filtro contenuti](../../interface_guide/content_filter.md).

<br>

=== "QoS"

    QoS (Quality of Service) ottimizza l'allocazione della larghezza di banda dando priorità alle attività critiche (ad esempio videochiamate e giochi) durante la congestione della rete, riducendo la latenza e migliorando le prestazioni complessive della rete. Tieni presente che ciò si applica al traffico del client locale e al traffico del tunnel del client VPN, ma non al traffico ricevuto quando il router funziona come server VPN.

    Per i dettagli fare riferimento a [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) gestisce in modo intelligente il traffico di rete del router per ridurre al minimo la latenza e il "bufferbloat", garantendo giochi e chiamate vocali più fluidi.

    Per i dettagli fare riferimento a [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control consente di gestire le attività online dei tuoi figli tramite orari flessibili e restrizioni dei contenuti. Puoi bloccare app e siti web inappropriati con un clic oppure inserire manualmente i domini in base alle necessità.

    Per i dettagli fare riferimento a [Controllo genitoriale](../../interface_guide/parental_control_v4.9.md).

## Sicurezza {#security}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SECURITY**.

=== "Security Scan"

    Security Scan esegue un controllo di sicurezza del router. Valuta le impostazioni di sicurezza e genera un punteggio di sicurezza, insieme ad avvisi sui rischi e suggerimenti di ottimizzazione. Puoi modificare la configurazione in base ai risultati della scansione per migliorare la sicurezza del router.

    Per ulteriori informazioni, consulta [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    ACL, abbreviazione di Access Control List, consente di creare regole per gestire il traffico di rete in base a protocolli di connessione, indirizzi di dispositivi e porte. Controlla se consentire o bloccare l'accesso alla rete. Se più regole ACL sono in conflitto, il sistema applica quella con priorità più alta.

    Per i dettagli fare riferimento a [ACL](../../interface_guide/acl.md).

=== "Port forwarding"

    Il port forwarding consente ai server e ai dispositivi remoti su Internet di accedere ai dispositivi su una rete privata.

    Fare riferimento a [Port Forwarding](../../interface_guide/port_forwarding.md) per i dettagli.

---

=== "UPnP"

    UPnP (Universal Plug and Play) consente ai dispositivi e alle applicazioni LAN compatibili di richiedere automaticamente mappature delle porte sui router GL.iNet. Queste mappature inoltrano il traffico WAN in entrata a indirizzi IP e porte LAN specifici, consentendo ai client esterni di connettersi ai servizi locali senza configurare manualmente regole di port forwarding.

    Per ulteriori informazioni, consulta [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    L'accesso amministratore consente di configurare varie impostazioni di sicurezza per proteggere la rete e il router da accessi non autorizzati. Questa pagina include le seguenti opzioni:

    * Controllo dell'accesso: gestisci e limita l'accesso all'interfaccia del router dai dispositivi collegati alla rete locale.
    * Controllo dell'accesso remoto: configura e limita l'accesso all'interfaccia del router da postazioni remote su Internet, migliorando la sicurezza contro le minacce esterne.
    * Porte aperte sul router: controlla quali porte sono aperte sul router, limitando potenziali vulnerabilità e accessi non autorizzati.

    Fare riferimento a [Accesso amministratore](../../interface_guide/admin_access.md) per i dettagli.

=== "NAT Mode"

    La pagina Modalità NAT consente di abilitare o disabilitare la funzionalità Full Cone NAT e SIP ALG (Application Layer Gateway).

    Fare riferimento a [Modalità NAT](../../interface_guide/nat_settings.md) per i dettagli.

## Applicazioni {#applications}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in è un componente software che aggiunge caratteristiche o funzionalità specifiche a un programma per computer esistente, consentendo la personalizzazione e il miglioramento delle sue capacità.

    Fare riferimento a [Plug-in](../../interface_guide/plugins.md) per i dettagli.

=== "Dynamic DNS"

    Il DNS dinamico (DDNS) rileva e aggiorna automaticamente l'indirizzo IP associato a un dominio in tempo reale. Collega un nome di dominio all'indirizzo IP pubblico dinamico del router, consentendo l'accesso remoto alla rete senza un indirizzo IP statico.

    Per i dettagli fare riferimento a [DNS dinamico](../../interface_guide/ddns.md).

=== "Network Storage"

    L'archiviazione di rete si riferisce a una soluzione di archiviazione dati centralizzata che consente a più utenti e dispositivi di accedere e condividere file su una rete.

    Fare riferimento a [Archiviazione di rete](../../interface_guide/network_storage.md) per i dettagli.

=== "AdGuard Home"

    AdGuard Home è una soluzione di blocco di annunci e tracker su tutta la rete che funge da server DNS per filtrare i contenuti indesiderati su tutti i dispositivi collegati a una rete domestica.

    Per i dettagli fare riferimento a [AdGuard Home](../../interface_guide/adguardhome.md).

<br>

=== "Bark"

    Il servizio [Bark](https://www.bark.us/){target="_blank"} può aiutare a proteggere il mondo digitale di tuo figlio e fornire una protezione online completa. In genere richiede un abbonamento a pagamento. Tuttavia, come parte della partnership GL.iNet con Bark, offriamo gratuitamente il piano Bark Home su Fortify (GL-MT6000), fornendo monitoraggio avanzato e avvisi senza costi aggiuntivi.

    Fare riferimento a [Bark](../../interface_guide/bark.md) per i dettagli.

=== "Tailscale"

    Tailscale è un servizio VPN che rende i dispositivi e le applicazioni che possiedi accessibili ovunque nel mondo, in modo sicuro e semplice.

    Fortify (GL-MT6000) si integra con Tailscale, consentendoti di unire il router a una rete virtuale Tailscale. Una volta connesso, puoi accedervi da remoto, comprese le sue risorse WAN e LAN.

    Fare riferimento a [Tailscale](../../interface_guide/tailscale.md) per i dettagli.

=== "ZeroTier"

    ZeroTier è una soluzione di rete definita dal software che consente agli utenti di creare reti virtuali sicure su Internet, connettendo i dispositivi come se fossero sulla stessa rete locale.

    Per i dettagli fare riferimento a [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor (derivato da The Onion Router) è un software gratuito e open source per consentire la comunicazione anonima. Aiuta gli utenti a esplorare Internet con privacy.

    Fare riferimento a [Tor](../../interface_guide/tor.md) per i dettagli.

## Sistema {#system}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SYSTEM**.

=== "Overview"

    La pagina Panoramica fornisce un'istantanea completa dello stato attuale del router e dei parametri delle prestazioni. In questa pagina è possibile visualizzare:

    * Carico medio della CPU: monitora il carico medio sulla CPU del router, aiutandoti a valutare le prestazioni e identificare potenziali colli di bottiglia.
    * Utilizzo della memoria: controlla quanta memoria del router è in uso, aiutando nella gestione delle risorse.
    * Controllo LED: attiva o disattiva le luci LED del router, consentendo la personalizzazione degli indicatori visivi del dispositivo.
    * Utilizzo flash: visualizza l'utilizzo della memoria flash del router, assicurando che ci sia spazio sufficiente per firmware e dati di configurazione.
    * Informazioni sul dispositivo: accedi a informazioni dettagliate sul sistema del tuo router, inclusi tempo di attività, nome host, modello, architettura, versione OpenWrt, versione del kernel, ID dispositivo, MAC dispositivo e S/N dispositivo.
    * Archiviazione esterna: controlla lo stato di eventuali dispositivi di archiviazione esterni collegati al router, come unità USB o schede TF.

    Queste funzionalità forniscono informazioni e controlli essenziali, aiutandoti a gestire e monitorare in modo efficace il funzionamento del router.

    Per i dettagli fare riferimento a [Panoramica](../../interface_guide/system_overview.md).

=== "Admin Password"

    La pagina Password amministratore consente di impostare o modificare la password per l'interfaccia amministrativa del router.

    Fare riferimento a [Password amministratore](../../interface_guide/admin_password.md) per i dettagli.

=== "Upgrade"

    La pagina Aggiornamento viene utilizzata per aggiornare il firmware del router alla versione più recente, garantendo prestazioni migliorate, sicurezza e nuove funzionalità. Questa pagina offre due opzioni:

    * Aggiornamento online del firmware: verifica automaticamente sul server del produttore la disponibilità della versione firmware più recente. Se disponibile online, è possibile installarla.
    * Aggiornamento locale del firmware: carica manualmente un file firmware dal tuo computer per aggiornare il router, fornendo il controllo sulla versione e sui tempi di aggiornamento.

    Fare riferimento a [Aggiornamento](../../interface_guide/upgrade.md) per i dettagli.

=== "Scheduled Tasks"

    La pagina Attività pianificate consente di automatizzare varie funzioni del router in base a una pianificazione predefinita, migliorando praticità ed efficienza. Le funzionalità principali di questa pagina includono:

    * Programmazione display LED: imposta una programmazione per accendere o spegnere automaticamente le luci LED del router, riducendo l'inquinamento luminoso in orari specifici.
    * Pianifica riavvio: configura il router in modo che si riavvii automaticamente a intervalli specificati, contribuendo a mantenere prestazioni e stabilità ottimali.
    * Pianificazione stato Wi-Fi 5GHz/2,4GHz: imposta una pianificazione per controllare la banda Wi-Fi 5GHz/2,4GHz, consentendo una migliore gestione della disponibilità della rete e del consumo energetico.

    Queste opzioni di pianificazione ti offrono un maggiore controllo sulle operazioni del router, garantendo che soddisfi le tue esigenze e preferenze specifiche.

    Per i dettagli fare riferimento a [Attività pianificate](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    La pagina Fuso orario ti consente di impostare il fuso orario corretto per il tuo router, assicurando che tutte le attività pianificate, i registri e gli eventi di sistema abbiano un timestamp accurato in base all'ora locale. Questa impostazione è fondamentale per mantenere registrazioni precise e per la corretta esecuzione delle configurazioni basate sul tempo.

    Per i dettagli fare riferimento a [Fuso orario](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    La pagina Ripristina firmware consente di ripristinare la versione corrente del firmware del router alle impostazioni predefinite, cancellando tutte le configurazioni personalizzate. Questo processo ripristinerà il router alle impostazioni predefinite della versione del firmware attualmente installata. Ciò può essere utile per risolvere problemi persistenti o ricominciare da capo con la configurazione predefinita del firmware corrente.

    Fare riferimento a [Ripristina firmware](../../interface_guide/reset_firmware.md) per i dettagli.

=== "Log"

    La pagina Log fornisce l'accesso a vari log che registrano le attività e gli eventi del router, aiutando nella risoluzione dei problemi e nel monitoraggio delle prestazioni. Questa pagina include:

    * Registro di sistema: registri dettagliati di eventi e attività a livello di sistema.
    * Registro del kernel: registri relativi alle operazioni e agli eventi del kernel.
    * Registro arresti anomali: registrazioni di arresti anomali ed errori del sistema, utili per diagnosticare problemi critici.
    * Cloud Log: registri di interazioni e attività relative ai servizi GoodCloud integrati con il router.
    * Registro Nginx: registri dal server Web Nginx, se utilizzato dal router, che descrivono in dettaglio il traffico Web e le operazioni del server.

    Inoltre, la pagina presenta un pulsante Esporta registro, che consente di esportare tutti i registri raccolti per l'analisi del supporto tecnico. Questa funzione è preziosa per diagnosticare problemi complessi e ottenere assistenza professionale.

    Fare riferimento a [Log](../../interface_guide/log.md) per i dettagli.

=== "Advanced Settings"

    La pagina Impostazioni avanzate fornisce l'accesso alle opzioni di configurazione avanzate tramite l'interfaccia OpenWrt LuCI, consentendo agli utenti esperti di ottimizzare le impostazioni e le funzionalità del proprio router oltre le opzioni dell'interfaccia di base. Ciò include configurazioni di rete dettagliate, impostazioni del firewall e altre personalizzazioni avanzate del sistema.

    Per i dettagli fare riferimento a [Impostazioni avanzate](../../interface_guide/advanced_settings.md).
