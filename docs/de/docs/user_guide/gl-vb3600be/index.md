# Benutzerhandbuch für den Velica 7 Mesh Node (GL-VB3600BE) {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Produktübersicht {#product-overview}

Der Velica 7 Mesh Node (GL-VB3600BE) ist eine Dualband-Erweiterung mit Wi-Fi 7 für den Velica 7 Mesh Hub (GL-VB7200BE) und alle kompatiblen GL.iNet-Router mit Mesh-Funktion. Mit dem separat erhältlichen Knoten erweitern Sie die WLAN-Abdeckung Ihres bestehenden Netzwerks auf weitere Räume oder Etagen. Jeder Knoten bietet eine kombinierte WLAN-Geschwindigkeit von bis zu 3,6 Gbit/s und zwei 2.5GbE-Ethernet-Ports für kabelgebundenen Backhaul oder den Anschluss von Clients. Er unterstützt kabelgebundenen und drahtlosen Backhaul und übernimmt nach dem Beitritt zum Mesh-Netzwerk den WLAN-Namen und das Passwort des Hauptrouters.

![Anschlüsse des GL-VB3600BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Velica 7 Node einrichten {#how-to-set-up-velica-7-node}

> **Verwenden Sie das Velica 7 Mesh System als Set?** Der Hub und die beiden mitgelieferten Knoten sind ab Werk gekoppelt. Folgen Sie für die Ersteinrichtung der Anleitung [Mesh-System einrichten](../gl-vb7200be/index.md#set-up-the-mesh-system).

Gehen Sie wie folgt vor, um einen separat erworbenen Knoten zum Netzwerk Ihres Hauptrouters hinzuzufügen. Als Hauptrouter können Sie den Velica 7 Mesh Hub oder einen anderen kompatiblen GL.iNet-Router mit Mesh-Funktion verwenden.

### Vorbereitung {#before-you-begin}

1. Stellen Sie sicher, dass der Hauptrouter eingeschaltet, fertig eingerichtet und mit dem Internet verbunden ist.
2. Stellen Sie den Knoten zum Koppeln in der Nähe des Hauptrouters auf.
3. Schließen Sie den Knoten mit dem mitgelieferten USB-C-Netzteil (**5V/3A**) an die Stromversorgung an.
4. Warten Sie, bis die Status-LED des Knotens **langsam blau blinkt**. Der Knoten ist nun bereit zum Koppeln.

### Kopplung starten {#start-pairing}

Wählen Sie eine der folgenden Methoden, um den Knoten mit dem Hauptrouter zu koppeln.

??? note "Methode 1 – Mesh-Tasten verwenden"

    Diese Methode ist nur verfügbar, wenn Sie den Velica 7 Mesh Hub (GL-VB7200BE) als Hauptrouter verwenden.

    1. Drücken Sie am Hub GL-VB7200BE einmal die Taste **Mesh**, um die Kopplung zu starten. Der Hub bleibt 2 Minuten lang im Kopplungsmodus.
    2. Drücken Sie innerhalb von 2 Minuten am Knoten GL-VB3600BE einmal die Taste **Mesh**, um die Kopplung zu starten.
    3. Lassen Sie beide Geräte eingeschaltet und dicht beieinander stehen. Warten Sie, bis der Knoten dem Mesh-Netzwerk beigetreten ist und die WLAN-Einstellungen des Hubs übernommen hat.
    4. Prüfen Sie auf dem Touchscreen des Hubs oder auf der Seite **MESH** im Web-Admin-Panel, ob der Knoten online ist.

??? note "Methode 2 – Suche über den Hauptrouter"

    1. Verbinden Sie ein Gerät (z. B. einen Computer, Laptop oder ein Smartphone) mit dem Netzwerk des Hauptrouters.
    2. Öffnen Sie auf diesem Gerät einen Webbrowser und rufen Sie die Verwaltungsadresse des Hauptrouters auf. Die Standardadresse lautet [http://192.168.8.1](http://192.168.8.1). Falls Sie die Adresse geändert haben, verwenden Sie die neue Adresse. Melden Sie sich mit dem Admin-Passwort an.
    3. Öffnen Sie nach der Anmeldung die Seite **MESH**. Wählen Sie den Modus **Main Router** aus und klicken Sie auf **Start Scanning**.

        ![WLAN-Suche starten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Wählen Sie Ihren Knoten GL-VB3600BE aus und klicken Sie auf **Add**.

        ![Knoten auswählen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Warten Sie, bis der Knoten dem Netzwerk beigetreten ist und seine Konfiguration synchronisiert hat. Sobald der Knoten zum Netzwerk des Hauptrouters hinzugefügt wurde, wird er in der Mesh-Topologie wie unten abgebildet als online angezeigt.

        ![Mesh-Topologie](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Optional) Um weitere Knoten des Typs GL-VB3600BE hinzuzufügen, klicken Sie auf **Add** und wählen Sie **Wi-Fi Scan**, um die Suche zu starten.

        ![Knoten hinzufügen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Methode 3 – Kabelgebundener Backhaul"

    Öffnen Sie im Web-Admin-Panel des Hauptrouters **MESH** und wählen Sie **Main Router**, falls dieser Modus noch nicht aktiv ist. Verbinden Sie einen LAN-Port des Hauptrouters über ein Kabel der Kategorie Cat6/Cat6A oder höher mit einem der beiden Ethernet-Ports des Knotens. Warten Sie, bis die Konfiguration synchronisiert ist, und überprüfen Sie die Mesh-Topologie im Web-Admin-Panel des Hauptrouters.

    An den freien Port können Sie einen kabelgebundenen Client anschließen.

> **Knoten nicht gefunden?** Stellen Sie sicher, dass sich der Knoten in der Nähe des Hauptrouters befindet und seine LED langsam blau blinkt. Starten Sie dann die Suche erneut.

> Wenn die LED dauerhaft blau leuchtet oder schnell blau blinkt, warten Sie, bis der Startvorgang, die Kopplung oder das Firmware-Update abgeschlossen ist.

> Falls der Knoten mit einem anderen Router gekoppelt war, halten Sie bei eingeschaltetem Knoten die Taste **Reset** an der Unterseite **10 Sekunden** lang gedrückt. Dadurch werden alle Daten einschließlich der Kopplungsinformationen gelöscht. Warten Sie, bis die LED langsam blau blinkt, und versuchen Sie dann erneut, den Knoten hinzuzufügen.

### Knoten aufstellen {#place-the-node}

Stellen Sie den Knoten nach der Kopplung dort auf, wo Sie eine bessere Abdeckung benötigen. Bei drahtlosem Backhaul muss der Knoten in WLAN-Reichweite des bestehenden Mesh-Netzwerks bleiben. Stellen Sie ihn bei schwacher Verbindung näher am Hauptrouter auf. Bei kabelgebundenem Backhaul schließen Sie das Ethernet-Kabel wieder an einen LAN-Anschluss an, der zum Hauptrouter führt. Schließen Sie den Knoten wieder an die Stromversorgung an und prüfen Sie, ob er wieder online ist.

Nach dem Beitritt verwendet der Knoten denselben WLAN-Namen und dasselbe Passwort wie der Hauptrouter. Verbinden Sie Ihre Geräte mit dem bestehenden Netzwerk, um das Mesh-Netzwerk im ganzen Haus zu nutzen.

## Knoten verwalten {#manage-your-node}

Melden Sie sich auf einem mit dem Mesh-Netzwerk verbundenen Gerät am Web-Admin-Panel des Hauptrouters an. Öffnen Sie die Seite **MESH**, um den Online-Status, die Art des Backhauls und die Verbindungsqualität des Knotens anzuzeigen.

![Übersicht der Mesh-Knoten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Klicken Sie in der Topologie auf einen Mesh-Knoten, um Details anzuzeigen und die verfügbaren Verwaltungsfunktionen zu nutzen.

![Details zum Mesh-Knoten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
