# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) ist eine Beschleunigungsfunktion von OpenVPN. Ist sie aktiv, ver- und entschlüsselt das Gerät Datenpakete direkt im Kernel. Dadurch steigt der VPN-Durchsatz deutlich und die CPU-Auslastung sinkt.

Dieser Artikel erklärt, was OpenVPN DCO ist, wie es auf GL.iNet-Routern funktioniert und wie Sie prüfen, ob ein Gerät die Funktion unterstützt.

## 1. Was ist OpenVPN DCO? {#1-what-is-openvpn-dco}

Eine OpenVPN-Verbindung besteht aus zwei Teilen.

* **Steuerkanal** – TLS-Handshake, Authentifizierung, Schlüsselaushandlung und Sitzungsverwaltung.

* **Datenkanal** – Ver- und Entschlüsselung sowie Weiterleitung jedes Pakets, das den Tunnel durchläuft.

Bei herkömmlichem OpenVPN laufen beide Teile im Prozess `openvpn` im Benutzerraum. Jedes Paket wird aus dem Kernel in den OpenVPN-Prozess kopiert, dort ver- oder entschlüsselt, dann zurück in den Kernel kopiert und weitergeleitet. Dieses zweimalige Kopieren und die Verarbeitung in einem einzigen Thread begrenzen den OpenVPN-Durchsatz selbst auf schneller Hardware meist auf einige Hundert Mbit/s.

OpenVPN DCO (Data Channel Offload, auch `ovpn-dco`) verlagert den **Datenkanal** mithilfe eines eigenen Kernelmoduls in den Kernel. Der Prozess `openvpn` im Benutzerraum übernimmt nur noch den **Steuerkanal** und dient als Steueranwendung.

* Der Kernel ver- und entschlüsselt die Pakete und leitet sie direkt weiter. Der Umweg über den Prozess im Benutzerraum entfällt.

* Die Verarbeitung kann auf mehrere CPU-Kerne verteilt werden. Ein einzelner Prozess begrenzt den Durchsatz dadurch nicht mehr.

* Zertifikate, Authentifizierung und Perfect Forward Secrecy funktionieren wie bisher. Der Datenkanal muss ein unterstütztes AEAD-Verschlüsselungsverfahren verwenden.

Die folgende Tabelle fasst die Unterschiede zusammen.

| Merkmal | OpenVPN ohne DCO | OpenVPN mit DCO |
| --- | --- | --- |
| Datenkanal | Benutzerraum (Prozess `openvpn`) | Kernelraum (DCO-Kernelmodul) |
| Steuerkanal | Benutzerraum | Benutzerraum (unverändert) |
| Paketkopien | Vom Kernel in den Benutzerraum und zurück | Auf ein Minimum reduziert, Verarbeitung im Kernel |
| Nutzung mehrerer CPU-Kerne | Ein Thread auf einem CPU-Kern | Parallele Verarbeitung auf mehreren CPU-Kernen |
| Verschlüsselung des Datenkanals | AEAD und kompatible Verfahren ohne AEAD | Nur AEAD, etwa AES-GCM oder CHACHA20-POLY1305 |
| Typischer Durchsatz | Einige Hundert Mbit/s | Je nach Hardware bis zu mehreren Gbit/s |

OpenVPN DCO setzt **OpenVPN 2.6.0 oder neuer** und ein passendes DCO-Kernelmodul voraus. Enthält die Konfiguration eine mit DCO unvereinbare Option wie Komprimierung, kann OpenVPN DCO deaktivieren und den herkömmlichen Datenkanal im Benutzerraum verwenden.

## 2. OpenVPN DCO auf GL.iNet-Routern {#2-openvpn-dco-on-glinet-routers}

### 2.1 Vorteile {#21-benefits}

Auf GL.iNet-Routern ist OpenVPN DCO in die Firmware integriert. Eine separate Paketinstallation ist nicht erforderlich. Wenn die installierte Firmware die Funktion enthält und der mit der Gegenstelle ausgehandelte Tunnel DCO unterstützt, verarbeitet der Router den Datenkanal im Kernel.

Daraus ergeben sich folgende Vorteile.

* **Deutlich höherer OpenVPN-Durchsatz.** Je nach Modell erreicht OpenVPN mehrere Hundert Mbit/s und bis zu 1.5 Gbit/s. Dadurch eignet es sich auch für Gigabit-Breitbandanschlüsse.

* **Geringere CPU-Last und niedrigere Latenz.** Die Verschlüsselung beansprucht nicht mehr die gesamte CPU-Leistung. Der Router reagiert weiterhin schnell, und Funktionen wie WLAN, Werbeblockierung und Datenverkehrsstatistiken bleiben unbeeinträchtigt.

* **Stabilere Verbindungen bei langen Sitzungen.** Die Verarbeitung im Kernel vermeidet bei hohem Datenaufkommen Engpässe im Benutzerraum. Davon profitieren Site-to-Site-Verbindungen und dauerhaft aktive Tunnel.

DCO funktioniert sowohl dann, wenn der GL.iNet-Router als **OpenVPN-Client** eine Verbindung zu einem VPN-Dienst oder einem entfernten Server herstellt, als auch dann, wenn er als **OpenVPN-Server** Verbindungen von entfernten Clients annimmt.

Die OpenVPN-Geschwindigkeit hängt auch von der Gegenstelle ab. Unterstützt die Gegenstelle kein DCO, verarbeitet sie die Pakete im Benutzerraum und begrenzt damit die Geschwindigkeit des Tunnels.

### 2.2 Unterstützte Modelle {#22-supported-models}

OpenVPN DCO ist auf GL.iNet-Routern verfügbar, die sich auf **Firmware v4.8 oder neuer** aktualisieren lassen. Diese Modelle werden bereits mit **OpenVPN 2.6.0 oder neuer** ausgeliefert. Das ist die Mindestversion für DCO.

??? "Unterstützte Modelle"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **Hinweis**: Mit ※ gekennzeichnete Modelle unterstützen OpenVPN DCO ab Beta-Firmware v4.8.2.

??? "Nicht unterstützte Modelle"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

### 2.3 OpenVPN DCO aktivieren {#23-how-to-enable-it}

Auf unterstützten GL.iNet-Routern ist OpenVPN DCO in die Firmware integriert und wird automatisch verwendet.

Erfüllt Ihr GL.iNet-Router alle folgenden Voraussetzungen, verwendet er beim Aufbau eines OpenVPN-Tunnels automatisch DCO. Ob auch die Gegenstelle DCO nutzt, hängt von deren eigener Konfiguration ab. Siehe [3.2 Kompatibilität prüfen](#32-compatibility-check).

1. Verwenden Sie ein unterstütztes Modell. Siehe [2.2 Unterstützte Modelle](#22-supported-models).
2. Aktualisieren Sie die Firmware auf v4.8 oder neuer.
3. Richten Sie den [OpenVPN-Client](../interface_guide/openvpn_client.md) oder den [OpenVPN-Server](../interface_guide/openvpn_server.md) auf dem GL.iNet-Router ein.
4. Verwenden Sie den Modus **Tun** mit einem passenden TUN-Clientprofil. Behalten Sie das voreingestellte Verschlüsselungsverfahren **AES-256-GCM** bei oder wählen Sie ein anderes unterstütztes AEAD-Verfahren wie CHACHA20-POLY1305. Prüfen Sie das Profil auf Optionen, die mit DCO unvereinbar sind, etwa `compress` oder `disable-dco`.

## 3. OpenVPN DCO auf anderen Geräten {#3-openvpn-dco-on-other-devices}

### 3.1 Typischer Anwendungsfall {#31-typical-scenario}

Sie können einen GL.iNet-Router zu Hause, im Büro oder als Reiserouter mit einer öffentlichen IP-Adresse als **OpenVPN-Server** verwenden. Importieren Sie die exportierte Client-Konfigurationsdatei anschließend auf einem anderen Gerät mit OpenVPN-DCO-Unterstützung, beispielsweise auf einem der folgenden Geräte.

* Ein weiterer GL.iNet-Router, der als Client für einen Site-to-Site- oder Fernzugriffstunnel dient.

* Ein Linux-PC, Mini-PC oder x86-Server mit OpenVPN 2.6.0 oder neuer und dem DCO-Kernelmodul.

* Ein anderer Router, ein NAS oder ein anderes Gerät, dessen Firmware OpenVPN 2.6.0 oder neuer mit aktiviertem DCO enthält.

### 3.2 Kompatibilität prüfen {#32-compatibility-check}

Stellen Sie sicher, dass die Gegenstelle alle folgenden Voraussetzungen erfüllt.

??? "Voraussetzung 1: OpenVPN 2.6.0 oder neuer mit passender DCO-Unterstützung im Kernel"

    Führen Sie auf dem Gerät den folgenden Befehl aus.

    ```
    openvpn --version
    ```

    Die Versionsnummer muss **2.6.0 oder höher** sein. Der OpenVPN-Build muss DCO unterstützen und für den laufenden Kernel muss ein passendes DCO-Kernelmodul verfügbar sein. Die Versionsnummer allein reicht für die Prüfung nicht aus.

    Bei OpenVPN 2.6 zeigt die Kennzeichnung `[DCO]` in der Versionsausgabe, dass der OpenVPN-Build DCO unterstützt. Ob das Kernelmodul verfügbar ist und der Tunnel DCO tatsächlich verwendet, müssen Sie separat prüfen.

    Starten Sie unter Linux den Tunnel und prüfen Sie das OpenVPN-Startprotokoll. Eine Meldung wie `DCO device tun0 opened` bestätigt, dass OpenVPN eine DCO-Schnittstelle geöffnet hat. Der Schnittstellenname kann abweichen. Bei der Meldung "Kernel support for ovpn-dco missing, disabling data channel offload" fehlt die erforderliche Kernelunterstützung und DCO ist deaktiviert.

??? "Voraussetzung 2: Das Verschlüsselungsverfahren lautet AES-GCM oder CHACHA20-POLY1305"

    DCO unterstützt ausschließlich AEAD-Verfahren. Prüfen Sie die Einstellung `data-ciphers` bzw. `cipher` in den vom Server übertragenen Optionen oder im Clientprofil.

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    Auf GL.iNet-Routern ist **AES-256-GCM** der Standardwert für **Encryption Algorithm**. Prüfen Sie bei OpenVPN 2.6 die `data-ciphers`-Einstellungen beider Endpunkte und stellen Sie sicher, dass der Tunnel ein unterstütztes AEAD-Verfahren aushandelt.

    Bei einem älteren Verschlüsselungsverfahren wie AES-256-CBC verwendet der Tunnel kein DCO.

??? "Voraussetzung 3: Die Konfiguration enthält keine mit DCO unvereinbaren Optionen"

    Stellen Sie auf dem Server **Device Mode** auf **Tun** und verwenden Sie ein passendes TUN-Clientprofil. Prüfen Sie anschließend die lokale Konfiguration an beiden Endpunkten sowie die vom Server übertragenen Optionen auf Einstellungen, die DCO deaktivieren.

    * `disable-dco`

    * `compress`

    * Andere mit DCO unvereinbare Optionen

    Ist eine solche Option vorhanden, deaktiviert OpenVPN DCO automatisch.

**Checkliste**

| Prüfschritt | Anforderung |
| --- | --- |
| `openvpn --version` | 2.6.0 oder neuer |
| DCO-Unterstützung | Der OpenVPN-Build unterstützt DCO und ein passendes Kernelmodul ist verfügbar. Das Startprotokoll bestätigt, dass DCO verwendet wird. |
| Verschlüsselung des Datenkanals | AES-GCM oder CHACHA20-POLY1305 |
| Vom Server übertragene Optionen und Clientprofil | Weder `disable-dco` noch `compress` oder andere mit DCO unvereinbare Optionen sind vorhanden. |

### 3.3 Einrichtung {#33-setup-steps}

Die Schritte sind für alle Clientgeräte gleich.

1. Rufen Sie auf dem GL.iNet-Router **VPN** -> **OpenVPN Server** auf. Klicken Sie für die Ersteinrichtung auf **Generate Configuration**. Stellen Sie sicher, dass **Device Mode** auf **TUN** und **Encryption Algorithm** auf **AES-256-GCM** eingestellt sind. Klicken Sie dann auf **Export Client Configuration**.
2. Starten Sie den OpenVPN-Server.
3. Importieren Sie die Datei `.ovpn` auf dem anderen Gerät. Geben Sie gegebenenfalls die Zugangsdaten an.
4. Starten Sie den Tunnel. Jedes Gerät prüft die Voraussetzungen unter [3.2 Kompatibilität prüfen](#32-compatibility-check) für seine Seite. Sind sie erfüllt, verlagert das Gerät den Datenkanal in den Kernel.

Beachten Sie bei der Einrichtung die folgenden Punkte.

* **Jeder Endpunkt prüft seine eigene Konfiguration.** Der OpenVPN-Client und der OpenVPN-Server benötigen jeweils lokale DCO-Unterstützung und kompatible Tunneleinstellungen.
* **Jeder Endpunkt verlagert den Datenkanal unabhängig.** Ein Gerät verwendet DCO, wenn seine Konfiguration und die ausgehandelten Tunneleinstellungen kompatibel sind. Unterstützt die Gegenstelle kein DCO, wird der Tunnel trotzdem aufgebaut. Die Gegenstelle verarbeitet die Pakete im Benutzerraum und begrenzt dadurch die Gesamtgeschwindigkeit. Ihr Gerät verwendet weiterhin DCO.
* **Öffentliche VPN-Dienste verwenden DCO häufig nicht.** Viele kommerzielle Anbieter haben DCO auf ihren Servern nicht aktiviert. Ihr Router kann den Datenkanal weiterhin in seinen Kernel verlagern. Die Verarbeitung im Benutzerraum auf dem Server des Anbieters begrenzt jedoch die Geschwindigkeit. Wenn Sie DCO auf beiden Seiten nutzen möchten, bietet sich ein selbst betriebener Server an, beispielsweise ein GL.iNet-Router.

---

Verwandte Artikel

* [OpenVPN-Client](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [OpenVPN-Server](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN Data Channel Offload (offizielle README)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: Unleashing Superior VPN Performance](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
