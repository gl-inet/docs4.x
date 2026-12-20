# Een GL.iNet-router verbinden met openbare hotspots met een captive portal {#connect-a-glinet-router-to-public-hotspots-with-a-captive-portal}

## Wat is een captive portal? {#what-is-a-captive-portal}

Een captive portal is een webpagina die gebruikers van een openbare hotspot moeten bekijken en waarmee ze moeten interageren voordat ze internettoegang krijgen.

## Waarom een router gebruiken voor openbare hotspots? {#why-use-a-router-for-public-hotspots}

* Openbare Wi-Fi is niet veilig

    Openbare wifi brengt aanzienlijke risico's met zich mee. Als je de GL.iNet-router met openbare wifi verbindt, kun je je via het beheerpaneel rechtstreeks bij je VPN-account aanmelden. Als je router is ingesteld om al het lokale verkeer via de VPN te leiden, wordt het verkeer van verbonden apparaten via de VPN versleuteld, zodat je niet op elk apparaat een VPN hoeft in te stellen.

* Gebruik als repeater om meerdere apparaten te verbinden

    Sommige openbare wifinetwerken, zoals hotelwifi, beperken de toegang bovendien tot bijvoorbeeld twee apparaten. Dat is onpraktisch wanneer je met een groep reist. Je kunt in plaats daarvan een reisrouter met de hotelwifi verbinden en deze als repeater gebruiken om een Wi-Fi-signaal uit te zenden naar al je apparaten, zoals laptops, smartphones en tablets. De hotelwifi ziet de reisrouter als één apparaat. Je kunt meerdere apparaten met de reisrouter verbinden, tot het maximale aantal ondersteunde clients.

## Router verbinden met openbare hotspots met een captive portal {#how-to-connect-router-to-public-hotspots-with-captive-portal}

Bekijk deze video of volg de onderstaande stappen.

<iframe width="560" height="315" src="https://www.youtube.com/embed/CM4_soLf9fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

1. Verbind een smartphone of computer met de router.

    Schakel de router in. Zoek op je smartphone of computer naar de SSID van de router en voer het wifiwachtwoord in. De standaard-SSID en het wachtwoord staan onder op de router.

2. Meld je aan bij het webbeheerpaneel van je router.

    Open op je smartphone of computer een webbrowser en voer het IP-adres van de router (standaard-IP: `192.168.8.1`) in de adresbalk in. Je krijgt dan toegang tot het webbeheerpaneel van de router.

    Selecteer bij de eerste aanmelding een taal en maak een wachtwoord voor het webbeheerpaneel.

3. Verbind de router met de openbare hotspot. Raadpleeg de handleiding voor [Repeater](../interface_guide/internet_repeater.md).

## Probleemoplossing {#troubleshooting}

Als je de captive portal niet kunt openen, heeft de router mogelijk geen internettoegang. Probeer de volgende oplossingen.

### Methode 1: inlogmodus voor openbare hotspots en camouflage inschakelen {#method-1-enable-public-hotspot-login-mode-camouflage}

**Opmerking**: deze twee functies zijn alleen beschikbaar in firmware v4.6 en hoger.

Wanneer je de router met een openbare hotspot verbindt, kunnen de volgende functies op de pagina **Join Network** de kans op een geslaagde verbinding vergroten.

![Inlogmodus voor openbare hotspots en camouflage](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/hotspot_login_mode_camouflage.png){class="glboxshadow"}

- Auto-Enable Login Mode for Public Hotspots

    Als deze optie is ingeschakeld, activeert de router automatisch Login Mode for Public Hotspots wanneer hij met succes verbinding heeft gemaakt met een hotspot, maar niet met internet. In deze modus worden sommige diensten onderbroken en wordt de DNS-modus overgeschakeld naar automatisch. Hierdoor kan je netwerkactiviteit zichtbaar zijn voor de hotspotprovider, zoals een hotel of winkelcentrum.

- Enable Camouflage

    Wanneer dit is ingeschakeld, doet de router zich voor als het clientapparaat waarmee je het beheerpaneel opent door het MAC-adres van dat apparaat na te bootsen.

---

### Methode 2: routerinstellingen wijzigen {#method-2-change-router-settings}

1. Meld je aan bij het webbeheerpaneel en ga naar NETWORK -> DNS. Controleer of **DNS Rebinding Attack Protection** is uitgeschakeld en **Mode** op **Automatic** staat.

    ![Bescherming tegen DNS-rebindingaanvallen](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/dns_rebinding_attack_protection.png){class="glboxshadow" width="600"}

2. Ga in het webbeheerpaneel naar VPN -> VPN Dashboard. Controleer of alle VPN-verbindingen zijn uitgeschakeld.

    **Voor firmware v4.7 en ouder** ziet de pagina er als volgt uit.

    ![VPN-client uitgeschakeld in v4.7](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/vpn_client_is_disable.png){class="glboxshadow" width="600"}

    **Voor firmware v4.8 en hoger** ziet de pagina er als volgt uit.

    ![VPN-client uitgeschakeld in v4.8](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/vpn_disabled_4.8.png){class="glboxshadow" width="600"}

3. Ga in het webbeheerpaneel naar APPLICATIONS -> AdGuard Home. Controleer of AdGuard Home is uitgeschakeld.

    ![AdGuard Home is gestopt](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/adguardhome_init.png){class="glboxshadow"}

4. Open een webbrowser en open of vernieuw de pagina van de captive portal. Wacht een minuut en controleer of je automatisch naar de verificatiepagina wordt geleid.

    Als de browser op je smartphone niet wordt doorgestuurd, schakel je wifi uit en weer in en maak je opnieuw verbinding met de wifi van de router. De captive portal hoort direct na het invoeren van het wifiwachtwoord te verschijnen.

    ![Verbonden](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/connected.png){class="glboxshadow"}

---

### Methode 3: MAC-adres klonen {#method-3mac-clone}

Sommige hotels beperken het aantal apparaten dat elke gast met de hotelwifi kan verbinden door hun MAC-adressen te herkennen. Ze registreren het MAC-adres van elk apparaat wanneer het voor het eerst verbinding maakt. In dat geval kun je het MAC-adres waarmee je telefoon verbinding met de hotelwifi maakt naar de router klonen. De router kan dit MAC-adres dan gebruiken voor toegang tot de hotelwifi.

1. Verbind je telefoon met de hotelwifi en zoek het MAC-adres dat hiervoor wordt gebruikt.

    Voorbeeld voor iPhone (iOS 16.1.2): ga naar Settings -> Wi-Fi, selecteer de hotelwifi en noteer Wi-Fi Address.

    ![Privé-Wi-Fi-adres op een iPhone](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/iphone_wifi_private_address.png){class="glboxshadow" width="350"}

    Bij sommige oudere modellen staat het MAC-adres mogelijk niet in de wifi-instellingen. Het apparaat gebruikt dan mogelijk het werkelijke MAC-adres om verbinding te maken met openbare wifi. Je vindt dit in de instellingen van je telefoon onder Settings > About of "About Phone".

2. Verbind je telefoon of computer met de router. Meld je aan bij het webbeheerpaneel en kloon of voer dit MAC-adres handmatig in.

    **Voor firmware v4.5 en ouder** selecteer je links NETWORK -> MAC Address.

    Selecteer Manual Mode, voer het MAC-adres uit stap 1 in en klik op Apply.

    ![MAC-adres handmatig invoeren](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/mac_address_manual.png){class="glboxshadow"}

    **Voor firmware v4.6 en hoger** selecteer je links INTERNET -> het gedeelte Repeater en klik je op Modify.

    ![Repeaterinstellingen wijzigen](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/repeater_modify.png){class="glboxshadow gl-90-desktop"}

    Stel in het pop-upvenster MAC Mode in op Clone, voer het MAC-adres handmatig in en klik op Apply.

    ![MAC-adres klonen voor de repeater](https://static.gl-inet.com/docs/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/repeater_clone_mac.png){class="glboxshadow gl-90-desktop"}

3. Mogelijk moet je de router opnieuw opstarten voordat de wijziging van kracht wordt.

---

### Methode 4: hulp vragen aan hotelpersoneel {#method-4seek-help-from-hotel-staff}

Sommige hotels hanteren zeer strenge verificatieregels voor hun netwerken. Als geen van de bovenstaande methoden werkt, vraag je het hotelpersoneel het MAC-adres van de router rechtstreeks aan de acceptatielijst van het hotelnetwerk toe te voegen. Gebruik het MAC-adres dat in de fabriek is ingesteld, niet een willekeurig adres.

---

Heb je nog vragen? Bezoek ons [communityforum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
