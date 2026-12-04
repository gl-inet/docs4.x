# U-Boot verwenden, um Ihren Router wiederherzustellen {#using-uboot-to-unbrick-your-router}

Wenn Sie Ihren Router aufgrund von DIY-Projekten oder dem Flashen einer falschen Firmware beschädigt haben, kann der Zugriff fehlschlagen. In diesem Fall können Sie die Firmware über das U-Boot-Failsafe neu installieren.

**Hinweis:** Der U-Boot-Vorgang entfernt die Einstellungen Ihres Routers und installierte Plugins.

---

## Vorbereitung {#preparation}

Sie benötigen Folgendes.

- Einen Computer oder Laptop mit Ethernet-Port. Falls kein Ethernet-Port vorhanden ist, benötigen Sie zusätzlich einen USB-Ethernet-Adapter.
- Ein Ethernet-Kabel
- Einen Stift oder eine Büroklammer (optional), falls die Reset-Taste Ihres Routers in einer kleinen Öffnung versenkt ist.

**Hinweis**: GL-E5800 (Mudi 7) unterstützt derzeit kein Firmware-Flashen über U-Boot.

## Schritte zur Wiederherstellung {#unbrick-steps}

Sehen Sie sich dieses Video-Tutorial an oder folgen Sie den nachstehenden Schritten, um auf die U-Boot-Web-Oberfläche zuzugreifen und die Firmware neu zu installieren.

<iframe width="560" height="315" src="https://www.youtube.com/embed/pz0DidfIXRk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<small>Die Schritte zur Verwendung von U-Boot für die Neuinstallation der Firmware sind im Wesentlichen gleich, und dieses Video verwendet Mudi/Mudi V2 als Beispiel. Für andere Modelle können Sie den nachfolgenden Anweisungen folgen.</small>

1. Laden Sie die U-Boot-Firmware aus dem [Download-Center für Router-Firmware](https://dl.gl-inet.com/){target="_blank"} auf Ihren Computer herunter.

    Einige Modelle bieten zwei Firmware-Varianten. Bitte laden Sie die U‑Boot-kompatible Firmware herunter.

2. Trennen Sie den Router von der Stromversorgung. Verbinden Sie einen Computer mit dem **Ethernet-LAN-Port** des Routers und lassen Sie alle anderen Ports unverbunden.

    !!! note

        Bei einigen Modellen kann ein bestimmter einzelner LAN-Port auf WAN umgeschaltet werden. Bitte verwenden Sie diesen LAN-Port nicht zum Flashen der Firmware. Zum Beispiel beim GL-MT6000 (Flint 2) verwenden Sie nicht LAN 1. Bitte verwenden Sie stattdessen LAN 2, LAN 3 oder LAN 4.

3. Halten Sie die Reset-Taste fest gedrückt, **während Sie den Router einschalten**. **Lassen Sie die Reset-Taste beim unten angegebenen Signal für Ihr Modell los.** Bei einem Router mit Touchscreen lassen Sie sie erst los, wenn der Bildschirm Sie dazu auffordert.

    !!! note "Signale zum Loslassen der Reset-Taste nach Modell"

        Bei identischen Routermodellen aus unterschiedlichen Produktionschargen können die LED-Farben und Blinkmuster abweichen. Der U-Boot-Wiederherstellungsvorgang bleibt gleich. Achten Sie auf die Änderung des Blinkmusters.

        - Für **GL-MT6000 (Fortify)**: Die blaue LED blinkt 6-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-MG1300 (Mango 2)**: Die blaue LED blinkt 7-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-BE14000 (Flint 4), GL-BE10000 (Slate 7 Pro) und GL-BE3600 (Slate 7)**: Nach etwa 5 Sekunden gedrückter Reset-Taste erscheint ein 5-Sekunden-Countdown auf dem Touchscreen. Halten Sie die Reset-Taste weiter gedrückt, bis die nächste Aufforderung auf dem Bildschirm erscheint, z. B. die IP-Adresse Ihres Computers manuell auf 192.168.1.2 setzen und mit dem Browser http://192.168.1.1 besuchen. Fahren Sie mit Schritt 4 fort.

        - Für **GL-MT3600BE (Beryl 7)**: Die blaue LED blinkt 7-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-MT5000 (Brume 3)**: Die Power-LED blinkt 7-mal blau, dann leuchtet sie dauerhaft weiß.

        - Für **GL-BE6500 (Flint 3e)**: Die blaue LED blinkt 6-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-BE9300 (Flint 3)**: Die blaue LED blinkt 6-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-X2000 (Spitz Plus)**: Die Internet-LED blinkt 5-mal, dann bleibt die Wi-Fi-LED an.

        - Für **GL-B3000 (Marble)**: Die blaue LED blinkt 7-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-MT6000 (Flint 2)**: Die blaue LED blinkt 6-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-MT3000 (Beryl AX)**: Die blaue LED blinkt 6-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-MT2500/GL-MT2500A (Brume 2)**: Die Power-LED blinkt 5-mal blau, dann leuchtet sie dauerhaft weiß.

        - Für **GL-X3000 (Spitz AX)**: Die Internet-LED blinkt 5-mal, dann bleibt die Wi-Fi-LED an.

        - Für **GL-XE3000 (Puli AX)**: Die Internet-LED blinkt 5-mal, dann bleibt die Wi-Fi-LED an.

        - Für **GL-XE300 (Puli)**: Die LAN-LED blinkt 5-mal, dann bleibt die Wi-Fi-LED an.

        - Für **GL-E750 (Mudi)**: Auf dem Bildschirm wird zunächst „Booting" angezeigt, gefolgt von „Reset Counting 1 to 4" und schließlich „Please Open Web 192.168.1.1".

        - Für **GL-X750 (Spitz)**: Die Internet-LED blinkt 5-mal, dann bleibt die Wi-Fi-LED an.

        - Für **GL-AX1800 (Flint)**: Die blaue LED blinkt 5-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-AXT1800 (Slate AX)**: Die blaue LED blinkt 5-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-SFT1200 (Opal)**: Die blaue LED blinkt 5-mal, dann leuchtet sie dauerhaft weiß.

        - Für **GL-MT1300 (Beryl)**: Die blaue LED blinkt zweimal langsam, dann blinkt sie 5-mal schneller und leuchtet dauerhaft weiß.

        - Für **GL-A1300 (Slate Plus)**: Die LED blinkt 5-mal langsam, bleibt dann kurz an, dann blinkt sie die ganze Zeit schnell.

        - Für **GL-MT300N-V2 (Mango)** und **GL-AR300M (Shadow)**: Die LED blinkt 5-mal.

        - Für **GL-X300B (Collie)**: Die WAN-LED blinkt 5-mal, dann bleibt die Wi-Fi-LED an.

        - Für **GL-AP1300 (Cirrus)**: Die Power-LED blinkt 5-mal langsam, bleibt dann kurz an, dann blinkt sie die ganze Zeit schnell.

        - Für **GL-B1300 (Convexa-B)** und **GL-S1300 (Convexa-S, EOL)**: Die LED blinkt 4-mal.

            Die ganz linke Power-LED bleibt die ganze Zeit an, während die ganz rechte Wi-Fi-LED 4-mal blinkt, dann leuchtet die mittlere Mesh-LED dauerhaft.

            (Bei einigen älteren GL-B1300 bleibt die ganz linke Power-LED die ganze Zeit an, und sowohl die mittlere LED als auch die ganz rechte LED blinken gleichzeitig 5-mal, dann bleiben sie an.)

        - Für **GL-B2200 (Velica)**: Die beiden LEDs starten blau, werden dann weiß und blinken 5-mal, dann leuchten sie dauerhaft blau.

        - Für **GL-SF1200**: Die 5G-LED blinkt 5-mal, dann leuchtet sie dauerhaft.

        - Für **GL-S200** blinkt die cyan-farbene LED 5-mal, wird dann kurz violett, dann leuchtet sie dauerhaft cyan.

        - Für **GL-AR750 (Creta)** und **GL-AR750S-EXT (Slate)**: Die LED blinkt 5-mal.

        - Für **GL-USB150 (Microuter)**, **microuter-N300** und **GL-AR150 (White)**: Die LED blinkt 5-mal.

        - Für **GL-MV1000/GL-MV1000W (Brume)**: Keine wiederholten LED-Blinksignale. Power- und WAN-LEDs bleiben die ganze Zeit an.

        - Für **GL-MiFi**: Die LED blinkt 6-mal.

        - Für **GL-MT300N** und **GL-MT300A**: Die LED blinkt 3-mal.

4. Setzen Sie die IP-Adresse Ihres Computers manuell auf **192.168.1.2**. Bitte prüfen Sie die schrittweise Anleitung für verschiedene Betriebssysteme unten:

    ??? "Windows 7 / Windows 10"

        1. Gehen Sie zu **Systemsteuerung** -> **Netzwerk und Internet** -> **Netzwerk- und Freigabecenter** -> **Adaptereinstellungen ändern**.

        2. Rechtsklick auf **LAN-Verbindung** -> **Eigenschaften**.

        3. Klicken Sie auf **Internetprotokoll, Version 4 (TCP/IPv4)** -> **Eigenschaften**.

        4. Setzen Sie die **IP-Adresse** manuell auf `192.168.1.2`.

        5. Setzen Sie die **Subnetzmaske** auf `255.255.255.0`.

            ![ipv4 properties](https://static.gl-inet.com/docs/router/de/4/faq/debrick/set_ip.jpg){class="glboxshadow"}

        6. Klicken Sie auf die Schaltfläche **OK**.

    ??? "Windows 11"

        1. Öffnen Sie Einstellungen.

        2. Klicken Sie auf **Netzwerk & Internet**.

        3. Klicken Sie auf die Registerkarte **Ethernet**.

            ![windows 11 ethernet](https://static.gl-inet.com/docs/router/de/4/faq/debrick/windwos11_ethernet.png){class="glboxshadow"}

        4. Klicken Sie unter dem Abschnitt „IP-Zuweisung" auf die Schaltfläche **Bearbeiten**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/de/4/faq/debrick/windows11_ethernet_ip_assignment_edit.png){class="glboxshadow"}

        5. Wählen Sie die Option **Manuell**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/de/4/faq/debrick/windows11_ethernet_edit_ip_settings.png){class="glboxshadow"}

        6. Schalten Sie den **IPv4-Schalter** ein.

        7. Setzen Sie die statische **IP-Adresse** auf **192.168.1.2**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/de/4/faq/debrick/windows11_ethernet_edit_ip_settings_2.png){class="glboxshadow"}

        8. Geben Sie die **Subnetzmaske** als **255.255.255.0** an.

        9. Klicken Sie auf die Schaltfläche **Speichern**.

    ??? "macOS"

        **Hinweis:** Die folgenden Schritte zeigen die Benutzeroberfläche von macOS Big Sur 11. Wählen Sie für andere macOS-Versionen Ihre Version beim [Apple Support](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"} aus, um die passende Anleitung zu sehen.

        1. Klicken Sie auf das **Apple**-Symbol in der oberen linken Ecke des Bildschirms und wählen Sie **Systemeinstellungen**.

            ![macos system preferences](https://static.gl-inet.com/docs/router/de/4/faq/debrick/macos_system_preferences.png){class="glboxshadow"}

        2. Klicken Sie auf **Netzwerk**.

            ![macos system preferences network](https://static.gl-inet.com/docs/router/de/4/faq/debrick/macos_system_preferences_network.png){class="glboxshadow"}

        3. Klicken Sie links auf **Ethernet** und dann auf die Dropdown-Box neben **IPv4 konfigurieren** und wählen Sie **Manuell**. Falls Sie einen USB-Ethernet-Adapter verwenden, wird Ethernet möglicherweise nicht gefunden und es kann unter dem Namen des USB-Ethernet-Adapters angezeigt werden.

            ![macos ip manually](https://static.gl-inet.com/docs/router/de/4/faq/debrick/macos_ip_manually_1.png){class="glboxshadow"}

        4. Geben Sie die **IPv4-Adresse** mit `192.168.1.2`, **Subnetzmaske** mit `255.255.255.0`, **Router** mit `192.168.1.1` ein und klicken Sie dann auf die Schaltfläche „Anwenden" in der unteren rechten Ecke.

            ![macos ip manually](https://static.gl-inet.com/docs/router/de/4/faq/debrick/macos_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        Die folgenden Schritte verwenden Ubuntu 24.04 LTS Desktop als Beispiel.

        1. Öffnen Sie **Settings** -> **Network** und klicken Sie auf das Zahnradsymbol neben der Verbindung **Wired**.

            ![linux ip manually 1](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. Wählen Sie die Registerkarte **IPv4** und stellen Sie **IPv4 Method** auf **Manual**. Tragen Sie unter **Addresses** für **Address** den Wert `192.168.1.2` und für **Netmask** den Wert `255.255.255.0` ein.

            ![linux ip manually 2](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. Klicken Sie auf **Apply**. Deaktivieren Sie die kabelgebundene Verbindung und aktivieren Sie sie erneut, damit die Änderungen wirksam werden.

5. Verwenden Sie Ihren Webbrowser, um **http://192.168.1.1** aufzurufen. Dies ist die U-Boot-Web-Oberfläche.

    ![Uboot web ui](https://static.gl-inet.com/docs/router/de/4/faq/debrick/uboot_ui.png){class="glboxshadow"}

    !!! Note

        - Falls Sie nicht auf die U-Boot-Web-Oberfläche zugreifen können, prüfen Sie, ob Sie VPN- oder Proxy-Software verwenden. Deaktivieren Sie jegliche VPN- oder Proxy-Software, einschließlich Tailscale und ZeroTier.

        - Die oben gezeigte U-Boot-Web-Oberfläche entspricht möglicherweise nicht genau dem, was Sie sehen, da die U-Boot-Version für verschiedene Produktionsdaten unterschiedlich ist. In einigen Extremfällen empfehlen wir, die U-Boot-Version zu aktualisieren. Bitte beziehen Sie sich auf das Tutorial [hier](upgrade_uboot_version.md).

6. Klicken Sie auf **Choose file** und wählen Sie die Firmwaredatei aus. Klicken Sie dann auf **Update firmware**.

7. Warten Sie etwa 3 Minuten. **Schalten Sie das Gerät während der Firmwareaktualisierung nicht aus.** Nach erfolgreicher Installation der Firmware startet der Router automatisch neu.

    ![updating](https://static.gl-inet.com/docs/router/en/4/faq/debrick/updating.png){class="glboxshadow"}

    Prüfen Sie nach dem Neustart anhand der [LED-Statusanzeigen](led.md), was die LEDs für Ihr Modell anzeigen.

8. Machen Sie die in Schritt 4 geänderten IP-Einstellungen rückgängig. Verbinden Sie Ihren Computer per Ethernet-Kabel mit dem LAN-Port des Routers oder stellen Sie eine WLAN-Verbindung her. Sie können dann über **192.168.8.1** wieder auf das Web-Admin-Panel des Routers zugreifen.

    **Hinweis:** Möglicherweise müssen Sie ein Inkognito- oder InPrivate-Fenster öffnen oder den Browsercache und die Cookies löschen, bevor Sie auf den Router zugreifen können.

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
