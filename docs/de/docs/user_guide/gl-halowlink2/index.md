# HaLowLink 2 Benutzerhandbuch {#halowlink-2-user-guide}

## Produktübersicht {#product-overview}

HaLowLink 2 ist ein Wi-Fi-HaLow-Router mit großer Reichweite für die IoT-Vernetzung in Wohnhäusern, landwirtschaftlichen Betrieben, Lagerhallen und freistehenden Gebäuden. Wi-Fi HaLow basiert auf IEEE 802.11ah und arbeitet im Frequenzbereich unter 1 GHz. Dies ermöglicht eine größere Reichweite und eine bessere Durchdringung von Wänden und anderen Hindernissen als herkömmliches Wi-Fi mit höheren Frequenzen. HaLowLink 2 kombiniert Wi-Fi HaLow mit 2.4-GHz-Wi-Fi und WAN/LAN-Ethernet-Verbindungen. Verbinden Sie damit HaLow-fähige Geräte oder koppeln Sie zwei Einheiten, um Ihr Netzwerk an einem entfernten Standort für herkömmliche Wi-Fi- und kabelgebundene Geräte bereitzustellen.

![HaLowLink 2 Übersicht](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## So richten Sie HaLowLink 2 ein {#how-to-set-up-halowlink-2}

### 1. Antenne installieren {#1-install-the-antenna}

1. Befestigen Sie die HaLow-Antenne am Antennenanschluss des Routers.
2. Setzen Sie den Router in seinen Standfuß ein und richten Sie die Antenne senkrecht aus.
3. Schalten Sie den Router mit einem 5V/2A-Netzadapter ein und warten Sie, bis er gestartet ist.

![Antenne installieren](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Gerät verbinden {#2-connect-your-device}

Verbinden Sie Ihr Gerät, z. B. einen Computer oder ein Smartphone, über eine der folgenden Methoden mit dem HaLowLink 2, den Sie einrichten möchten.

- **Ethernet:** Verbinden Sie Ihr Gerät per Ethernet-Kabel mit dem **LAN**-Port des Routers.
- **Wi-Fi:** Öffnen Sie auf Ihrem Gerät Settings -> WLAN und suchen Sie den Wi-Fi-Netzwerknamen (**SSID**) des HaLowLink 2 in der Liste der verfügbaren Netzwerke. Geben Sie den **Wi-Fi Key** ein, um die Verbindung herzustellen. Den Standard-Netzwerknamen und das Passwort finden Sie auf dem Etikett an der Unterseite des HaLowLink 2.

!!! Tip

    Herkömmliche Smartphones und Laptops verbinden sich über das 2.4-GHz-Wi-Fi oder den LAN-Port mit HaLowLink 2. Für eine Verbindung mit seinem Wi-Fi-HaLow-Netzwerk unter 1 GHz ist ein HaLow-fähiges Gerät erforderlich.

### 3. Im Web-Admin-Panel anmelden {#3-log-in-to-web-admin-panel}

Öffnen Sie auf Ihrem verbundenen Gerät einen Webbrowser und geben Sie [http://192.168.8.1](http://192.168.8.1) in die Adressleiste ein. Folgen Sie den Anweisungen auf dem Bildschirm, um ein Admin-Passwort festzulegen, Ihre Wi-Fi-Netzwerke einzurichten und die Ersteinrichtung abzuschließen.

![Web-Anmeldung 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Admin-Passwort festlegen)</small>

![Web-Anmeldung 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Wi-Fi-Netzwerke einrichten)</small>

### 4. Internetzugang des Routers einrichten {#4-router-internet-setup}

Verbinden Sie Ihren HaLowLink-2-Router über Ethernet oder Repeater mit dem Internet. Wenn Sie Multi-WAN für Internet-Failover oder Lastverteilung verwenden möchten, richten Sie sowohl eine Ethernet- als auch eine Repeater-Verbindung ein.

=== "Ethernet"

    1. Verbinden Sie den **WAN**-Port des HaLowLink 2 per Ethernet-Kabel mit einem Modem oder einem vorgeschalteten Router.
    2. Wenn die Verbindung aktiv ist, leuchtet die Status-LED am HaLowLink 2 durchgehend grün.
    3. Melden Sie sich im Web-Admin-Panel Ihres HaLowLink 2 an und öffnen Sie **INTERNET** -> Bereich **Ethernet**. Wenn die Verbindung aktiv ist, werden hier Ethernet-Details wie IP-Adresse und Gateway angezeigt.

=== "Repeater"

    1. Melden Sie sich im Web-Admin-Panel Ihres HaLowLink 2 an und öffnen Sie **INTERNET** -> Bereich **Repeater**.
    2. Klicken Sie auf **Connect** und suchen Sie nach Wi-Fi-Netzwerken in der Nähe.
    3. Wählen Sie das Wi-Fi Ihres vorgeschalteten Routers aus der Liste der verfügbaren Netzwerke, geben Sie das richtige Passwort ein und stellen Sie die Verbindung her.
    4. Wenn die Verbindung aktiv ist, leuchtet die Status-LED am HaLowLink 2 durchgehend grün. Auf der Seite INTERNET werden Repeater-Details wie IP-Adresse und Gateway angezeigt.

### 5. Mit HaLowLink 2 verbinden {#5-connect-to-halowlink-2}

Verbinden Sie Ihre Kamera, Ihren Sensor, Computer oder ein anderes Gerät über ein **Ethernet-Kabel**, **2.4-GHz-Wi-Fi** oder **HaLow-Wi-Fi unter 1 GHz** mit dem HaLowLink 2.

Prüfen Sie, ob die verbundenen Geräte auf das Netzwerk zugreifen können. Wenn die HaLow-Verbindung schwach oder instabil ist, verringern Sie den Abstand zwischen den Geräten und halten Sie sie von großen Hindernissen und Metallschränken fern.

*Die Reichweite von Wi-Fi HaLow kann abhängig von Hindernissen, Störungen und der Installationsumgebung bis zu 1 km (0.6 miles) betragen.*

## Reichweite mit einer Einheit erweitern {#using-a-single-unit-to-extend-coverage}

Wenn Ihr vorhandener Hauptrouter kein Wi-Fi unter 1 GHz unterstützt, reicht seine Abdeckung möglicherweise nicht bis zu weit entfernten IoT-Geräten. Ergänzen Sie einen HaLowLink-2-Router, um die Abdeckung mit seinem HaLow-Funkmodul unter 1 GHz über größere Entfernungen von bis zu 1 km (0.6 miles) zu erweitern. So bleiben entfernte Kameras, Sensoren und andere intelligente Geräte verbunden.

![Netzwerktopologie 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

Wie oben dargestellt, verbindet sich **HaLowLink 2** `192.168.20.0/24` über ein Ethernet-Kabel oder Wi-Fi mit dem vorgeschalteten Hauptrouter **GL-BE9300 Flint 3** `192.168.8.0/24`. Für die Wi-Fi-Verbindung richten Sie HaLowLink 2 als Repeater ein. Dadurch können Geräte wie Kameras und Sensoren auch aus größerer Entfernung über 2.4 GHz oder unter 1 GHz eine Wi-Fi-Verbindung herstellen.

## Größere Entfernungen mit zwei Einheiten überbrücken {#using-two-units-for-further-distance}

Wenn Ihre Kameras, Sensoren und anderen IoT-Geräte zu weit von Ihrem Hauptgebäude entfernt sind, können Sie zwei HaLowLink-2-Einheiten einsetzen. Die Haupteinheit verbindet sich über Ethernet mit dem Internet. Die entfernte Einheit stellt über eine HaLow-Wi-Fi-Verbindung unter 1 GHz mit großer Reichweite von bis zu 1 km* die Verbindung zur Haupteinheit her und bietet am entfernten Standort 2.4-GHz-Wi-Fi.

![Netzwerktopologie 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*Die Reichweite von Wi-Fi HaLow kann abhängig von Hindernissen, Störungen und der Installationsumgebung bis zu 1 km (0.6 miles) betragen.*

!!! note "Subnetzkonflikte prüfen"

    Wenn Sie zwei HaLowLink-2-Einheiten verwenden, müssen der vorgeschaltete Router (falls vorhanden), die HaLowLink-2-Haupteinheit und die entfernte HaLowLink-2-Einheit unterschiedliche LAN-Subnetze verwenden. Wenn eine Einheit einen Konflikt meldet, öffnen Sie auf dieser Einheit **NETWORK** -> **Subnet**, klicken Sie unter **Main Network** auf **Edit** und ändern Sie **Router IP Address** auf ein ungenutztes Subnetz.

    Ändern Sie beispielsweise die Standard-IP `192.168.8.1` nur dann in `192.168.20.1`, wenn das Subnetz `192.168.20.0/24` in dieser Konfiguration noch von keinem anderen Router verwendet wird. Übernehmen Sie die Änderung, verbinden Sie Ihr Gerät erneut und melden Sie sich unter der neuen Adresse an. Verwenden Sie diese Adresse für die weiteren Einrichtungsschritte.

## Lokaler Kamerazugriff {#local-camera-access}

Dieser Abschnitt beschreibt, wie Sie von einem NVR oder PC im LAN des Hauptrouters auf eine Kamera zugreifen, die mit dem HaLowLink-2-Router verbunden ist. Wählen Sie eine der folgenden Methoden.

![Netzwerktopologie 3](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Bevor Sie beginnen {#before-you-begin}

- Melden Sie sich sowohl am Hauptrouter als auch am HaLowLink-2-Router an.
- Notieren Sie die WAN-IP-Adresse, die der Hauptrouter dem HaLowLink 2 zugewiesen hat. Sie benötigen sie möglicherweise später bei der Einrichtung.
- Notieren Sie die MAC-Adresse und die aktuelle IP-Adresse der Kamera.
- Prüfen Sie die von der Kamera verwendeten Ports. Die folgende Tabelle enthält die üblichen Ports.

    | Port | Protokoll | Zweck |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | RTSP-Videostream |
    | 80 / 8080 | TCP | HTTP-/ONVIF-Steuerung |
    | 8000 | TCP | Herstellerspezifisches Streaming (modellabhängig) |
    | 3702 | UDP | ONVIF WS-Discovery (Multicast `239.255.255.250`) |

### Methode 1: Access-Point-Modus {#method-1-access-point-mode}

In dieser Konfiguration dient der HaLowLink-2-Router als Access Point; seine NAT- und DHCP-Funktionen sind deaktiviert. Der Hauptrouter übernimmt NAT und dient als DHCP-Server. Alle mit dem Hauptrouter oder HaLowLink 2 verbundenen Geräte erhalten Adressen vom Hauptrouter und befinden sich im selben Subnetz.

**Hinweis**: Nach dem Wechsel in den Access-Point-Modus ist das Web-Admin-Panel des HaLowLink 2 nicht mehr über seine ursprüngliche LAN-IP-Adresse erreichbar. Melden Sie sich stattdessen am vorgeschalteten Router an, um die dem HaLowLink 2 zugewiesene IP-Adresse zu ermitteln. Verwenden Sie diese IP-Adresse, um das Web-Admin-Panel des HaLowLink 2 aufzurufen. Wenn Sie keinen Zugriff auf den vorgeschalteten Router haben, halten Sie die Reset-Taste am HaLowLink 2 **4 Sekunden** gedrückt, um zum standardmäßigen Router-Modus zurückzukehren.

Gehen Sie wie folgt vor, um HaLowLink 2 als Access Point einzurichten.

1. Verbinden Sie einen LAN-Port des Hauptrouters per Ethernet-Kabel mit dem WAN-Port des HaLowLink 2. Lassen Sie den LAN-Port des HaLow-Routers unverbunden.

2. Melden Sie sich im Web-Admin-Panel des HaLowLink 2 an und öffnen Sie **NETWORK** -> **Network Mode**. Wählen Sie den Modus **Access Point** und klicken Sie auf **Apply**.

3. Melden Sie sich am Hauptrouter an und erstellen Sie eine DHCP-Reservierung für die entfernte Kamera. Weisen Sie ihr eine feste IP-Adresse im Hauptsubnetz zu, z. B. `192.168.8.100`, um IP-Änderungen bei einem Neustart des Routers oder der Kamera zu vermeiden.

4. Fügen Sie die Kamera dem NVR hinzu, entweder automatisch über die Geräteerkennung oder manuell anhand der IP-Adresse.

**Hinweis:** Diese Methode erhält die automatische ONVIF- und mDNS-Erkennung, da alle Geräte in derselben Broadcast-Domäne verbleiben.

### Methode 2: Doppeltes NAT mit Portweiterleitung {#method-2-double-nat-with-port-forwarding}

Verwenden Sie diese Methode, wenn Sie das separate Subnetz des HaLowLink 2 beibehalten möchten, beispielsweise um Broadcast-Datenverkehr zu isolieren.

Sowohl HaLowLink 2 als auch der Hauptrouter behalten ihre NAT- und DHCP-Funktionen bei. Dadurch entsteht in dieser Netzwerkkonfiguration doppeltes NAT.

1. Verbinden Sie einen LAN-Port des Hauptrouters per Ethernet-Kabel mit dem WAN-Port des HaLowLink 2. Lassen Sie den LAN-Port des HaLow-Routers unverbunden.

    Wenn Sie eine Wi-Fi-Verbindung zwischen dem Hauptrouter und HaLowLink 2 bevorzugen, richten Sie HaLowLink 2 als Repeater ein.

2. Melden Sie sich im Web-Admin-Panel des HaLowLink 2 an und öffnen Sie **NETWORK** -> **Subnet**. Klicken Sie unter **Main Network** auf **Edit** und suchen Sie **Address Reservation**.

3. Erstellen Sie eine DHCP-Reservierung für die Kamera und weisen Sie ihr eine feste IP-Adresse zu, z. B. `192.168.20.100`, um IP-Änderungen bei einem Neustart des Routers oder der Kamera zu vermeiden.

4. Öffnen Sie **SECURITY** -> **Port Forwarding**. Erstellen Sie Portweiterleitungsregeln für jeden vom NVR benötigten Port.

    Leiten Sie beispielsweise `HaLowLink 2's WAN IP:554` an `Camera's IP:554` weiter. Wiederholen Sie dies für die HTTP-, ONVIF- und herstellerspezifischen Streaming-Ports. Leiten Sie Kamera-Ports nicht ins Internet weiter.

5. Fügen Sie die Kamera im NVR manuell über die weitergeleitete Adresse hinzu, z. B. `rtsp://HaLowLink 2's WAN IP:554/...`.

### Verbindung prüfen {#verify-connection}

Wenn Sie Methode 1 verwenden, führen Sie auf dem mit dem Hauptrouter verbundenen NVR oder PC `ping <camera-ip>` aus.

Wenn Sie Methode 2 verwenden, testen Sie den weitergeleiteten RTSP-Port auf dem mit dem Hauptrouter verbundenen NVR oder PC, z. B. mit `nc -vz <halowlink2-wan-ip> 554`. Öffnen Sie die weitergeleitete RTSP-URL in VLC, um zu prüfen, ob der Stream wiedergegeben wird.

## Internet {#internet}

Die folgenden Abschnitte beschreiben die einzelnen Menüs in der linken Navigationsleiste des Web-Admin-Panels von HaLowLink 2.

Öffnen Sie auf der linken Seite des Web-Admin-Panels **INTERNET**.

Diese Seite zeigt den Status der Internetverbindung Ihres Routers, den Wi-Fi-Status und die Anzahl der verbundenen Geräte an. Außerdem können Sie zwei Internetverbindungen konfigurieren: Ethernet und Repeater. Der Setup Wizard führt Sie durch die Einrichtung des Internetzugangs. Weitere Informationen finden Sie unter [Internet](../../interface_guide/internet.md).

## WLAN {#wireless}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **WIRELESS**.

Auf der Seite Wireless können Sie verschiedene Wi-Fi-Netzwerke konfigurieren, darunter Main Network, HaLow Network (unter 1 GHz), Guest Network und IoT Network. Die unterstützten Wi-Fi-Bänder variieren je nach Modell. Weitere Informationen finden Sie unter [Wireless](../../interface_guide/wireless.md).

## Clients {#clients}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **CLIENTS**.

Die Seite Clients zeigt Informationen über verbundene Geräte an. Für jeden Client werden Name, IP- und MAC-Adressen, Download- und Upload-Geschwindigkeiten sowie das gesamte Datenvolumen angezeigt. Außerdem können Sie den Client blockieren oder weitere Aktionen ausführen. Weitere Informationen finden Sie unter [Clients](../../interface_guide/clients.md).

## Cloud-Dienste {#cloud-services}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **CLOUD SERVICES**.

=== "GL.iNet Account"

    Mit GL.iNet Account können Sie Ihre Geräte und Cloud-Dienste verbinden und verwalten. Sie können nahtlos auf GoodCloud und die glinet App zugreifen und Ihr Netzwerk dadurch sicher und komfortabel jederzeit und von überall verwalten. Weitere Informationen finden Sie unter [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} ermöglicht den einfachen Fernzugriff auf GL.iNet-Router und deren Verwaltung. Weitere Informationen finden Sie unter [GoodCloud](../../interface_guide/cloud.md).

## VPN {#vpn}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **VPN**.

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

    HaLowLink 2 und andere GL.iNet-Router unterstützen das OpenVPN-Protokoll und können als OpenVPN-Server eingerichtet werden. Weitere Informationen finden Sie unter [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® ist ein einfaches, schnelles und modernes VPN, das aktuelle Kryptografie nutzt. Es soll schneller, einfacher, schlanker und nützlicher als IPSec sein und dessen Komplexität vermeiden.

    HaLowLink 2 und andere GL.iNet-Router unterstützen das WireGuard-Protokoll und können als WireGuard-Server eingerichtet werden. Weitere Informationen finden Sie unter [WireGuard Server](../../interface_guide/wireguard_server.md).

## Netzwerk {#network}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **NETWORK**.

=== "Multi-WAN"

    Mit Multi-WAN können Sie Ethernet- und Repeater-Internetverbindungen konfigurieren. Wenn im Failover-Modus die aktive Verbindung ausfällt, wechselt der Router automatisch zur anderen verfügbaren Verbindung. Weitere Informationen finden Sie unter [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    Die Seite Subnet ermöglicht die zentrale Konfiguration und Verwaltung von Main Network, Guest Network, IoT Network und benutzerdefinierten VLAN-Netzwerken. Sie können mehrere Subnetze erstellen und verwalten, um verschiedene Gerätetypen oder Datenverkehr voneinander zu trennen. Weitere Informationen finden Sie unter [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    Die Seite Ethernet Port zeigt alle Schnittstellen des Routers an. Sie können den Verbindungsstatus jeder Schnittstelle anzeigen, die Rollen der Ethernet-Ports (WAN oder LAN) verwalten und Portdetails wie MAC-Adresse, ausgehandelte Geschwindigkeit und aktuellen Verbindungsstatus anzeigen. Außerdem können Sie physische Schnittstellen beliebigen von Ihnen erstellten Subnetzen zuweisen. Weitere Informationen finden Sie unter [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "DNS"

    Auf der Seite DNS können Sie benutzerdefinierte DNS-Server festlegen, den Schutz vor DNS-Rebinding-Angriffen aktivieren, die DNS-Einstellungen aller Clients überschreiben und zulassen, dass benutzerdefiniertes DNS VPN-DNS überschreibt. Sie können automatisch von vorgeschalteten Geräten bezogene DNS-Server verwenden oder eigene DNS-Server manuell festlegen. Weitere Informationen finden Sie unter [DNS](../../interface_guide/dns.md).

<br>

=== "IPv6"

    IPv6, also Internet Protocol Version 6, ist die neueste Version des Internetprotokolls und wurde als Nachfolger von IPv4 entwickelt. Es bietet einen deutlich größeren Adressraum und damit eine nahezu unbegrenzte Anzahl eindeutiger IP-Adressen, was für die wachsende Zahl internetfähiger Geräte entscheidend ist. Weitere Informationen finden Sie unter [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP-Snooping ist eine Netzwerkoptimierungstechnik, die in Ethernet-Switches zur Verwaltung und Steuerung des Multicast-Datenverkehrs eingesetzt wird. Weitere Informationen finden Sie unter [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Der Netzwerkmodus bezeichnet die Konfigurationseinstellungen, die bestimmen, wie sich ein Gerät mit einem Netzwerk verbindet und mit anderen Geräten kommuniziert. Weitere Informationen finden Sie unter [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    Die Netzwerkbeschleunigung kann die CPU-Last verringern und die Weiterleitung von Datenpaketen beschleunigen. Weitere Informationen finden Sie unter [Network Acceleration](../../interface_guide/network_acceleration.md).

## Datenverkehrssteuerung {#flow-control}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **FLOW CONTROL**. Hier können Sie Parental Control aktivieren.

Sie können damit Zeiten für die Internetsperre auf häufig genutzten Geräten Ihrer Kinder festlegen, z. B. Smartphones und Tablets. Außerdem können Sie ungeeignete Apps und Websites blockieren, um die Schlafqualität und die Onlineumgebung Ihrer Kinder zu schützen. Weitere Informationen finden Sie unter [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Sicherheit {#security}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **SECURITY**.

=== "Port Forwarding"

    Mit Portweiterleitung können entfernte Server und Geräte im Internet auf Geräte in einem privaten Netzwerk zugreifen. Weitere Informationen finden Sie unter [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Mit Admin Access können Sie verschiedene Sicherheitseinstellungen konfigurieren, um Ihr Netzwerk und Ihren Router vor unbefugtem Zugriff zu schützen. Diese Seite enthält die folgenden Optionen:

    * Local Access Control: Verwalten und beschränken Sie den Zugriff auf die Routeroberfläche von Geräten in Ihrem lokalen Netzwerk.
    * Remote Access Control: Konfigurieren und beschränken Sie den Zugriff auf die Routeroberfläche von entfernten Standorten über das Internet, um den Schutz vor externen Bedrohungen zu verbessern.
    * Open Ports on Router: Steuern Sie, welche Ports auf dem Router geöffnet sind, um potenzielle Schwachstellen und unbefugten Zugriff zu begrenzen.

    Weitere Informationen finden Sie unter [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Auf der Seite NAT Mode können Sie Full Cone NAT und SIP ALG aktivieren oder deaktivieren. Weitere Informationen finden Sie unter [NAT Mode](../../interface_guide/nat_settings.md).

## Anwendungen {#applications}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **APPLICATIONS**.

=== "Plug-ins"

    Ein Plug-in ist eine Softwarekomponente, die einem vorhandenen Computerprogramm bestimmte Funktionen hinzufügt und so dessen Anpassung und Erweiterung ermöglicht. Weitere Informationen finden Sie unter [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) erkennt und aktualisiert automatisch die einer Domain zugeordnete IP-Adresse in Echtzeit. Es ordnet einen Domainnamen der dynamischen öffentlichen IP-Adresse Ihres Routers zu, sodass Sie ohne feste IP-Adresse aus der Ferne auf Ihr Netzwerk zugreifen können. Weitere Informationen finden Sie unter [Dynamic DNS](../../interface_guide/ddns.md).

## System {#system}

Öffnen Sie auf der linken Seite des Web-Admin-Panels **SYSTEM**.

=== "Overview"

    Die Seite Overview bietet einen umfassenden Überblick über den aktuellen Status und die Leistungskennzahlen Ihres Routers. Auf dieser Seite können Sie Folgendes anzeigen:

    * CPU Average Load: Überwachen Sie die durchschnittliche CPU-Last des Routers, um die Leistung zu beurteilen und mögliche Engpässe zu erkennen.
    * Memory Usage: Prüfen Sie den belegten Arbeitsspeicher Ihres Routers, um die Ressourcen zu verwalten.
    * LED Control: Schalten Sie die LEDs des Routers ein oder aus, um die optischen Anzeigen des Geräts anzupassen.
    * Flash Usage: Prüfen Sie die Belegung des Flash-Speichers, um sicherzustellen, dass genügend Platz für Firmware und Konfigurationsdaten verfügbar ist.
    * Device Info: Zeigen Sie detaillierte Systeminformationen Ihres Routers an, darunter Betriebszeit, Hostname, Modell, Architektur, OpenWrt-Version, Kernel-Version, Geräte-ID, Geräte-MAC und Geräte-S/N.
    * External Storage: Prüfen Sie den Status angeschlossener externer Speichergeräte, z. B. USB-Laufwerke oder TF-Karten.

    Diese Funktionen bieten wichtige Informationen und Steuerungsmöglichkeiten, um den Betrieb Ihres Routers effektiv zu verwalten und zu überwachen. Weitere Informationen finden Sie unter [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Auf der Seite Admin Password können Sie das Passwort der Verwaltungsoberfläche des Routers verwalten, damit nur berechtigte Benutzer Einstellungen ändern können. Weitere Informationen finden Sie unter [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Auf der Seite Upgrade aktualisieren Sie die Firmware Ihres Routers auf die neueste Version, um von verbesserter Leistung, Sicherheit und neuen Funktionen zu profitieren. Diese Seite bietet zwei Aktualisierungsmöglichkeiten:

    * Firmware Online Upgrade: Suchen Sie automatisch auf dem Server des Herstellers nach der neuesten Firmware-Version. Wenn eine Version online verfügbar ist, können Sie diese installieren.
    * Firmware Local Upgrade: Laden Sie eine Firmware-Datei manuell von Ihrem Computer hoch, um den Router zu aktualisieren. So bestimmen Sie Version und Zeitpunkt des Upgrades selbst.

    Mit diesen Optionen halten Sie Ihren Router mit den neuesten Verbesserungen und Fehlerbehebungen aktuell. Weitere Informationen finden Sie unter [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    Auf der Seite Scheduled Tasks können Sie verschiedene Routerfunktionen nach einem festgelegten Zeitplan automatisieren. Dies vereinfacht die Nutzung und erhöht die Effizienz. Zu den wichtigsten Funktionen gehören:

    * LED Display Schedule: Legen Sie einen Zeitplan fest, um die LEDs des Routers automatisch ein- oder auszuschalten und unerwünschte Beleuchtung zu bestimmten Zeiten zu reduzieren.
    * Schedule Reboot: Konfigurieren Sie automatische Neustarts in festgelegten Abständen, um Leistung und Stabilität zu erhalten.
    * Wi-Fi Status Schedule: Legen Sie einen Zeitplan für das 2.4GHz-Wi-Fi fest, um Netzwerkverfügbarkeit und Stromverbrauch zu steuern.

    Diese Zeitplanoptionen geben Ihnen mehr Kontrolle über den Routerbetrieb, damit er Ihren Anforderungen und Vorlieben entspricht. Weitere Informationen finden Sie unter [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    Auf der Seite Time Zone legen Sie die korrekte Zeitzone Ihres Routers fest, damit alle geplanten Aufgaben, Protokolle und Systemereignisse mit der richtigen Ortszeit versehen werden. Dies ist für genaue Aufzeichnungen und die korrekte Ausführung zeitabhängiger Konfigurationen entscheidend. Weitere Informationen finden Sie unter [Time Zone](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    Auf der Seite Reset Firmware können Sie die aktuelle Firmware-Version Ihres Routers auf ihre Standardeinstellungen zurücksetzen. Dabei werden alle benutzerdefinierten Konfigurationen gelöscht. Dieser Vorgang stellt die Standardeinstellungen der derzeit installierten Firmware-Version wieder her. Dies kann bei der Behebung anhaltender Probleme oder für einen Neustart mit der Standardkonfiguration der aktuellen Firmware hilfreich sein. Weitere Informationen finden Sie unter [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Die Seite Log bietet Zugriff auf verschiedene Protokolle zu Aktivitäten und Ereignissen des Routers und unterstützt so die Fehlerbehebung und Leistungsüberwachung. Diese Seite enthält:

    * System Log: Detaillierte Protokolle zu Ereignissen und Aktivitäten auf Systemebene.
    * Kernel Log: Protokolle zu Vorgängen und Ereignissen des Kernels.
    * Crash Log: Aufzeichnungen zu Systemabstürzen und Fehlern, die bei der Diagnose kritischer Probleme helfen.
    * Cloud Log: Protokolle zu Interaktionen und Aktivitäten im Zusammenhang mit den im Router integrierten GoodCloud-Diensten.
    * Nginx Log: Protokolle des Nginx-Webservers, sofern dieser vom Router verwendet wird, mit Details zu Web-Datenverkehr und Serverbetrieb.

    Außerdem bietet die Seite eine Schaltfläche Export Log, mit der Sie alle gesammelten Protokolle zur Analyse durch den technischen Support exportieren können. Diese Funktion hilft bei der Diagnose komplexer Probleme und beim Einholen fachkundiger Unterstützung. Weitere Informationen finden Sie unter [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Auf der Seite Advanced Settings können erfahrene Benutzer über die OpenWrt-LuCI-Oberfläche auf erweiterte Konfigurationsoptionen zugreifen und Routereinstellungen und Funktionen über die Möglichkeiten der grundlegenden Oberfläche hinaus anpassen. Dazu gehören detaillierte Netzwerkkonfigurationen, Firewall-Einstellungen und weitere erweiterte Systemanpassungen. Weitere Informationen finden Sie unter [Advanced Settings](../../interface_guide/advanced_settings.md).
