# Benutzerhandbuch für den Velica 7 Mesh Hub (GL-VB7200BE) {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## Produktübersicht {#product-overview}

Der Velica 7 Mesh Hub (GL-VB7200BE) ist ein Dualband-Router mit Wi-Fi 7 und dient als Hauptrouter des Velica 7 Mesh System. Er bietet eine kombinierte WLAN-Geschwindigkeit von bis zu 7,2 Gbit/s, fünf 2.5GbE-Ethernet-Ports, einen USB-3.0-Anschluss und einen 1,47-Zoll-Touchscreen. Auf dem Touchscreen können Sie den Netzwerkstatus prüfen und grundlegende Mesh-Einstellungen vornehmen. Sie können den Hub einzeln verwenden oder mit Velica 7 Mesh Nodes koppeln, um die WLAN-Abdeckung zu erweitern. Je nach den Gegebenheiten vor Ort können Sie kabelgebundenen oder drahtlosen Backhaul nutzen.

![Anschlüsse des GL-VB7200BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## Touchscreen {#touchscreen}

Scrollen oder wischen Sie horizontal, um die verschiedenen Touchscreen-Ansichten zu sehen.

<div class="gl-touchscreen-gallery" role="region" aria-label="Touchscreen-Ansichten" tabindex="0" markdown="1">

<figure markdown="1">

![Systemstart](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>Systemstart</figcaption>
</figure>

<figure markdown="1">

![Sprachauswahl](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>Sprache auswählen</figcaption>
</figure>

<figure markdown="1">

![Gerät verbinden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Verbinden Sie ein Gerät über WLAN oder ein Ethernet-Kabel mit dem Hub, um die Ersteinrichtung abzuschließen.</figcaption>
</figure>

<figure markdown="1">

![Internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>Status der vier Internetverbindungen</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>Anzahl der mit diesem Hub verbundenen Knoten. Tippen Sie auf <strong>Scan Nodes</strong>, um nach Mesh-Knoten in der Nähe zu suchen.</figcaption>
</figure>

<figure markdown="1">

![Geschwindigkeitstest](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>Mit dem Geschwindigkeitstest können Sie die Download- und Upload-Geschwindigkeit, den Ping und den Bufferbloat prüfen.</figcaption>
</figure>

<figure markdown="1">

![Netzwerkqualität](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Aktivieren Sie Network Quality, um Netzwerklatenz, DNS und Paketverluste in Echtzeit zu überwachen.</figcaption>
</figure>

<figure markdown="1">

![Weitere Einstellungen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Verwalten Sie weitere Einstellungen, unter anderem für WLAN, Clients, VPN und Ports.</figcaption>
</figure>

<figure markdown="1">

![Bildschirm sperren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>Wischen Sie vom oberen Bildschirmrand nach unten, um die Helligkeit anzupassen oder den Bildschirm zu sperren.</figcaption>
</figure>

<figure markdown="1">

![Ansicht beim Aufwecken](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>Beim Aufwecken zeigt der Bildschirm standardmäßig Wochentag, Datum und Uhrzeit an. Sie können diese Ansicht im Web-Admin-Panel anpassen.</figcaption>
</figure>

<figure markdown="1">

![Netzwerk reparieren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption>Halten Sie die Taste <strong>Reset</strong> 4 Sekunden lang gedrückt und lassen Sie sie dann los, um das Netzwerk zu reparieren. Schalten Sie den Hub während dieses Vorgangs nicht aus.</figcaption>
</figure>

<figure markdown="1">

![Werkseinstellungen wiederherstellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption>Halten Sie die Taste <strong>Reset</strong> 10 Sekunden lang gedrückt und lassen Sie sie dann los, um den Hub auf die Werkseinstellungen zurückzusetzen. Schalten Sie den Hub während des Zurücksetzens nicht aus.</figcaption>
</figure>

</div>

## Velica 7 Hub einrichten {#how-to-set-up-velica-7-hub}

Wählen Sie die passende Anleitung für Ihren Lieferumfang.

- **Einzelner Velica 7 Mesh Hub** – Folgen Sie der Anleitung [Einzelnen Hub einrichten](#set-up-a-single-hub).
- **Velica 7 Mesh System** – Folgen Sie für das Set aus einem Hub GL-VB7200BE und zwei Knoten GL-VB3600BE der Anleitung [Mesh-System einrichten](#set-up-the-mesh-system).

### Einzelnen Hub einrichten {#set-up-a-single-hub}

1. Verbinden Sie den Velica 7 Mesh Hub mit Ihrem Internetanschluss und schalten Sie ihn anschließend ein.

    Falls Sie ein Modem verwenden, trennen Sie dessen Netzteil von der Stromversorgung und warten Sie 1 bis 2 Minuten. Schließen Sie das Modem wieder an die Stromversorgung an und warten Sie etwa 2 Minuten, bis es hochgefahren ist.

    Verbinden Sie den LAN-Port des Modems über ein Ethernet-Kabel mit dem standardmäßig als **WAN** konfigurierten Port des Hubs. Wenn Sie Ihren Internetzugang über eine Ethernet-Wanddose beziehen, verbinden Sie diese direkt mit dem Standard-WAN-Port des Hubs.

    Schließen Sie den Hub dann mit dem mitgelieferten 12V/3A-Netzteil an die Stromversorgung an.

    ![Modem anschließen und Hub einschalten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. Verbinden Sie ein Gerät (z. B. einen Computer, Laptop oder ein Smartphone) mit einer der folgenden Methoden mit dem Hub. Sie können auch den Anweisungen auf dem Touchscreen des Hubs folgen.

    - **Ethernet** – Verbinden Sie Ihr Gerät über ein Ethernet-Kabel mit einem LAN-Port des Hubs.<br>
        ![Client über Ethernet verbinden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **WLAN per QR-Code** – Scannen Sie den QR-Code auf dem Etikett an der Unterseite des Hubs und tippen Sie bei Aufforderung auf **Join**.<br>
        ![Client über WLAN per QR-Code verbinden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Manuelle WLAN-Verbindung** – Suchen Sie in der WLAN-Liste Ihres Geräts nach dem voreingestellten WLAN und verbinden Sie sich mit dem auf dem Etikett an der Unterseite des Hubs angegebenen WLAN-Passwort. Den genauen Netzwerknamen Ihres Hubs finden Sie ebenfalls auf dem Etikett.<br>
        ![Client manuell über WLAN verbinden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. Öffnen Sie auf dem verbundenen Gerät einen Webbrowser und geben Sie [http://192.168.8.1](http://192.168.8.1){target="_blank"} in die Adressleiste ein, um das Web-Admin-Panel aufzurufen.

    Wählen Sie oben rechts Ihre bevorzugte Sprache aus und erstellen Sie Ihr Admin-Passwort.

    ![Admin-Passwort](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    Richten Sie anschließend Ihre WLAN-Netzwerke ein und schließen Sie die Ersteinrichtung ab.

    ![WLAN einrichten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    Alternativ können Sie die [GL.iNet-App](https://www.gl-inet.com/app/){target="_blank"} installieren. Verbinden Sie Ihr Smartphone mit dem WLAN des Hubs und melden Sie sich bei Ihrem Konto an. Fügen Sie ein neues Gerät hinzu und folgen Sie den Anweisungen zur Einrichtung in der App.

4. Prüfen Sie die Internetverbindung.

    Rufen Sie auf dem verbundenen Gerät eine Website auf, um den Internetzugang zu prüfen. Sie können den Verbindungsstatus auch auf dem Touchscreen des Hubs oder im Web-Admin-Panel prüfen.

    Falls keine Verbindung zustande kommt, prüfen Sie das Modem und das Ethernet-Kabel. Überprüfen Sie anschließend die Verbindungseinstellungen auf der Seite INTERNET im Web-Admin-Panel. Weitere Informationen finden Sie unter [Ethernet-Verbindung einrichten](../../interface_guide/internet_ethernet.md).

5. (Optional) Für andere Verbindungsarten wie Repeater, Tethering und Mobilfunk finden Sie hier die passenden Anleitungen.

    - [Repeater-Verbindung einrichten](../../interface_guide/internet_repeater.md)

    - [Tethering einrichten](../../interface_guide/internet_tethering.md)

    - [Mobilfunkverbindung einrichten](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Mesh-System einrichten {#set-up-the-mesh-system}

Das Velica 7 Mesh System enthält **einen Hub GL-VB7200BE und zwei Knoten GL-VB3600BE**. Die drei Geräte sind ab Werk gekoppelt, sodass sich die mitgelieferten Knoten automatisch mit dem Hub verbinden können.

1. Schließen Sie zunächst die Ersteinrichtung des Hubs gemäß der Anleitung [Einzelnen Hub einrichten](#set-up-a-single-hub) ab. Vergewissern Sie sich, dass der Hub online ist, bevor Sie die Knoten einschalten.

2. Wählen Sie die passende Art des Backhauls aus.

    - **Drahtloser Backhaul** (empfohlen) – Sie benötigen kein Ethernet-Kabel. Stellen Sie jeden Knoten innerhalb der WLAN-Reichweite des Hubs dort auf, wo Sie zusätzliche Abdeckung benötigen.

    - **Kabelgebundener Backhaul** (optional) – Verbinden Sie einen LAN-Port des Hubs über ein Kabel der Kategorie Cat6/Cat6A oder höher mit einem der beiden Ethernet-Ports eines Knotens. Falls Sie eine Ethernet-Wanddose verwenden, stellen Sie sicher, dass diese mit dem LAN des Hubs verbunden ist.

3. Schließen Sie jeden Knoten mit dem jeweils mitgelieferten 5V/3A-USB-C-Netzteil an die Stromversorgung an.

    Die Knoten treten dem Mesh-Netzwerk automatisch bei und übernehmen den WLAN-Namen und das Passwort des Hubs. Prüfen Sie auf dem Touchscreen des Hubs oder auf der Seite MESH in seinem Web-Admin-Panel, ob beide Knoten online sind.

4. Verbinden Sie Ihre Geräte über WLAN oder Ethernet-Kabel mit dem Mesh-System. Sie können das Mesh-Netzwerk mit Wi-Fi 7 jetzt im ganzen Haus nutzen.

## Am Web-Admin-Panel anmelden {#log-in-to-web-admin-panel}

Melden Sie sich am Web-Admin-Panel des Velica 7 an, um weitere Einstellungen zu verwalten.

Verbinden Sie zunächst ein Gerät (z. B. einen Computer, Laptop oder ein Smartphone) über WLAN oder ein Ethernet-Kabel mit dem Mesh-Netzwerk des Velica 7.

Öffnen Sie dann einen Webbrowser und geben Sie `192.168.8.1` in die Adressleiste ein, um die Anmeldeseite aufzurufen. Geben Sie Ihr Admin-Passwort ein, um sich am Web-Admin-Panel des Velica 7 anzumelden.

Die folgenden Abschnitte beschreiben die einzelnen Menüs in der linken Navigationsleiste des Web-Admin-Panels.

## Internet {#internet}

Wählen Sie links im Web-Admin-Panel **INTERNET** aus.

Diese Seite zeigt den Status der Internetverbindung und des WLANs sowie die Anzahl der verbundenen Geräte an. Je nach Routermodell können Sie bis zu vier Arten des Internetzugangs konfigurieren – Ethernet, Repeater, Tethering und Mobilfunk. Der Einrichtungsassistent kann Sie durch die Konfiguration des Internetzugangs führen. Weitere Informationen finden Sie unter [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Wählen Sie links im Web-Admin-Panel **DNS** aus.

Das Domain Name System (DNS) übersetzt Domainnamen in IP-Adressen, damit Geräte auf Ressourcen im Internet zugreifen können. Der Router leitet DNS-Anfragen verbundener Geräte an einen übergeordneten DNS-Resolver weiter, gibt die Ergebnisse zurück und kann sie lokal zwischenspeichern.

Auf dieser Seite können Sie automatisch vom übergeordneten Netzwerk zugewiesene DNS-Server verwenden oder eigene DNS-Server angeben. Außerdem können Sie DNS-Optionen konfigurieren und statische Hosteinträge hinzufügen. Weitere Informationen finden Sie unter [DNS](../../interface_guide/dns_v4.11.md).

## WLAN {#wireless}

Wählen Sie links im Web-Admin-Panel **WIRELESS** aus.

Auf dieser Seite konfigurieren Sie MLO-WLAN, Hauptnetzwerk, Gastnetzwerk und IoT-Netzwerk. Wählen Sie beim Erstellen eines MLO-WLANs sowohl 2,4 GHz als auch 5 GHz aus. Für das Haupt-, Gast- und IoT-Netzwerk können Sie jedes Frequenzband separat konfigurieren. Weitere Informationen finden Sie unter [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Wählen Sie links im Web-Admin-Panel **MESH** aus.

Die Mesh-Funktion basiert auf dem Standard Wi-Fi EasyMesh™. Sie erweitert die WLAN-Abdeckung im ganzen Haus und ermöglicht nahtloses Roaming. Die beiden im Velica 7 Mesh System enthaltenen Knoten sind ab Werk mit dem Hub gekoppelt und verbinden sich bei der [Einrichtung des Mesh-Systems](#set-up-the-mesh-system) automatisch. Allgemeine Informationen zur Verwaltung der Knoten finden Sie unter [Mesh](../../interface_guide/mesh.md#manage-nodes).

## Clients {#clients}

Wählen Sie links im Web-Admin-Panel **CLIENTS** aus.

Auf dieser Seite sehen Sie Informationen zu den verbundenen Geräten. Für jeden Client werden Name, IP- und MAC-Adresse, Download- und Upload-Geschwindigkeit sowie das gesamte Datenvolumen angezeigt. Sie können den Client sperren oder weitere Aktionen ausführen. Weitere Informationen finden Sie unter [Clients](../../interface_guide/clients.md).

## Cloud-Dienste {#cloud-services}

Wählen Sie links im Web-Admin-Panel **CLOUD SERVICES** aus.

=== "GL.iNet Account"

    Mit Ihrem GL.iNet-Konto können Sie Ihre Geräte und Cloud-Dienste verbinden und verwalten. Es bietet Ihnen einfachen und sicheren Zugriff auf GoodCloud und die glinet App, sodass Sie Ihr Netzwerk jederzeit und von überall aus verwalten können. Weitere Informationen finden Sie unter [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    Mit GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} können Sie einfach aus der Ferne auf GL.iNet-Router zugreifen und diese verwalten. Weitere Informationen finden Sie unter [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS ist eine Netzwerkfunktion für den Fernzugriff und die Geräteverwaltung. Sie wurde speziell für GL.iNet-Router entwickelt und nutzt das AmneziaWG-Protokoll mit integrierter Verschleierung des Datenverkehrs für sichere und stabile Verbindungen. Mit GoodPAS können Sie aus der Ferne auf Ihr Heimnetzwerk zugreifen. Wenn der Heimrouter als GoodPAS-Ausgangsknoten dient, verwendet der über GoodPAS geleitete Internetverkehr die öffentliche WAN-IP-Adresse dieses Routers. Weitere Informationen finden Sie unter [GoodPAS](../../interface_guide/goodpas.md).

## VPN {#vpn}

Wählen Sie links im Web-Admin-Panel **VPN** aus.

Ein VPN (virtuelles privates Netzwerk) erstellt einen sicheren, verschlüsselten Tunnel für den Datenverkehr zwischen Ihrem Gerät und dem VPN-Server. Es bietet dem VPN-Client eine zusätzliche Ebene für Datenschutz und Sicherheit und ermöglicht den Zugriff auf ein entferntes Netzwerk auf der VPN-Serverseite.

Klicken Sie auf die folgenden Registerkarten, um mehr über die VPN-Funktionen von GL.iNet-Routern zu erfahren.

=== "VPN Dashboard"

    Das VPN Dashboard zeigt Details zur VPN-Verbindung an, darunter Routing-Regeln, den verbundenen Server, Datenverkehrsstatistiken, die virtuelle Client-IP und das Verbindungsprotokoll. Außerdem können Sie erweiterte Einstellungen wie VPN Kill Switch, IP-Maskierung und MTU konfigurieren. Weitere Informationen finden Sie unter [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    Die Seite VPN Client Profile vereinfacht die Verwaltung von VPN-Client-Verbindungen. Sie können sich bei integrierten VPN-Diensten anmelden und deren Profile für die VPN-Verbindung herunterladen oder Konfigurationsdateien manuell hochladen, die Sie von der Website eines anderen VPN-Anbieters exportiert haben. Weitere Informationen finden Sie unter [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Informationen zur Einrichtung Ihres Routers als OpenVPN-Client finden Sie unter [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Informationen zur Einrichtung Ihres Routers als WireGuard-Client finden Sie unter [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN ist ein Open-Source-VPN-Protokoll, das mithilfe virtueller privater Netzwerktechniken sichere Site-to-Site- oder Punkt-zu-Punkt-Verbindungen herstellt.

    Velica 7 Mesh Hub und andere GL.iNet-Router unterstützen das OpenVPN-Protokoll und können als OpenVPN-Server eingerichtet werden. Weitere Informationen finden Sie unter [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® ist ein einfaches, schnelles und modernes VPN, das aktuelle Kryptografie nutzt. Es soll schneller, einfacher, schlanker und nützlicher als IPSec sein und dessen Komplexität vermeiden.

    Velica 7 Mesh Hub und andere GL.iNet-Router unterstützen das WireGuard-Protokoll und können als WireGuard-Server eingerichtet werden. Weitere Informationen finden Sie unter [WireGuard Server](../../interface_guide/wireguard_server.md).

## Netzwerk {#network}

Wählen Sie links im Web-Admin-Panel **NETWORK** aus.

=== "Multi-WAN"

    Mit Multi-WAN können Sie mehrere Internetverbindungen einrichten, etwa über Ethernet, Repeater, USB-Tethering und Mobilfunk. Im Modus Failover wechselt der Router bei Ausfall der aktiven Verbindung zu einer anderen verfügbaren Verbindung. Im Modus Load Balance können mehrere Verbindungen gleichzeitig genutzt werden, um die Bandbreite und den Gesamtdurchsatz zu erhöhen. Weitere Informationen finden Sie unter [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Ein LAN (Local Area Network) verbindet Geräte in einem räumlich begrenzten Bereich, etwa in einer Wohnung oder einem Büro. Es ermöglicht eine schnelle Datenübertragung und die gemeinsame Nutzung von Ressourcen, sodass Geräte effizient miteinander kommunizieren können.

    Auf dieser Seite können Sie das Hauptnetzwerk, das Gastnetzwerk, das IoT-Netzwerk und benutzerdefinierte VLANs zentral konfigurieren und verwalten. Sie können mehrere Subnetze erstellen und verwalten, um verschiedene Gerätetypen oder Arten von Datenverkehr voneinander zu trennen. Weitere Informationen finden Sie unter [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    Auf dieser Seite können Sie den Verbindungsstatus jeder Schnittstelle prüfen, die Portrolle der Ethernet-Ports (WAN oder LAN) festlegen und Portdetails wie MAC-Adresse, ausgehandelte Geschwindigkeit und aktuellen Verbindungsstatus anzeigen. Außerdem können Sie physische Schnittstellen den von Ihnen erstellten Subnetzen zuweisen. Weitere Informationen finden Sie unter [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6 (Internet Protocol Version 6) ist die neueste Version des Internetprotokolls und soll IPv4 ablösen. Der wesentlich größere Adressraum bietet eine nahezu unbegrenzte Zahl eindeutiger IP-Adressen für die wachsende Zahl der mit dem Internet verbundenen Geräte. Weitere Informationen finden Sie unter [IPv6](../../interface_guide/ipv6.md).

---

=== "IGMP Snooping"

    IGMP Snooping optimiert das Netzwerk, indem es den Multicast-Datenverkehr in Ethernet-Switches verwaltet und steuert. Weitere Informationen finden Sie unter [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Der Netzwerkmodus bestimmt, welche Rolle und Funktionen ein Router je nach Einsatzbereich übernimmt. Zu den gängigen Modi gehören der Router-, der Extender- und der Access-Point-Modus. Weitere Informationen finden Sie unter [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway ist eine flexible Funktion, mit der Sie einen vorhandenen Hauptrouter erweitern können, ohne ihn zu ersetzen oder neu zu konfigurieren. Wenn Sie einen GL.iNet-Router als Drop-in Gateway einrichten, können Sie der bestehenden Netzwerkinfrastruktur erweiterte Funktionen wie AdGuard Home, VPN und verschlüsseltes DNS hinzufügen.

    Die folgenden Anleitungen beschreiben die Einrichtung des Drop-in Gateways.

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [So richten Sie Drop-in Gateway ein](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    Die Netzwerkbeschleunigung kann die CPU-Last verringern und die Paketweiterleitung beschleunigen. Weitere Informationen finden Sie unter [Network Acceleration](../../interface_guide/network_acceleration.md).

## Datenverkehrssteuerung {#flow-control}

Wählen Sie links im Web-Admin-Panel **FLOW CONTROL** aus.

=== "Network Quality"

    Das Dashboard Network Quality überwacht die Qualität Ihrer Internetverbindung in Echtzeit. Es bewertet das Antwortverhalten, die Latenz und die DNS-Leistung und erkennt Verbindungsabbrüche sowie Paketverluste. Anhand dieser Werte können Sie Instabilitäten und Verbindungsprobleme erkennen, die bei reinen Bandbreitentests möglicherweise unentdeckt bleiben. Weitere Informationen finden Sie unter [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Das Dashboard Data Statistics ordnet die Netzwerknutzung den einzelnen Anwendungen zu und stellt sie grafisch dar. So können Sie den aktuellen und bisherigen Datenverkehr überwachen und die Netzwerknutzung besser nachvollziehen und steuern. Weitere Informationen finden Sie unter [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter klassifiziert den Datenverkehr mithilfe von Deep Packet Inspection (DPI) und blockiert schädliche oder bösartige Websites automatisch, um Ihr Netzwerk zu schützen. Weitere Informationen finden Sie unter [Content Filter](../../interface_guide/content_filter.md).

---

=== "QoS"

    QoS (Quality of Service) optimiert die Bandbreitenverteilung, indem es bei Netzüberlastung wichtige Aktivitäten wie Videoanrufe und Online-Spiele priorisiert. Dadurch sinkt die Latenz und die Gesamtleistung des Netzwerks verbessert sich. QoS gilt für den Datenverkehr lokaler Clients und den Tunnelverkehr des VPN-Clients. Der Datenverkehr, den der Router als VPN-Server empfängt, ist davon ausgenommen. Weitere Informationen finden Sie unter [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) steuert den Netzwerkverkehr des Routers, um Latenz und Bufferbloat zu minimieren. So laufen Online-Spiele und Sprachanrufe flüssiger. Weitere Informationen finden Sie unter [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control hilft Ihnen, die Onlineaktivitäten Ihrer Kinder durch flexible Zeitpläne und Inhaltsbeschränkungen zu verwalten. Sie können ungeeignete Apps und Websites mit einem Klick sperren oder bei Bedarf Domains manuell eingeben. Weitere Informationen finden Sie unter [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Sicherheit {#security}

Wählen Sie links im Web-Admin-Panel **SECURITY** aus.

=== "Security Scan"

    Security Scan überprüft die Sicherheitseinstellungen Ihres Routers und ermittelt eine Sicherheitsbewertung. Sie erhalten Hinweise auf Risiken und Verbesserungsvorschläge. Anhand der Ergebnisse können Sie Ihre Konfiguration anpassen, um die Sicherheit des Routers zu erhöhen. Weitere Informationen finden Sie unter [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    Mit einer ACL (Access Control List) erstellen Sie Regeln, die den Netzwerkverkehr anhand von Verbindungsprotokollen, Geräteadressen und Ports steuern. Damit legen Sie fest, ob der Netzwerkzugriff erlaubt oder blockiert wird. Bei widersprüchlichen ACL-Regeln wendet das System die Regel mit der höheren Priorität an. Weitere Informationen finden Sie unter [ACL](../../interface_guide/acl.md).

=== "Port Forwarding"

    Mit der Portweiterleitung können entfernte Server und Geräte im Internet auf Geräte in einem privaten Netzwerk zugreifen. Weitere Informationen finden Sie unter [Port Forwarding](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    Mit UPnP (Universal Plug and Play) können kompatible LAN-Geräte und Anwendungen automatisch Portzuordnungen auf GL.iNet-Routern anfordern. Diese Zuordnungen leiten eingehenden WAN-Datenverkehr an bestimmte LAN-IP-Adressen und Ports weiter. So können externe Clients ohne manuell konfigurierte Portweiterleitungsregeln auf lokale Dienste zugreifen. Weitere Informationen finden Sie unter [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Unter Admin Access können Sie die folgenden Sicherheitseinstellungen konfigurieren, um Ihr Netzwerk und Ihren Router vor unbefugtem Zugriff zu schützen.

    * Local Access Control – Verwalten und beschränken Sie den Zugriff von Geräten im lokalen Netzwerk auf die Routeroberfläche.
    * Remote Access Control – Konfigurieren und beschränken Sie den Fernzugriff auf die Routeroberfläche über das Internet, um den Schutz vor externen Bedrohungen zu verbessern.
    * Open Ports on Router – Legen Sie fest, welche Ports auf dem Router geöffnet sind, um mögliche Schwachstellen und unbefugte Zugriffe zu begrenzen.

    Weitere Informationen finden Sie unter [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Auf der Seite NAT Mode können Sie Full Cone NAT und SIP ALG (Application Layer Gateway) aktivieren oder deaktivieren. Weitere Informationen finden Sie unter [NAT Mode](../../interface_guide/nat_settings.md).

## Anwendungen {#applications}

Wählen Sie links im Web-Admin-Panel **APPLICATIONS** aus.

=== "Plug-ins"

    Ein Plug-in ist eine Softwarekomponente, die ein vorhandenes Programm um bestimmte Funktionen ergänzt. So können Sie das Programm anpassen und seinen Funktionsumfang erweitern. Weitere Informationen finden Sie unter [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamisches DNS (DDNS) ordnet einen Domainnamen der wechselnden öffentlichen IP-Adresse des Routers zu. Für den Fernzugriff benötigen Sie eine öffentliche IP-Adresse und ein aktiviertes Fernzugriffsprotokoll. Weitere Informationen finden Sie unter [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Ein Netzwerkspeicher ist ein zentraler Datenspeicher, über den mehrere Benutzer und Geräte im Netzwerk auf Dateien zugreifen und diese gemeinsam nutzen können. Weitere Informationen finden Sie unter [Network Storage](../../interface_guide/network_storage.md).

---

=== "AdGuard Home"

    AdGuard Home blockiert Werbung und Tracker im gesamten Netzwerk. Als DNS-Server filtert es unerwünschte Inhalte für alle mit dem Heimnetzwerk verbundenen Geräte. Weitere Informationen finden Sie unter [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale ist ein VPN-Dienst, über den Sie von überall auf Ihre Geräte und Anwendungen zugreifen können. Weitere Informationen finden Sie unter [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier ist eine softwarebasierte Netzwerklösung, mit der Sie sichere virtuelle Netzwerke über das Internet erstellen können. Die Geräte sind dabei so miteinander verbunden, als befänden sie sich im selben lokalen Netzwerk. Weitere Informationen finden Sie unter [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Mit Tor (The Onion Router) kann Ihr Router den für das Internet bestimmten TCP-Datenverkehr verbundener Geräte automatisch durch das Tor-Netzwerk leiten. Auf den einzelnen Geräten ist keine Proxy-Konfiguration erforderlich. Öffentliche Websites, die Sie über Tor aufrufen, sehen anstelle Ihrer öffentlichen IP-Adresse die IP-Adresse des Tor-Ausgangsknotens. Weitere Informationen finden Sie unter [Tor](../../interface_guide/tor.md).

## System {#system}

Wählen Sie links im Web-Admin-Panel **SYSTEM** aus.

=== "Overview"

    Die Seite Overview zeigt den aktuellen Status und die Leistungsdaten Ihres Routers. Hier finden Sie die folgenden Informationen.

    * CPU Average Load – Überwachen Sie die durchschnittliche CPU-Last des Routers, um die Leistung zu beurteilen und mögliche Engpässe zu erkennen.
    * Memory Usage – Prüfen Sie die Belegung des Arbeitsspeichers, um die Ressourcen des Routers zu verwalten.
    * Flash Usage – Prüfen Sie, wie viel Flash-Speicher belegt ist und ob ausreichend Platz für Firmware und Konfigurationsdaten zur Verfügung steht.
    * Device Info – Hier finden Sie Betriebszeit, Hostnamen, Modell, Architektur, OpenWrt-Version, Kernel-Version, Geräte-ID, MAC-Adresse und Seriennummer des Geräts.
    * External Storage – Prüfen Sie den Status angeschlossener externer Speichermedien wie USB-Laufwerke oder TF-Karten.

    Mit diesen Informationen und Funktionen können Sie den Betrieb Ihres Routers überwachen und verwalten. Weitere Informationen finden Sie unter [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Auf der Seite Admin Password verwalten Sie das Passwort für die Verwaltungsoberfläche des Routers, damit nur berechtigte Benutzer Einstellungen ändern können. Weitere Informationen finden Sie unter [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Auf der Seite Upgrade können Sie die Firmware des Routers auf die neueste Version aktualisieren, um von Leistungsverbesserungen, Sicherheitsupdates und neuen Funktionen zu profitieren.

    * Firmware Online Upgrade – Der Router sucht auf dem Server des Herstellers automatisch nach der neuesten Firmware-Version. Wenn ein Update verfügbar ist, können Sie es online installieren.
    * Firmware Local Upgrade – Laden Sie eine Firmware-Datei von Ihrem Computer hoch, um die Version und den Zeitpunkt des Updates selbst zu bestimmen.
    * DPI Online Upgrade – Der Router sucht nach Updates für die DPI-Engine und ihre Signaturdatenbank und aktualisiert beide, damit Data Statistics, Content Filter und andere DPI-basierte Funktionen den Datenverkehr präzise erkennen.

    Weitere Informationen finden Sie unter [Upgrade](../../interface_guide/upgrade.md).

---

=== "Scheduled Tasks"

    Auf der Seite Scheduled Tasks können Sie verschiedene Routerfunktionen nach einem festgelegten Zeitplan automatisieren. Zu den wichtigsten Funktionen gehören die folgenden.

    * LCD Display Schedule – Legen Sie fest, wann sich das LCD des Routers automatisch ein- oder ausschaltet, um störendes Licht zu bestimmten Zeiten zu reduzieren.
    * Schedule Reboot – Lassen Sie den Router in festgelegten Abständen automatisch neu starten, um Leistung und Stabilität zu erhalten.
    * Wi-Fi Status Schedule – Steuern Sie die Verfügbarkeit des WLANs (5 GHz / 2,4 GHz / MLO) nach einem Zeitplan, um den Stromverbrauch zu senken.

    Mit diesen Zeitplänen können Sie den Betrieb des Routers an Ihre Bedürfnisse anpassen. Weitere Informationen finden Sie unter [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    Auf der Seite Display Management verwalten Sie den Touchscreen und die zugehörigen Einstellungen.

    - Function Management – Legen Sie fest, welche Funktionen auf dem Touchscreen angezeigt werden.
    - Wallpaper – Passen Sie das Hintergrundbild und die Ansicht beim Aufwecken an.
    - Brightness – Passen Sie die Helligkeit des Touchscreens mit dem Schieberegler oder durch Eingabe eines Prozentwerts an die Lichtverhältnisse an.
    - Auto Lock – Legen Sie fest, nach welcher Zeit ohne Aktivität der Bildschirm automatisch gesperrt wird. Sie können eine Dauer von 1 bis 30 Minuten einstellen.
    - Screen Always On – Legen Sie fest, ob der Touchscreen dauerhaft eingeschaltet bleibt oder sich bei Inaktivität ausschaltet.
    - Enable Screen Passcode – Legen Sie zum zusätzlichen Schutz des Touchscreens einen Zugangscode fest.

    Weitere Informationen finden Sie unter [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    Stellen Sie auf der Seite Time Zone die Zeitzone des Routers ein, damit alle geplanten Aufgaben, Protokolle und Systemereignisse Zeitstempel in Ihrer Ortszeit erhalten. Die richtige Zeitzone ist für genaue Aufzeichnungen und die korrekte Ausführung zeitgesteuerter Funktionen wichtig.

    Weitere Informationen finden Sie unter [Time Zone](../../interface_guide/time_zone.md).

---

=== "Reset Firmware"

    Auf der Seite Reset Firmware können Sie den Router auf die Standardeinstellungen der aktuell installierten Firmware-Version zurücksetzen. Dabei werden alle benutzerdefinierten Einstellungen gelöscht. Das Zurücksetzen kann helfen, anhaltende Probleme zu beheben oder mit der Standardkonfiguration der aktuellen Firmware neu zu beginnen. Weitere Informationen finden Sie unter [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Auf der Seite Log finden Sie verschiedene Protokolle, die Aktivitäten und Ereignisse des Routers aufzeichnen und Sie bei der Fehlerbehebung und Leistungsüberwachung unterstützen.

    * System Log – Detaillierte Aufzeichnungen zu Ereignissen und Aktivitäten auf Systemebene.
    * Kernel Log – Aufzeichnungen zu Vorgängen und Ereignissen im Kernel.
    * Crash Log – Aufzeichnungen zu Systemabstürzen und Fehlern zur Diagnose kritischer Probleme.
    * Cloud Log – Aufzeichnungen zu Interaktionen und Aktivitäten im Zusammenhang mit den integrierten GoodCloud-Diensten.
    * Nginx Log – Protokolle des Nginx-Webservers mit Details zum Webverkehr und Serverbetrieb, sofern der Router diesen Webserver verwendet.

    Über die Schaltfläche Export Log können Sie alle erfassten Protokolle zur Analyse durch den technischen Support exportieren. So kann der Support Sie bei der Diagnose komplexer Probleme unterstützen.

    Weitere Informationen finden Sie unter [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Über die Seite Advanced Settings gelangen Sie zur OpenWrt-Oberfläche LuCI. Erfahrene Benutzer können dort über die grundlegenden Optionen hinaus detaillierte Netzwerkeinstellungen, Firewall-Einstellungen und weitere Systemeinstellungen anpassen. Weitere Informationen finden Sie unter [Advanced Settings](../../interface_guide/advanced_settings.md).
