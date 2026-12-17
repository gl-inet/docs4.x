# So verbinden Sie NordVPN mit einer dedizierten IP auf GL.iNet-Routern {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

Dieser Artikel beschreibt die Schritte zum Einrichten einer NordVPN-Verbindung mit dedizierter IP auf GL.iNet-Routern.

Als Beispiel verwenden wir den Slate AX (GL-AXT1800). Je nach Firmware-Version können die Menüs leicht abweichen.

1. Melden Sie sich in Ihrem Nord-Konto an und prüfen Sie die Details der dedizierten IP.

    Wie unten gezeigt, lautet die zugewiesene IP **193.32.211.142** und der Server ist **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/de/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Gehen Sie zu [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} und suchen Sie die Konfigurationsdatei für **United Kingdom 1625**. Laden Sie die UDP- oder TCP-Konfigurationsdatei herunter.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/de/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Kehren Sie zur Seite Ihres Nord-Kontos zurück, gehen Sie zu **Manual Setup** und klicken Sie auf **Set up NordVPN Manually**, um Ihre **Service-Zugangsdaten** zu erhalten.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/de/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    Die Service-Zugangsdaten sehen wie folgt aus.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/de/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Melden Sie sich am Web-Admin-Panel Ihres Routers an. Gehen Sie zu **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **OpenVPN** aus. Bei Firmware v4.8 und früheren Versionen gehen Sie zu **VPN** -> **OpenVPN Client**. Klicken Sie dann auf **Add Manually**.

    ![Manuell hinzufügen](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. In der linken Seitenleiste wird automatisch eine Gruppe erstellt. Sie können der Gruppe einen aussagekräftigen Namen geben. Klicken Sie anschließend auf das Häkchen.

    Laden Sie die in Schritt 2 heruntergeladene Konfigurationsdatei hoch, geben Sie die Service-Zugangsdaten aus Schritt 3 ein und klicken Sie auf **Apply**.

    ![Konfigurationsdatei hochladen](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Klicken Sie rechts auf das Symbol mit den drei Punkten und anschließend auf **Start**, um die Verbindung herzustellen.

    ![Verbindung starten](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    Sie können auch zum **VPN Dashboard** gehen, die Konfigurationsdatei auswählen und Ihre VPN-Richtlinie festlegen, bevor Sie die Verbindung herstellen.

7. Sobald Ihr Router mit NordVPN verbunden ist, öffnen Sie einen Browser und rufen Sie [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} oder eine andere Website zur Abfrage Ihrer IP-Adresse auf. Wenn die angezeigte IP-Adresse mit Ihrer dedizierten IP-Adresse von NordVPN übereinstimmt, wurde die VPN-Verbindung erfolgreich hergestellt.

    ![IP-Adresse prüfen](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.