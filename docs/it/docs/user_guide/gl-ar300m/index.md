# Guida utente di Shadow (serie GL-AR300M) {#shadow-gl-ar300m-series-user-guide}

## Panoramica del prodotto {#product-overview}

Shadow (serie GL-AR300M) e un mini router tascabile, progettato per essere portatile e adatto ai viaggi, con velocità di trasmissione wireless fino a 300 Mbps. Shadow offre funzioni di sicurezza avanzate, tra cui il supporto per OpenVPN, WireGuard® e un server DNS. Non solo consente di convertire una rete pubblica in una rete Wi-Fi privata per navigare in sicurezza, ma permette anche di caricare file di configurazione VPN da oltre 30 provider di servizi VPN e impostare il router come client VPN, aggiungendo un ulteriore livello di privacy e sicurezza tramite la creazione di traffico crittografato tra il dispositivo e il server VPN.

![panoramica ar300m](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/product_info/overview.png){class="glboxshadow"}

## Come configurare Shadow {#how-to-set-up-shadow}

Per configurare Shadow, puoi usare uno dei quattro metodi di connessione Internet supportati: Ethernet, Repeater, Tethering e Cellular. Segui i passaggi riportati di seguito.

### 1. Accendi il router {#1-power-on}

Collega il cavo di alimentazione Micro USB alla porta di alimentazione del router, quindi collega l'altra estremita a un alimentatore da 5V/2A (non incluso) e inseriscilo in una presa di corrente.

### 2. Collega un dispositivo {#2-connect-device}

Collega un dispositivo, ad esempio un computer, un laptop o uno smartphone, al router tramite Wi-Fi o Ethernet.

- Ethernet

    Collega il dispositivo alla porta LAN del router utilizzando un cavo Ethernet.

- Wi-Fi

    Sul dispositivo, vai in Settings -> WLAN, individua il nome della rete Wi-Fi del router nell'elenco delle reti disponibili e inserisci la password. Il nome di rete e la password predefiniti sono stampati sull'etichetta nella parte inferiore del router.

### 3. Accedi al pannello di amministrazione web {#3-log-in-to-web-admin-panel}

Apri un browser web, inserisci `192.168.8.1` nella barra degli indirizzi ed effettua l'accesso. Scegli la lingua e imposta la password di amministrazione, quindi fai clic su **Apply**.

Tieni presente che, se modifichi le informazioni del Wi-Fi, dovrai ricollegare il dispositivo alla rete Wi-Fi del router usando le credenziali aggiornate.

### 4. Configurazione della connessione Internet {#4-internet-setup}

**Note:** Le istruzioni seguenti si applicano agli utenti che configurano il router tramite il pannello di amministrazione web GL.iNet. Se preferisci usare l'app GL.iNet, [scarica l'app](https://www.gl-inet.com/app/){target="_blank"} e segui le istruzioni mostrate sullo schermo.

Configura Shadow usando uno dei metodi di connessione Internet supportati: Ethernet, Repeater, Tethering e Cellular. Se desideri usare la funzione [Multi-WAN](../../interface_guide/multi-wan.md), configura più di una connessione Internet.

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/ethernet.png){class="glboxshadow"}
    
    Collega un cavo Ethernet tra la porta WAN del router e un dispositivo upstream, ad esempio un modem.
    
    Quando la connessione a Internet va a buon fine, nella sezione Ethernet della pagina INTERNET compare un punto verde. Per ulteriori informazioni, consulta [Collegarsi a Internet tramite cavo Ethernet](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/repeater.png){class="glboxshadow"}

    1. Nella pagina INTERNET del pannello di amministrazione web, individua la sezione Repeater e fai clic su **Connect**.
    2. Seleziona una rete Wi-Fi tra quelle disponibili.
    3. Inserisci la password, quindi fai clic su **Apply**.
    
    Quando la connessione a Internet va a buon fine, nella sezione Repeater della pagina INTERNET compare un punto verde. Per ulteriori informazioni, consulta [Collegarsi a Internet tramite una rete Wi-Fi esistente](../../interface_guide/internet_repeater.md).

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/tethering.png){class="glboxshadow"}

    1. Collega il dispositivo mobile, ad esempio uno smartphone o un dongle USB, alla porta USB del router tramite un cavo USB.
    2. Sul dispositivo mobile, vai nelle impostazioni e abilita USB Tethering.
    3. Nella pagina INTERNET del pannello di amministrazione web, fai clic su **Connect** nella sezione Tethering.
    
    Quando la connessione a Internet va a buon fine, nella sezione Tethering della pagina INTERNET compare un punto verde. Per ulteriori informazioni, consulta [Collegarsi a Internet tramite USB tethering](../../interface_guide/internet_tethering.md).

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/usb_modem.png){class="glboxshadow"}

    Questo metodo è utile per condividere la connessione Internet di un modem USB con tutti i dispositivi collegati.

    1. Inserisci un modem USB con supporto cellulare nella porta USB del router.
    2. Nella pagina INTERNET del pannello di amministrazione web, individua la sezione Cellular e fai clic su **Connect**.
    3. Quando la connessione a Internet va a buon fine, nella sezione Cellular della pagina INTERNET compare un punto verde.

    Per ulteriori informazioni, consulta [Collegarsi a Internet tramite un modem USB](../../interface_guide/internet_cellular.md).

---

Le sezioni seguenti descrivono ogni menu nella barra di navigazione sinistra del pannello di amministrazione web di Shadow.

## Internet {#internet}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **INTERNET**.

Questa pagina mostra lo stato della connessione Internet del router, lo stato del Wi-Fi e il numero di dispositivi collegati. Consente inoltre di configurare fino a quattro metodi di accesso a Internet: Ethernet, Repeater, Tethering e Cellular, a seconda del modello di router. Per ulteriori informazioni, consulta [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **WIRELESS**.

La pagina Wireless consente di configurare le impostazioni delle reti Wi-Fi a 2.4 GHz, tra cui l’attivazione del Wi-Fi, la potenza di trasmissione, il nome Wi-Fi (SSID), la modalità di sicurezza e la password Wi-Fi, la visibilità dell’SSID, la modalità Wi-Fi, la larghezza di banda e il canale. Per ulteriori informazioni, consulta [Wireless](../../interface_guide/wireless_v4.8.md).

## Client {#clients}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **CLIENTS**.

La pagina Clients mostra informazioni sui dispositivi collegati. Per ogni client visualizza nome, indirizzi IP e MAC, velocità di download e upload, traffico totale e offre la possibilità di bloccare il client o eseguire altre azioni. Per ulteriori informazioni, consulta [Clients](../../interface_guide/clients.md).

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

## Applicazioni {#applications}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **APPLICATIONS**.

=== "Plug-ins"

    I plug-in sono funzionalità aggiuntive che ampliano le capacità del router. Per ulteriori informazioni, consulta [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) rileva automaticamente e aggiorna in tempo reale l'indirizzo IP associato a un dominio. Collega un nome di dominio all'indirizzo IP pubblico dinamico del router, consentendo l'accesso remoto alla rete senza un indirizzo IP statico. Per ulteriori informazioni, consulta [Dynamic DNS](../../interface_guide/ddns.md).

=== "GoodCloud"

    Il servizio di gestione cloud GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un modo semplice e immediato per accedere da remoto e gestire i router GL.iNet. Per ulteriori informazioni, consulta [GoodCloud](../../interface_guide/cloud.md).

## Rete {#network}

=== "Firewall"

    La pagina Firewall offre miglioramenti essenziali alla sicurezza della rete. Include funzioni come Port Forwarding, Open Ports e DMZ. Questi strumenti consentono di gestire e personalizzare il flusso del traffico di rete e di aumentarne la sicurezza.

    * Port Forwarding: reindirizza traffico specifico da Internet verso dispositivi designati all'interno della rete, consentendo l'accesso a servizi come server di gioco o server web.
    * Open Ports: consente di monitorare e controllare quali porte del router sono aperte, aiutando a prevenire accessi non autorizzati e potenziali minacce alla sicurezza.
    * DMZ (Demilitarized Zone): espone un dispositivo a Internet inoltrandogli tutto il traffico in entrata.

    Per ulteriori informazioni, consulta [Firewall](../../interface_guide/firewall.md).

=== "Multi-WAN"

    Multi-WAN è una funzione di rete che consente di configurare il router con più connessioni Internet, ad esempio cellular, repeater ed ethernet, contemporaneamente. Se la connessione Internet attuale si interrompe, il router passerà automaticamente a un'altra connessione Internet. In questo modo l'accesso a Internet rimane fluido e ininterrotto. Per ulteriori informazioni, consulta [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    La pagina LAN consente di gestire e configurare le impostazioni della rete locale del router. Le funzioni principali disponibili in questa pagina includono:

    * Indirizzo IP del router: modifica l'indirizzo IP del router per adattarlo meglio alla configurazione della rete.
    * Netmask: imposta la subnet mask della rete, che determina dimensioni e intervallo degli indirizzi IP.
    * DHCP: abilita o configura il protocollo Dynamic Host Configuration Protocol, che assegna automaticamente gli indirizzi IP ai dispositivi della rete.
    * Address Reservation: riserva indirizzi IP specifici per determinati dispositivi, garantendo che ricevano sempre lo stesso indirizzo IP dal server DHCP.

    Per ulteriori informazioni, consulta [LAN](../../interface_guide/lan.md).

<br>

=== "DNS"

    La pagina DNS offre opzioni per personalizzare le impostazioni del Domain Name System del router, migliorando sia la sicurezza sia le prestazioni. Le funzioni principali disponibili in questa pagina includono:

    * Encrypted DNS: configura DNS crittografato per proteggere i dati di navigazione da monitoraggio o manomissioni, garantendo privacy e sicurezza.
    * Manual DNS: imposta manualmente i server DNS desiderati, ottenendo un controllo personalizzato sulle query DNS e, potenzialmente, tempi di risoluzione più rapidi.
    * DNS Proxy: abilita il proxy DNS per instradare le richieste DNS dei dispositivi tramite un server DNS specificato, fornendo un ulteriore livello di controllo sul traffico DNS.

    Queste impostazioni consentono di ottimizzare le prestazioni e la sicurezza DNS della rete in base alle proprie esigenze. Per ulteriori informazioni, consulta [DNS](../../interface_guide/dns.md).

=== "Network Mode"

    La pagina Network Mode consente di configurare il router per operare in diverse modalità, offrendo flessibilità per soddisfare varie esigenze di rete. Le modalità disponibili includono:

    * Router: funziona come router standard, gestendo il traffico tra la rete locale e Internet e fornendo funzionalità come NAT, firewall e DHCP.
    * Access Point: funziona come punto di accesso, estendendo la rete cablata esistente tramite connettività wireless senza instradare il traffico.
    * Extender: funziona come range extender, ampliando il segnale della rete wireless esistente per coprire un'area più ampia ed eliminare le zone d'ombra.
    * WDS (Wireless Distribution System): simile alla modalità Extender; scegli WDS se il router principale supporta la modalità WDS.

    Per ulteriori informazioni, consulta [Network Mode](../../interface_guide/network_mode.md).

=== "IPv6"

    La pagina IPv6 consente di configurare le impostazioni IPv6 della rete, offrendo supporto per il più recente protocollo Internet. In questa pagina puoi abilitare IPv6 e scegliere tra quattro modalità diverse in base alle esigenze della rete:

    * Native: ottiene un indirizzo IPv6 direttamente dal provider Internet, consentendo una connettività IPv6 nativa semplice ed efficiente.
    * Passthrough: permette al traffico IPv6 di attraversare il router fino ai dispositivi della rete, facendo di fatto da ponte senza che il router gestisca direttamente l'instradamento IPv6.
    * NAT6: utilizza il Network Address Translation per IPv6 (NAT6) per tradurre tra indirizzi IPv6 interni ed esterni, in modo simile a quanto avviene con NAT per IPv4.
    * Static IPv6: consente di configurare manualmente un indirizzo IPv6 statico per il router, offrendo un indirizzo fisso per una connettività costante e una gestione più semplice dei servizi di rete.

    Queste modalità offrono opzioni di configurazione IPv6 flessibili per adattarsi a diversi ambienti di rete. Per ulteriori informazioni, consulta [IPv6](../../interface_guide/ipv6.md).

<br>

=== "MAC Address"

    La pagina MAC Address consente di visualizzare e gestire gli indirizzi Media Access Control (MAC) associati al router. Le funzioni principali disponibili in questa pagina includono:

    * Factory Default: mostra gli indirizzi MAC predefiniti del router per le modalità Ethernet e Repeater, fornendo un riferimento per le impostazioni hardware originali.
    * Clone: clona l'indirizzo MAC di uno specifico dispositivo client. Questa funzione è particolarmente utile negli scenari in cui l'accesso alla rete è limitato a determinati dispositivi.
    * Manual: consente di specificare manualmente un indirizzo MAC personalizzato per il router. Inoltre, puoi usare il pulsante Random per generare un indirizzo MAC casuale, offrendo maggiore flessibilità e privacy.

    Queste funzioni consentono di gestire in modo efficace gli indirizzi MAC del router, garantendo compatibilità e flessibilità in diversi ambienti di rete. Per ulteriori informazioni, consulta [MAC Address](../../interface_guide/mac_address.md).

=== "Drop-in Gateway"

    Drop-in Gateway estende le funzionalità del router principale con caratteristiche che potrebbe non avere, tra cui AdGuard Home, DNS crittografato e VPN. Per ulteriori informazioni, consulta [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "IGMP Snooping"

    La pagina IGMP Snooping consente di configurare impostazioni che ottimizzano la gestione del traffico multicast nella rete. IGMP Snooping ascolta ed estrae informazioni dai pacchetti del protocollo IGMP, creando e mantenendo tabelle di inoltro multicast di livello 2. In questo modo, i dati dei gruppi multicast vengono inoltrati solo agli host che hanno aderito al gruppo multicast, evitando che traffico multicast indesiderato raggiunga altri host.

    Queste impostazioni contribuiscono a ottimizzare prestazioni ed efficienza della rete, in particolare in ambienti con molto traffico multicast, ad esempio streaming video o giochi online. Per ulteriori informazioni, consulta [IGMP Snooping](../../interface_guide/igmp_snooping.md).

## Sistema {#system}

Nel menu laterale sinistro del pannello di amministrazione web, vai su **SYSTEM**.

=== "Overview"

    La pagina Overview fornisce una panoramica completa dello stato attuale del router e delle relative metriche di prestazione. In questa pagina puoi visualizzare:

    * CPU Average Load: monitora il carico medio della CPU del router per valutare le prestazioni e individuare eventuali colli di bottiglia.
    * Memory Usage: controlla quanta memoria del router è in uso, facilitando la gestione delle risorse.
    * Flash Usage: visualizza l'utilizzo della memoria flash del router, assicurandoti che ci sia spazio sufficiente per firmware e dati di configurazione.
    * LED Control: attiva o disattiva i LED del router, personalizzando gli indicatori visivi del dispositivo.
    * System Info: accedi a informazioni dettagliate sul sistema del router, tra cui versione del firmware, uptime e stato della rete.
    
    Queste funzioni offrono informazioni e controlli essenziali per gestire e monitorare in modo efficace il funzionamento del router. Per ulteriori informazioni, consulta [Overview](../../interface_guide/system_overview.md).

=== "Upgrade"

    La pagina Upgrade viene usata per aggiornare il firmware del router alla versione più recente, garantendo prestazioni migliori, maggiore sicurezza e nuove funzioni. Questa pagina offre due opzioni di aggiornamento:

    * Online Upgrade: verifica automaticamente sul server del produttore la disponibilità della versione firmware più recente. Se disponibile online, è possibile installarla.
    * Local Upgrade: consente di caricare manualmente un file firmware dal computer per aggiornare il router, offrendo controllo sulla versione e sul momento dell'aggiornamento.

    Queste opzioni permettono di mantenere il router aggiornato con gli ultimi miglioramenti e le ultime correzioni. Per ulteriori informazioni, consulta [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    La pagina Scheduled Tasks consente di automatizzare diverse funzioni del router in base a una pianificazione predefinita, migliorando praticità ed efficienza. Le funzioni principali di questa pagina includono:

    * LED Display Schedule: imposta una pianificazione per accendere o spegnere automaticamente i LED del router, riducendo l'inquinamento luminoso in determinati orari.
    * Schedule Reboot: configura il riavvio automatico del router a intervalli specifici per mantenere prestazioni e stabilità ottimali.
    * 2.4GHz Wi-Fi Status Schedule: imposta una pianificazione per controllare la banda Wi-Fi a 2,4 GHz, gestendo meglio disponibilità della rete e consumo energetico.
    
    Queste opzioni di pianificazione offrono maggiore controllo sul funzionamento del router, garantendo che soddisfi esigenze e preferenze specifiche. Per ulteriori informazioni, consulta [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Admin Password"

    La pagina Admin Password consente di impostare o modificare la password dell'interfaccia di amministrazione del router, assicurando che solo gli utenti autorizzati possano accedere e modificare le impostazioni del router. Questa password e fondamentale per mantenere la sicurezza e l'integrita della rete, proteggendola da accessi non autorizzati e modifiche di configurazione. Per ulteriori informazioni, consulta [Admin Password](../../interface_guide/admin_password.md).

=== "Time Zone"

    La pagina Time Zone consente di impostare il fuso orario corretto per il router, assicurando che tutte le attività pianificate, i log e gli eventi di sistema riportino timestamp accurati in base all'ora locale. Questa impostazione è essenziale per mantenere registrazioni precise e per la corretta esecuzione delle configurazioni basate sull'orario. Per ulteriori informazioni, consulta [Time Zone](../../interface_guide/time_zone.md).

=== "Toggle Button Settings"

    La pagina Toggle Button Settings consente di configurare il pulsante fisico del router, permettendo di assegnargli funzioni specifiche per un accesso e un controllo rapidi. Questa funzione offre scorciatoie pratiche per attività e impostazioni comuni, migliorando l'esperienza d'uso e semplificando la gestione del router. Per ulteriori informazioni, consulta [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

<br>

=== "Log"

    La pagina Log offre accesso a vari registri che memorizzano attività ed eventi del router, aiutando nella risoluzione dei problemi e nel monitoraggio delle prestazioni. Questa pagina include:

    * System Log: log dettagliati relativi a eventi e attività a livello di sistema.
    * Kernel Log: log relativi alle operazioni e agli eventi del kernel.
    * Crash Log: registrazioni di arresti anomali ed errori di sistema, utili per diagnosticare problemi critici.
    * Cloud Log: log delle interazioni e delle attività legate ai servizi GoodCloud integrati nel router.
    * Nginx Log: log del server web Nginx, se usato dal router, che riportano traffico web e operazioni del server.
    
    Inoltre, la pagina include il pulsante Export Log, che consente di esportare tutti i log raccolti per l'analisi da parte del supporto tecnico. Questa funzione è molto utile per diagnosticare problemi complessi e ottenere assistenza professionale. Per ulteriori informazioni, consulta [Log](../../interface_guide/log.md).

=== "Reset Firmware"

    La pagina Reset Firmware consente di ripristinare le impostazioni predefinite della versione firmware attualmente installata sul router, cancellando tutte le configurazioni personalizzate. Questo processo riporta il router alle impostazioni di default della versione firmware corrente. Può essere utile per risolvere problemi persistenti o per ricominciare da zero con la configurazione predefinita del firmware attuale. Per ulteriori informazioni, consulta [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Advanced Settings"

    La pagina Advanced Settings offre accesso a opzioni di configurazione avanzata tramite l'interfaccia OpenWrt LuCI, consentendo agli utenti esperti di regolare in modo dettagliato impostazioni e funzioni del router oltre a quelle disponibili nell'interfaccia di base. Include configurazioni di rete dettagliate, impostazioni firewall e altre personalizzazioni avanzate del sistema. Per ulteriori informazioni, consulta [Advanced Settings](../../interface_guide/advanced_settings.md).
