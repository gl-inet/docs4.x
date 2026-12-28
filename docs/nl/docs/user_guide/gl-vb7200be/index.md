# Gebruikershandleiding Velica 7 Mesh Hub (GL-VB7200BE) {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## Productoverzicht {#product-overview}

De Velica 7 Mesh Hub (GL-VB7200BE) is een dualband Wi-Fi 7-router die als hoofdrouter van het Velica 7 Mesh System dient. De hub biedt een gecombineerde Wi-Fi-snelheid tot 7.2 Gbps en heeft vijf 2.5GbE-Ethernet-poorten, een USB 3.0-poort en een touchscreen van 1.47 inch. Op het touchscreen kun je de netwerkstatus controleren en de basisinstellingen van het mesh-netwerk beheren. Gebruik de hub zelfstandig of koppel deze aan Velica 7 Mesh Nodes om de Wi-Fi-dekking te vergroten. Kies afhankelijk van je thuissituatie voor bekabelde of draadloze backhaul.

![Aansluitingen van de GL-VB7200BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## Touchscreen {#touchscreen}

Scrol of veeg horizontaal om de verschillende schermen van het touchscreen te bekijken.

<div class="gl-touchscreen-gallery" role="region" aria-label="Weergaven van het touchscreen" tabindex="0" markdown="1">

<figure markdown="1">

![Opstarten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>Opstarten</figcaption>
</figure>

<figure markdown="1">

![Taal kiezen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>Kies je taal</figcaption>
</figure>

<figure markdown="1">

![Apparaat verbinden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Verbind een apparaat via Wi-Fi of een Ethernet-kabel met de hub om de eerste installatie te voltooien.</figcaption>
</figure>

<figure markdown="1">

![Internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>Status van de vier internetverbindingen</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>Het aantal nodes dat met deze hub is verbonden. Tik op <strong>Scan Nodes</strong> om naar mesh-nodes in de buurt te zoeken.</figcaption>
</figure>

<figure markdown="1">

![Snelheidstest](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>Voer de snelheidstest uit om de download- en uploadsnelheid, ping en bufferbloat te controleren.</figcaption>
</figure>

<figure markdown="1">

![Netwerkkwaliteit](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Schakel Network Quality in om netwerklatentie, DNS en pakketverlies in realtime te bewaken.</figcaption>
</figure>

<figure markdown="1">

![Meer instellingen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Beheer andere instellingen, waaronder die voor Wi-Fi, clients, VPN en poorten.</figcaption>
</figure>

<figure markdown="1">

![Scherm vergrendelen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>Veeg vanaf de bovenrand van het scherm omlaag om de helderheid aan te passen of het scherm te vergrendelen.</figcaption>
</figure>

<figure markdown="1">

![Scherm na slaapstand](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>Als het scherm uit de slaapstand komt, zie je standaard de dag van de week, de datum en de tijd. Je kunt deze weergave aanpassen in het webbeheerpaneel.</figcaption>
</figure>

<figure markdown="1">

![Netwerk herstellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption>Houd de knop <strong>Reset</strong> 4 seconden ingedrukt en laat deze vervolgens los om je netwerk te herstellen. Schakel de hub tijdens het herstel niet uit.</figcaption>
</figure>

<figure markdown="1">

![Fabrieksinstellingen herstellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption>Houd de knop <strong>Reset</strong> 10 seconden ingedrukt en laat deze vervolgens los om de fabrieksinstellingen van de hub te herstellen. Schakel de hub tijdens het herstel niet uit.</figcaption>
</figure>

</div>

## Velica 7 Hub instellen {#how-to-set-up-velica-7-hub}

Kies de instructies die bij de inhoud van je verpakking passen.

- **Eén Velica 7 Mesh Hub** – Volg de stappen in [Eén hub instellen](#set-up-a-single-hub).
- **Velica 7 Mesh System** – Volg voor de set met één GL-VB7200BE-hub en twee GL-VB3600BE-nodes de stappen in [Het mesh-systeem instellen](#set-up-the-mesh-system).

### Eén hub instellen {#set-up-a-single-hub}

1. Sluit de Velica 7 Mesh Hub aan op je internetaansluiting en schakel de hub vervolgens in.

    Gebruik je een modem, koppel dan de voedingsadapter van het modem los en wacht 1 tot 2 minuten. Sluit het modem weer aan op de voeding en wacht ongeveer 2 minuten tot het is opgestart.

    Verbind de LAN-poort van het modem via een Ethernet-kabel met de standaard **WAN**-poort van de hub. Als je internetverbinding via een Ethernet-wandaansluiting loopt, verbind je die aansluiting rechtstreeks met de standaard WAN-poort van de hub.

    Schakel de hub vervolgens in met de meegeleverde voedingsadapter van 12V/3A.

    ![Modem aansluiten en hub inschakelen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. Verbind een apparaat (bijvoorbeeld een computer, laptop of smartphone) op een van de volgende manieren met de hub. Je kunt ook de instructies op het touchscreen van de hub volgen om je apparaat te verbinden.

    - **Ethernet** – Sluit je apparaat met een Ethernet-kabel aan op een LAN-poort van de hub.<br>
        ![Client verbinden via Ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Wi-Fi via QR-code** – Scan de QR-code op het label aan de onderkant van de hub en tik op **Join** wanneer daarom wordt gevraagd.<br>
        ![Client verbinden via QR-code](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Handmatig verbinden via Wi-Fi** – Zoek het standaard Wi-Fi-netwerk in de lijst met Wi-Fi-netwerken op je apparaat. Maak verbinding met het Wi-Fi-wachtwoord op het label aan de onderkant van de hub. Op dat label staat ook de exacte netwerknaam van de hub.<br>
        ![Client handmatig verbinden via Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. Open op het verbonden apparaat een webbrowser en voer [http://192.168.8.1](http://192.168.8.1){target="_blank"} in de adresbalk in om het webbeheerpaneel te openen.

    Kies rechtsboven je voorkeurstaal en maak een beheerderswachtwoord aan.

    ![Beheerderswachtwoord](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    Stel vervolgens je Wi-Fi-netwerken in en voltooi de eerste installatie.

    ![Wi-Fi instellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    Je kunt ook de [GL.iNet-app](https://www.gl-inet.com/app/){target="_blank"} installeren. Verbind je telefoon met het Wi-Fi-netwerk van de hub en meld je aan bij je account. Voeg een nieuw apparaat toe en volg de installatie-instructies in de app.

4. Controleer de internetverbinding.

    Open een website op het verbonden apparaat om te controleren of je internettoegang hebt. Je kunt de verbindingsstatus ook controleren op het touchscreen van de hub of in het webbeheerpaneel.

    Als er geen verbinding tot stand komt, controleer dan het modem en de Ethernet-kabel. Controleer vervolgens de verbindingsinstellingen op de pagina INTERNET in het webbeheerpaneel. Zie [Een Ethernet-verbinding instellen](../../interface_guide/internet_ethernet.md) voor meer informatie.

5. (Optioneel) Gebruik je liever een andere internetverbinding, zoals een repeater, tethering of een mobiele verbinding, volg dan de bijbehorende instructies hieronder.

    - [Een repeaterverbinding instellen](../../interface_guide/internet_repeater.md)

    - [Tethering instellen](../../interface_guide/internet_tethering.md)

    - [Een mobiele verbinding instellen](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Het mesh-systeem instellen {#set-up-the-mesh-system}

Het Velica 7 Mesh System bevat **één GL-VB7200BE-hub en twee GL-VB3600BE-nodes**. De drie apparaten zijn in de fabriek al gekoppeld, zodat de meegeleverde nodes automatisch verbinding kunnen maken met de hub.

1. Volg eerst de stappen in [Eén hub instellen](#set-up-a-single-hub) om de eerste installatie van de hub te voltooien. Controleer of de hub online is voordat je de nodes inschakelt.

2. Kies het type backhaul dat bij je opstelling past.

    - **Draadloze backhaul** (aanbevolen) – Je hebt geen Ethernet-kabel nodig. Plaats elke node binnen het Wi-Fi-bereik van de hub op een plek waar je extra dekking nodig hebt.

    - **Bekabelde backhaul** (optioneel) – Verbind een LAN-poort van de hub via een kabel van categorie Cat6/Cat6A of hoger met een van de twee Ethernet-poorten van een node. Gebruik je een Ethernet-wandaansluiting, controleer dan of deze is aangesloten op het LAN van de hub.

3. Schakel elke node in met de bijbehorende USB-C-voedingsadapter van 5V/3A.

    De nodes maken automatisch verbinding met het mesh-netwerk en nemen de Wi-Fi-naam en het wachtwoord van de hub over. Controleer op het touchscreen van de hub of op de pagina MESH in het webbeheerpaneel van de hub of beide nodes online zijn.

4. Verbind je apparaten via Wi-Fi of Ethernet-kabels met het mesh-systeem. Je kunt het Wi-Fi 7-mesh-netwerk nu in het hele huis gebruiken.

## Aanmelden bij het webbeheerpaneel {#log-in-to-web-admin-panel}

Meld je aan bij het webbeheerpaneel van de Velica 7 om meer instellingen te beheren.

Verbind eerst een apparaat (bijvoorbeeld een computer, laptop of smartphone) via Wi-Fi of een Ethernet-kabel met het mesh-netwerk van de Velica 7.

Open vervolgens een webbrowser en voer `192.168.8.1` in de adresbalk in om de aanmeldpagina te openen. Voer je beheerderswachtwoord in om je aan te melden bij het webbeheerpaneel van de Velica 7.

In de volgende gedeelten lees je wat je in elk menu in de linkernavigatiebalk van het webbeheerpaneel kunt doen.

## Internet {#internet}

Ga links in het webbeheerpaneel naar **INTERNET**.

Op deze pagina zie je de status van de internetverbinding en Wi-Fi van de router en het aantal verbonden apparaten. Afhankelijk van je routermodel kun je maximaal vier soorten internetverbindingen instellen via Ethernet, een repeater, tethering en een mobiel netwerk. Je kunt de installatiewizard gebruiken om de internettoegang stap voor stap te configureren. Zie voor meer informatie [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Ga links in het webbeheerpaneel naar **DNS**.

DNS (Domain Name System) zet domeinnamen om in IP-adressen zodat apparaten bronnen op internet kunnen bereiken. De router stuurt DNS-aanvragen van verbonden apparaten door naar een upstream DNS-resolver, geeft de resultaten terug en kan deze lokaal in de cache opslaan.

Op deze pagina kun je de DNS-servers gebruiken die het upstream netwerk automatisch toewijst of zelf DNS-servers opgeven. Je kunt ook DNS-opties configureren en statische hostvermeldingen toevoegen. Zie voor meer informatie [DNS](../../interface_guide/dns_v4.11.md).

## Wireless {#wireless}

Ga links in het webbeheerpaneel naar **WIRELESS**.

Op deze pagina kun je MLO-Wi-Fi, het hoofdnetwerk, het gastnetwerk en het IoT-netwerk instellen. Selecteer bij het maken van een MLO-Wi-Fi-netwerk zowel 2.4 GHz als 5 GHz. Voor het hoofdnetwerk, het gastnetwerk en het IoT-netwerk kun je elke band afzonderlijk configureren. Zie voor meer informatie [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Ga links in het webbeheerpaneel naar **MESH**.

Mesh is gebaseerd op de Wi-Fi EasyMesh™-standaard en vergroot de Wi-Fi-dekking in het hele huis met naadloos roamen. De twee meegeleverde nodes van het Velica 7 Mesh System zijn in de fabriek al aan de hub gekoppeld en maken automatisch verbinding tijdens het [instellen van het mesh-systeem](#set-up-the-mesh-system). Zie [Mesh](../../interface_guide/mesh.md#manage-nodes) voor algemene informatie over het beheer van nodes.

## Clients {#clients}

Ga links in het webbeheerpaneel naar **CLIENTS**.

Op deze pagina zie je informatie over verbonden apparaten. Voor elke client zie je de naam, het IP- en MAC-adres, de download- en uploadsnelheid en het totale dataverkeer. Je kunt de client ook blokkeren of andere acties uitvoeren. Zie voor meer informatie [Clients](../../interface_guide/clients.md).

## Clouddiensten {#cloud-services}

Ga links in het webbeheerpaneel naar **CLOUD SERVICES**.

=== "GL.iNet Account"

    Met GL.iNet Account kun je je apparaten en clouddiensten verbinden en beheren. Je hebt naadloos toegang tot GoodCloud en de glinet App, voor een veilige en verbeterde ervaring. Zo kun je je netwerk altijd en overal eenvoudiger beheren. Zie voor meer informatie [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    De dienst [GoodCloud](https://www.goodcloud.xyz){target="_blank"} van GL.iNet biedt een eenvoudige manier om GL.iNet-routers op afstand te openen en beheren. Zie voor meer informatie [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS is een geavanceerde netwerkfunctie voor naadloze externe toegang en apparaatbeheer. GoodPAS is speciaal ontwikkeld voor integratie met GL.iNet-routers en gebruikt het AmneziaWG-protocol met ingebouwde verkeersobfuscatie voor veilige en stabiele verbindingen. Met GoodPAS heb je op afstand toegang tot je thuisnetwerk. Wanneer je thuisrouter als GoodPAS exit node werkt, gebruikt internetverkeer dat via GoodPAS wordt verzonden het openbare WAN-IP-adres van die router. Zie voor meer informatie [GoodPAS](../../interface_guide/goodpas.md).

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

    OpenVPN is een opensource VPN-protocol dat technieken voor virtuele privénetwerken gebruikt om veilige site-to-site- of punt-tot-puntverbindingen tot stand te brengen.

    Velica 7 Mesh Hub en andere GL.iNet-routers ondersteunen het OpenVPN-protocol en kunnen als OpenVPN-server worden ingesteld. Raadpleeg [OpenVPN Server](../../interface_guide/openvpn_server.md) voor meer informatie.

=== "WireGuard Server"

    WireGuard® is een eenvoudige, snelle en moderne VPN die geavanceerde cryptografie gebruikt. Het is bedoeld om sneller, eenvoudiger, lichter en nuttiger te zijn dan IPSec, zonder de complexiteit.

    Velica 7 Mesh Hub en andere GL.iNet-routers ondersteunen het WireGuard-protocol en kunnen als WireGuard-server worden ingesteld. Raadpleeg [WireGuard Server](../../interface_guide/wireguard_server.md) voor meer informatie.

## Netwerk {#network}

Ga links in het webbeheerpaneel naar **NETWORK**.

=== "Multi-WAN"

    Met Multi-WAN kun je meerdere internetverbindingen instellen, bijvoorbeeld via Ethernet, een repeater, USB-tethering en een mobiel netwerk. In de failovermodus schakelt de router bij uitval van de actieve verbinding over op een andere beschikbare verbinding. In de modus Load Balance kun je meerdere verbindingen tegelijk gebruiken om de bandbreedte en de totale doorvoersnelheid te verhogen. Zie voor meer informatie [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Een LAN (Local Area Network) verbindt apparaten binnen een beperkt gebied, zoals een woning of kantoor. Door de snelle gegevensoverdracht en het delen van bronnen kunnen apparaten efficiënt met elkaar communiceren.

    De LAN-pagina biedt centraal beheer en centrale configuratie van het hoofdnetwerk, gastnetwerk, IoT-netwerk en aangepaste VLAN-netwerken. Je kunt meerdere subnetten maken en beheren om verschillende soorten apparaten of verkeer van elkaar te isoleren. Zie voor meer informatie [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    Op deze pagina kun je de verbindingsstatus van elke interface bekijken, de poortrol van Ethernet-poorten (WAN of LAN) beheren en poortgegevens zoals het MAC-adres, de onderhandelde snelheid en de huidige verbindingsstatus bekijken. Je kunt ook fysieke interfaces toewijzen aan subnetten die je hebt gemaakt. Zie voor meer informatie [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6 (Internet Protocol version 6) is de nieuwste versie van het Internet Protocol en is ontwikkeld als opvolger van IPv4. Het biedt een veel grotere adresruimte en maakt daardoor een vrijwel onbeperkt aantal unieke IP-adressen mogelijk. Dit is noodzakelijk om het groeiende aantal apparaten met een internetverbinding te ondersteunen. Zie voor meer informatie [IPv6](../../interface_guide/ipv6.md).

---

=== "IGMP Snooping"

    IGMP snooping is een techniek voor netwerkoptimalisatie die in Ethernet-switches wordt gebruikt om multicastverkeer te beheren en regelen. Zie voor meer informatie [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    De netwerkmodus bepaalt welke rol en functies een router binnen de netwerkopstelling heeft. Veelgebruikte modi zijn Router, Extender en Access Point. Zie voor meer informatie [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Met Drop-in Gateway kun je de mogelijkheden van een bestaande hoofdrouter uitbreiden zonder deze te vervangen of opnieuw te configureren. Door een GL.iNet-router als Drop-in Gateway in te stellen, voeg je geavanceerde functies zoals AdGuard Home, VPN en versleutelde DNS toe aan je bestaande netwerk.

    Volg de onderstaande handleidingen om Drop-in Gateway in te stellen.

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [Een drop-in gateway instellen](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    Netwerkversnelling kan de CPU-belasting verlagen en het doorsturen van pakketten versnellen. Zie voor meer informatie [Network Acceleration](../../interface_guide/network_acceleration.md).

## Flow Control {#flow-control}

Ga links in het webbeheerpaneel naar **FLOW CONTROL**.

=== "Network Quality"

    Het dashboard Network Quality bewaakt de kwaliteit van je internetverbinding in realtime. Het beoordeelt de reactiesnelheid, latentie en DNS-prestaties en detecteert verbindingsonderbrekingen en pakketverlies. Met deze meetwaarden kun je netwerkinstabiliteit en verbindingsproblemen opsporen die alleen bandbreedtetests mogelijk niet aantonen. Zie voor meer informatie [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Data Statistics biedt een intelligent verkeersdashboard dat netwerkgebruik per toepassing categoriseert en visualiseert. Hiermee kun je realtime en historisch verkeer bewaken voor beter inzicht in en beheer van het netwerk. Zie voor meer informatie [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter biedt intelligente online beveiliging op basis van DPI-classificatie en blokkeert automatisch schadelijke of kwaadaardige websites om je netwerk schoon en veilig te houden. Zie voor meer informatie [Content Filter](../../interface_guide/content_filter.md).

---

=== "QoS"

    QoS (Quality of Service) optimaliseert de bandbreedtetoewijzing door tijdens netwerkcongestie prioriteit te geven aan belangrijke activiteiten, zoals videogesprekken en gaming. Hierdoor neemt de latentie af en verbeteren de algemene netwerkprestaties. Dit geldt voor lokaal clientverkeer en verkeer in de tunnel van de VPN-client, maar niet voor verkeer dat wordt ontvangen wanneer de router als VPN-server werkt. Zie voor meer informatie [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) beheert het netwerkverkeer van je router op intelligente wijze om de latentie en 'bufferbloat' te beperken. Zo verlopen games en spraakoproepen soepeler. Zie voor meer informatie [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Met Parental Control kun je de onlineactiviteiten van je kinderen beheren met flexibele schema’s en inhoudsbeperkingen. Je kunt ongepaste apps en websites met één klik blokkeren of zo nodig handmatig domeinen invoeren. Raadpleeg [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Security {#security}

Ga links in het webbeheerpaneel naar **SECURITY**.

=== "Security Scan"

    Security Scan voert een beveiligingscontrole op je router uit. De functie beoordeelt de beveiligingsinstellingen en geeft een beveiligingsscore, risicowaarschuwingen en suggesties voor optimalisatie. Je kunt de configuratie aanpassen op basis van de scanresultaten om de beveiliging van je router te verbeteren. Zie voor meer informatie [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    Met ACL, een afkorting van Access Control List, kun je regels maken om netwerkverkeer te beheren op basis van verbindingsprotocollen, apparaatadressen en poorten. De regels bepalen of netwerktoegang wordt toegestaan of geblokkeerd. Als meerdere ACL-regels conflicteren, past het systeem de regel met de hoogste prioriteit toe. Zie voor meer informatie [ACL](../../interface_guide/acl.md).

=== "Port Forwarding"

    Met port forwarding kunnen externe servers en apparaten op internet toegang krijgen tot apparaten in een privénetwerk. Zie voor meer informatie [Port Forwarding](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    UPnP (Universal Plug and Play) stelt compatibele LAN-apparaten en toepassingen in staat om automatisch poorttoewijzingen op GL.iNet-routers aan te vragen. Deze toewijzingen sturen inkomend WAN-verkeer door naar opgegeven LAN-IP-adressen en poorten, zodat externe clients verbinding kunnen maken met lokale diensten zonder handmatig ingestelde portforwardingregels. Zie voor meer informatie [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Met Admin Access kun je verschillende beveiligingsinstellingen configureren om je netwerk en router tegen onbevoegde toegang te beschermen. De pagina bevat de volgende opties:

    * Local Access Control – Beheer en beperk de toegang tot de routerinterface vanaf apparaten die met je lokale netwerk zijn verbonden.
    * Remote Access Control – Configureer en beperk toegang tot de routerinterface vanaf externe locaties via internet om de beveiliging tegen bedreigingen van buitenaf te verbeteren.
    * Open Ports on Router – Bepaal welke poorten op de router geopend zijn om mogelijke kwetsbaarheden en onbevoegde toegang te beperken.

    Raadpleeg [Admin Access](../../interface_guide/admin_access.md) voor meer informatie.

=== "NAT Mode"

    Op de pagina NAT Mode kun je Full Cone NAT en SIP ALG (Application Layer Gateway) in- of uitschakelen. Zie voor meer informatie [NAT Mode](../../interface_guide/nat_settings.md).

## Toepassingen {#applications}

Ga links in het webbeheerpaneel naar **APPLICATIONS**.

=== "Plug-ins"

    Een plug-in is een softwareonderdeel dat specifieke functies of mogelijkheden aan een bestaand computerprogramma toevoegt, zodat de mogelijkheden van het programma kunnen worden aangepast en uitgebreid. Zie voor meer informatie [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamische DNS (DDNS) koppelt een domeinnaam aan het wisselende openbare IP-adres van de router. Voor externe toegang heb je een openbaar IP-adres en een ingeschakeld protocol voor externe toegang nodig. Zie voor meer informatie [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Netwerkopslag is een centrale oplossing voor gegevensopslag waarmee meerdere gebruikers en apparaten via een netwerk bestanden kunnen openen en delen. Zie voor meer informatie [Network Storage](../../interface_guide/network_storage.md).

---

=== "AdGuard Home"

    AdGuard Home blokkeert advertenties en trackers in het hele netwerk. De toepassing werkt als DNS-server en filtert ongewenste inhoud op alle apparaten die met een thuisnetwerk zijn verbonden. Zie voor meer informatie [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale is een VPN-dienst waarmee je overal toegang hebt tot je apparaten en toepassingen. Zie voor meer informatie [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier is een softwaregedefinieerde netwerkoplossing waarmee gebruikers via internet beveiligde virtuele netwerken kunnen maken en apparaten kunnen verbinden alsof ze zich in hetzelfde lokale netwerk bevinden. Zie voor meer informatie [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Met Tor (The Onion Router) kan je router het uitgaande TCP-verkeer van verbonden apparaten naar internet automatisch via het Tor-netwerk leiden. Je hoeft geen proxy in te stellen op afzonderlijke apparaten. Openbare websites die je via Tor bezoekt, zien het IP-adres van de Tor-exitnode in plaats van je openbare IP-adres. Zie voor meer informatie [Tor](../../interface_guide/tor.md).

## Systeem {#system}

Ga links in het webbeheerpaneel naar **SYSTEM**.

=== "Overview"

    De pagina Overview biedt een uitgebreid overzicht van de huidige status en prestatiegegevens van je router. Op deze pagina kun je het volgende bekijken:

    * CPU Average Load – Bewaak de gemiddelde belasting van de CPU van je router om de prestaties te beoordelen en mogelijke knelpunten op te sporen.
    * Memory Usage – Controleer hoeveel geheugen van je router in gebruik is om het beheer van bronnen te ondersteunen.
    * Flash Usage – Bekijk het gebruik van de flashopslag van de router en controleer of er voldoende ruimte is voor firmware en configuratiegegevens.
    * Device Info – Bekijk uitgebreide systeeminformatie over je router, waaronder uptime, hostnaam, model, architectuur, OpenWrt-versie, kernelversie, apparaat-ID, MAC-adres van het apparaat en serienummer van het apparaat.
    * External Storage – Controleer de status van externe opslagapparaten die op de router zijn aangesloten, zoals USB-stations of TF-kaarten.

    Met deze informatie en functies kun je de werking van je router beheren en bewaken. Zie voor meer informatie [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Op de pagina Admin Password kun je het wachtwoord voor de beheerinterface van de router beheren, zodat alleen bevoegde gebruikers instellingen kunnen wijzigen. Zie voor meer informatie [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Op de pagina Upgrade kun je de firmware van de router bijwerken naar de nieuwste versie voor betere prestaties, extra beveiliging en nieuwe functies.

    * Firmware Online Upgrade – De router controleert automatisch op de server van de fabrikant of er een nieuwe firmwareversie beschikbaar is. Als die online beschikbaar is, kun je deze installeren.
    * Firmware Local Upgrade – Upload handmatig een firmwarebestand vanaf je computer om de router bij te werken. Zo bepaal je zelf de versie en het moment van de upgrade.
    * DPI Online Upgrade – De router controleert op updates voor de DPI-engine en de bijbehorende handtekeningendatabase en werkt beide bij. Hierdoor kunnen Data Statistics, Content Filter en andere DPI-functies verkeer nauwkeurig herkennen.

    Raadpleeg [Upgrade](../../interface_guide/upgrade.md) voor meer informatie.

---

=== "Scheduled Tasks"

    Op de pagina Scheduled Tasks kun je verschillende routerfuncties volgens een vooraf ingesteld schema automatiseren. Hieronder vind je de belangrijkste functies.

    * LCD Display Schedule – Stel een schema in om het lcd-scherm van de router automatisch in of uit te schakelen en zo op bepaalde tijden lichtvervuiling te beperken.
    * Schedule Reboot – Configureer de router om met ingestelde intervallen automatisch opnieuw op te starten. Dit helpt optimale prestaties en stabiliteit te behouden.
    * Wi-Fi Status Schedule – Stel een schema in voor 5GHz / 2.4GHz / MLO-Wi-Fi om de beschikbaarheid van het netwerk te regelen en het stroomverbruik te verlagen.

    Met deze planningsopties kun je de werking van je router afstemmen op je behoeften en voorkeuren. Zie voor meer informatie [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    Op de pagina Display Management beheer je het touchscreen en de bijbehorende instellingen.

    - Function Management – Kies welke functies je op het touchscreen wilt zien.
    - Wallpaper – Pas de achtergrond en de schermweergave bij het ontwaken uit de slaapstand aan.
    - Brightness – Pas de helderheid van het touchscreen aan de lichtomstandigheden aan met de schuifregelaar of voer een percentage in.
    - Auto Lock – Stel in na hoeveel tijd zonder activiteit het scherm automatisch wordt vergrendeld. Je kunt een tijd van 1 tot 30 minuten instellen.
    - Screen Always On – Kies of het touchscreen altijd ingeschakeld blijft of na een periode zonder activiteit wordt uitgeschakeld.
    - Enable Screen Passcode – Stel een toegangscode in voor extra beveiliging van het touchscreen.

    Raadpleeg [Display Management](../../interface_guide/display_management.md) voor meer informatie.

=== "Time Zone"

    Op de pagina Time Zone kun je de juiste tijdzone voor je router instellen. Hierdoor krijgen alle geplande taken, logboeken en systeemgebeurtenissen een nauwkeurig tijdstempel op basis van je lokale tijd. Deze instelling is essentieel voor nauwkeurige registraties en een correcte uitvoering van tijdgebonden configuraties.

    Raadpleeg [Time Zone](../../interface_guide/time_zone.md) voor meer informatie.

---

=== "Reset Firmware"

    Op de pagina Reset Firmware kun je de standaardinstellingen van de geïnstalleerde firmwareversie herstellen. Daarbij worden alle aangepaste configuraties gewist. Dit kan helpen om hardnekkige problemen op te lossen of opnieuw te beginnen met de standaardconfiguratie van de huidige firmware. Zie voor meer informatie [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    De pagina Log biedt toegang tot verschillende logboeken waarin activiteiten en gebeurtenissen van de router worden vastgelegd. Deze helpen bij probleemoplossing en prestatiebewaking. De pagina bevat:

    * System Log – Uitgebreide logboeken van gebeurtenissen en activiteiten op systeemniveau.
    * Kernel Log – Logboeken van activiteiten en gebeurtenissen van de kernel.
    * Crash Log – Registraties van systeemcrashes en fouten die nuttig zijn bij de diagnose van kritieke problemen.
    * Cloud Log – Logboeken van interacties en activiteiten met betrekking tot de GoodCloud-diensten die in de router zijn geïntegreerd.
    * Nginx Log – Logboeken van de Nginx-webserver, als deze door de router wordt gebruikt, met gegevens over webverkeer en serveractiviteiten.

    Met de knop Export Log kun je alle verzamelde logboeken exporteren voor analyse door de technische ondersteuning. Dit helpt bij het vaststellen van complexe problemen en het verkrijgen van professionele hulp.

    Raadpleeg [Log](../../interface_guide/log.md) voor meer informatie.

=== "Advanced Settings"

    De pagina Advanced Settings biedt via de OpenWrt LuCI-interface toegang tot geavanceerde configuratieopties. Ervaren gebruikers kunnen hiermee de instellingen en functies van hun router nauwkeurig aanpassen buiten de mogelijkheden van de basisinterface. Dit omvat uitgebreide netwerkconfiguraties, firewallinstellingen en andere geavanceerde systeemaanpassingen. Zie voor meer informatie [Advanced Settings](../../interface_guide/advanced_settings.md).
