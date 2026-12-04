# GL.iNet GoodCloud {#glinet-goodcloud}
## Einführung {#introduction}

GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} ist eine Plattform, die die Bereitstellung und Verwaltung verbundener Geräte aus der Ferne vereinfacht. Sie bietet eine komfortable Möglichkeit, GL.iNet-Router zentral zu verwalten und auf sie zuzugreifen. Durch die Zentralisierung der Netzwerkgeräte in der Cloud können Benutzer Verwaltungsaufgaben für mehrere Geräte effizient durchführen, etwa Netzwerkkonfigurationen ausrollen oder Software-Upgrades ausführen. Außerdem können sie aus der Ferne auf das webbasierte Admin Panel des Routers zugreifen oder sich per SSH mit dem Terminal des Routers verbinden und so ein regionsübergreifendes End-to-End-Management von Netzwerkgeräten umsetzen.

Mit GoodCloud können Sie:

1. Den Echtzeitstatus des Routers prüfen
    - Online-/Offline-Status überwachen
    - RAM-Auslastung und Load Average in Echtzeit anzeigen
    - E-Mail-Benachrichtigungen bei Änderungen des Online-/Offline-Status erhalten

2. Router aus der Ferne verwalten und einrichten
    - Routereinstellungen konfigurieren (z. B. SSID und Passwort)
    - Fernzugriff per SSH
    - Fernzugriff auf das WebUI
    - Routerzugriff mit anderen teilen

3. Verbundene Clients aus der Ferne verwalten und überwachen
    - Geräte anzeigen, die mit Ihrem Netzwerk verbunden sind
    - Datenverkehr in Echtzeit überwachen und Clients blockieren
    - E-Mail-Benachrichtigungen bei neuen Verbindungen und Blockierungsereignissen erhalten

4. Batch-Operationen durchführen
    - Batch-Neustart
    - Batch-Firmware-Upgrade

5. Site-to-Site-Konnektivität aufbauen
    - Virtuelles Büro: Erweitern Sie Ihr Büronetzwerk auf weitere Niederlassungen
    - Geschäftsreisen: Greifen Sie remote auf Bürosysteme zu (z. B. OA, CRM, MySQL)
    - Smart Home: Greifen Sie remote auf Heimgeräte zu (z. B. IP-Kameras, NAS)

Wenn Sie mehrere Geräte verwalten und erweiterte Funktionen wie Batch-Operationen, Multi-Account-Verwaltung und maßgeschneiderte Lösungen nutzen möchten, wählen Sie unsere kostenpflichtigen Mehrwertpläne. Klicken Sie [hier](https://www.gl-inet.com/solutions/goodcloud/){target="_blank"} für Details oder kontaktieren Sie [support@gl-inet.com](mailto:support@gl-inet.com).

## Geräte mit Cloud verknüpfen {#bind-devices-to-cloud}

Wählen Sie entsprechend der Firmware-Version Ihres Geräts den passenden Abschnitt mit den Schritten zur Geräteverknüpfung aus.

### Für Firmware v4.10 und höher {#for-firmware-v410-and-above}

1. GoodCloud aktivieren.

    Melden Sie sich am webbasierten Admin Panel Ihres Routers an, navigieren Sie zu **CLOUD SERVICE** -> **GoodCloud** und klicken Sie auf **Get Started**.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind1.png){class="glboxshadow"}

    Sie werden zur Seite **GL.iNet Account** weitergeleitet. Klicken Sie auf **Bind GL.iNet Account via URL**.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind2.png){class="glboxshadow"}

    Klicken Sie im Pop-up-Fenster auf **Continue**. Sie werden zur GoodCloud-Website weitergeleitet, um die Verknüpfung abzuschließen.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind3.png){class="glboxshadow"}

2. Melden Sie sich an, um Ihr Gerät zu verknüpfen.

    Melden Sie sich mit Ihrem GL.iNet-Konto an. Wenn Sie noch kein Konto haben, registrieren Sie eines und melden Sie sich an.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind4.png){class="glboxshadow"}

    Bestätigen Sie nach der Anmeldung die Konto- und Geräteinformationen, einschließlich Device ID, Modell und MAC-Adresse. Geben Sie einen benutzerdefinierten Gerätenamen ein und klicken Sie auf **Bind**. Der Router wird anschließend mit Ihrem Konto verknüpft.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind5.png){class="glboxshadow" width="423"}

    Wenn Sie keine Bestätigungs-E-Mail erhalten, prüfen Sie Ihren Spam-Ordner oder warten Sie einige Minuten und versuchen Sie es erneut. Weitere Unterstützung erhalten Sie per E-Mail unter [support@gl-inet.com](mailto:support@gl-inet.com).

3. Details zur Verknüpfung.

    Kehren Sie nach erfolgreicher Verknüpfung zum webbasierten Admin Panel des Routers zurück und navigieren Sie zu **CLOUD SERVICES** -> **GoodCloud**. Auf dieser Seite werden ein Link zur GoodCloud-Plattform, die Geräteidentität und die neuesten Cloud-Protokolle angezeigt.

    ![bind device](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_bind6.png){class="glboxshadow"}

4. Fernzugriff.

    In Firmware v4.10 wird der Fernzugriff auf das webbasierte Admin Panel und das Terminal des Routers standardmäßig aktiviert, sobald der Router mit GoodCloud verknüpft ist.

5. Geräteverknüpfung aufheben.

    Melden Sie sich am webbasierten Admin Panel des Routers an und navigieren Sie zu **CLOUD SERVICES** -> **GL.iNet Account**. Klicken Sie auf **Unbind**.

    ![unbind](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_unbind.png){class="glboxshadow"}

    Alternativ können Sie das Gerät in der Liste Bound Devices auf der GoodCloud-Plattform entfernen. Das webbasierte Admin Panel des Routers synchronisiert sich und zeigt den aktuellen Verknüpfungsstatus an.

    Wenn Sie Hilfe benötigen, kontaktieren Sie bitte [support@gl-inet.com](mailto:support@gl-inet.com).

### Für Firmware v4.7 bis v4.9 {#for-firmware-v47-to-v49}

1. GoodCloud aktivieren.

    Melden Sie sich am webbasierten Admin Panel Ihres Routers an und navigieren Sie zu **CLOUD SERVICE** -> **GoodCloud**.

    Klicken Sie auf die Schaltfläche **Get Started**. Daraufhin erscheint oben rechts ein Cloud-Service-Popup. Klicken Sie auf **Enable**.

    ![enable cloud service](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_cloud_service.png){class="glboxshadow"}

2. Melden Sie sich an, um Ihr Gerät zu verknüpfen.

    ![log in goodcloud](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/goodcloud_login.png){class="glboxshadow"}

    Wenn Sie noch kein Konto haben, registrieren Sie eines und melden Sie sich an. Nach Abschluss der Registrierung wird der Router automatisch mit diesem Konto verknüpft.

    ![sign up goodcloud](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/sign_up.png){class="glboxshadow"}

    Wenn Sie keine Bestätigungs-E-Mail erhalten, prüfen Sie Ihren Spam-Ordner oder warten Sie einige Minuten und versuchen Sie es erneut. Weitere Unterstützung erhalten Sie per E-Mail unter [support@gl-inet.com](mailto:support@gl-inet.com).

3. Details zur Verknüpfung.

    Nach erfolgreicher Verknüpfung melden Sie sich erneut am webbasierten Admin Panel des Routers an, klicken oben rechts auf das Cloud-Symbol und sehen die Verknüpfungsdetails, darunter GoodCloud-Benutzername und Datum, Device ID, Device MAC und Device S/N.

    ![cloud info](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/binding_details.png){class="glboxshadow"}

4. Fernzugriff aktivieren.

    Navigieren Sie im webbasierten Admin Panel zu **CLOUD SERVICES** -> **GoodCloud**. Dort können Sie den Fernzugriff für Ihren Router aktivieren.

    ![goodcloud bound](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/enable_remote_access.png){class="glboxshadow"}

    - **Remote SSH**: Für den Fernzugriff auf das Terminal des Routers über GoodCloud.

    - **Remote Web Access**: Für den Fernzugriff auf das webbasierte Admin Panel des Routers über GoodCloud.

    - **View Logs**: Zeigt API-Aufrufprotokolle von GoodCloud an.

5. Geräteverknüpfung aufheben.

    Wenn Sie die Verknüpfung Ihres Routers aufheben möchten, melden Sie sich am webbasierten Admin Panel des Routers an. Klicken Sie oben rechts auf das Cloud-Symbol und anschließend auf **Unbind**.

    ![goodcloud unbind](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/unbind_router_2.png){class="glboxshadow"}

    Alternativ können Sie das entsprechende Gerät in der Liste der gebundenen Geräte auf der GoodCloud-Plattform entfernen. Das webbasierte Admin Panel des Routers synchronisiert sich dann automatisch und zeigt den aktuellen Verknüpfungsstatus an.

    Wenn Sie Hilfe benötigen, kontaktieren Sie bitte [support@gl-inet.com](mailto:support@gl-inet.com).

### Für Firmware v4.6 und früher {#for-firmware-v46-or-earlier}

1. GoodCloud aktivieren.

    Melden Sie sich am webbasierten Admin Panel Ihres Routers an und navigieren Sie zu **APPLICATIONS** -> **GoodCloud**. Aktivieren Sie den Schalter, um GoodCloud einzuschalten.

    ![enable goodcloud](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/enable_goodcloud_1.png){class="glboxshadow"}

    Aktivieren Sie **Remote SSH** und **Remote Web Access** nach Bedarf, wählen Sie den nächstgelegenen Server, lesen und akzeptieren Sie die **Terms of Service & Privacy Policy**, und klicken Sie dann auf **Apply**.

    ![enable goodcloud](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/enable_goodcloud_2.png){class="glboxshadow"}

    - **Remote SSH**: Für den Fernzugriff auf das Terminal des Routers über GoodCloud.

    - **Remote Web Access**: Für den Fernzugriff auf das webbasierte Admin Panel des Routers über GoodCloud.

    - **Data Server**: Wählen Sie den Server, der dem Standort Ihres Geräts am nächsten ist. Es stehen drei Optionen zur Verfügung: Asia Pacific (Japan), America (Oregon) und Europe (Ireland).

2. Ein Konto registrieren.

    Besuchen Sie die [GoodCloud-Website](https://www.goodcloud.xyz){target="_blank"}, registrieren Sie ein Konto und melden Sie sich an.

    Wenn Sie keine Bestätigungs-E-Mail erhalten, prüfen Sie Ihren Spam-Ordner oder warten Sie einige Minuten und versuchen Sie es erneut. Weitere Unterstützung erhalten Sie per E-Mail unter [support@gl-inet.com](mailto:support@gl-inet.com).

3. Geräte hinzufügen.

    Navigieren Sie auf der Cloud-Plattform zu **Devices** -> **Bound Devices** -> **Add Devices**.

    ![add device](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/add_devices_1.png){class="glboxshadow"}

    Es gibt drei Möglichkeiten, ein Gerät mit Ihrem GoodCloud-Konto zu verknüpfen: Auto Discover, Manually Add und Bulk Import.

    ??? "Auto Discover"

        Sie können **Auto discover** verwenden, wenn sich Ihr Router und das Gerät, mit dem Sie auf die GoodCloud-Website zugreifen, im selben Netzwerk befinden.

        Wählen Sie Ihr Gerät aus der Dropdown-Liste aus und geben Sie **DDNS / Device ID** ein. Diese Angaben finden Sie auf der Unterseite Ihres Routers oder auf der GoodCloud-Seite im webbasierten Admin Panel.

        ![add device, auto discover](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/add_devices_auto.jpg){class="glboxshadow"}

        Unter [diesem Link](../faq/where_to_find_the_device_id_mac_sn.md) finden Sie Informationen dazu, wo die Device ID zu finden ist.

    ??? "Manually Add"

        Wenn Ihr Gerät nicht in der Liste erscheint, klicken Sie auf **Manually add** und geben Sie die Details Ihres Routers ein. Alle erforderlichen Informationen finden Sie auf der Unterseite des Routers oder auf der GoodCloud-Seite im webbasierten Admin Panel.

        ![manually add device](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/add_devices_manual.jpg){class="glboxshadow"}

    ??? "Bulk Import"

        **Bulk Import** ist für Benutzer gedacht, die eine große Anzahl von Geräten verwalten. Sie können mehrere Geräte über eine Microsoft-Excel-Datei importieren.

        ![bulk import](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/add_devices_bulk.jpg){class="glboxshadow"}

4. Details zur Verknüpfung.

    Nachdem die Verknüpfung erfolgreich abgeschlossen wurde, kehren Sie zum webbasierten Admin Panel des Routers zurück und navigieren zu **APPLICATIONS** -> **GoodCloud**. Auf dieser Seite werden die Details der Verknüpfung angezeigt, einschließlich Benutzername und Verknüpfungszeitpunkt.

    ![goodcloud bound](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/bind_info.png){class="glboxshadow"}

5. Geräteverknüpfung aufheben.

    Wenn Sie die Verknüpfung Ihres Routers aufheben möchten, melden Sie sich am webbasierten Admin Panel des Routers an, navigieren zu **APPLICATION** -> **GoodCloud** und klicken auf **Unbind**.

    ![goodcloud unbind](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/unbind_router_1.png){class="glboxshadow"}

    Alternativ können Sie das entsprechende Gerät in der Liste der gebundenen Geräte auf der GoodCloud-Plattform entfernen. Das webbasierte Admin Panel des Routers synchronisiert sich dann automatisch und zeigt den aktuellen Verknüpfungsstatus an.

    Wenn Sie Hilfe benötigen, kontaktieren Sie bitte [support@gl-inet.com](mailto:support@gl-inet.com).

## Geräte verwalten {#manage-devices}

### Systeminformationen und Aktionen {#system-info-and-actions}

Unter [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices** können Sie die Systeminformationen (z. B. Modell, Version, MAC-Adresse, IP-Adresse) und den Status (z. B. online, offline) aller Geräte anzeigen, die mit Ihrem Konto verknüpft sind.

![devices info](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/devices_info.png){class="glboxshadow"}

Wählen Sie ein Gerät aus. Anschließend können Sie oben rechts Aktionen ausführen, z. B. Einstellungen ändern, Firmware aktualisieren, aus der Ferne auf das Gerät zugreifen, es neu starten oder zurücksetzen.

![device actions1](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/device_actions1.png){class="glboxshadow"}

![device actions2](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/device_actions2.jpg){class="glboxshadow"}

Klicken Sie auf das Zahnradsymbol ganz rechts in der Listenüberschrift. Dort können Sie die angezeigten Spalten und deren Reihenfolge anpassen, damit genau die Geräteinformationen angezeigt werden, die für Sie wichtig sind.

![column display](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/column_display.png){class="glboxshadow"}

### Gerätedetails {#device-details}

Klicken Sie unter [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices** auf einen Gerätenamen. Sie werden dann zur Detailseite des Geräts weitergeleitet. Dort werden unter anderem die Basisinformationen des Routers, statistische Daten, Netzwerkeinstellungen und die Client-Liste angezeigt.

![Device detail info](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/device_details.png){class="glboxshadow"}

#### Basisinformationen {#basic-info}

![basic info](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/basic_info.png){class="glboxshadow"}

#### Statistiken {#statistics}

![statistics](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/statistics.png){class="glboxshadow"}

#### Netzwerkeinstellungen {#network-settings}

Auf dieser Seite werden die Netzwerkkonfigurationen und Wi-Fi-Einstellungen Ihres Routers angezeigt.

![status overview](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/device_overview.png){class="glboxshadow"}

#### Client-Liste {#clients-list}

![clients list](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/clients_list.png){class="glboxshadow"}

## Fernzugriff {#remote-access}

Unter [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices** klicken Sie auf den Namen des Geräts, auf das Sie zugreifen möchten, um die Detailseite zu öffnen. Dort finden Sie oben rechts die Remote-Aktionen.

![remote access](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/remote_access.png){class="glboxshadow"}

### Remote GUI {#remote-gui}

Klicken Sie auf **Remote GUI**, um remote auf das webbasierte Admin Panel Ihres Routers zuzugreifen.

![remote access web admin panel](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/remote_web_admin_panel.png){class="glboxshadow"}

Wenn diese Option ausgegraut oder nicht verfügbar ist, ist die Funktion wahrscheinlich deaktiviert. Aktivieren Sie sie zuerst im webbasierten Admin Panel des Routers, bevor Sie über GoodCloud darauf zugreifen.

Wenn diese Option anklickbar ist, aber nicht reagiert, versuchen Sie es im Inkognito-/InPrivate-Modus Ihres Browsers.

### Remote SSH {#remote-ssh}

Klicken Sie auf **Remote SSH**, um per SSH remote auf das Terminal Ihres Routers zuzugreifen.

![remote access device terminal](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/remote_terminal.png){class="glboxshadow"}

Wenn diese Option ausgegraut oder nicht verfügbar ist, ist die Funktion wahrscheinlich deaktiviert. Aktivieren Sie sie zuerst im webbasierten Admin Panel des Routers, bevor Sie über GoodCloud darauf zugreifen.

Wenn diese Option anklickbar ist, aber nicht reagiert, versuchen Sie es im Inkognito-/InPrivate-Modus Ihres Browsers.

## Einstellungen ändern {#modify-settings}

Sie können mehrere Parameter für ein einzelnes Gerät oder für mehrere Geräte konfigurieren.

Navigieren Sie unter [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Bound Devices** zu dem Gerät, das Sie konfigurieren möchten, und klicken Sie oben rechts auf **Settings** -> **Modify Settings**.

![device settings 1](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/modify_settings_1.png){class="glboxshadow"}

Hier können Sie die Netzwerkeinstellungen des Routers prüfen und ändern, darunter Einstellungen für Wireless, Ethernet, Sicherheit, Port Forwarding, LAN und das System.

![device settings 2](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/modify_settings_2.png){class="glboxshadow"}

## E-Mail-Benachrichtigungen {#email-alarm}

Sie können E-Mail-Benachrichtigungen einrichten, wenn sich der Gerätestatus ändert (online/offline) oder wenn neue Clients verbunden werden.

Navigieren Sie unter [GoodCloud](https://www.goodcloud.xyz){target="_blank"} -> **Notifications** und klicken Sie oben rechts auf die Schaltfläche **Add Rule**.

![notifications 1](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/notifications1.png){class="glboxshadow"}

Wählen Sie das Gerät aus, das Sie überwachen möchten, und klicken Sie auf **Next**.

![notifications 2](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/notifications2.png){class="glboxshadow"}

Wählen Sie das auslösende Ereignis, z. B. den Online-/Offline-Status des Geräts, und klicken Sie auf **Next**.

![notifications 3](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/notifications3.png){class="glboxshadow"}

![notifications 4](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/notifications4.png){class="glboxshadow"}

Prüfen Sie die Regeleinstellungen und klicken Sie auf **Apply**.

![notifications 5](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/notifications5.png){class="glboxshadow"}

In der Benachrichtigungsliste können Sie die von Ihnen erstellten Alarmregeln anzeigen. Einzelne Benutzer können derzeit nur eine Alarmregel erstellen. Wenn Sie Geräte in größerem Umfang verwalten möchten, kontaktieren Sie uns gerne, um Ihren Plan zu erweitern.

![notifications 6](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/notifications6.png){class="glboxshadow"}

## Firmware aktualisieren {#upgrade-firmware}

**Hinweis**:

1. Standard-Firmwareupdates stehen nur für persönliche GoodCloud-Konten zur Verfügung, die keiner Organisation angehören. Wenn ein Gerät nicht auf dem neuesten Stand ist und keine Updates angezeigt werden, verlassen Sie die Organisation und prüfen Sie erneut, ob Updates verfügbar sind. Beim Austritt wird Ihr Konto aus der Organisation entfernt. Für einen erneuten Beitritt ist eine neue Einladung erforderlich.

2. Aktualisierungsaufträge können auch eingereicht werden, wenn verknüpfte Geräte offline sind. Ohne Zeitplanung erfolgt die Aktualisierung, sobald die Geräte online sind. Geplante Aktualisierungen werden zum festgelegten Zeitpunkt ausgeführt, wenn die Geräte online sind. Andernfalls werden sie ausgeführt, sobald die Geräte wieder online sind. Sie müssen die Aufträge nicht erneut einreichen.

Sie können die Firmware von Geräten, die mit GoodCloud verknüpft sind, einzeln oder gesammelt aktualisieren.

Rufen Sie in [GoodCloud](https://www.goodcloud.xyz){target="_blank"} **Devices** -> **Bound Devices** auf. Bei Geräten mit einem verfügbaren Update erscheint neben der Firmwareversion ein Aktualisierungssymbol mit einem roten Punkt.

![upgrade firmware 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-1.png){class="glboxshadow"}

Wählen Sie die Geräte aus, die Sie aktualisieren möchten. Klicken Sie dann auf **Settings** und wählen Sie **Upgrade Firmware**.

![upgrade firmware 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-2.png){class="glboxshadow"}

Wählen Sie im Pop-up-Fenster für jeden Auftrag eine **Target Version**. Um die Aktualisierung für einen späteren Zeitpunkt zu planen, aktivieren Sie **Scheduled Running** und legen Sie den Ausführungszeitpunkt fest. Klicken Sie dann auf **Next**.

![upgrade firmware 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-3.png){class="glboxshadow" width=700}

Prüfen Sie die ausgewählten Geräte und Firmwareversionen und klicken Sie auf **Apply**.

![upgrade firmware 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/upgrade-firmware-4.png){class="glboxshadow" width=700}

## Site to Site {#site-to-site}

Bitte lesen Sie [GoodCloud Site to Site](../tutorials/goodcloud_site_to_site.md).

## GoodCloud und VPN {#goodcloud-and-vpn}

Wenn Sie auf Ihrem Router gleichzeitig **GoodCloud** und den **VPN client** aktivieren, wird die Verbindung zwischen dem Router und dem GoodCloud-Server standardmäßig nicht über das VPN geleitet. Dadurch bleibt die Verbindung zu den GoodCloud-Diensten stabiler.

Wenn Sie möchten, dass die GoodCloud-Verbindung über das VPN läuft, können Sie diese Einstellung jedoch im webbasierten Admin Panel des Routers ändern. Navigieren Sie zu VPN -> VPN Dashboard -> VPN Client -> Options und aktivieren Sie die Option **Services from GL.iNet Use VPN**.

![Services from GL.iNet use VPN](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/goodcloud_vpn.png){class="glboxshadow"}

Beachten Sie, dass das Routing von GoodCloud über ein VPN die Stabilität der Cloud-Verbindung beeinträchtigen kann, insbesondere wenn:

* die VPN-Verbindung instabil ist
* der VPN-Anbieter GoodCloud-Datenverkehr filtert oder blockiert
* das VPN der Verbindung eine hohe Latenz hinzufügt

Im Allgemeinen wird empfohlen, die Standardeinstellung beizubehalten, bei der GoodCloud das VPN umgeht, um optimale Leistung und Zuverlässigkeit zu gewährleisten.

## Protokolle anzeigen {#view-logs}

Sie können GoodCloud-Protokolle nach Bedarf anzeigen, darunter Activity Logs, Device Logs, Upgrade Logs, Alert Logs und Device Settings Logs.

Navigieren Sie unter [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zu **Logs** und wählen Sie in der Dropdown-Liste die Protokolle aus, die Sie anzeigen möchten.

![View Logs](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/view_logs.png){class="glboxshadow"}

## Cloud deaktivieren {#disable-cloud}

Wenn Sie nicht mehr möchten, dass Ihr Gerät mit der Cloud-Plattform verbunden ist, können Sie den Cloud Service im webbasierten Admin Panel des Routers deaktivieren.

??? "Für Firmware v4.6 oder älter"

    Melden Sie sich am webbasierten Admin Panel Ihres Routers an, navigieren Sie zu **APPLICATIONS** -> **GoodCloud**, deaktivieren Sie GoodCloud per Schalter und klicken Sie auf **Apply**.

    ![disable cloud 1](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/disable_cloud_1.jpg){class="glboxshadow"}

    Nach der Deaktivierung wird die Oberfläche wie folgt angezeigt.

    ![disabled cloud 1](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/disabled_cloud.png){class="glboxshadow"}

??? "Für Firmware v4.7 bis v4.9"

    Melden Sie sich am webbasierten Admin Panel Ihres Routers an und klicken Sie oben rechts auf das Cloud-Symbol. Klicken Sie im Pop-up-Fenster **Cloud Service** auf das Zahnradsymbol und wählen Sie **Disable**.

    ![disable cloud 2](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/disable_cloud_2.png){class="glboxshadow"}

    Nach der Deaktivierung wird die Oberfläche wie folgt angezeigt.

    ![disabled cloud 2](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/disabled_cloud_2.png){class="glboxshadow"}

??? "Ab Firmware v4.10"

    Melden Sie sich im Web-Admin-Panel Ihres Routers an und klicken Sie oben rechts auf das Cloud-Symbol. Sie werden zur Seite **GL.iNet Account** weitergeleitet.

    ![disable cloud 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_disable_cloud_1.png){class="glboxshadow"}

    Klicken Sie auf **Unbind**, um den Router von Ihrem Konto zu trennen. Der Cloud-Dienst wird automatisch deaktiviert.

    ![disable cloud 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/cloud/4.10_disable_cloud_2.png){class="glboxshadow"}

## Konto löschen {#delete-account}

Aus Sicherheitsgründen können Sie Ihr Konto löschen, wenn Sie es nicht mehr nutzen.

Klicken Sie auf der [GoodCloud](https://www.goodcloud.xyz){target="_blank"}-Plattform oben rechts auf den Benutzernamen und wählen Sie **Personal Center**. Scrollen Sie bis zum Ende der Seite und klicken Sie auf **Delete Account**.

![delete account](https://static.gl-inet.com/docs/router/de/4/interface_guide/cloud/delete_account.png){class="glboxshadow"}

!!! Note

    Durch das Löschen werden alle zugehörigen Dienste, Daten und persönlichen Informationen dauerhaft entfernt. Eine Wiederherstellung ist nicht möglich.

    Wenn Ihr Konto zu einer Organisation gehört, verlassen Sie bitte zuerst alle Organisationen, bevor Sie Ihr Konto löschen.

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
