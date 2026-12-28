# Mango (GL-MT300N-V2) Benutzerhandbuch {#mango-gl-mt300n-v2-user-guide}

## Sicherheitshinweise {#safety-information}

Lesen Sie vor der Verwendung des Geräts alle nachstehenden Sicherheitsinformationen sorgfältig durch. Die nachfolgenden Sicherheitsempfehlungen können nicht sämtliche möglicherweise auftretenden Gefahrensituationen abdecken.

Installieren oder verwenden Sie das Gerät nicht in Umgebungen mit hohen Temperaturen, starker Staubentwicklung, schädlichen Gasen, Brandgefahr, Explosionsgefahr, starken elektromagnetischen Störungen, instabiler Netzspannung, starken Vibrationen oder starker Lärmeinwirkung.

Installieren oder verwenden Sie das Gerät nicht in feuchten Umgebungen, in denen Wasseransammlungen, eindringendes Wasser, Tropfwasser oder Kondensat auftreten können, da dies einen Stromschlag verursachen kann.

Elektromagnetische Störungen können von jedem Gerät ausgehen, das elektromagnetische Signale aussendet. Um Störungen medizinischer Geräte zu vermeiden, befolgen Sie beim Betrieb dieses Geräts insbesondere in Krankenhäusern, ambulanten Gesundheitszentren, Arztpraxen und sonstigen medizinischen Einrichtungen die Anweisungen und Vorgaben des autorisierten Personals, um eine Beeinflussung empfindlicher medizinischer Geräte auszuschließen.

Sofern das Gerät mit einem Netzteil ausgeliefert wird, verwenden Sie zur Stromversorgung ausschließlich das mitgelieferte Netzteil.

Sofern das Gerät mit einem Bildschirm ausgestattet ist und dieser Risse oder Beschädigungen aufweist, verwenden Sie das Gerät nicht weiter. Gebrochenes Glas oder gebrochener Kunststoff kann zu Verletzungen an Händen oder im Gesicht führen.

Sofern das Gerät mit einer Batterie ausgestattet ist, verwenden Sie ausschließlich Batterien, die den Anforderungen der Spezifikation entsprechen. Weist die Batterie sichtbare Beschädigungen auf, tauschen Sie sie aus, da es andernfalls zu Personenschäden kommen kann. Funkendgeräte dürfen nur bei geschlossener Batterieabdeckung betrieben werden.

Bewahren Sie kleine Batterien und Kleinteile, die verschluckt werden könnten, für Kinder unzugänglich auf. Das Verschlucken einer Batterie kann schwere Verletzungen verursachen; nehmen Sie in diesem Fall unverzüglich ärztliche Hilfe in Anspruch.

Vermeiden Sie ein häufiges Umstellen des Geräts. Schalten Sie vor jedem Bewegen oder Transportieren sämtliche Stromversorgungen aus und ziehen Sie alle Netz- und Anschlusskabel ab.

Überlastete Steckdosen, Verlängerungskabel und Steckdosenleisten können Brände und Stromschläge verursachen.

Durch Wärmestau kann sich das Gerät übermäßig erhitzen. Stellen Sie das Gerät daher nicht auf Teppiche oder weiche Unterlagen und sorgen Sie für eine ausreichende Luftzirkulation im Umfeld des Geräts. Stellen Sie das Gerät nicht auf Oberflächen von Gegenständen, die empfindlich auf Wärme reagieren.

Um den einwandfreien Betrieb des Geräts zu gewährleisten, beachten Sie die in den technischen Daten angegebene zulässige Betriebsumgebungstemperatur des Geräts.

Unsachgemäßes Öffnen oder unsachgemäße Instandsetzung kann den Benutzer des Geräts gefährden.

Schalten Sie bei einem Störfall zuerst den Netzschalter aus.

## Produktübersicht {#product-overview}

Mango (GL-MT300N-V2) ist ein Mini-Router im Taschenformat, der für den mobilen Einsatz und Reisen entwickelt wurde und drahtlose Übertragungsraten von bis zu 300 Mbit/s unterstützt. Mango bietet erweiterte Sicherheitsfunktionen, darunter Unterstützung für OpenVPN, WireGuard® und einen DNS-Server. Sie können damit nicht nur ein öffentliches Netzwerk in ein privates Wi-Fi für sicheres Surfen umwandeln, sondern auch VPN-Konfigurationsdateien von mehr als 30 VPN-Dienstanbietern hochladen und den Router als VPN-Client verwenden, um eine zusätzliche Ebene für Datenschutz und Sicherheit durch verschlüsselten Datenverkehr zwischen Ihrem Gerät und dem VPN-Server bereitzustellen.

![mt300n-v2 illustration](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-mt300n-v2/product_info/mt300n_v2_overview.png){class="glboxshadow"}

## So richten Sie Mango ein {#how-to-set-up-mango}

Um Mango einzurichten, verwenden Sie eine der vier unterstützten Internetverbindungsmethoden: Ethernet, Repeater, Tethering und Cellular. Folgen Sie den untenstehenden Schritten.

### 1. Einschalten {#1-power-on}

Stecken Sie das Micro-USB-Stromkabel in den Stromanschluss des Routers, verbinden Sie das andere Ende mit einem 5V/2A-Netzadapter (nicht im Lieferumfang enthalten) und stecken Sie ihn in eine Steckdose.

### 2. Gerät verbinden {#2-connect-device}

Verbinden Sie ein Gerät, z. B. einen Computer, Laptop oder ein Smartphone, per Wi-Fi oder Ethernet mit dem Router.

- Ethernet

    Verbinden Sie Ihr Gerät per Ethernet-Kabel mit dem LAN-Port des Routers.

- Wi-Fi

    Öffnen Sie auf Ihrem Gerät Einstellungen -> WLAN, suchen Sie in der Liste der verfügbaren Netzwerke den Wi-Fi-Netzwerknamen Ihres Routers und geben Sie das Passwort ein. Den Standard-Netzwerknamen und das Standard-Passwort finden Sie auf dem Etikett an der Unterseite des Routers.

### 3. Im Web-Admin-Panel anmelden {#3-log-in-to-web-admin-panel}

Öffnen Sie einen Webbrowser, geben Sie `192.168.8.1` in die Adressleiste ein und melden Sie sich an. Wählen Sie Ihre Sprache aus und legen Sie Ihr Admin-Passwort fest. Klicken Sie anschließend auf **Apply**.

Bitte beachten Sie: Wenn Sie die Wi-Fi-Daten ändern, müssen Sie Ihr Gerät mit den aktualisierten Zugangsdaten erneut mit dem Wi-Fi des Routers verbinden.

### 4. Internet einrichten {#4-internet-setup}

**Hinweis:** Die folgenden Anweisungen gelten für Benutzer, die den Router über das GL.iNet Web-Admin-Panel konfigurieren. Wenn Sie lieber die GL.iNet-App verwenden möchten, [laden Sie die App herunter](https://www.gl-inet.com/app/){target="_blank"} und folgen Sie den Anweisungen auf dem Bildschirm.

Richten Sie Mango mit einer der unterstützten Internetverbindungsmethoden ein: Ethernet, Repeater, Tethering und Cellular. Wenn Sie die Funktion [Multi-WAN](../../interface_guide/multi-wan.md) verwenden möchten, richten Sie bitte mehr als eine Internetverbindung ein.

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-mt300n-v2/internet_setup/ethernet.png){class="glboxshadow"}
    
    Verbinden Sie den WAN-Port Ihres Routers per Ethernet-Kabel mit einem vorgelagerten Gerät, beispielsweise einem Modem.
    
    Sobald die Internetverbindung erfolgreich hergestellt wurde, erscheint im Ethernet-Bereich auf der Seite INTERNET ein grüner Punkt. Weitere Informationen finden Sie unter [Über ein Ethernet-Kabel eine Verbindung zum Internet herstellen](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-mt300n-v2/internet_setup/repeater.png){class="glboxshadow"}

    1. Suchen Sie auf der Seite INTERNET des Web-Admin-Panels den Bereich Repeater und klicken Sie auf **Connect**.
    2. Wählen Sie ein Wi-Fi-Netzwerk aus den verfügbaren Netzwerken aus.
    3. Geben Sie das Passwort ein und klicken Sie dann auf **Apply**.
    
    Sobald die Internetverbindung erfolgreich hergestellt wurde, erscheint im Repeater-Bereich auf der Seite INTERNET ein grüner Punkt. Weitere Informationen finden Sie unter [Über ein vorhandenes Wi-Fi-Netzwerk eine Verbindung zum Internet herstellen](../../interface_guide/internet_repeater.md).

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-mt300n-v2/internet_setup/tethering.png){class="glboxshadow"}

    1. Verbinden Sie Ihr Mobilgerät, z. B. ein Smartphone oder einen USB-Dongle, per USB-Kabel mit dem USB-Port des Routers.
    2. Öffnen Sie auf Ihrem Mobilgerät die Einstellungen und aktivieren Sie USB Tethering.
    3. Klicken Sie auf der Seite INTERNET des Web-Admin-Panels im Abschnitt Tethering auf **Connect**.
    
    Sobald die Internetverbindung erfolgreich hergestellt wurde, erscheint im Tethering-Bereich auf der Seite INTERNET ein grüner Punkt. Weitere Informationen finden Sie unter [Über USB-Tethering eine Verbindung zum Internet herstellen](../../interface_guide/internet_tethering.md).

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-mt300n-v2/internet_setup/usb_modem.png){class="glboxshadow"}

    Diese Methode eignet sich, um die Internetverbindung eines USB-Modems mit allen verbundenen Geräten zu teilen.

    1. Schließen Sie ein mobilfunkfähiges USB-Modem an den USB-Port des Routers an.
    2. Suchen Sie auf der Seite INTERNET des Web-Admin-Panels den Bereich Cellular und klicken Sie auf **Connect**.
    3. Sobald die Internetverbindung erfolgreich hergestellt wurde, erscheint im Cellular-Bereich auf der Seite INTERNET ein grüner Punkt.

    Weitere Informationen finden Sie unter [Über ein USB-Modem eine Verbindung zum Internet herstellen](../../interface_guide/internet_cellular.md).

---

Die folgenden Abschnitte beschreiben die einzelnen Menüs in der linken Navigationsleiste des Web-Admin-Panels von Mango.

## Internet {#internet}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **INTERNET**.

Diese Seite zeigt den Status der Internetverbindung Ihres Routers, den Wi-Fi-Status und die Anzahl der verbundenen Geräte an. Außerdem können Sie je nach Routermodell bis zu vier Internetzugangsmethoden konfigurieren: Ethernet, Repeater, Tethering und Cellular. Weitere Informationen finden Sie unter [Internet](../../interface_guide/internet.md).

## WLAN {#wireless}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **WIRELESS**.

Die Wireless-Seite ermöglicht die Konfiguration der Einstellungen für die 2.4 GHz-Wi-Fi-Netzwerke, darunter die Aktivierung von Wi-Fi, die Sendeleistung, der Wi-Fi-Name (SSID), der Wi-Fi-Sicherheitsmodus und das Passwort, die Sichtbarkeit der SSID sowie Wi-Fi-Modus, Bandbreite und Kanal. Weitere Informationen finden Sie unter [Wireless](../../interface_guide/wireless_v4.8.md).

## Clients {#clients}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **CLIENTS**.

Auf der Seite Clients werden Informationen zu verbundenen Geräten angezeigt. Für jeden Client sehen Sie den Namen, IP- und MAC-Adressen, Download- und Upload-Geschwindigkeiten, das gesamte Datenvolumen sowie die Möglichkeit, den Client zu blockieren oder weitere Aktionen auszuführen. Weitere Informationen finden Sie unter [Clients](../../interface_guide/clients.md).

## VPN {#vpn}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **VPN**.

Ein VPN (virtuelles privates Netzwerk) erstellt einen sicheren, verschlüsselten Tunnel zwischen Ihrem Gerät und dem VPN-Server. Es bietet dem VPN-Client zusätzlichen Datenschutz und zusätzliche Sicherheit und ermöglicht Ihnen den Zugriff auf ein entferntes Netzwerk auf der VPN-Serverseite.

OpenVPN ist ein quelloffenes VPN-Protokoll, das mithilfe virtueller privater Netzwerke sichere Site-to-Site- oder Punkt-zu-Punkt-Verbindungen herstellt.

WireGuard® ist ein einfaches, schnelles und modernes VPN, das modernste Kryptografie verwendet. Es soll schneller, einfacher, schlanker und nützlicher als IPSec sein und dabei die damit verbundene Komplexität vermeiden.

Klicken Sie auf die folgenden Registerkarten, um mehr über die VPN-Funktionen auf GL.iNet-Routern zu erfahren.

=== "VPN Dashboard"

    Das VPN Dashboard zeigt Details zur VPN-Verbindung an, darunter Routing-Regeln, den verbundenen Server, Datenverkehrsstatistiken, die virtuelle Client-IP und das Verbindungsprotokoll. Außerdem können Sie erweiterte Einstellungen wie VPN Kill Switch, IP-Maskierung und MTU konfigurieren. Weitere Informationen finden Sie unter [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "OpenVPN Client"

    Auf der Seite OpenVPN Client können Sie sich beim integrierten VPN-Dienst NordVPN anmelden und dessen Profile für eine VPN-Verbindung herunterladen. Wenn Sie andere VPN-Dienste abonniert haben, können Sie Ihre Konfigurationsdateien auch manuell hochladen. Weitere Informationen finden Sie unter [OpenVPN Client](../../interface_guide/openvpn_client.md).

=== "OpenVPN Server"

    Auf der Seite OpenVPN Server können Sie Ihren Router als OpenVPN-Server einrichten. Parameter wie Tunnel-IP, Übertragungsprotokoll, Listening-Port und Authentifizierungsmethode können Sie direkt auf der Seite anpassen, bevor Sie die Konfigurationsdatei exportieren, mit der Ihr Client die Verbindung herstellt. Weitere Informationen finden Sie unter [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Client"

    Auf der Seite WireGuard Client können Sie sich bei integrierten VPN-Diensten anmelden und deren Profile für eine VPN-Verbindung herunterladen. Wenn Sie andere VPN-Dienste abonniert haben, können Sie Ihre Konfigurationsdateien auch manuell hochladen. Weitere Informationen finden Sie unter [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "WireGuard Server"

    Auf der Seite WireGuard Server können Sie Ihren Router als WireGuard-Server einrichten. Parameter wie Tunnel IP, Listen Port und PrivateKey&PublicKey können Sie direkt auf der Seite anpassen, bevor Sie die Konfigurationsdatei exportieren, mit der Ihr Client die Verbindung herstellt. Weitere Informationen finden Sie unter [WireGuard Server](../../interface_guide/wireguard_server.md).

## Anwendungen {#applications}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **APPLICATIONS**.

=== "Plug-ins"

    Plug-ins sind Zusatzfunktionen, die die Funktionalität Ihres Routers erweitern. Weitere Informationen finden Sie unter [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) erkennt und aktualisiert die mit einer Domain verknüpfte IP-Adresse automatisch in Echtzeit. Dabei wird ein Domainname der dynamischen öffentlichen IP-Adresse Ihres Routers zugeordnet, sodass Sie ohne statische IP-Adresse aus der Ferne auf Ihr Netzwerk zugreifen können. Weitere Informationen finden Sie unter [Dynamic DNS](../../interface_guide/ddns.md).

=== "GoodCloud"

    Der Cloud-Management-Dienst [GoodCloud](https://www.goodcloud.xyz){target="_blank"} von GL.iNet bietet eine einfache und unkomplizierte Möglichkeit, per Fernzugriff auf GL.iNet-Router zuzugreifen und sie zu verwalten. Weitere Informationen finden Sie unter [GoodCloud](../../interface_guide/cloud.md).

## Netzwerk {#network}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **NETWORK**.

=== "Firewall"

    Die Seite Firewall bietet wichtige Sicherheitsverbesserungen für Ihr Netzwerk. Sie umfasst Funktionen wie Port Forwarding, Open Ports und DMZ. Mit diesen Werkzeugen können Sie den Datenverkehr Ihres Netzwerks verwalten, anpassen und dessen Sicherheit erhöhen.

    * Port Forwarding: Leiten Sie bestimmten Datenverkehr aus dem Internet an festgelegte Geräte in Ihrem Netzwerk weiter, um beispielsweise den Zugriff auf Spieleserver oder Webserver zu ermöglichen.
    * Open Ports: Überwachen und steuern Sie, welche Ports an Ihrem Router geöffnet sind, um unbefugten Zugriff und potenzielle Sicherheitsbedrohungen zu verhindern.
    * DMZ (Demilitarized Zone): Machen Sie ein Gerät aus dem Internet erreichbar, indem Sie den gesamten eingehenden Datenverkehr an dieses Gerät weiterleiten.

    Weitere Informationen finden Sie unter [Firewall](../../interface_guide/firewall.md).

=== "Multi-WAN"

    Multi-WAN ist eine Netzwerkfunktion, mit der Sie Ihren Router gleichzeitig mit mehreren Internetverbindungen, z. B. Cellular, Repeater und Ethernet, einrichten können. Wenn Ihre aktuelle Internetverbindung ausfällt, wechselt der Router automatisch zu einer anderen Internetverbindung. So bleibt der Internetzugang reibungslos und unterbrechungsfrei. Weitere Informationen finden Sie unter [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Auf der Seite LAN können Sie die Einstellungen des lokalen Netzwerks Ihres Routers verwalten und konfigurieren. Zu den wichtigsten Funktionen dieser Seite gehören:

    * Router IP Address: Ändern Sie die IP-Adresse Ihres Routers, damit sie besser zu Ihrer Netzwerkkonfiguration passt.
    * Netmask: Legen Sie die Subnetzmaske für Ihr Netzwerk fest, die Größe und Bereich der IP-Adressen bestimmt.
    * DHCP: Aktivieren oder konfigurieren Sie das Dynamic Host Configuration Protocol, das Geräten in Ihrem Netzwerk automatisch IP-Adressen zuweist.
    * Address Reservation: Reservieren Sie bestimmte IP-Adressen für einzelne Geräte, damit diese vom DHCP-Server immer dieselbe IP-Adresse erhalten.

    Weitere Informationen finden Sie unter [LAN](../../interface_guide/lan.md).

<br>

=== "DNS"

    Die DNS-Seite bietet Optionen zur Anpassung der Domain-Name-System-Einstellungen Ihres Routers und verbessert dadurch sowohl Sicherheit als auch Leistung. Zu den wichtigsten Funktionen dieser Seite gehören:

    * Encrypted DNS: Konfigurieren Sie verschlüsseltes DNS, um Ihre Browserdaten vor Überwachung oder Manipulation zu schützen und so Datenschutz und Sicherheit zu gewährleisten.
    * Manual DNS: Legen Sie DNS-Server Ihrer Wahl manuell fest, um DNS-Abfragen individuell zu steuern und unter Umständen schnellere Auflösungszeiten zu erreichen.
    * DNS Proxy: Aktivieren Sie den DNS-Proxy, um DNS-Anfragen Ihrer Geräte über einen bestimmten DNS-Server zu leiten und eine zusätzliche Kontrollschicht über den DNS-Datenverkehr zu erhalten.

    Mit diesen Einstellungen können Sie die DNS-Leistung und -Sicherheit Ihres Netzwerks an Ihre Anforderungen anpassen. Weitere Informationen finden Sie unter [DNS](../../interface_guide/dns.md).

=== "Network Mode"

    Die Seite Network Mode ermöglicht es Ihnen, Ihren Router in verschiedenen Modi zu betreiben und so flexibel auf unterschiedliche Netzwerkanforderungen zu reagieren. Die verfügbaren Modi umfassen:

    * Router: Arbeitet als Standardrouter, verwaltet den Datenverkehr zwischen Ihrem lokalen Netzwerk und dem Internet und stellt Funktionen wie NAT, Firewall und DHCP bereit.
    * Access Point: Arbeitet als Access Point und erweitert Ihr bestehendes kabelgebundenes Netzwerk um drahtlose Konnektivität, ohne den Datenverkehr zu routen.
    * Extender: Arbeitet als Reichweitenverlängerer und verstärkt das Signal Ihres bestehenden drahtlosen Netzwerks, um einen größeren Bereich abzudecken und Funklöcher zu beseitigen.
    * WDS (Wireless Distribution System): Ähnlich wie Extender; wählen Sie WDS, wenn Ihr Hauptrouter den WDS-Modus unterstützt.

    Weitere Informationen finden Sie unter [Network Mode](../../interface_guide/network_mode.md).

=== "IPv6"

    Die Seite IPv6 ermöglicht es Ihnen, IPv6-Einstellungen für Ihr Netzwerk zu konfigurieren und damit das neueste Internetprotokoll zu nutzen. Auf dieser Seite können Sie IPv6 aktivieren und aus vier verschiedenen Modi wählen, passend zu Ihren Netzwerkanforderungen:

    * Native: Beziehen Sie direkt von Ihrem ISP eine IPv6-Adresse und nutzen Sie eine direkte und effiziente native IPv6-Verbindung.
    * Passthrough: Lassen Sie IPv6-Datenverkehr durch den Router zu den Geräten in Ihrem Netzwerk durchreichen, ohne dass der Router selbst das IPv6-Routing übernimmt.
    * NAT6: Verwenden Sie Network Address Translation für IPv6 (NAT6), um zwischen internen und externen IPv6-Adressen zu übersetzen, ähnlich wie NAT bei IPv4.
    * Static IPv6: Konfigurieren Sie manuell eine statische IPv6-Adresse für Ihren Router, um eine feste Adresse für konsistente Konnektivität und einfachere Verwaltung von Netzwerkdiensten bereitzustellen.

    Diese Modi bieten flexible IPv6-Konfigurationsoptionen für unterschiedliche Netzwerkumgebungen. Weitere Informationen finden Sie unter [IPv6](../../interface_guide/ipv6.md).

<br>

=== "MAC Address"

    Auf der Seite MAC Address können Sie die mit Ihrem Router verknüpften MAC-Adressen anzeigen und verwalten. Zu den wichtigsten Funktionen dieser Seite gehören:

    * Factory Default: Zeigt die Standard-MAC-Adressen für den Ethernet- und Repeater-Modus des Routers an und dient als Referenz für die ursprünglichen Hardwareeinstellungen.
    * Clone: Klonen Sie die MAC-Adresse eines bestimmten Client-Geräts. Das ist besonders nützlich, wenn der Netzwerkzugang auf bestimmte Geräte beschränkt ist.
    * Manual: Geben Sie manuell eine benutzerdefinierte MAC-Adresse für Ihren Router an. Zusätzlich können Sie mit der Schaltfläche Random eine zufällige MAC-Adresse erzeugen, was mehr Flexibilität und zusätzlichen Datenschutz bietet.

    Mit diesen Funktionen können Sie die MAC-Adressen Ihres Routers effektiv verwalten und so Kompatibilität und Flexibilität in verschiedenen Netzwerkumgebungen sicherstellen. Weitere Informationen finden Sie unter [MAC Address](../../interface_guide/mac_address.md).

=== "Drop-in Gateway"

    Drop-in Gateway erweitert die Funktionen Ihres Hauptrouters um Features, die er möglicherweise nicht besitzt, darunter AdGuard Home, verschlüsseltes DNS und VPN. Weitere Informationen finden Sie unter [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "IGMP Snooping"

    Die Seite IGMP Snooping ermöglicht es Ihnen, Einstellungen zu konfigurieren, die das Multicast-Verkehrsmanagement in Ihrem Netzwerk optimieren. IGMP Snooping lauscht auf IGMP-Protokollpakete, extrahiert Informationen daraus und erstellt sowie pflegt Layer-2-Multicast-Weiterleitungstabellen. Dadurch werden Multicast-Gruppendaten nur an Hosts weitergeleitet, die der Multicast-Gruppe beigetreten sind, und unerwünschter Multicast-Verkehr erreicht keine anderen Hosts.

    Diese Einstellungen helfen, Netzwerkleistung und Effizienz zu optimieren, insbesondere in Umgebungen mit starkem Multicast-Verkehr wie Video-Streaming oder Online-Gaming. Weitere Informationen finden Sie unter [IGMP Snooping](../../interface_guide/igmp_snooping.md).

## System {#system}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **SYSTEM**.

=== "Overview"

    Die Seite Overview bietet einen umfassenden Überblick über den aktuellen Status und die Leistungsdaten Ihres Routers. Auf dieser Seite können Sie Folgendes anzeigen:

    * CPU Average Load: Überwachen Sie die durchschnittliche Auslastung der CPU Ihres Routers, um die Leistung zu beurteilen und mögliche Engpässe zu erkennen.
    * Memory Usage: Prüfen Sie, wie viel Arbeitsspeicher Ihres Routers verwendet wird, um Ressourcen besser verwalten zu können.
    * Flash Usage: Sehen Sie die Auslastung des Flash-Speichers Ihres Routers ein, um sicherzustellen, dass genügend Platz für Firmware- und Konfigurationsdaten vorhanden ist.
    * LED Control: Schalten Sie die LED-Leuchten des Routers ein oder aus, um die optischen Anzeigen des Geräts anzupassen.
    * System Info: Rufen Sie detaillierte Systeminformationen Ihres Routers ab, darunter Firmware-Version, Laufzeit und Netzwerkstatus.
    
    Diese Funktionen bieten wichtige Einblicke und Steuerungsmöglichkeiten, damit Sie den Betrieb Ihres Routers effektiv verwalten und überwachen können. Weitere Informationen finden Sie unter [Overview](../../interface_guide/system_overview.md).

=== "Upgrade"

    Die Seite Upgrade dient dazu, die Firmware Ihres Routers auf die neueste Version zu aktualisieren und so bessere Leistung, höhere Sicherheit und neue Funktionen bereitzustellen. Diese Seite bietet zwei Upgrade-Optionen:

    * Online Upgrade: Prüft automatisch auf dem Server des Herstellers, ob die neueste Firmware-Version verfügbar ist. Wenn eine neuere Version online verfügbar ist, können Sie sie installieren.
    * Local Upgrade: Lädt eine Firmware-Datei manuell von Ihrem Computer hoch, damit Sie Version und Zeitpunkt des Upgrades selbst steuern können.

    Mit diesen Optionen halten Sie Ihren Router mit den neuesten Verbesserungen und Fehlerbehebungen auf dem aktuellen Stand. Weitere Informationen finden Sie unter [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    Die Seite Scheduled Tasks ermöglicht es Ihnen, verschiedene Routerfunktionen auf Basis eines vordefinierten Zeitplans zu automatisieren, was Komfort und Effizienz erhöht. Zu den wichtigsten Funktionen dieser Seite gehören:

    * LED Display Schedule: Legen Sie einen Zeitplan fest, um die LED-Leuchten des Routers automatisch ein- oder auszuschalten und so zu bestimmten Zeiten die Lichtbelastung zu reduzieren.
    * Schedule Reboot: Konfigurieren Sie den Router so, dass er in festgelegten Intervallen automatisch neu startet, um optimale Leistung und Stabilität zu erhalten.
    * 2.4GHz Wi-Fi Status Schedule: Legen Sie einen Zeitplan fest, um das 2,4-GHz-Wi-Fi-Band zu steuern und so Netzwerkverfügbarkeit sowie Stromverbrauch besser zu verwalten.
    
    Diese Zeitplanoptionen geben Ihnen mehr Kontrolle über den Betrieb Ihres Routers und helfen dabei, ihn an Ihre Anforderungen und Vorlieben anzupassen. Weitere Informationen finden Sie unter [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Admin Password"

    Auf der Seite Admin Password können Sie das Passwort für die Administrationsoberfläche Ihres Routers festlegen oder ändern, damit nur autorisierte Benutzer auf die Routereinstellungen zugreifen und sie ändern können. Dieses Passwort ist entscheidend, um die Sicherheit und Integrität Ihres Netzwerks zu wahren und unbefugten Zugriff sowie Konfigurationsänderungen zu verhindern. Weitere Informationen finden Sie unter [Admin Password](../../interface_guide/admin_password.md).

=== "Time Zone"

    Auf der Seite Time Zone können Sie die korrekte Zeitzone für Ihren Router festlegen, damit alle geplanten Aufgaben, Protokolle und Systemereignisse mit Ihrer lokalen Zeit korrekt zeitgestempelt werden. Diese Einstellung ist entscheidend für präzise Aufzeichnungen und die ordnungsgemäße Ausführung zeitbasierter Konfigurationen. Weitere Informationen finden Sie unter [Time Zone](../../interface_guide/time_zone.md).

=== "Toggle Button Settings"

    Auf der Seite Toggle Button Settings können Sie den physischen Kippschalter Ihres Routers konfigurieren und ihm bestimmte Funktionen für schnellen Zugriff und direkte Steuerung zuweisen. Diese Funktion bietet praktische Kurzbefehle für häufig verwendete Aufgaben und Einstellungen, verbessert die Benutzererfahrung und vereinfacht die Routerverwaltung. Weitere Informationen finden Sie unter [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

<br>

=== "Log"

    Die Seite Log bietet Zugriff auf verschiedene Protokolle, die die Aktivitäten und Ereignisse des Routers aufzeichnen und bei der Fehlerbehebung sowie der Leistungsüberwachung helfen. Diese Seite enthält:

    * System Log: Detaillierte Protokolle von Systemereignissen und Aktivitäten.
    * Kernel Log: Protokolle zu Vorgängen und Ereignissen des Kernels.
    * Crash Log: Aufzeichnungen von Systemabstürzen und Fehlern, nützlich zur Diagnose kritischer Probleme.
    * Cloud Log: Protokolle von Interaktionen und Aktivitäten im Zusammenhang mit den in den Router integrierten GoodCloud-Diensten.
    * Nginx Log: Protokolle des Nginx-Webservers, sofern er vom Router verwendet wird, mit Details zum Webverkehr und Serverbetrieb.
    
    Zusätzlich verfügt die Seite über eine Schaltfläche Export Log, mit der Sie alle gesammelten Protokolle zur Analyse durch den technischen Support exportieren können. Diese Funktion ist besonders wertvoll bei der Diagnose komplexer Probleme und beim Einholen professioneller Unterstützung. Weitere Informationen finden Sie unter [Log](../../interface_guide/log.md).

=== "Reset Firmware"

    Die Seite Reset Firmware ermöglicht es Ihnen, die aktuell installierte Firmware-Version Ihres Routers auf die Standardeinstellungen zurückzusetzen, wobei alle benutzerdefinierten Konfigurationen gelöscht werden. Dadurch wird der Router auf die Standardeinstellungen der derzeit installierten Firmware-Version zurückgesetzt. Dies kann bei der Fehlerbehebung hartnäckiger Probleme hilfreich sein oder wenn Sie mit der Standardkonfiguration der aktuellen Firmware neu beginnen möchten. Weitere Informationen finden Sie unter [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Advanced Settings"

    Die Seite Advanced Settings bietet Zugriff auf erweiterte Konfigurationsoptionen über die OpenWrt-LuCI-Oberfläche, sodass erfahrene Benutzer die Einstellungen und Funktionen ihres Routers über die grundlegenden Oberflächenoptionen hinaus fein abstimmen können. Dazu gehören detaillierte Netzwerkkonfigurationen, Firewall-Einstellungen und weitere erweiterte Systemanpassungen. Weitere Informationen finden Sie unter [Advanced Settings](../../interface_guide/advanced_settings.md).
