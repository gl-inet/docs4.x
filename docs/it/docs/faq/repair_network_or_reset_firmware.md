# Come riparare la rete o ripristinare le impostazioni di fabbrica? {#how-to-repair-network-or-factory-reset}

Tutti i router GL.iNet sono dotati di un meccanismo di reset fisico (pulsante reset o foro pinhole). Premere il pulsante o inserire un perno nel foro produce lo stesso effetto: ripristinare la connettività di rete oppure riportare il router alle impostazioni di fabbrica.

Per i modelli dotati di foro pinhole, usa uno spillo, una graffetta raddrizzata o uno strumento simile per eseguire l'operazione.

Assicurati che il router abbia completato l'avvio prima di eseguire un reset. **NON** premere il pulsante reset subito dopo l'accensione, perché potresti attivare la modalità failsafe U-Boot.

## Riparazione della rete {#network-repair}

Questa operazione riavvia l’interfaccia Internet (WAN) e ne ripristina le impostazioni predefinite. Per esempio, se la connessione WAN usa Ethernet, il protocollo torna a DHCP. Eventuali indirizzi IP statici, credenziali PPPoE, DNS personalizzati e valori MTU vengono cancellati. Le impostazioni Wi-Fi, l’indirizzo IP della LAN e le impostazioni VPN vengono conservati.

Tieni premuto il pulsante Reset per **4 secondi**, quindi rilascialo.

**Nota**:

1. **Informazioni sulla WAN**: La connessione Internet in corso si interrompe. Tutti i tunnel VPN che usano la WAN si disconnettono, sia che il router funzioni come client sia che funzioni come server VPN. I client remoti potrebbero dover riconnettersi una volta ripristinata la WAN. Se l’interfaccia WAN riceve un nuovo indirizzo IP, aggiorna i client VPN remoti configurati con un IP fisso. I client che usano DDNS potrebbero impiegare alcuni minuti per riconnettersi.

2. **Informazioni su LAN e VLAN**: Le sottoreti VLAN personalizzate create nel pannello di amministrazione web vengono eliminate, inclusi i relativi bridge, le impostazioni DHCP, le associazioni DHCP statiche e le regole del firewall associate. Tutte le porte LAN fisiche tornano a Main LAN (VLAN 1, senza tag) e le relative assegnazioni VLAN personalizzate vengono cancellate. L’indirizzo IP di Main LAN viene conservato, ma DHCP viene riattivato con le impostazioni predefinite del pool di indirizzi e della durata del lease.

3. Le impostazioni Wi-Fi vengono conservate. Se il Wi-Fi era disattivato, viene riattivato.

4. Puoi usare questa operazione anche per tornare rapidamente alla modalità Router dalle modalità AP, Extender, WDS o Bridge.

## Ripristino delle impostazioni di fabbrica {#factory-reset}

Il ripristino delle impostazioni di fabbrica cancella tutte le configurazioni utente, le credenziali (inclusa la password di amministrazione) e i log. Il dispositivo torna allo stato iniziale.

**Sui modelli senza touchscreen**, puoi ripristinare il firmware con il pulsante Reset o dal pannello di amministrazione web.

Guarda il video o segui i passaggi riportati di seguito.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Metodo 1: usa il pulsante o il foro di ripristino**

    Tieni premuto il pulsante reset (oppure inserisci un perno nel foro pinhole) per **10 secondi**, quindi rilascialo per riportare il router alle impostazioni di fabbrica. Tutti i dati utente verranno cancellati.

    **Nota:** se il ripristino di fabbrica non funziona, potrebbe essere necessario seguire il [tutorial Uboot](debrick.md) per sbloccare il router.

- **Metodo 2: ripristina il firmware dal pannello di amministrazione web**

    Accedi al pannello di amministrazione web del router e vai su **SYSTEM** -> **Reset Firmware**. Fai clic sul pulsante per ripristinare il firmware.

    **Nota:** tutte le impostazioni e i dati attuali andranno persi. Il processo richiederà circa 2 minuti. **NON** spegnere il router durante il processo.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**Per i modelli con touchscreen**, il firmware può essere ripristinato in tre modi: tramite touchscreen, pulsante reset o pannello di amministrazione web.

Il seguente video mostra questi metodi utilizzando il Mudi 7 (GL-E5800). Gli stessi passaggi si applicano a tutti i modelli con touchscreen.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen>
</iframe>
<small></small>

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
