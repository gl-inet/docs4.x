# Porta Ethernet {#ethernet-port}

**Nota**: Questa pagina si applica al firmware v4.10 e alle versioni successive. Se il dispositivo utilizza una versione firmware diversa, usare il selettore seguente per passare alla guida corrispondente.

<div class="gl-link-select" data-label="Versione firmware" data-placeholder="Firmware v4.10 e versioni successive" markdown="1">

- [Firmware v4.9 e precedenti](ethernet_port.md)

</div>

---

Nel menu a sinistra del pannello di amministrazione web, andare su **NETWORK** -> **Ethernet Port**.

Questa pagina mostra tutte le interfacce del router. È possibile visualizzare lo stato della connessione di ogni interfaccia, gestire il ruolo delle porte Ethernet (WAN o LAN) e consultare dettagli quali indirizzo MAC e velocità negoziata. È inoltre possibile assegnare le interfacce fisiche a qualsiasi sottorete creata.

L'esempio seguente utilizza Slate 7 (GL-BE3600). Le porte disponibili possono variare in base al modello.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: quando l'icona della porta è evidenziata in blu, il collegamento fisico è attivo.

- **Link Down**: quando l'icona della porta è grigia, il collegamento fisico non è attivo.

- **Speed**: velocità di trasmissione negoziata della porta Ethernet.

- **MAC**: indirizzo MAC della porta.

- **VLAN Mode**: la modalità operativa delle porte LAN può essere impostata su Standard Mode o Multiple VLANs Mode.

- **Native Network**: sottorete predefinita senza tag assegnata alla porta LAN.

- **Allowed VLANs**: specifica le VLAN con tag autorizzate a transitare attraverso la porta in Multiple VLANs Mode.

- **Settings**: fare clic per accedere alla pagina di configurazione della singola porta.

## WAN {#wan}

Questa sezione mostra il ruolo della porta (WAN o LAN), l'indirizzo MAC e la velocità negoziata.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: modalità operativa corrente della porta WAN fisica. Se necessario, può essere impostata su LAN.

- **MAC Mode**: l'impostazione predefinita è Factory Mode. È possibile passare a Clone Mode o Random Mode.

- **MAC Address**: indirizzo MAC dell'interfaccia WAN.

- **Negotiated Network Port Rate**: velocità di collegamento negoziata dell'interfaccia WAN, visualizzata solo quando viene rilevato un collegamento valido.

## LAN {#lan}

Questa sezione consente di visualizzare la velocità di collegamento negoziata della porta LAN e configurarne la modalità VLAN e le assegnazioni di rete.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: specifica il ruolo operativo della porta LAN fisica. Il valore predefinito è **LAN**.

    Sui modelli supportati, una porta LAN designata può essere configurata come porta WAN secondaria. Per maggiori dettagli, consultare [Dual-Ethernet WAN](#dual-ethernet-wan).

- **Negotiated Network Port Rate**: velocità di collegamento negoziata dell'interfaccia LAN, visualizzata solo quando viene rilevato un collegamento valido.

- **Mode**: è possibile scegliere tra due modalità VLAN (**Standard Mode** e **Multiple VLANs Mode**) in base alle esigenze. Per i dettagli, vedere di seguito.

    ??? "Standard Mode"

        Standard Mode consente a una porta di trasportare traffico senza tag per una sola VLAN e viene generalmente utilizzata per collegare dispositivi terminali, come computer, stampanti e telecamere IP.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: specifica la rete a cui viene assegnato il traffico senza tag ricevuto su questa porta. Il traffico appartenente alla VLAN selezionata viene inviato attraverso questa porta senza tag VLAN. È possibile selezionare una rete per questa porta dall'elenco a discesa, scegliendo una delle reti predefinite (`main (1)`, `guest (9)` o `iot (10)`) oppure una sottorete creata in precedenza.

            Ad esempio, se si seleziona `guest (9)` come Native Network per questa porta LAN e vi si collega un computer, il traffico senza tag ricevuto dal computer verrà assegnato a `VLAN 9`. Il computer entrerà nella rete ospite e seguirà le regole di controllo degli accessi di tale rete.

    ??? "Multiple VLANs Mode"

        Multiple VLANs Mode consente a una porta di trasportare traffico con tag per più VLAN e, facoltativamente, traffico senza tag per una rete nativa. Viene generalmente utilizzata per collegare switch o access point che supportano le VLAN.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: specifica la rete predefinita per il traffico senza tag su questa porta. È possibile selezionare una rete dall'elenco a discesa oppure scegliere **Drop Untagged Packets** per scartare tutto il traffico in ingresso privo di tag VLAN.

        - **Allowed Tagged Networks**: specifica le VLAN che possono transitare attraverso la porta in modalità con tag. È possibile selezionare le reti VLAN dall'elenco; verrà inoltrato solo il traffico corrispondente.

            Ad esempio, impostare Native Network su `main (1)` e selezionare `guest (9)` e `iot (10)` in Allowed Tagged Networks. La porta trasporterà traffico senza tag per la rete principale e traffico con tag per le reti ospite e IoT attraverso un solo cavo Ethernet.

## Dual-Ethernet WAN {#dual-ethernet-wan}

La funzione Dual-Ethernet WAN consente di convertire una porta Ethernet LAN predefinita in una porta WAN secondaria per accedere a Internet tramite due connessioni Ethernet. Offre una connessione di backup affidabile e, dove compatibile, supporta l'aggregazione della larghezza di banda per i carichi che ne fanno un uso intensivo. Consente inoltre di collegarsi contemporaneamente a due reti indipendenti, ad esempio una di lavoro e una personale, aumentando la flessibilità senza hardware aggiuntivo.

??? "Modelli supportati"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **Nota**: GL-E5800 (Mudi 7) è dotato di una porta Ethernet (LAN per impostazione predefinita, commutabile su WAN) e di una **porta USB-C con supporto OTG**. Per aggiungere una seconda porta Ethernet per Dual-Ethernet WAN, collegare alla porta USB‑C un adattatore da USB‑C a Ethernet venduto separatamente.

??? "Modelli non supportati"
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

Per convertire una porta LAN in una porta WAN, procedere come segue. Nell'esempio viene utilizzato Slate 7 (GL-BE3600).

1. Nella pagina **Ethernet Port**, fare clic su **Settings** per la porta LAN da configurare.
   
    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    Impostare quindi il ruolo della porta su **WAN** e fare clic su **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Tornare alla pagina Ethernet Port per verificare che il ruolo della porta sia stato impostato su WAN.
   
    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. La porta selezionata funzionerà ora come porta WAN. È quindi possibile configurare Multi-WAN [qui](multi-wan.md).

## VLAN {#vlan}

### Che cos'è una VLAN? {#what-is-vlan}

VLAN (Virtual Local Area Network, rete locale virtuale) è una tecnologia che divide una rete fisica in più reti logiche. Aiuta a separare il traffico di diversi gruppi di dispositivi e consente di gestirne i permessi di accesso alla rete in modo indipendente.

I dispositivi collegati allo stesso switch possono essere assegnati a VLAN diverse. I dispositivi nella stessa VLAN possono normalmente comunicare direttamente, mentre le VLAN diverse sono isolate a livello 2. La comunicazione tra VLAN richiede l'instradamento a livello 3 e deve essere consentita dalle regole del firewall o di controllo degli accessi applicabili.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### Casi d'uso delle VLAN {#vlan-use-cases}

Le VLAN sono consigliate nei seguenti scenari:

- **Separare la rete dell'ufficio e la rete ospite**: assegnare i dispositivi dell'ufficio e degli ospiti a VLAN diverse. Consentire agli ospiti di accedere a Internet, utilizzando regole di controllo degli accessi per limitarne l'accesso alle risorse interne, come i computer dell'ufficio e i dispositivi NAS.

- **Gestire separatamente i dispositivi IoT**: collocare telecamere, dispositivi domestici intelligenti e altri dispositivi IoT su una rete separata con i propri permessi di accesso.

- **Trasportare più reti su un solo cavo Ethernet**: collegare uno switch o un AP che supporti le VLAN per trasportare la rete dell'ufficio, la rete ospite e altre reti su un unico cavo, riducendo il cablaggio.

### ID VLAN e tag VLAN {#vlan-id-vs-vlan-tag}

I dispositivi di rete utilizzano gli **ID VLAN** per distinguere le VLAN e i **tag VLAN** per trasportare le informazioni VLAN nei frame Ethernet.

- L'**ID VLAN** è un identificatore numerico di una VLAN, compreso tra **1** e **4094**, come `VLAN 8` o `VLAN 20`.

- Il **tag VLAN** è un campo inserito in un frame Ethernet che contiene l'ID VLAN e consente ai dispositivi di rete di determinare a quale VLAN appartiene il traffico.

Il traffico può essere **senza tag** o **con tag**, a seconda che contenga o meno un tag VLAN:

- **Traffico senza tag**: traffico privo di tag VLAN. I dispositivi terminali, come computer e stampanti, in genere inviano traffico senza tag. La porta ricevente lo assegna a una VLAN in base alla propria configurazione. Ad esempio, impostando Native Network di una porta su una rete con ID VLAN 20, il traffico in ingresso senza tag viene assegnato a `VLAN 20`.

- **Traffico con tag**: traffico che contiene un tag VLAN. Viene comunemente utilizzato sui collegamenti tra router, switch o AP per trasportare più VLAN su un solo cavo Ethernet. L'ID VLAN in ogni tag distingue il traffico e i dispositivi collegati devono essere configurati per gestire le VLAN corrispondenti.

---

Hai ancora domande? Visita il nostro [Forum della community](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
