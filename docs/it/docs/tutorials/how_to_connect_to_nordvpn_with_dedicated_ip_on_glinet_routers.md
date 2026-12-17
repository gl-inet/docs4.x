# Come connettersi a NordVPN con un IP dedicato sui router GL.iNet? {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

Questo articolo spiega come configurare una connessione NordVPN con un IP dedicato sui router GL.iNet.

Nei passaggi seguenti usiamo Slate AX (GL-AXT1800) come esempio. I menu possono variare leggermente in base alla versione del firmware.

1. Accedi al tuo account Nord e controlla i dettagli dell'IP dedicato.

    Nell'esempio seguente, l'IP assegnato è **193.32.211.142** e il server è **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Vai su [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} e cerca il file di configurazione per **United Kingdom 1625**. Scarica il file di configurazione UDP o TCP.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Torna alla pagina del tuo account Nord, vai su **Manual Setup** e fai clic su **Set up NordVPN Manually** per ottenere le **credenziali del servizio**.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    La schermata seguente mostra le credenziali del servizio.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Accedi al pannello di amministrazione web del router. Vai su **VPN** -> **VPN Client Profile** e seleziona la scheda **OpenVPN** in alto a destra. Se usi il firmware v4.8 o una versione precedente, vai su **VPN** -> **OpenVPN Client**. Poi fai clic su **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. Nella barra laterale sinistra viene creato automaticamente un gruppo. Puoi assegnare al gruppo un nome descrittivo e poi fare clic sul segno di spunta.

    Carica il file di configurazione scaricato al passaggio 2, inserisci le credenziali del servizio ottenute al passaggio 3 e fai clic su **Apply**.

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Fai clic sull'icona con i tre puntini a destra, quindi fai clic su **Start** per avviare una connessione.

    ![Avvio della connessione](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    Puoi anche andare su **VPN Dashboard**, selezionare il file di configurazione e impostare i criteri VPN prima di stabilire una connessione.

7. Una volta che il router si connette a NordVPN, apri un browser e visita [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} o un altro sito per verificare il tuo indirizzo IP. Se il tuo IP attuale corrisponde all'IP dedicato di NordVPN, la connessione VPN è riuscita.

    ![Verifica dell'indirizzo IP](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
