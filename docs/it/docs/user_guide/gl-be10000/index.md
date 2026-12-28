# Guida utente di Slate 7 Pro (GL-BE10000) {#slate-7-pro-gl-be10000-user-guide}

## Panoramica del prodotto {#product-overview}

Slate 7 Pro (GL-BE10000) è un router da viaggio portatile tri-band Wi-Fi 7. Come versione aggiornata di Slate 7 (GL-BE3600), integra un touchscreen più grande nella parte superiore ed è dotato di 1 GB di RAM DDR4 e 512 MB di memoria flash NAND per prestazioni stabili e compatibilità con i plug-in. Offre velocità VPN elevate, fino a 1.100 Mbps con WireGuard® e 1.000 Mbps con OpenVPN-DCO. Con 2 porte Ethernet da 2,5G (1 WAN + 1 LAN), 1 porta USB-C 3.0 e supporto all'alimentazione PD, garantisce connettività affidabile e praticità durante i viaggi e l'uso in mobilità.

![gl-be10000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/hardware/be10000_interface.png){class="glboxshadow"}

## Contenuto della confezione {#package-contents}

La confezione include:

- 1 x Slate 7 Pro (GL-BE10000)
- 1 x Manuale utente
- 1 x Biglietto di ringraziamento
- 1 x Cavo Ethernet
- 1 x Cavo di alimentazione
- 1 x Alimentatore
- 4 x Adattatori (spine US, EU, UK e AU)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/unboxing.png){class="glboxshadow"}

Di seguito è disponibile il video di unboxing di Slate 7 Pro.

<iframe width="560" height="315" src="https://www.youtube.com/embed/zNxb5gl2tfg" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Touchscreen {#touchscreen}

| Schermata | Descrizione |
| :-------- | :---------- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/power_on.png){width="500"} | Avvio |
| ![set admin password](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_admin.png){width="400"} | Impostare la password amministratore |
| ![set Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_wifi.png){width="400"} | Configurare il Wi-Fi |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/home.png){width="400"} | Schermata Home<br>**Sinistra**: ora di sistema, velocità di rete e scorciatoie per Wi-Fi, Clients, VPN e altre funzioni.<br>**Destra**: quattro modalità di connessione: Ethernet, Repeater, Tethering e Cellular |
| ![internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/internet.png){width="400"} | Stato della rete<br>**Blu**: attiva / connessa a Internet<br>**Giallo**: connessione in corso / errore di rete<br>**Bianco**: connessione inattiva |

## Come configurare Slate 7 Pro {#how-to-set-up-slate-7-pro}

### 1. Accensione {#1-power-on}

Assembla le due parti dell’alimentatore. Collegalo al router e inseriscilo in una presa. Il router si avvierà automaticamente.

### 2. Collegare un dispositivo {#2-connect-device}

Collega un dispositivo (ad esempio computer, laptop o smartphone) al router tramite Wi-Fi o Ethernet.

- Ethernet

    Collega il dispositivo alla porta LAN del router con un cavo Ethernet.

- Wi-Fi

    Sul dispositivo, trova il nome della rete Wi-Fi del router nell’elenco delle reti disponibili e inserisci la password per connetterti. Il nome di rete (SSID) e la password predefiniti sono riportati sull’etichetta del router.

### 3. Accedere al pannello di amministrazione web {#3-log-in-to-web-admin-panel}

Apri un browser web, inserisci `192.168.8.1` nella barra degli indirizzi e accedi. Scegli una lingua e imposta la password amministratore, quindi fai clic su **Apply**.

### 4. Configurazione di Internet {#4-internet-setup}

Configura Slate 7 Pro usando uno dei metodi di connessione a Internet supportati: Ethernet, Repeater, Tethering e Cellular. Se vuoi usare la funzione [Multi-WAN](../../interface_guide/multi-wan.md), configura più di una connessione Internet.
=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_ethernet.jpg){class="glboxshadow"}

    1. Collega la porta WAN di Slate 7 Pro a un dispositivo a monte, ad esempio un modem ISP, uno switch di rete o una presa Ethernet a muro, tramite un cavo Ethernet.
    2. Slate 7 Pro tenterà automaticamente di ottenere i parametri di rete, come indirizzo IP, gateway e server DNS, per stabilire la connessione Ethernet.
    3. Una volta connesso correttamente a Internet, la sezione Ethernet nella schermata principale del touchscreen diventerà blu (attiva). Puoi toccare Ethernet sul touchscreen oppure accedere al pannello di amministrazione web per verificare i dettagli della connessione.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_repeater.jpg){class="glboxshadow"}

    1. Tocca **Repeater** sul touchscreen. Il router inizierà a cercare le reti Wi-Fi disponibili.
    2. Seleziona la rete Wi-Fi che desideri estendere con Slate 7 Pro.
    3. Inserisci la password e tocca **Apply**.
    4. Una volta connesso correttamente a Internet, la sezione Repeater nella schermata principale del touchscreen diventerà blu (attiva). Puoi toccare Repeater sul touchscreen oppure accedere al pannello di amministrazione web per verificare i dettagli della connessione.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_tethering.jpg){class="glboxshadow"}

    1. Collega il dispositivo mobile, ad esempio uno smartphone o un dongle USB, alla porta USB del router tramite un cavo USB.
    2. Sul dispositivo mobile, vai nelle impostazioni e abilita **USB Tethering** o **Personal Hotspot**. Su iPhone, tocca **Trust This Device** se richiesto.
    3. Sul touchscreen di Slate 7 Pro, seleziona **Tethering** e tocca **Connect**. Il router si connetterà quindi al dispositivo.
    4. Una volta connesso correttamente a Internet, la sezione Tethering nella schermata principale del touchscreen diventerà blu (attiva). Puoi toccare Tethering sul touchscreen oppure accedere al pannello di amministrazione web per verificare i dettagli della connessione.

    **Nota**: se la connessione non riesce, assicurati di utilizzare un alimentatore USB PD che supporti 9V/3A o 12V/2.5A, perché un’alimentazione insufficiente può impedire alla porta USB di alimentare correttamente il dispositivo collegato. Ripeti quindi i passaggi precedenti oppure accedi al pannello di amministrazione web per verificare lo stato della connessione Tethering.

=== "Cellular"

    ![cellular connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_cellular.jpg){class="glboxshadow"}

    1. Collega un modem USB cellulare alla porta USB di Slate 7 Pro. Questo metodo è utile per condividere la connessione Internet di un modem USB con tutti i dispositivi collegati.
    2. Una volta connesso correttamente a Internet, la sezione Cellular nella schermata principale del touchscreen diventerà blu (attiva). Puoi toccare Cellular sul touchscreen oppure accedere al pannello di amministrazione web per verificare i dettagli della connessione.

---

Le sezioni seguenti descrivono ogni menu nella barra di navigazione sinistra del pannello di amministrazione web di Slate 7 Pro.

## Internet {#internet}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **INTERNET**.

Questa pagina mostra lo stato della connessione Internet del router, lo stato del Wi-Fi e il numero di dispositivi collegati. Consente inoltre di configurare fino a quattro metodi di accesso a Internet: Ethernet, Repeater, Tethering e Cellular, a seconda del modello di router. Puoi utilizzare Setup Wizard per farti guidare nella configurazione dell’accesso a Internet. Per ulteriori informazioni, consulta [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **WIRELESS**.

La pagina Wireless consente di configurare le impostazioni delle reti Wi-Fi a 6 GHz, 5 GHz e 2,4 GHz, inclusi attivazione del Wi-Fi, potenza TX, nome della rete Wi-Fi (SSID), attivazione del BSSID casuale, modalità di sicurezza Wi-Fi e password, visibilità dell'SSID, modalità Wi-Fi, larghezza di banda e canale.

Inoltre, Slate 7 Pro supporta il Wi-Fi MLO, cioè Multi-Link Operation, che combina simultaneamente più reti wireless per ottenere maggiore larghezza di banda e connessioni più affidabili. Per ulteriori informazioni, consulta [Wireless](../../interface_guide/wireless.md).

## Client {#clients}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLIENTS**.

La pagina Client mostra le informazioni sui dispositivi connessi. Per ogni client vengono visualizzati nome, indirizzi IP e MAC, velocità di download e upload, traffico totale, oltre alla possibilità di bloccare il client o eseguire altre azioni. Per ulteriori informazioni, consulta [Clients](../../interface_guide/clients.md).

## Servizi cloud {#cloud-services}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLOUD SERVICES**.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un modo semplice e immediato per accedere da remoto e gestire i router GL.iNet. Per ulteriori informazioni, consulta [GoodCloud](../../interface_guide/cloud.md).

=== "AstroWarp"

    AstroWarp è una funzione di rete avanzata integrata nei router GL.iNet. Consente l'accesso remoto senza interruzioni alla rete domestica senza registrazione né accesso. Utilizzando il protocollo AmneziaWG con offuscamento del traffico integrato, mantiene la connessione stabile e sicura, risultando ideale per un accesso remoto affidabile ovunque ti trovi. Gli utenti possono configurare una rete AstroWarp direttamente dal pannello di amministrazione del router GL.iNet. Basta associare i router tramite un codice di accesso per collegare in modo sicuro il router da viaggio alla rete domestica in pochi secondi. Per ulteriori informazioni, consulta [AstroWarp](../../interface_guide/astrowarp.md).

## VPN {#vpn}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **VPN**.

Una VPN (rete privata virtuale) crea un tunnel sicuro e crittografato tra il tuo dispositivo e il server VPN. Offre un ulteriore livello di privacy e sicurezza per il client VPN e consente di accedere a una rete remota sul lato del server VPN.

OpenVPN è un protocollo VPN open source che utilizza tecniche di rete privata virtuale per stabilire connessioni sicure site-to-site o punto-punto.

WireGuard® è una VPN semplice, veloce e moderna che utilizza tecniche crittografiche all'avanguardia. Mira a essere più veloce, semplice, snella e utile di IPSec, evitandone la complessità.

Fai clic sulle schede seguenti per conoscere le funzioni VPN dei router GL.iNet.

=== "VPN Dashboard"

    La VPN Dashboard mostra i dettagli della connessione VPN, come le regole di routing, il server connesso, le statistiche del traffico, l'IP virtuale del client e il registro delle connessioni. Consente inoltre di configurare impostazioni avanzate come il Kill Switch VPN, il mascheramento IP e l'MTU. Per maggiori dettagli, consulta [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "OpenVPN Client"

    La pagina OpenVPN Client consente di accedere al servizio VPN integrato NordVPN e scaricare i suoi profili per la connessione VPN. Se hai un abbonamento ad altri servizi VPN, puoi anche caricare manualmente i file di configurazione. Per maggiori dettagli, consulta [OpenVPN Client](../../interface_guide/openvpn_client.md).

=== "OpenVPN Server"

    La pagina OpenVPN Server consente di configurare il router come server OpenVPN. Puoi modificare direttamente nella pagina parametri come l'IP del tunnel, il protocollo di trasmissione, la porta di ascolto e il metodo di autenticazione, prima di esportare il file di configurazione con cui il client si connetterà al server. Per maggiori dettagli, consulta [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Client"

    La pagina WireGuard Client consente di accedere ad alcuni servizi VPN integrati e scaricare i loro profili per la connessione VPN. Se hai un abbonamento ad altri servizi VPN, puoi anche caricare manualmente i file di configurazione. Per maggiori dettagli, consulta [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "WireGuard Server"

    La pagina WireGuard Server consente di configurare il router come server WireGuard. Puoi modificare direttamente nella pagina parametri come Tunnel IP, Listen Port e PrivateKey&PublicKey, prima di esportare il file di configurazione con cui il client si connetterà al server. Per maggiori dettagli, consulta [WireGuard Server](../../interface_guide/wireguard_server.md).

## Rete {#network}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **NETWORK**.

=== "Multi-WAN"

    Multi-WAN è una funzione di rete che consente di configurare il router con più connessioni Internet, ad esempio cellulare, repeater ed ethernet, contemporaneamente. Se la connessione Internet attuale si interrompe, il router passerà automaticamente a un'altra connessione Internet. In questo modo l'accesso a Internet rimane fluido e ininterrotto. Per ulteriori informazioni, consulta [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN, o Local Area Network, è una rete che collega computer e dispositivi all'interno di un'area geografica limitata, ad esempio una casa o un ufficio. Consente trasferimenti dati ad alta velocità e condivisione delle risorse, permettendo ai dispositivi di comunicare tra loro in modo efficiente. Per ulteriori informazioni, consulta [LAN](../../interface_guide/lan.md).

=== "Guest Network"

    Consente di impostare una subnet all'interno degli intervalli di indirizzi privati IPv4 192.168.0.0/16, 172.16.0.0/12 o 10.0.0.0/8, specificare gateway e netmask e configurare impostazioni di sicurezza come l'isolamento AP per la rete ospite. Per ulteriori informazioni, consulta [Guest Network](../../interface_guide/guest_network.md).

<br>

=== "DNS"

    La pagina DNS consente di impostare server DNS personalizzati, abilitare la protezione dagli attacchi DNS rebinding, sovrascrivere le impostazioni DNS di tutti i client e consentire ai DNS personalizzati di sovrascrivere i DNS della VPN. Puoi utilizzare i server DNS ottenuti automaticamente dai dispositivi a monte oppure specificare manualmente server DNS personalizzati. Per ulteriori informazioni, consulta [DNS](../../interface_guide/dns.md).

=== "Ethernet Port"

    La pagina Ethernet Port consente di gestire il ruolo delle porte Ethernet (WAN/LAN), specificare la modalità MAC e l'indirizzo MAC dell'interfaccia WAN e visualizzare la velocità negoziata della porta di rete. Per ulteriori informazioni, consulta [Ethernet Port](../../interface_guide/ethernet_port.md).

=== "IPv6"

    IPv6, o Internet Protocol versione 6, è la versione più recente del protocollo Internet progettata per sostituire IPv4. Offre uno spazio di indirizzamento molto più ampio, consentendo un numero praticamente illimitato di indirizzi IP univoci, indispensabile per il crescente numero di dispositivi connessi a Internet. Per ulteriori informazioni, consulta [IPV6](../../interface_guide/ipv6.md).

<br>

=== "IGMP Snooping"

    IGMP snooping è una tecnica di ottimizzazione di rete usata negli switch Ethernet per gestire e controllare il traffico multicast. Per ulteriori informazioni, consulta [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Network Mode indica i diversi ruoli e le funzioni operative che un router può assumere per soddisfare varie esigenze di implementazione della rete. Le modalità più comuni includono Router Mode, Extender Mode e Access Point Mode. Per ulteriori informazioni, consulta [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway è una funzione flessibile che consente di ampliare le capacità di un router principale esistente senza sostituirlo o riconfigurarlo. Impostando un router GL.iNet come Drop-in Gateway, è possibile aggiungere all'infrastruttura di rete esistente funzioni avanzate quali AdGuard Home, VPN e DNS crittografato. Per ulteriori informazioni, consulta [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "Network Acceleration"

    L'accelerazione di rete può ridurre il carico della CPU e velocizzare l'inoltro dei pacchetti di traffico. Per ulteriori informazioni, consulta [Network Acceleration](../../interface_guide/network_acceleration.md).

## Controllo del traffico {#flow-control}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **FLOW CONTROL**.

=== "DPI Engine"

    DPI (Deep Packet Inspection) è una funzionalità centrale della gestione intelligente della rete. Può superare i limiti dei router tradizionali, che identificano solo indirizzi di origine o destinazione, analizzare in profondità il payload dei pacchetti dati e identificare con precisione applicazioni e siti web visitati dagli utenti tramite il confronto con una libreria di firme, consentendo una classificazione e un controllo raffinati del traffico.

    Integrata con [Netify](https://www.netify.ai/){target="_blank"}, la funzione DPI di GL.iNet adotta un plug-in embedded leggero per una distribuzione efficiente. Grazie al database di firme aggiornato online da Netify, consente una gestione affidabile e rende il controllo della rete più preciso ed efficiente. Per ulteriori informazioni, consulta [DPI Engine](../../interface_guide/dpi_engine.md).

=== "Data Statistics"

    Data Statistics offre una dashboard intelligente di analisi del traffico che categorizza e visualizza l'utilizzo della rete per applicazione, aiutandoti a monitorare il traffico in tempo reale e storico per una migliore consapevolezza e un controllo più efficace della rete. Per ulteriori informazioni, consulta [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter offre una protezione online intelligente basata sulla classificazione DPI, bloccando automaticamente siti web dannosi o malevoli per mantenere la rete pulita e sicura. Per ulteriori informazioni, consulta [Content Filter](../../interface_guide/content_filter.md).

<br>

=== "Parental Control"

    Parental Control è progettato per aiutarti a gestire e controllare i dispositivi dei tuoi figli. Include la limitazione del tempo di utilizzo dello schermo e la restrizione dell'accesso a determinati contenuti. Per ulteriori informazioni, consulta [Parental Control](../../interface_guide/parental_control.md).

=== "QoS"

    QoS (Quality of Service) ottimizza l'allocazione della larghezza di banda dando priorità alle attività critiche, ad esempio videochiamate o gaming, durante la congestione della rete, riducendo la latenza e migliorando le prestazioni complessive. Tieni presente che si applica al traffico dei client locali e al traffico dei tunnel client VPN, ma non al traffico ricevuto quando il router funziona come server VPN. Per ulteriori informazioni, consulta [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) gestisce in modo intelligente il traffico di rete del router per ridurre al minimo latenza e "bufferbloat", garantendo giochi online e chiamate vocali più fluidi. Per ulteriori informazioni, consulta [SQM](../../interface_guide/sqm.md).

## Sicurezza {#security}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SECURITY**.

=== "Port Forwarding"

    Il port forwarding consente a server remoti e dispositivi su Internet di accedere ai dispositivi presenti in una rete privata. Per ulteriori informazioni, consulta [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Admin Access consente di configurare diverse impostazioni di sicurezza per proteggere la rete e il router dagli accessi non autorizzati. La pagina include le opzioni seguenti:

    * Local Access Control: gestisci e limita l'accesso all'interfaccia del router da parte dei dispositivi collegati alla rete locale.
    * Remote Access Control: configura e limita l'accesso all'interfaccia del router da posizioni remote via Internet, migliorando la protezione contro minacce esterne.
    * Open Ports on Router: controlla quali porte sono aperte sul router, limitando potenziali vulnerabilità e accessi non autorizzati.

    Per ulteriori informazioni, consulta [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    La pagina NAT Mode consente di abilitare o disabilitare le funzioni Full Cone NAT e SIP ALG (Application Layer Gateway). Per ulteriori informazioni, consulta [NAT Mode](../../interface_guide/nat_settings.md).

## Applicazioni {#applications}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in è un componente software che aggiunge funzionalità specifiche a un programma informatico esistente, consentendo personalizzazione ed espansione delle sue capacità. Per ulteriori informazioni, consulta [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) rileva e aggiorna automaticamente in tempo reale l'indirizzo IP associato a un dominio. Collega un nome di dominio all'indirizzo IP pubblico dinamico del router, consentendo l'accesso remoto alla rete senza un indirizzo IP statico. Per ulteriori informazioni, consulta [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Network storage si riferisce a una soluzione di archiviazione dati centralizzata che consente a più utenti e dispositivi di accedere ai file e condividerli tramite una rete. Per ulteriori informazioni, consulta [Network Storage](../../interface_guide/network_storage.md).

<br>

=== "AdGuard Home"

    AdGuard Home è una soluzione di blocco di annunci e tracker a livello di rete che agisce come server DNS per filtrare contenuti indesiderati su tutti i dispositivi connessi alla rete domestica. Per ulteriori informazioni, consulta [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale è un servizio VPN che consente di accedere a dispositivi e applicazioni ovunque ti trovi. Per ulteriori informazioni, consulta [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier è una soluzione di rete software-defined che consente di creare reti virtuali sicure su Internet, collegando i dispositivi come se si trovassero sulla stessa rete locale. Per ulteriori informazioni, consulta [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor, abbreviazione di The Onion Router, è una rete orientata alla privacy che consente comunicazioni anonime su Internet. Instrada il traffico Internet attraverso una serie di server volontari, chiamati nodi, per nascondere la posizione e l'utilizzo dell'utente, rendendo difficile tracciare le attività online. Per ulteriori informazioni, consulta [Tor](../../interface_guide/tor.md).

## Sistema {#system}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SYSTEM**.

=== "Overview"

    La pagina Overview fornisce una panoramica completa dello stato attuale del router e delle sue metriche di prestazione. In questa pagina puoi visualizzare:

    * CPU Average Load: monitora il carico medio della CPU del router per valutare le prestazioni e identificare eventuali colli di bottiglia.
    * Memory Usage: controlla quanta memoria del router è in uso, per gestire meglio le risorse.
    * Flash Usage: visualizza l'utilizzo della memoria flash del router, per assicurarti che ci sia spazio sufficiente per firmware e dati di configurazione.
    * Device Info: accedi a informazioni dettagliate sul sistema del router, tra cui uptime, hostname, modello, architettura, versione di OpenWrt, versione del kernel, ID del dispositivo, MAC del dispositivo e S/N del dispositivo.
    * External Storage: controlla lo stato di eventuali dispositivi di archiviazione esterni collegati al router, come unità USB o schede TF.

    Queste funzioni forniscono informazioni e controlli essenziali per gestire e monitorare in modo efficace il funzionamento del router. Per ulteriori informazioni, consulta [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La pagina Admin Password consente di gestire la password dell'interfaccia di amministrazione del router, in modo che solo gli utenti autorizzati possano modificare le impostazioni. Per ulteriori informazioni, consulta [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La pagina Upgrade viene usata per aggiornare il firmware del router all'ultima versione, garantendo prestazioni migliori, maggiore sicurezza e nuove funzioni. Questa pagina offre due opzioni di aggiornamento:

    * Firmware Online Upgrade: verifica automaticamente sul server del produttore la disponibilità della versione firmware più recente. Se disponibile online, è possibile installarla.
    * Firmware Local Upgrade: carica manualmente dal computer un file firmware per aggiornare il router, permettendo di controllare versione e tempistica dell'aggiornamento.

    Per ulteriori informazioni, consulta [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    La pagina Scheduled Tasks consente di automatizzare varie funzioni del router in base a una pianificazione predefinita, migliorando comodità ed efficienza. Le funzioni principali di questa pagina includono:

    * LCD Display Schedule: imposta una pianificazione per accendere o spegnere automaticamente il display LCD del router, riducendo l'inquinamento luminoso in determinate fasce orarie.
    * Schedule Reboot: configura il riavvio automatico del router a intervalli specificati, contribuendo a mantenere prestazioni e stabilità ottimali.
    * Wi-Fi Status Schedule: imposta una pianificazione per controllare le bande Wi-Fi 6GHz / 5GHz / 2.4GHz / MLO, gestendo la disponibilità della rete e riducendo il consumo energetico.

    Queste opzioni di pianificazione ti offrono un maggiore controllo sul funzionamento del router, così da adattarlo alle tue esigenze e preferenze. Per ulteriori informazioni, consulta [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    La pagina Display Management offre una gamma completa di funzioni per gestire il touchscreen e le impostazioni correlate.

    ‒ Wallpaper: personalizza lo sfondo e lo stile di riattivazione del display.
    ‒ Brightness: regola la luminosità del touchscreen. Usa il cursore o inserisci una percentuale specifica per adattarla alle diverse condizioni di luce.
    ‒ Auto Lock: imposta il ritardo prima del blocco automatico dello schermo quando non c'è attività. L'intervallo va da 1 minuto a 30 minuti.
    ‒ Screen Always On: attiva o disattiva questa opzione per decidere se il touchscreen deve rimanere sempre acceso oppure spegnersi dopo un periodo di inattività.
    ‒ Enable Screen Passcode: imposta un codice per il touchscreen per un ulteriore livello di sicurezza.

    Per ulteriori informazioni, consulta [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    La pagina Time Zone consente di impostare il fuso orario corretto per il router, assicurando che tutte le attività pianificate, i log e gli eventi di sistema abbiano timestamp accurati in base all'ora locale. Questa impostazione è fondamentale per mantenere registrazioni precise e per la corretta esecuzione delle configurazioni basate sul tempo. Per ulteriori informazioni, consulta [Time Zone](../../interface_guide/time_zone.md).

<br>

=== "Toggle Button Settings"

    La pagina Toggle Button Settings consente di configurare il pulsante fisico a levetta del router, permettendoti di assegnargli funzioni specifiche per un accesso e un controllo rapidi. Questa funzione offre scorciatoie pratiche per attività e impostazioni comuni, migliorando l'esperienza d'uso e semplificando la gestione del router. Per ulteriori informazioni, consulta [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

=== "Reset Firmware"

    La pagina Reset Firmware consente di ripristinare alle impostazioni predefinite la versione firmware attualmente installata sul router, cancellando tutte le configurazioni personalizzate. Questo processo riporterà il router alle impostazioni predefinite della versione firmware corrente. Può essere utile per risolvere problemi persistenti oppure per ripartire da una configurazione pulita del firmware attuale. Per ulteriori informazioni, consulta [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La pagina Log consente di accedere ai vari registri che tengono traccia delle attività e degli eventi del router, aiutando nella risoluzione dei problemi e nel monitoraggio delle prestazioni. Questa pagina include:

    * System Log: log dettagliati degli eventi e delle attività di sistema.
    * Kernel Log: log relativi alle operazioni e agli eventi del kernel.
    * Crash Log: registrazioni di crash di sistema ed errori, utili per diagnosticare problemi critici.
    * Cloud Log: log delle interazioni e delle attività relative ai servizi GoodCloud integrati nel router.
    * Nginx Log: log del server web Nginx, se utilizzato dal router, con dettagli sul traffico web e sulle operazioni del server.

    Inoltre, la pagina include il pulsante Export Log, che consente di esportare tutti i log raccolti per l'analisi da parte del supporto tecnico. Questa funzione è preziosa per diagnosticare problemi complessi e ottenere assistenza professionale. Per ulteriori informazioni, consulta [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    La pagina Advanced Settings consente di accedere alle opzioni di configurazione avanzata tramite l'interfaccia OpenWrt LuCI, permettendo agli utenti esperti di regolare con precisione impostazioni e funzionalità del router oltre le opzioni dell'interfaccia di base. Ciò include configurazioni di rete dettagliate, impostazioni firewall e altre personalizzazioni avanzate del sistema. Per ulteriori informazioni, consulta [Advanced Settings](../../interface_guide/advanced_settings.md).
