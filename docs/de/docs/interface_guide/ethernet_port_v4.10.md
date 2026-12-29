# Ethernet-Port {#ethernet-port}

**Hinweis**: Diese Seite gilt ab Firmware v4.10. Falls auf Ihrem Gerät eine andere Firmwareversion installiert ist, wählen Sie unten die passende Anleitung aus.

<div class="gl-link-select" data-label="Firmwareversion" data-placeholder="Firmware v4.10 und neuer" markdown="1">

- [Firmware v4.9 und früher](ethernet_port.md)

</div>

---

Navigieren Sie auf der linken Seite des webbasierten Admin Panels zu **NETWORK** -> **Ethernet Port**.

Auf dieser Seite werden alle Schnittstellen des Routers angezeigt. Sie können den Verbindungsstatus jeder Schnittstelle prüfen, die Rollen der Ethernet-Ports (WAN oder LAN) verwalten und Portdetails wie MAC-Adresse und ausgehandelte Geschwindigkeit anzeigen. Darüber hinaus können Sie die physischen Schnittstellen beliebigen von Ihnen erstellten Subnetzen zuweisen.

Im folgenden Beispiel wird Slate 7 (GL-BE3600) verwendet. Die verfügbaren Ports können je nach Modell variieren.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: Wenn das Portsymbol blau hervorgehoben ist, ist die physische Verbindung aktiv.

- **Link Down**: Wenn das Portsymbol grau dargestellt wird, ist die physische Verbindung inaktiv.

- **Speed**: Ausgehandelte Übertragungsrate des Ethernet-Ports.

- **MAC**: MAC-Adresse des Ports.

- **VLAN Mode**: Der Betriebsmodus von LAN-Ports kann auf Standard Mode oder Multiple VLANs Mode eingestellt werden.

- **Native Network**: Das dem LAN-Port standardmäßig zugewiesene ungetaggte Subnetz.

- **Allowed VLANs**: Gibt die getaggten VLANs an, die diesen Port im Modus Multiple VLANs Mode passieren dürfen.

- **Settings**: Klicken Sie hier, um die Konfigurationsseite des jeweiligen Ports aufzurufen.

## WAN {#wan}

In diesem Abschnitt werden der Portmodus (WAN oder LAN), die MAC-Adresse und die ausgehandelte Geschwindigkeit angezeigt.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: Der aktuelle Betriebsmodus des physischen WAN-Ports. Sie können ihn bei Bedarf auf LAN einstellen.

- **MAC Mode**: Standardmäßig ist Factory Mode eingestellt. Sie können zu Clone Mode oder Random Mode wechseln.

- **MAC Address**: Die MAC-Adresse der WAN-Schnittstelle.

- **Negotiated Network Port Rate**: Die ausgehandelte Verbindungsgeschwindigkeit der WAN-Schnittstelle. Sie wird nur angezeigt, wenn eine gültige Verbindung erkannt wurde.

## LAN {#lan}

In diesem Abschnitt können Sie die ausgehandelte Verbindungsgeschwindigkeit des LAN-Ports anzeigen sowie dessen VLAN-Modus und Netzwerkzuordnungen konfigurieren.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: Gibt die Betriebsrolle des physischen LAN-Ports an. Die Standardeinstellung ist **LAN**.

    Bei unterstützten Modellen kann ein dafür vorgesehener LAN-Port als zweiter WAN-Port konfiguriert werden. Einzelheiten finden Sie unter [Dual-Ethernet WAN](#dual-ethernet-wan).

- **Negotiated Network Port Rate**: Die ausgehandelte Verbindungsgeschwindigkeit der LAN-Schnittstelle. Sie wird nur angezeigt, wenn eine gültige Verbindung erkannt wurde.

- **Mode**: Sie können je nach Bedarf zwischen zwei VLAN-Modi wählen (**Standard Mode** und **Multiple VLANs Mode**). Einzelheiten finden Sie unten.

    ??? "Standard Mode"

        Im Standard Mode überträgt ein Port ungetaggten Datenverkehr für ein einzelnes VLAN. Dieser Modus wird in der Regel zum Anschließen von Endgeräten wie Computern, Druckern und IP-Kameras verwendet.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: Gibt das Netzwerk an, dem ungetaggter Datenverkehr zugewiesen wird, der an diesem Port eingeht. Datenverkehr des ausgewählten VLANs wird über diesen Port ohne VLAN-Tags gesendet. Sie können für diesen Port ein Netzwerk aus der Dropdown-Liste auswählen: eines der Standardnetzwerke (`main (1)`, `guest (9)` oder `iot (10)`) oder ein von Ihnen erstelltes Subnetz.

            Wenn Sie beispielsweise `guest (9)` als Native Network für diesen LAN-Port auswählen und einen Computer daran anschließen, wird der vom Computer empfangene ungetaggte Datenverkehr `VLAN 9` zugewiesen. Der Computer wird dem Gastnetzwerk zugeordnet und unterliegt dessen Zugriffskontrollregeln.

    ??? "Multiple VLANs Mode"

        Im Multiple VLANs Mode kann ein Port getaggten Datenverkehr für mehrere VLANs und optional ungetaggten Datenverkehr für ein natives Netzwerk übertragen. Dieser Modus wird in der Regel zum Anschließen von VLAN-fähigen Switches oder Access Points verwendet.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: Gibt das Standardnetzwerk für ungetaggten Datenverkehr an diesem Port an. Sie können ein Netzwerk aus der Dropdown-Liste auswählen oder **Drop Untagged Packets** wählen, um sämtlichen eingehenden Datenverkehr ohne VLAN-Tags zu verwerfen.

        - **Allowed Tagged Networks**: Gibt an, welche VLANs diesen Port im getaggten Modus passieren dürfen. Sie können VLAN-Netzwerke aus der Liste auswählen; nur der entsprechende Datenverkehr wird weitergeleitet.

            Stellen Sie beispielsweise Native Network auf `main (1)` ein und wählen Sie unter Allowed Tagged Networks `guest (9)` und `iot (10)` aus. Der Port überträgt dann ungetaggten Datenverkehr für das Hauptnetzwerk und getaggten Datenverkehr für das Gast- und das IoT-Netzwerk über ein einziges Ethernet-Kabel.

## Dual-Ethernet WAN {#dual-ethernet-wan}

Mit der Funktion Dual-Ethernet WAN kann ein standardmäßiger LAN-Ethernet-Port in einen zweiten WAN-Port für Dual-Ethernet-Internetzugang umgeschaltet werden. Das sorgt für eine zuverlässige Backup-Verbindung und unterstützt, sofern kompatibel, die Bandbreitenbündelung für bandbreitenintensive Anwendungen. Außerdem können Sie gleichzeitig zwei unabhängige Netzwerke, beispielsweise ein berufliches und ein privates Netzwerk, verwenden, ohne zusätzliche Hardware zu benötigen.

??? "Unterstützte Modelle"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **Hinweis**: GL-E5800 (Mudi 7) verfügt über einen Ethernet-Port (standardmäßig LAN, auf WAN umschaltbar) und einen **OTG-fähigen USB-C-Port**. Um einen zweiten Ethernet-Port für Dual-Ethernet WAN hinzuzufügen, schließen Sie einen separat erhältlichen USB-C-zu-Ethernet-Adapter an den USB-C-Port an.

??? "Nicht unterstützte Modelle"

    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

Führen Sie die folgenden Schritte aus, um einen LAN-Port in einen WAN-Port umzuschalten. Als Beispiel wird Slate 7 (GL-BE3600) verwendet.

1. Klicken Sie auf der Seite **Ethernet Port** für den LAN-Port, den Sie konfigurieren möchten, auf **Settings**.

    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    Ändern Sie anschließend die Portrolle in **WAN** und klicken Sie auf **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Sie können zur Seite Ethernet Port zurückkehren und überprüfen, ob die Portrolle zu WAN gewechselt wurde.

    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. Der ausgewählte Port arbeitet nun als WAN-Port. Anschließend können Sie [hier](multi-wan.md) Multi-WAN konfigurieren.

## VLAN {#vlan}

### Was ist ein VLAN? {#what-is-vlan}

VLAN (Virtual Local Area Network) ist eine Technologie, die ein physisches Netzwerk in mehrere logische Netzwerke unterteilt. Damit lässt sich der Datenverkehr verschiedener Gerätegruppen trennen, und ihre Netzwerkzugriffsrechte können unabhängig voneinander verwaltet werden.

Geräte, die mit demselben Switch verbunden sind, können verschiedenen VLANs zugewiesen werden. Geräte im selben VLAN können normalerweise direkt miteinander kommunizieren, während verschiedene VLANs auf Layer 2 voneinander isoliert sind. Die Kommunikation zwischen VLANs erfordert Routing auf Layer 3 und muss durch die geltenden Firewall- oder Zugriffskontrollregeln zugelassen sein.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### VLAN-Anwendungsfälle {#vlan-use-cases}

VLANs werden in den folgenden Szenarien empfohlen:

- **Büro- und Gastnetzwerke trennen**: Weisen Sie Büro- und Gastgeräte verschiedenen VLANs zu. Erlauben Sie Gästen den Internetzugriff und beschränken Sie gleichzeitig mithilfe von Zugriffskontrollregeln deren Zugriff auf interne Ressourcen wie Bürocomputer und NAS-Geräte.

- **IoT-Geräte getrennt verwalten**: Platzieren Sie Kameras, Smart-Home-Geräte und andere IoT-Geräte in einem separaten Netzwerk mit eigenen Zugriffsrechten.

- **Mehrere Netzwerke über ein Ethernet-Kabel übertragen**: Schließen Sie einen VLAN-fähigen Switch oder AP an, um Büro-, Gast- und andere Netzwerke über ein einziges Kabel zu übertragen und so den Verkabelungsaufwand zu reduzieren.

### VLAN-ID und VLAN-Tag im Vergleich {#vlan-id-vs-vlan-tag}

Netzwerkgeräte verwenden **VLAN-IDs**, um VLANs zu unterscheiden, und **VLAN-Tags**, um VLAN-Informationen in Ethernet-Frames zu übertragen.

- Die **VLAN-ID** ist eine numerische Kennung für ein VLAN im Bereich von **1** bis **4094**, beispielsweise `VLAN 8` oder `VLAN 20`.

- Ein **VLAN-Tag** ist ein in einen Ethernet-Frame eingefügtes Feld, das die VLAN-ID enthält. Damit können Netzwerkgeräte bestimmen, zu welchem VLAN der Datenverkehr gehört.

Datenverkehr kann **ungetaggt** oder **getaggt** sein, je nachdem, ob er ein VLAN-Tag enthält:

- **Ungetaggter Datenverkehr**: Datenverkehr ohne VLAN-Tag. Endgeräte wie Computer und Drucker senden in der Regel ungetaggten Datenverkehr. Der empfangende Port weist ihn anhand seiner Konfiguration einem VLAN zu. Wird beispielsweise das Native Network eines Ports auf ein Netzwerk mit der VLAN-ID 20 eingestellt, wird eingehender ungetaggter Datenverkehr `VLAN 20` zugewiesen.

- **Getaggter Datenverkehr**: Datenverkehr mit einem VLAN-Tag. Er wird häufig auf Verbindungen zwischen Routern, Switches oder APs verwendet, um mehrere VLANs über ein einziges Ethernet-Kabel zu übertragen. Die VLAN-ID in jedem Tag unterscheidet den Datenverkehr. Die verbundenen Geräte müssen für die Verarbeitung der entsprechenden VLANs konfiguriert sein.

---

Noch Fragen? Besuchen Sie unser [Community-Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
