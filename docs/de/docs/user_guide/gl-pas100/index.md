# PAS100 (GL-PAS100) Benutzerhandbuch {#pas100-gl-pas100-user-guide}

## Produktübersicht {#product-overview}

PAS100 (GL-PAS100) ist ein Dongle für den privaten Fernzugriff. Damit können Sie aus der Ferne auf Ihr Heim- oder Büronetzwerk zugreifen und dessen Internetverbindung nutzen. Der Dongle wird per Ethernet oder WLAN verbunden und lässt sich mit Ihrem vorhandenen Router verwenden. Über den integrierten Touchscreen richten Sie das Gerät ein und erstellen einen Zugangscode, ganz ohne Webportal. Unterwegs können Sie mit der GoodPAS-App oder einem kompatiblen GL.iNet-Reiserouter eine verschlüsselte Verbindung zu PAS100 herstellen. So haben Sie Zugriff auf Dateien, interne Webseiten, NAS-Geräte und andere Ressourcen, die sonst nur im Heim- oder Büronetzwerk erreichbar sind.

![Bedienelemente und Anschlüsse von PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Lieferumfang {#package-contents}

Zum Lieferumfang gehören:

- 1 x PAS100 (GL-PAS100)
- 1 x Benutzerhandbuch
- 1 x Dankeskarte
- 1 x Ethernet-Kabel
- 1 x Stromkabel
- 1 x Netzteil
- 1 x Steckadapter (je nach Lieferland)

## Touchscreen {#touchscreen}

| Anzeige | Beschreibung |
| :-------------------------------- | :------------------ |
| ![Startvorgang](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Gerät startet** |
| ![Sperrcode festlegen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Code für die Bildschirmsperre festlegen**<br>Legen Sie zum Schutz Ihrer Privatsphäre einen Sperrcode für den Touchscreen von PAS100 fest. |
| ![Netzwerkverbindung einrichten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Netzwerkverbindung**<br>Richten Sie eine Internetverbindung per Ethernet oder WLAN ein. |
| ![Startbildschirm](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Startbildschirm**<br>Unter **Account** erstellen Sie einen Verknüpfungscode, um PAS100 für die Fernverwaltung über die GoodPAS-App mit Ihrem Konto zu verknüpfen.<br>Unter **Device** erstellen Sie einen Zugangscode für den Fernzugriff und verwalten verbundene Clients.<br>Unter **Settings** verwalten Sie den Sperrcode für den Touchscreen, Firmware-Updates und Netzwerkeinstellungen. |
| ![Grundeinstellungen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Grundeinstellungen**<br>Unter **Passcode** aktivieren oder deaktivieren Sie die Touchscreen-Sperre oder ändern den Sperrcode.<br>Unter **Update** aktualisieren Sie die Firmware des Geräts.<br>Unter **Network** richten Sie Internetverbindungen und das Failover ein. |
| ![Netzwerkeinstellungen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Netzwerkeinstellungen**<br>Unter **Ethernet** richten Sie die kabelgebundene Netzwerkverbindung ein.<br>Unter **Wi-Fi** stellen Sie eine WLAN-Verbindung her.<br>Wenn **Failover** aktiviert ist, wechselt das Gerät bei einer Unterbrechung der Ethernet-Verbindung automatisch zu WLAN. |

## Verbindung mit PAS100 herstellen {#how-to-connect-to-pas100}

### 1. Einschalten {#1-power-on}

Setzen Sie das zweiteilige Netzteil zusammen. Schließen Sie es an PAS100 an und stecken Sie es in eine Steckdose. PAS100 startet automatisch.

### 2. Mit dem Internet verbinden {#2-connect-to-the-internet}

Stellen Sie für PAS100 eine Internetverbindung per Ethernet oder WLAN her.

- Ethernet

    Verbinden Sie den Ethernet-Port von PAS100 über ein Ethernet-Kabel mit einem Router, einem Netzwerk-Switch oder einer Netzwerkdose mit Internetzugang.

- WLAN

    Tippen Sie auf das WLAN-Symbol auf dem Touchscreen, um nach verfügbaren Netzen zu suchen. Wählen Sie das gewünschte Netz aus, geben Sie das zugehörige Passwort ein und tippen Sie auf **Apply**.

Sobald PAS100 mit dem Netzwerk verbunden ist, erscheint auf dem Touchscreen die Meldung „IP Obtained“.

### 3. Code für die Bildschirmsperre festlegen {#3-set-a-screen-lock-passcode}

Folgen Sie aus Sicherheitsgründen den Anweisungen auf dem Bildschirm, um einen Sperrcode für den Touchscreen festzulegen. Unter **Settings** -> **Passcode** können Sie die Touchscreen-Sperre aktivieren oder deaktivieren und den Sperrcode ändern.

### 4. Fernzugriff einrichten {#4-set-up-remote-access}

PAS100 arbeitet in einem GoodPAS-Netzwerk ausschließlich als Hauptknoten (Main Node) und stellt sichere Verbindungen zu einem oder mehreren Client-Knoten (Client Nodes) her. Verbundene Client-Knoten können auf Geräte und Dienste im lokalen Netzwerk zugreifen, mit dem PAS100 verbunden ist. Für den Internetzugriff verwenden sie die öffentliche IP-Adresse dieses Netzwerks.

Als Client-Knoten können Sie einen kompatiblen GL.iNet-Reiserouter oder ein Gerät mit der GoodPAS-App verwenden. Richten Sie den Fernzugriff nach einer der folgenden Anleitungen ein.

#### Mit der GoodPAS-App {#using-the-goodpas-app}

In diesem Beispiel richten wir mit PAS100 und einem Laptop mit der GoodPAS-App ein GoodPAS-Netzwerk ein.

1. Installieren Sie die GoodPAS-App.

    Die GoodPAS-App ist für Windows, macOS, Android und iOS verfügbar. Scannen Sie den QR-Code auf dem Touchscreen oder öffnen Sie die [Downloadseite der GoodPAS-App](https://www.gl-inet.com/pages/app-pas){target="_blank"}, um die App auf Geräten wie Smartphones oder Computern herunterzuladen und zu installieren.

    ![GoodPAS-App herunterladen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Verbinden Sie Ihren Laptop per WLAN oder Ethernet mit einem Netzwerk mit Internetzugang.

3. Erstellen Sie einen Zugangscode.

    Tippen Sie auf dem Touchscreen von PAS100 auf das Symbol **Device**, um einen Zugangscode zu erstellen.

    ![Zugangscode erstellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Hinweis**: Der Zugangscode ist **30** Minuten lang gültig. Nach Ablauf müssen Sie für die Verbindung einen neuen Code erstellen.

4. Geben Sie den Zugangscode ein.

    Öffnen Sie die GoodPAS-App auf Ihrem Laptop und geben Sie den Zugangscode ein. Die App verbindet sich daraufhin automatisch mit PAS100.

    In der GoodPAS-App auf einem Mobilgerät können Sie zum Verbinden auch den QR-Code scannen und so die manuelle Eingabe des Zugangscodes überspringen.

    ![Zugangscode eingeben](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    Nach dem Verbindungsaufbau zeigt die Startseite der GoodPAS-App die öffentliche IP-Adresse des Ausgangsknotens und den Verbindungsstatus an.

    ![Startseite der GoodPAS-App](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### Mit einem GL.iNet-Reiserouter {#using-a-glinet-travel-router}

In diesem Beispiel richten wir mit **PAS100** und **Beryl AX (GL-MT3000)** ein GoodPAS-Netzwerk ein.

**Hinweis**: Der Reiserouter muss GoodPAS unterstützen und Firmware v4.11.1 oder neuer verwenden.

1. Tippen Sie auf dem Touchscreen von PAS100 auf das Symbol **Device**, um einen Zugangscode zu erstellen.

    ![Zugangscode erstellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Hinweis**: Der Zugangscode ist **30** Minuten lang gültig. Nach Ablauf müssen Sie für die Verbindung einen neuen Code erstellen.

2. Melden Sie sich im Web-Admin-Panel von Beryl AX an und öffnen Sie die Seite **INTERNET**. Stellen Sie die Verbindung über eine der unterstützten Methoden her: Ethernet, Repeater, Tethering oder Mobilfunk.

    Im folgenden Beispiel ist Beryl AX mit dem persönlichen Hotspot eines iPhone 17 in Shenzhen verbunden, das das Netz von China Unicom in der Provinz Guangdong nutzt.

    ![Internetverbindung des Reiserouters](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. Öffnen Sie im Web-Admin-Panel von Beryl AX **CLOUD SERVICES** -> **GoodPAS** und klicken Sie auf **Get Started**.

    ![GoodPAS-Einrichtung starten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    Geben Sie den in Schritt 1 erstellten Zugangscode ein.

    ![Zugangscode auf dem Reiserouter eingeben](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    Warten Sie, bis die Überprüfung abgeschlossen ist. Beryl AX stellt daraufhin die Verbindung zu PAS100 her. Sie können nun über das Netzwerk, mit dem PAS100 verbunden ist, auf das Internet zugreifen.

    ![Aktive GoodPAS-Verbindung](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    Auf der GoodPAS-Seite des Reiserouters können Sie den Verbindungsstatus prüfen, die Verbindungsgeschwindigkeit messen und den Zugriffsmodus einstellen. Weitere Informationen finden Sie in der [GoodPAS-Anleitung](../../interface_guide/goodpas_4.11.md).

## Verwaltung über die GoodPAS-App {#goodpas-app-management}

Die GoodPAS-App von GL.iNet ermöglicht den Fernzugriff und die Verwaltung von PAS-Geräten. Wenn Sie PAS100 in der App mit Ihrem Konto verknüpfen, können Sie Geräteinformationen einsehen und verbundene Clients aus der Ferne verwalten.

### Anmelden und ein Gerät verknüpfen {#sign-in-and-bind-a-device}

1. Öffnen Sie in der GoodPAS-App die Seite **Sign in** und melden Sie sich mit Ihrem GL.iNet-Konto an. Falls Sie noch kein Konto haben, erstellen Sie zuerst eines.

    ![In der GoodPAS-App anmelden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Tippen Sie auf dem Touchscreen von PAS100 auf das Symbol **Account**, um einen Verknüpfungscode zu erstellen.

    ![Verknüpfungscode erstellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Hinweis**: Der Verknüpfungscode ist **1** Minute lang gültig. Nach Ablauf müssen Sie einen neuen Code erstellen.

3. Öffnen Sie in der GoodPAS-App die Seite **My Devices** und geben Sie den Verknüpfungscode ein, um PAS100 mit Ihrem Konto zu verknüpfen. Das verknüpfte Konto wird auch auf dem Touchscreen von PAS100 angezeigt.

    ![Verknüpfungscode eingeben](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    Wenn Sie mehrere PAS100-Geräte besitzen, klicken Sie unten rechts auf **+** und geben Sie für jedes Gerät den jeweiligen Verknüpfungscode ein, um es Ihrem Konto hinzuzufügen.

    ![Weitere Geräte verknüpfen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    Klicken Sie nach dem Verknüpfen in der App auf das entsprechende Gerät, um die Verwaltungsseite zu öffnen. Dort können Sie grundlegende Geräteinformationen abrufen, den Verbindungsstatus der Clients prüfen und neue Clients hinzufügen.

### Clients verwalten {#manage-clients}

Die Clientliste zeigt für jeden Client den Verbindungsstatus, die Verbindungsdauer oder den Zeitpunkt der letzten Verbindung an. Hier können Sie weitere Clients aus der Ferne hinzufügen, umbenennen oder entfernen.

**Hinweis**: Ein grüner Punkt kennzeichnet einen verbundenen Client. Ein grauer Punkt kennzeichnet einen getrennten Client.

![Clientliste](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

Klicken Sie in der Clientliste auf das Stiftsymbol, um einen Client umzubenennen, oder auf das Papierkorbsymbol, um ihn zu entfernen.

Um unterwegs ein neues Client-Gerät mit PAS100 zu verbinden, klicken Sie oben auf der Verwaltungsseite auf **Add Client** und geben Sie einen Namen für den Client ein.

![Client hinzufügen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

Daraufhin wird automatisch ein Zugangscode erstellt. Klicken Sie auf **Copy**, um den Code zu kopieren, auf **QR Code**, um den QR-Code anzuzeigen, oder auf **Share**, um den Code zu teilen.

![Zugangscode für den neuen Client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Geben Sie den Zugangscode auf dem neuen Client-Gerät ein, um es mit PAS100 zu verbinden. Nach dem Verbindungsaufbau erscheint der Client in der Clientliste.

![Neuer Client in der Clientliste](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### Geräteinformationen anzeigen {#view-device-information}

Klappen Sie **Basic info** auf, um den Gerätenamen, die Geräte-ID, die MAC-Adresse und die Firmwareversion von PAS100 anzuzeigen.

![Grundlegende Geräteinformationen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

Klicken Sie auf das Stiftsymbol neben dem Gerätenamen, um einen eigenen Namen festzulegen.

![Gerätenamen ändern](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Geräteverknüpfung aufheben {#unbind-the-device}

Um die Verknüpfung zwischen PAS100 und Ihrem Konto aufzuheben, klicken Sie unten auf der Seite auf **Unbind**. Die Informationen zum verknüpften Konto werden dabei auch auf PAS100 gelöscht.

![Geräteverknüpfung aufheben](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## Häufig gestellte Fragen {#faq}

1. **Was ist GoodPAS und wie hängt es mit PAS100 zusammen?**

    GoodPAS ist ein Private Access System (PAS), das Hardware und Software kombiniert. Es ermöglicht den Zugriff aus einem externen Netzwerk auf Geräte und Dienste im Heim- oder Büronetzwerk über verschlüsselte Tunnel.

    PAS100 ist ein eigenständiges Gerät für den Betrieb eines GoodPAS-Servers. Einige GL.iNet-Router bieten je nach Modell und Firmwareversion eine integrierte GoodPAS-Funktion.

2. **Auf welche Geräte und Dienste kann ich mit PAS100 aus der Ferne zugreifen?**

    Sie können aus der Ferne auf erreichbare Geräte und Dienste im Heim- oder Büronetzwerk zugreifen, mit dem PAS100 verbunden ist, etwa auf NAS-Geräte, IP-Kameras, Drucker und interne Systeme. Welche Ressourcen erreichbar sind, hängt von Ihrer Netzwerkkonfiguration und Ihren Zugriffsberechtigungen ab.

3. **Kann PAS100 gleichzeitig mit Ethernet und WLAN verbunden sein? Kann ich die Verbindung manuell auswählen?**

    PAS100 kann gleichzeitig mit Ethernet und WLAN verbunden sein. Für den Internetzugang nutzt PAS100 jeweils eine Verbindung. Ethernet hat Vorrang. Eine manuelle Umschaltung wird nicht unterstützt. Wenn Failover aktiviert ist, wechselt PAS100 bei einer Unterbrechung der Ethernet-Verbindung automatisch zu WLAN.

4. **Kann sich mein Router als Client-Knoten mit PAS100 verbinden?**

    GL.iNet-Reiserouter mit GoodPAS und Firmware v4.11.1 oder neuer können sich als Client-Knoten mit PAS100 verbinden. Heimrouter können nicht als Client-Knoten verwendet werden.

## Konformitätserklärung {#declaration-of-conformity}

Hiermit erklärt GL TECHNOLOGIES (HONG KONG) LIMITED, dass der Funkanlagentyp [Privater Zugangs-Dongle, GL-PAS100] den grundlegenden Anforderungen und den übrigen einschlägigen Bestimmungen der Richtlinie 2014/53/EU entspricht. Der vollständige Text der EU-Konformitätserklärung ist unter der folgenden Internetadresse verfügbar: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.

Maximale Sendeleistung:<br>
CE: ≤20dBm EIRP (2.4GHz); ≤23dBm EIRP (5.15GHz~5.35GHz); ≤30dBm EIRP (5.47GHz~5.725GHz); ≤13.98dBm (5.725GHz~5.85GHz)
