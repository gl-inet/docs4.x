# Multi-WAN {#multi-wan}

<iframe width="560" height="315" src="https://www.youtube.com/embed/D1s1WScLP4s" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

Sul lato sinistro del pannello di amministrazione web, vai su **NETWORK** -> **Multi-WAN**.

Puoi configurare il router con più metodi di accesso a Internet, in modo che quando un tipo di accesso a Internet non è disponibile possa passare automaticamente a un altro in breve tempo. Oppure puoi usare più metodi di accesso a Internet contemporaneamente, assegnando le connessioni di rete ai diversi metodi secondo un determinato rapporto.

I router GL.iNet possono connettersi a Internet in diversi modi, come [Ethernet](internet_ethernet.md), [Repeater](internet_repeater.md), [Tethering](internet_tethering.md), [Cellular](internet_cellular.md).

!!! Note

    1. I modelli privi di funzionalità Wi-Fi, ad esempio GL-MT2500/GL-MT2500A, supportano solo l'accesso di rete tramite Ethernet, Tethering e Cellular.

    2. I modelli senza porta USB, ad esempio GL-B3000, supportano solo l'accesso di rete tramite Ethernet e Repeater.

    3. Alcuni modelli supportano [Dual-Ethernet WAN](ethernet_port.md#dual-ethernet-wan), che aggiungerà un'ulteriore interfaccia Ethernet nell'interfaccia utente.

## Tracciamento dello stato dell'interfaccia {#interface-status-track}

I router GL.iNet supportano fino a 5 interfacce di rete virtuali, anche se il numero esatto può variare in base al modello. Ad esempio, GL-MT6000 dispone di **Ethernet 1**, **Ethernet 2**, **Repeater**, **Tethering** e **Cellular**, ciascuna con funzioni di rete distinte in configurazioni definite via software.

I router usano il comando **ping** o **httping** (solo per v4.3 e precedenti) per monitorare lo stato della connessione verso l'IP di destinazione e determinare se l'interfaccia è disponibile.

Se l'interfaccia è disponibile, sul lato sinistro verrà visualizzato un punto verde; altrimenti sarà grigio.

![interface status track 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/interface_status_track_1.jpg){class="glboxshadow"}

### Impostazioni di tracciamento dello stato {#status-track-settings}

Fai clic sull'icona a forma di ingranaggio per accedere alle impostazioni di tracciamento dello stato di ciascuna interfaccia di rete.

Ad esempio, questa è l'impostazione di tracciamento dello stato per l'interfaccia Ethernet e lo stesso vale per le altre interfacce.

![interface status track 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/interface_status_track_2.png){class="glboxshadow"}

- **Enable Interface Status Track**: è abilitato per impostazione predefinita. Puoi disabilitare il tracciamento dello stato dell'interfaccia; in tal caso il router determinerà lo stato dell'interfaccia in base allo stato fisico, ad esempio se il cavo di rete è collegato o meno.

- **Detection Mode**: questa funzione è stata introdotta come Low Data Mode nella v4.5 e rinominata Detection Mode nella v4.7. Sono disponibili tre modalità: Normal Mode, Low Data Mode e Strict Mode.

    La modalità Normal viene usata per impostazione predefinita; la modalità Low Data esegue il tracciamento solo quando si verifica un errore di rete dell'interfaccia, mentre la modalità Strict determina lo stato dell'interfaccia solo in base al risultato di un comando di rilevamento verso un IP pubblico.

    Puoi usare Low Data Mode quando hai un piano dati limitato. Tuttavia, uno svantaggio è che la riconnessione dopo una disconnessione di rete potrebbe essere leggermente più lenta rispetto alla modalità normale e, per impostazione predefinita, verrà attivata solo l'interfaccia cellular.

- **Track Command**: il comando ping viene usato per monitorare lo stato della connessione verso l'IP di destinazione e determinare se l'interfaccia è disponibile. Per il firmware v4.3 e precedenti è disponibile anche il comando httping.

- **IPv4 Track IP**: qui puoi personalizzare l'IPv4 Track IP.

!!! Note

    Alcuni firmware meno recenti, come la v4.3, forniscono impostazioni come **Track Interval**, **Change to Failure Condition** e **Change to Available Condition**. Queste impostazioni sono state rimosse dalla v4.5 e sostituite da Detection Mode e Sensitivity Options.

### Opzioni di sensibilità {#sensitivity-options}

Questa funzione è disponibile dalla v4.5.

![Sensitivity Options](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/sensitivity_options.jpg){class="glboxshadow"}

Questa sensibilità determina l'intervallo di tempo per il rilevamento dello stato di Internet.

- Se la rete è stabile e ti trovi in scenari come visione di video o live streaming, oppure gaming, si consiglia di usare un'alta sensibilità per un passaggio rapido in caso di disconnessione della rete.
- Se la rete è instabile e stai scaricando file in cache, si consiglia di usare una bassa sensibilità per evitare continui cambi di rete e rilevamenti di connessioni non riuscite.

**Suggerimenti**: passare a un'alta sensibilità può causare disconnessioni di rete; regolala con cautela.

## Modalità Multi-WAN {#multi-wan-mode}

Multi-WAN offre due modalità: **Failover** e **Load Balance**. Le due modalità si escludono a vicenda ed è possibile utilizzarne una sola.

### Failover {#failover}

Failover è la modalità predefinita quando sono presenti connessioni Multi-WAN. Se il collegamento attivo si interrompe, il router passa automaticamente a un'altra interfaccia di rete per accedere a Internet.

![multi-wan failover](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/failover.png){class="glboxshadow"}

Puoi impostare la priorità di ogni interfaccia. Se l’interfaccia attiva si interrompe, il router invia le nuove connessioni tramite la successiva interfaccia disponibile con la priorità più alta. Quando un’interfaccia con priorità superiore torna disponibile, le nuove connessioni utilizzano tale interfaccia.

Ad esempio, se **WAN 1** è l’interfaccia con priorità superiore e **WAN 2** è quella di riserva:

1. Se WAN 1 si interrompe, le nuove connessioni utilizzano WAN 2.
2. Quando WAN 1 torna disponibile, le nuove connessioni utilizzano WAN 1.
3. Le connessioni già stabilite tramite WAN 2 rimangono su WAN 2 fino al termine. Non vengono spostate su WAN 1, perché lo spostamento le interromperebbe.

### Load Balance {#load-balance}

Load Balance consente di utilizzare contemporaneamente più collegamenti di rete, aumentando la larghezza di banda e migliorando il throughput complessivo.

Il **Load Ratio** determina la distribuzione del traffico tra le interfacce: il sistema assegna le nuove connessioni a ciascuna interfaccia in base al rapporto configurato.

![multi-wan load balance](https://static.gl-inet.com/docs/router/en/4/interface_guide/multi-wan/load_balance.png){class="glboxshadow"}

È possibile configurare i due rapporti di carico seguenti:

- **Default Load Ratio**

    Se il router è connesso contemporaneamente a quattro reti (Ethernet, Repeater, Tethering e Cellular) e tutte e quattro le interfacce possono accedere a Internet, abilitando Load Balance e impostando il rapporto su 1:1:1:1 la larghezza di banda viene distribuita in modo uniforme. Il sistema assegna infatti le nuove connessioni alle quattro interfacce secondo il rapporto 1:1:1:1.

- **Customize Load Ratio**

    Se la larghezza di banda Ethernet è 200 Mbps, quella Wi-Fi del Repeater è 100 Mbps e non sono attive connessioni Tethering o Cellular, è possibile impostare il rapporto su 2 per Ethernet, 1 per Repeater e 0 per Tethering/Cellular. Il sistema assegna le nuove connessioni secondo il rapporto 2:1, consentendo a Ethernet di gestire circa il doppio delle connessioni del Repeater. Rispetto alla modalità Failover, questa configurazione ottimizza il throughput complessivo bilanciando il carico tra le interfacce disponibili.

**Nota:** non è garantito che le connessioni o il traffico già attivi corrispondano al rapporto di carico. Il comportamento si avvicina maggiormente a questo rapporto se viene usato per un periodo più lungo.

## Scenari di utilizzo {#usage-scenarios}

* Il sistema di cassa di un negozio usa una connessione cablata a Internet, mentre Repeater verso il Wi-Fi di negozi vicini, oppure una scheda SIM per abilitare la rete cellulare, come metodo di accesso a Internet di backup, così da evitare che i pagamenti mobili si interrompano quando il cavo di rete non è disponibile.

* Il router si collega tramite Repeater a un Wi-Fi pubblico, ma la velocità di rete non è sufficiente; in questo caso puoi usare contemporaneamente Mobile Tethering per il load balance in modo da migliorare la larghezza di banda complessiva.

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
