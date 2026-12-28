# HaLowLink 2-gebruikershandleiding {#halowlink-2-user-guide}

## Productoverzicht {#product-overview}

HaLowLink 2 is een Wi-Fi HaLow-router met groot bereik voor IoT-verbindingen in woningen, op boerderijen, in magazijnen en in vrijstaande gebouwen. Wi-Fi HaLow is gebaseerd op IEEE 802.11ah en werkt in de frequentieband onder 1 GHz voor een groter bereik en betere doordringing van muren en andere obstakels dan conventionele Wi-Fi op hogere frequenties. HaLowLink 2 combineert Wi-Fi HaLow met 2.4 GHz-Wi-Fi en WAN/LAN-Ethernetverbindingen. Gebruik de router om HaLow-apparaten te verbinden, of koppel twee eenheden om je netwerk uit te breiden naar standaard Wi-Fi-apparaten en bekabelde apparaten op een afgelegen locatie.

![Productoverzicht van HaLowLink 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## HaLowLink 2 instellen {#how-to-set-up-halowlink-2}

### 1. Installeer de antenne {#1-install-the-antenna}

1. Bevestig de HaLow-antenne aan de antenneaansluiting van de router.
2. Plaats de router in de standaard en houd de antenne rechtop.
3. Schakel de router in met een 5V/2A-voedingsadapter en wacht tot deze is opgestart.

![De antenne installeren](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Verbind je apparaat {#2-connect-your-device}

Verbind je apparaat, bijvoorbeeld een computer of smartphone, met de HaLowLink 2 die je instelt via een van de volgende methoden.

- **Ethernet:** Sluit je apparaat met een Ethernet-kabel aan op de **LAN**-poort van de router.
- **Wi-Fi:** Ga op je apparaat naar Settings -> WLAN en zoek de Wi-Fi-netwerknaam van HaLowLink 2 (**SSID**) in de lijst met beschikbare netwerken. Voer de **Wi-Fi Key** in om verbinding te maken. De standaard netwerknaam en het wachtwoord staan op het etiket aan de onderkant van HaLowLink 2.

!!! Tip

    Standaard telefoons en laptops maken verbinding met HaLowLink 2 via de 2.4 GHz-Wi-Fi of LAN-poort. Voor verbinding met het Sub-1 GHz Wi-Fi HaLow-netwerk is een HaLow-apparaat vereist.

### 3. Meld je aan bij het webbeheerpaneel {#3-log-in-to-web-admin-panel}

Open een webbrowser op je verbonden apparaat en voer [http://192.168.8.1](http://192.168.8.1) in de adresbalk in. Volg de instructies op het scherm om een beheerderswachtwoord in te stellen, je Wi-Fi-netwerken te configureren en de eerste installatie af te ronden.

![Webaanmelding: beheerderswachtwoord](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Stel je beheerderswachtwoord in)</small>

![Webaanmelding: Wi-Fi-netwerken](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Stel je Wi-Fi-netwerken in)</small>

### 4. Stel internettoegang voor de router in {#4-router-internet-setup}

Verbind je HaLowLink 2-router met internet via Ethernet of Repeater. Als je Multi-WAN wilt gebruiken voor failover of load balancing van je internetverbinding, stel je zowel Ethernet als Repeater in.

=== "Ethernet"

    1. Sluit de **WAN**-poort van HaLowLink 2 met een Ethernet-kabel aan op een modem of upstreamrouter.
    2. Als de verbinding actief is, brandt de statusled op de HaLowLink 2-eenheid continu groen.
    3. Meld je aan bij het webbeheerpaneel van HaLowLink 2 en ga naar **INTERNET** -> **Ethernet**. Als de verbinding actief is, worden hier de Ethernet-gegevens weergegeven, zoals het IP-adres en de gateway.

=== "Repeater"

    1. Meld je aan bij het webbeheerpaneel van HaLowLink 2 en ga naar **INTERNET** -> **Repeater**.
    2. Klik op **Connect** om naar Wi-Fi-netwerken in de buurt te zoeken.
    3. Selecteer het Wi-Fi-netwerk van je upstreamrouter in de lijst met beschikbare netwerken, voer het juiste wachtwoord in en maak verbinding.
    4. Als de verbinding actief is, brandt de statusled op de HaLowLink 2-eenheid continu groen en worden de Repeater-gegevens, zoals het IP-adres en de gateway, op de pagina INTERNET weergegeven.

### 5. Verbind apparaten met HaLowLink 2 {#5-connect-to-halowlink-2}

Verbind je camera, sensor, computer of ander apparaat met HaLowLink 2 via een **Ethernet-kabel**, **2.4 GHz-Wi-Fi** of **HaLow Sub-1 GHz-Wi-Fi**.

Controleer of de verbonden apparaten toegang hebben tot het netwerk. Als de HaLow-verbinding zwak of instabiel is, plaats je het apparaat dichterbij en houd je de apparaten uit de buurt van grote obstakels en metalen kasten.

*Het bereik van Wi-Fi HaLow kan oplopen tot 1 km (0.6 mijl), afhankelijk van obstakels, interferentie en de installatieomgeving.*

## Het bereik uitbreiden met één eenheid {#using-a-single-unit-to-extend-coverage}

Als je bestaande hoofdrouter geen Sub-1 GHz-Wi-Fi ondersteunt, kan het bereik te beperkt zijn om verafgelegen IoT-apparaten te bereiken. Voeg een HaLowLink 2-router toe om de dekking over grote afstanden uit te breiden met de Sub-1 GHz-radio (HaLow), die een bereik heeft tot 1 km (0.6 mijl). Zo blijven afgelegen camera's, sensoren en andere slimme apparaten verbonden.

![Netwerktopologie met één eenheid](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

Zoals hierboven weergegeven, maakt **HaLowLink 2** `192.168.20.0/24` via een Ethernet-kabel of Wi-Fi verbinding met de hoofdrouter **GL-BE9300 Flint 3** `192.168.8.0/24` upstream. Voor Wi-Fi stel je HaLowLink 2 in als repeater. Apparaten zoals camera's en sensoren kunnen daardoor via 2.4 GHz of Sub-1 GHz verbinding blijven maken met Wi-Fi, ook als ze zich ver weg bevinden.

## Grotere afstanden overbruggen met twee eenheden {#using-two-units-for-further-distance}

Als je camera's, sensoren en andere IoT-apparaten te ver van je hoofdgebouw staan, kun je twee HaLowLink 2-eenheden inzetten. De hoofdeenheid maakt via Ethernet verbinding met internet. De externe eenheid maakt via een Sub-1 GHz-Wi-Fi-verbinding (HaLow) met groot bereik, tot 1 km*, verbinding met de hoofdeenheid en biedt 2.4 GHz-Wi-Fi op de externe locatie.

![Netwerktopologie met twee eenheden](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*Het bereik van Wi-Fi HaLow kan oplopen tot 1 km (0.6 mijl), afhankelijk van obstakels, interferentie en de installatieomgeving.*

!!! note "Controleer op subnetconflicten"

    Als je twee HaLowLink 2-eenheden gebruikt, zorg je dat je upstreamrouter, indien aanwezig, de HaLowLink 2-hoofdeenheid en de externe HaLowLink 2-eenheid afzonderlijke LAN-subnetten gebruiken. Als een eenheid een conflict meldt, open je **NETWORK** -> **Subnet** op die eenheid, klik je op **Edit** onder **Main Network** en wijzig je **Router IP Address** naar een ongebruikt subnet.

    Wijzig bijvoorbeeld het standaard IP-adres `192.168.8.1` in `192.168.20.1`, maar alleen als het subnet `192.168.20.0/24` niet al door een andere router in deze opstelling wordt gebruikt. Pas de wijziging toe, verbind je apparaat opnieuw en meld je aan op het nieuwe adres. Gebruik dat adres voor de volgende configuratiestappen.

## Lokale toegang tot camera's {#local-camera-access}

In dit gedeelte lees je hoe je vanaf een NVR of pc op het LAN van de hoofdrouter toegang krijgt tot een camera die met de HaLowLink 2-router is verbonden. Kies een van de volgende methoden.

![Netwerktopologie voor lokale cameratoegang](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Voordat je begint {#before-you-begin}

- Meld je aan bij zowel de hoofdrouter als de HaLowLink 2-router.
- Noteer het WAN-IP-adres dat de hoofdrouter aan HaLowLink 2 heeft toegewezen. Je hebt dit mogelijk later tijdens de configuratie nodig.
- Noteer het MAC-adres en het huidige IP-adres van de camera.
- Controleer welke poorten de camera gebruikt. De onderstaande tabel vermeldt de gebruikelijke poorten.

    | Poort | Protocol | Doel |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | RTSP-videostream |
    | 80 / 8080 | TCP | HTTP-/ONVIF-bediening |
    | 8000 | TCP | Streaming van de fabrikant (afhankelijk van het model) |
    | 3702 | UDP | ONVIF WS-Discovery (multicast `239.255.255.250`) |

### Methode 1. Access Point-modus {#method-1-access-point-mode}

In deze opstelling werkt de HaLowLink 2-router als access point met uitgeschakelde NAT- en DHCP-functies. De hoofdrouter voert NAT uit en werkt als DHCP-server. Alle apparaten die met de hoofdrouter of HaLowLink 2 zijn verbonden, krijgen adressen van de hoofdrouter en delen één subnet.

**Opmerking**: Na het overschakelen naar de Access Point-modus is het webbeheerpaneel van HaLowLink 2 niet meer bereikbaar via het oorspronkelijke LAN-IP-adres. Meld je aan bij de upstreamrouter om te vinden welk IP-adres aan HaLowLink 2 is toegewezen en gebruik dat adres om het webbeheerpaneel te openen. Als je geen toegang tot de upstreamrouter hebt, houd je de Reset-knop op HaLowLink 2 **4 seconden** ingedrukt om terug te keren naar de standaard Router-modus.

Volg deze stappen om HaLowLink 2 als access point in te stellen.

1. Sluit een LAN-poort van de hoofdrouter met een Ethernet-kabel aan op de WAN-poort van HaLowLink 2. Sluit niets aan op de LAN-poort van de HaLow-router.

2. Meld je aan bij het webbeheerpaneel van HaLowLink 2 en ga naar **NETWORK** -> **Network Mode**. Selecteer de modus **Access Point** en klik op **Apply**.

3. Meld je aan bij de hoofdrouter en maak een DHCP-reservering voor de externe camera. Wijs een statisch IP-adres in het hoofdsubnet toe, bijvoorbeeld `192.168.8.100`, zodat het IP-adres niet verandert wanneer de router of camera opnieuw wordt opgestart.

4. Voeg de camera toe aan de NVR, automatisch via detectie of handmatig via het IP-adres.

**Opmerking:** Deze methode behoudt automatische ONVIF- en mDNS-detectie, omdat alle apparaten in hetzelfde broadcastdomein blijven.

### Methode 2. Dubbele NAT met port forwarding {#method-2-double-nat-with-port-forwarding}

Gebruik deze methode als je het afzonderlijke subnet van HaLowLink 2 wilt behouden, bijvoorbeeld om broadcastverkeer te isoleren.

Zowel HaLowLink 2 als de hoofdrouter behouden hun NAT- en DHCP-functies, waardoor dubbele NAT ontstaat in deze netwerkopstelling.

1. Sluit een LAN-poort van de hoofdrouter met een Ethernet-kabel aan op de WAN-poort van HaLowLink 2. Sluit niets aan op de LAN-poort van de HaLow-router.

    Als je liever een Wi-Fi-verbinding tussen de hoofdrouter en HaLowLink 2 gebruikt, stel je HaLowLink 2 in als repeater.

2. Meld je aan bij het webbeheerpaneel van HaLowLink 2 en ga naar **NETWORK** -> **Subnet**. Klik op **Edit** onder **Main Network** en zoek **Address Reservation**.

3. Maak een DHCP-reservering voor de camera en wijs een statisch IP-adres toe, bijvoorbeeld `192.168.20.100`, zodat het IP-adres niet verandert wanneer de router of camera opnieuw wordt opgestart.

4. Open **SECURITY** -> **Port Forwarding**. Maak regels voor port forwarding voor elke poort die de NVR nodig heeft.

    Stuur bijvoorbeeld `HaLowLink 2's WAN IP:554` door naar `Camera's IP:554`. Herhaal dit voor de HTTP-, ONVIF- en streamingpoorten van de fabrikant. Stuur camerapoorten niet door naar internet.

5. Voeg de camera op de NVR handmatig toe met het doorgestuurde adres, bijvoorbeeld `rtsp://HaLowLink 2's WAN IP:554/...`.

### Controleer de verbinding {#verify-connection}

Als je methode 1 gebruikt, voer je `ping <camera-ip>` uit vanaf de NVR of pc die met de hoofdrouter is verbonden.

Als je methode 2 gebruikt, test je de doorgestuurde RTSP-poort vanaf de NVR of pc die met de hoofdrouter is verbonden, bijvoorbeeld met `nc -vz <halowlink2-wan-ip> 554`. Open de doorgestuurde RTSP-URL in VLC om te bevestigen dat de stream wordt afgespeeld.

## Internet {#internet}

De volgende gedeelten beschrijven elk menu in de linkernavigatiebalk van het webbeheerpaneel van HaLowLink 2.

Ga links in het webbeheerpaneel naar **INTERNET**.

Deze pagina toont de status van de internetverbinding van je router, de Wi-Fi-status en het aantal verbonden apparaten. Je kunt ook twee internetverbindingen configureren: Ethernet en Repeater. Je kunt de Setup Wizard gebruiken om je te begeleiden bij het instellen van internettoegang. Raadpleeg [Internet](../../interface_guide/internet.md) voor meer informatie.

## Draadloos {#wireless}

Ga links in het webbeheerpaneel naar **WIRELESS**.

Op de pagina Wireless kun je verschillende Wi-Fi-netwerken configureren, waaronder Main network, HaLow network (Sub-1 GHz), Guest network en IoT network. De ondersteunde Wi-Fi-banden verschillen per model. Raadpleeg [Wireless](../../interface_guide/wireless.md) voor meer informatie.

## Clients {#clients}

Ga links in het webbeheerpaneel naar **CLIENTS**.

De pagina Clients toont informatie over verbonden apparaten. Voor elke client worden de naam, het IP- en MAC-adres, de download- en uploadsnelheid en het totale verkeer weergegeven. Je kunt de client ook blokkeren en andere handelingen uitvoeren. Raadpleeg [Clients](../../interface_guide/clients.md) voor meer informatie.

## Clouddiensten {#cloud-services}

Ga links in het webbeheerpaneel naar **CLOUD SERVICES**.

=== "GL.iNet Account"

    Met GL.iNet Account kun je je apparaten en clouddiensten verbinden en beheren. Je hebt naadloos toegang tot GoodCloud en de glinet App, voor een veilige en verbeterde ervaring. Zo kun je je netwerk altijd en overal eenvoudiger beheren. Raadpleeg [GL.iNet Account](../../interface_guide/glinet_account.md) voor meer informatie.

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} biedt een eenvoudige manier om GL.iNet-routers op afstand te openen en beheren. Raadpleeg [GoodCloud](../../interface_guide/cloud.md) voor meer informatie.

## VPN {#vpn}

Ga links in het webbeheerpaneel naar **VPN**.

Een VPN (virtual private network) maakt een beveiligde, versleutelde tunnel tussen je apparaat en de VPN-server. Een VPN biedt extra privacy en beveiliging voor de VPN-client en geeft je toegang tot een extern netwerk aan de kant van de VPN-server.

Klik op de volgende tabbladen om meer te lezen over de VPN-functies op GL.iNet-routers.

=== "VPN Dashboard"

    Het VPN-dashboard toont verbindingsgegevens zoals routeringsregels, de verbonden server, verkeersstatistieken, het virtuele IP-adres van de client en het verbindingslogboek. Je kunt er ook geavanceerde instellingen configureren, zoals de VPN Kill Switch, IP-masquerading en MTU. Raadpleeg [VPN Dashboard](../../interface_guide/vpn_dashboard.md) voor meer informatie.

=== "VPN Client Profile"

    De pagina VPN Client Profile vereenvoudigt het beheer van VPN-clientverbindingen. Je kunt je aanmelden bij bepaalde geïntegreerde VPN-diensten en eenvoudig hun profielen downloaden voor een VPN-verbinding, of handmatig configuratiebestanden uploaden die je van de website van een andere VPN-aanbieder hebt geëxporteerd. Raadpleeg [VPN Client Profile](../../interface_guide/vpn_client_profile.md) voor meer informatie.

    - Raadpleeg [OpenVPN Client](../../interface_guide/openvpn_client.md) om je router als OpenVPN-client in te stellen.
    - Raadpleeg [WireGuard Client](../../interface_guide/wireguard_client.md) om je router als WireGuard-client in te stellen.

=== "OpenVPN Server"

    OpenVPN is een opensource VPN-protocol dat technieken voor virtuele privénetwerken gebruikt om veilige site-to-site- of punt-tot-puntverbindingen tot stand te brengen.

    HaLowLink 2 en andere GL.iNet-routers ondersteunen het OpenVPN-protocol en kunnen als OpenVPN-server worden ingesteld. Raadpleeg [OpenVPN Server](../../interface_guide/openvpn_server.md) voor meer informatie.

=== "WireGuard Server"

    WireGuard® is een eenvoudige, snelle en moderne VPN die geavanceerde cryptografie gebruikt. Het is bedoeld om sneller, eenvoudiger, lichter en nuttiger te zijn dan IPSec, zonder de complexiteit.

    HaLowLink 2 en andere GL.iNet-routers ondersteunen het WireGuard-protocol en kunnen als WireGuard-server worden ingesteld. Raadpleeg [WireGuard Server](../../interface_guide/wireguard_server.md) voor meer informatie.

## Netwerk {#network}

Ga links in het webbeheerpaneel naar **NETWORK**.

=== "Multi-WAN"

    Met Multi-WAN kun je Ethernet- en Repeater-internetverbindingen configureren. Als de actieve verbinding in de Failover-modus uitvalt, schakelt de router automatisch over naar de andere beschikbare verbinding. Raadpleeg [Multi-WAN](../../interface_guide/multi-wan.md) voor meer informatie.

=== "Subnet"

    Op de pagina Subnet kun je Main Network, Guest Network, IoT Network en aangepaste VLAN-netwerken centraal configureren en beheren. Je kunt meerdere subnetten maken en beheren om verschillende soorten apparaten of verkeer te isoleren. Raadpleeg [Subnet](../../interface_guide/subnet.md) voor meer informatie.

=== "Ethernet Port"

    De pagina Ethernet Port toont alle interfaces van de router. Je kunt de verbindingsstatus van elke interface bekijken, Ethernet-poortrollen (WAN of LAN) beheren en poortgegevens bekijken zoals het MAC-adres, de onderhandelde snelheid en de huidige linkstatus. Daarnaast kun je fysieke interfaces toewijzen aan subnetten die je hebt gemaakt. Raadpleeg [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md) voor meer informatie.

=== "DNS"

    Op de pagina DNS kun je aangepaste DNS-servers instellen, bescherming tegen DNS-rebindingaanvallen inschakelen, de DNS-instellingen van alle clients overschrijven en toestaan dat aangepaste DNS de VPN-DNS overschrijft. Je kunt DNS-servers gebruiken die automatisch van upstreamapparaten zijn verkregen of handmatig aangepaste DNS-servers opgeven. Raadpleeg [DNS](../../interface_guide/dns.md) voor meer informatie.

<br>

=== "IPv6"

    IPv6 (Internet Protocol version 6) is de nieuwste versie van het Internet Protocol en is ontwikkeld als opvolger van IPv4. Het biedt een veel grotere adresruimte en maakt daardoor een vrijwel onbeperkt aantal unieke IP-adressen mogelijk. Dit is noodzakelijk om het groeiende aantal apparaten met een internetverbinding te ondersteunen. Raadpleeg [IPV6](../../interface_guide/ipv6.md) voor meer informatie.

=== "IGMP Snooping"

    IGMP snooping is een techniek voor netwerkoptimalisatie die in Ethernet-switches wordt gebruikt om multicastverkeer te beheren en regelen. Raadpleeg [IGMP Snooping](../../interface_guide/igmp_snooping.md) voor meer informatie.

=== "Network Mode"

    De netwerkmodus bepaalt hoe een apparaat verbinding maakt met een netwerk en met andere apparaten communiceert. Raadpleeg [Network Mode](../../interface_guide/network_mode.md) voor meer informatie.

=== "Network Acceleration"

    Netwerkversnelling kan de CPU-belasting verlagen en het doorsturen van verkeerspakketten versnellen. Raadpleeg [Network Acceleration](../../interface_guide/network_acceleration.md) voor meer informatie.

## Verkeersbeheer {#flow-control}

Ga links in het webbeheerpaneel naar **FLOW CONTROL**. Hier kun je Parental Control inschakelen.

Je kunt hiermee tijden instellen waarop internet wordt geblokkeerd voor apparaten die je kind vaak gebruikt, zoals smartphones en tablets, en ongepaste apps en websites blokkeren. Zo bescherm je de slaapkwaliteit en de onlineomgeving van je kind. Raadpleeg [Parental Control](../../interface_guide/parental_control_v4.9.md) voor meer informatie.

## Beveiliging {#security}

Ga links in het webbeheerpaneel naar **SECURITY**.

=== "Port Forwarding"

    Met port forwarding kunnen externe servers en apparaten op internet toegang krijgen tot apparaten in een privénetwerk. Raadpleeg [Port Forwarding](../../interface_guide/port_forwarding.md) voor meer informatie.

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

## Systeem {#system}

Ga links in het webbeheerpaneel naar **SYSTEM**.

=== "Overview"

    De pagina Overview biedt een uitgebreid overzicht van de huidige status en prestatiegegevens van je router. Op deze pagina kun je het volgende bekijken:

    * CPU Average Load: bewaak de gemiddelde CPU-belasting van je router om de prestaties te beoordelen en mogelijke knelpunten te herkennen.
    * Memory Usage: bekijk hoeveel geheugen van de router in gebruik is om de middelen beter te beheren.
    * LED Control: schakel de leds van de router in of uit om de visuele indicatoren van het apparaat aan te passen.
    * Flash Usage: bekijk het gebruik van de flashopslag om te controleren of er voldoende ruimte voor firmware en configuratiegegevens is.
    * Device Info: bekijk gedetailleerde systeeminformatie, zoals de uptime, hostnaam, het model, de architectuur, OpenWrt-versie, kernelversie, apparaat-ID, MAC-adres van het apparaat en apparaat-S/N.
    * External Storage: controleer de status van externe opslagapparaten die op de router zijn aangesloten, zoals USB-stations of TF-kaarten.

    Deze functies bieden belangrijke inzichten en bedieningselementen om je router effectief te beheren en bewaken. Raadpleeg [Overview](../../interface_guide/system_overview.md) voor meer informatie.

=== "Admin Password"

    Op de pagina Admin Password beheer je het wachtwoord voor de beheerinterface van de router, zodat alleen bevoegde gebruikers instellingen kunnen wijzigen. Raadpleeg [Admin Password](../../interface_guide/admin_password.md) voor meer informatie.

=== "Upgrade"

    Op de pagina Upgrade kun je de firmware van je router naar de nieuwste versie bijwerken voor betere prestaties, beveiliging en nieuwe functies. Deze pagina biedt twee opties:

    * Firmware Online Upgrade: controleer automatisch op de server van de fabrikant of een nieuwere firmwareversie beschikbaar is. Je kunt deze installeren als deze online beschikbaar is.
    * Firmware Local Upgrade: upload handmatig een firmwarebestand vanaf je computer om de router bij te werken. Zo houd je controle over de versie en het moment van de update.

    Met deze opties houd je de router actueel met de nieuwste verbeteringen en oplossingen. Raadpleeg [Upgrade](../../interface_guide/upgrade.md) voor meer informatie.

=== "Scheduled Tasks"

    Op de pagina Scheduled Tasks kun je verschillende routerfuncties volgens een vooraf ingesteld schema automatiseren voor meer gemak en efficiëntie. Belangrijke functies op deze pagina zijn:

    * LED Display Schedule: stel een schema in om de leds van de router op bepaalde tijden automatisch in of uit te schakelen en zo lichtvervuiling te verminderen.
    * Schedule Reboot: stel in dat de router op vaste intervallen automatisch opnieuw wordt opgestart om optimale prestaties en stabiliteit te behouden.
    * Wi-Fi Status Schedule: stel een schema in voor de 2.4GHz-Wi-Fi om de netwerkbeschikbaarheid en het energieverbruik beter te beheren.

    Deze schema's geven je meer controle over de werking van de router, zodat deze aan je wensen en behoeften voldoet. Raadpleeg [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) voor meer informatie.

<br>

=== "Time Zone"

    Op de pagina Time Zone stel je de juiste tijdzone voor je router in, zodat geplande taken, logboeken en systeemgebeurtenissen nauwkeurige tijdstempels volgens je lokale tijd krijgen. Dit is belangrijk voor nauwkeurige registraties en de juiste uitvoering van tijdgebonden instellingen. Raadpleeg [Time Zone](../../interface_guide/time_zone.md) voor meer informatie.

=== "Reset Firmware"

    Op de pagina Reset Firmware kun je de huidige firmwareversie van de router terugzetten naar de standaardinstellingen. Daarbij worden alle aangepaste instellingen gewist. De router wordt teruggezet naar de standaardconfiguratie van de firmwareversie die op dat moment is geïnstalleerd. Dit kan helpen bij hardnekkige problemen of wanneer je opnieuw wilt beginnen met de standaardinstellingen van de huidige firmware. Raadpleeg [Reset Firmware](../../interface_guide/reset_firmware.md) voor meer informatie.

=== "Log"

    Op de pagina Log kun je verschillende logboeken met activiteiten en gebeurtenissen van de router bekijken om problemen op te lossen en prestaties te bewaken. De pagina bevat:

    * System Log: gedetailleerde registraties van gebeurtenissen en activiteiten op systeemniveau.
    * Kernel Log: registraties van kernelbewerkingen en -gebeurtenissen.
    * Crash Log: registraties van systeemcrashes en fouten, nuttig om kritieke problemen te onderzoeken.
    * Cloud Log: registraties van interacties en activiteiten rond GoodCloud-diensten die met de router zijn geïntegreerd.
    * Nginx Log: logboeken van de Nginx-webserver, als de router deze gebruikt, met details over webverkeer en serverbewerkingen.

    Met de knop Export Log kun je alle verzamelde logboeken exporteren voor analyse door de technische ondersteuning. Dit helpt bij het onderzoeken van complexe problemen en het krijgen van professionele hulp. Raadpleeg [Log](../../interface_guide/log.md) voor meer informatie.

=== "Advanced Settings"

    De pagina Advanced Settings geeft via de OpenWrt LuCI-interface toegang tot geavanceerde configuratieopties. Ervaren gebruikers kunnen hiermee routerinstellingen en -functies aanpassen buiten de basisinterface, waaronder gedetailleerde netwerkconfiguraties, firewallinstellingen en andere geavanceerde systeemaanpassingen. Raadpleeg [Advanced Settings](../../interface_guide/advanced_settings.md) voor meer informatie.
