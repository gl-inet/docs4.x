# So greifen Sie über GoodCloud auf die LuCI-Oberfläche zu {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} überwindet geografische Einschränkungen und bietet eine praktische Möglichkeit zur Remote-Verwaltung von Routern. Über GoodCloud können Sie jederzeit und von überall auf die LuCI-Oberfläche des Routers zugreifen, verschiedene Einstellungen am Router vornehmen und das Netzwerk einfach verwalten.

## Vorbereitung {#preparation}

- Hardware: Ein GL.iNet-Router, der mit dem Internet verbunden wurde und ordnungsgemäß funktioniert.
- Netzwerkumgebung: Das Netzwerk, mit dem der Router verbunden ist, ist stabil und hat normalen Internetzugang.
- Gerätebindung: Sie müssen [Ihren GL.iNet-Router mit Ihrem GoodCloud-Konto verknüpfen](../interface_guide/cloud.md#bind-devices-to-cloud). Wenn Sie noch kein GoodCloud-Konto haben, [registrieren](https://www.goodcloud.xyz/){target="_blank"} Sie sich bitte.

**Hinweis**: Stellen Sie sicher, dass LuCI auf Ihrem Router installiert ist, bevor Sie fortfahren. Falls LuCI nicht installiert ist, öffnen Sie **SYSTEM** -> **Advanced Settings**, um es zu installieren.

## Zugriffsschritte {#access-steps}

### Für Firmware v4.7 und neuer {#for-firmware-v47-and-later}

Ab v4.7 können Benutzer direkt über die GoodCloud-Plattform auf die LuCI-Seite zugreifen, ohne den Web-Adminbereich des Routers aufzurufen.

1. Melden Sie sich [hier](https://www.goodcloud.xyz/){target="_blank"} bei Ihrem GoodCloud-Konto an.

2. Wählen Sie in der linken Seitenleiste **Devices** -> **Bound Devices**. Klicken Sie auf den Namen des Geräts, auf das Sie zugreifen möchten. Oben rechts wird die Schaltfläche **Remote GUI** angezeigt.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    Klicken Sie auf **Remote GUI**, wählen Sie **HTTP** oder **HTTPS** und geben Sie den entsprechenden Port ein.

    - **HTTP**: Stellen Sie den Port auf `8080` ein und klicken Sie auf **Apply**.

        ![change port 1](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS** (Firmware v4.8 und neuer): Stellen Sie den Port auf `8443` ein und klicken Sie auf **Apply**.

        ![change port 2](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. Sie werden zur LuCI-Anmeldeseite weitergeleitet. Geben Sie Ihr Admin-Passwort ein, um sich anzumelden.

    ![log in luci](https://static.gl-inet.com/docs/router/de/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. Sie haben sich erfolgreich bei LuCI angemeldet.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### Für Firmware v4.6 und älter {#for-firmware-v46-and-earlier}

1. Melden Sie sich [hier](https://www.goodcloud.xyz/){target="_blank"} bei Ihrem GoodCloud-Konto an.

2. Wählen Sie in der linken Seitenleiste **Devices** -> **Bound Devices**. Klicken Sie auf den Namen des Geräts, auf das Sie zugreifen möchten. Oben rechts wird die Schaltfläche **Remote Web Access** angezeigt.

    ![remote gui](https://static.gl-inet.com/docs/router/de/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    Klicken Sie auf **Remote Web Access**. Im Pop-up-Fenster wird Port `80` angezeigt. Klicken Sie auf **Apply**.

    ![visit web apply](https://static.gl-inet.com/docs/router/de/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. Anschließend werden Sie zur Anmeldeseite des GL.iNet-Adminbereichs weitergeleitet. Geben Sie Ihr Admin-Passwort ein, um sich anzumelden.

    ![admin panel login](https://static.gl-inet.com/docs/router/de/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. Klicken Sie nach der Anmeldung links auf **SYSTEM** -> **Advanced Settings** und dann auf den Hyperlink, um zur LuCI-Oberfläche zu gelangen.

    ![advanced settings](https://static.gl-inet.com/docs/router/de/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    Sie werden zur LuCI-Anmeldeseite weitergeleitet. Geben Sie dasselbe Admin-Passwort ein, um sich anzumelden.

    ![log in luci](https://static.gl-inet.com/docs/router/de/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. Sie haben sich erfolgreich bei LuCI angemeldet.

    ![luci interface](https://static.gl-inet.com/docs/router/de/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
