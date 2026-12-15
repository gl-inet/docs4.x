# Configurare WireGuard Client sui router GL.iNet {#set-up-wireguard-client-on-glinet-routers}

Questa pagina si applica al firmware v4.7 e alle versioni successive. Se il dispositivo utilizza una versione firmware diversa, usare il selettore seguente per passare alla guida corrispondente.

<div class="gl-link-select" data-label="Versione firmware" data-placeholder="Firmware v4.7 e versioni successive" markdown="1">

- [Firmware v4.6 e precedenti](wireguard_client_v4.6.md)

</div>

---

WireGuard® è una VPN estremamente semplice, veloce e moderna che utilizza crittografia all'avanguardia. Punta a essere più veloce, più semplice, più leggera e più utile di IPsec, evitando al tempo stesso una complessità eccessiva. In generale offre prestazioni nettamente migliori rispetto a OpenVPN.

Per configurare WireGuard client su un router GL.iNet, guarda questo video oppure fai riferimento ai passaggi riportati di seguito.

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. v4.7 / v4.8: **VPN** -> **WireGuard Client**

I router GL.iNet offrono il supporto WireGuard integrato per i seguenti provider VPN. Se hai un abbonamento attivo, seleziona il provider VPN di seguito per visualizzare le istruzioni.

* [Configurare AzireVPN](#set-up-azirevpn)
* [Configurare Hide.me](#set-up-hideme)
* [Configurare IPVanish](#set-up-ipvanish)
* [Configurare Mullvad](#set-up-mullvad)
* [Configurare NordVPN](#set-up-nordvpn)
* [Configurare PIA (Private Internet Access)](#set-up-pia-private-internet-access)
* [Configurare PureVPN](#set-up-purevpn)
* [Configurare Surfshark](#set-up-surfshark)
* [Configurare Windscribe](#set-up-windscribe)
* [Configurare X-VPN](#set-up-x-vpn)

Se usi un altro provider di servizi WireGuard, scarica un file di configurazione dal suo sito web e poi caricalo sul router per la connessione VPN.

* [Configurare manualmente WireGuard Client (per altri provider)](#set-up-wireguard-client-manually-for-other-providers)

## Configurare AzireVPN {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} è un servizio VPN orientato alla privacy che offre tunnel sicuri, moderni e robusti come WireGuard.

Guarda questo video per configurare AzireVPN sui router GL.iNet tramite pannello di amministrazione web o app mobile.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

Oppure segui i passaggi seguenti per configurare AzireVPN tramite pannello di amministrazione web.

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **AzireVPN**.

1. Inserisci il tuo **Username** e **Password** AzireVPN (ovvero le credenziali che usi per accedere ad AzireVPN), quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![azirevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![azirevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![azirevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

3. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![azirevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. Vai a rinnovare.

    Se fai clic su **Go Renew**, verrai reindirizzato al sito ufficiale per rinnovare l'abbonamento.

    ![azirevpn go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![azirevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![azirevpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account AzireVPN.

    ![azirevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Configurare Hide.me {#set-up-hideme}

[Official Website](https://hide.me/en/){target="_blank"}

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **Hide.me**.

1. Inserisci il tuo **Username** e **Password** Hide.me (ovvero le credenziali che usi per accedere a Hide.me), quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![hideme login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![hideme start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![hideme connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

3. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![hideme update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![hide.me delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![hideme edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account Hide.me.

    ![hide.me logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## Configurare IPVanish {#set-up-ipvanish}

[Official Website](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **IPVanish**.

1. Inserisci il tuo **Username** e **Password** IPVanish (ovvero le credenziali che usi per accedere a IPVanish), quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![ipvanish login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. Seleziona i server.

    Seleziona il server o i server a cui vuoi connetterti, quindi fai clic su **Apply**.

    ![ipvanish select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![ipvanish start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![ipvanish connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

4. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![ipvanish update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![ipvanish delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![ipvanish edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account IPVanish.

    ![ipvanish logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Configurare Mullvad {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"} è un servizio VPN che aiuta a mantenere private la tua attività online, la tua identità e la tua posizione.

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **Mullvad**.

1. Inserisci il tuo **Account** Mullvad (numero a 16 cifre), quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![mullvad login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. Seleziona i server.

    Seleziona il server o i server a cui vuoi connetterti, quindi fai clic su **Apply**.

    ![mullvad select server](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![mullvad start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![mullvad connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

4. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![mullvad update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. Vai a rinnovare.

    Se fai clic su **Go Renew**, verrai reindirizzato al sito ufficiale per rinnovare l'abbonamento.

    ![mullvad go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![mullvad delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![mullvad edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account Mullvad.

    ![mullvad logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## Configurare NordVPN {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"} è un servizio VPN online che combina velocità e sicurezza.

1. Fai clic [qui](https://my.nordaccount.com/){target="_blank"} per accedere con il tuo account web NordVPN.

    ![nordvpn](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}

    Dopo aver effettuato l'accesso alla dashboard Nord, fai clic su **NordVPN** nel menu a sinistra, individua la sezione **Access Token**, quindi fai clic su **Get Access token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    Nella pagina successiva, fai clic su **Generate new token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    Nella finestra pop-up, seleziona la data di scadenza del token, quindi fai clic su **Generate token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    A questo punto verrà mostrato il token di accesso. Copialo per usarlo più tardi.

    **Nota**: il token di accesso viene mostrato una sola volta. Assicurati di copiarlo e usarlo subito. Dopo aver chiuso questa finestra, il token non sarà più visibile. Se non lo salvi, dovrai generarne uno nuovo.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **NordVPN**.

    Inserisci **Token**, quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![nordvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. Seleziona i server.

    Seleziona il server o i server a cui vuoi connetterti, quindi fai clic su **Apply**.

    ![nordvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![nordvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![nordvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

5. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![nordvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![nordvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi aggiornare il token NordVPN.

    ![nordvpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account NordVPN.

    ![nordvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## Configurare PIA (Private Internet Access) {#set-up-pia-private-internet-access}

[Official Website](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **PIA**.

1. Inserisci il tuo **Username** e **Password** PIA (ovvero le credenziali che usi per accedere a PIA), quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![pia login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. Seleziona i server.

    Seleziona il server o i server a cui vuoi connetterti, quindi fai clic su **Apply**.

    ![pia select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![pia start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![pia connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

4. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![pia update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![pia delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![pia edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account PIA.

    ![pia logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## Configurare PureVPN {#set-up-purevpn}

[Official Website](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[Prova gratuita di 15 giorni di PureVPN](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. Fai clic [qui](https://www.purevpn.com/){target="_blank"} per accedere alla dashboard di PureVPN.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}

    Dopo aver effettuato l'accesso, fai clic su **Subscriptions** nel menu a sinistra, scorri fino in fondo per trovare le tue **credenziali**. Copia il nome utente e la password per usarli in seguito.

    ![purevpn credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **PureVPN**.

    Inserisci il **Username** e la **Password** copiati, quindi fai clic su **Save and Continue**.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    Verranno generati tutti i file di configurazione disponibili.

    ![purevpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![purevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![purevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

4. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![purevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![purevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![purevpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account PureVPN.

    ![purevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Configurare Surfshark {#set-up-surfshark}

[Official Website](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **Surfshark**.

1. Inserisci il tuo **Username** e **Password** Surfshark (ovvero le credenziali che usi per accedere a Surfshark), quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![surfshark login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. Seleziona i server.

    Seleziona il server o i server a cui vuoi connetterti, quindi fai clic su **Apply**.

    ![surfshark select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![surfshark start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![surfshark connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

4. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![surfshark update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. Aggiorna la chiave pubblica.

    Se non riesci a connetterti al server VPN, fai clic su **Refresh** per aggiornare la chiave pubblica.

    ![surfshark refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![surfshark delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![surfshark edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account Surfshark.

    ![surfshark logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Configurare Windscribe {#set-up-windscribe}

[Official Website](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **Windscribe**.

1. Inserisci il tuo **Username** e **Password** Windscribe (ovvero le credenziali che usi per accedere a Windscribe), quindi fai clic su **Save and Continue**. Verranno generati i file di configurazione per ciascun server.

    ![windscribe login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. Seleziona i server.

    Seleziona il server o i server a cui vuoi connetterti, quindi fai clic su **Apply**.

    ![windscribe select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    Riceverai poi un elenco di file di configurazione corrispondenti ai server selezionati.

    ![windscribe config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![windscribe start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    ![windscribe connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

4. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili, evitando errori di connessione dovuti a manutenzione o dismissione dei server.

    ![windscribe update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. Aggiorna la chiave pubblica.

    Se non riesci a connetterti al server VPN, fai clic su **Refresh** per aggiornare la chiave pubblica.

    ![windscribe refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. Elimina configurazioni

    Fai clic sull’ingranaggio a destra e seleziona **Delete Configurations**. Seleziona alcuni o tutti i file di configurazione e fai clic su **Delete**.

    ![windscribe delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. Modifica credenziali

    Fai clic sull’ingranaggio a destra e seleziona **Modify Authentication Information**. Qui puoi modificare le credenziali di accesso.

    ![windscribe edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. Disconnetti account

    Fai clic sull’ingranaggio a destra e seleziona **Logout**. In questo modo esci dall’account Windscribe.

    ![windscribe logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## Configurare X-VPN {#set-up-x-vpn}

[Sito ufficiale](https://xvpn.io/){target="_blank"}

**Note**: X-VPN è integrato nei router GL.iNet a partire dal firmware v4.11.

1. Per prima cosa, ottieni il token X-VPN dal sito ufficiale.

    Fai clic [qui](https://xvpn.io/login){target="_blank"} per accedere al tuo account web X-VPN.

    ![xvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    Dopo l'accesso, fai clic su **Settings** nel menu a sinistra. Trova **Login Token** e fai clic su **Generate**.

    ![xvpn settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    La pagina genera un token valido per 15 minuti. Copia il token per usarlo in seguito.

    ![xvpn generate token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. Poi fai clic su **X-VPN**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    Inserisci il token e fai clic su **Save and Continue**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. Seleziona i server a cui vuoi connetterti e fai clic su **Apply**.

    ![xvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    Verrà visualizzato l'elenco dei file di configurazione corrispondenti ai server selezionati.

    ![xvpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. Avvia una connessione.

    Fai clic sui tre puntini accanto al server desiderato e seleziona **Start** per connetterti.

    ![xvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    Una volta connesso, accanto al file di configurazione comparirà un punto verde.

    ![xvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    Puoi anche controllare i dettagli della connessione VPN, creare e gestire tunnel VPN e criteri nella **VPN Dashboard**.

5. Aggiorna i server.

    Puoi fare clic su **Update Servers** per ottenere l'elenco più recente dei server disponibili ed evitare errori di connessione causati da manutenzione o arresto dei server.

    ![xvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. Rinnova.

    Facendo clic su **Go Renew**, verrai reindirizzato al sito ufficiale per rinnovare l'abbonamento.

    ![xvpn renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. Elimina le configurazioni.

    Fai clic sull'icona a forma di ingranaggio a destra e seleziona **Delete Configurations** per eliminare file di configurazione specifici o tutti i file con un solo clic.

    ![xvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. Modifica le informazioni di autenticazione.

    Fai clic sull'icona a forma di ingranaggio a destra e seleziona **Modify Authentication Information** per modificare il token di accesso se necessario.

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. Esci.

    Fai clic sull'icona a forma di ingranaggio a destra e seleziona **Logout** per uscire, se necessario. Verranno eliminati le credenziali dell'account, la chiave pubblica associata, la chiave privata e i file di configurazione memorizzati sul router. Procedi con cautela.

    ![xvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## Configurare manualmente WireGuard Client (per altri provider) {#set-up-wireguard-client-manually-for-other-providers}

Se usi un altro provider di servizi WireGuard, scarica un file di configurazione dal suo sito web, quindi segui i passaggi seguenti per configurare WireGuard Client. Se non sai come scaricare i file di configurazione, fai riferimento a [questa guida](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md) oppure contatta il relativo supporto.

Nel pannello di amministrazione web, vai a **VPN** -> **VPN Client Profile** e seleziona la scheda **WireGuard** in alto a destra. v4.7 / v4.8: **VPN** -> **WireGuard Client**

1. Fai clic su **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. Verrà creato un gruppo nella barra laterale sinistra.

    ![add a new group](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. Imposta un nome descrittivo per il gruppo, ad esempio azirevpn. Poi carica un file di configurazione, formati supportati: zip, tar, gz, conf, txt, oppure aggiungi manualmente i dettagli della configurazione, in formato testo.

    ![set the new group name](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **Upload a configuration file**.

        Fai clic sull'area di caricamento per caricare il file di configurazione WireGuard, quindi fai clic su **Apply**.

        ![upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![after upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **Manually add configuration**.

        Fai clic su **Manually Add Configuration** nella parte inferiore dell'area di caricamento.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        Imposta un nome descrittivo e incolla la configurazione nella casella di testo. Poi fai clic su **Apply**.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Text Mode)</small>

        Se vuoi verificare ogni voce, puoi passare alla Item mode e controllare i dettagli della configurazione. Poi fai clic su **Apply**.

        ![add wireguard by item mode](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Item Mode)</small>

4. Fai clic sull'icona con tre puntini sulla destra per avviare la connessione.

    ![start the profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    Una volta connesso, comparirà un punto verde accanto al file di configurazione.

    Puoi anche controllare i dettagli della connessione VPN nella pagina **VPN Dashboard**.

## Configurare WireGuard Client tramite app mobile {#set-up-wireguard-client-via-mobile-app}

Puoi anche configurare un client WireGuard tramite [app mobile](https://www.gl-inet.com/app/#download-app-glinet).

L'app mobile integra alcuni provider di servizi WireGuard, come AzireVPN, Mullvad VPN, OVPN, StrongVPN e PIA VPN. Puoi configurare facilmente un client WireGuard inserendo le credenziali di accesso del servizio WireGuard a cui sei abbonato.

Installa l'app e segui le istruzioni mostrate sullo schermo per completare la configurazione in base alle tue esigenze.

## Configurare WireGuard Server su router GL.iNet {#set-up-wireguard-server-on-glinet-router}

Non vuoi abbonarti a servizi VPN di terze parti? Puoi acquistare due router GL.iNet: impostarne uno come server WireGuard e l'altro come client WireGuard.

Questo scenario è particolarmente adatto quando il tuo ISP domestico fornisce un IP pubblico e vuoi collegarti alla rete di casa tramite VPN quando sei fuori casa, per garantire sicurezza e accesso alle risorse della rete interna. In questo modo elimini costi e complicazioni dovuti ad abbonamenti continui a servizi VPN commerciali.

Per la configurazione di WireGuard server, consulta [qui](wireguard_server.md).

---

WireGuard® è un marchio registrato di Jason A.Donenfeld.

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
