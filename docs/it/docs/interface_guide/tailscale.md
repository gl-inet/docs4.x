# Tailscale {#tailscale}

Tailscale è un servizio VPN che rende i dispositivi e le applicazioni di tua proprietà accessibili ovunque nel mondo, in modo sicuro e semplice. Per maggiori informazioni su Tailscale, visita il [sito ufficiale Tailscale](https://tailscale.com/){target="_blank"}.

La funzione Tailscale sui router GL.iNet, disponibile dal firmware v4.2, consente al router di unirsi a una rete virtuale Tailscale. Una volta connesso, potrai accedere al router da remoto, incluse le sue risorse WAN e LAN.

**Nota**:

1. Poiché Tailscale si basa su WireGuard, non è consigliabile usare Tailscale contemporaneamente a una delle seguenti funzioni o servizi, perché ciò potrebbe causare conflitti di routing: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp, GoodPAS.

2. Questa funzione è attualmente in beta e potrebbe contenere alcuni bug.

3. Alcuni modelli, pur eseguendo il firmware v4.2 o versioni successive, non supportano Tailscale a causa della memoria insufficiente.

## Modelli supportati {#supported-models}

??? "Modelli supportati"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Modelli non supportati"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Configurare la rete Tailscale {#set-up-tailscale-network}

Di seguito un esempio con GL-MT3000.

1. Associa i tuoi dispositivi.

    Registra prima un account Tailscale, poi associa uno o due dispositivi, ad esempio smartphone o laptop, al tuo account Tailscale per fare dei test.

    Dopo l'associazione, potrai vedere i dispositivi e il relativo stato nella console Tailscale Admin.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Abilita Tailscale sul router GL.iNet.

    Accedi al pannello di amministrazione web del router e vai su **APPLICATIONS** -> **Tailscale**.

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Attiva Tailscale e poi fai clic su **Apply**.

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. Dopo poco tempo, l'interfaccia mostrerà un **Device Bind Link**. Fai clic sul Device Bind Link.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    Nella finestra pop-up verrà mostrato un link Tailscale. Fai clic sul link per essere reindirizzato al sito Tailscale ed effettuare il login.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    Una volta effettuato il login, ti verrà chiesto di confermare il dispositivo che vuoi collegare. Fai clic su **Connect**.

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    Quando la connessione riesce, verrai reindirizzato automaticamente alla console Tailscale Admin. Potrai vedere che l'indirizzo IP del GL-MT3000 è `100.91.130.16`. Ora puoi usare questo IP per accedere al router.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Testa la connettività.

    Sui dispositivi collegati alla stessa rete Tailscale, puoi testare la connettività nei tre modi seguenti.

    * Usa il comando ping

        ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * Accedi al router tramite SSH

        ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Accedi al pannello di amministrazione web

        ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Advertise WAN Subnets {#advertise-wan-subnets}

**Nota**: nel firmware v4.8 e nelle versioni precedenti, questa funzione si chiama **Allow Remote Access WAN**.

Se questa opzione è abilitata, le risorse lato WAN del dispositivo sono accessibili tramite la rete virtuale Tailscale. Le route hanno effetto solo dopo l'approvazione nella Tailscale Admin Console.

Ad esempio, come mostrato nella topologia seguente, se questa funzione è abilitata puoi accedere al `GL-BE9300` tramite il suo indirizzo IP (`192.168.8.1`) dal laptop di Holly `gl-inet-07`. Questo è possibile perché il `GL-BE9300` è il dispositivo a monte del `GL-MT3000` e quest'ultimo è collegato alla stessa rete Tailscale di `gl-inet-07`.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Segui questi passaggi per configurare Advertise WAN Subnets.

1. Accedi al pannello di amministrazione web del router e vai su **APPLICATIONS** -> **Tailscale**.

    Abilita **Advertise WAN Subnets** e fai clic su **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Vai alla console Tailscale Admin; verrà mostrato un avviso che indica che GL-MT3000 ha sottoreti.

    Fai clic sull'icona con i tre puntini a destra di GL-MT3000 e seleziona **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    Nella finestra pop-up, seleziona la sottorete WAN del router (`192.168.8.0/24` in questo esempio), quindi fai clic su **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    L'etichetta **Subnets** sotto **GL-MT3000** diventerà blu.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Ora puoi accedere al GL-BE9300 tramite il suo indirizzo IP (`192.168.8.1`) da altri dispositivi. Puoi accedere a tutti i dispositivi nella sottorete `192.168.8.0/24`.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Advertise LAN Subnets {#advertise-lan-subnets}

**Nota**: nel firmware v4.8 e nelle versioni precedenti, questa funzione si chiama **Allow Remote Access LAN**.

Se questa opzione è abilitata, le risorse lato LAN del dispositivo sono accessibili tramite la rete virtuale Tailscale. Le route hanno effetto solo dopo l'approvazione nella Tailscale Admin Console.

Ad esempio, come mostrato nella topologia seguente, se questa opzione è abilitata puoi accedere al `GL-MT3000` tramite il suo indirizzo IP (`192.168.8.165`) dal laptop di Holly `gl-inet-07`. Questo è possibile perché `GL-BE9300` e `gl-inet-07` sono collegati alla stessa rete Tailscale.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Segui questi passaggi per configurare Advertise LAN Subnets.

1. Accedi al pannello di amministrazione web del router e vai su **APPLICATIONS** -> **Tailscale**.

    Abilita **Advertise LAN Subnets** e fai clic su **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Vai alla console Tailscale Admin; verrà mostrato un avviso che indica che GL-BE9300 ha sottoreti.

    Fai clic sull'icona con i tre puntini a destra di GL-BE9300 e seleziona **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    Nella finestra pop-up, seleziona la sottorete LAN del router (`192.168.8.0/24` in questo esempio), quindi fai clic su **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    L'etichetta **Subnets** sotto **GL-BE9300** diventerà blu.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. Dopo l'approvazione della route di sottorete, puoi accedere ai dispositivi nella sottorete `192.168.8.0/24` da un altro dispositivo sulla stessa rete Tailscale, a condizione che il dispositivo di destinazione consenta il servizio richiesto.

    Ad esempio, puoi collegarti al GL-MT3000 tramite SSH all'indirizzo `192.168.8.165`, come mostrato di seguito.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Custom Exit Nodes {#custom-exit-nodes}

Per impostazione predefinita, Tailscale agisce come rete overlay: instrada solo il traffico tra dispositivi che eseguono Tailscale e non elabora il traffico Internet pubblico, ad esempio quando navighi su siti come Google.

Tuttavia, potresti voler fare in modo che Tailscale instradi il traffico Internet pubblico. Ad esempio, quando sei fuori casa o in viaggio all'estero, se hai bisogno di accedere a servizi online, come il banking, disponibili solo nel tuo paese di origine, puoi impostare il laptop di casa (`gl-inet-07`) con IP pubblico come Exit node e configurare altri dispositivi nella stessa Tailnet, ad esempio `GL-BE9300` e `GL-MT3000` mostrati nell'immagine seguente, in modo che inviino il loro traffico attraverso di esso. In questo modo tutto il traffico Internet pubblico verrà inoltrato tramite l'Exit Node.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

Quando tutto il traffico viene instradato tramite un Exit Node, di fatto stai usando le route predefinite, `0.0.0.0/0` e `::/0`, in modo simile a una normale connessione VPN.

In sintesi, un Exit node instrada il traffico Internet in uscita dei dispositivi della tua Tailnet, agendo di fatto come un server VPN. Quando sei connesso a un Exit node, tutto il tuo traffico Internet non Tailscale risulta provenire dalla sua posizione, aiutandoti ad accedere a contenuti con restrizioni geografiche e a migliorare la privacy online. Il dispositivo che si occupa di questo inoltro del traffico viene definito "exit node".

**Nota**: se il server DNS del router usa un indirizzo IP privato accessibile solo all'interno della rete locale, potresti perdere la connettività Internet quando usi un exit node. Per risolvere, accedi al router, vai su **NETWORK** -> **DNS** e imposta manualmente un server DNS pubblico come 8.8.8.8.

---

Nell'esempio seguente, un router GL.iNet **GL-MT3000** e un laptop di casa **gl-inet-07** si trovano nella stessa Tailnet.

Di seguito i passaggi per impostare gl-inet-07 come Exit Node. Per un metodo alternativo di configurazione di un Exit Node personalizzato, consulta [Mascheramento IP](#ip-masquerading).

1. Abilita e approva le route della sottorete LAN del router.

    Nel pannello di amministrazione web del GL-MT3000, vai su **APPLICATIONS** -> **Tailscale**, abilita **Advertise LAN Subnets** e fai clic su **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Apri la console Tailscale Admin, fai clic sull'icona con i tre puntini accanto a GL-MT3000 e seleziona **Edit route settings**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    Nella finestra pop-up, approva le route della sottorete LAN del router e fai clic su **Save**.

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. Sul dispositivo che vuoi usare come nodo di uscita, ad esempio gl-inet-07 in questo esempio, seleziona **Run exit node**. Di seguito un esempio su Windows.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    Poi fai clic su **Yes**.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. Nella console Tailscale Admin, fai clic sull'icona con i tre puntini a destra di gl-inet-07 e seleziona **Edit exit node**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    Nella finestra pop-up, seleziona **Allow exit node routing for gl-inet-07** e fai clic su **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Accedi al pannello di amministrazione web del GL-MT3000, vai su **APPLICATIONS** -> **Tailscale** e abilita **Custom Exit Node**.

    Fai clic sul pulsante di aggiornamento, seleziona l'indirizzo IP di gl-inet-07 dal menu a discesa, quindi fai clic su **Apply**.

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    I dispositivi collegati al router instraderanno quindi il loro traffico tramite l'Exit Node per accedere a Internet e tutto il tuo traffico Internet sembrerà provenire dalla posizione dell'Exit Node.

5. **Risoluzione dei problemi**: dopo aver abilitato Custom Exit Node, se i dispositivi collegati al router GL.iNet non riescono ad accedere a Internet, controlla se le route della sottorete LAN del router sono abilitate nella console Tailscale Admin.

    Un avviso corrispondente potrebbe comparire nel pannello di amministrazione web del router, come mostrato di seguito.

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    Per risolvere il problema, abilita le route di sottorete del router nella console Tailscale Admin come indicato nel **Passaggio 1** sopra.

## Run Exit Node {#run-exit-node}

> Questa funzione è stata introdotta nel firmware v4.9.

Eseguire un nodo di uscita sul router consente agli altri dispositivi del tailnet di instradare tutto il traffico Internet in uscita tramite l’IP pubblico di questo router.

Nella topologia seguente, un laptop si trova a Boston mentre il router GL-MT3000 è installato a Hong Kong. Entrambi sono stati aggiunti allo stesso tailnet Tailscale. Se configuri il GL-MT3000 come nodo di uscita, tutto il traffico in uscita del laptop uscirà su Internet tramite questo router a Hong Kong e l’IP pubblico esterno del laptop verrà risolto come indirizzo IP di Hong Kong invece che di Boston.

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Suggerimento**: consigliamo di disabilitare la scadenza della chiave del nodo di uscita per evitare interruzioni quando la chiave di autenticazione scade.*

Segui questi passaggi per configurare il GL-MT3000 come Exit Node.

1. Aggiungi GL-MT3000 e il laptop da viaggio allo stesso tailnet Tailscale.

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. Nel Web Admin Panel del GL-MT3000, abilita **Run Exit Node** e fai clic su **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. Nella Tailscale Admin Console apparirà l’etichetta "Exit Node" sotto GL-MT3000.

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Fai clic sull’icona a tre punti a destra di GL-MT3000 e seleziona **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. Nella finestra pop-up, seleziona **Allow exit node routing for gl-mt3000** e fai clic su **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    Dopo aver applicato le modifiche, l'etichetta Exit Node sotto GL-MT3000 diventerà blu.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Disabilita la scadenza della chiave.

    Come funzione di sicurezza, gli utenti devono riautenticarsi periodicamente su ciascun dispositivo. Per evitare interruzioni della connessione quando la chiave di autenticazione del nodo di uscita scade, consigliamo di disabilitare la scadenza della chiave per il nodo di uscita. Fai clic [qui](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"} per maggiori dettagli sulla scadenza delle chiavi.

    Fai clic sull’icona a tre punti a destra di GL-MT3000 e seleziona **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    Dopo aver applicato la modifica, apparirà l’etichetta "Expiry disabled" sotto GL-MT3000.

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Seleziona GL-MT3000 come nodo di uscita per il laptop da viaggio.

    Avvia Tailscale sul laptop da viaggio. L’icona Tailscale apparirà nell’area di notifica in basso a destra.

    Fai clic con il tasto destro sull’icona, fai clic su **Exit nodes** e seleziona **gl-mt3000**.

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    Ora tutto il traffico in uscita da questo laptop da viaggio passerà tramite GL-MT3000 per accedere a Internet.

8. Testa la connettività.

    1. Sul laptop da viaggio, apri un browser web e visita [ipcheck.ing](https://ipcheck.ing/){target="_blank"} o un altro sito di controllo IP. La pagina mostrerà l’indirizzo IP pubblico appartenente al tuo nodo di uscita Tailscale, confermando che il laptop accede a Internet tramite quel nodo di uscita, in questo esempio il GL-MT3000 situato a Hong Kong.

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Premi `Win+R`, digita `cmd` per aprire il Prompt dei comandi, quindi esegui `tracert google.com` per tracciare le route del traffico in uscita. L’output del comando elenca tutti gli hop di routing del traffico Internet. Se la configurazione è corretta, il primo hop dovrebbe mostrare `100.79.239.16` (l'indirizzo IP Tailscale del MT3000), come illustrato di seguito, indicando che il traffico Internet in uscita viene instradato attraverso questo router.

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Disconnetti il nodo di uscita per un test comparativo.

        Fai clic con il tasto destro sull’icona Tailscale nell’area di notifica in basso a destra, fai clic su **Exit nodes** e seleziona **None** per smettere di usare il nodo di uscita.

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Apri una nuova scheda del browser e visita [ipcheck.ing](https://ipcheck.ing/){target="_blank"} o un altro servizio di controllo IP. Ora verrà mostrato l’IP pubblico nativo del laptop, dimostrando che il dispositivo sta usando la connessione Internet locale, Boston in questo esempio.

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

Per maggiori informazioni, consulta [Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}.

## Mascheramento IP {#ip-masquerading}

**Nota**: questa funzione è stata introdotta nel firmware v4.9.

Il mascheramento IP è un meccanismo di mascheramento degli indirizzi di rete. Quando abiliti questa opzione sul router, gli indirizzi IP di origine dei pacchetti provenienti dai client LAN vengono riscritti automaticamente con l'indirizzo IP dell'interfaccia Tailscale del router. Gli altri nodi della rete Tailscale riconosceranno quindi tutto il traffico inoltrato dal router di sottorete come proveniente dal router stesso, anziché dal client LAN originale.

Il mascheramento IP è consigliato nei seguenti scenari:

- Quando configuri un Exit Node personalizzato, se preferisci non configurare le route di sottorete nella console Tailscale Admin e vuoi che il router inoltri tutto il traffico dei client in modo più semplice.

- Quando i dispositivi LAN non possono installare Tailscale, ma devono accedere alle reti Tailscale tramite il router.

Nell'esempio seguente, i router GL.iNet GL‑BE9300 e GL-MT3000 si trovano nella stessa Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Segui i passaggi seguenti per configurare un **Exit Node personalizzato** sul GL‑BE9300.

1. Accedi al pannello di amministrazione web del GL-BE9300, vai su **APPLICATIONS** -> **Tailscale**, abilita **IP Masquerading**, quindi fai clic su **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    Quando il mascheramento IP è abilitato, non è necessario configurare le route di sottorete nella console Tailscale Admin. I client LAN collegati al router possono accedere direttamente alla rete Tailscale tramite l'IP virtuale Tailscale del router.

    In questo esempio, GL-BE9300 (100.90.133.4) e GL-MT3000 (100.79.239.16) dispongono di indirizzi IP virtuali Tailscale. Se un PC è collegato al GL‑BE9300, può accedere direttamente al pannello di amministrazione web del GL‑MT3000 usando l'IP dell'interfaccia Tailscale del GL‑BE9300 come indirizzo di origine.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Seleziona il dispositivo da usare come Exit Node, ad esempio il GL-MT3000 in questo caso, e abilita **Run exit node**.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    Quindi fai clic su **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. Nella console Tailscale Admin, configura il GL-MT3000 come Exit Node.

    Fai clic sull'icona con i tre puntini a destra di GL-MT3000 e seleziona **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    Nella finestra pop-up, seleziona **Allow exit node routing for gl-mt3000** e fai clic su **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    Dopo aver applicato le modifiche, l'etichetta Exit Node sotto GL-MT3000 diventerà blu.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. Per evitare interruzioni della connessione alla scadenza della chiave di autenticazione dell'Exit Node, puoi abilitare **Disable Key Expiry**.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    Dopo aver applicato la modifica, apparirà l'etichetta "Expiry disabled" sotto GL-MT3000.

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Torna al pannello di amministrazione web del GL-BE9300, vai su **APPLICATIONS** -> **Tailscale** e abilita **Custom Exit Nodes**. Fai clic sul pulsante di aggiornamento, seleziona l'indirizzo IP del GL-MT3000 dal menu a discesa, quindi fai clic su **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

Dopo la configurazione, i dispositivi collegati al router GL-BE9300 instraderanno il traffico tramite l'Exit Node GL-MT3000 per accedere a Internet e tutto il traffico Internet sembrerà provenire dalla posizione dell'Exit Node.

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
