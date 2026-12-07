# GoodPAS {#goodpas}

**Hinweis**: Diese Seite gilt ab Firmware **v4.11.1**. Falls auf Ihrem Gerät eine andere Firmwareversion installiert ist, wählen Sie unten die passende Anleitung aus.

<div class="gl-link-select" data-label="Firmwareversion" data-placeholder="Firmware v4.11.1 und neuer" markdown="1">

- [Firmware v4.11.0 und früher](goodpas.md)

</div>

---

Navigieren Sie auf der linken Seite des Web-Admin-Panels zu **CLOUD SERVICES** -> **GoodPAS**.

GoodPAS ist eine Lösung von GL.iNet für den privaten Fernzugriff, die Hardware und Software kombiniert. Auf GL.iNet-Routern verwendet GoodPAS das AmneziaWG-Protokoll mit integrierter Datenverkehrsverschleierung für stabile, sichere Fernverbindungen von unterwegs.

GoodPAS stellt sichere Verbindungen zwischen einem Hauptknoten (Main Node) und einem oder mehreren Client-Knoten (Client Nodes) her. Der Hauptknoten ermöglicht den Zugriff auf sein lokales Netzwerk und dient als Internet-Ausgangsknoten für die Client-Knoten. Deren Internetverkehr läuft über das Netzwerk des Hauptknotens und nutzt dessen öffentliche IP-Adresse.

Heimrouter und GoodPAS-Dongles können ausschließlich als Hauptknoten betrieben werden. Reiserouter und Geräte mit der GoodPAS-App können ausschließlich als Client-Knoten betrieben werden.

Zum Koppeln eines Client-Knotens mit dem Hauptknoten benötigen Sie einen temporären Zugangscode vom Hauptknoten. Eine Registrierung oder Anmeldung ist dafür nicht erforderlich. So können Sie auf Reisen oder bei der Fernarbeit auf Ihr Heimnetzwerk zugreifen.

**Hinweis**:

1. Damit sich ein Gerät mit der GoodPAS-App als Client-Knoten mit einem Router als Hauptknoten verbinden kann, muss auf dem Router Firmware v4.11.1 oder neuer installiert sein.

2. Die gleichzeitige Verwendung von GoodPAS mit einer der folgenden Funktionen kann zu Routing-Konflikten führen und wird daher nicht empfohlen: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale, Tor.

3. Bei aktiviertem GoodPAS steht der Netzwerkmodus nicht zur Verfügung.

4. Bei aktiviertem GoodPAS hat die Funktion die höchste Routing-Priorität und lässt sich nicht mit dem VPN-Client kaskadieren.

    Wenn Router A und Router B beispielsweise ein GoodPAS-Netzwerk mit Router B als Ausgangsknoten bilden, gelangt der über GoodPAS weitergeleitete Datenverkehr über die öffentliche WAN-IP-Adresse von Router B ins Internet. Dies gilt auch, wenn auf Router B der VPN-Client aktiviert ist. Der Datenverkehr durchläuft den VPN-Client-Tunnel von Router B nicht.

## Schnelleinrichtung {#quick-setup}

In diesem Beispiel richten wir mit **Flint 2 (GL-MT6000)** und **Beryl AX (GL-MT3000)** ein GoodPAS-Netzwerk ein.

Flint 2 dient als Heimrouter (Hauptknoten). Beryl AX dient als Reiserouter (Client-Knoten) und leitet den Internetverkehr über Flint 2 weiter.

![Netzwerkaufbau](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Stellen Sie auf Flint 2 eine Internetverbindung her.

    Melden Sie sich im Web-Admin-Panel von Flint 2 an und öffnen Sie die Seite **INTERNET**. Stellen Sie die Verbindung über eine der unterstützten Methoden her: Ethernet, Repeater, Tethering oder Mobilfunk.

    Im folgenden Beispiel ist Flint 2 per Ethernet-Kabel mit dem Modem des Internetanbieters Hong Kong Broadband Network Ltd verbunden.

    ![Internetverbindung des Heimrouters](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Erstellen Sie einen Zugangscode.

    Öffnen Sie im Web-Admin-Panel von Flint 2 **CLOUD SERVICES** -> **GoodPAS** und klicken Sie auf **Get Started**.

    ![Einrichtung des Hauptknotens](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    Klicken Sie unter **Client Invitations** auf **Generate Access Code**.

    ![Zugangscode erstellen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    Mit dem generierten Zugangscode können Sie einen GL.iNet-Reiserouter oder ein Gerät mit der GoodPAS-App mit diesem Hauptknoten verbinden.

    In der GoodPAS-App auf einem Mobilgerät können Sie zum Verbinden auch den QR-Code scannen.

    **Hinweis**: Der Zugangscode ist **30** Minuten lang gültig. Nach Ablauf müssen Sie einen neuen Code generieren. Es können bis zu 5 ausstehende Zugangscodes gleichzeitig vorhanden sein. Wenn das Limit erreicht ist, löschen Sie einen ungenutzten Code, bevor Sie einen neuen generieren.

    ![Generierter Zugangscode](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Stellen Sie auf Beryl AX eine Internetverbindung her.

    Melden Sie sich im Web-Admin-Panel von Beryl AX an und öffnen Sie die Seite **INTERNET**. Stellen Sie die Verbindung über eine der unterstützten Methoden her: Ethernet, Repeater, Tethering oder Mobilfunk.

    Im folgenden Beispiel ist Beryl AX mit dem persönlichen Hotspot eines iPhone 17 in Shenzhen verbunden, das das Netz von China Unicom in der Provinz Guangdong nutzt.

    ![Internetverbindung des Reiserouters](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Geben Sie den Zugangscode ein.

    Öffnen Sie im Web-Admin-Panel von Beryl AX **CLOUD SERVICES** -> **GoodPAS** und klicken Sie auf **Get Started**.

    ![Einrichtung des Client-Knotens](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Geben Sie den in Schritt 2 erstellten Zugangscode ein.

    ![Zugangscode eingeben](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Warten Sie, bis die Überprüfung abgeschlossen ist.

    ![Überprüfung läuft](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX stellt daraufhin die Verbindung zu Flint 2 her. Sie können nun sicher über Ihr Heimnetzwerk auf das Internet zugreifen.

5. Verwalten Sie die GoodPAS-Verbindung.

    Auf dem Reiserouter können Sie den Verbindungsstatus prüfen, die Verbindungsgeschwindigkeit messen und WLAN-Einstellungen synchronisieren.

    ![Verbindungsstatus am Reiserouter](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    Auf dem Heimrouter können Sie verbundene Geräte und deren Verbindungsdauer anzeigen, Geräte trennen und abgelaufene Zugangscodes verwalten.

    ![Verbindungsstatus am Heimrouter](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## Verbindung prüfen {#test-connectivity}

1. Verbinden Sie einen Laptop oder ein Smartphone mit dem WLAN von Beryl AX.

2. Öffnen Sie im Browser [ipcheck.ing](https://ipcheck.ing/){target="_blank"} oder eine andere Website zur Abfrage der IP-Adresse.

    Dort erscheint die öffentliche IP-Adresse von Flint 2. Beryl AX greift in diesem Fall über Flint 2 auf das Internet zu.

    ![Öffentliche IP-Adresse von Flint 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Trennen Sie die GoodPAS-Verbindung auf Beryl AX und laden Sie die Webseite neu, um die IP-Adresse erneut abzufragen.

    Nun erscheint die öffentliche IP-Adresse von Beryl AX. Beryl AX greift in diesem Fall über sein lokales Netzwerk auf das Internet zu.

    ![Öffentliche IP-Adresse von Beryl AX](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Verbindungsgeschwindigkeit messen {#link-speed-test}

Mit **Link Speed Test** messen Sie die Geschwindigkeit der GoodPAS-Verbindung zwischen Hauptknoten und Client-Knoten.

**Hinweis**: Der Test misst den Durchsatz der GoodPAS-Verbindung. Die tatsächliche Geschwindigkeit Ihres Internetanschlusses wird dabei nicht gemessen.

![Verbindungsgeschwindigkeit messen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Klicken Sie auf **Run Speedtest** und warten Sie auf die Ergebnisse.

![Messergebnisse](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency** gibt die Verzögerung der Verbindung in Millisekunden (ms) an.

- **Link Speed** gibt die Verbindungsgeschwindigkeit in Megabit pro Sekunde (Mbit/s) an.

- **Last Time** zeigt Datum und Uhrzeit der letzten Messung an.

## WLAN-Einstellungen synchronisieren {#sync-wireless-settings}

Über **Sync Wireless Settings** kann der Reiserouter (Client-Knoten) WLAN-Namen (SSIDs) und Passwörter vom Heimrouter (Hauptknoten) übernehmen. Geräte, auf denen diese Zugangsdaten gespeichert sind, können sich ohne erneute Eingabe verbinden.

**Hinweis**: Diese Funktion ist nur auf Routern verfügbar, die als Client-Knoten konfiguriert sind.

Klicken Sie in diesem Abschnitt auf **Get Now**, um die verfügbaren WLAN-Netze des Heimrouters abzurufen.

![WLAN-Einstellungen abrufen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Wählen Sie eines oder mehrere Netze aus. Wenn Sie beispielsweise nur das 5-GHz-Netz des Heimrouters auswählen, übernimmt das 5-GHz-Netz des Reiserouters dessen WLAN-Namen und Passwort. Klicken Sie auf **Sync**.

![WLAN-Netze zur Synchronisierung auswählen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

Das synchronisierte WLAN-Netz wird anschließend in diesem Abschnitt angezeigt.

![Synchronisiertes WLAN-Netz](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

Auf der Seite **WIRELESS** des Reiserouters können Sie die aktualisierten WLAN-Einstellungen prüfen. Nicht ausgewählte Netze behalten ihre bisherigen Einstellungen.

![Aktualisierte WLAN-Einstellungen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. Die Synchronisierung ändert nur die ausgewählten WLAN-Netze auf dem Reiserouter. Geräte in einem betroffenen Netz können die Verbindung verlieren und müssen sich gegebenenfalls mit den synchronisierten Zugangsdaten erneut verbinden.

    2. Beim Trennen der GoodPAS-Verbindung oder beim Zurücksetzen von GoodPAS auf dem Reiserouter werden die bisherigen WLAN-Einstellungen nicht automatisch wiederhergestellt. Ändern Sie die Einstellungen bei Bedarf manuell auf der Seite **WIRELESS**.

## Zugriffsmodus {#access-mode}

Klappen Sie auf dem Reiserouter **Access Mode** auf, um **Visible on LAN** nach Bedarf zu aktivieren oder zu deaktivieren.

![Sichtbarkeit im LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Aktiviert**: Ihre Geräte können direkt mit lokalen Geräten kommunizieren. Der gesamte Internetverkehr läuft weiterhin über den verschlüsselten Tunnel. Der Zugriff auf das lokale Netzwerk des Hauptknotens ist möglicherweise nicht verfügbar.

- **Deaktiviert**: Ihre Geräte sind für andere Geräte im lokalen Netzwerk des Client-Knotens verborgen. Lokale Dienste wie CarPlay, Bildschirmfreigabe und Smart-Home-Verbindungen funktionieren möglicherweise nicht. Sie können auf das lokale Netzwerk des Hauptknotens zugreifen. Der gesamte Internetverkehr läuft über den verschlüsselten Tunnel.

## Häufig gestellte Fragen {#faq}

1. **Welches Format hat der dynamische Zugangscode und wie lange ist er gültig?**

    Der Code besteht aus 8 Großbuchstaben und ist **30** Minuten lang gültig.

2. **Kann ich denselben Zugangscode für mehrere Geräte verwenden?**

    Jeder Zugangscode ist nur für die Verbindung eines einzelnen Geräts verwendbar. Erstellen Sie für jedes weitere Gerät einen neuen Code.

3. **Was geschieht mit einem Client-Knoten, wenn ich ihn aus der GoodPAS-Clientliste des Hauptknotens entferne?**

    Der Client-Knoten wird von GoodPAS getrennt und nutzt für den Internetzugang sein lokales Netzwerk. Für eine erneute Verbindung erstellen Sie auf dem Hauptknoten einen neuen Zugangscode und geben ihn auf dem Client-Knoten ein.

4. **Wann wechselt der Reiserouter in den Wartezustand?**

    Der Reiserouter wechselt in den Wartezustand, wenn der Hauptknoten seine Internetverbindung verliert.

5. **Was bewirkt die Schaltfläche zum Zurücksetzen oben rechts auf der GoodPAS-Seite des Reiserouters?**

    Sie löscht alle aktuellen GoodPAS-Einstellungen des Reiserouters und trennt die sichere Verbindung. Der Reiserouter zeigt wieder die Seite **GoodPAS** an. Dieser Vorgang lässt sich nicht rückgängig machen.

    ![Client-Knoten zurücksetzen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Was geschieht mit dem Reiserouter, wenn ich GoodPAS auf dem Heimrouter zurücksetze?**

    Verbundene Clients werden entfernt und greifen über ihre lokalen Netzwerke auf das Internet zu. Der Heimrouter zeigt wieder die Seite **GoodPAS** an.

    ![Hauptknoten zurücksetzen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Warum können Geräte mit der GoodPAS-App keine Verbindung zu meinem Heimrouter herstellen?**

    Stellen Sie sicher, dass auf dem Heimrouter Firmware v4.11.1 oder neuer installiert und der Zugangscode unbenutzt und noch gültig ist. Erstellen Sie einen neuen Code, wenn der bisherige bereits verwendet wurde oder abgelaufen ist.

---

Weitere Hilfe erhalten Sie im [Community-Forum](https://forum.gl-inet.com){target="_blank"} oder über unser [Kontaktformular](https://www.gl-inet.com/contacts/){target="_blank"}.
