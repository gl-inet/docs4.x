# Connettersi a Internet tramite rete cellulare (v4.7 e precedenti) {#connect-to-the-internet-via-cellular-v47-and-earlier}

Questa pagina si applica al firmware v4.7 e alle versioni precedenti. Se il dispositivo usa una versione firmware diversa, usa il selettore seguente per passare alla guida corrispondente.

<div class="gl-link-select" data-label="Versione firmware" data-placeholder="Firmware v4.7 e precedenti" markdown="1">

- [Firmware v4.10 e successivi](internet_cellular_v4.10.md)
- [Firmware v4.8 - v4.9](internet_cellular.md)

</div>

---

La maggior parte dei router GL.iNet supporta la connettività cellulare. Questa guida copre tre tipi di modelli:

1. **Modelli 4G single-SIM integrati**

    Alcuni modelli includono un modulo 4G integrato con uno slot SIM singolo, come GL-XE300 (Puli). Fai riferimento a [Setup for Single-SIM models](#setup-for-single-sim-models).

2. **Modelli compatibili con modem USB**

    Alcuni modelli dispongono di una porta USB e supportano la connettività cellulare tramite modem USB, come GL-AXT1800 (Slate AX). I passaggi di configurazione sono simili a quelli dei modelli 4G single-SIM integrati. Fai riferimento a [Setup for Single-SIM models](#setup-for-single-sim-models).

3. **Modelli 5G dual-SIM integrati**

    Alcuni modelli includono un modulo 5G integrato con due slot SIM, come GL-X3000 (Spitz AX). Le impostazioni cellulari nel pannello di amministrazione web possono differire leggermente. Fai riferimento a [Setup for Dual-SIM models](#setup-for-dual-sim-models).

**Nota:** alcune SIM richiedono l'attivazione prima del primo utilizzo. Per garantire la compatibilità, attiva la SIM in uno smartphone prima di inserirla nel router.

## Configurazione per modelli single-SIM {#setup-for-single-sim-models}

Questa procedura si applica a due tipi di modelli:

- modelli con modem cellulare integrato e un solo slot SIM, ad esempio GL-XE300 Puli
- modelli senza slot SIM integrato a cui è possibile collegare un modem USB esterno tramite la porta USB, ad esempio GL-AXT1800 Slate AX

Qui usiamo **GL-AXT1800 (Slate AX)** con un modem USB esterno come esempio.

**Prima di iniziare**:

1. Usa l’alimentatore fornito con il router, se incluso. Altrimenti, usane uno con la tensione di ingresso specificata per il router e una corrente nominale almeno pari a quella richiesta. Per i connettori cilindrici CC devono corrispondere anche dimensioni e polarità. In caso contrario, la porta USB potrebbe non fornire energia sufficiente. La connessione del modem USB potrebbe non riuscire o diventare instabile.

2. Ti consigliamo di spegnere prima il router, inserire una SIM già attivata nel modem USB, collegare il modem alla porta USB del router e poi accendere il router. Se colleghi il modem USB dopo l'avvio del router, il pannello di amministrazione web potrebbe non aggiornarsi automaticamente. In tal caso, aggiorna la pagina o riavvia il router.

### Configurazione automatica {#auto-setup}

Accedi al pannello di amministrazione web del router e vai su **INTERNET** -> **Cellular**.

1. Quando accedi per la prima volta, potrebbe non connettersi automaticamente, ma dovrebbe mostrare il nome dell'operatore nell'angolo superiore sinistro e l'IMEI. Fai clic su **Auto Setup**.

    Ignora l'avviso *Incompatible Modem*.

    ![usb modem auto setup](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/usb_modem_auto_setup.png){class="glboxshadow"}

2. Inizierà la connessione.

    **Nota:** alcune SIM possono avere restrizioni d'uso particolari, ad esempio la richiesta di un APN specifico. Se la SIM non riesce a registrarsi, contatta il tuo operatore per verificare eventuali restrizioni speciali.

    ![usb modem connecting](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/usb_modem_connecting.png){class="glboxshadow"}

3. Una volta connesso, la pagina mostrerà i dettagli della rete con un punto verde, a indicare una connessione riuscita.

    ![usb modem connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/usb_modem_connected.png){class="glboxshadow"}

    **Nota:** dopo la configurazione iniziale, se riavvii il router con il modem USB collegato o lo ricolleghi, il modem USB verrà riconosciuto automaticamente e la connessione di rete verrà stabilita senza dover fare di nuovo clic sul pulsante Auto Setup.

Se Auto Setup non riesce, prova [Manual Setup](#manual-setup).

### Configurazione manuale {#manual-setup}

Nella sezione Cellular, fai clic su **Manual Setup** per visualizzare o modificare le impostazioni cellulari della SIM attuale.

**Nota**: alcune SIM possono richiedere un APN specifico. Se la SIM non riesce a registrarsi, contatta il tuo operatore per verificare eventuali restrizioni. Se necessario, configura l'APN corretto sul router.

L'applicazione delle modifiche attiverà una nuova connessione.

![4g modem manual setup](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/cellular_settings.png){class="glboxshadow"}

- **Protocol**: il protocollo di comunicazione cellulare, ad esempio 3G, QMI o QCM. Di solito viene rilevato automaticamente, ma puoi modificarlo in base al modem e ai requisiti del tuo operatore.

- **Port**: la porta seriale usata per comunicare con il modem cellulare. Di solito viene rilevata automaticamente e non richiede regolazioni manuali.

- **APN**: APN, Access Point Name, è un parametro gateway necessario per una connessione di rete cellulare. Consente al router di connettersi a Internet tramite il tuo operatore mobile. Puoi usare l'APN predefinito oppure impostarne uno personalizzato fornito dal tuo operatore.

- **PIN**: se la SIM è protetta da un codice PIN, inseriscilo qui. Questo campo è facoltativo se non è impostato alcun PIN.

- **TTL**: TTL (Time To Live) definisce il tempo massimo per cui i pacchetti possono rimanere nella rete. Per impostazione predefinita, il router riduce di 1 il TTL dei pacchetti in ingresso dai dispositivi client prima di inoltrarli. L'impostazione TTL è valida solo per IPv4.

    **Nota**: se devi sovrascrivere o falsificare il TTL, imposta qui un valore fisso. Per la maggior parte dei modelli, inserisci il TTL effettivo desiderato più 1 per compensare la riduzione automatica.

- **Service**: seleziona il tipo di servizio cellulare per definire le tecnologie di rete che il modem userà.

- **Dial Number**: inserisci il numero di composizione fornito dal tuo operatore. Spesso è preconfigurato e, nella maggior parte delle reti moderne, può essere lasciato vuoto.

- **Authentication**: scegli il metodo di autenticazione richiesto dal tuo operatore, ad esempio NONE, PAP o CHAP. Di solito è impostato su NONE se non sono necessarie credenziali.

### Modem compatibili {#compatible-modems}

Ecco un elenco dei modem supportati che sono stati testati in precedenza.

**SIMPoYo uFi** è un dongle USB plug-and-play compatto con hotspot Wi-Fi, progettato per una connettività rapida e affidabile ovunque. Funziona perfettamente con la maggior parte dei router GL.iNet, così come con laptop, power bank, porte USB per auto e altre fonti di alimentazione USB. Include 10 GB di dati gratuiti per 30 giorni, validi nel Regno Unito e in 34 paesi europei.

| Model | Cellular | Type | Tested by | Comments* |
| --- | --- | --- | --- | --- |
| [SIMPoYo SP-N150C4](https://www.gl-inet.com/campaign/simpoyo-ufi/) | 4G | USB Dongle | GL.iNet |  |
| Quectel RM520N-GL | 5G | Module | GL.iNet |  |
| Quectel EC20-E, EC20-A, EC20-C | 4G | Module | GL.iNet |  |
| Quectel EC25-E, EC25-A, EC25-V, EC25-C | 4G | Module | GL.iNet |  |
| Quectel EC200A series | 4G | Module | akw2312 | Host-less |
| Quectel EP06-E, EP06-A | 4G | Module | anonymous |  |
| Quectel EM060K-GL, EM120K-GL | 4G | Module | anonymous |  |
| Quectel EM120R-GL, EM160R-GL | 4G | Module | anonymous |  |
| Huawei E3276 | 4G | USB Dongle | GL.iNet |  |
| Huawei E3372h-153 | 4G | USB Dongle | GL.iNet | Host-less |
| Huawei E3372h-320 (Ukraine) | 4G | USB Dongle | anonymous | Host-less |
| Huawei E3372h-607 | 4G | USB Dongle | GL.iNet |  |
| Huawei K5161h | 4G | USB Dongle | anonymous |  |
| ZTE MF833U1 | 4G | USB Dongle | anonymous | Host-less |
| ZTE MF79U | 4G | USB Dongle | GL.iNet | Host-less |
| ZTE M823 | 4G | USB Dongle | Arnas Risqianto |  |
| MeiG O4H13 (Qualcomm MDM9207) | 4G | USB Dongle | GL.iNet | Host-less |
| XTRONS 4G LTE USB Dongle | 4G | USB Dongle | GL.iNet | Host-less |

- **QMI**: questo modem supporta la modalità QMI. Seleziona QMI come protocollo e **/dev/cdc-wdm0** come porta seriale per il tuo router cellulare.

- **Host-less**: questo modem supporta la modalità Tethering. Gestisci la connessione tramite l'interfaccia Tethering del router anziché tramite l'interfaccia Cellular.

## Configurazione per modelli dual-SIM {#setup-for-dual-sim-models}

I passaggi seguenti si applicano ai modelli con modem cellulare integrato che supporta due SIM. Il pannello di amministrazione web può differire leggermente rispetto ai modelli single-SIM.

Qui usiamo **GL-X3000 (Spitz AX)** come esempio. Supporta Dual SIM, Single Standby, cioè può contenere due SIM per l'accesso cellulare, ma solo una SIM può essere attiva alla volta. Puoi passare manualmente da una SIM all'altra.

Ti consigliamo di spegnere prima il router, inserire le SIM già attivate negli slot e poi riaccenderlo. Se inserisci la SIM dopo l'avvio del router, il pannello di amministrazione web potrebbe non aggiornarsi automaticamente. In tal caso, aggiorna la pagina o riavvia il router.

### Configurazione automatica {#auto-setup_1}

Accedi al pannello di amministrazione web del router e vai su **INTERNET** -> **Cellular**.

1. Quando non è inserita alcuna SIM, la pagina viene visualizzata come segue.

    ![dual-sim, no sim](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/no_sim.png){class="glboxshadow"}

2. Quando è inserita una SIM, il router inizierà a connettersi automaticamente.

    Se la connessione riesce, la pagina verrà visualizzata come segue.

    ![dual-sim, 5g sim](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/5g_sim.png){class="glboxshadow"}

Se non si connette automaticamente, fai clic su **Auto Setup** e attendi che il router si connetta, oppure prova **Manual Setup**.

### Configurazione manuale {#manual-setup_1}

Nella sezione Cellular, fai clic su **Manual Setup** per accedere a Cellular Settings.

![cellular settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/manual_setup/cellular_settings.png){class="glboxshadow gl-90-desktop"}

Puoi visualizzare o modificare le impostazioni cellulari della SIM attuale. Inoltre, vengono memorizzati alcuni profili preconfigurati e puoi aggiungere manualmente configurazioni in "Saved Settings".

### Impostazioni dello slot SIM {#sim-card-slot-settings}

Nella sezione Cellular, fai clic su **Current SIM Card**.

![dual-sim, current sim card](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/current_sim_card.png){class="glboxshadow"}

Accederai a **SIM Card Slot Settings**.

![dual-sim, sim card slot settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/sim_card_slot_settings.png){class="glboxshadow"}

Se sono inserite due SIM, puoi abilitare **Auto Switch**.

![dual-sim, auto switch](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/auto_switch.png){class="glboxshadow"}

- **Auto Switch**: abilita il passaggio automatico tra SIM 1 e SIM 2. Il metodo di rilevamento della rete per SIM Auto Switch è lo stesso configurato nella pagina Multi-WAN.

- **Preferred SIM Card Slot**: imposta la SIM preferita su SIM 1 oppure SIM 2.

- **Failover Interval**: i valori disponibili vanno da 5 minuti a 24 ore.

    Se la connessione Internet non è ancora disponibile dopo un failover, il dispositivo tornerà allo slot SIM preferito e attenderà questo intervallo prima di riprovare il failover.

    Questa opzione si applica quando sia la SIM preferita sia la SIM di backup non hanno segnale. Il dispositivo passerà tra le SIM finché una di esse non ottiene un segnale valido.

    ![failover interval](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/sim_failover_interval.png){class="glboxshadow"}

- **Checking Preferred Slot Status Scheduled**

    Quando è abilitata, il dispositivo controllerà quotidianamente lo slot SIM preferito all'ora configurata e tenterà di tornare a esso se la SIM preferita riacquista l'accesso a Internet.

    Questo evita che la SIM di backup consumi una quantità eccessiva di dati. Se la SIM preferita continua a non avere segnale, il dispositivo continuerà a usare la SIM di backup.

    ![checking preferred slot status scheduled](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/check_preferred_slot_status.png){class="glboxshadow"}

**Nota**: la funzione Auto Switch non passa immediatamente a un'altra SIM. Prima, il dispositivo ha bisogno di tempo per confermare che la SIM corrente non può accedere a Internet. Inoltre, l'altra SIM non è in modalità standby e richiede tempo per attivarsi.

## Statistiche del traffico {#traffic-statistics}

Nella sezione Cellular, fai clic su **Traffic Statistics**.

![traffic statistics](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/traffic_statistics_option.png){class="glboxshadow gl-90-desktop"}

Entrerai nella pagina Traffic Statistics.

![traffic statistics](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/dual_sim/traffic_statistics.png){class="glboxshadow gl-90-desktop"}

## SMS {#sms}

Fai riferimento a [SMS](../tutorials/sms.md).

## SMS Forwarding {#sms-forwarding}

Fai riferimento a [SMS Forwarding](../tutorials/sms_forwarding.md).

## Gestione modem {#modem-management}

Nella sezione Cellular, fai clic sul pulsante **Tool** nell'angolo superiore destro per accedere alla pagina Modem Management.

![modem management button](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/modem_management_button.png){class="glboxshadow"}

Include due sezioni: **Modem Info** e **AT Command**.

![modem management](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/modem_management.png){class="glboxshadow"}

I comandi AT sono istruzioni standard usate per comunicare con il modem cellulare.

Quando Shortcut è impostato su **Manual command**, digita il comando desiderato nel campo AT Command per controllare lo stato del modem.

Puoi anche fare clic sul menu a discesa Shortcut per selezionare da un elenco di **preset commands**.

![shortcut](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/at_command_1.png){class="glboxshadow"}

Sono disponibili i seguenti comandi preimpostati:

* Request IMEI
* Request QCCID
* Request IMSI
* Check Signal Quality
* Reset modem
* Operator Names
* Request SIM card status

Come esempio, qui è selezionata la scorciatoia "Request IMEI". Fai clic su "Send" e otterrai il risultato mostrato di seguito.

![shortcut example](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/at_command_2.png){class="glboxshadow"}

## Carrier profile {#carrier-profile}

Puoi salvare profili diversi per lo stesso operatore oppure per operatori diversi.

Nella sezione Cellular, fai clic sul pulsante **Profile** nell'angolo superiore destro per gestire i profili.

![manageprofile](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/manage_profile.jpg){class="glboxshadow"}

Aggiungi un nuovo profilo oppure salva il profilo corrente.

![addprofile](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/add_profile.jpg){class="glboxshadow"}

Crea il tuo profilo in base ai requisiti del tuo operatore.

![createprofile](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/create_profile.jpg){class="glboxshadow"}

La prossima volta potrai selezionare un profilo salvato.

![selectprofile](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/select_profile.jpg){class="glboxshadow"}

Scegli i profili necessari.

![chooseprofile](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/carrier_profile/choose_profile.jpg){class="glboxshadow"}

## Lock Tower {#lock-tower}

Questa funzione è disponibile solo su alcuni modelli, ad esempio GL-X3000, GL-XE3000 e GL-X2000 (firmware v4.7 o successivo).

Se vuoi ricevere un segnale di alta qualità e garantire una connessione cellulare stabile, puoi provare il lock tower.

**Nota:** la torre bloccata deve corrispondere alle bande di frequenza supportate dal tuo operatore e dal dispositivo; in caso contrario, la connessione potrebbe non riuscire.

Nella sezione Cellular, fai clic sull'icona **Tower** nell'angolo superiore destro.

![signal_tower_lock](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_1.jpg){class="glboxshadow"}

Verranno mostrate le torri disponibili.

![signal_tower_lock1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_2.jpg){class="glboxshadow"}

Fai clic su una torre per visualizzarne i dettagli e bloccarla.

![signal_tower_lock2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_3.jpg){class="glboxshadow"}

Lo stato della torre, ad esempio Locked o Unlocked, verrà visualizzato nella parte superiore.

![signal_tower_lock3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/signal_tower_lock_4.jpg){class="glboxshadow"}

**Nota**:

1. Il dispositivo potrebbe non riuscire a scansionare tutte le torri quando l'interfaccia Cellular è abilitata.

2. Se la torre bloccata non corrisponde ai parametri di band masking o APN delle impostazioni cellulari, il router non potrà connettersi alla rete cellulare.

3. Dopo aver bloccato una torre cellulare, se sposti il router in un'altra posizione, il router continuerà a tentare di riconnettersi alla torre bloccata dopo il riavvio. Questo potrebbe impedire al router di connettersi automaticamente alla rete cellulare nella nuova posizione. In tal caso, devi sbloccare la torre cellulare corrente oppure bloccarla manualmente su una nuova torre.

## Historical Signal Record {#historical-signal-record}

Nella sezione Cellular, fai clic sull'icona **Signal** nell'angolo superiore destro per controllare la cronologia dell'intensità del segnale.

![historical_signal_record](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/historical_signal_record_1.jpg){class="glboxshadow"}

Questo ti aiuta a determinare la qualità della connessione cellulare. Se il segnale è debole, prova a cambiare torre per ottenerne uno migliore.

Puoi visualizzare la cronologia dell'intensità del segnale cellulare selezionando diversi intervalli di tempo.

![historical_signal_record1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/historical_signal_record_2.jpg){class="glboxshadow"}

## Band Masking {#band-masking}

Nella sezione Cellular, fai clic su **View More** e seleziona **Cells Info** per controllare i dettagli delle celle.

Vedrai le bande attualmente in uso e il relativo stato del segnale.

![cellinfo](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/band_masking/cell_info.jpg){class="glboxshadow"}

Se il segnale è debole, puoi abilitare Band Masking per bloccare alcune bande. In alternativa, se il segnale è buono, puoi consentire al router di usare solo specifiche bande cellulari.

Fai clic su **Manual Setup** per accedere alla pagina Cellular Settings, quindi abilita **Band Masking**.

![bandmasking](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/band_masking/band_masking.jpg){class="glboxshadow"}

Seleziona **Masking Mode**, Block o Open, quindi seleziona LTE Bands, 5G NSA Bands e 5G SA Bands.

## Risoluzione dei problemi {#troubleshooting}

Se non riesci a stabilire una connessione cellulare, fai clic sul messaggio di errore sotto per visualizzare le relative soluzioni.

??? note "No SIM / Your SIM card has not been detected"

    1. Aggiorna la pagina e attendi qualche minuto per controllare se la SIM può essere rilevata.

    2. Assicurati che la SIM sia installata correttamente. Allinea il taglio della SIM con il segno corrispondente sullo slot per confermare il corretto orientamento di inserimento.

    3. Spegni il router, rimuovi e reinserisci la SIM, quindi riaccendi il router.

    4. Prova a usare un'altra SIM, se disponibile.

    Se il problema persiste, scarica i log e inviali a [support@gl-inet.com](mailto:support@gl-inet.com).

??? note "SIM card not registered / The interface is connected, but the Internet can't be accessed"

    1. Aggiorna la pagina e attendi qualche minuto per verificare se l'errore scompare.

    2. Fai clic su **Disconnect**/**Abort**, quindi su **Connect** per tentare una nuova connessione.

    3. Riavvia il router.

    4. Verifica lo stato della SIM e assicurati che sia attivata. Prova la SIM inserendola in uno smartphone per confermare che possa accedere normalmente a Internet con un piano dati mobile attivo oppure contatta il tuo operatore di rete per la verifica.

    5. Alcuni operatori di rete possono richiedere il protocollo 3G per la connessione. Vai su **Manual Setup** -> **Cellular Settings** -> **Protocol**, seleziona **3G**, quindi fai clic su **Apply**.

        ![manual setup, sim protocol](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/cellular_settings.png){class="glboxshadow"}

        Il dispositivo si ricollegherà automaticamente. Attendi qualche minuto per controllare se la connessione è riuscita.

    6. Alcune SIM possono avere restrizioni d'uso particolari, ad esempio la richiesta di un APN specifico. Se la SIM non riesce a registrarsi, contatta il tuo operatore per verificare eventuali restrizioni.

        Se necessario, vai su **Manual Setup** -> **Cellular Settings** -> **APN**, configura l'APN corretto sul router, quindi fai clic su **Apply**.

    7. Fai clic su **View More** e seleziona **Cells Info** per controllare l'intensità del segnale cellulare. Se il segnale è debole, assicurati che l'antenna sia installata correttamente. Sposta il router in una posizione aperta e senza ostacoli per migliorare la ricezione del segnale.

    8. Controlla se **Band Masking** o **Lock Tower** sono abilitati. In tal caso, disabilita la funzione e prova a riconnetterti.

    Se il problema persiste, scarica i log e inviali a [support@gl-inet.com](mailto:support@gl-inet.com).

## Certificazione IoT {#iot-certification}

### Certificazione AT&T {#att-certification}

Fai clic sul link [att device certification](https://iotdevices.att.com/certified-devices.aspx#) e inserisci il nome del dispositivo per trovarlo.

![bandmasking](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/at&t_certification.png){class="glboxshadow"}

![bandmasking](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/at&t_certification_2.png){class="glboxshadow"}

### Certificazione T-Mobile {#t-mobile-certification}

Fai clic sul link [t-mobile device certification](https://www.t-mobile.com/business/solutions/iot/device-certification){target="_blank"} e scegli 5G in **Filter** per trovarlo.

![bandmasking](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/certification/t-mobile_certification.png){class="glboxshadow"}

---

Articoli correlati

- [Pagina Internet](internet.md)
- [Come impostare la priorità di ciascun metodo di accesso a Internet?](multi-wan.md)
- [Come impostare il bilanciamento del carico quando vengono usati contemporaneamente più metodi di accesso a Internet?](multi-wan.md)

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
