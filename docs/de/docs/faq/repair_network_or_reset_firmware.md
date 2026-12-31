# Wie repariere ich das Netzwerk oder setze den Router auf Werkseinstellungen zurück? {#how-to-repair-network-or-factory-reset}

Alle GL.iNet-Router sind mit einem physischen Zurücksetzmechanismus ausgestattet (entweder einer Reset-Taste oder einer kleinen Öffnung für einen Pin). Das Drücken der Taste oder das Betätigen der Öffnung mit einem Pin hat dieselbe Wirkung: die Netzwerkkonnektivität wiederherzustellen oder den Router auf die Werkseinstellungen zurückzusetzen.

Verwenden Sie bei Modellen mit einer kleinen Öffnung einen Stift, eine aufgebogene Büroklammer oder ein ähnliches Werkzeug, um den Vorgang auszuführen.

Stellen Sie sicher, dass der Router vollständig hochgefahren ist, bevor Sie ein Zurücksetzen durchführen. Drücken Sie die Reset-Taste **NICHT** direkt nach dem Einschalten, da dies den U-Boot-Failsafe-Modus auslösen kann.

## Netzwerk reparieren {#network-repair}

Dabei wird die Internetschnittstelle (WAN) neu gestartet und auf die Standardeinstellungen zurückgesetzt. Bei einer Ethernet-WAN-Verbindung wird beispielsweise DHCP wieder als Verbindungsprotokoll eingestellt. Eine statische IP-Adresse, PPPoE-Zugangsdaten, benutzerdefinierte DNS-Einstellungen und MTU-Werte werden dabei gelöscht, sofern sie konfiguriert waren. WLAN-Einstellungen, die LAN-IP-Adresse und VPN-Einstellungen bleiben erhalten.

Halten Sie die Reset-Taste **4 Sekunden** lang gedrückt und lassen Sie sie dann los.

**Hinweis**:

1. **Zu WAN**: Die aktuelle Internetverbindung wird getrennt. Alle VPN-Tunnel, die die WAN-Verbindung nutzen, werden getrennt, unabhängig davon, ob der Router als VPN-Client oder VPN-Server arbeitet. Nach Wiederherstellung der WAN-Verbindung müssen sich entfernte Clients gegebenenfalls erneut verbinden. Erhält die WAN-Schnittstelle eine neue IP-Adresse, müssen entfernte VPN-Clients mit fest konfigurierter IP-Adresse angepasst werden. Bei Clients mit DDNS kann die Wiederverbindung einige Minuten dauern.

2. **Zu LAN und VLAN**: Die im Web-Admin-Panel erstellten benutzerdefinierten VLAN-Subnetze werden einschließlich ihrer Bridges, DHCP-Einstellungen, statischen DHCP-Zuordnungen und zugehörigen Firewall-Regeln gelöscht. Alle physischen LAN-Ports kehren zu Main LAN (VLAN 1, ungetaggt) zurück, und ihre benutzerdefinierten VLAN-Zuweisungen werden gelöscht. Die IP-Adresse von Main LAN bleibt erhalten, aber DHCP wird mit dem Standardadresspool und der Standard-Lease-Zeit wieder aktiviert.

3. Die WLAN-Einstellungen bleiben erhalten. War WLAN deaktiviert, wird es wieder aktiviert.

4. So können Sie das Gerät auch schnell vom AP-, Extender-, WDS- oder Bridge-Modus zurück in den Router-Modus schalten.

## Auf Werkseinstellungen zurücksetzen {#factory-reset}

Beim Zurücksetzen auf die Werkseinstellungen werden alle Benutzerkonfigurationen, Zugangsdaten (einschließlich des Admin-Passworts) und Protokolle gelöscht. Das Gerät kehrt in den Auslieferungszustand zurück.

**Bei Modellen ohne Touchscreen** können Sie die Firmware auf zwei Arten zurücksetzen, über die Reset-Taste oder das Web-Admin-Panel.

Sehen Sie sich dieses Video an oder folgen Sie den unten stehenden Schritten.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Methode 1: Über den physischen Zurücksetzmechanismus (Taste oder Öffnung für einen Stift)**

    Halten Sie die Reset-Taste **10 Sekunden** lang gedrückt (oder führen Sie einen Pin in die Öffnung ein) und lassen Sie sie dann los, um den Router auf die Werkseinstellungen zurückzusetzen. Alle Benutzerdaten werden gelöscht.

    **Hinweis:** Wenn das Zurücksetzen auf Werkseinstellungen nicht funktioniert, müssen Sie möglicherweise der [U-Boot-Anleitung](debrick.md) folgen, um Ihren Router wiederherzustellen.

- **Methode 2: Firmware im Web-Admin-Panel zurücksetzen**

    Melden Sie sich im Web-Admin-Panel Ihres Routers an und navigieren Sie zu **SYSTEM** -> **Reset Firmware**. Klicken Sie auf die Schaltfläche, um die Firmware zurückzusetzen.

    **Hinweis:** Alle Ihre aktuellen Einstellungen und Daten gehen verloren. Der Vorgang dauert etwa 2 Minuten. Schalten Sie den Router während dieses Vorgangs NICHT aus.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/de/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**Bei Modellen mit Touchscreen** kann die Firmware auf drei Arten zurückgesetzt werden: über den Touchscreen, die Reset-Taste oder das Web-Admin-Panel.

Das folgende Video zeigt diese Methoden am Beispiel des Mudi 7 (GL-E5800). Dieselben Schritte gelten für alle Modelle mit Touchscreen.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen>
</iframe>
<small></small>

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.

