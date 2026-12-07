# Tor {#tor}

Tor (abgeleitet von **The Onion Router**) ist eine kostenlose Open-Source-Software, die anonyme Kommunikation ermöglicht. Mit Tor können Sie das Internet nutzen und dabei Ihre Privatsphäre schützen. [Mehr über Tor erfahren](https://www.torproject.org/){target="_blank"}.

Die Tor-Funktion leitet den für das Internet bestimmten TCP-Datenverkehr verbundener Geräte automatisch über das Tor-Netzwerk. Auf den einzelnen Geräten muss kein Proxy eingerichtet werden. Über Tor aufgerufene öffentliche Websites sehen die IP-Adresse des Tor-Ausgangsknotens anstelle Ihrer öffentlichen IP-Adresse.

**Hinweis:**

1. Diese Funktion befindet sich derzeit in der Beta-Phase und kann in einigen Ländern problematisch sein. Wenn Tor aktiviert ist, funktionieren die folgenden Funktionen nicht ordnungsgemäß:
    - VPN
    - DNS
    - IPv6
    - AdGuard Home

2. Tor ist für TCP-basierte Anwendungen ausgelegt und bietet keinen allgemeinen UDP-Transport.

## Unterstützte Modelle {#supported-models}

??? "Unterstützte Modelle"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MT3600BE (Beryl 7)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - *GL-SFT1200 (Opal)
    - *GL-MT1300 (Beryl)
    - *GL-E750/E750V2 (Mudi)

    **Hinweis**: Mit * markierte Modelle unterstützen Tor nicht nativ, Benutzer können Tor jedoch manuell über ein Plug-in installieren. Klicken Sie [hier](#manual-install) für Details.

??? "Nicht unterstützte Modelle"
    - GL-MG1300 (Mango 2)
    - GL-X2000 (Spitz Plus)
    - GL-AR750S (Slate)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

## Schnelleinrichtung {#quick-setup}

Gehen Sie auf der linken Seite des Web-Admin-Panels zu **VPN** -> **Tor**.

Bei Firmware-Version 4.8.4 und höher gehen Sie zu **APPLICATIONS** -> **Tor**.

Klicken Sie auf den Umschalter, um Tor zu aktivieren, aktivieren Sie bei Bedarf **Custom Exit Nodes**, und klicken Sie dann auf **Apply**.

![enable tor](https://static.gl-inet.com/docs/router/de/4/interface_guide/tor/enable_tor.png){class="glboxshadow"}

Tor baut anschließend die Verbindung auf. Wenn Ihr Netzwerk die Anforderungen erfüllt, zeigt das Web-Admin-Panel den Status **Connected** an.

![tor connected](https://static.gl-inet.com/docs/router/de/4/interface_guide/tor/connected.png){class="glboxshadow" width="672"}

## Manuelle Installation {#manual-install}

**Hinweis**: Auf einigen Modellen kann Tor manuell über ein Plug-in installiert werden, dies kann jedoch die CPU-Last erhöhen und die Reaktionsgeschwindigkeit des Systems verringern.

Gehen Sie auf der linken Seite des Web-Admin-Panels zu **APPLICATIONS** -> **Plug-ins**.

Suchen Sie nach **gl-sdk4-ui-torview** und installieren Sie es.

![torview](https://static.gl-inet.com/docs/router/de/4/interface_guide/tor/torview.jpg){class="glboxshadow"}

![torpage](https://static.gl-inet.com/docs/router/de/4/interface_guide/tor/torpage.jpg){class="glboxshadow"}

---

Haben Sie noch Fragen? Besuchen Sie unser [Community-Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
