# Parental Control {#parental-control}

Diese Seite gilt für Firmware v4.8 und früher. Falls auf Ihrem Gerät eine andere Firmwareversion installiert ist, wählen Sie unten die passende Anleitung aus.

<div class="gl-link-select" data-label="Firmwareversion" data-placeholder="Firmware v4.8 und früher" markdown="1">

- [Firmware v4.9 und neuer](parental_control_v4.9.md)

</div>

---

Gehen Sie im linken Bereich des Web-Admin-Panels zu **APPLICATIONS** -> **Parental Control**.

Parental Control hilft dabei, Kinder online zu schützen, indem ungeeignete Websites blockiert und die Nutzungsdauer von Geräten begrenzt wird. So lässt sich der Zugriff auf schädliche Inhalte verhindern, die Bildschirmzeit steuern und eine verantwortungsvolle Internetnutzung fördern.

**Hinweis**: Einige Modelle unterstützen Parental Control aufgrund unzureichenden Arbeitsspeichers nicht, zum Beispiel Mango (GL-MT300N-V2) und Shadow (GL-AR300M series).

Sehen Sie sich dieses Video an oder folgen Sie den untenstehenden Schritten, um Parental Control auf GL.iNet-Routern einzurichten.

<iframe width="560" height="315" src="https://www.youtube.com/embed/pOyDwQRc3io" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Lokale Version {#local-version}

Die lokale Version wird von GL.iNet bereitgestellt. Sie befindet sich derzeit in der Beta-Phase und verursacht keine zusätzlichen Kosten. Wenn Sie in dieser Version Anfragen nach Anwendungen filtern möchten, müssen Sie die Domain manuell eingeben.

### Unterstützte Modelle {#supported-models}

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
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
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
    - GL-X300B (Collie)

### Einrichtungsschritte {#setup-steps}

Melden Sie sich am webbasierten Admin Panel des Routers an und gehen Sie zu **APPLICATIONS** -> **Parental Control**.

Stellen Sie sicher, dass die Routerzeit korrekt ist. Falls nicht, gehen Sie zunächst zu **SYSTEM** -> **Time Zone**, um sie zu synchronisieren.

![router time](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/parental_control_time.png){class="glboxshadow"}

Aktivieren Sie Parental Control und klicken Sie auf **Apply**.

![parental control, enable](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/parental_control_enable.png){class="glboxshadow"}

- **Block WAN for Unmanaged Devices**: Blockiert den Internetzugang für alle Geräte, die nicht in der Parental-Control-Liste enthalten sind.

Folgen Sie anschließend dem Einrichtungsassistenten, um Parental Control einzurichten.

---

Hier ist ein Anwendungsfall als Referenz. Sie können die Einstellungen an Ihre Anforderungen anpassen.

**Szenario**: Geräte in diesem Profil dürfen werktags nur von 8:00 bis 11:00 Uhr für Lernzwecke und am Wochenende von 18:00 bis 20:00 Uhr für Spiele auf das Internet zugreifen. Zu allen anderen Zeiten ist der Internetzugang standardmäßig blockiert.

Gehen Sie wie folgt vor, um Parental Control einzurichten.

1. Erstellen Sie ein Profil und passen Sie den Namen an.

    ![create a profile](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_1_create_profile.png){class="glboxshadow"}

2. Wählen Sie die Geräte aus, die Sie verwalten möchten. Sie sollten diese zuerst mit dem Router verbinden. Wenn sie noch nicht mit dem Router verbunden wurden, fügen Sie sie manuell über ihre MAC-Adressen hinzu.

    ![select devices](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_2_select_device.png){class="glboxshadow"}

3. Legen Sie die Zugriffsbegrenzung fest.

    Es gibt zwei Standard-Regelsätze: **Block Internet Access** und **No Limit**.

    ![default rulesets](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_3_default_rulesets.png){class="glboxshadow"}

    Klicken Sie auf **Add a New Ruleset**, um zwei weitere Regelsätze für die spätere Verwendung zu erstellen: **Learning** und **Play**.

    ![add new ruleset](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_4_add_ruleset.png){class="glboxshadow"}

    Legen Sie den Namen des Regelsatzes fest (z. B. Learning), wählen Sie eine Farbe und geben Sie die Websites ein, die Sie blockieren möchten. Klicken Sie dann auf **Apply**.

    ![create a ruleset 1](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_5_add_ruleset_learning.png){class="glboxshadow"}

    **Hinweis**: Die in die Blockliste eingetragenen Domainnamen sollten ihre Subdomains mit einschließen. Wenn Sie zum Beispiel `example.com` eintragen, werden auch Subdomains wie `subdomain.example.com` erfasst.

    Erstellen Sie auf dieselbe Weise einen weiteren Regelsatz. Legen Sie den Namen des Regelsatzes fest (z. B. Play), wählen Sie eine Farbe und geben Sie die Websites ein, die Sie blockieren möchten. Klicken Sie dann auf **Apply**.

    ![create a ruleset 2](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_6_add_ruleset_play.png){class="glboxshadow"}

    Nach dem Anwenden gibt es insgesamt vier Regelsätze. Wählen Sie **Block Internet Access** als **Default Ruleset** aus und klicken Sie dann auf **Finish**.

    ![four rulesets](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_7_four_rulesets.png){class="glboxshadow"}

4. Legen Sie als Nächstes den Zeitplan für Ihr Profil fest. Klicken Sie auf **Go to Set**.

    ![set schedule](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_8_set_schedule.png){class="glboxshadow"}

    Fügen Sie den Regelsatz **Learning** dem Zeitplan hinzu. Setzen Sie **Execution Time** werktags auf 8:00 bis 11:00 Uhr und klicken Sie dann auf **Apply**.

    ![add schedule learning](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_9_schedule_learning.png){class="glboxshadow"}

5. Sie werden dann zur Bearbeitungsseite des neu erstellten Profils weitergeleitet.

    ![profile created](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_10_profile_created.png){class="glboxshadow"}

    Gehen Sie nach unten. Dort sehen Sie, dass bereits ein Zeitplan erstellt wurde. Klicken Sie oben rechts auf das Zahnradsymbol und wählen Sie **Add Schedule**.

    ![profile add schedule](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_11_add_schedule.png){class="glboxshadow"}

6. Fügen Sie dem Zeitplan einen weiteren Regelsatz **Play** hinzu. Setzen Sie **Execution Time** am Wochenende auf 18:00 bis 20:00 Uhr und klicken Sie dann auf **Apply**.

    ![add schedule play](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_12_schedule_play.png){class="glboxshadow"}

    Der Regelsatz **Play** wird dann dem Zeitplan hinzugefügt.

    ![schedules](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_13_schedules.png){class="glboxshadow"}

    **Hinweis**: Die rote gestrichelte Linie zeigt die aktuelle Uhrzeit an.

    Sie können die Ausführungszeit auch ändern, indem Sie im Zeitplan auf einen bestimmten Regelsatz klicken.

    ![edit schedule](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_14_schedule_edit.jpg){class="glboxshadow"}

7. Klicken Sie oben auf **Parental Control**, um zur Seite Parental Control zurückzukehren.

    ![parental control page](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_15_parental_control.png){class="glboxshadow"}

    Dort sehen Sie die endgültige Konfiguration. Parental Control ist nun gemäß dem Zeitplan wirksam. Sie können bestehende Profile und Regelsätze ändern oder bei Bedarf neue hinzufügen.

    ![final configuration](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/guide/guide_16_final_config.png){class="glboxshadow"}

### Fehlerbehebung {#troubleshooting}

Wenn Ihre konfigurierten Einstellungen nicht wirksam werden, prüfen Sie bitte die folgenden möglichen Ursachen.

1. DNS-Cache-Problem.
  
    Browser und Betriebssysteme verwenden DNS-Caches, daher kann es etwas dauern, bis Konfigurationsänderungen wirksam werden. Leeren Sie den DNS-Cache, damit Änderungen sofort greifen. Die Schritte für die einzelnen Geräte finden Sie unter [DNS-Cache leeren](https://dnsfresh.com/flush-dns#devices){target="_blank"}.

2. Der Profil-Zeitplan hat noch nicht begonnen.

3. Der eingegebene Domainname ist möglicherweise falsch.

    Die öffentliche Domain einer Website lässt sich leicht finden, die von Apps verwendeten API-Domains sind jedoch oft nicht öffentlich dokumentiert. Verwenden Sie ein Paketmitschnitt-Tool wie Wireshark oder recherchieren Sie gezielt nach den relevanten Domain-Informationen.

    Um zum Beispiel `www.google.com` zu blockieren, ist `google.com` in der Regel wirksamer als `www.google.com`.

4. Das Zielgerät verwendet für jede Netzwerkverbindung eine zufällige MAC-Adresse, wodurch Zugriffsregeln nicht wirksam werden. Deaktivieren Sie die zufällige MAC-Adresse auf dem Zielgerät und fügen Sie das Gerät anschließend erneut Ihrem Profil hinzu.

## Bark-Version {#bark-version}

Diese Anleitung gilt für Firmware v4.8 und früher. Informationen zu neueren Firmwareversionen finden Sie unter [Bark](bark.md).

Der Dienst [Bark](https://www.bark.us/){target="_blank"} kann helfen, die digitale Welt Ihres Kindes zu schützen und umfassenden Online-Schutz zu bieten. In der Regel ist dafür ein kostenpflichtiges Abonnement erforderlich. Im Rahmen unserer Partnerschaft mit Bark bietet GL.iNet jedoch den Bark-Home-Plan **auf ausgewählten Routermodellen** kostenlos an und ermöglicht so erweiterte Überwachung und Warnmeldungen ohne zusätzliche Kosten.

**Hinweis**:

1. Der Bark-Dienst ist **nur in den Vereinigten Staaten, Australien und Südafrika** verfügbar. Details finden Sie [hier](https://support.bark.us/hc/en-us/articles/360049965072-International-availability){target="_blank"}.

2. Die beiden Parental-Control-Versionen können nicht gleichzeitig aktiviert werden. Wenn Sie eine aktivieren, wird die andere automatisch deaktiviert.

### Unterstützte Modelle {#supported-models_1}

??? "Unterstützte Modelle"
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)

??? "Nicht unterstützte Modelle"
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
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
    - GL-X300B (Collie)

### Einrichtungsschritte {#setup-steps_1}

Melden Sie sich am webbasierten Admin Panel des Routers an und navigieren Sie zu **APPLICATIONS** -> **Parental Control**. Wählen Sie die Bark-Version aus.

![switch_versions](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/switch_versions.png){class="glboxshadow"}

Aktivieren Sie den Schalter für Bark und klicken Sie dann auf **Apply**.

![bark_enable](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/bark_enable.png){class="glboxshadow"}

Koppeln Sie anschließend Ihr Gerät mit Ihrem Bark-Konto. Klicken Sie auf **Device Pairing Link** oder [hier](https://www.bark.us/app/signup/?ref=glinet&home=glinet), um diesen Router mit Ihrem Bark-Konto zu koppeln.

![bark_pairing_link](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/bark_pairing.png){class="glboxshadow"}

Sie werden zur Bark-Website weitergeleitet. Folgen Sie den Anweisungen auf dem Bildschirm, um sich anzumelden, Ihr Gerät zu koppeln, ein Profil zu erstellen und die Ersteinrichtung abzuschließen.

![bark_welcome_page](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/bark_welcome.png){class="glboxshadow"}
<small>(Bark-Anmeldung)</small>

![bark_set_up](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/bark_setup.png){class="glboxshadow"}
<small>(Gerät gekoppelt)</small>

![bark_set_up](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/bark_create_profile.png){class="glboxshadow"}
<small>(Ein Profil erstellen)</small>

![bark_set_up](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/bark_get_started.png){class="glboxshadow"}
<small>(Ersteinrichtung)</small>

Sobald Ihr Gerät mit den Bark Cloud Services verbunden und mit Ihrem Konto gekoppelt ist, wird das webbasierte Admin Panel des Routers wie folgt angezeigt.

![bark_paired](https://static.gl-inet.com/docs/router/de/4/interface_guide/parental_control/bark_paired.png){class="glboxshadow"}

Klicken Sie auf **Go to Bark** oder [hier](https://www.bark.us/app/children/?ref=glinet&home=glinet){target="_blank"}, um sich beim Bark-Dashboard anzumelden und Ihre Regeln für die Kindersicherung einzurichten.

Da GL.iNet nicht der Anbieter dieses Dienstes ist, wenden Sie sich bei Problemen mit Bark bitte direkt an den [technischen Support von Bark](https://www.bark.us/contact-us/?ref=glinet&home=glinet){target="_blank"}.

---

Haben Sie noch Fragen? Besuchen Sie unser [Community Forum](https://forum.gl-inet.com){target="_blank"} oder [kontaktieren Sie uns](https://www.gl-inet.com/contacts/){target="_blank"}.
