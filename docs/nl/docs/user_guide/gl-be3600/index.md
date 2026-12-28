# Gebruikershandleiding Slate 7 (GL-BE3600) {#slate-7-gl-be3600-user-guide}

## Productoverzicht {#product-overview}

Slate 7 (GL-BE3600) is de eerste draagbare dual-band Wi-Fi 7-reisrouter van GL.iNet en gebruikt toonaangevende Wi-Fi 7-technologieën, waaronder Multi-Link Operation en 4K QAM. De theoretische dual-band snelheden bedragen 688Mbps (2.4GHz) en 2882Mbps (5GHz), voor vloeiende 8K-streaming en mobiel gamen. Op het touchscreen kun je de netwerkstatus in één oogopslag controleren en eenvoudige handelingen intuïtief uitvoeren.

Met 2× 2.5G Ethernet-poorten (1 WAN + 1 LAN) en 1× USB 3.0-poort voldoet de router aan de eisen voor snelle bekabelde verbindingen en flexibele opslaguitbreiding. Hij ondersteunt ook een Type-C PD-voeding (5V/3A, 9V/3A, 12V/2.5A) en heeft een compact, licht ontwerp. AdGuard Home is vooraf geïnstalleerd en de router is compatibel met meer dan 30 VPN-diensten, wat je netwerk krachtig beveiligt. Slate 7 combineert mobiel gebruiksgemak met professionele prestaties en is daardoor geschikt voor werken op afstand en het delen van netwerken onderweg.

![gl-be3600 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/hardware_info/be3600_interface.jpg){class="glboxshadow"}

## Inhoud van de verpakking {#package-contents}

- 1 x Slate 7 (GL-BE3600)
- 1 x Gebruikershandleiding
- 1 x Bedankkaart
- 1 x Ethernet-kabel
- 1 x Voedingskabel
- 1 x Amerikaanse voedingsadapter
- 3 x Adapters (EU-, UK- en AU-stekkers)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/first_time_setup/be3600_unboxing.jpg){class="glboxshadow"}

Bekijk hieronder de uitpakvideo van Slate 7.

<iframe width="560" height="315" src="https://www.youtube.com/embed/bEuwGm0hQ5k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


## Touchscreen {#touchscreen}

| Schermweergave                    | Beschrijving         |
| :-------------------------------- | :------------------ |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/booting.png){width="400"} | Opstarten |
| ![network](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/network.png){width="400"} | Typen en status van netwerkverbindingen<br>**Groen**: actief/verbonden<br>**Geel**: verbinding maken/abnormaal <br>**Wit**: inactieve verbinding |
| ![wifi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/wifi-details.png){width="400"} | Wi-Fi-gegevens, waaronder de SSID, het wachtwoord, de QR-code en de aan-uitknop |
| ![vpn](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/vpn_client.png){width="400"} | VPN-status. Hiervoor is een eerste configuratie in het webbeheerpaneel vereist |
| ![adguard home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/adguard_home.png){width="400"} | AdGuard Home |
| ![tor](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/tor.png){width="400"} | Tor |
| ![traffic statistics](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/traffic_statistics.png){width="400"} | Verkeersstatistieken<br>Dit is de gemiddelde snelheid van al het verkeer dat door de router loopt, elke 3 seconden berekend |
| ![system usage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/overview.png){width="400"} | Systeemgebruik |
| ![time zone](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/time.png){width="400"} | Tijdzone |
| ![system menu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/system_settings.png){width="400"} | Systeemmenu<br>Veeg van boven naar beneden om het systeemmenu te openen |
| ![unlock](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-unlock.png){width="400"} | Tik op het scherm om het te activeren en veeg van links naar rechts om het te ontgrendelen |
| ![reboot](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-reboot.png){width="400"} | Veeg na het klikken op "Reboot" van links naar rechts om te bevestigen |

## Slate 7 instellen {#how-to-set-up-slate-7}

Bekijk deze installatievideo of volg de onderstaande stappen.

<iframe width="560" height="315" src="https://www.youtube.com/embed/YMHQK8wSQGM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(In deze video demonstreren we de installatie door Slate 7 als Repeater te configureren. Raadpleeg de onderstaande stappen als je Slate 7 met een andere methode voor internetverbindingen wilt configureren.)</small>

### 1. Inschakelen {#1-power-on}

Zet de tweedelige voedingsadapter in elkaar. Sluit de adapter aan op je router en steek de stekker in een stopcontact. De router start automatisch op.

### 2. Een apparaat verbinden {#2-connect-device}

Verbind een apparaat, zoals een computer, laptop of smartphone, via Wi-Fi of Ethernet met de router.

- Ethernet

    Sluit je apparaat met een Ethernet-kabel aan op de LAN-poort van de router.

- Wi-Fi

    Zoek op je apparaat de Wi-Fi-netwerknaam van de router in de lijst met beschikbare netwerken en voer het wachtwoord in om verbinding te maken. De standaardnetwerknaam en het wachtwoord staan op het label van de router.

### 3. Aanmelden bij het webbeheerpaneel {#3-log-in-to-web-admin-panel}

Open een webbrowser, voer `192.168.8.1` in de adresbalk in en meld je aan. Kies een taal, stel het beheerderswachtwoord in en klik vervolgens op **Apply**.

### 4. Internet instellen {#4-internet-setup}

**Opmerking:** de volgende instructies gelden voor gebruikers die de router configureren via het GL.iNet Web Admin Panel. Als je liever de GL.iNet-app gebruikt, [download je de app](https://www.gl-inet.com/app/){target="_blank"} en volg je de instructies op het scherm.

Configureer je Slate 7 met een van de ondersteunde methoden voor internetverbindingen: Ethernet, Repeater, Tethering of Cellular. Als je de functie [Multi-WAN](../../interface_guide/multi-wan.md) wilt gebruiken, stel je meerdere internetverbindingen in.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_ethernet.jpg){class="glboxshadow"}

    Sluit de WAN-poort van Slate 7 met een Ethernet-kabel aan op een upstream apparaat, zoals een modem.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Ethernet op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via een Ethernet-kabel](../../interface_guide/internet_ethernet.md) voor meer informatie.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_repeater.jpg){class="glboxshadow"}

    1. Zoek op het scherm INTERNET van het webbeheerpaneel het gedeelte Repeater en klik op **Connect**.
    2. Selecteer een Wi-Fi-netwerk uit de beschikbare netwerken.
    3. Voer het wachtwoord in en klik op **Apply**.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Repeater op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via een bestaand Wi-Fi-netwerk](../../interface_guide/internet_repeater.md) voor meer informatie.

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_tethering.jpg){class="glboxshadow"}

    1. Sluit je mobiele apparaat, zoals een smartphone of USB-dongle, met een USB-kabel aan op de USB-poort van de router.
    2. Ga op je mobiele apparaat naar Settings en schakel USB Tethering in.
    3. Klik op het scherm INTERNET van het webbeheerpaneel in het gedeelte Tethering op **Connect**.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Tethering op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via USB-tethering](../../interface_guide/internet_tethering.md) voor meer informatie.

    **Opmerking**: Als de verbinding mislukt, controleer dan of je USB PD-adapter 9V/3A of 12V/2.5A ondersteunt. Bij onvoldoende vermogen kan de USB-poort het aangesloten apparaat mogelijk niet genoeg stroom leveren. Herhaal vervolgens de bovenstaande stappen of meld je aan bij het webbeheerpaneel om de status van de tetheringverbinding te controleren.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_cellular.jpg){class="glboxshadow"}

    Sluit een mobiele USB-modem aan op de USB-poort van Slate 7. Hiermee kun je de internetverbinding van de USB-modem delen met alle verbonden apparaten.

    Zodra de internetverbinding tot stand is gebracht, verschijnt in het gedeelte Cellular op de pagina INTERNET een groene stip. Raadpleeg [Verbinding maken met internet via een mobiel netwerk](../../interface_guide/internet_cellular.md) voor meer informatie.

---

De volgende gedeelten beschrijven elk menu in de linkernavigatiebalk van het webbeheerpaneel van Slate 7.

## Internet {#internet}

Ga links in het webbeheerpaneel naar **INTERNET**.

Deze pagina toont de status van de internetverbinding van je router, de Wi-Fi-status en het aantal verbonden apparaten. Je kunt ook maximaal vier methoden voor internettoegang configureren: Ethernet, Repeater, Tethering en Cellular, afhankelijk van je routermodel. Je kunt de Setup Wizard gebruiken om je te begeleiden bij het instellen van internettoegang. Raadpleeg [Internet](../../interface_guide/internet.md) voor meer informatie.

## Wireless {#wireless}

Ga links in het webbeheerpaneel naar **WIRELESS**.

Op de pagina Wireless kun je MLO Wi-Fi, Main Network, Guest Network en IoT Network configureren. Selecteer zowel 2.4 GHz als 5 GHz bij het maken van een MLO Wi-Fi-netwerk. Voor de Main-, Guest- en IoT-netwerken kun je elke band afzonderlijk configureren. Raadpleeg [Wireless](../../interface_guide/wireless.md) voor meer informatie.

## Mesh {#mesh}

Ga links in het webbeheerpaneel naar **MESH**.

Mesh is een functie op basis van de Wi-Fi EasyMesh™-standaard die de Wi-Fi-dekking in het hele huis uitbreidt en naadloos roamen mogelijk maakt. Als je meerdere GL.iNet-routers hebt, stel je er één in als hoofdrouter en de overige als mesh-nodes voor naadloos Wi-Fi-roamen in huis. Raadpleeg [Mesh](../../interface_guide/mesh.md) voor meer informatie.

## Clients {#clients}

Ga links in het webbeheerpaneel naar **CLIENTS**.

De pagina Clients toont informatie over verbonden apparaten. Voor elke client worden de naam, het IP- en MAC-adres, de download- en uploadsnelheid en het totale verkeer weergegeven. Je kunt de client ook blokkeren en andere handelingen uitvoeren. Raadpleeg [Clients](../../interface_guide/clients.md) voor meer informatie.

## Clouddiensten {#cloud-services}

Ga links in het webbeheerpaneel naar **CLOUD SERVICES**.

=== "GL.iNet Account"

    Met GL.iNet Account kun je je apparaten en clouddiensten verbinden en beheren. Je hebt naadloos toegang tot GoodCloud en de glinet App, voor een veilige en verbeterde ervaring. Zo kun je je netwerk altijd en overal eenvoudiger beheren. Raadpleeg [GL.iNet Account](../../interface_guide/glinet_account.md) voor meer informatie.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} biedt een eenvoudige manier om GL.iNet-routers op afstand te openen en beheren. Raadpleeg [GoodCloud](../../interface_guide/cloud.md) voor meer informatie.

=== "GoodPAS"

    GoodPAS is een netwerkfunctie voor naadloze externe toegang en apparaatbeheer. Het gebruikt het AmneziaWG-protocol met verkeersverhulling om de kans te verkleinen dat VPN-verbindingen worden gedetecteerd en onderschept. Met GoodPAS kun je veilige verbindingen tot stand brengen tussen een Main Node en een of meer Client Nodes. Slate 7 kan als Client Node verbinding maken met een Main Node. Als je een Main Node op je thuisnetwerk instelt, kunnen apparaten die op Slate 7 zijn aangesloten op afstand toegang krijgen tot je thuisnetwerk en internetverkeer via dat netwerk routeren. Raadpleeg [GoodPAS](../../interface_guide/goodpas.md) voor meer informatie.

## VPN {#vpn}

Ga links in het webbeheerpaneel naar **VPN**.

Een VPN (virtual private network) maakt een beveiligde, versleutelde verkeerstunnel tussen je apparaat en de VPN-server. Een VPN biedt extra privacy en beveiliging voor de VPN-client en geeft je toegang tot een extern netwerk aan de kant van de VPN-server.

Klik op de volgende tabbladen om meer te lezen over de VPN-functies op GL.iNet-routers.

=== "VPN Dashboard"

    Het VPN-dashboard toont verbindingsgegevens zoals routeringsregels, de verbonden server, verkeersstatistieken, het virtuele IP-adres van de client en het verbindingslogboek. Je kunt er ook geavanceerde instellingen configureren, zoals de VPN Kill Switch, IP-masquerading en MTU. Raadpleeg [VPN Dashboard](../../interface_guide/vpn_dashboard.md) voor meer informatie.

=== "VPN Client Profile"

    De pagina VPN Client Profile vereenvoudigt het beheer van VPN-clientverbindingen. Je kunt je aanmelden bij bepaalde geïntegreerde VPN-diensten en eenvoudig hun profielen downloaden voor een VPN-verbinding, of handmatig configuratiebestanden uploaden die je van de website van een andere VPN-aanbieder hebt geëxporteerd. Raadpleeg [VPN Client Profile](../../interface_guide/vpn_client_profile.md) voor meer informatie.

    - Raadpleeg [OpenVPN Client](../../interface_guide/openvpn_client.md) om je router als OpenVPN-client in te stellen.
    - Raadpleeg [WireGuard Client](../../interface_guide/wireguard_client.md) om je router als WireGuard-client in te stellen.

=== "OpenVPN Server"

    OpenVPN is een opensource VPN-protocol dat technieken voor virtuele privénetwerken gebruikt om veilige site-to-site- of punt-tot-puntverbindingen tot stand te brengen. Je kunt je router als OpenVPN-server instellen. Raadpleeg [OpenVPN Server](../../interface_guide/openvpn_server.md) voor meer informatie.

=== "WireGuard Server"

    WireGuard® is een eenvoudige, snelle en moderne VPN die geavanceerde cryptografie gebruikt. Het is bedoeld om sneller, eenvoudiger, lichter en nuttiger te zijn dan IPSec, zonder de complexiteit. Je kunt je router als WireGuard-server instellen. Raadpleeg [WireGuard Server](../../interface_guide/wireguard_server.md) voor meer informatie.

## Netwerk {#network}

Ga links in het webbeheerpaneel naar **NETWORK**.

=== "Multi-WAN"

    Multi-WAN is een netwerkfunctie waarmee je op je router meerdere internetverbindingen tegelijk kunt instellen, zoals Cellular, Repeater en Ethernet. Als de huidige internetverbinding uitvalt, schakelt de router automatisch over naar een andere internetverbinding. Dit zorgt voor soepele en ononderbroken internettoegang. Raadpleeg [Multi-WAN](../../interface_guide/multi-wan.md) voor meer informatie.

=== "Subnet"

    Op deze pagina kun je **Main Network**, **Guest Network**, **IoT Network** en aangepaste **VLAN Networks** centraal configureren en beheren. Je kunt meerdere subnetten maken en beheren om verschillende soorten apparaten of verkeer te isoleren. Raadpleeg [Subnet](../../interface_guide/subnet.md) voor meer informatie.

=== "Ethernet Port"

    Op de pagina Ethernet Port kun je de verbindingsstatus van elke poort bekijken, Ethernet-poortrollen (WAN/LAN) beheren en details zoals het MAC-adres en de onderhandelde snelheid bekijken. Je kunt ook fysieke poorten toewijzen aan subnetten die je hebt gemaakt. Raadpleeg [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md) voor meer informatie.

<br>

=== "DNS"

    Op de pagina DNS kun je aangepaste DNS-servers instellen, bescherming tegen DNS-rebindingaanvallen inschakelen, de DNS-instellingen van alle clients overschrijven en toestaan dat aangepaste DNS de VPN-DNS overschrijft. Je kunt DNS-servers gebruiken die automatisch van upstreamapparaten zijn verkregen of handmatig aangepaste DNS-servers opgeven. Raadpleeg [DNS](../../interface_guide/dns.md) voor meer informatie.

=== "IPv6"

    IPv6 (Internet Protocol version 6) is de nieuwste versie van het Internet Protocol en is ontwikkeld als opvolger van IPv4. Het biedt een veel grotere adresruimte en maakt daardoor een vrijwel onbeperkt aantal unieke IP-adressen mogelijk. Dit is noodzakelijk om het groeiende aantal apparaten met een internetverbinding te ondersteunen. Raadpleeg [IPV6](../../interface_guide/ipv6.md) voor meer informatie.

=== "IGMP Snooping"

    IGMP snooping is een techniek voor netwerkoptimalisatie die in Ethernet-switches wordt gebruikt om multicastverkeer te beheren en regelen. Raadpleeg [IGMP Snooping](../../interface_guide/igmp_snooping.md) voor meer informatie.

<br>

=== "Network Mode"

    Op de pagina Network Mode kun je de operationele rol van de router configureren voor verschillende netwerkimplementaties. Je kunt kiezen uit modi voor uiteenlopende situaties, van Wi-Fi-dekking thuis tot multi-link netwerken voor bedrijven. Elke modus schakelt specifieke routerfuncties in of uit om de prestaties te optimaliseren. Raadpleeg [Network Mode](../../interface_guide/network_mode.md) voor meer informatie.

=== "Drop-in Gateway"

    Drop-in Gateway breidt de functies van je hoofdrouter uit met AdGuard Home, versleutelde DNS en een VPN-client. Raadpleeg [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) voor meer informatie.

=== "Network Acceleration"

    Netwerkversnelling kan de CPU-belasting verlagen en het doorsturen van verkeerspakketten versnellen. Raadpleeg [Network Acceleration](../../interface_guide/network_acceleration.md) voor meer informatie.

## Flow Control {#flow-control}

Ga links in het webbeheerpaneel naar **FLOW CONTROL**.

=== "DPI Engine"

    DPI (Deep Packet Inspection) is een kernfunctie voor intelligent netwerkbeheer. DPI omzeilt de beperking van traditionele routers, die alleen bron- of bestemmingsadressen identificeren, analyseert de inhoud van gegevenspakketten grondig en identificeert door vergelijking met een kenmerkenbibliotheek nauwkeurig welke toepassingen en websites gebruikers openen. Hierdoor zijn fijnmazige verkeersclassificatie en -regeling mogelijk.
    
    De DPI-functie van GL.iNet is geïntegreerd met [Netify](https://www.netify.ai/){target="_blank"} en gebruikt een lichte ingebouwde plug-in voor efficiënte implementatie. Dankzij de online bijgewerkte kenmerkendatabase van Netify biedt de functie betrouwbaar beheer, waardoor netwerkregeling nauwkeuriger en efficiënter wordt. Raadpleeg [DPI Engine](../../interface_guide/dpi_engine.md) voor meer informatie.

=== "Data Statistics"

    Data Statistics biedt een intelligent verkeersdashboard dat netwerkgebruik per toepassing categoriseert en visualiseert. Hiermee kun je realtime en historisch verkeer bewaken voor beter inzicht in en beheer van het netwerk. Raadpleeg [Data Statistics](../../interface_guide/data_statistics.md) voor meer informatie.

=== "Content Filter"

    Content Filter biedt intelligente online beveiliging op basis van DPI-classificatie en blokkeert automatisch schadelijke of kwaadaardige websites om je netwerk schoon en veilig te houden. Raadpleeg [Content Filter](../../interface_guide/content_filter.md) voor meer informatie.

<br>

=== "QoS"

    QoS (Quality of Service) optimaliseert de bandbreedtetoewijzing door tijdens netwerkcongestie prioriteit te geven aan belangrijke activiteiten, zoals videogesprekken en gaming. Hierdoor neemt de latentie af en verbeteren de algemene netwerkprestaties. Dit geldt voor lokaal clientverkeer en verkeer in de VPN Client-tunnel, maar niet voor verkeer dat wordt ontvangen wanneer de router als VPN Server werkt. Raadpleeg [QoS](../../interface_guide/qos.md) voor meer informatie.

=== "SQM"

    SQM (Smart Queue Management) beheert het netwerkverkeer van je router op intelligente wijze om de latentie en 'bufferbloat' te beperken. Zo verlopen games en spraakoproepen soepeler. Raadpleeg [SQM](../../interface_guide/sqm.md) voor meer informatie.

=== "Parental Control"

    Met Parental Control kun je de onlineactiviteiten van je kinderen beheren met flexibele schema’s en inhoudsbeperkingen. Je kunt ongepaste apps en websites met één klik blokkeren of zo nodig handmatig domeinen invoeren. Raadpleeg [Parental Control](../../interface_guide/parental_control_v4.9.md) voor meer informatie.

## Security {#security}

Ga links in het webbeheerpaneel naar **SECURITY**.

=== "Port Forwarding"

    Met port forwarding kunnen externe servers en apparaten op internet toegang krijgen tot apparaten in een privénetwerk. Raadpleeg [Port Forwarding](../../interface_guide/port_forwarding.md) voor meer informatie.

=== "ACL"

    Met ACL, een afkorting van Access Control List, kun je regels maken om netwerkverkeer te beheren op basis van verbindingsprotocollen, apparaatadressen en poorten. De regels bepalen of netwerktoegang wordt toegestaan of geblokkeerd. Als meerdere ACL-regels conflicteren, past het systeem de regel met de hoogste prioriteit toe. Raadpleeg [ACL](../../interface_guide/acl.md) voor meer informatie.

=== "Admin Access"

    Met Admin Access kun je verschillende beveiligingsinstellingen configureren om je netwerk en router tegen onbevoegde toegang te beschermen. De pagina bevat de volgende opties:

    * Local Access Control: beheer en beperk de toegang tot de routerinterface vanaf apparaten die met je lokale netwerk zijn verbonden.
    * Remote Access Control: configureer en beperk toegang tot de routerinterface vanaf externe locaties via internet om de beveiliging tegen bedreigingen van buitenaf te verbeteren.
    * Open Ports on Router: bepaal welke poorten op de router geopend zijn om mogelijke kwetsbaarheden en onbevoegde toegang te beperken.

    Raadpleeg [Admin Access](../../interface_guide/admin_access.md) voor meer informatie.

=== "NAT Mode"

    Op de pagina NAT Mode kun je de functies Full Cone NAT en SIP ALG in- of uitschakelen. Raadpleeg [NAT Mode](../../interface_guide/nat_settings.md) voor meer informatie.

## Toepassingen {#applications}

Ga links in het webbeheerpaneel naar **APPLICATIONS**.

=== "Plug-ins"

    Een plug-in is een softwareonderdeel dat specifieke functies of mogelijkheden aan een bestaand computerprogramma toevoegt, zodat de mogelijkheden van het programma kunnen worden aangepast en uitgebreid. Raadpleeg [Plug-ins](../../interface_guide/plugins.md) voor meer informatie.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) detecteert en actualiseert automatisch en in realtime het IP-adres dat aan een domein is gekoppeld. Het koppelt een domeinnaam aan het dynamische openbare IP-adres van je router, zodat je zonder statisch IP-adres op afstand toegang hebt tot je netwerk. Raadpleeg [Dynamic DNS](../../interface_guide/ddns.md) voor meer informatie.

=== "Network Storage"

    Netwerkopslag is een centrale oplossing voor gegevensopslag waarmee meerdere gebruikers en apparaten via een netwerk bestanden kunnen openen en delen. Raadpleeg [Network Storage](../../interface_guide/network_storage.md) voor meer informatie.

<br>

=== "AdGuard Home"

    AdGuard Home blokkeert advertenties en trackers in het hele netwerk. De toepassing werkt als DNS-server en filtert ongewenste inhoud op alle apparaten die met een thuisnetwerk zijn verbonden. Raadpleeg [AdGuard Home](../../interface_guide/adguardhome.md) voor meer informatie.

=== "Tailscale"

    Tailscale is een VPN-dienst waarmee je overal toegang hebt tot je apparaten en toepassingen. Raadpleeg [Tailscale](../../interface_guide/tailscale.md) voor meer informatie.

=== "ZeroTier"

    ZeroTier is een softwaregedefinieerde netwerkoplossing waarmee gebruikers via internet beveiligde virtuele netwerken kunnen maken en apparaten kunnen verbinden alsof ze zich in hetzelfde lokale netwerk bevinden. Raadpleeg [ZeroTier](../../interface_guide/zerotier.md) voor meer informatie.

=== "Tor"

    Tor, een afkorting van The Onion Router, is een privacygericht netwerk dat anonieme communicatie via internet mogelijk maakt. Internetverkeer wordt via een reeks door vrijwilligers beheerde servers (nodes) geleid om de locatie en het gebruik van de gebruiker te verhullen. Hierdoor zijn online activiteiten moeilijk te traceren. Raadpleeg [Tor](../../interface_guide/tor.md) voor meer informatie.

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

=== "Admin Password"

    Op de pagina Admin Password kun je het wachtwoord voor de beheerinterface van de router beheren, zodat alleen bevoegde gebruikers instellingen kunnen wijzigen. Raadpleeg [Admin Password](../../interface_guide/admin_password.md) voor meer informatie.

=== "Upgrade"

    De pagina Upgrade wordt gebruikt om de firmware van je router bij te werken naar de nieuwste versie, voor betere prestaties en beveiliging en nieuwe functies. Deze pagina biedt twee opties voor upgrades:

    * Firmware Online Upgrade: controleer automatisch op de server van de fabrikant of de nieuwste firmwareversie beschikbaar is. Als deze online beschikbaar is, kun je de nieuwste versie installeren.
    * Firmware Local Upgrade: upload handmatig een firmwarebestand vanaf je computer om de router bij te werken. Zo bepaal je zelf de versie en het moment van de upgrade.

    Met deze opties houd je je router bijgewerkt met de nieuwste verbeteringen en correcties. Raadpleeg [Upgrade](../../interface_guide/upgrade.md) voor meer informatie.

<br>

=== "Scheduled Tasks"

    Op de pagina Scheduled Tasks kun je verschillende routerfuncties volgens een vooraf ingesteld schema automatiseren. Dit verhoogt het gemak en de efficiëntie. De belangrijkste functies op deze pagina zijn:

    * LED Display Schedule: stel een schema in om de leds van de router automatisch in of uit te schakelen en zo lichtvervuiling op bepaalde tijden te beperken.
    * Schedule Reboot: configureer de router om met ingestelde intervallen automatisch opnieuw op te starten. Dit helpt optimale prestaties en stabiliteit te behouden.
    * Wi-Fi Status Schedule: stel een schema in om de 5GHz / 2.4GHz / MLO-Wi-Fi-band te beheren en zo de beschikbaarheid van het netwerk en het energieverbruik beter te regelen.
    
    Met deze planningsopties heb je meer controle over de werking van je router en kun je deze afstemmen op je specifieke behoeften en voorkeuren. Raadpleeg [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) voor meer informatie.

=== "Display Management"

    De pagina Display Management biedt een volledig pakket functies om het touchscreen en de bijbehorende instellingen te beheren.
    
    - Function Management: beheer welke functies op het touchscreen worden weergegeven en pas het scherm aan je behoeften aan.
    - Lock Screen: pas de instellingen van het vergrendelscherm aan. Je kunt de achtergrond en het activeringsscherm instellen.
    - Brightness: pas de helderheid van het touchscreen aan. Gebruik de schuifregelaar of voer een niveau van 1 tot 10 in dat bij de lichtomstandigheden past.
    - Auto Lock: stel in na hoeveel tijd zonder activiteit het scherm automatisch wordt vergrendeld. Het bereik is 1 tot 30 minuten.
    - Screen Always On: schakel deze optie in of uit om te bepalen of het touchscreen continu aan blijft of na inactiviteit wordt uitgeschakeld.
    - Enable Screen Passcode: voeg extra beveiliging toe door een toegangscode voor het touchscreen in te schakelen.

    Raadpleeg [Display Management](../../interface_guide/display_management.md) voor meer informatie.

=== "Time Zone"

    Op de pagina Time Zone kun je de juiste tijdzone voor je router instellen. Hierdoor krijgen alle geplande taken, logboeken en systeemgebeurtenissen een nauwkeurig tijdstempel op basis van je lokale tijd. Deze instelling is essentieel voor nauwkeurige registraties en een correcte uitvoering van tijdgebonden configuraties. Raadpleeg [Time Zone](../../interface_guide/time_zone.md) voor meer informatie.

<br>

=== "Toggle Button Settings"

    Op de pagina Toggle Button Settings kun je de fysieke schakelaarknop van je router configureren en er specifieke functies aan toewijzen voor snelle toegang en bediening. De functie biedt handige snelkoppelingen voor veelvoorkomende taken en instellingen en vereenvoudigt het routerbeheer. Raadpleeg [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) voor meer informatie.

=== "Reset Firmware"

    Op de pagina Reset Firmware kun je de huidige firmwareversie van je router terugzetten naar de standaardinstellingen. Alle aangepaste configuraties worden daarbij gewist. Dit proces herstelt de standaardinstellingen van de firmwareversie die momenteel is geïnstalleerd. Dit kan nuttig zijn om aanhoudende problemen op te lossen of opnieuw te beginnen met de standaardconfiguratie van de huidige firmware. Raadpleeg [Reset Firmware](../../interface_guide/reset_firmware.md) voor meer informatie.

=== "Log"

    De pagina Log biedt toegang tot verschillende logboeken waarin activiteiten en gebeurtenissen van de router worden vastgelegd. Deze helpen bij probleemoplossing en prestatiebewaking. De pagina bevat:

    * System Log: uitgebreide logboeken van gebeurtenissen en activiteiten op systeemniveau.
    * Kernel Log: logboeken van activiteiten en gebeurtenissen van de kernel.
    * Crash Log: registraties van systeemcrashes en fouten die nuttig zijn bij de diagnose van kritieke problemen.
    * Cloud Log: logboeken van interacties en activiteiten met betrekking tot de GoodCloud-diensten die in de router zijn geïntegreerd.
    * Nginx Log: logboeken van de Nginx-webserver, als deze door de router wordt gebruikt, met gegevens over webverkeer en serveractiviteiten.
    
    Daarnaast bevat de pagina de knop Export Log, waarmee je alle verzamelde logboeken kunt exporteren voor analyse door technische ondersteuning. Deze functie is zeer waardevol voor het vaststellen van complexe problemen en het verkrijgen van professionele hulp. Raadpleeg [Log](../../interface_guide/log.md) voor meer informatie.

=== "Advanced Settings"

    De pagina Advanced Settings biedt via de OpenWrt LuCI-interface toegang tot geavanceerde configuratieopties. Ervaren gebruikers kunnen hiermee de instellingen en functies van hun router nauwkeurig aanpassen buiten de mogelijkheden van de basisinterface. Dit omvat uitgebreide netwerkconfiguraties, firewallinstellingen en andere geavanceerde systeemaanpassingen. Raadpleeg [Advanced Settings](../../interface_guide/advanced_settings.md) voor meer informatie.
