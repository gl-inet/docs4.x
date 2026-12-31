# Upgrade {#upgrade}

Gehen Sie auf der linken Seite des Web-Admin-Panels zu **SYSTEM** -> **Upgrade**, um die Firmware Ihres Routers zu aktualisieren.

Bei einigen Mobilfunkmodellen können Sie bei Bedarf auch die Modulversion aktualisieren. Weitere Informationen finden Sie unter [Modem-Upgrade](#modem-upgrade).

!!! Warning

    Bitte lassen Sie den Router während des Upgrades eingeschaltet. Schalten Sie den Router **NICHT** aus. Das Gerät startet nach dem Upgrade automatisch neu, was einige Minuten dauern kann.

## Firmware-Upgrade {#firmware-upgrade}

### Online-Upgrade {#online-upgrade}

Online Upgrade sucht automatisch über das Internet nach der neuesten offiziellen Firmware und führt Download und Flashen direkt auf dem Router durch. Dies ermöglicht bequeme Aktualisierungen der offiziellen Firmware per Klick, sofern der Router mit dem Internet verbunden ist.

Die aktuelle Firmware-Version finden Sie unter **Firmware Online Upgrade**.

![upgrade](https://static.gl-inet.com/docs/router/de/4/interface_guide/upgrade/online_upgrade.png){class="glboxshadow"}

- **Accept Preview Plan**

    Wenn diese Option aktiviert ist, können Sie neue Funktionen vor der endgültigen Veröffentlichung ausprobieren und uns Feedback geben. Beachten Sie, dass diese Upgrades möglicherweise nicht stabil sind.

**Hinweis**: Wenn Sie ein Online-Upgrade durchführen möchten und **Download Failed** angezeigt wird, gehen Sie bitte zu **SYSTEM** -> **Time Zone** und beheben Sie den Fehler bei der Zeitzone (mit dem Browser synchronisieren).

![online download failed](https://static.gl-inet.com/docs/router/de/4/interface_guide/upgrade/online_download_failed.jpg){class="glboxshadow" width="360"}

![time zone](https://static.gl-inet.com/docs/router/de/4/interface_guide/upgrade/time_zone.png){class="glboxshadow"}

### Lokales Upgrade {#local-upgrade}

Local Upgrade unterstützt das manuelle Hochladen einer Firmware-Datei zum Flashen. So können Sie bestimmte Firmware-Versionen installieren, ein Upgrade oder Downgrade durchführen oder Beta-Firmware installieren, um neu hinzugefügte Funktionen zu testen.

Laden Sie zunächst die Firmware-Datei aus unserem [Download-Center](https://dl.gl-inet.com){target="_blank"} herunter und gehen Sie dann zu **Firmware Local Upgrade**.

![local upgrade](https://static.gl-inet.com/docs/router/de/4/interface_guide/upgrade/local_upgrade.png){class="glboxshadow"}

Wählen Sie die Datei aus oder ziehen Sie sie per Drag-and-drop in den Upload-Bereich. Das System verifiziert anschließend die Firmware.

![local upgrade uploaded](https://static.gl-inet.com/docs/router/de/4/interface_guide/upgrade/local_upgrade_uploaded.png){class="glboxshadow"}

- **Keep Settings:** Wenn diese Option aktiviert ist, bleiben Ihre aktuellen Einstellungen erhalten. Aktivieren Sie diese Option **NICHT**, wenn Sie die Firmware auf eine ältere Version zurücksetzen.

    **Hinweis**: Wenn Sie vor dem Upgrade zusätzliche Pakete installiert haben, stellen Sie sicher, dass der Router nach dem Upgrade mit dem Internet verbunden ist. Öffnen Sie dann **APPLICATIONS** -> **Plug-ins**, um den automatischen Download und die Neuinstallation auszulösen.

Klicken Sie auf **Install**, um das Upgrade zu starten.

## Modem-Upgrade {#modem-upgrade}

GL.iNet Mobilfunkrouter ermöglichen es Benutzern, die Firmware des Mobilfunkmodems über das Web-Admin-Panel zu aktualisieren.

Sie können ein Upgrade des Mobilfunkmoduls versuchen, wenn die Mobilfunkverbindung fehlschlägt oder instabil ist. Wir empfehlen, vor dem Modem-Upgrade zunächst den technischen Support zur Fehlerbehebung zu kontaktieren.

### Online-Upgrade {#online-upgrade_1}

Hier finden Sie die aktuelle Version des Mobilfunkmodems. Wenn Ihr Router mit dem Internet verbunden ist, sucht er automatisch auf dem Server des Herstellers nach der neuesten Version des Mobilfunkmodems und vereinfacht dadurch den Update-Prozess.

![modem online upgrade](https://static.gl-inet.com/docs/router/de/4/interface_guide/upgrade/modem_online_upgrade.png){class="glboxshadow"}

### Lokales Upgrade {#local-upgrade_1}

Laden Sie bei Bedarf manuell eine Modem-Firmware-Datei von Ihrem Computer hoch, um das Mobilfunkmodem zu aktualisieren.

![modem local upgrade](https://static.gl-inet.com/docs/router/de/4/interface_guide/upgrade/modem_local_upgrade.png){class="glboxshadow"}

## DPI-Online-Upgrade {#dpi-online-upgrade}

**Hinweis**: Diese Funktion wurde mit Firmware v4.11 eingeführt.

DPI Online Upgrade sucht nach einer neuen Version der DPI-Engine und ihrer Signaturdatenbank und aktualisiert beide, um eine präzise Datenverkehrserkennung für Data Statistics, Content Filter und andere DPI-bezogene Funktionen sicherzustellen.

Wenn eine neue Version der DPI-Datenbank verfügbar ist, wird sie auf dieser Seite angezeigt. Klicken Sie auf **Upgrade**, um auf die neueste Version zu aktualisieren.

![DPI-Upgrade verfügbar](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/dpi_upgrade111.png){class="glboxshadow"}

---

Haben Sie noch Fragen? Besuchen Sie unser [Community-Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
