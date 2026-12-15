# Come configurare l'offuscamento VPN sui router GL.iNet {#how-to-set-up-vpn-obfuscation-on-glinet-routers}

**Nota**: i router GL.iNet supportano AmneziaWG con il firmware v4.9 o successivo. Aggiorna prima il router a una versione firmware supportata.

Questa guida presenta due scenari per configurare l'offuscamento AmneziaWG sui router GL.iNet.

## Usare due router GL.iNet {#using-two-glinet-routers}

Questo scenario usa due router GL.iNet per stabilire una connessione VPN offuscata tramite il protocollo AmneziaWG.

- Brume 3 (GL-MT5000): server VPN per l'uso domestico.
- Beryl AX (GL-MT3000): client VPN portatile per l'uso in viaggio.

### Configurare il server VPN {#set-up-vpn-server}

1. Accedi al pannello di amministrazione web di Brume 3.

    Collega un dispositivo, ad esempio il tuo laptop o PC, alla porta LAN di Brume 3 tramite cavo Ethernet. Apri un browser e inserisci l'indirizzo di amministrazione predefinito, di solito `192.168.8.1`, quindi accedi con la tua password amministratore.

2. Completa la configurazione iniziale di Brume 3 per l'accesso a Internet.

    Se Brume 3 viene usato come router principale, collega la sua porta WAN alla rete upstream, ad esempio un modem ISP.

    Se non è il router principale, vale a dire se esiste un altro dispositivo upstream, come un router ISP, che agisce come router principale, è necessaria una configurazione di **port forwarding** sul router principale. Fai riferimento a [Configurare l’inoltro delle porte sul router principale](how_to_set_up_port_forwarding.md).

3. Abilita DDNS, facoltativo.

    Abilita la funzione DDNS se il tuo IP pubblico non è statico ma dinamico.

    Dalla barra laterale sinistra, vai su **APPLICATIONS** -> **Dynamic DNS**. Attiva **Enable DDNS**, accetta **Terms of Service & Privacy Policy**, quindi fai clic su **Apply**.

    ![enable ddns](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/enable_ddns.png){class="glboxshadow"}

4. Abilita l’offuscamento.

    Dalla barra laterale sinistra, vai su **VPN** > **WireGuard Server** -> scheda **Configurations**, attiva **Enable Obfuscation**, quindi fai clic su **Apply**.

    ![enable obfuscation](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation1.png){class="glboxshadow"}

    Per configurare manualmente i parametri di offuscamento, fai clic su **Set Obfuscation Parameters** per visualizzare i campi. Regola i valori secondo necessità, quindi fai clic su **Apply**. Ti consigliamo di mantenere i valori predefiniti e di modificarli solo se conosci bene i parametri. Vedi [Offuscamento AmneziaWG sui router GL.iNet](../faq/amneziawg_obfuscation.md).

    ![enable obfuscation](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation2.jpg){class="glboxshadow"}

    A partire dal firmware v4.11.1 puoi anche cambiare la versione dell’offuscamento. Seleziona la versione dal menu a discesa, fai clic su **Regenerate**, quindi su **Apply**.

    Il video qui sotto mostra la procedura.

    <video src="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4"
        controls playsinline preload="metadata" width="800" style="max-width:100%;height:auto">
    Il browser non supporta i video incorporati. Apri la dimostrazione in una nuova scheda. <a href="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4" target="_blank" rel="noopener">select_version.mp4</a>
    </video>

5. Esporta il file di configurazione.

    Nella pagina **WireGuard Server**, passa alla scheda **Profiles** e fai clic sul pulsante **Add** per creare un file di configurazione con cui Beryl AX potrà collegarsi.

    ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles1.png){class="glboxshadow"}

    Imposta un nome descrittivo, ad esempio Travel Router, quindi fai clic su **Apply**.

    ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles2.png){class="glboxshadow"}

    Nella finestra pop-up, fai clic su **Export** per scaricare la configurazione in locale, che verrà usata successivamente.

    ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/wg_config_qrcode.png){class="glboxshadow"}

6. Avvia il server VPN.

    Nella parte superiore della pagina **WireGuard Server**, fai clic sul pulsante **Start** per avviare il server.

    ![server start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start1.png){class="glboxshadow"}

    A questo punto il server VPN con offuscamento AmneziaWG è abilitato. Ora puoi collegarti a questo server VPN Brume 3 tramite l'app AmneziaWG oppure con un router GL.iNet che esegue un firmware che supporta l'offuscamento AmneziaWG.

    **Nota: i client che non supportano l'offuscamento AmneziaWG non riusciranno a collegarsi.**

    ![server start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start2.png){class="glboxshadow"}

### Configurare il client VPN {#set-up-vpn-client}

1. Accedi al pannello di amministrazione web di Beryl AX.

    Collega un dispositivo, ad esempio il tuo laptop o PC, al Wi-Fi o alla porta LAN di Beryl AX tramite cavo Ethernet. Apri un browser e inserisci l'indirizzo di amministrazione predefinito, di solito `192.168.8.1`, quindi accedi con la tua password amministratore.

2. Completa la configurazione iniziale di Beryl AX per l'accesso a Internet.

    **Suggerimento**: collega Beryl AX a una rete diversa da quella di Brume 3. Ad esempio, puoi abilitare un hotspot mobile a cui collegare Beryl AX.

3. Carica il file di configurazione.

    Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    Nella barra laterale sinistra appare un nuovo gruppo. Puoi assegnargli un nome descrittivo (ad esempio Home Router).

    ![client add a group](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_add_group.png){class="glboxshadow"}

    Carica sul lato destro il file di configurazione esportato in precedenza.

    ![client upload file](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_upload_file.png){class="glboxshadow"}

    Dopo aver caricato il file di configurazione e aver superato la verifica, fai clic su **Apply**.

    ![client uploaded](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_uploaded.png){class="glboxshadow"}

    La pagina verrà aggiornata e vedrai un file di configurazione nell'elenco.

4. Avvia la connessione VPN.

    Fai clic sull'icona con i tre puntini e poi seleziona **Start**.

    ![client start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_start.png){class="glboxshadow"}

    Attendi circa 1 minuto. Se l'indicatore di stato diventa verde, significa che la connessione VPN è riuscita.

    ![client connected](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_connected.png){class="glboxshadow"}

    Vai su **VPN Dashboard** e vedrai che Beryl AX è connesso al router domestico Brume 3.

    ![client dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_home.png){class="glboxshadow"}

5. Doppio controllo, facoltativo.

    Accedi al pannello di amministrazione web di Brume 3 e vai su **VPN** -> **WireGuard Server**. Vedrai anche un client online, cioè Beryl AX, attualmente connesso a questo server VPN Brume 3.

    ![server online client](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_online_client.png){class="glboxshadow"}

    La connessione VPN è completa. Tutti i dispositivi collegati a Beryl AX ora accedono a Internet tramite il gateway di Brume 3, ottenendo così una connessione VPN offuscata.

## Usare un singolo router GL.iNet {#using-a-single-glinet-router}

Questo scenario usa un singolo router GL.iNet **Brume 3 (GL-MT5000)** come client VPN per collegarsi a un server AmneziaVPN.

In questo caso non è necessario distribuire un server personale. Basta scaricare un file di configurazione AmneziaWG dal [sito ufficiale di Amnezia](https://amnezia.org/){target="_blank"} o da qualsiasi provider VPN che integri AmneziaWG, quindi caricare il file sul router GL.iNet. Potrai così stabilire una connessione VPN con offuscamento abilitato.

### Scaricare la configurazione {#download-configuration}

<u>Opzione 1</u>: scarica una configurazione da Amnezia Official, è richiesto un abbonamento Premium.

1. Accedi alla [Amnezia Premium Dashboard](https://cp.amnezia.org/en/login){target="_blank"} con la tua Subscription Key.

    ![amnezia login](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_login.png){class="glboxshadow"}

2. Nella dashboard di Amnezia, vai su **Connection Assets** -> **Configuration Files**, seleziona un Paese e scarica un file di configurazione in locale per usarlo successivamente.

    ![amnezia config](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_config.png){class="glboxshadow"}

<u>Opzione 2</u>: scarica una configurazione da un altro provider VPN che integri AmneziaWG.

Prendiamo come esempio StarVPN.

1. Vai ai [piani tariffari](https://www.starvpn.com/#pricing){target="_blank"} di StarVPN e scegli il piano VPN più adatto alle tue esigenze. Puoi registrare un account StarVPN durante il checkout oppure direttamente [qui](https://www.starvpn.com/dashboard/register.php){target="_blank"}.

2. Accedi alla [StarVPN Dashboard](https://www.starvpn.com/dashboard){target="_blank"}, individua **VPN Configuration** e fai clic su **AmneziaWG Config** per scaricare il file di configurazione.

    ![starvpn amneziawg config download](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_starvpn.png){class="glboxshadow"}

3. La configurazione può contenere un indirizzo IPv6. Per evitare problemi di compatibilità e connettività, apri il file `.conf` e rimuovi l'indirizzo IPv6, come mostrato sotto.

    ![starvpn remove ipv6](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_remove_ipv6.png){class="glboxshadow"}

    Poi segui i passaggi sotto per configurare il client VPN.

### Configurare il client VPN {#using-a-single-glinet-router-set-up-vpn-client}

1. Accedi al pannello di amministrazione web di Brume 3.

    Collega un dispositivo, ad esempio il tuo laptop o PC, alla porta LAN di Brume 3 tramite cavo Ethernet. Apri un browser e inserisci l'indirizzo di amministrazione predefinito, di solito `192.168.8.1`, quindi accedi con la tua password amministratore.

2. Completa la configurazione iniziale di Brume 3 per l'accesso a Internet.

3. Carica il file di configurazione.

    Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    Nella barra laterale sinistra appare un nuovo gruppo. Puoi assegnargli un nome descrittivo (ad esempio AmneziaVPN).

    ![client amnezia add a group](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_add_group.png){class="glboxshadow"}

    Carica sul lato destro il file di configurazione AmneziaVPN esportato in precedenza.

    ![client amnezia upload](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_upload.png){class="glboxshadow"}

    Dopo aver caricato il file di configurazione e aver superato la verifica, fai clic su **Apply**.

    ![client amnezia uploaded](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_uploaded.png){class="glboxshadow"}

    La pagina verrà aggiornata e vedrai un file di configurazione nell'elenco.

4. Avvia la connessione VPN.

    Fai clic sull'icona con i tre puntini e poi seleziona **Start**.

    ![client amnezia start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_start.png){class="glboxshadow"}

    Attendi circa 1 minuto. Se l'indicatore di stato diventa verde, significa che la connessione VPN è riuscita.

    ![client amnezia connected](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_connected.png){class="glboxshadow"}

    Vai su **VPN Dashboard** e vedrai che Brume 3 è connesso a un server AmneziaVPN.

    ![client amnezia dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_amnezia.png){class="glboxshadow"}

    La connessione VPN è completa. Tutti i dispositivi collegati a Brume 3 ora accedono a Internet tramite il server AmneziaVPN, ottenendo così una connessione VPN offuscata.

---

Articoli correlati:

- [Documentazione ufficiale di AmneziaWG](https://docs.amnezia.org/documentation/amnezia-wg/){target="_blank"}
- [Offuscamento AmneziaWG sui router GL.iNet](../faq/amneziawg_obfuscation.md)

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} oppure [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
