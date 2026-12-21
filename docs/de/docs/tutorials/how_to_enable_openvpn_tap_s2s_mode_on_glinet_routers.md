# So aktivieren Sie den OpenVPN-TAP-S2S-Modus auf GL.iNet-Routern {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

Der OpenVPN-Modus TAP-S2S (Site-to-Site) verbindet die LANs zweier GL.iNet-Router über einen OpenVPN-Tunnel.

TAP-S2S eignet sich für folgende Aufgaben:

- Zwei getrennte LANs verbinden, sodass Geräte in beiden LANs miteinander kommunizieren können.
- Den Internetverkehr aus dem Client-LAN über den Server-Router leiten.

In dieser Anleitung dient der **GL-MT6000** als OpenVPN-Server-Router und der **GL-X3000** als OpenVPN-Client-Router.

## TAP-S2S- vs. TUN-Modus {#tap-s2s-vs-tun-mode}

In OpenVPN verwendet TAP Ethernet-Bridging auf Schicht 2, während TUN IP-Routing auf Schicht 3 verwendet.

Die Netzwerktopologien sehen wie folgt aus:

![TAP-S2S-Netzwerktopologie](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(TAP-S2S-Netzwerktopologie)</small>

![TUN-Netzwerktopologie](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(TUN-Netzwerktopologie)</small>

Die folgende Tabelle zeigt die wichtigsten Unterschiede.

| Verhalten | TAP-S2S-Modus | TUN-Modus |
|---|---|---|
| Zugriff auf das Admin Panel des GL-MT6000 aus dem LAN des GL-X3000 | Verwendet keine virtuelle IP-Adresse | Verwendet eine virtuelle IP-Adresse |
| Zugriff auf das Admin Panel des GL-X3000 aus dem LAN des GL-X3000 | Verwendet eine virtuelle IP-Adresse | Verwendet keine virtuelle IP-Adresse |
| Zugriff aus dem LAN des GL-X3000 auf ein Gerät im LAN des GL-MT6000 über die IP-Adresse des Zielgeräts | Direkter Zugriff | Zusätzliches Routing oder zusätzliche Konfiguration erforderlich |
| Internetzugriff aus dem Netzwerk des GL-X3000 | Datenverkehr läuft über den GL-MT6000 | Datenverkehr verwendet direkt die Internetverbindung des GL-X3000 |
| Für das Client-Netzwerk geltende VPN-Richtlinie | Die Richtlinie des GL-MT6000 gilt | Die Richtlinie des GL-X3000 kann gelten |

Wählen Sie TAP-S2S, wenn Sie eine direkte Kommunikation zwischen den beiden LANs benötigen. Wählen Sie den TUN-Modus, wenn Sie gerouteten VPN-Zugriff und unabhängige Netzwerkrichtlinien auf der Client-Seite benötigen.

## Voraussetzungen {#prerequisites}

Bevor Sie beginnen:

- Beide Router müssen Firmware v4.5 oder höher verwenden. Aktualisieren Sie beide Router auf die neueste Firmware, um die bestmögliche Kompatibilität und die neuesten Fehlerbehebungen zu erhalten.
- Der Server-Router muss eine öffentliche IP-Adresse haben.
- Auf dem Server-Router muss der OpenVPN-Server ausgeführt werden.
- Auf dem Client-Router muss der OpenVPN-Client ausgeführt werden.
- Stellen Sie sicher, dass beide Router mit dem Internet verbunden sind.

## OpenVPN-Server einrichten {#set-up-openvpn-server}

1. Melden Sie sich am webbasierten Admin Panel des GL-MT6000 an und gehen Sie zu **VPN** -> **OpenVPN Server**.

2. Wählen Sie **TAP-S2S** als Gerätemodus und klicken Sie auf **Apply**.

    ![TAP-S2S-Modus auswählen](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Klicken Sie unten auf der Seite OpenVPN Server auf **Export Client Configuration**.

    ![Client-Konfiguration exportieren](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    Klicken Sie im Pop-up-Fenster auf **Export**, um eine Client-Konfigurationsdatei für die spätere Verwendung herunterzuladen.

    ![Client-Konfiguration herunterladen](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "Tipp"

        1. Die oben angezeigte Adresse ist die in der VPN-Konfiguration verwendete Serveradresse. Dies kann die öffentliche IP-Adresse des Servers, eine DDNS-Domain oder die aktuelle WAN-IP sein.

        2. Wenn sich die öffentliche IP-Adresse Ihres Servers häufig ändert, können Sie DDNS aktivieren, um eine DDNS-Domain als Serveradresse zu verwenden.

        3. Seit Firmware v4.8 können Sie als Serveradresse die öffentliche IP-Adresse, eine DDNS-Domain oder die aktuelle WAN-IP auswählen. Bei einer Änderung wird die Serveradresse in der Konfigurationsdatei gleichzeitig aktualisiert.

4. Klicken Sie oben rechts auf **Start**, um den Server zu starten.

    ![Server starten](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## OpenVPN-Client einrichten {#set-up-openvpn-client}

1. Melden Sie sich am webbasierten Admin Panel des GL-X3000 an, gehen Sie zu **VPN** -> **VPN Client Profile** und wählen Sie oben rechts die Registerkarte **OpenVPN**. Bei Firmware v4.8 und älter gehen Sie zu **VPN** -> **OpenVPN Client**.

2. Klicken Sie auf **Add Manually**.

    ![Client manuell hinzufügen](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. In der linken Seitenleiste wird automatisch eine Gruppe erstellt. Geben Sie der Gruppe einen aussagekräftigen Namen und klicken Sie auf das Häkchensymbol.

    Laden Sie die Konfigurationsdatei im Upload-Bereich rechts hoch.

    ![Konfiguration hochladen](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Warten Sie, bis die Konfigurationsdatei die Prüfung bestanden hat, und klicken Sie auf **Apply**.

    ![Hochgeladene Konfiguration anwenden](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. Die Konfigurationsdatei wird auf diesen Client-Router hochgeladen. Klicken Sie rechts auf das Dreipunktsymbol und dann auf **Start**, um eine Verbindung herzustellen.

    ![Verbindung starten](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## Verbindung überprüfen {#verify-the-connection}

Nach dem Herstellen der TAP-S2S-Verbindung wird das Haupt-LAN des Client-Routers mit dem LAN des Server-Routers über eine Bridge verbunden. Geräte, die ihre IP-Adresse automatisch beziehen, sollten eine Adresse vom DHCP-Server des Server-Routers erhalten.

Sie können die Verbindung mit den folgenden Methoden überprüfen.

??? note "VPN-Status prüfen"

    Gehen Sie auf dem Client-Router zu **VPN** -> **VPN Dashboard** und prüfen Sie, ob die OpenVPN-Verbindung aktiv ist.

??? note "IP-Adresse des Client-Routers prüfen"

    Die IP-Adresse des Client-Routers ändert sich, wenn TAP-S2S verbunden ist. Um die neue IP-Adresse zu ermitteln, melden Sie sich am webbasierten Admin Panel des Server-Routers an und gehen Sie zu **Clients**.

    Suchen Sie den Client-Router und prüfen Sie die ihm zugewiesene IP-Adresse, wie unten gezeigt.

    ![Neue IP-Adresse des Clients](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    In den folgenden Fällen kehrt der Client-Router zu seinem vorherigen Netzwerkzustand zurück und seine ursprüngliche IP-Adresse wird wiederhergestellt.

    - Der Server-Router verliert seine Netzwerkverbindung.
    - Der OpenVPN-Server wird im webbasierten Admin Panel des Server-Routers ausgeschaltet.
    - Der OpenVPN-Client wird im webbasierten Admin Panel des Client-Routers ausgeschaltet.

??? note "Netzwerkeinstellungen eines verbundenen Geräts prüfen"

    Prüfen Sie auf einem Computer, der mit dem Haupt-LAN des Client-Routers verbunden ist, die IP-Adresse, die Subnetzmaske und das Standardgateway.

    Der Computer sollte eine IP-Adresse im LAN-Subnetz des Server-Routers haben und die LAN-IP-Adresse des Server-Routers als Standardgateway verwenden.

    Wenn der Computer weiterhin eine Adresse aus dem ursprünglichen Subnetz des Client-Routers hat, verbinden Sie ihn erneut mit dem Netzwerk oder erneuern Sie seine DHCP-Lease.

??? note "Zugriff zwischen den beiden Standorten testen"

    Greifen Sie von einem Gerät im LAN des Client-Routers über die IP-Adresse des Zielgeräts auf ein Gerät im LAN des Server-Routers zu. Öffnen Sie beispielsweise die Weboberfläche eines NAS oder einen anderen verfügbaren lokalen Dienst.

    Wiederholen Sie den Test in umgekehrter Richtung, um den Zugriff in beide Richtungen zu überprüfen.

    Sie können auch `ping` verwenden, wenn das Zielgerät ICMP-Echo-Anfragen zulässt. Ein fehlgeschlagener Ping allein weist nicht unbedingt auf ein VPN-Problem hin, da die Firewall des Zielgeräts diese Anfragen blockieren kann.

## Einschränkungen {#limitations}

TAP-S2S unterstützt nur den Modus **Global Proxy**. Auf dem Client-Router konfigurierte VPN-Richtlinien gelten nicht, während TAP-S2S aktiviert ist. Der Internetverkehr aus dem Client-Netzwerk folgt der auf dem Server-Router konfigurierten VPN-Richtlinie.

Wenn der OpenVPN-Tunnel im TAP-S2S-Modus hergestellt ist, sind die folgenden Funktionen auf dem Client-Router nicht verfügbar:

- VPN server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
