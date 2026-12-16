# Come configurare OpenVPN server sui router GL.iNet {#how-to-set-up-openvpn-server-on-glinet-routers}

Questo tutorial mostra come configurare un server OpenVPN sui router GL.iNet. Un server VPN consente di stabilire da remoto una connessione sicura alla rete di casa o dell'ufficio. Con un router GL.iNet, puoi configurare un server OpenVPN in pochi minuti.

!!! note "Prima di iniziare, assicurati di soddisfare i seguenti requisiti"

    - **Indirizzo IP pubblico**

        La configurazione di un server OpenVPN richiede un indirizzo IP pubblico. Per verificare se ne hai uno, fai riferimento a [questo link](how_to_check_if_isp_assigns_you_a_public_ip_address.md).

    - **Port forwarding**

        Se il router GL.iNet è collegato dietro un router principale, [configura il port forwarding sul router principale](how_to_set_up_port_forwarding.md).

## 1. Accedi al router {#1-log-in-to-your-router}

Apri un browser web e accedi al pannello di amministrazione web del router, IP predefinito 192.168.8.1. Effettua il login con la password amministratore.

![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/router-login.png){class="glboxshadow"}

## 2. Abilita Dynamic DNS, opzionale {#2-enable-dynamic-dns-optional}

La configurazione di un server OpenVPN richiede in genere un **indirizzo IP pubblico statico**, che fornisce un endpoint fisso attraverso cui altri dispositivi possono accedere al server VPN.

Tuttavia, se non hai un indirizzo IP pubblico statico, ad esempio ne hai uno dinamico, potresti dover abilitare **Dynamic DNS (DDNS)** sul router GL.iNet. Questo consente una connettività persistente al server OpenVPN anche quando il tuo indirizzo IP pubblico cambia dinamicamente.

Segui i passaggi seguenti per abilitare Dynamic DNS.

1. Nel pannello di amministrazione web del router, vai su **APPLICATIONS** -> **Dynamic DNS**.

2. Attiva **Enable DDNS**, leggi e accetta i **Terms of Service & Privacy Policy**, poi fai clic su **Apply**.

    ![apply](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/dynamic-dns-click-apply.png){class="glboxshadow" width=600}

## 3. Scarica il file di configurazione {#3-download-configuration-file}

1. Nel pannello di amministrazione web del router, vai su **VPN** -> **OpenVPN Server**.

2. Fai clic su **Generate Configuration**.

3. Mantieni le impostazioni predefinite senza modificarle, poi fai clic su **Export Client Configuration**.

    ![click export](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/click-export-client-configuration.png){class="glboxshadow"}

4. Nella finestra pop-up, attiva l'interruttore **Use DDNS Domain** se hai configurato in precedenza **Dynamic DNS**.

5. Fai clic su **Download**, poi salva il file.

6. Nella parte superiore della pagina **OpenVPN Server**, fai clic su **Start**.

    ![click start](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/openvpn-server-click-start.png){class="glboxshadow"}

??? "(Opzionale) Per accedere alla rete locale del server VPN, abilita queste impostazioni:"

    **Per firmware v4.7 e precedenti**:

    1. Nella barra laterale sinistra, fai clic su **VPN** -> **VPN Dashboard**.

    2. Fai clic sull'icona Options.

    3. Attiva l'interruttore per **Remote Access LAN**.

    4. Fai clic su **Apply**.

        ![remote access lan](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/toggle-enable-remote-access-lan.png){class="glboxshadow"}

    **Per firmware v4.8 e successivi**:

    1. Nella barra laterale sinistra, fai clic su **VPN** -> **OpenVPN Server**.

    2. Fai clic su **Options** nell'angolo in alto a destra.

    3. Attiva l'interruttore per **Allow Remote Access to the LAN Subnet**.

    4. Fai clic su **Apply**.

        ![remote access lan](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/enable-remote-access-lan-4.9.png){class="glboxshadow"}

## 4. Connettiti al server OpenVPN {#4-connect-to-openvpn-server}

Per connetterti al server OpenVPN ti serve un client OpenVPN. Puoi configurarlo usando uno dei metodi seguenti:

??? "Metodo 1: app client OpenVPN di terze parti, usa questo metodo se non hai un router aggiuntivo che supporti la configurazione di un client OpenVPN"

    In questo tutorial useremo come esempio **OpenVPN Connect**, l'app ufficiale sviluppata da OpenVPN Inc.

    1. Su un altro dispositivo, collegati a una rete Wi-Fi diversa, oppure alla rete cellulare se stai usando un dispositivo mobile.

    2. Invia al dispositivo il file di configurazione scaricato in precedenza, ad esempio via email, poi scaricalo sul dispositivo.

    3. Scarica **OpenVPN Connect** per il sistema operativo del tuo dispositivo:

        * [Windows](https://openvpn.net/client/)
        * [Mac](https://openvpn.net/client/)
        * [Android](https://play.google.com/store/apps/details?id=net.openvpn.openvpn&hl=en&gl=US&pli=1)
        * [iOS](https://apps.apple.com/us/app/openvpn-connect-openvpn-app/id590379981)
        * [Linux](https://openvpn.net/client/)

    4. Nell'app, leggi termini e condizioni, poi seleziona **Agree**.

    5. Seleziona **Upload File**.

        ![upload file](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-upload-file.png){class="glboxshadow"}

    6. Seleziona **Browse**, poi seleziona il file di configurazione scaricato in precedenza.

    7. Seleziona **OK**.

        ![tap ok](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-ok.png){class="glboxshadow"}

    8. Seleziona **Connect** -> **OK** -> **Allow**.

        Vedrai la parola "Connected" nella parte superiore del profilo VPN.

        ![connected status](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/connected-status.png){class="glboxshadow"}

??? "Metodo 2: un router che supporta la configurazione di un client OpenVPN"

    Puoi usare qualsiasi router che supporti la configurazione manuale di un client OpenVPN. In questo tutorial useremo come esempio il router da viaggio GL.iNet [Beryl AX (GL-MT3000)](../user_guide/gl-mt3000/index.md){target="_blank"}.

    1. Connetti Beryl AX a una rete diversa da quella del server OpenVPN (ad esempio, l’hotspot di un telefono o un’altra rete Wi-Fi). Collega un computer o un dispositivo mobile a Beryl AX tramite Wi-Fi o Ethernet.

        In questo esempio usiamo un portatile.

    2. Nella barra degli indirizzi del browser del portatile, inserisci l’indirizzo IP di Beryl AX (ad esempio 192.168.8.1) e accedi con la password di amministratore.

    3. Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **OpenVPN** in alto a destra. Con il firmware v4.8 o precedente, vai a **VPN** -> **OpenVPN Client**. Poi fai clic su **Add Manually**.

        ![click add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload1.png){class="glboxshadow"}

    4. Assegna un nome al gruppo e carica il file di configurazione.

        ![select a file](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload2.png){class="glboxshadow"}

        Al termine del caricamento, fai clic su **Apply**.

        ![apply](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload3.png){class="glboxshadow"}

    5. Fai clic sui tre puntini e seleziona **Start** per stabilire la connessione.

        ![start client](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_start.png){class="glboxshadow"}

        Attendi circa un minuto. Se l’indicatore di stato diventa verde, la connessione VPN è attiva.

        ![ovpnclient connected](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_connected.png){class="glboxshadow"}

## 5. Verificare la connessione VPN {#5-verify-vpn-connection}

Apri un browser web e cerca il tuo indirizzo IP e la tua posizione. Se corrispondono all'IP e alla posizione del server VPN, invece che a quelli del tuo Internet service provider, allora la connessione VPN è riuscita.

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
