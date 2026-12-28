# Gebruikershandleiding Puli AX (GL-XE3000) {#puli-ax-gl-xe3000-user-guide}

## Productoverzicht {#product-overview}

Puli AX (GL-XE3000) is een Wi-Fi 6-router voor 5G-netwerken die hoge internetsnelheden biedt. Met de krachtige ingebouwde accu van 6400mAh/7.4V/47.4Wh kun je langer gebruikmaken van de internetverbinding. De Wi-Fi-snelheden bedragen maximaal 574Mbps (2.4GHz) en 2402Mbps (5GHz). De router is voorzien van een 5G NR-verbinding voor mobiele netwerken. Wanneer Multi-WAN-failover is ingesteld, kan de router de verbinding behouden als de Ethernet-verbinding uitvalt.

![xe3000_interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/hardware_info/xe3000_interface.jpg){class="glboxshadow"}

## Inhoud van de verpakking {#package-contents}

- 1 x Puli AX (GL-XE3000)
- 1 x Gebruikershandleiding
- 1 x Bedankkaart
- 1 x Ethernet-kabel
- 1 x Wandmontageset
- 1 x Voedingsadapter
- 4 x Adapters

![xe3000_unboxing](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/first_time_setup/xe3000_unboxing.jpg){class="glboxshadow"}

## Ledindicatoren {#led-indicators}

Hieronder worden de ledstatussen voor verschillende gebeurtenissen beschreven. Raadpleeg [Status van de GL-XE3000-ledindicatoren](../../faq/led.md#gl-xe3000){target="_blank"} voor alle statussen van elke led.

| Apparaatstatus                          | Voeding                  | Internet               | 2.4GHz                 | 5GHz                   | Mobiel netwerk               |
| -------------------------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- |
| Internet verbonden (Cellular actief)   | Groen aan               | Groen aan               | Groen aan               | Groen aan               | Groen aan               |
| Internet verbonden (Cellular inactief) | Groen aan               | Groen aan               | Groen aan               | Groen aan               | Uit                    |
| Geen internetverbinding                 | Groen aan               | Uit                    | Groen aan               | Groen aan               | Uit                    |
| Firmware wordt bijgewerkt                      | Groen aan               | Knippert om de 0.5s    | Knippert om de 0.5s    | Knippert om de 0.5s    | Groen aan               |
| Netwerkreset (houd reset 5s ingedrukt)     | Knippert om de 1s      | Groen aan               | Groen aan               | Groen aan               | Groen aan               |
| Fabrieksreset (houd reset 10s ingedrukt)    | Knippert om de 0.25s   | Groen aan               | Groen aan               | Groen aan               | Groen aan               |

**Tip**: wanneer er een internetverbinding is, geeft een knipperende 2.4GHz- of 5GHz-led aan dat Wi-Fi-apparaten zijn verbonden en actief gegevens verzenden.

## Puli AX instellen {#how-to-set-up-puli-ax}

Bekijk deze installatievideo of volg de onderstaande stappen.

<iframe width="560" height="315" src="https://www.youtube.com/embed/N-p9NaXZmIM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

!!! note "Voer voordat je begint de volgende stappen uit (bij verbinding via een mobiel netwerk)"

    Voor een internetverbinding via een mobiel netwerk is ten minste één nano-simkaart vereist. Voer de volgende stappen uit wanneer je de nano-simkaart(en) hebt voorbereid:

    1. Activeer je simkaart(en) als je provider dit vereist.
    2. Schakel je router uit.
    3. Houd elke simkaart met de metalen contacten naar de bovenkant van de router en de afgeschuinde hoek rechtsboven. Houd de kaart horizontaal en schuif deze voorzichtig in de sleuf tot je voelt dat hij vastklikt. (**Opmerking:** er kan maar één simkaart tegelijk actief zijn. De andere dient als reserve.)

        Duw de simkaart opnieuw naar binnen en laat deze los. De kaart veert een stukje naar buiten, zodat je hem eruit kunt trekken.

### 1. Inschakelen {#1-power-on}

Zet de tweedelige voedingsadapter in elkaar. Sluit de adapter aan op je router en steek de stekker in een stopcontact. De router start automatisch op.

### 2. Een apparaat verbinden {#2-connect-device}

Verbind een apparaat, zoals een computer, laptop of smartphone, via Wi-Fi of Ethernet met de router.

- Ethernet

    Sluit je apparaat met een Ethernet-kabel aan op de LAN-poort van de router.

- Wi-Fi

    Zoek op je apparaat de Wi-Fi-netwerknaam van de router in de lijst met beschikbare netwerken en voer het wachtwoord in. De standaardnetwerknaam en het wachtwoord staan op het label van de router.

### 3. Aanmelden bij het webbeheerpaneel {#3-log-in-to-web-admin-panel}

Open een webbrowser, voer `192.168.8.1` in de adresbalk in en meld je aan. Kies je taal, stel het beheerderswachtwoord in en klik vervolgens op **Apply**.

Houd er bij het bevestigen van de Wi-Fi-gegevens rekening mee dat je het apparaat opnieuw met de Wi-Fi van de router moet verbinden als je de Wi-Fi-gegevens wijzigt. Gebruik daarvoor de bijgewerkte aanmeldingsgegevens.

### 4. Internet instellen {#4-internet-setup}

**Opmerking:** de volgende instructies gelden voor gebruikers die de router configureren via het GL.iNet Web Admin Panel. Als je liever de GL.iNet-app gebruikt, [download je de app](https://www.gl-inet.com/app/){target="_blank"} en volg je de instructies op het scherm.

Configureer je Puli AX met een van de ondersteunde methoden voor internetverbindingen: Cellular, Ethernet, Repeater of Tethering. Als je de functie [Multi-WAN](../../interface_guide/multi-wan.md) wilt gebruiken, stel je meerdere internetverbindingen in.

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_cellular.png){class="glboxshadow"}

    Als je de simkaart al in de router hebt geplaatst, wordt de internetverbinding automatisch tot stand gebracht. In het gedeelte Cellular verschijnen de naam van je provider en een groene stip.

    Als dit niet gebeurt, schakel je de router uit, plaats je de simkaart opnieuw en schakel je de router weer in. Raadpleeg [Verbinding maken met internet via een mobiel netwerk](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models) voor meer informatie.

    Lees [hier](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md) hoe je de fysieke eSIM-kaart met een GL.iNet-router gebruikt.

    Raadpleeg bij problemen de [handleiding voor probleemoplossing bij mobiele netwerken](../../faq/cellular_network_troubleshooting_guide.md).

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_ethernet.png){class="glboxshadow"}

    Sluit een Ethernet-kabel aan tussen de WAN-poort van je router en een upstream apparaat, zoals een modem.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Ethernet op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via een Ethernet-kabel](../../interface_guide/internet_ethernet.md) voor meer informatie.

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_repeater.png){class="glboxshadow"}

    1. Zoek op de pagina INTERNET van het webbeheerpaneel het gedeelte Repeater en klik op **Connect**.
    2. Selecteer een Wi-Fi-netwerk uit de beschikbare netwerken.
    3. Voer het wachtwoord in en klik op **Apply**.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Repeater op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via een bestaand Wi-Fi-netwerk](../../interface_guide/internet_repeater.md) voor meer informatie.

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_tethering.png){class="glboxshadow"}

    1. Sluit je mobiele apparaat, zoals een smartphone of USB-dongle, met een USB-kabel aan op de USB-poort van de router.
    2. Ga op je mobiele apparaat naar Settings en schakel USB Tethering in.
    3. Klik op de pagina INTERNET van het webbeheerpaneel in het gedeelte Tethering op **Connect**.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Tethering op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via USB-tethering](../../interface_guide/internet_tethering.md) voor meer informatie.

---

De volgende gedeelten beschrijven elk menu in de linkernavigatiebalk van het webbeheerpaneel van Puli AX.

## Internet {#internet}

Ga links in het webbeheerpaneel naar **INTERNET**.

Deze pagina toont de status van de internetverbinding van je router, de Wi-Fi-status en het aantal verbonden apparaten. Je kunt ook maximaal vier methoden voor internettoegang configureren: Ethernet, Repeater, Tethering en Cellular, afhankelijk van je routermodel. Je kunt de Setup Wizard gebruiken om je te begeleiden bij het instellen van internettoegang. Raadpleeg [Internet](../../interface_guide/internet.md) voor meer informatie.

## Wireless {#wireless}

Ga links in het webbeheerpaneel naar **WIRELESS**.

Op de pagina Wireless kun je instellingen voor zowel het 5 GHz- als het 2.4 GHz-Wi-Fi-netwerk configureren. Je kunt Wi-Fi inschakelen, het TX-vermogen instellen, de Wi-Fi-naam (SSID) opgeven, een willekeurige BSSID inschakelen, de Wi-Fi-beveiligingsmodus en het wachtwoord selecteren, de zichtbaarheid van de SSID configureren en de Wi-Fi-modus, bandbreedte en het kanaal kiezen. Raadpleeg [Wireless](../../interface_guide/wireless_v4.8.md) voor meer informatie.

## Clients {#clients}

Ga links in het webbeheerpaneel naar **CLIENTS**.

De pagina Clients toont informatie over verbonden apparaten. Voor elke client worden de naam, het IP- en MAC-adres, de download- en uploadsnelheid en het totale verkeer weergegeven. Je kunt de client ook blokkeren en andere handelingen uitvoeren. Raadpleeg [Clients](../../interface_guide/clients.md) voor meer informatie.

## Clouddiensten {#cloud-services}

Ga links in het webbeheerpaneel naar **CLOUD SERVICES**.

=== "GoodCloud"

    De dienst [GoodCloud](https://www.goodcloud.xyz){target="_blank"} van GL.iNet biedt een eenvoudige manier om GL.iNet-routers op afstand te openen en beheren. Raadpleeg [GoodCloud](../../interface_guide/cloud.md) voor meer informatie.

=== "AstroWarp"

    AstroWarp is een netwerkplatform voor naadloze externe netwerkverbindingen en apparaatbeheer op afstand. AstroWarp is speciaal ontwikkeld voor integratie met GL.iNet-routers en ondersteunt uitgebreid apparaatbeheer voor volledige netwerken, waaronder het beheer van boven- en onderliggende apparaten. Door zich te richten op netwerkbreed beheer en toekomstige ondersteuning voor beheer op hardwareniveau biedt AstroWarp een robuustere en betrouwbaardere oplossing voor apparaatbeheer en het onderhouden van veilige, stabiele netwerken. Raadpleeg [AstroWarp](../../interface_guide/astrowarp.md) voor meer informatie.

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

=== "Tor"

    Tor, een afkorting van The Onion Router, is een privacygericht netwerk dat anonieme communicatie via internet mogelijk maakt. Internetverkeer wordt via een reeks door vrijwilligers beheerde servers (nodes) geleid om de locatie en het gebruik van de gebruiker te verhullen. Hierdoor zijn online activiteiten moeilijk te traceren. Raadpleeg [Tor instellen](../../interface_guide/tor.md) voor meer informatie.

## Toepassingen {#applications}

Ga links in het webbeheerpaneel naar **APPLICATIONS**.

=== "Plug-ins"

    Een plug-in is een softwareonderdeel dat specifieke functies of mogelijkheden aan een bestaand computerprogramma toevoegt, zodat de mogelijkheden van het programma kunnen worden aangepast en uitgebreid. Raadpleeg [Plug-ins](../../interface_guide/plugins.md) voor meer informatie.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) detecteert en actualiseert automatisch en in realtime het IP-adres dat aan een domein is gekoppeld. Het koppelt een domeinnaam aan het dynamische openbare IP-adres van je router, zodat je zonder statisch IP-adres op afstand toegang hebt tot je netwerk. Raadpleeg [Dynamic DNS](../../interface_guide/ddns.md) voor meer informatie.

=== "Network Storage"

    Netwerkopslag is een centrale oplossing voor gegevensopslag waarmee meerdere gebruikers en apparaten via een netwerk bestanden kunnen openen en delen. Raadpleeg [Network Storage](../../interface_guide/network_storage.md) voor meer informatie.

=== "AdGuard Home"

    AdGuard Home blokkeert advertenties en trackers in het hele netwerk. De toepassing werkt als DNS-server en filtert ongewenste inhoud op alle apparaten die met een thuisnetwerk zijn verbonden. Raadpleeg [AdGuard Home](../../interface_guide/adguardhome.md) voor meer informatie.

<br>

=== "Parental Control"

    Ouderlijk toezicht is een groep instellingen waarmee je de apparaten van je kinderen kunt beheren. Je kunt onder meer de schermtijd beperken en toegang tot bepaalde inhoud blokkeren. Raadpleeg [Parental controls](../../interface_guide/parental_control.md) voor meer informatie.

=== "ZeroTier"

    ZeroTier is een softwaregedefinieerde netwerkoplossing waarmee gebruikers via internet beveiligde virtuele netwerken kunnen maken en apparaten kunnen verbinden alsof ze zich in hetzelfde lokale netwerk bevinden. Raadpleeg [ZeroTier](../../interface_guide/zerotier.md) voor meer informatie.

=== "Tailscale"

    Tailscale is een VPN-dienst waarmee je overal toegang hebt tot je apparaten en toepassingen. Raadpleeg [Tailscale](../../interface_guide/tailscale.md) voor meer informatie.

=== "eSIM Management"

    Met eSIM Management kun je de status van de fysieke eSIM-kaart controleren en eSIM-profielen beheren. Het bestaat uit twee onderdelen: Current eSIM Status en eSIM Profile List. Raadpleeg [eSIM Management](../../interface_guide/esim_management.md) voor meer informatie.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Netwerkinstellingen {#network-settings}

Ga links in het webbeheerpaneel naar **NETWORK SETTINGS**.

=== "Port Forwarding"

    Met port forwarding kunnen externe servers en apparaten op internet toegang krijgen tot apparaten in een privénetwerk. Raadpleeg [Port Forwards](../../interface_guide/port_forwarding.md) om port forwarding in te stellen.

=== "Multi-WAN"

    Multi-WAN is een netwerkfunctie waarmee je op je router meerdere internetverbindingen tegelijk kunt instellen, zoals Cellular, Repeater en Ethernet. Als de huidige internetverbinding uitvalt, schakelt de router automatisch over naar een andere internetverbinding. Dit zorgt voor soepele en ononderbroken internettoegang. Raadpleeg [Multi-WAN](../../interface_guide/multi-wan.md) voor meer informatie.

=== "LAN"

    Een LAN (Local Area Network) is een netwerk dat computers en apparaten binnen een beperkt geografisch gebied, zoals een huis of kantoor, met elkaar verbindt. Het maakt snelle gegevensoverdracht en het delen van bronnen mogelijk, zodat apparaten efficiënt met elkaar kunnen communiceren. Raadpleeg [Lan Tutorial](../../interface_guide/lan.md) voor meer informatie.

<br>

=== "Guest Network"

    Je kunt een subnet instellen binnen de privé-IPv4-adresbereiken 192.168.0.0/16, 172.16.0.0/12 of 10.0.0.0/8. Ook kun je de IP-adressen van de gateway en het subnetmasker opgeven en beveiligingsinstellingen, zoals AP-isolatie, voor het gastnetwerk configureren. Raadpleeg [Guest Network](../../interface_guide/guest_network.md) voor meer informatie.

=== "DNS"

    Op de pagina DNS kun je aangepaste DNS-servers instellen, bescherming tegen DNS-rebindingaanvallen inschakelen, de DNS-instellingen van alle clients overschrijven en toestaan dat aangepaste DNS de VPN-DNS overschrijft. Je kunt DNS-servers gebruiken die automatisch van upstreamapparaten zijn verkregen of handmatig aangepaste DNS-servers opgeven. Raadpleeg [DNS](../../interface_guide/dns.md) voor meer informatie.

=== "Ethernet Port"

    Op de pagina Ethernet Port kun je de WAN- en LAN-poorten configureren, de WAN/LAN-interface op Ethernet instellen, de MAC-modus en het MAC-adres voor de WAN-interface opgeven en de onderhandelde snelheid van de netwerkpoort weergeven. Raadpleeg [Ethernet Port](../../interface_guide/ethernet_port.md) voor meer informatie.

<br>

=== "Network Mode"

    De netwerkmodus omvat de configuratie-instellingen die bepalen hoe een apparaat verbinding maakt met een netwerk en met andere apparaten communiceert. Raadpleeg [Network Mode](../../interface_guide/network_mode.md) voor meer informatie.

=== "IPv6"

    IPv6 (Internet Protocol version 6) is de nieuwste versie van het Internet Protocol en is ontwikkeld als opvolger van IPv4. Het biedt een veel grotere adresruimte en maakt daardoor een vrijwel onbeperkt aantal unieke IP-adressen mogelijk. Dit is noodzakelijk om het groeiende aantal apparaten met een internetverbinding te ondersteunen. Raadpleeg [IPV6](../../interface_guide/ipv6.md) voor meer informatie.

=== "Drop-in Gateway"

    Drop-in Gateway breidt de functies van je hoofdrouter uit met functies die deze mogelijk niet heeft, waaronder AdGuard Home, versleutelde DNS en VPN. Raadpleeg [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) voor meer informatie.

=== "IGMP Snooping"

    IGMP snooping is een techniek voor netwerkoptimalisatie die in Ethernet-switches wordt gebruikt om multicastverkeer te beheren en regelen. Raadpleeg [IGMP Snooping](../../interface_guide/igmp_snooping.md) voor meer informatie.

=== "Network Acceleration"

    Hardwareversnelling gebruikt gespecialiseerde hardwareonderdelen om specifieke taken efficiënter uit te voeren dan algemene CPU's. Raadpleeg [Network Acceleration](../../interface_guide/network_acceleration.md) voor meer informatie.

=== "NAT Settings"

    Op de pagina NAT Settings kun je de functies Full Cone NAT en SIP ALG (Application Layer Gateway) in- of uitschakelen. Raadpleeg [NAT Settings](../../interface_guide/nat_settings.md) voor meer informatie.

## Systeem {#system}

Ga links in het webbeheerpaneel naar **SYSTEM**.

=== "Overview"

    De pagina Overview biedt een uitgebreid overzicht van de huidige status en prestatiegegevens van je router. Op deze pagina kun je het volgende bekijken:

    * CPU Average Load: bewaak de gemiddelde belasting van de CPU van je router om de prestaties te beoordelen en mogelijke knelpunten op te sporen.
    * Memory Usage: controleer hoeveel geheugen van je router in gebruik is om het beheer van bronnen te ondersteunen.
    * LED Control: schakel de leds van de router in of uit om de visuele indicatoren van het apparaat aan te passen.
    * Flash Usage: bekijk het gebruik van de flashopslag van de router en controleer of er voldoende ruimte is voor firmware en configuratiegegevens.
    * Device Info: bekijk uitgebreide systeeminformatie over je router, waaronder uptime, hostnaam, model, architectuur, OpenWrt-versie, kernelversie, apparaat-ID, MAC-adres van het apparaat en serienummer van het apparaat.
    * External Storage: controleer de status van externe opslagapparaten die op de router zijn aangesloten, zoals USB-stations of TF-kaarten.

    Deze functies bieden essentiële informatie en bedieningselementen om de werking van je router effectief te beheren en bewaken. Raadpleeg [Overview](../../interface_guide/system_overview.md) voor meer informatie.

=== "Upgrade"

    De pagina Upgrade wordt gebruikt om de firmware van je router bij te werken naar de nieuwste versie, voor betere prestaties en beveiliging en nieuwe functies. Deze pagina biedt vier opties voor upgrades:

    * Firmware Online Upgrade: controleer automatisch op de server van de fabrikant of de nieuwste firmwareversie beschikbaar is. Als deze online beschikbaar is, kun je de nieuwste versie installeren.
    * Firmware Local Upgrade: upload handmatig een firmwarebestand vanaf je computer om de router bij te werken. Zo bepaal je zelf de versie en het moment van de upgrade.
    * Module Online Upgrade: controleer automatisch op de server van de fabrikant of de nieuwste versie van de 4G/5G-module beschikbaar is. Als deze online beschikbaar is, kun je de nieuwste versie installeren.
    * Module Local Upgrade: upload handmatig een modulebestand vanaf je computer om de 4G/5G-module bij te werken.

    Met deze opties houd je je router bijgewerkt met de nieuwste verbeteringen en correcties. Raadpleeg [Upgrade](../../interface_guide/upgrade.md) voor meer informatie.

=== "Scheduled Tasks"

    Op de pagina Scheduled Tasks kun je verschillende routerfuncties volgens een vooraf ingesteld schema automatiseren. Dit verhoogt het gemak en de efficiëntie. De belangrijkste functies op deze pagina zijn:

    * LED Display Schedule: stel een schema in om de leds van de router automatisch in of uit te schakelen en zo lichtvervuiling op bepaalde tijden te beperken.
    * Schedule Reboot: configureer de router om met ingestelde intervallen automatisch opnieuw op te starten. Dit helpt optimale prestaties en stabiliteit te behouden.
    * 5GHz Wi-Fi Status Schedule: stel een schema in om de 5GHz-Wi-Fi-band te beheren en zo de beschikbaarheid van het netwerk en het energieverbruik beter te regelen.
    * 2.4GHz Wi-Fi Status Schedule: stel een schema in om de 2.4GHz-Wi-Fi-band te beheren en zo de beschikbaarheid van het netwerk en het energieverbruik beter te regelen.

    Met deze planningsopties heb je meer controle over de werking van je router en kun je deze afstemmen op je specifieke behoeften en voorkeuren. Raadpleeg [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) voor meer informatie.

=== "Time Zone"

    Op de pagina Time Zone kun je de juiste tijdzone voor je router instellen. Hierdoor krijgen alle geplande taken, logboeken en systeemgebeurtenissen een nauwkeurig tijdstempel op basis van je lokale tijd. Deze instelling is essentieel voor nauwkeurige registraties en een correcte uitvoering van tijdgebonden configuraties. Raadpleeg [Time Zone](../../interface_guide/time_zone.md) voor meer informatie.

<br>

=== "Log"

    De pagina Log biedt toegang tot verschillende logboeken waarin activiteiten en gebeurtenissen van de router worden vastgelegd. Deze helpen bij probleemoplossing en prestatiebewaking. De pagina bevat:

    * System Log: uitgebreide logboeken van gebeurtenissen en activiteiten op systeemniveau.
    * Kernel Log: logboeken van activiteiten en gebeurtenissen van de kernel.
    * Crash Log: registraties van systeemcrashes en fouten die nuttig zijn bij de diagnose van kritieke problemen.
    * Cloud Log: logboeken van interacties en activiteiten met betrekking tot de GoodCloud-diensten die in de router zijn geïntegreerd.
    * Nginx Log: logboeken van de Nginx-webserver, als deze door de router wordt gebruikt, met gegevens over webverkeer en serveractiviteiten.

    Daarnaast bevat de pagina de knop Export Log, waarmee je alle verzamelde logboeken kunt exporteren voor analyse door technische ondersteuning. Deze functie is zeer waardevol voor het vaststellen van complexe problemen en het verkrijgen van professionele hulp. Raadpleeg [Log](../../interface_guide/log.md) voor meer informatie.

=== "Security"

    Op de pagina Security kun je verschillende beveiligingsinstellingen configureren om je netwerk en router tegen onbevoegde toegang te beschermen. De pagina bevat opties voor:

    * Admin Password: stel het wachtwoord voor de beheerinterface van de router in of wijzig het, zodat alleen bevoegde gebruikers instellingen kunnen wijzigen.
    * Local Access Control: beheer en beperk de toegang tot de routerinterface vanaf apparaten die met je lokale netwerk zijn verbonden.
    * Remote Access Control: configureer en beperk toegang tot de routerinterface vanaf externe locaties via internet om de beveiliging tegen bedreigingen van buitenaf te verbeteren.
    * Open Ports on Router: bepaal welke poorten op de router geopend zijn om mogelijke kwetsbaarheden en onbevoegde toegang te beperken.

    Met deze instellingen onderhoud je een veilige netwerkomgeving en bescherm je zowel de router als de verbonden apparaten. Raadpleeg [Security](../../interface_guide/security.md) voor meer informatie.

=== "Reset Firmware"

    Op de pagina Reset Firmware kun je de huidige firmwareversie van je router terugzetten naar de standaardinstellingen. Alle aangepaste configuraties worden daarbij gewist. Dit proces herstelt de standaardinstellingen van de firmwareversie die momenteel is geïnstalleerd. Dit kan nuttig zijn om aanhoudende problemen op te lossen of opnieuw te beginnen met de standaardconfiguratie van de huidige firmware. Raadpleeg [Reset Firmware](../../interface_guide/reset_firmware.md) voor meer informatie.

=== "Advanced Settings"

    De pagina Advanced Settings biedt via de OpenWrt LuCI-interface toegang tot geavanceerde configuratieopties. Ervaren gebruikers kunnen hiermee de instellingen en functies van hun router nauwkeurig aanpassen buiten de mogelijkheden van de basisinterface. Dit omvat uitgebreide netwerkconfiguraties, firewallinstellingen en andere geavanceerde systeemaanpassingen. Raadpleeg [Advanced Settings](../../interface_guide/advanced_settings.md) voor meer informatie.
