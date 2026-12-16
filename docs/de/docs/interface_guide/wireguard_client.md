# WireGuard-Client auf GL.iNet-Routern einrichten {#set-up-wireguard-client-on-glinet-routers}

Diese Seite gilt ab Firmware v4.7. Falls auf Ihrem Gerät eine andere Firmwareversion installiert ist, wählen Sie unten die passende Anleitung aus.

<div class="gl-link-select" data-label="Firmwareversion" data-placeholder="Firmware v4.7 und neuer" markdown="1">

- [Firmware v4.6 und früher](wireguard_client_v4.6.md)

</div>

---

WireGuard® ist ein äußerst einfaches und dennoch schnelles, modernes VPN, das modernste Kryptografie verwendet. Es wurde entwickelt, um schneller, einfacher, schlanker und nützlicher als IPsec zu sein, ohne den üblichen großen Aufwand zu verursachen. Zudem bietet es eine deutlich höhere Leistung als OpenVPN.

Um den WireGuard-Client auf einem GL.iNet-Router einzurichten, sehen Sie sich dieses Video an oder folgen Sie den nachstehenden Schritten.

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. v4.7 / v4.8: **VPN** -> **WireGuard Client**

GL.iNet-Router bieten integrierte WireGuard-Unterstützung für die folgenden VPN-Anbieter. Wählen Sie unten Ihren VPN-Anbieter aus, um bei einem aktiven Abonnement die Anleitung aufzurufen.

* [AzireVPN einrichten](#set-up-azirevpn)
* [Hide.me einrichten](#set-up-hideme)
* [IPVanish einrichten](#set-up-ipvanish)
* [Mullvad einrichten](#set-up-mullvad)
* [NordVPN einrichten](#set-up-nordvpn)
* [PIA (Private Internet Access) einrichten](#set-up-pia-private-internet-access)
* [PureVPN einrichten](#set-up-purevpn)
* [Surfshark einrichten](#set-up-surfshark)
* [Windscribe einrichten](#set-up-windscribe)
* [X-VPN einrichten](#set-up-x-vpn)

Wenn Sie einen anderen WireGuard-Dienstanbieter abonniert haben, laden Sie eine Konfigurationsdatei von dessen Website herunter und laden Sie diese anschließend für die VPN-Verbindung auf Ihren Router hoch.

* [WireGuard-Client manuell einrichten (andere Anbieter)](#set-up-wireguard-client-manually-for-other-providers)

## AzireVPN einrichten {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} ist ein datenschutzorientierter VPN-Dienst, der sichere, moderne und robuste Tunnel wie WireGuard bereitstellt.

Sehen Sie sich dieses Video an, um AzireVPN auf GL.iNet-Routern über das webbasierte Admin Panel oder die GL.iNet App einzurichten.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

Oder folgen Sie den nachstehenden Schritten, um AzireVPN über das webbasierte Admin Panel einzurichten.

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **AzireVPN**.

1. Geben Sie Ihren AzireVPN-**Username** und Ihr **Password** ein (also die Anmeldedaten, mit denen Sie sich bei AzireVPN anmelden) und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![azirevpn login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![azirevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![azirevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

3. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![azirevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. Verlängern.

    Wenn Sie auf **Go Renew** klicken, werden Sie zur offiziellen Website weitergeleitet, um Ihr Abonnement zu verlängern.

    ![azirevpn go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![azirevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![azirevpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei AzireVPN ab.

    ![azirevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Hide.me einrichten {#set-up-hideme}

[Offizielle Website](https://hide.me/en/){target="_blank"}

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **Hide.me**.

1. Geben Sie Ihren Hide.me-**Username** und Ihr **Password** ein (also die Anmeldedaten, mit denen Sie sich bei Hide.me anmelden) und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![hideme login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![hideme start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![hideme connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

3. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![hideme update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![hide.me delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![hideme edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei Hide.me ab.

    ![hide.me logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## IPVanish einrichten {#set-up-ipvanish}

[Offizielle Website](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **IPVanish**.

1. Geben Sie Ihren IPVanish-**Username** und Ihr **Password** ein (also die Anmeldedaten, mit denen Sie sich bei IPVanish anmelden) und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![ipvanish login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. Server auswählen.

    Wählen Sie die Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**.

    ![ipvanish select servers](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![ipvanish start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![ipvanish connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

4. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![ipvanish update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![ipvanish delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![ipvanish edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei IPVanish ab.

    ![ipvanish logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Mullvad einrichten {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"} ist ein VPN-Dienst, der Ihre Online-Aktivitäten, Ihre Identität und Ihren Standort privat hält.

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **Mullvad**.

1. Geben Sie Ihren Mullvad-**Account** (16-stellige Nummer) ein und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![mullvad login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. Server auswählen.

    Wählen Sie die Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**.

    ![mullvad select server](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![mullvad start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![mullvad connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

4. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![mullvad update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. Verlängern.

    Wenn Sie auf **Go Renew** klicken, werden Sie zur offiziellen Website weitergeleitet, um Ihr Abonnement zu verlängern.

    ![mullvad go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![mullvad delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![mullvad edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei Mullvad ab.

    ![mullvad logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## NordVPN einrichten {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"} ist ein Online-VPN-Dienst, der Geschwindigkeit und Sicherheit kombiniert.

1. Klicken Sie [hier](https://my.nordaccount.com/){target="_blank"}, um sich mit Ihrem NordVPN-Webkonto anzumelden.

    ![nordvpn](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}

    Klicken Sie nach der Anmeldung im Nord Dashboard im linken Menü auf **NordVPN**, suchen Sie den Abschnitt **Access Token** und klicken Sie dann auf **Get Access token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    Klicken Sie auf der nächsten Seite auf **Generate new token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    Wählen Sie im Pop-up-Fenster das Ablaufdatum des Tokens aus und klicken Sie dann auf **Generate token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    Anschließend wird Ihnen das Access Token angezeigt. Kopieren Sie das Token für die spätere Verwendung.

    **Hinweis**: Das Access Token wird nur einmal angezeigt. Stellen Sie sicher, dass Sie es jetzt kopieren und verwenden. Nach dem Schließen dieses Fensters ist das Token nicht mehr sichtbar. Wenn Sie es nicht speichern, müssen Sie ein neues Token generieren.

    ![nordvpn token](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **NordVPN**.

    Geben Sie **Token** ein und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![nordvpn login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. Server auswählen.

    Wählen Sie die Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**.

    ![nordvpn select servers](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![nordvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![nordvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

5. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![nordvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![nordvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihr NordVPN-Token aktualisieren.

    ![nordvpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei NordVPN ab.

    ![nordvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## PIA (Private Internet Access) einrichten {#set-up-pia-private-internet-access}

[Offizielle Website](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **PIA**.

1. Geben Sie Ihren PIA-**Username** und Ihr **Password** ein (also die Anmeldedaten, mit denen Sie sich bei PIA anmelden) und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![pia login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. Server auswählen.

    Wählen Sie die Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**.

    ![pia select servers](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![pia start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![pia connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

4. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![pia update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![pia delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![pia edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei PIA ab.

    ![pia logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## PureVPN einrichten {#set-up-purevpn}

[Offizielle Website](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[PureVPN 15 Tage kostenlos testen](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. Klicken Sie [hier](https://www.purevpn.com/){target="_blank"}, um sich in Ihrem PureVPN-Dashboard anzumelden.

    ![purevpn login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}

    Klicken Sie nach der Anmeldung im linken Menü auf **Subscriptions**, scrollen Sie nach unten, um Ihre **credentials** zu finden. Kopieren Sie Benutzernamen und Passwort für die spätere Verwendung.

    ![purevpn credentials](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **PureVPN**.

    Geben Sie den kopierten **Username** und das kopierte **Password** ein und klicken Sie dann auf **Save and Continue**.

    ![purevpn login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    Dadurch werden alle verfügbaren Konfigurationsdateien erstellt.

    ![purevpn config files](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![purevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![purevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

4. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![purevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![purevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![purevpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei PureVPN ab.

    ![purevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Surfshark einrichten {#set-up-surfshark}

[Offizielle Website](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **Surfshark**.

1. Geben Sie Ihren Surfshark-**Username** und Ihr **Password** ein (also die Anmeldedaten, mit denen Sie sich bei Surfshark anmelden) und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![surfshark login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. Server auswählen.

    Wählen Sie die Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**.

    ![surfshark select servers](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![surfshark start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![surfshark connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

4. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![surfshark update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. Aktualisieren.

    Wenn die Verbindung zum VPN-Server fehlschlägt, klicken Sie auf **Refresh**, um den öffentlichen Schlüssel zu aktualisieren.

    ![surfshark refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![surfshark delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![surfshark edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei Surfshark ab.

    ![surfshark logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Windscribe einrichten {#set-up-windscribe}

[Offizielle Website](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **Windscribe**.

1. Geben Sie Ihren Windscribe-**Username** und Ihr **Password** ein (also die Anmeldedaten, mit denen Sie sich bei Windscribe anmelden) und klicken Sie dann auf **Save and Continue**. Dadurch werden Konfigurationsdateien für jeden Server erstellt.

    ![windscribe login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. Server auswählen.

    Wählen Sie die Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**.

    ![windscribe select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    Anschließend erhalten Sie eine Liste mit Konfigurationsdateien, die den ausgewählten Servern entsprechen.

    ![windscribe config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![windscribe start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    ![windscribe connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

4. Server aktualisieren.

    Sie können auf **Update Servers** klicken, um die aktuelle Liste verfügbarer Server abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltung zu vermeiden.

    ![windscribe update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. Aktualisieren.

    Wenn die Verbindung zum VPN-Server fehlschlägt, klicken Sie auf **Refresh**, um den öffentlichen Schlüssel zu aktualisieren.

    ![windscribe refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. Konfigurationen löschen

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Delete Configurations**. Wählen Sie einzelne oder alle Konfigurationsdateien aus und klicken Sie auf **Delete**.

    ![windscribe delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. Anmeldedaten ändern

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Modify Authentication Information**. Hier können Sie Ihre Anmeldedaten bearbeiten.

    ![windscribe edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. Abmelden

    Klicken Sie rechts auf das Zahnrad und wählen Sie **Logout**. Damit melden Sie sich bei Windscribe ab.

    ![windscribe logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## X-VPN einrichten {#set-up-x-vpn}

[Offizielle Website](https://xvpn.io/){target="_blank"}

**Note**: X-VPN ist ab Firmware v4.11 in GL.iNet-Router integriert.

1. Rufen Sie zuerst auf der offiziellen Website Ihr X-VPN-Token ab.

    Klicken Sie [hier](https://xvpn.io/login){target="_blank"}, um sich bei Ihrem X-VPN-Webkonto anzumelden.

    ![xvpn login](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    Klicken Sie nach der Anmeldung im linken Menü auf **Settings**. Suchen Sie **Login Token** und klicken Sie auf **Generate**.

    ![xvpn settings](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    Die Seite erzeugt ein Token, das 15 Minuten gültig ist. Kopieren Sie das Token für die spätere Verwendung.

    ![xvpn generate token](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. Klicken Sie dann auf **X-VPN**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    Geben Sie das Token ein und klicken Sie auf **Save and Continue**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. Wählen Sie die Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**.

    ![xvpn select servers](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    Anschließend erhalten Sie eine Liste der Konfigurationsdateien für die ausgewählten Server.

    ![xvpn config files](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. Starten Sie eine Verbindung.

    Klicken Sie neben dem gewünschten Server auf die drei Punkte und wählen Sie **Start**, um die Verbindung herzustellen.

    ![xvpn start](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint ein grüner Punkt neben der Konfigurationsdatei.

    ![xvpn connected](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    Sie können die VPN-Verbindungsdetails auch im **VPN Dashboard** prüfen sowie VPN-Tunnel und Richtlinien erstellen und verwalten.

5. Server aktualisieren.

    Klicken Sie auf **Update Servers**, um die neueste verfügbare Serverliste abzurufen und Verbindungsfehler durch Serverwartung oder Abschaltungen zu vermeiden.

    ![xvpn update servers](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. Abo verlängern.

    Wenn Sie auf **Go Renew** klicken, werden Sie zur offiziellen Website weitergeleitet, um Ihr Abonnement zu verlängern.

    ![xvpn renew](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. Konfigurationen löschen.

    Klicken Sie rechts auf das Zahnradsymbol und wählen Sie **Delete Configurations**, um bestimmte oder alle Konfigurationsdateien mit einem Klick zu löschen.

    ![xvpn delete](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. Authentifizierungsinformationen ändern.

    Klicken Sie rechts auf das Zahnradsymbol und wählen Sie **Modify Authentication Information**, um Ihr Login-Token bei Bedarf zu bearbeiten.

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. Abmelden.

    Klicken Sie rechts auf das Zahnradsymbol und wählen Sie **Logout**, um sich bei Bedarf abzumelden. Dadurch werden die auf dem Router gespeicherten Kontodaten, der zugehörige öffentliche Schlüssel, der private Schlüssel und die Konfigurationsdateien gelöscht. Gehen Sie mit Vorsicht vor.

    ![xvpn logout](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## WireGuard-Client manuell einrichten (andere Anbieter) {#set-up-wireguard-client-manually-for-other-providers}

Wenn Sie einen anderen WireGuard-Dienstanbieter abonniert haben, laden Sie eine Konfigurationsdatei von dessen Website herunter und folgen Sie dann den untenstehenden Schritten, um den WireGuard-Client einzurichten. Falls Sie nicht wissen, wie Sie die Konfigurationsdateien herunterladen, lesen Sie bitte [diese Anleitung](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md) oder wenden Sie sich an den Support des Anbieters.

Öffnen Sie im Web-Admin-Panel **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **WireGuard**. v4.7 / v4.8: **VPN** -> **WireGuard Client**

1. Klicken Sie auf **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. Dadurch wird in der linken Seitenleiste eine Gruppe erstellt.

    ![add a new group](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. Legen Sie einen aussagekräftigen Namen für die Gruppe fest (z. B. azirevpn). Laden Sie dann eine Konfigurationsdatei hoch (unterstützte Formate: zip, tar, gz, conf, txt) oder fügen Sie die Konfigurationsdetails manuell hinzu (in Textform).

    ![set the new group name](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **Eine Konfigurationsdatei hochladen**.

        Klicken Sie in den Upload-Bereich, um Ihre WireGuard-Konfigurationsdatei hochzuladen, und klicken Sie anschließend auf **Apply**.

        ![upload profile](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![after upload profile](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **Konfiguration manuell hinzufügen**.

        Klicken Sie unten im Upload-Bereich auf **Manually Add Configuration**.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        Legen Sie einen aussagekräftigen Namen fest und fügen Sie die Konfiguration in das Textfeld ein. Klicken Sie dann auf **Apply**.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Text Mode)</small>

        Wenn Sie jeden Eintrag einzeln prüfen möchten, können Sie in den **Item mode** wechseln und die Konfigurationsdetails kontrollieren. Klicken Sie danach auf **Apply**.

        ![add wireguard by item mode](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Item Mode)</small>

4. Klicken Sie rechts auf das Symbol mit den drei Punkten, um die Verbindung zu starten.

    ![start the profile](https://static.gl-inet.com/docs/router/de/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    Nach erfolgreicher Verbindung erscheint neben der Konfigurationsdatei ein grüner Punkt.

    Sie können die Details der VPN-Verbindung auch im **VPN Dashboard** prüfen.

## WireGuard-Client über die mobile App einrichten {#set-up-wireguard-client-via-mobile-app}

Sie können einen WireGuard-Client auch über die [mobile App](https://www.gl-inet.com/app/#download-app-glinet) einrichten.

Die mobile App integriert einige WireGuard-Dienstanbieter wie AzireVPN, Mullvad VPN, OVPN, StrongVPN und PIA VPN. Sie können einen WireGuard-Client einfach einrichten, indem Sie die Anmeldedaten des von Ihnen abonnierten WireGuard-Dienstes eingeben.

Installieren Sie die App und folgen Sie den Anweisungen auf dem Bildschirm, um die Einrichtung nach Bedarf durchzuführen.

## WireGuard-Server auf GL.iNet-Routern einrichten {#set-up-wireguard-server-on-glinet-router}

Wenn Sie kein Abonnement bei VPN-Diensten von Drittanbietern abschließen möchten, können Sie stattdessen zwei GL.iNet-Router einsetzen – einen als WireGuard-Server und den anderen als WireGuard-Client.

Das eignet sich besonders für Szenarien, in denen der ISP Ihres Heimnetzwerks eine öffentliche IP bereitstellt und Sie unterwegs per VPN eine Verbindung zu Ihrem Heimnetzwerk herstellen möchten, um Sicherheit zu gewährleisten und auf interne Netzwerkressourcen zuzugreifen. Dadurch entfallen die laufenden Kosten und der Aufwand eines dauerhaften Abonnements kommerzieller VPN-Dienste.

Für die Einrichtung des WireGuard-Servers lesen Sie bitte [hier](wireguard_server.md).

---

WireGuard® ist eine eingetragene Marke von Jason A.Donenfeld.

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
