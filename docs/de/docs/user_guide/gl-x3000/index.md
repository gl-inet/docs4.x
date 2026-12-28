# Spitz AX (GL-X3000) Benutzerhandbuch {#spitz-ax-gl-x3000-user-guide}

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

Spitz AX (GL-X3000) ist ein Dual-SIM-Wi-Fi-6-Cellular-Gateway, das besonders in abgelegenen Gebieten und auf Reisen schnelle und zuverlässige Verbindungen bietet. Es unterstützt vier Methoden für den Internetzugang: Cellular (SIM-Karten), Ethernet, Repeater und Tethering. Darüber hinaus werden Multi-WAN (Failover und Lastverteilung), VPN (OpenVPN und WireGuard), Parental Control, AdGuard Home, Portweiterleitung, Tailscale und weitere Funktionen unterstützt.

![x3000 interface](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-x3000/hardware_info/gl-x3000_interface.jpg){class="glboxshadow"}

## Lieferumfang {#package-contents}

- 1 x Spitz AX (GL-X3000)
- 1 x Benutzerhandbuch
- 1 x Dankeskarte
- 1 x Ethernet-Kabel
- 1 x Wandmontageset
- 1 x Netzadapter
- 4 x Adapter

![package contents](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-x3000/first_time_setup/x3000_unboxing.jpg){class="glboxshadow"}

## LED-Anzeigen {#led-indicators}

Die folgenden Angaben beschreiben die LED-Zustände bei verschiedenen Ereignissen. Alle Zustände der einzelnen LEDs finden Sie unter [GL-X3000: LED-Status](../../faq/led.md#gl-x3000){target="_blank"}.

| Gerätestatus                                             | Stromversorgung    | Internet          | 2.4GHz            | 5GHz              | Cellular |
| -------------------------------------------------------- | ------------------ | ----------------- | ----------------- | ----------------- | -------- |
| Mit dem Internet verbunden (Cellular aktiv)              | Grün an            | Grün an           | Grün an           | Grün an           | Grün an  |
| Mit dem Internet verbunden (Cellular inaktiv)            | Grün an            | Grün an           | Grün an           | Grün an           | Aus      |
| Keine Internetverbindung                                 | Grün an            | Aus               | Grün an           | Grün an           | Aus      |
| Firmware wird aktualisiert                               | Grün an            | Blinkt alle 0,5 s | Blinkt alle 0,5 s | Blinkt alle 0,5 s | Grün an  |
| Netzwerk zurücksetzen (Reset 5 s gedrückt halten)              | Blinkt jede 1 s    | Grün an           | Grün an           | Grün an           | Grün an  |
| Auf Werkseinstellungen zurücksetzen (Reset 10 s drücken) | Blinkt alle 0,25 s | Grün an           | Grün an           | Grün an           | Grün an  |

**Hinweis:** Wenn eine Internetverbindung besteht und die 2.4GHz- oder 5GHz-LED blinkt, bedeutet dies, dass Wi-Fi-Geräte verbunden sind und aktiv Daten übertragen.

## So richten Sie Spitz AX ein {#how-to-set-up-spitz-ax}

Sehen Sie sich dieses Einrichtungsvideo an oder folgen Sie den untenstehenden Schritten.

<iframe width="560" height="315" src="https://www.youtube.com/embed/64C7dqHG2EI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

!!! note "Bevor Sie beginnen, führen Sie diese Schritte aus (bei Verbindung über Cellular)"

    Für die Verbindung mit dem Internet über Cellular wird mindestens eine Nano-SIM-Karte benötigt. Sobald Sie die Nano-SIM-Karte(n) bereit haben, führen Sie bitte die folgenden Schritte aus:

    1. Aktivieren Sie Ihre SIM-Karte(n), falls dies vom Mobilfunkanbieter verlangt wird.
    2. Schalten Sie Ihren Router aus.
    3. Richten Sie jede SIM-Karte so aus, dass die Metallkontakte zur Oberseite des Routers zeigen und die abgeschrägte Ecke oben rechts liegt. Halten Sie die Karte waagerecht und schieben Sie sie vorsichtig in den Steckplatz, bis sie spürbar einrastet. (**Hinweis:** Es kann jeweils nur eine SIM-Karte aktiv sein. Die andere dient als Reserve.)

        Drücken Sie die SIM-Karte zum Entnehmen erneut hinein und lassen Sie sie los. Sie springt ein Stück heraus und lässt sich dann herausziehen.

### 1. Einschalten {#1-power-on}

Setzen Sie den zweiteiligen Netzadapter zusammen. Schließen Sie ihn an Ihren Router an und stecken Sie ihn in eine Steckdose. Das Gerät startet automatisch.

### 2. Gerät verbinden {#2-connect-device}

Verbinden Sie ein Gerät (z. B. Computer, Laptop oder Smartphone) per Wi-Fi oder Ethernet mit dem Router.

- Ethernet

    Verbinden Sie Ihr Gerät per Ethernet-Kabel mit dem LAN-Port des Routers.

- Wi-Fi

    Suchen Sie auf Ihrem Gerät in der Liste der verfügbaren Netzwerke den Wi-Fi-Netzwerknamen Ihres Routers und geben Sie das Passwort ein. Den Standard-Netzwerknamen und das Standard-Passwort finden Sie auf dem Etikett Ihres Routers.

### 3. Im Web-Admin-Panel anmelden {#3-log-in-to-web-admin-panel}

Öffnen Sie einen Webbrowser, geben Sie `192.168.8.1` in die Adressleiste ein und melden Sie sich an. Wählen Sie Ihre Sprache aus und legen Sie Ihr Admin-Passwort fest. Klicken Sie anschließend auf **Apply**.

Beachten Sie beim Bestätigen der Wi‑Fi-Daten: Wenn Sie die Wi‑Fi-Informationen ändern, müssen Sie Ihr Gerät mit den aktualisierten Zugangsdaten erneut mit dem Wi‑Fi des Routers verbinden.

### 4. Internet einrichten {#4-internet-setup}

**Hinweis:** Die folgenden Anweisungen gelten für Benutzer, die den Router über das GL.iNet Web-Admin-Panel konfigurieren. Wenn Sie lieber die GL.iNet-App verwenden möchten, [laden Sie die App herunter](https://www.gl-inet.com/app/){target="_blank"} und folgen Sie den Anweisungen auf dem Bildschirm.

Richten Sie Spitz AX mit einer der unterstützten Internetverbindungsmethoden ein: Cellular, Ethernet, Repeater und Tethering. Wenn Sie die Funktion [Multi-WAN](../../interface_guide/multi-wan.md) verwenden möchten, richten Sie bitte mehr als eine Internetverbindung ein.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-x3000/internet/x3000_cellular.jpg){class="glboxshadow"}

    Wenn Sie die SIM-Karte bereits in Ihren Router eingesetzt haben, sollte die Internetverbindung automatisch hergestellt werden. Im Cellular-Bereich sollten der Name Ihres Mobilfunkanbieters und ein grüner Punkt angezeigt werden.

    Falls nicht, klicken Sie auf die Option **Auto Setup**, sofern sie angezeigt wird. Weitere Informationen finden Sie unter [Über Cellular eine Verbindung zum Internet herstellen](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models).

    Wie Sie die physische eSIM-Karte auf einem GL.iNet-Router verwenden, erfahren Sie [hier](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md).

    Wenn Probleme auftreten, lesen Sie bitte den [Leitfaden zur Fehlerbehebung bei Cellular-Netzwerken](../../faq/cellular_network_troubleshooting_guide.md).

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-x3000/internet/x3000_ethernet.jpg){class="glboxshadow"}

    Verbinden Sie den WAN-Port Ihres Routers per Ethernet-Kabel mit einem vorgelagerten Gerät, z. B. einem Modem.

    Sobald die Internetverbindung erfolgreich hergestellt wurde, erscheint im Ethernet-Bereich auf der Seite INTERNET ein grüner Punkt. Weitere Informationen finden Sie unter [Über ein Ethernet-Kabel eine Verbindung zum Internet herstellen](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-x3000/internet/x3000_repeater.jpg){class="glboxshadow"}

    1. Suchen Sie auf der Seite INTERNET des Web-Admin-Panels den Bereich Repeater und klicken Sie auf **Connect**.
    2. Wählen Sie ein Wi-Fi-Netzwerk aus den verfügbaren Netzwerken aus.
    3. Geben Sie das Passwort ein und klicken Sie dann auf **Apply**.

    Sobald die Internetverbindung erfolgreich hergestellt wurde, erscheint im Repeater-Bereich auf der Seite INTERNET ein grüner Punkt. Weitere Informationen finden Sie unter [Über ein vorhandenes Wi-Fi-Netzwerk eine Verbindung zum Internet herstellen](../../interface_guide/internet_repeater.md).

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/de/4/user_guide/gl-x3000/internet/x3000_tethering.jpg){class="glboxshadow"}

    1. Verbinden Sie Ihr Mobilgerät, z. B. ein Smartphone oder USB-Dongle, per USB-Kabel mit dem USB-Port des Routers.
    2. Öffnen Sie auf Ihrem Mobilgerät die Einstellungen und aktivieren Sie USB Tethering.
    3. Klicken Sie auf der Seite INTERNET des Web-Admin-Panels im Bereich Tethering auf **Connect**.

    Sobald die Internetverbindung erfolgreich hergestellt wurde, erscheint im Tethering-Bereich auf der Seite INTERNET ein grüner Punkt. Weitere Informationen finden Sie unter [Über USB-Tethering eine Verbindung zum Internet herstellen](../../interface_guide/internet_tethering.md).

---

Die folgenden Abschnitte beschreiben die einzelnen Menüs in der linken Navigationsleiste des Web-Admin-Panels von Spitz AX.

## Internet {#internet}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **INTERNET**.

Diese Seite zeigt den Status der Internetverbindung Ihres Routers, den Wi-Fi-Status und die Anzahl der verbundenen Geräte an. Außerdem können Sie je nach Routermodell bis zu vier Internetzugangsmethoden konfigurieren: Ethernet, Repeater, Tethering und Cellular. Der Setup Wizard führt Sie durch die Einrichtung des Internetzugangs. Weitere Informationen finden Sie unter [Internet](../../interface_guide/internet.md).

## WLAN {#wireless}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **WIRELESS**.

Auf der Seite Wireless können Sie Einstellungen für die 5-GHz- und 2,4-GHz-Wi-Fi-Netzwerke konfigurieren, darunter das Aktivieren von Wi-Fi, das Festlegen der TX-Leistung, das Angeben des Wi-Fi-Namens (SSID), das Aktivieren zufälliger BSSID, die Auswahl von Wi-Fi-Sicherheitsmodus und Passwort, die Konfiguration der SSID-Sichtbarkeit sowie die Wahl von Wi-Fi-Modus, Bandbreite und Kanal. Weitere Informationen finden Sie unter [Wireless](../../interface_guide/wireless_v4.8.md).

## Clients {#clients}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **CLIENTS**.

Auf der Seite Clients werden Informationen zu verbundenen Geräten angezeigt. Für jeden Client sehen Sie den Namen, IP- und MAC-Adressen, Download- und Upload-Geschwindigkeiten, das gesamte Datenvolumen sowie die Möglichkeit, den Client zu blockieren oder weitere Aktionen auszuführen. Weitere Informationen finden Sie unter [Clients](../../interface_guide/clients.md).

## Cloud-Dienste {#cloud-services}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **CLOUD SERVICES**.

=== "GoodCloud"

    Der Dienst GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} bietet eine einfache Möglichkeit, aus der Ferne auf GL.iNet-Router zuzugreifen und sie zu verwalten. Weitere Informationen finden Sie unter [GoodCloud](../../interface_guide/cloud.md).

=== "AstroWarp"

    AstroWarp ist eine fortschrittliche Netzwerkplattform für nahtlose Remote-Vernetzung und Fernverwaltung von Geräten. AstroWarp wurde speziell für die Integration mit GL.iNet-Routern entwickelt und unterstützt ein umfassendes Gerätemanagement über ganze Netzwerke hinweg, einschließlich der Verwaltung über- und untergeordneter Geräte. Mit seinem Fokus auf netzwerkweites Management und zukünftiger Unterstützung für Hardware-Steuerung bietet AstroWarp eine robuste und verlässliche Lösung für die Geräteverwaltung sowie für sichere und stabile Netzwerke. Weitere Informationen finden Sie unter [AstroWarp](../../interface_guide/astrowarp.md).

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

=== "Tor"

    Tor, kurz für The Onion Router, ist ein auf Privatsphäre ausgerichtetes Netzwerk, das anonyme Kommunikation über das Internet ermöglicht. Es leitet den Internetverkehr über eine Reihe von freiwillig betriebenen Servern (Nodes), um den Standort und die Nutzung des Benutzers zu verschleiern und Online-Aktivitäten nur schwer nachvollziehbar zu machen. Weitere Informationen finden Sie unter [So richten Sie Tor ein](../../interface_guide/tor.md).

## Anwendungen {#applications}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **APPLICATIONS**.

=== "Plug-ins"

    Ein Plug-in ist eine Softwarekomponente, die einem bestehenden Computerprogramm bestimmte Funktionen hinzufügt und so dessen Anpassung und Erweiterung ermöglicht. Weitere Informationen finden Sie unter [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) erkennt und aktualisiert automatisch die mit einer Domain verknüpfte IP-Adresse in Echtzeit. Dabei wird ein Domainname der dynamischen öffentlichen IP-Adresse Ihres Routers zugeordnet, sodass Sie ohne statische IP-Adresse aus der Ferne auf Ihr Netzwerk zugreifen können. Weitere Informationen finden Sie unter [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Network Storage bezeichnet eine zentrale Datenspeicherlösung, die es mehreren Benutzern und Geräten ermöglicht, über ein Netzwerk auf Dateien zuzugreifen und sie gemeinsam zu nutzen. Weitere Informationen finden Sie unter [Network Storage](../../interface_guide/network_storage.md).

=== "AdGuard Home"

    AdGuard Home ist eine netzwerkweite Lösung zum Blockieren von Werbung und Trackern, die als DNS-Server fungiert, um unerwünschte Inhalte auf allen Geräten eines Heimnetzwerks zu filtern. Weitere Informationen finden Sie unter [AdGuard Home](../../interface_guide/adguardhome.md).

<br>

=== "Parental Control"

    Parental Control ist eine Gruppe von Einstellungen, die Ihnen dabei hilft, die Geräte Ihrer Kinder zu verwalten und zu steuern. Dazu gehören unter anderem die Begrenzung der Bildschirmzeit und die Einschränkung des Zugriffs auf bestimmte Inhalte. Weitere Informationen finden Sie unter [Parental controls](../../interface_guide/parental_control.md).

=== "ZeroTier"

    ZeroTier ist eine Software-defined-Networking-Lösung, mit der Benutzer sichere virtuelle Netzwerke über das Internet erstellen können, sodass Geräte miteinander verbunden werden, als befänden sie sich im selben lokalen Netzwerk. Weitere Informationen finden Sie unter [ZeroTier](../../interface_guide/zerotier.md).

=== "Tailscale"

    Tailscale ist ein VPN-Dienst, mit dem Sie von überall auf Ihre Geräte und Anwendungen zugreifen können. Weitere Informationen finden Sie unter [Tailscale](../../interface_guide/tailscale.md).

=== "eSIM Management"

    Mit eSIM Management können Sie den Status der physischen eSIM-Karte prüfen und eSIM-Profile verwalten. Die Seite besteht aus zwei Bereichen: Current eSIM Status und eSIM Profile List. Weitere Informationen finden Sie unter [eSIM Management](../../interface_guide/esim_management.md).

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Netzwerkeinstellungen {#network-settings}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **NETWORK SETTINGS**.

=== "Portweiterleitung"

    Port forwarding ermöglicht es entfernten Servern und Geräten im Internet, auf Geräte in einem privaten Netzwerk zuzugreifen. Zum Einrichten der Portweiterleitung lesen Sie bitte [Port Forwards](../../interface_guide/port_forwarding.md).

=== "Multi-WAN"

    Multi-WAN ist eine Netzwerkfunktion, mit der Sie Ihren Router gleichzeitig mit mehreren Internetverbindungen einrichten können, z. B. Cellular, Repeater und Ethernet. Wenn Ihre aktuelle Internetverbindung ausfällt, wechselt der Router automatisch zu einer anderen Internetverbindung. So bleibt der Internetzugang stabil und unterbrechungsfrei. Weitere Informationen finden Sie unter [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN, kurz für Local Area Network, ist ein Netzwerk, das Computer und Geräte in einem begrenzten geografischen Bereich wie einem Zuhause oder Büro verbindet. Es ermöglicht schnelle Datenübertragung und gemeinsame Ressourcennutzung, sodass Geräte effizient miteinander kommunizieren können. Weitere Informationen finden Sie unter [Lan Tutorial](../../interface_guide/lan.md).

=== "Gastnetzwerk"

    Hier können Sie ein Subnetz innerhalb der privaten IPv4-Adressbereiche 192.168.0.0/16, 172.16.0.0/12 oder 10.0.0.0/8 festlegen, Gateway- und Netmasken-IP-Adressen angeben und Sicherheitseinstellungen wie AP Isolation für das Gastnetzwerk konfigurieren. Weitere Informationen finden Sie unter [Guest Network](../../interface_guide/guest_network.md).

<br>

=== "DNS"

    Auf der Seite DNS können Sie benutzerdefinierte DNS-Server festlegen, den Schutz vor DNS-Rebinding-Angriffen aktivieren, die DNS-Einstellungen aller Clients überschreiben und zulassen, dass benutzerdefiniertes DNS VPN-DNS überschreibt. Sie können automatisch von vorgeschalteten Geräten bezogene DNS-Server verwenden oder benutzerdefinierte DNS-Server manuell angeben. Weitere Informationen finden Sie unter [DNS](../../interface_guide/dns.md).

=== "Ethernet Port"

    Auf der Seite Ethernet Port können Sie die WAN- und LAN-Ports konfigurieren, die WAN/LAN-Schnittstelle auf Ethernet setzen, den MAC-Modus und die MAC-Adresse für die WAN-Schnittstelle festlegen und die ausgehandelte Portgeschwindigkeit anzeigen. Weitere Informationen finden Sie unter [Ethernet Port](../../interface_guide/ethernet_port.md).

=== "Network Mode"

    Der Netzwerkmodus bezeichnet die Konfigurationseinstellungen, die festlegen, wie sich ein Gerät mit einem Netzwerk verbindet und mit anderen Geräten kommuniziert. Weitere Informationen finden Sie unter [Network Mode](../../interface_guide/network_mode.md).

=== "IPv6"

    IPv6, kurz für Internet Protocol Version 6, ist die neueste Version des Internetprotokolls und wurde als Nachfolger von IPv4 entwickelt. Es bietet einen wesentlich größeren Adressraum und damit nahezu unbegrenzt viele eindeutige IP-Adressen, was für die stetig wachsende Zahl internetfähiger Geräte entscheidend ist. Weitere Informationen finden Sie unter [IPv6](../../interface_guide/ipv6.md).

<br>

=== "Drop-in Gateway"

    Drop-in Gateway erweitert die Funktionalität Ihres Hauptrouters um Funktionen, die er möglicherweise nicht bietet, darunter AdGuard Home, verschlüsseltes DNS und VPN. Weitere Informationen finden Sie unter [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "IGMP Snooping"

    IGMP Snooping ist eine Netzwerkoptimierungstechnik, die in Ethernet-Switches eingesetzt wird, um Multicast-Datenverkehr zu verwalten und zu steuern. Weitere Informationen finden Sie unter [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Netzwerkbeschleunigung"

    Hardware-Beschleunigung bezeichnet den Einsatz spezialisierter Hardwarekomponenten, um bestimmte Aufgaben effizienter auszuführen als mit allgemeinen CPUs. Weitere Informationen finden Sie unter [Network Acceleration](../../interface_guide/network_acceleration.md).

=== "NAT-Einstellungen"

    Auf der Seite NAT Settings können Sie die Funktionen Full Cone NAT und SIP ALG (Application Layer Gateway) aktivieren oder deaktivieren. Weitere Informationen finden Sie unter [NAT Settings](../../interface_guide/nat_settings.md).

## System {#system}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **SYSTEM**.

=== "Overview"

    Die Seite Overview bietet einen umfassenden Überblick über den aktuellen Status und die Leistungsdaten Ihres Routers. Auf dieser Seite können Sie Folgendes anzeigen:

    * CPU Average Load: Überwachen Sie die durchschnittliche Auslastung der Router-CPU, um die Leistung zu bewerten und mögliche Engpässe zu erkennen.
    * Memory Usage: Prüfen Sie, wie viel Arbeitsspeicher Ihres Routers aktuell genutzt wird, um Ressourcen besser zu verwalten.
    * LED Control: Schalten Sie die LED-Anzeigen des Routers ein oder aus, um die optischen Signale des Geräts anzupassen.
    * Flash Usage: Sehen Sie die Auslastung des Flash-Speichers Ihres Routers ein, damit ausreichend Platz für Firmware- und Konfigurationsdaten verfügbar bleibt.
    * Device Info: Greifen Sie auf detaillierte Systeminformationen Ihres Routers zu, darunter Uptime, Hostname, Modell, Architektur, OpenWrt-Version, Kernel-Version, Geräte-ID, Geräte-MAC und Geräte-S/N.
    * External Storage: Prüfen Sie den Status externer Speichergeräte, die mit dem Router verbunden sind, z. B. USB-Laufwerke oder TF-Karten.

    Diese Funktionen liefern wichtige Einblicke und Steuerungsmöglichkeiten, damit Sie den Betrieb Ihres Routers effektiv verwalten und überwachen können. Weitere Informationen finden Sie unter [Overview](../../interface_guide/system_overview.md).

=== "Upgrade"

    Auf der Seite Upgrade können Sie die Firmware Ihres Routers auf die neueste Version aktualisieren, um bessere Leistung, mehr Sicherheit und neue Funktionen zu erhalten. Diese Seite bietet vier Upgrade-Optionen:

    * Firmware Online Upgrade: Prüft automatisch auf dem Server des Herstellers, ob die neueste Firmware-Version verfügbar ist. Wenn eine neuere Version online verfügbar ist, können Sie sie installieren.
    * Firmware Local Upgrade: Laden Sie manuell eine Firmware-Datei von Ihrem Computer hoch, um den Router zu aktualisieren, und behalten Sie dabei die Kontrolle über Version und Zeitpunkt des Upgrades.
    * Module Online Upgrade: Prüft automatisch auf dem Server des Herstellers, ob die neueste 4G/5G-Modulversion verfügbar ist. Wenn eine neuere Version online verfügbar ist, können Sie sie installieren.
    * Module Local Upgrade: Laden Sie manuell eine Moduldatei von Ihrem Computer hoch, um das 4G/5G-Modul zu aktualisieren.

    Mit diesen Optionen halten Sie Ihren Router auf dem neuesten Stand und profitieren von aktuellen Verbesserungen und Fehlerbehebungen. Weitere Informationen finden Sie unter [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    Auf der Seite Scheduled Tasks können Sie verschiedene Routerfunktionen anhand eines festgelegten Zeitplans automatisieren und so Komfort und Effizienz erhöhen. Zu den wichtigsten Funktionen auf dieser Seite gehören:

    * LED Display Schedule: Legen Sie einen Zeitplan fest, um die LED-Anzeigen des Routers automatisch ein- oder auszuschalten und so die Lichtemission zu bestimmten Zeiten zu reduzieren.
    * Schedule Reboot: Konfigurieren Sie Ihren Router so, dass er in festgelegten Intervallen automatisch neu startet, um Leistung und Stabilität aufrechtzuerhalten.
    * 5GHz Wi-Fi Status Schedule: Legen Sie einen Zeitplan fest, um das 5GHz-Wi-Fi-Band zu steuern und Verfügbarkeit sowie Stromverbrauch besser zu verwalten.
    * 2.4GHz Wi-Fi Status Schedule: Legen Sie einen Zeitplan fest, um das 2.4GHz-Wi-Fi-Band zu steuern und Verfügbarkeit sowie Stromverbrauch besser zu verwalten.

    Diese Zeitplanoptionen geben Ihnen mehr Kontrolle über den Betrieb Ihres Routers und helfen dabei, ihn an Ihre Anforderungen und Vorlieben anzupassen. Weitere Informationen finden Sie unter [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Time Zone"

    Auf der Seite Time Zone können Sie die korrekte Zeitzone für Ihren Router festlegen, damit alle Zeitpläne, Protokolle und Systemereignisse präzise mit Ihrer Ortszeit versehen werden. Diese Einstellung ist wichtig für genaue Aufzeichnungen und die korrekte Ausführung zeitbasierter Konfigurationen. Weitere Informationen finden Sie unter [Time Zone](../../interface_guide/time_zone.md).

<br>

=== "Log"

    Auf der Seite Log erhalten Sie Zugriff auf verschiedene Protokolle, die die Aktivitäten und Ereignisse des Routers aufzeichnen und so die Fehlerbehebung sowie Leistungsüberwachung unterstützen. Diese Seite umfasst:

    * System Log: Detaillierte Protokolle von Systemereignissen und -aktivitäten.
    * Kernel Log: Protokolle zu Vorgängen und Ereignissen des Kernels.
    * Crash Log: Aufzeichnungen von Systemabstürzen und Fehlern, die bei der Diagnose kritischer Probleme helfen.
    * Cloud Log: Protokolle zu Interaktionen und Aktivitäten im Zusammenhang mit den in den Router integrierten GoodCloud-Diensten.
    * Nginx Log: Protokolle des Nginx-Webservers, sofern dieser vom Router genutzt wird, mit Informationen zu Webverkehr und Serverbetrieb.

    Zusätzlich verfügt die Seite über die Schaltfläche Export Log, mit der Sie alle gesammelten Protokolle zur Analyse durch den technischen Support exportieren können. Diese Funktion ist besonders hilfreich bei der Diagnose komplexer Probleme und beim Einholen professioneller Unterstützung. Weitere Informationen finden Sie unter [Log](../../interface_guide/log.md).

=== "Security"

    Auf der Seite Security können Sie verschiedene Sicherheitseinstellungen konfigurieren, um Ihr Netzwerk und Ihren Router vor unbefugtem Zugriff zu schützen. Diese Seite enthält Optionen für:

    * Admin Password: Legen Sie das Passwort für die Administrationsoberfläche des Routers fest oder ändern Sie es, damit nur autorisierte Benutzer Einstellungen ändern können.
    * Local Access Control: Verwalten und beschränken Sie den Zugriff auf die Routeroberfläche von Geräten in Ihrem lokalen Netzwerk.
    * Remote Access Control: Konfigurieren und beschränken Sie den Zugriff auf die Routeroberfläche aus entfernten Standorten über das Internet, um die Sicherheit vor externen Bedrohungen zu erhöhen.
    * Open Ports on Router: Steuern Sie, welche Ports am Router geöffnet sind, um potenzielle Schwachstellen und unbefugten Zugriff zu begrenzen.

    Diese Einstellungen helfen Ihnen, eine sichere Netzwerkumgebung aufrechtzuerhalten und sowohl Ihren Router als auch verbundene Geräte zu schützen. Weitere Informationen finden Sie unter [Security](../../interface_guide/security.md).

=== "Reset Firmware"

    Auf der Seite Reset Firmware können Sie die aktuell installierte Firmware-Version Ihres Routers auf ihre Standardeinstellungen zurücksetzen, wodurch alle benutzerdefinierten Konfigurationen gelöscht werden. Dabei wird der Router auf die Standardeinstellungen der derzeit installierten Firmware-Version zurückgesetzt. Das ist hilfreich, um hartnäckige Probleme zu beheben oder mit der Standardkonfiguration der aktuellen Firmware neu zu beginnen. Weitere Informationen finden Sie unter [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Advanced Settings"

    Auf der Seite Advanced Settings erhalten erfahrene Benutzer über die OpenWrt-LuCI-Oberfläche Zugriff auf erweiterte Konfigurationsoptionen, um Routereinstellungen und Funktionen über die grundlegenden Oberflächenoptionen hinaus fein abzustimmen. Dazu gehören detaillierte Netzwerkkonfigurationen, Firewall-Einstellungen und weitere erweiterte Systemanpassungen. Weitere Informationen finden Sie unter [Advanced Settings](../../interface_guide/advanced_settings.md).

## Konformitätserklärung {#declaration-of-conformity}

Hiermit erklärt GL TECHNOLOGIES (HONG KONG) LIMITED, dass der Funkanlagentyp [5G NR Wi-Fi 6-Router, GL-X3000NR / 4G LTE Wi-Fi 6-Router, GL-X3000C16] den grundlegenden Anforderungen und anderen relevanten Bestimmungen der Richtlinie 2014/53/EU entspricht. Der vollständige Text der EU-Konformitätserklärung ist unter folgender Internetadresse verfügbar: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
