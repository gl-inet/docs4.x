# So richten Sie einen OpenVPN-Client auf GL.iNet-Routern ein {#how-to-set-up-openvpn-client-on-glinet-routers}

In diesem Tutorial erfahren Sie, wie Sie einen OpenVPN-Client auf GL.iNet-Routern einrichten.

Sehen Sie sich dieses Video an oder folgen Sie den untenstehenden Schritten.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Bevor Sie beginnen, stellen Sie sicher, dass Sie ein aktives Abonnement bei einem VPN-Dienstanbieter haben, der die manuelle OpenVPN-Konfiguration unterstützt. Falls Sie nicht wissen, wie Sie die Konfigurationsdatei erhalten, lesen Sie [diese Anleitung](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) oder wenden Sie sich an den Support Ihres VPN-Anbieters.

Im Folgenden finden Sie die Schritte zum Einrichten eines OpenVPN-Clients über das Web-Admin-Panel des Routers.

1. Melden Sie sich am Router an.

    Öffnen Sie einen Webbrowser und rufen Sie das Web-Admin-Panel des Routers auf (Standard-IP: 192.168.8.1). Melden Sie sich mit Ihrem Admin-Passwort an.

    ![log in](https://static.gl-inet.com/docs/router/de/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Gehen Sie zu **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **OpenVPN** aus. Bei Firmware v4.8 und früheren Versionen gehen Sie zu **VPN** -> **OpenVPN Client**.

    Wenn Sie ein NordVPN-Abonnement haben, klicken Sie zur Anmeldung auf **NordVPN**. Andernfalls klicken Sie auf **Add Manually**, um die OpenVPN-Konfigurationsdateien hochzuladen.

    ![Startansicht des OpenVPN-Clients](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Wählen Sie den Abschnitt aus, der zu dem von Ihnen verwendeten VPN-Dienstanbieter passt.

    ??? "NordVPN"

        1. Klicken Sie auf **NordVPN**.

            ![NordVPN 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Geben Sie Ihre Service-Zugangsdaten ein und klicken Sie auf **Save and Continue**.

            Hinweis: Verwenden Sie die Service-Zugangsdaten aus Ihrem NordVPN Dashboard auf der NordVPN-Website. Verwenden Sie dafür weder die E-Mail-Adresse noch das Passwort Ihres Kontos.

            ![NordVPN 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Wählen Sie die Standorte der VPN-Server aus, mit denen Sie sich verbinden möchten, und klicken Sie auf **Apply**. Anschließend wird eine Liste der Konfigurationsdateien angezeigt.

            ![NordVPN 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Wählen Sie den gewünschten VPN-Server aus, klicken Sie rechts auf das Symbol mit den drei Punkten und wählen Sie **Start** aus.

            ![NordVPN 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Andere OpenVPN-Anbieter"

        1. Klicken Sie auf **Add Manually**.

            ![Manuell hinzufügen 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. In der linken Seitenleiste wird automatisch eine Gruppe erstellt. Geben Sie der Gruppe einen aussagekräftigen Namen und klicken Sie auf das Häkchen.

            ![Manuell hinzufügen 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Stellen Sie sicher, dass Sie die Konfigurationsdatei Ihres VPN-Anbieters und gegebenenfalls die Zugangsdaten heruntergeladen haben. Falls Sie nicht wissen, wie Sie die Konfigurationsdatei erhalten, lesen Sie [diese Anleitung](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) oder wenden Sie sich an den Support Ihres VPN-Anbieters.

        4. Laden Sie die heruntergeladene Konfigurationsdatei hoch. Geben Sie bei Bedarf die Zugangsdaten ein und klicken Sie auf **Apply**.

            ![Manuell hinzufügen 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Klicken Sie rechts auf das Symbol mit den drei Punkten und dann auf **Start**, um die Verbindung herzustellen.

            ![Manuell hinzufügen 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Überprüfen Sie die VPN-Verbindung.

    Öffnen Sie einen Webbrowser und suchen Sie nach Ihrer IP-Adresse und Ihrem Standort. Wenn beide mit der IP des VPN-Servers (und nicht mit der IP Ihres Internetdienstanbieters) sowie dessen Standort übereinstimmen, wurde die VPN-Verbindung erfolgreich hergestellt.

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
