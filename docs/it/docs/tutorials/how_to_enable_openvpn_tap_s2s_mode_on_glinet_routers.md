# Come abilitare la modalità OpenVPN TAP-S2S sui router GL.iNet? {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

La modalità OpenVPN TAP-S2S (site-to-site) collega le LAN di due router GL.iNet tramite un tunnel OpenVPN.

TAP-S2S è utile quando devi:

- Collegare due LAN separate affinché i dispositivi di entrambe possano comunicare tra loro.
- Instradare il traffico Internet dalla LAN del client attraverso il router server.

In questo tutorial, il **GL-MT6000** funge da router server OpenVPN e il **GL-X3000** da router client OpenVPN.

## Modalità TAP-S2S e TUN {#tap-s2s-vs-tun-mode}

In OpenVPN, TAP utilizza un bridge Ethernet di livello 2, mentre TUN utilizza il routing IP di livello 3.

Le rispettive topologie di rete sono le seguenti:

![Topologia di rete TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(Topologia di rete TAP-S2S)</small>

![Topologia di rete TUN](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(Topologia di rete TUN)</small>

La tabella seguente mostra le principali differenze.

| Comportamento | Modalità TAP-S2S | Modalità TUN |
|---|---|---|
| Accesso al pannello di amministrazione del GL-MT6000 dalla LAN del GL-X3000 | Non utilizza un indirizzo IP virtuale | Utilizza un indirizzo IP virtuale |
| Accesso al pannello di amministrazione del GL-X3000 dalla LAN del GL-X3000 | Utilizza un indirizzo IP virtuale | Non utilizza un indirizzo IP virtuale |
| Accesso dalla LAN del GL-X3000 a un dispositivo nella LAN del GL-MT6000 tramite l'IP del dispositivo di destinazione | Accesso diretto | Sono necessari routing o configurazioni aggiuntivi |
| Accesso a Internet dalla rete del GL-X3000 | Il traffico passa attraverso il GL-MT6000 | Il traffico utilizza direttamente la connessione Internet del GL-X3000 |
| Criteri VPN applicati alla rete del client | Si applicano i criteri del GL-MT6000 | Possono applicarsi i criteri del GL-X3000 |

Scegli TAP-S2S se hai bisogno di comunicazione diretta tra le due LAN. Scegli la modalità TUN se hai bisogno di accesso VPN con routing e criteri di rete indipendenti sul lato client.

## Prerequisiti {#prerequisites}

Prima di iniziare:

- Entrambi i router devono utilizzare il firmware v4.5 o successivo. Per la migliore compatibilità e le correzioni più recenti, aggiorna entrambi i router all'ultimo firmware.
- Il router server deve avere un indirizzo IP pubblico.
- Il router server deve eseguire il server OpenVPN.
- Il router client deve eseguire il client OpenVPN.
- Assicurati che entrambi i router siano connessi a Internet.

## Configurare il server OpenVPN {#set-up-openvpn-server}

1. Accedi al pannello di amministrazione web del GL-MT6000 e vai su **VPN** -> **OpenVPN Server**.

2. Seleziona **TAP-S2S** come modalità del dispositivo, quindi fai clic su **Apply**.

    ![Selezione della modalità TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Fai clic su **Export Client Configuration** in fondo alla pagina OpenVPN Server.

    ![Esportazione della configurazione del client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    Nella finestra popup, fai clic su **Export** per scaricare un file di configurazione del client da utilizzare in seguito.

    ![Download della configurazione del client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "Suggerimento"

        1. L'indirizzo mostrato sopra è l'indirizzo del server utilizzato nella configurazione VPN. Può essere l'indirizzo IP pubblico del server, un dominio DDNS o l'IP WAN attuale.

        2. Se l'IP pubblico del server cambia spesso, puoi abilitare DDNS per utilizzare un dominio DDNS come indirizzo del server.

        3. Dal firmware v4.8, puoi scegliere l'indirizzo del server tra IP pubblico, dominio DDNS e IP WAN attuale. Quando lo modifichi, l'indirizzo del server nel file di configurazione viene aggiornato contemporaneamente.

4. Fai clic su **Start** nell'angolo in alto a destra per avviare il server.

    ![Avvio del server](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## Configurare il client OpenVPN {#set-up-openvpn-client}

1. Accedi al pannello di amministrazione web del GL-X3000, vai su **VPN** -> **VPN Client Profile** e seleziona la scheda **OpenVPN** nell'angolo in alto a destra. Con il firmware v4.8 e precedenti, vai su **VPN** -> **OpenVPN Client**.

2. Fai clic su **Add Manually**.

    ![Aggiunta manuale del client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. Viene creato automaticamente un gruppo nella barra laterale sinistra. Assegna un nome descrittivo al gruppo e fai clic sull'icona con il segno di spunta.

    Carica il file di configurazione nell'area di caricamento a destra.

    ![Caricamento della configurazione](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Attendi che il file di configurazione superi la verifica, quindi fai clic su **Apply**.

    ![Applicazione della configurazione caricata](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. Il file di configurazione viene caricato su questo router client. Fai clic sull'icona con i tre punti a destra, quindi su **Start** per avviare una connessione.

    ![Avvio della connessione](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## Verificare la connessione {#verify-the-connection}

Una volta stabilita la connessione TAP-S2S, la LAN principale del router client viene collegata tramite bridge alla LAN del router server. I dispositivi configurati per ottenere automaticamente un indirizzo IP dovrebbero riceverlo dal server DHCP del router server.

Puoi verificare la connessione con i seguenti metodi.

??? note "Controllare lo stato della VPN"

    Sul router client, vai su **VPN** -> **VPN Dashboard** e verifica che la connessione OpenVPN sia attiva.

??? note "Controllare l'indirizzo IP del router client"

    L'indirizzo IP del router client cambia quando TAP-S2S è connesso. Per trovare il nuovo indirizzo IP, accedi al pannello di amministrazione web del router server e vai su **Clients**.

    Individua il router client e controlla l'indirizzo IP assegnato, come mostrato di seguito.

    ![Nuovo indirizzo IP del client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    Se si verifica una delle seguenti situazioni, il router client torna allo stato di rete precedente e viene ripristinato il suo indirizzo IP originale.

    - Il router server perde la connessione di rete.
    - Il server OpenVPN viene disattivato nel pannello di amministrazione web del router server.
    - Il client OpenVPN viene disattivato nel pannello di amministrazione web del router client.

??? note "Controllare le impostazioni di rete di un dispositivo connesso"

    Su un computer connesso alla LAN principale del router client, controlla l'indirizzo IP, la maschera di sottorete e il gateway predefinito.

    Il computer dovrebbe avere un indirizzo IP nella sottorete LAN del router server e utilizzare l'indirizzo IP LAN del router server come gateway predefinito.

    Se il computer ha ancora un indirizzo della sottorete originale del router client, riconnettilo alla rete o rinnova il lease DHCP.

??? note "Testare l'accesso tra i due siti"

    Da un dispositivo connesso alla LAN del router client, accedi a un dispositivo nella LAN del router server utilizzando l'indirizzo IP del dispositivo di destinazione. Ad esempio, apri l'interfaccia web di un NAS o un altro servizio locale disponibile.

    Ripeti il test nella direzione opposta per verificare l'accesso bidirezionale.

    Puoi anche utilizzare `ping` se il dispositivo di destinazione consente le richieste echo ICMP. Un ping non riuscito, da solo, non indica necessariamente un problema VPN, perché il firewall del dispositivo di destinazione potrebbe bloccare queste richieste.

## Limitazioni {#limitations}

TAP-S2S supporta solo la modalità **Global Proxy**. I criteri VPN configurati sul router client non si applicano mentre TAP-S2S è abilitato. Il traffico Internet della rete del client segue i criteri VPN configurati sul router server.

Quando il tunnel OpenVPN viene stabilito in modalità TAP-S2S, le seguenti funzioni non sono disponibili sul router client:

- VPN server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
