# Gebruikershandleiding Mango (GL-MT300N-V2) {#mango-gl-mt300n-v2-user-guide}

## Productoverzicht {#product-overview}

Mango (GL-MT300N-V2) is een compacte minirouter voor draagbaar en reisvriendelijk gebruik, met een draadloze overdrachtssnelheid tot 300Mbps. Mango biedt geavanceerde beveiligingsfuncties, waaronder ondersteuning voor OpenVPN, WireGuard® en een DNS-server. Je kunt een openbaar netwerk omzetten in een privé-Wi-Fi-netwerk om veilig te surfen. Ook kun je VPN-configuratiebestanden van meer dan 30 VPN-serviceproviders uploaden en de router als VPN-client instellen. Dit biedt extra privacy en beveiliging door het verkeer tussen je apparaat en de VPN-server te versleutelen.

![mt300n-v2 illustration](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/product_info/mt300n_v2_overview.png){class="glboxshadow"}

## Mango instellen {#how-to-set-up-mango}

Gebruik een van de vier ondersteunde methoden voor internetverbindingen om Mango in te stellen: Ethernet, Repeater, Tethering of Cellular. Volg de onderstaande stappen.

### 1. Inschakelen {#1-power-on}

Sluit de Micro USB-voedingskabel aan op de voedingspoort van de router. Sluit het andere uiteinde aan op een 5V/2A-voedingsadapter (niet meegeleverd) en steek deze in een stopcontact.

### 2. Een apparaat verbinden {#2-connect-device}

Verbind een apparaat, zoals een computer, laptop of smartphone, via Wi-Fi of Ethernet met de router.

- Ethernet

    Sluit je apparaat met een Ethernet-kabel aan op de LAN-poort van de router.

- Wi-Fi

    Ga op je apparaat naar Settings -> WLAN, zoek de Wi-Fi-netwerknaam van je router in de lijst met beschikbare netwerken en voer het wachtwoord in. De standaardnetwerknaam en het wachtwoord staan op het label aan de onderkant van de router.

### 3. Aanmelden bij het webbeheerpaneel {#3-log-in-to-web-admin-panel}

Open een webbrowser, voer `192.168.8.1` in de adresbalk in en meld je aan. Kies je taal, stel het beheerderswachtwoord in en klik vervolgens op **Apply**.

Houd er rekening mee dat je het apparaat opnieuw met de Wi-Fi van de router moet verbinden als je de Wi-Fi-gegevens wijzigt. Gebruik daarvoor de bijgewerkte aanmeldingsgegevens.

### 4. Internet instellen {#4-internet-setup}

**Opmerking:** de volgende instructies gelden voor gebruikers die de router configureren via het GL.iNet Web Admin Panel. Als je liever de GL.iNet-app gebruikt, [download je de app](https://www.gl-inet.com/app/){target="_blank"} en volg je de instructies op het scherm.

Configureer je Mango met een van de ondersteunde methoden voor internetverbindingen: Ethernet, Repeater, Tethering of Cellular. Als je de functie [Multi-WAN](../../interface_guide/multi-wan.md) wilt gebruiken, stel je meerdere internetverbindingen in.

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/ethernet.png){class="glboxshadow"}

    Sluit een Ethernet-kabel aan tussen de WAN-poort van je router en een upstream apparaat, zoals een modem.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Ethernet op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via een Ethernet-kabel](../../interface_guide/internet_ethernet.md) voor meer informatie.

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/repeater.png){class="glboxshadow"}

    1. Zoek op de pagina INTERNET van het webbeheerpaneel het gedeelte Repeater en klik op **Connect**.
    2. Selecteer een Wi-Fi-netwerk uit de beschikbare netwerken.
    3. Voer het wachtwoord in en klik op **Apply**.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Repeater op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via een bestaand Wi-Fi-netwerk](../../interface_guide/internet_repeater.md) voor meer informatie.

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/tethering.png){class="glboxshadow"}

    1. Sluit je mobiele apparaat, zoals een smartphone of USB-dongle, met een USB-kabel aan op de USB-poort van de router.
    2. Ga op je mobiele apparaat naar Settings en schakel USB Tethering in.
    3. Klik op de pagina INTERNET van het webbeheerpaneel in het gedeelte Tethering op **Connect**.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Tethering op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via USB-tethering](../../interface_guide/internet_tethering.md) voor meer informatie.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/usb_modem.png){class="glboxshadow"}

    Met deze methode kun je de internetverbinding van een USB-modem delen met alle verbonden apparaten.

    1. Plaats een USB-modem voor mobiele netwerken in de USB-poort van de router.
    2. Zoek op de pagina INTERNET van het webbeheerpaneel het gedeelte Cellular en klik op **Connect**.
    3. Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Cellular op de pagina INTERNET een groene stip.

    Raadpleeg [Verbinding maken met internet via een USB-modem](../../interface_guide/internet_cellular.md) voor meer informatie.

---

De volgende gedeelten beschrijven elk menu in de linkernavigatiebalk van het webbeheerpaneel van Mango.

## Internet {#internet}

Ga links in het webbeheerpaneel naar **INTERNET**.

Deze pagina toont de status van de internetverbinding van je router, de Wi-Fi-status en het aantal verbonden apparaten. Je kunt ook maximaal vier methoden voor internettoegang configureren: Ethernet, Repeater, Tethering en Cellular, afhankelijk van je routermodel. Raadpleeg [Internet](../../interface_guide/internet.md) voor meer informatie.

## Wireless {#wireless}

Ga links in het webbeheerpaneel naar **WIRELESS**.

Op de pagina Wireless kun je instellingen voor de Wi-Fi-netwerken op 2.4 GHz configureren, waaronder het inschakelen van Wi-Fi, het zendvermogen, de Wi-Fi-naam (SSID), de Wi-Fi-beveiligingsmodus en het wachtwoord, de zichtbaarheid van de SSID, de Wi-Fi-modus, bandbreedte en het kanaal. Raadpleeg [Wireless](../../interface_guide/wireless_v4.8.md) voor meer informatie.

## Clients {#clients}

Ga links in het webbeheerpaneel naar **CLIENTS**.

De pagina Clients toont informatie over verbonden apparaten. Voor elke client worden de naam, het IP- en MAC-adres, de download- en uploadsnelheid en het totale verkeer weergegeven. Je kunt de client ook blokkeren en andere handelingen uitvoeren. Raadpleeg [Clients](../../interface_guide/clients.md) voor meer informatie.

## VPN {#vpn}

Ga links in het webbeheerpaneel naar **VPN**.

Een VPN (virtual private network) maakt een beveiligde, versleutelde tunnel tussen je apparaat en de VPN-server. Het biedt extra privacy en beveiliging voor de VPN-client en geeft je toegang tot een extern netwerk aan de kant van de VPN-server.

OpenVPN is een opensource-VPN-protocol dat technieken voor virtuele privénetwerken gebruikt om beveiligde site-to-site- of punt-tot-puntverbindingen tot stand te brengen.

WireGuard® is een eenvoudige, snelle en moderne VPN die geavanceerde cryptografie gebruikt. Het is bedoeld om sneller, eenvoudiger, compacter en nuttiger dan IPSec te zijn, zonder de bijbehorende complexiteit.

Klik op de onderstaande tabbladen voor meer informatie over VPN-functies op GL.iNet-routers.

=== "VPN Dashboard"

    Het VPN Dashboard toont gegevens over de VPN-verbinding, zoals routeringsregels, de verbonden server, verkeersstatistieken, het virtuele IP-adres van de client en het verbindingslogboek. Je kunt ook geavanceerde instellingen configureren, zoals de VPN Kill Switch, IP-masquerading en MTU. Raadpleeg [VPN Dashboard](../../interface_guide/vpn_dashboard.md) voor meer informatie.

=== "OpenVPN Client"

    Op de pagina OpenVPN Client kun je je aanmelden bij de geïntegreerde VPN-dienst NordVPN en de profielen voor een VPN-verbinding downloaden. Als je een abonnement op andere VPN-diensten hebt, kun je ook handmatig je configuratiebestanden uploaden. Raadpleeg [OpenVPN Client](../../interface_guide/openvpn_client.md) voor meer informatie.

=== "OpenVPN Server"

    Op de pagina OpenVPN Server kun je je router als OpenVPN-server instellen. Je kunt parameters zoals het tunnel-IP-adres, het overdrachtsprotocol, de luisterpoort en de verificatiemethode rechtstreeks op de pagina wijzigen voordat je het configuratiebestand exporteert waarmee je client verbinding maakt. Raadpleeg [OpenVPN Server](../../interface_guide/openvpn_server.md) voor meer informatie.

=== "WireGuard Client"

    Op de pagina WireGuard Client kun je je aanmelden bij geïntegreerde VPN-diensten en de profielen voor een VPN-verbinding downloaden. Als je een abonnement op andere VPN-diensten hebt, kun je ook handmatig je configuratiebestanden uploaden. Raadpleeg [WireGuard Client](../../interface_guide/wireguard_client.md) voor meer informatie.

=== "WireGuard Server"

    Op de pagina WireGuard Server kun je je router als WireGuard-server instellen. Je kunt parameters zoals Tunnel IP, Listen Port en PrivateKey&PublicKey rechtstreeks op de pagina wijzigen voordat je het configuratiebestand exporteert waarmee je client verbinding maakt. Raadpleeg [WireGuard Server](../../interface_guide/wireguard_server.md) voor meer informatie.

## Toepassingen {#applications}

Ga links in het webbeheerpaneel naar **APPLICATIONS**.

=== "Plug-ins"

    Plug-ins zijn aanvullende functies die de mogelijkheden van je router uitbreiden. Raadpleeg [Plug-ins](../../interface_guide/plugins.md) voor meer informatie.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) detecteert en actualiseert automatisch en in realtime het IP-adres dat aan een domein is gekoppeld. Het koppelt een domeinnaam aan het dynamische openbare IP-adres van je router, zodat je zonder statisch IP-adres op afstand toegang hebt tot je netwerk. Raadpleeg [Dynamic DNS](../../interface_guide/ddns.md) voor meer informatie.

=== "GoodCloud"

    De cloudbeheerdienst [GoodCloud](https://www.goodcloud.xyz){target="_blank"} van GL.iNet biedt een eenvoudige manier om GL.iNet-routers op afstand te openen en beheren. Raadpleeg [GoodCloud](../../interface_guide/cloud.md) voor meer informatie.

## Netwerk {#network}

Ga links in het webbeheerpaneel naar **NETWORK**.

=== "Firewall"

    De pagina Firewall biedt essentiële beveiligingsverbeteringen voor je netwerk. De pagina bevat functies zoals Port Forwarding, Open Ports en DMZ. Met deze hulpmiddelen kun je de verkeersstroom van je netwerk beheren en aanpassen en de beveiliging verbeteren.

    * Port Forwarding: stuur specifiek internetverkeer door naar aangewezen apparaten in je netwerk om toegang te geven tot diensten zoals game- of webservers.
    * Open Ports: bewaak en bepaal welke poorten op je router openstaan om onbevoegde toegang en mogelijke beveiligingsrisico's te voorkomen.
    * DMZ (Demilitarized Zone): maak één apparaat vanaf internet bereikbaar door al het inkomende verkeer ernaartoe door te sturen.

    Raadpleeg [Firewall](../../interface_guide/firewall.md) voor meer informatie.

=== "Multi-WAN"

    Multi-WAN is een netwerkfunctie waarmee je op je router meerdere internetverbindingen tegelijk kunt instellen, zoals Cellular, Repeater en Ethernet. Als de huidige internetverbinding uitvalt, schakelt de router automatisch over naar een andere internetverbinding. Dit zorgt voor soepele en ononderbroken internettoegang. Raadpleeg [Multi-WAN](../../interface_guide/multi-wan.md) voor meer informatie.

=== "LAN"

    Op de pagina LAN kun je de instellingen van het lokale netwerk van je router beheren en configureren. De belangrijkste functies op deze pagina zijn:

    * Router IP Address: wijzig het IP-adres van je router zodat het beter bij je netwerkconfiguratie past.
    * Netmask: stel het subnetmasker voor je netwerk in. Dit bepaalt de omvang van het netwerk en het bereik van IP-adressen.
    * DHCP: schakel het Dynamic Host Configuration Protocol in of configureer het. Dit protocol wijst automatisch IP-adressen toe aan apparaten in je netwerk.
    * Address Reservation: reserveer specifieke IP-adressen voor bepaalde apparaten, zodat deze altijd hetzelfde IP-adres van de DHCP-server krijgen.

    Raadpleeg [LAN](../../interface_guide/lan.md) voor meer informatie.

<br>

=== "DNS"

    De pagina DNS biedt opties om de Domain Name System-instellingen van je router aan te passen en zo de beveiliging en prestaties te verbeteren. De belangrijkste functies op deze pagina zijn:

    * Encrypted DNS: configureer versleutelde DNS om je browsegegevens tegen controle of manipulatie te beschermen en zo privacy en beveiliging te bieden.
    * Manual DNS: stel handmatig de gewenste DNS-servers in voor aangepaste controle over DNS-query's en mogelijk snellere omzetting.
    * DNS Proxy: schakel de DNS-proxy in om DNS-verzoeken van je apparaten via een opgegeven DNS-server te routeren. Dit biedt extra controle over DNS-verkeer.

    Met deze instellingen kun je de DNS-prestaties en beveiliging van je netwerk op je specifieke behoeften afstemmen. Raadpleeg [DNS](../../interface_guide/dns.md) voor meer informatie.

=== "Network Mode"

    Op de pagina Network Mode kun je de router voor verschillende modi configureren, zodat je flexibel aan uiteenlopende netwerkbehoeften kunt voldoen. De beschikbare modi zijn:

    * Router: werkt als standaardrouter, beheert verkeer tussen je lokale netwerk en internet en biedt functies zoals NAT, firewall en DHCP.
    * Access Point: werkt als access point en breidt je bestaande bekabelde netwerk uit met draadloze connectiviteit zonder verkeer te routeren.
    * Extender: werkt als bereikvergroter, versterkt het signaal van je bestaande draadloze netwerk voor een groter bereik en voorkomt zones zonder dekking.
    * WDS (Wireless Distribution System): vergelijkbaar met Extender. Selecteer WDS als je hoofdrouter de WDS-modus ondersteunt.

    Raadpleeg [Network Mode](../../interface_guide/network_mode.md) voor meer informatie.

=== "IPv6"

    Op de pagina IPv6 kun je IPv6-instellingen voor je netwerk configureren en ondersteuning voor het nieuwste internetprotocol inschakelen. Je kunt IPv6 inschakelen en een van vier modi selecteren die bij je netwerkbehoeften past:

    * Native: ontvang rechtstreeks van je internetprovider een IPv6-adres voor eenvoudige en efficiënte native IPv6-connectiviteit.
    * Passthrough: laat IPv6-verkeer via de router door naar de apparaten in je netwerk. De verbinding wordt overbrugd zonder dat de router zelf de IPv6-routering afhandelt.
    * NAT6: gebruik Network Address Translation for IPv6 (NAT6) om interne en externe IPv6-adressen te vertalen, vergelijkbaar met de werking van NAT voor IPv4.
    * Static IPv6: configureer handmatig een statisch IPv6-adres voor je router voor een vast adres, consistente connectiviteit en eenvoudiger beheer van netwerkdiensten.

    Deze modi bieden flexibele IPv6-configuratieopties voor verschillende netwerkomgevingen. Raadpleeg [IPv6](../../interface_guide/ipv6.md) voor meer informatie.

<br>

=== "MAC Address"

    Op de pagina MAC Address kun je de MAC-adressen van je router bekijken en beheren. De belangrijkste functies op deze pagina zijn:

    * Factory Default: toon de standaard-MAC-adressen voor de modi Ethernet en Repeater van de router als referentie voor de oorspronkelijke hardware-instellingen.
    * Clone: kloon het MAC-adres van een specifiek clientapparaat. Dit is vooral nuttig wanneer netwerktoegang tot bepaalde apparaten is beperkt.
    * Manual: geef handmatig een aangepast MAC-adres voor je router op. Je kunt ook de knop Random gebruiken om een willekeurig MAC-adres te genereren, voor meer flexibiliteit en privacy.

    Met deze functies kun je de MAC-adressen van je router effectief beheren en compatibiliteit en flexibiliteit in verschillende netwerkomgevingen waarborgen. Raadpleeg [MAC Address](../../interface_guide/mac_address.md) voor meer informatie.

=== "Drop-in Gateway"

    Drop-in Gateway breidt de functies van je hoofdrouter uit met functies die deze mogelijk niet heeft, waaronder AdGuard Home, versleutelde DNS en VPN. Raadpleeg [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) voor meer informatie.

=== "IGMP Snooping"

    Op de pagina IGMP Snooping kun je instellingen configureren die het beheer van multicastverkeer in je netwerk optimaliseren. IGMP Snooping luistert naar IGMP-protocolpakketten, haalt er informatie uit en maakt en onderhoudt Layer 2-doorstuurtabellen voor multicast. Hierdoor worden gegevens van een multicastgroep alleen doorgestuurd naar hosts die zich bij de groep hebben aangesloten en bereikt ongewenst multicastverkeer geen andere hosts.

    Deze instellingen helpen de netwerkprestaties en efficiëntie te optimaliseren, vooral in omgevingen met veel multicastverkeer, zoals videostreaming of online gaming. Raadpleeg [IGMP Snooping](../../interface_guide/igmp_snooping.md) voor meer informatie.

## Systeem {#system}

Ga links in het webbeheerpaneel naar **SYSTEM**.

=== "Overview"

    De pagina Overview biedt een uitgebreid overzicht van de huidige status en prestatiegegevens van je router. Op deze pagina kun je het volgende bekijken:

    * CPU Average Load: bewaak de gemiddelde belasting van de CPU van je router om de prestaties te beoordelen en mogelijke knelpunten op te sporen.
    * Memory Usage: controleer hoeveel geheugen van je router in gebruik is om het beheer van bronnen te ondersteunen.
    * Flash Usage: bekijk het gebruik van de flashopslag van de router en controleer of er voldoende ruimte is voor firmware en configuratiegegevens.
    * LED Control: schakel de leds van de router in of uit om de visuele indicatoren van het apparaat aan te passen.
    * System Info: bekijk uitgebreide informatie over het systeem van je router, waaronder firmwareversie, uptime en netwerkstatus.

    Deze functies bieden essentiële informatie en bedieningselementen om de werking van je router effectief te beheren en bewaken. Raadpleeg [Overview](../../interface_guide/system_overview.md) voor meer informatie.

=== "Upgrade"

    De pagina Upgrade wordt gebruikt om de firmware van je router bij te werken naar de nieuwste versie, voor betere prestaties en beveiliging en nieuwe functies. Deze pagina biedt twee opties voor upgrades:

    * Online Upgrade: controleer automatisch op de server van de fabrikant of de nieuwste firmwareversie beschikbaar is. Als deze online beschikbaar is, kun je de nieuwste versie installeren.
    * Local Upgrade: upload handmatig een firmwarebestand vanaf je computer om de router bij te werken. Zo bepaal je zelf de versie en het moment van de upgrade.

    Met deze opties houd je je router bijgewerkt met de nieuwste verbeteringen en correcties. Raadpleeg [Upgrade](../../interface_guide/upgrade.md) voor meer informatie.

=== "Scheduled Tasks"

    Op de pagina Scheduled Tasks kun je verschillende routerfuncties volgens een vooraf ingesteld schema automatiseren. Dit verhoogt het gemak en de efficiëntie. De belangrijkste functies op deze pagina zijn:

    * LED Display Schedule: stel een schema in om de leds van de router automatisch in of uit te schakelen en zo lichtvervuiling op bepaalde tijden te beperken.
    * Schedule Reboot: configureer de router om met ingestelde intervallen automatisch opnieuw op te starten. Dit helpt optimale prestaties en stabiliteit te behouden.
    * 2.4GHz Wi-Fi Status Schedule: stel een schema in om de 2.4GHz-Wi-Fi-band te beheren en zo de beschikbaarheid van het netwerk en het energieverbruik beter te regelen.

    Met deze planningsopties heb je meer controle over de werking van je router en kun je deze afstemmen op je specifieke behoeften en voorkeuren. Raadpleeg [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) voor meer informatie.

<br>

=== "Admin Password"

    Op de pagina Admin Password kun je het wachtwoord voor de beheerinterface van je router instellen of wijzigen, zodat alleen bevoegde gebruikers de routerinstellingen kunnen openen en aanpassen. Dit wachtwoord is essentieel voor de beveiliging en integriteit van je netwerk en beschermt tegen onbevoegde toegang en configuratiewijzigingen. Raadpleeg [Admin Password](../../interface_guide/admin_password.md) voor meer informatie.

=== "Time Zone"

    Op de pagina Time Zone kun je de juiste tijdzone voor je router instellen. Hierdoor krijgen alle geplande taken, logboeken en systeemgebeurtenissen een nauwkeurig tijdstempel op basis van je lokale tijd. Deze instelling is essentieel voor nauwkeurige registraties en een correcte uitvoering van tijdgebonden configuraties. Raadpleeg [Time Zone](../../interface_guide/time_zone.md) voor meer informatie.

=== "Toggle Button Settings"

    Op de pagina Toggle Button Settings kun je de fysieke schakelaarknop van je router configureren en er specifieke functies aan toewijzen voor snelle toegang en bediening. De functie biedt handige snelkoppelingen voor veelvoorkomende taken en instellingen en vereenvoudigt het routerbeheer. Raadpleeg [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) voor meer informatie.

<br>

=== "Log"

    De pagina Log biedt toegang tot verschillende logboeken waarin activiteiten en gebeurtenissen van de router worden vastgelegd. Deze helpen bij probleemoplossing en prestatiebewaking. De pagina bevat:

    * System Log: uitgebreide logboeken van gebeurtenissen en activiteiten op systeemniveau.
    * Kernel Log: logboeken van activiteiten en gebeurtenissen van de kernel.
    * Crash Log: registraties van systeemcrashes en fouten die nuttig zijn bij de diagnose van kritieke problemen.
    * Cloud Log: logboeken van interacties en activiteiten met betrekking tot de GoodCloud-diensten die in de router zijn geïntegreerd.
    * Nginx Log: logboeken van de Nginx-webserver, als deze door de router wordt gebruikt, met gegevens over webverkeer en serveractiviteiten.

    Daarnaast bevat de pagina de knop Export Log, waarmee je alle verzamelde logboeken kunt exporteren voor analyse door technische ondersteuning. Deze functie is zeer waardevol voor het vaststellen van complexe problemen en het verkrijgen van professionele hulp. Raadpleeg [Log](../../interface_guide/log.md) voor meer informatie.

=== "Reset Firmware"

    Op de pagina Reset Firmware kun je de huidige firmwareversie van je router terugzetten naar de standaardinstellingen. Alle aangepaste configuraties worden daarbij gewist. Dit proces herstelt de standaardinstellingen van de firmwareversie die momenteel is geïnstalleerd. Dit kan nuttig zijn om aanhoudende problemen op te lossen of opnieuw te beginnen met de standaardconfiguratie van de huidige firmware. Raadpleeg [Reset Firmware](../../interface_guide/reset_firmware.md) voor meer informatie.

=== "Advanced Settings"

    De pagina Advanced Settings biedt via de OpenWrt LuCI-interface toegang tot geavanceerde configuratieopties. Ervaren gebruikers kunnen hiermee de instellingen en functies van hun router nauwkeurig aanpassen buiten de mogelijkheden van de basisinterface. Dit omvat uitgebreide netwerkconfiguraties, firewallinstellingen en andere geavanceerde systeemaanpassingen. Raadpleeg [Advanced Settings](../../interface_guide/advanced_settings.md) voor meer informatie.
