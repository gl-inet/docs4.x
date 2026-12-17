# Come configurare OpenVPN client sui router GL.iNet {#how-to-set-up-openvpn-client-on-glinet-routers}

Questo tutorial mostra come configurare un client OpenVPN sui router GL.iNet.

Guarda questo video oppure fai riferimento ai passaggi riportati di seguito.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Prima di iniziare, assicurati di avere un abbonamento attivo con un provider di servizi VPN che supporti la configurazione manuale di OpenVPN. Se non sai come ottenere il file di configurazione, consulta [questa guida](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) o contatta il servizio di assistenza del provider.

Di seguito trovi i passaggi per configurare un client OpenVPN tramite il pannello di amministrazione web del router.

1. Accedi al router.

    Apri un browser web e accedi al pannello di amministrazione web del router (indirizzo IP predefinito 192.168.8.1). Accedi con la password di amministratore.

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Vai su **VPN** -> **VPN Client Profile** e seleziona la scheda **OpenVPN** in alto a destra. Se usi il firmware v4.8 o una versione precedente, vai su **VPN** -> **OpenVPN Client**.

    Se hai un abbonamento a NordVPN, fai clic su **NordVPN** per accedere. In caso contrario, fai clic su **Add Manually** per caricare i file di configurazione OpenVPN.

    ![openvpn client initial](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Segui le istruzioni relative al provider di servizi VPN con cui hai sottoscritto un abbonamento.

    ??? "NordVPN"

        1. Fai clic su **NordVPN**.

            ![nordvpn 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Inserisci le credenziali del servizio e fai clic su **Save and Continue**.

            Nota: usa le credenziali del servizio ottenute dalla sezione NordVPN Dashboard del sito di NordVPN. Non usare l'indirizzo e-mail e la password del tuo account.

            ![nordvpn 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Seleziona le località dei server VPN a cui vuoi connetterti e fai clic su **Apply**. Verrà visualizzato l'elenco dei file di configurazione.

            ![nordvpn 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Seleziona il server VPN a cui vuoi connetterti, fai clic sull'icona con i tre puntini a destra e seleziona **Start**.

            ![nordvpn 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Altri provider di servizi OpenVPN"

        1. Fai clic su **Add Manually**.

            ![add manually 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. Nella barra laterale sinistra viene creato automaticamente un gruppo. Assegna al gruppo un nome descrittivo e fai clic sul segno di spunta.

            ![add manually 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Assicurati di aver scaricato il file di configurazione fornito dal tuo provider di servizi VPN e di aver ottenuto le eventuali credenziali. Se non sai come ottenere il file di configurazione, consulta [questa guida](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) o contatta il servizio di assistenza del provider.

        4. Carica il file di configurazione scaricato. Se richiesto, inserisci le credenziali, quindi fai clic su **Apply**.

            ![add manually 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Fai clic sull'icona con i tre puntini a destra e poi su **Start** per avviare la connessione.

            ![add manually 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Verifica la connessione VPN.

    Apri un browser web e verifica il tuo indirizzo IP e la tua posizione. Se l'indirizzo IP e la posizione corrispondono a quelli del server VPN anziché a quelli del tuo provider Internet, la connessione VPN è riuscita.

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
