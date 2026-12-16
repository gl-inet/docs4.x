# Connettersi a Internet tramite rete cellulare (v4.8-v4.9) {#connect-to-the-internet-via-cellular-v48-v49}

Questa pagina si applica al firmware da v4.8 a v4.9. Se il dispositivo usa una versione firmware diversa, usa il selettore seguente per passare alla guida corrispondente.

<div class="gl-link-select" data-label="Versione firmware" data-placeholder="Firmware v4.8 - v4.9" markdown="1">

- [Firmware v4.10 e successivi](internet_cellular_v4.10.md)
- [Firmware v4.7 e precedenti](internet_cellular_v4.7.md)

</div>

---

La maggior parte dei router GL.iNet supporta la connettività cellulare. Questa guida copre tre tipi di modelli:

1. **Modelli 4G single-SIM integrati**

    Alcuni modelli includono un modulo 4G integrato con uno slot SIM singolo, come GL-E750 (Mudi). Fai riferimento a [Setup for Single-SIM models](#setup-for-single-sim-models).

2. **Modelli 5G dual-SIM integrati**

    Alcuni modelli includono un modulo 5G integrato con slot dual SIM, come GL-X3000 (Spitz AX). Le impostazioni cellulari nel pannello di amministrazione web possono differire leggermente. Fai riferimento a [Setup for Dual-SIM models](#setup-for-dual-sim-models).

3. **Modelli compatibili con modem USB**

    Alcuni modelli non hanno uno slot SIM integrato, ma dispongono di una porta USB e supportano la connettività cellulare tramite modem USB, come GL-MT3000 (Beryl AX). Fai riferimento a [Setup for USB modem](#setup-for-usb-modem).

**Nota:** alcune SIM richiedono l'attivazione prima del primo utilizzo. Per garantire la compatibilità, attiva la SIM in uno smartphone prima di inserirla nel router.

## Configurazione per modelli single-SIM {#setup-for-single-sim-models}

I passaggi seguenti si applicano ai modelli con modem cellulare integrato e uno slot SIM singolo.

Qui usiamo **GL-E750 (Mudi)** come esempio.

Ti consigliamo di spegnere prima il router, inserire una SIM già attivata nello slot e poi accenderlo. Se inserisci la SIM dopo l'avvio del router, il pannello di amministrazione web potrebbe non aggiornarsi automaticamente. In tal caso, aggiorna la pagina o riavvia il router.

### Configurazione automatica {#auto-setup}

Accedi al pannello di amministrazione web del router e vai su **INTERNET** -> **Cellular**.

1. Quando non è inserita alcuna SIM, la pagina mostra il messaggio "Your SIM card has not been detected".

    ![single no sim](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_no_sim.png){class="glboxshadow"}

2. Inserisci una SIM. Il dispositivo inizierà a connettersi come mostrato di seguito.

    ![single sim connecting](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_connecting.png){class="glboxshadow"}

    Se non si connette automaticamente, fai clic sul pulsante **Connect** se disponibile.

    Se la SIM non viene rilevata, prova a riavviare il router per verificare se può essere rilevata.

3. Una volta connessa la rete cellulare, la pagina mostrerà i dettagli di rete con un punto verde, a indicare una connessione riuscita.

    ![single sim connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_connected.png){class="glboxshadow"}

Se la configurazione automatica non riesce, prova [Manual Setup](#manual-setup-single-sim).

### Configurazione manuale {#manual-setup-single-sim}

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**, quindi fai clic su **SIM Card Settings**.

![sim card settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_settings_1.png){class="glboxshadow"}

Puoi visualizzare o modificare le impostazioni cellulari della SIM attuale.

**Nota**: alcune SIM possono richiedere un APN specifico. Se la SIM non riesce a registrarsi, contatta il tuo operatore per verificare eventuali restrizioni. Se necessario, configura l'APN corretto sul router.

L'applicazione delle modifiche attiverà una nuova connessione.

![single sim card settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_settings_2.png){class="glboxshadow"}

- **APN**: APN, Access Point Name, è un parametro gateway necessario per una connessione di rete cellulare. Consente al router di connettersi a Internet tramite il tuo operatore mobile. Puoi usare l'APN predefinito oppure impostarne uno personalizzato fornito dal tuo operatore.

- **Protocol**: il protocollo di comunicazione cellulare, ad esempio 3G, QMI o QCM. Di solito viene rilevato automaticamente e puoi modificarlo in base al modem e ai requisiti del tuo operatore.

- **Port**: la porta seriale usata per comunicare con il modem cellulare. Di solito viene rilevata automaticamente e non richiede regolazioni manuali.

- **TTL**: TTL (Time To Live) definisce il tempo massimo per cui i pacchetti possono rimanere nella rete. Per impostazione predefinita, il router riduce di 1 il TTL dei pacchetti in ingresso dai dispositivi client prima di inoltrarli. L'impostazione TTL è valida solo per IPv4.

    **Nota**: se devi sovrascrivere o falsificare il TTL, imposta qui un valore fisso. Per la maggior parte dei modelli, inserisci il TTL effettivo desiderato più 1 per compensare la riduzione automatica. Mudi 7 (GL-E5800) applica il valore inserito senza modificarlo.

- **HL**: in IPv6, HL, Hop Limit, limita il numero di hop di trasmissione dei pacchetti nella rete e corrisponde al TTL in IPv4.

- **MTU**: il valore MTU predefinito è 1500 byte.

- **Authentication**: scegli il metodo di autenticazione richiesto dal tuo operatore, ad esempio NONE, PAP o CHAP. Di solito è impostato su NONE se non sono necessarie credenziali.

- **Band Masking**: puoi abilitare Band Masking se vuoi che il router blocchi alcune bande oppure usi solo specifiche bande cellulari. Fai clic [qui](#band-masking) per i dettagli.

## Configurazione per modelli dual-SIM {#setup-for-dual-sim-models}

I passaggi seguenti si applicano ai modelli con modem cellulare integrato che supporta due SIM. Le pagine possono differire leggermente rispetto ai modelli single-SIM.

Qui usiamo **GL-X3000 (Spitz AX)** come esempio. Supporta Dual SIM, Single Standby, cioè può contenere due SIM per l'accesso cellulare, ma solo una SIM può essere attiva alla volta. Puoi passare manualmente da una SIM all'altra.

Ti consigliamo di spegnere prima il router, inserire le SIM già attivate negli slot e poi accenderlo. Se inserisci la SIM dopo l'avvio del router, il pannello di amministrazione web potrebbe non aggiornarsi automaticamente. In tal caso, aggiorna la pagina o riavvia il router.

### Configurazione automatica {#auto-setup_1}

Accedi al pannello di amministrazione web del router e vai su **INTERNET** -> **Cellular**.

1. Quando non è inserita alcuna SIM, la pagina mostra il messaggio "Your SIM card has not been detected".

    ![no sim](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/no_sim.png){class="glboxshadow"}

2. Quando è inserita una SIM, la pagina verrà mostrata come segue. Fai clic su **Connect**.

    ![cellular unconnected](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/cellular_unconnected.png){class="glboxshadow"}

    Se la SIM non viene rilevata, prova a riavviare il router per verificare se può essere rilevata.

3. Una volta connessa la rete cellulare, la pagina mostrerà i dettagli di rete con un punto verde, a indicare una connessione riuscita.

    ![cellular connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/cellular_connected.png){class="glboxshadow"}

4. Fai clic su **View More Information** per mostrare più informazioni sulla rete cellulare, inclusi dettagli del modem, dettagli della SIM, dettagli Internet e segnale cellulare.

    ![view more info](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/view_more_info.png){class="glboxshadow"}

    ![cellular info](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/cellular_info.jpg){class="glboxshadow gl-90-desktop"}

Se la configurazione automatica non riesce, prova [Manual Setup](#manual-setup-dual-sim).

### Configurazione manuale {#manual-setup-dual-sim}

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**, quindi fai clic su **SIM Card Settings**.

![sim card settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/sim_card_settings_1.png){class="glboxshadow"}

Puoi visualizzare o modificare le impostazioni cellulari della SIM attuale.

**Nota**: alcune SIM possono richiedere un APN specifico. Se la SIM non riesce a registrarsi, contatta il tuo operatore per verificare eventuali restrizioni. Se necessario, configura l'APN corretto sul router.

L'applicazione delle modifiche attiverà una nuova connessione.

![sim card settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/sim_card_settings_2.png){class="glboxshadow"}

- **APN**: APN, Access Point Name, è un parametro gateway necessario per una connessione di rete cellulare. Consente al router di connettersi a Internet tramite il tuo operatore mobile. Puoi usare l'APN predefinito oppure impostarne uno personalizzato fornito dal tuo operatore.

- **Protocol**: il protocollo di comunicazione cellulare rilevato automaticamente, ad esempio QMI o QCM, in base al modem e all'operatore.

- **Port**: la porta seriale rilevata automaticamente per la comunicazione con il modem cellulare.

- **TTL**: TTL (Time To Live) definisce il tempo massimo per cui i pacchetti possono rimanere nella rete. Per impostazione predefinita, il router riduce di 1 il TTL dei pacchetti in ingresso dai dispositivi client prima di inoltrarli. L'impostazione TTL è valida solo per IPv4.

    **Nota**: se devi sovrascrivere o falsificare il TTL, imposta qui un valore fisso. Per la maggior parte dei modelli, inserisci il TTL effettivo desiderato più 1 per compensare la riduzione automatica. Mudi 7 (GL-E5800) applica il valore inserito senza modificarlo.

- **HL**: in IPv6, HL, Hop Limit, limita il numero di hop di trasmissione dei pacchetti nella rete e corrisponde al TTL in IPv4.

- **MTU**: il valore MTU predefinito è 1500 byte.

- **Authentication**: scegli il metodo di autenticazione richiesto dal tuo operatore, ad esempio NONE, PAP o CHAP. Di solito è impostato su NONE se non sono necessarie credenziali.

- **Band Masking**: puoi abilitare Band Masking se vuoi che il router blocchi alcune bande oppure usi solo specifiche bande cellulari. Fai clic [qui](#band-masking) per i dettagli.

### Impostazioni dello slot SIM {#sim-card-slot-settings}

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**, quindi fai clic su **SIM Card Switch**.

![sim card switch](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/slot_settings_0.png){class="glboxshadow"}

Verranno mostrati il pulsante di commutazione automatica, la SIM attiva, l'ICCID e il Network Operator.

![slot_settings_1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/slot_settings_1.png){class="glboxshadow"}

Se sono inserite due SIM, puoi abilitare **Auto Switch**.

![slot_settings_2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/slot_settings_2.png){class="glboxshadow"}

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

**Nota**: la funzione Auto Switch non passa immediatamente a un'altra SIM. Prima, il dispositivo ha bisogno di tempo per confermare che la SIM attuale non può accedere a Internet. Secondo, l'altra SIM non è in modalità standby e richiede tempo per attivarsi.

## Configurazione per modem USB {#setup-for-usb-modem}

I passaggi seguenti si applicano ai modelli senza slot SIM integrato che possono collegarsi a un modem USB esterno tramite la porta USB.

Qui usiamo **GL-MT3000 (Beryl AX)** con il modem USB esterno **SIMPoYo uFi** come esempio.

**Prima di iniziare**:

1. Usa l’alimentatore fornito con il router, se incluso. Altrimenti, usane uno con la tensione di ingresso specificata per il router e una corrente nominale almeno pari a quella richiesta. Per i connettori cilindrici CC devono corrispondere anche dimensioni e polarità. In caso contrario, la porta USB potrebbe non fornire energia sufficiente. La connessione del modem USB potrebbe non riuscire o diventare instabile.

2. Ti consigliamo di spegnere prima il router, inserire una SIM già attivata nel modem USB, collegare il modem alla porta USB del router e poi accendere il router. Se colleghi il modem USB dopo l'avvio del router, il pannello di amministrazione web potrebbe non aggiornarsi automaticamente. In tal caso, aggiorna la pagina o riavvia il router.

### Configurazione rapida {#quick-setup}

1. Spegni prima il router. Inserisci una SIM nel modem USB, collega il modem alla porta USB del router e poi accendi il router.

2. Accedi al pannello di amministrazione web del router, vai su **INTERNET** -> **Tethering**, quindi fai clic su **Connect**.

    ![usb modem 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_1.png){class="glboxshadow"}

    Se hai bisogno di impostazioni avanzate, ad esempio TTL, HL e MTU, fai clic su **Advanced** per personalizzarle, quindi fai clic su **Connect**.

    ![usb modem 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_2.png){class="glboxshadow"}

    Inizierà la connessione.

    ![usb modem 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_3.png){class="glboxshadow"}

3. Una volta connesso, la pagina mostrerà i dettagli di rete con un punto verde, a indicare una connessione riuscita.

    ![usb modem 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/usb_modem_4.png){class="glboxshadow"}

    **Nota:** dopo la configurazione iniziale, se riavvii il router con il modem USB collegato oppure ricolleghi il modem, esso verrà riconosciuto automaticamente e la connessione di rete verrà stabilita senza dover fare nuovamente clic sul pulsante Connect.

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

- **QMI**: questo modem supporta la modalità QMI. Seleziona QMI come protocollo di comunicazione cellulare e **/dev/cdc-wdm0** come porta seriale nelle impostazioni della SIM.

- **Host-less**: questo modem supporta la modalità Tethering. Gestisci la connessione tramite l'interfaccia Tethering del router anziché tramite l'interfaccia Cellular.

## Statistiche del traffico {#traffic-statistics}

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**, quindi fai clic su **Data Used**.

![traffic statistics](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_0.png){class="glboxshadow"}

Accederai alla pagina Traffic Statistics. Mostra i dati usati dalle SIM e fornisce impostazioni per il limite dati.

![traffic statistics 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_1.png){class="glboxshadow"}

Se Data Used supera Data Cap Amount, modifica manualmente **Data Cap Amount** oppure **Data Used**. In caso contrario, la rete potrebbe essere disconnessa oppure la SIM potrebbe effettuare l'**Auto Switch**, per i modelli dual-SIM.

- **Modificare Data Used**

    Fai clic su **Modify** sul lato destro di SIM 1/2 Data Used.

    ![traffic statistics 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_2.jpg){class="glboxshadow"}

    Poi puoi modificare o reimpostare i dati usati.

    ![traffic statistics 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_3_new.png){class="glboxshadow"}

- **Impostare il limite dati della SIM**

    Se vuoi impostare il limite dati della SIM, abilita prima **Save data when power off**. Questo significa che i dati possono essere salvati anche dopo lo spegnimento del dispositivo.

    ![traffic statistics 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_4.png){class="glboxshadow"}

    Poi abilita le impostazioni di limite per SIM 1 oppure SIM 2.

    ![traffic statistics 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/traffic_statistics_5.jpg){class="glboxshadow"}

Per i modelli dual-SIM, suggeriamo di abilitare contemporaneamente **SIM Card Slot Auto Switch**. Se il limite dati di SIM 1 è impostato e SIM Card Slot Auto Switch è abilitato, SIM 1 passerà automaticamente a SIM 2 quando i dati superano Data Cap Amount e SIM 1 verrà disabilitata.

## Historical Signal Record {#historical-signal-record}

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**, quindi fai clic su **Historical Signal Record**.

![historical signal record](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_0.png){class="glboxshadow"}

Qui puoi controllare la qualità della connessione cellulare. Se il segnale è debole, prova a cambiare torre per ottenerne uno migliore.

![historical signal record 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_1.png){class="glboxshadow"}

![historical signal record 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_2.png){class="glboxshadow"}

Visualizza la cronologia della potenza del segnale selezionando diversi intervalli di tempo nell'angolo superiore destro.

![historical signal record 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/historical_signal_record_3.png){class="glboxshadow"}

## Band Masking {#band-masking}

Band Masking consente di bloccare bande specifiche oppure di usare solo le bande cellulari preferite per migliorare un segnale cellulare debole.

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular** -> **SIM Card Settings**, quindi abilita **Enable Band Masking**.

![single sim band masking](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/single_sim_band_masking.png){class="glboxshadow"}

Seleziona **Masking Mode**, Block o Open, quindi seleziona LTE Bands, 5G NSA Bands e 5G SA Bands.

## SMS {#sms}

Fai riferimento a [SMS](../tutorials/sms.md).

## SMS Forwarding {#sms-forwarding}

Fai riferimento a [SMS Forwarding](../tutorials/sms_forwarding.md).

## Lock Tower {#lock-tower}

!!! note "Modelli supportati"

    - GL-E5800 (Mudi 7)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-X2000 (Spitz Plus)*

    *GL-X2000 (Spitz Plus) supporta questa funzione con firmware v4.7 o successivo.

Se vuoi ricevere un segnale di alta qualità e garantire una connessione cellulare stabile, puoi provare il lock tower.

**Nota:** la torre bloccata deve corrispondere alle bande di frequenza supportate dal tuo operatore e dal dispositivo; in caso contrario, la connessione potrebbe non riuscire.

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**. Fai clic sull'icona con i tre puntini nell'angolo superiore destro, quindi seleziona **Lock Tower**.

![lock tower 0](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_0.png){class="glboxshadow"}

Fai clic su **Scan** per avviare la scansione delle torri del segnale cellulare. L'operazione richiederà alcuni minuti. Non aggiornare la pagina durante la scansione.

![lock tower 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_1.png){class="glboxshadow"}

Verranno mostrate le torri disponibili.

![lock tower 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_2.png){class="glboxshadow"}

Fai clic su una torre per visualizzarne i dettagli e bloccarla.

![lock tower 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_tower_3.png){class="glboxshadow"}

**Nota**:

1. Il dispositivo potrebbe non riuscire a scansionare tutte le torri quando l'interfaccia Cellular è abilitata.

2. Se la torre bloccata non corrisponde ai parametri di band masking o APN nelle impostazioni cellulari, il router non potrà connettersi alla rete cellulare.

3. Dopo aver bloccato una torre cellulare, se sposti il router in un'altra posizione, continuerà comunque a tentare la riconnessione alla torre bloccata dopo il riavvio. Questo potrebbe impedire al router di connettersi automaticamente alla rete cellulare nella nuova posizione. In tal caso, devi sbloccare la torre attuale oppure bloccarla manualmente su una nuova torre.

## Lock Operator {#lock-operator}

!!! note "Modelli supportati"

    - GL-E5800 (Mudi 7)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-X2000 (Spitz Plus)*

    *GL-X2000 (Spitz Plus) supporta questa funzione con firmware v4.8 o successivo.

Bloccando un operatore mobile specifico, il router userà solo la rete di quell'operatore, garantendo una connessione stabile ed evitando costi di roaming indesiderati, soprattutto nelle aree di confine dove il dispositivo potrebbe altrimenti connettersi a reti straniere.

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**. Fai clic sull'icona con i tre puntini nell'angolo superiore destro, quindi seleziona **Lock Operator**.

![lock operator 0](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_operator_0.png){class="glboxshadow"}

Esistono tre modalità di blocco:

- **Auto**: connessione automatica a una rete operatore disponibile.
- **Manual**: blocco manuale su un operatore specifico.
- **Manual-Auto**: passaggio automatico a una rete operatore disponibile se il blocco manuale fallisce.

![lock operator 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/lock_operator_1.png){class="glboxshadow"}

## Modem AT Command {#modem-at-command}

I comandi AT del modem sono istruzioni standard usate per comunicare con il modem cellulare. Con questa funzione puoi inviare comandi e controllare lo stato del modem.

Nel pannello di amministrazione web del router, vai su **INTERNET** -> **Cellular**. Fai clic sull'icona con i tre puntini nell'angolo superiore destro, quindi seleziona **Modem AT Command**.

![AT command 0](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_0.jpg){class="glboxshadow"}

Accederai alla pagina AT Command.

![AT command 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_1.png){class="glboxshadow"}

Quando Shortcut è impostato su **Manual command**, puoi digitare il comando desiderato nel campo AT Command.

Puoi anche fare clic sul menu a discesa Shortcut per selezionare da un elenco di **preset commands**.

![AT command 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_2.png){class="glboxshadow"}

Sono disponibili i seguenti comandi preimpostati:

* Request IMEI
* Request QCCID
* Request IMSI
* Check Signal Quality
* Reset modem
* Operator Names
* Request SIM card status

Come esempio, qui è selezionata la scorciatoia "Request IMEI". Fai clic su "Send" e otterrai il risultato mostrato di seguito.

![AT command 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_3.png){class="glboxshadow"}

Nell'angolo inferiore destro, puoi fare clic su **Export Debug Info** per scaricare un file .json.

![AT command 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/at_command_4.png){class="glboxshadow"}

## Risoluzione dei problemi {#troubleshooting}

Se non riesci a stabilire una connessione cellulare, fai clic sul messaggio di errore sotto per visualizzare le relative soluzioni.

??? note "No SIM / Your SIM card has not been detected"

    ![no sim](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/no_sim.png){class="glboxshadow"}

    Ecco alcuni suggerimenti per la risoluzione dei problemi.

    1. Aggiorna la pagina e attendi qualche minuto per controllare se la SIM può essere rilevata.

    2. Assicurati che la SIM sia installata correttamente. Allinea il taglio della SIM con il segno corrispondente sullo slot per confermare il corretto orientamento di inserimento.

    3. Spegni il router, rimuovi e reinserisci la SIM, quindi riaccendi il router.

    4. Prova a usare un'altra SIM, se disponibile.

    Se il problema persiste, scarica i log e inviali a [support@gl-inet.com](mailto:support@gl-inet.com).

??? note "SIM card not registered / The interface is connected, but the Internet can't be accessed"

    Questo problema ha due tipi di messaggi di errore:

    - "SIM card not registered"

        ![sim not registered](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/sim_not_registered.png){class="glboxshadow"}

    - "The interface is connected, but the Internet can't be accessed"

        ![connected no internet](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/connected_no_internet.png){class="glboxshadow"}

    Ecco alcuni suggerimenti per la risoluzione dei problemi.

    1. Aggiorna la pagina e attendi qualche minuto per verificare se l'errore scompare.

    2. Fai clic su **Disconnect**/**Abort**, quindi su **Connect** per tentare una nuova connessione.

    3. Riavvia il router.

    4. Verifica lo stato della SIM e assicurati che sia attivata. Prova la SIM inserendola in uno smartphone per confermare che possa accedere normalmente a Internet con un piano dati mobile attivo oppure contatta il tuo operatore di rete per la verifica.

    5. Alcuni operatori di rete possono richiedere il protocollo 3G per la connessione. Vai su **SIM Card Settings** -> **Protocol**, seleziona **3G**, quindi fai clic su **Apply**.

        ![sim protocol](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/sim_settings_protocol.png){class="glboxshadow gl-80-desktop"}

        Il dispositivo si ricollegherà automaticamente. Attendi qualche minuto per controllare se la connessione è riuscita.

        ![connecting](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/connecting.png){class="glboxshadow"}

        Se la connessione è riuscita, la pagina verrà mostrata come segue.

        ![connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/connected.png){class="glboxshadow"}

    6. Alcune SIM possono avere restrizioni d'uso particolari, ad esempio la richiesta di un APN specifico. Se la SIM non riesce a registrarsi, contatta il tuo operatore per verificare eventuali restrizioni.

        Se necessario, vai su **SIM Card Settings** -> **APN**, configura l'APN corretto sul router, quindi fai clic su **Apply**.

        ![sim apn](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/sim_settings_apn.png){class="glboxshadow gl-80-desktop"}

    7. Fai clic su **View More Information** per controllare l'intensità del segnale cellulare. Se il segnale è debole, assicurati che l'antenna sia installata correttamente. Sposta il router in una posizione aperta e senza ostacoli per migliorare la ricezione del segnale.

        ![cells signal](https://static.gl-inet.com/docs/router/en/4/interface_guide/internet_cellular/4.8/troubleshoot/cells_info.png){class="glboxshadow gl-80-desktop"}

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
