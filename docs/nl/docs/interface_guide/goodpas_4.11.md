# GoodPAS {#goodpas}

**Opmerking**: deze pagina geldt voor firmware **v4.11.1** en later. Als je apparaat een andere firmwareversie gebruikt, kies je hieronder de bijbehorende handleiding.

<div class="gl-link-select" data-label="Firmwareversie" data-placeholder="Firmware v4.11.1 en later" markdown="1">

- [Firmware v4.11.0 en eerder](goodpas.md)

</div>

---

Ga in het menu links in het webbeheerpaneel naar **CLOUD SERVICES** -> **GoodPAS**.

GoodPAS is een oplossing van GL.iNet voor beveiligde externe toegang die hardware en software combineert. Op GL.iNet-routers gebruikt GoodPAS het AmneziaWG-protocol met ingebouwde verkeersverhulling voor stabiele en beveiligde externe toegang, waar je ook bent.

GoodPAS brengt beveiligde verbindingen tot stand tussen een hoofdknooppunt (Main Node) en een of meer clientknooppunten (Client Nodes). Het hoofdknooppunt biedt toegang tot zijn lokale netwerk en dient als uitgangsknooppunt voor het internetverkeer van de clientknooppunten. Het internetverkeer van de clients verlaat het netwerk via het openbare IP-adres van het hoofdknooppunt.

Thuisrouters en GoodPAS-dongles kunnen alleen als hoofdknooppunt werken. Reisrouters en apparaten met de GoodPAS-app kunnen alleen als clientknooppunt werken.

Koppel een clientknooppunt aan het hoofdknooppunt met een tijdelijke toegangscode van het hoofdknooppunt. Je hoeft hiervoor geen account aan te maken of je aan te melden. Zo heb je onderweg of tijdens het werken op afstand toegang tot je thuisnetwerk.

**Opmerking**:

1. Als je een apparaat met de GoodPAS-app als clientknooppunt wilt verbinden met een router die als hoofdknooppunt dient, moet die router firmware v4.11.1 of later gebruiken.

2. Gebruik GoodPAS bij voorkeur niet tegelijk met de volgende functies, omdat dit routeringsconflicten kan veroorzaken: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale, Tor.

3. Als GoodPAS is ingeschakeld, kun je de netwerkmodus niet gebruiken.

4. Als GoodPAS is ingeschakeld, heeft het de hoogste routeringsprioriteit en kan het niet in cascade met de VPN-client worden gebruikt.

    Als router A en router B bijvoorbeeld een GoodPAS-netwerk vormen met router B als uitgangsknooppunt, gaat het doorgestuurde GoodPAS-verkeer via het openbare WAN-IP-adres van router B naar internet. Dit geldt ook als de VPN-client op router B is ingeschakeld. Het verkeer gaat niet door de VPN-clienttunnel van router B.

## Snelle installatie {#quick-setup}

In dit voorbeeld stellen we een GoodPAS-netwerk in met **Flint 2 (GL-MT6000)** en **Beryl AX (GL-MT3000)**.

Flint 2 werkt als thuisrouter (hoofdknooppunt). Beryl AX werkt als reisrouter (clientknooppunt) en stuurt verkeer door naar Flint 2 voor internettoegang.

![Netwerktopologie](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Verbind Flint 2 met internet.

    Meld je aan bij het webbeheerpaneel van Flint 2 en ga naar **INTERNET**. Verbind de router met internet via een van de ondersteunde verbindingsmethoden: ethernet, repeater, tethering of een mobiel netwerk.

    In het voorbeeld hieronder is Flint 2 via een ethernetkabel aangesloten op het modem van internetprovider Hong Kong Broadband Network Ltd.

    ![Internetverbinding van de thuisrouter](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Genereer een toegangscode.

    Ga in het webbeheerpaneel van Flint 2 naar **CLOUD SERVICES** -> **GoodPAS**. Klik op **Get Started**.

    ![Hoofdknooppunt instellen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    Klik onder **Client Invitations** op **Generate Access Code**.

    ![Toegangscode genereren](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    Met de gegenereerde toegangscode kun je een GL.iNet-reisrouter of een apparaat met de GoodPAS-app verbinden met dit hoofdknooppunt.

    Gebruik je de GoodPAS-app op een mobiel apparaat, dan kun je ook de QR-code scannen om verbinding te maken.

    **Opmerking**: de toegangscode is **30** minuten geldig. Als de code is verlopen, genereer je een nieuwe. Er kunnen maximaal 5 toegangscodes tegelijk openstaan. Verwijder een ongebruikte code voordat je een nieuwe genereert als de limiet is bereikt.

    ![Gegenereerde toegangscode](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Verbind Beryl AX met internet.

    Meld je aan bij het webbeheerpaneel van Beryl AX en ga naar **INTERNET**. Verbind de router met internet via een van de ondersteunde verbindingsmethoden: ethernet, repeater, tethering of een mobiel netwerk.

    In het voorbeeld hieronder is Beryl AX verbonden met de persoonlijke hotspot van een iPhone 17 in Shenzhen die het netwerk van China Unicom in de provincie Guangdong gebruikt.

    ![Internetverbinding van de reisrouter](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Voer de toegangscode in.

    Ga in het webbeheerpaneel van Beryl AX naar **CLOUD SERVICES** -> **GoodPAS**. Klik op **Get Started**.

    ![Clientknooppunt instellen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Voer de in stap 2 gegenereerde toegangscode in.

    ![Toegangscode invoeren](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Wacht tot de verificatie is voltooid.

    ![Verificatie wordt uitgevoerd](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX maakt vervolgens verbinding met Flint 2. Je kunt nu veilig internetten via je thuisnetwerk.

5. Beheer de GoodPAS-verbinding.

    Op de reisrouter kun je de verbindingsstatus bekijken, de verbindingssnelheid meten en Wi-Fi-instellingen synchroniseren.

    ![Verbindingsstatus op de reisrouter](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    Op de thuisrouter kun je ook zien welke apparaten verbonden zijn en hoelang, apparaten loskoppelen en verlopen toegangscodes beheren.

    ![Verbindingsstatus op de thuisrouter](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## Verbinding testen {#test-connectivity}

1. Verbind een laptop of smartphone met het Wi-Fi-netwerk van Beryl AX.

2. Open een browser en ga naar [ipcheck.ing](https://ipcheck.ing/){target="_blank"} of een andere website waarop je je IP-adres kunt opvragen.

    De website toont het openbare IP-adres van Flint 2. Hieraan zie je dat Beryl AX via Flint 2 toegang heeft tot internet.

    ![Openbaar IP-adres van Flint 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Verbreek de GoodPAS-verbinding op Beryl AX en vernieuw de pagina om het IP-adres opnieuw op te vragen.

    De website toont nu het openbare IP-adres van Beryl AX. Hieraan zie je dat Beryl AX via het lokale netwerk toegang heeft tot internet.

    ![Openbaar IP-adres van Beryl AX](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Verbindingssnelheid meten {#link-speed-test}

Gebruik **Link Speed Test** om de snelheid van de GoodPAS-verbinding tussen het hoofdknooppunt en het clientknooppunt te meten.

**Opmerking**: deze test meet de doorvoersnelheid van de GoodPAS-verbinding. De snelheid van je internetverbinding wordt hierbij niet gemeten.

![Verbindingssnelheid meten](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Klik op **Run Speedtest** en wacht op de resultaten, zoals hieronder weergegeven.

![Meetresultaten](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency** geeft de vertraging van de verbinding aan in milliseconden (ms).

- **Link Speed** geeft de verbindingssnelheid aan in megabit per seconde (Mbps).

- **Last Time** toont de datum en tijd van de laatste test.

## Wi-Fi-instellingen synchroniseren {#sync-wireless-settings}

Met **Sync Wireless Settings** kan de reisrouter (het clientknooppunt) Wi-Fi-netwerknamen (SSID’s) en wachtwoorden van de thuisrouter (het hoofdknooppunt) overnemen. Apparaten waarop deze gegevens zijn opgeslagen, kunnen verbinding maken zonder dat je een nieuwe netwerknaam of een nieuw wachtwoord hoeft in te voeren.

**Opmerking**: deze functie is alleen beschikbaar op routers die als clientknooppunt zijn ingesteld.

Klik in dit gedeelte op **Get Now** om de beschikbare Wi-Fi-netwerken van het thuisnetwerk op te halen.

![Wi-Fi-instellingen ophalen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Selecteer een of meer netwerken om te synchroniseren. Selecteer bijvoorbeeld alleen het 5 GHz-netwerk van de thuisrouter om de netwerknaam en het wachtwoord ervan over te nemen op het 5 GHz-netwerk van de reisrouter. Klik op **Sync**.

![Wi-Fi-netwerken voor synchronisatie selecteren](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

Het gesynchroniseerde Wi-Fi-netwerk verschijnt in dit gedeelte, zoals hieronder weergegeven.

![Gesynchroniseerd Wi-Fi-netwerk](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

Je kunt de bijgewerkte Wi-Fi-instellingen ook bekijken op de pagina **WIRELESS** van de reisrouter. Netwerken die je niet selecteert, behouden hun bestaande instellingen.

![Bijgewerkte Wi-Fi-instellingen](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. Bij synchronisatie veranderen alleen de geselecteerde Wi-Fi-netwerken op de reisrouter. De verbinding met apparaten op een gewijzigd netwerk kan wegvallen. Verbind ze indien nodig opnieuw met de gesynchroniseerde gegevens.

    2. Als je de GoodPAS-verbinding verbreekt of GoodPAS op de reisrouter terugzet, worden de eerdere Wi-Fi-instellingen niet automatisch hersteld. Ga naar de pagina **WIRELESS** om ze handmatig te herstellen.

## Toegangsmodus {#access-mode}

Klap op de reisrouter **Access Mode** uit om **Visible on LAN** naar behoefte in of uit te schakelen.

![Zichtbaarheid op het LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Ingeschakeld**: je apparaten kunnen rechtstreeks communiceren met lokale apparaten. Al het internetverkeer gaat nog steeds door de beveiligde tunnel. Het lokale netwerk van het hoofdknooppunt is mogelijk niet bereikbaar.

- **Uitgeschakeld**: andere apparaten op het lokale netwerk van het clientknooppunt kunnen je apparaten niet zien. Lokale diensten zoals CarPlay, schermdeling en verbindingen met smarthomeapparaten werken mogelijk niet. Je hebt toegang tot het lokale netwerk van het hoofdknooppunt en al het internetverkeer gaat door de beveiligde tunnel.

## Veelgestelde vragen {#faq}

1. **Hoe is de dynamische toegangscode opgebouwd en hoelang is deze geldig?**

    De code bestaat uit 8 hoofdletters en is **30** minuten geldig.

2. **Kan ik dezelfde toegangscode voor meerdere apparaten gebruiken?**

    Elke toegangscode is geschikt voor één apparaat. Genereer een nieuwe code om een ander apparaat te verbinden.

3. **Wat gebeurt er met een clientknooppunt als ik het verwijder uit de GoodPAS-clientlijst op het hoofdknooppunt?**

    De GoodPAS-verbinding van het clientknooppunt wordt verbroken. Voor internettoegang gebruikt het clientknooppunt vervolgens zijn lokale netwerk. Genereer op het hoofdknooppunt een nieuwe toegangscode en voer die in op het clientknooppunt om opnieuw verbinding te maken.

4. **Wanneer gaat de reisrouter in de wachtstand?**

    De reisrouter gaat in de wachtstand als het hoofdknooppunt de internettoegang verliest.

5. **Wat doet de resetknop rechtsboven op de GoodPAS-pagina van de reisrouter?**

    De knop wist alle huidige GoodPAS-instellingen op de reisrouter en verbreekt de beveiligde verbinding. De reisrouter keert terug naar de pagina **GoodPAS**. Je kunt deze actie niet ongedaan maken.

    ![Clientknooppunt terugzetten](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Wat gebeurt er met de reisrouter als ik GoodPAS terugzet op de thuisrouter?**

    Verbonden clients worden verwijderd en gebruiken hun lokale netwerk voor internettoegang. De thuisrouter keert terug naar de pagina **GoodPAS**.

    ![Hoofdknooppunt terugzetten](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Waarom kunnen apparaten met de GoodPAS-app geen verbinding maken met mijn thuisrouter?**

    Controleer of de thuisrouter firmware v4.11.1 of later gebruikt en of de toegangscode nog geldig en ongebruikt is. Genereer een nieuwe toegangscode als de huidige code al is gebruikt of is verlopen.

---

Heb je nog vragen? Bezoek ons [communityforum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
