# Tailscale {#tailscale}

Mit dem VPN-Dienst Tailscale können Sie weltweit sicher und einfach auf Ihre Geräte und Anwendungen zugreifen. Weitere Informationen zu Tailscale finden Sie auf der [offiziellen Tailscale-Website](https://tailscale.com/){target="_blank"}.

Die Tailscale-Funktion auf GL.iNet-Routern, verfügbar seit Firmware V4.2, ermöglicht es dem Router, einem virtuellen Tailscale-Netzwerk beizutreten. Sobald die Verbindung hergestellt ist, können Sie per Fernzugriff auf den Router zugreifen, einschließlich seiner WAN- und LAN-Ressourcen.

**Hinweis**:

1. Da Tailscale auf WireGuard basiert, wird nicht empfohlen, Tailscale gleichzeitig mit einer der folgenden Funktionen oder Dienste zu verwenden, da dies zu Routing-Konflikten führen kann: OpenVPN Client, WireGuard Client, GoodCloud Site-to-Site, ZeroTier, AstroWarp, GoodPAS.

2. Diese Funktion befindet sich derzeit in der Beta-Phase und kann einige Fehler enthalten.

3. Einige Modelle unterstützen Tailscale trotz Firmware v4.2 oder höher aufgrund unzureichenden Arbeitsspeichers nicht.

## Unterstützte Modelle {#supported-models}

??? "Unterstützte Modelle"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Nicht unterstützte Modelle"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Tailscale-Netzwerk einrichten {#set-up-tailscale-network}

Im folgenden Beispiel wird der GL-MT3000 verwendet.

1. Binden Sie Ihre Geräte ein.

    Registrieren Sie zunächst ein Tailscale-Konto und binden Sie dann ein oder zwei Geräte (z. B. Smartphone oder Laptop) zu Testzwecken an Ihr Tailscale-Konto.

    Nach dem Einbinden können Sie Ihre Geräte und deren Status in der Tailscale Admin Console sehen.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Aktivieren Sie Tailscale auf dem GL.iNet-Router.

    Melden Sie sich in der Web-Adminoberfläche Ihres Routers an und navigieren Sie zu **APPLICATIONS** -> **Tailscale**.

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Aktivieren Sie Tailscale per Schalter und klicken Sie dann auf **Apply**.

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. Nach kurzer Zeit zeigt die Oberfläche einen **Device Bind Link** an. Klicken Sie auf den Device Bind Link.

    ![glinet bind link](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    In dem Pop-up-Fenster wird ein Tailscale-Link angezeigt. Klicken Sie auf den Link, um zur Tailscale-Website weitergeleitet zu werden und sich anzumelden.

    ![glinet bind link](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    Nach der Anmeldung werden Sie aufgefordert, das Gerät zu bestätigen, mit dem Sie sich verbinden möchten. Klicken Sie auf **Connect**.

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    Wenn die Verbindung erfolgreich ist, werden Sie automatisch zur Tailscale Admin Console weitergeleitet. Dort sehen Sie, dass die IP-Adresse des GL-MT3000 `100.91.130.16` ist. Diese IP können Sie nun verwenden, um auf den Router zuzugreifen.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Konnektivität testen.

    Auf Geräten, die mit demselben Tailscale-Netzwerk verbunden sind, können Sie die Konnektivität auf die folgenden drei Arten testen.

    * Den `ping`-Befehl verwenden

        ![ping](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * Per SSH auf den Router zugreifen

        ![ssh](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Auf das Web-Admin-Panel zugreifen

        ![web admin panel](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Advertise WAN Subnets {#advertise-wan-subnets}

**Hinweis**: In Firmware v4.8 und früher heißt diese Funktion **Allow Remote Access WAN**.

Wenn diese Option aktiviert ist, kann über das virtuelle Tailscale-Netzwerk auf Ressourcen auf der WAN-Seite des Geräts zugegriffen werden. Routen werden erst wirksam, nachdem sie in der Tailscale Admin Console genehmigt wurden.

Wie in der folgenden Topologie gezeigt, können Sie bei aktivierter Funktion von Hollys Laptop `gl-inet-07` aus über die IP-Adresse (`192.168.8.1`) auf den `GL-BE9300` zugreifen. Der `GL-BE9300` ist das vorgelagerte Gerät des `GL-MT3000`, und letzterer ist mit demselben Tailscale-Netzwerk wie `gl-inet-07` verbunden.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Führen Sie die folgenden Schritte aus, um Advertise WAN Subnets einzurichten.

1. Melden Sie sich in der Web-Adminoberfläche Ihres Routers an und navigieren Sie zu **APPLICATIONS** -> **Tailscale**.

    Aktivieren Sie **Advertise WAN Subnets** und klicken Sie auf **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Gehen Sie zur Tailscale Admin Console. Dort wird ein Hinweis angezeigt, dass der GL-MT3000 Subnetze hat.

    Klicken Sie rechts neben dem GL-MT3000 auf das Dreipunkt-Symbol und wählen Sie **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    Wählen Sie im Pop-up-Fenster das WAN-Subnetz des Routers aus (in diesem Beispiel `192.168.8.0/24`) und klicken Sie auf **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    Anschließend wird die Kennzeichnung **Subnets** unter **GL-MT3000** blau.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Jetzt können Sie von anderen Geräten aus über die IP-Adresse (`192.168.8.1`) auf den GL-BE9300 zugreifen. Sie können auf alle Geräte innerhalb des Subnetzes `192.168.8.0/24` zugreifen.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Advertise LAN Subnets {#advertise-lan-subnets}

**Hinweis**: In Firmware v4.8 und früher heißt diese Funktion **Allow Remote Access LAN**.

Wenn diese Option aktiviert ist, kann über das virtuelle Tailscale-Netzwerk auf Ressourcen auf der LAN-Seite des Geräts zugegriffen werden. Routen werden erst wirksam, nachdem sie in der Tailscale Admin Console genehmigt wurden.

Wie in der folgenden Topologie gezeigt, können Sie bei aktivierter Option von Hollys Laptop `gl-inet-07` aus über die IP-Adresse (`192.168.8.165`) auf den `GL-MT3000` zugreifen. Dies ist möglich, weil `GL-BE9300` und `gl-inet-07` mit demselben Tailscale-Netzwerk verbunden sind.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Führen Sie die folgenden Schritte aus, um Advertise LAN Subnets einzurichten.

1. Melden Sie sich in der Web-Adminoberfläche Ihres Routers an und navigieren Sie zu **APPLICATIONS** -> **Tailscale**.

    Aktivieren Sie **Advertise LAN Subnets** und klicken Sie auf **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Gehen Sie zur Tailscale Admin Console. Dort wird ein Hinweis angezeigt, dass der GL-BE9300 Subnetze hat.

    Klicken Sie rechts neben dem GL-BE9300 auf das Dreipunkt-Symbol und wählen Sie **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    Wählen Sie im Pop-up-Fenster das LAN-Subnetz des Routers aus (in diesem Beispiel `192.168.8.0/24`) und klicken Sie auf **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    Anschließend wird die Kennzeichnung **Subnets** unter **GL-BE9300** blau.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. Nachdem die Subnetzroute genehmigt wurde, können Sie von einem anderen Gerät im selben Tailscale-Netzwerk auf Geräte im Subnetz `192.168.8.0/24` zugreifen, sofern das Zielgerät den angeforderten Dienst zulässt.

    Beispielsweise können Sie sich wie unten gezeigt per SSH unter `192.168.8.165` mit dem GL-MT3000 verbinden.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Benutzerdefinierte Exit Nodes {#custom-exit-nodes}

Standardmäßig arbeitet Tailscale als Overlay-Netzwerk: Es leitet nur Datenverkehr zwischen Geräten weiter, auf denen Tailscale ausgeführt wird, und verarbeitet keinen öffentlichen Internetverkehr, etwa beim Aufrufen von Websites wie Google.

Es gibt jedoch Situationen, in denen Tailscale auch Ihren öffentlichen Internetverkehr leiten soll. Wenn Sie beispielsweise unterwegs oder im Ausland sind und auf Online-Dienste wie Banking zugreifen möchten, die nur in Ihrem Heimatland verfügbar sind, können Sie Ihren Laptop zu Hause (`gl-inet-07`) mit öffentlicher IP als Exit Node einrichten und andere Geräte im selben Tailnet – wie den unten gezeigten `GL-BE9300` und `GL-MT3000` – so konfigurieren, dass ihr Datenverkehr über dieses Gerät geleitet wird. Dadurch wird Ihr gesamter öffentlicher Internetverkehr über die Exit Node weitergeleitet.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

Wenn der gesamte Datenverkehr über eine Exit Node geleitet wird, verwenden Sie effektiv die Standardrouten (0.0.0.0/0, ::/0), was ähnlich wie eine gewöhnliche VPN-Verbindung funktioniert.

Kurz gesagt: Eine Exit Node leitet ausgehenden Internetverkehr von Ihren Tailnet-Geräten weiter und fungiert damit praktisch als VPN-Server. Wenn Sie mit einer Exit Node verbunden sind, scheint Ihr gesamter nicht über Tailscale laufender Internetverkehr von deren Standort aus zu stammen. Das hilft beim Zugriff auf geografisch eingeschränkte Inhalte und verbessert Ihre Privatsphäre. Das Gerät, das diese Weiterleitung übernimmt, wird als „Exit Node“ bezeichnet.

**Hinweis**: Wenn der DNS-Server des Routers eine private IP-Adresse verwendet, die nur im lokalen Netzwerk erreichbar ist, können Sie beim Verwenden einer Exit Node den Internetzugang verlieren. Melden Sie sich in diesem Fall am Router an, gehen Sie zu **NETWORK** -> **DNS** und setzen Sie manuell einen öffentlichen DNS-Server wie 8.8.8.8.

---

Im folgenden Beispiel befinden sich ein GL.iNet-Router **GL-MT3000** und ein Laptop zu Hause namens **gl-inet-07** im selben Tailnet.

Im Folgenden wird beschrieben, wie Sie gl-inet-07 als Exit Node einrichten. Eine alternative Methode zum Einrichten einer benutzerdefinierten Exit Node finden Sie unter [IP-Maskierung](#ip-masquerading).

1. Aktivieren und genehmigen Sie die LAN-Subnetzrouten des Routers.

    Gehen Sie im Web-Admin-Panel des GL-MT3000 zu **APPLICATIONS** -> **Tailscale**, aktivieren Sie **Advertise LAN Subnets** und klicken Sie auf **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Öffnen Sie die Tailscale Admin Console, klicken Sie neben GL-MT3000 auf das Dreipunkt-Symbol und wählen Sie **Edit route settings**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    Genehmigen Sie im Pop-up-Fenster die LAN-Subnetzrouten des Routers und klicken Sie auf **Save**.

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. Wählen Sie auf dem Gerät, das Sie als Exit Node verwenden möchten – in diesem Beispiel gl-inet-07 – **Run exit node** aus. Nachfolgend sehen Sie ein Beispiel unter Windows.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    Klicken Sie dann auf **Yes**.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. Klicken Sie in der Tailscale Admin Console rechts neben gl-inet-07 auf das Dreipunkt-Symbol und wählen Sie **Edit exit node**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    Wählen Sie im Pop-up-Fenster **Allow exit node routing for gl-inet-07** und klicken Sie auf **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Melden Sie sich im Web-Admin-Panel des GL-MT3000 an, gehen Sie zu **APPLICATIONS** -> **Tailscale** und aktivieren Sie **Custom Exit Node**.

    Klicken Sie auf die Schaltfläche zum Aktualisieren, wählen Sie im Dropdown-Menü die IP-Adresse von gl-inet-07 aus und klicken Sie dann auf **Apply**.

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    Geräte, die mit dem Router verbunden sind, leiten ihren Datenverkehr dann über die Exit Node ins Internet, und Ihr gesamter Internetverkehr scheint vom Standort der Exit Node aus zu stammen.

5. **Fehlerbehebung**: Wenn Geräte, die mit dem GL.iNet-Router verbunden sind, nach dem Aktivieren von Custom Exit Node nicht auf das Internet zugreifen können, prüfen Sie in der Tailscale Admin Console, ob die LAN-Subnetzrouten des Routers aktiviert sind.

    Im Web-Admin-Panel des Routers kann ein entsprechender Hinweis wie unten dargestellt erscheinen.

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    Aktivieren Sie zur Behebung die Subnetzrouten des Routers in der Tailscale Admin Console wie in **Schritt 1** oben beschrieben.

## Run Exit Node {#run-exit-node}

> Diese Funktion wurde mit Firmware v4.9 eingeführt.

Wenn der Router als Exit Node ausgeführt wird, können andere Geräte in Ihrem Tailnet ihren gesamten ausgehenden Internetverkehr über die öffentliche IP dieses Routers leiten.

In der folgenden Topologie befindet sich ein Laptop in Boston, während der GL-MT3000-Router in Hongkong eingesetzt wird. Beide Geräte wurden demselben Tailscale-Tailnet hinzugefügt. Wenn Sie den GL-MT3000 als Exit Node festlegen, greift der gesamte ausgehende Datenverkehr des Laptops über diesen Router in Hongkong auf das Internet zu, und die externe öffentliche IP-Adresse des Laptops wird als Hongkong-IP statt als Boston-IP erkannt.

![topology run exit node](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Tipp**: Wir empfehlen, den Ablauf des Schlüssels für den Exit Node zu deaktivieren, um Verbindungsunterbrechungen nach Ablauf des Authentifizierungsschlüssels zu vermeiden.*

Führen Sie die folgenden Schritte aus, um den GL-MT3000 als Exit Node festzulegen.

1. Fügen Sie GL-MT3000 und den Reise-Laptop demselben Tailscale-Tailnet hinzu.

    ![tailnet](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. Aktivieren Sie im Web Admin Panel des GL-MT3000 **Run Exit Node** und klicken Sie auf **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. In der Tailscale Admin Console erscheint unter dem GL-MT3000 das Tag "Exit Node".

    ![run exit node2](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Klicken Sie rechts neben GL-MT3000 auf das Dreipunkt-Symbol und wählen Sie **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. Wählen Sie im Pop-up-Fenster **Allow exit node routing for gl-mt3000** und klicken Sie auf **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    Sobald die Änderungen übernommen wurden, wird die Kennzeichnung Exit Node unter dem GL-MT3000 blau.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Deaktivieren Sie den Ablauf des Schlüssels.

    Aus Sicherheitsgründen müssen sich Benutzer regelmäßig auf ihren Geräten erneut authentifizieren. Um Verbindungsunterbrechungen zu vermeiden, wenn der Authentifizierungsschlüssel des Exit Node abläuft, empfehlen wir, den Ablauf des Schlüssels für den Exit Node zu deaktivieren. Weitere Details zum Schlüsselablauf finden Sie [hier](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"}.

    Klicken Sie rechts neben GL-MT3000 auf das Dreipunkt-Symbol und wählen Sie **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    Danach erscheint unter dem GL-MT3000 das Tag "Expiry disabled".

    ![disable key expiry2](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Wählen Sie GL-MT3000 als Exit Node für Ihren Reise-Laptop aus.

    Führen Sie Tailscale auf dem Reise-Laptop aus. Das Tailscale-Symbol erscheint unten rechts im Infobereich.

    Klicken Sie mit der rechten Maustaste auf das Symbol, klicken Sie auf **Exit nodes** und wählen Sie **gl-mt3000**.

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    Jetzt greift der gesamte ausgehende Datenverkehr dieses Reise-Laptops über GL-MT3000 auf das Internet zu.

8. Testen Sie die Verbindung.

    1. Öffnen Sie auf dem Reise-Laptop einen Webbrowser und besuchen Sie [ipcheck.ing](https://ipcheck.ing/){target="_blank"} oder eine andere IP-Prüfseite. Die Seite zeigt die öffentliche IP-Adresse Ihres Tailscale Exit Node an und bestätigt damit, dass der Laptop über den Exit Node auf das Internet zugreift, in diesem Beispiel über den GL-MT3000 in Hongkong.

        ![ip hk](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Drücken Sie `Win+R`, geben Sie `cmd` ein, um die Eingabeaufforderung zu öffnen, und führen Sie dann `tracert google.com` aus, um die Route des ausgehenden Datenverkehrs zu verfolgen. Die Befehlsausgabe listet alle Routing-Hops für Ihren Internetverkehr auf. Bei korrekter Konfiguration sollte der erste Hop wie unten gezeigt `100.79.239.16` (die Tailscale-IP-Adresse des MT3000) anzeigen. Dies zeigt an, dass Ihr ausgehender Internetverkehr über diesen Router geleitet wird.

        ![tracert](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Trennen Sie den Exit Node für einen Vergleichstest.

        Klicken Sie mit der rechten Maustaste auf das Tailscale-Symbol unten rechts im Infobereich, klicken Sie auf **Exit nodes** und wählen Sie **None**, um den Exit Node nicht mehr zu verwenden.

        ![comparative test](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Öffnen Sie einen neuen Browser-Tab und besuchen Sie [ipcheck.ing](https://ipcheck.ing/){target="_blank"} oder einen anderen IP-Prüfdienst. Nun wird die ursprüngliche öffentliche IP-Adresse des Laptops angezeigt. Damit wird bestätigt, dass das Gerät stattdessen seine lokale Internetverbindung verwendet, in diesem Beispiel Boston.

        ![ip boston](https://static.gl-inet.com/docs/router/de/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

Weitere Informationen finden Sie unter [Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}.

## IP-Maskierung {#ip-masquerading}

**Hinweis**: Diese Funktion wurde mit Firmware v4.9 eingeführt.

IP-Maskierung ist ein Mechanismus zur Maskierung von Netzwerkadressen. Wenn Sie diese Option auf dem Router aktivieren, werden die Quell-IP-Adressen der Pakete von LAN-Clients automatisch in die IP-Adresse der Tailscale-Schnittstelle des Routers umgeschrieben. Andere Knoten im Tailscale-Netzwerk erkennen damit den gesamten vom Subnetzrouter weitergeleiteten Datenverkehr als vom Router selbst stammend und nicht vom ursprünglichen LAN-Client.

IP-Maskierung wird in den folgenden Szenarien empfohlen:

- Beim Einrichten einer benutzerdefinierten Exit Node, wenn Sie keine Subnetzrouten in der Tailscale Admin Console konfigurieren möchten und der Router den gesamten Client-Datenverkehr auf einfachere Weise weiterleiten soll.

- Wenn auf Ihren LAN-Geräten Tailscale nicht installiert werden kann, sie aber über den Router auf Tailscale-Netzwerke zugreifen müssen.

Im folgenden Beispiel befinden sich die GL.iNet-Router GL‑BE9300 und GL-MT3000 im selben Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Führen Sie die folgenden Schritte aus, um auf dem GL‑BE9300 eine **benutzerdefinierte Exit Node** einzurichten.

1. Melden Sie sich im Web-Admin-Panel des GL-BE9300 an, gehen Sie zu **APPLICATIONS** -> **Tailscale**, aktivieren Sie **IP Masquerading** und klicken Sie dann auf **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    Wenn IP-Maskierung aktiviert ist, müssen in der Tailscale Admin Console keine Subnetzrouten konfiguriert werden. Mit dem Router verbundene LAN-Clients können über die virtuelle Tailscale-IP des Routers direkt auf das Tailscale-Netzwerk zugreifen.

    In diesem Beispiel verfügen der GL-BE9300 (100.90.133.4) und der GL-MT3000 (100.79.239.16) über virtuelle Tailscale-IP-Adressen. Wenn ein PC mit dem GL‑BE9300 verbunden ist, kann er direkt auf das Web-Admin-Panel des GL‑MT3000 zugreifen, wobei die IP der Tailscale-Schnittstelle des GL‑BE9300 als Quelladresse verwendet wird.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Wählen Sie das Gerät aus, das Sie als Exit Node verwenden möchten, in diesem Beispiel den GL-MT3000, und aktivieren Sie **Run exit node**.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    Klicken Sie dann auf **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. Richten Sie den GL-MT3000 in der Tailscale Admin Console als Exit Node ein.

    Klicken Sie rechts neben GL-MT3000 auf das Dreipunkt-Symbol und wählen Sie **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    Wählen Sie im Pop-up-Fenster **Allow exit node routing for gl-mt3000** und klicken Sie auf **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    Sobald die Änderungen übernommen wurden, wird die Kennzeichnung Exit Node unter dem GL-MT3000 blau.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. Um Verbindungsunterbrechungen nach Ablauf des Authentifizierungsschlüssels der Exit Node zu vermeiden, können Sie **Disable Key Expiry** aktivieren.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    Danach erscheint unter dem GL-MT3000 die Kennzeichnung "Expiry disabled".

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Kehren Sie zum Web-Admin-Panel des GL-BE9300 zurück, gehen Sie zu **APPLICATIONS** -> **Tailscale** und aktivieren Sie **Custom Exit Nodes**. Klicken Sie auf die Schaltfläche zum Aktualisieren, wählen Sie im Dropdown-Menü die IP-Adresse des GL-MT3000 aus und klicken Sie dann auf **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

Nach der Konfiguration leiten mit dem GL-BE9300 verbundene Geräte ihren Datenverkehr über die Exit Node GL-MT3000 ins Internet. Ihr gesamter Internetverkehr scheint dann vom Standort der Exit Node aus zu stammen.

---

Sie haben noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
