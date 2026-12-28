# Användarhandbok för Slate 7 (GL-BE3600) {#slate-7-gl-be3600-user-guide}

## Produktöversikt {#product-overview}

Slate 7 (GL-BE3600) är GL.iNets första bärbara Wi-Fi 7-reserouter med dubbla band. Den bygger på avancerad Wi-Fi 7-teknik, däribland Multi-Link Operation och 4K QAM. De teoretiska hastigheterna är 688Mbps (2.4GHz) och 2882Mbps (5GHz), vilket möjliggör smidig 8K-strömning och mobilspel. Pekskärmen ger snabb överblick över nätverksstatus och intuitiv grundläggande styrning.

Routern har 2× 2.5G Ethernet-portar (1 WAN + 1 LAN) och 1× USB 3.0-port för snabba kabelanslutningar och flexibel lagringsutökning. Den stöder även Type-C PD-strömförsörjning (5V/3A, 9V/3A, 12V/2.5A) och har en kompakt, lätt design. AdGuard Home är förinstallerat och routern är kompatibel med över 30 VPN-tjänster, vilket ger robust nätverkssäkerhet. Slate 7 kombinerar mobil användning med professionell prestanda och passar för distansarbete och nätverksdelning på resan.

![gl-be3600 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/hardware_info/be3600_interface.jpg){class="glboxshadow"}

## Förpackningens innehåll {#package-contents}

- 1 x Slate 7 (GL-BE3600)
- 1 x användarhandbok
- 1 x tackkort
- 1 x Ethernet-kabel
- 1 x strömkabel
- 1 x nätadapter för USA
- 3 x adaptrar (EU-, UK- och AU-kontakter)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/first_time_setup/be3600_unboxing.jpg){class="glboxshadow"}

Titta på uppackningsvideon för Slate 7 nedan.

<iframe width="560" height="315" src="https://www.youtube.com/embed/bEuwGm0hQ5k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


## Touchscreen {#touchscreen}

| Screen Display                    | Description         |
| :-------------------------------- | :------------------ |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/booting.png){width="400"} | Starting up |
| ![network](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/network.png){width="400"} | Network connection types and status<br>**Green**: Active / Connected<br>**Yellow**: Connecting / Abnormal <br>**White**: Inactive connection |
| ![wifi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/wifi-details.png){width="400"} | Wi-Fi-information, däribland SSID, lösenord, QR-kod och på/av-knapp |
| ![vpn](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/vpn_client.png){width="400"} | VPN status. It requires initial setup in the web admin panel |
| ![adguard home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/adguard_home.png){width="400"} | AdGuard Home |
| ![tor](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/tor.png){width="400"} | Tor |
| ![traffic statistics](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/traffic_statistics.png){width="400"} | Trafikstatistik<br>Avser genomsnittshastigheten för all trafik genom routern, beräknad var 3:e sekund |
| ![system usage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/overview.png){width="400"} | System usage |
| ![time zone](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/time.png){width="400"} | Time zone |
| ![system menu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/system_settings.png){width="400"} | System menu<br>Swipe from top to bottom to access system menu |
| ![unlock](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-unlock.png){width="400"} | Tryck på skärmen för att aktivera den och svep från vänster till höger för att låsa upp |
| ![reboot](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-reboot.png){width="400"} | After clicking "Reboot", slide from left to right to confirm |

## Konfigurera Slate 7 {#how-to-set-up-slate-7}

Titta på konfigurationsvideon eller följ stegen nedan.

<iframe width="560" height="315" src="https://www.youtube.com/embed/YMHQK8wSQGM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(I videon visar vi konfigurationen genom att ställa in Slate 7 som Repeater. Följ stegen nedan om du vill konfigurera Slate 7 med andra internetanslutningsmetoder.)</small>

### 1. Slå på {#1-power-on}

Sätt ihop nätadapterns två delar. Anslut den till routern och till ett eluttag. Routern startar automatiskt.

### 2. Anslut en enhet {#2-connect-device}

Anslut en enhet (t.ex. en stationär eller bärbar dator eller en smartphone) till routern via Wi-Fi eller Ethernet.

- Ethernet

    Anslut enheten till routerns LAN-port med en Ethernet-kabel.

- Wi-Fi

    Leta reda på routerns Wi-Fi-nätverksnamn i listan över tillgängliga nätverk på enheten och ange lösenordet för att ansluta. Standardnamnet och standardlösenordet för nätverket finns på routerns etikett.

### 3. Logga in på webbadministrationspanelen {#3-log-in-to-web-admin-panel}

Öppna en webbläsare, ange `192.168.8.1` i adressfältet och logga in. Välj språk och ange administratörslösenordet. Klicka sedan på **Apply**.

### 4. Konfigurera internet {#4-internet-setup}

**Obs!** Följande anvisningar gäller när du konfigurerar routern via GL.iNet Web Admin Panel. Om du föredrar att använda GL.iNet-appen kan du [hämta appen](https://www.gl-inet.com/app/){target="_blank"} och följa anvisningarna på skärmen.

Konfigurera Slate 7 med någon av de internetanslutningsmetoder som stöds: Ethernet, Repeater, Tethering och Cellular. Om du vill använda funktionen [Multi-WAN](../../interface_guide/multi-wan.md) konfigurerar du fler än en internetanslutningar.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_ethernet.jpg){class="glboxshadow"}

    Anslut WAN-porten på Slate 7 till en uppströms enhet (t.ex. ett modem) med en Ethernet-kabel.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Ethernet på sidan INTERNET. Mer information finns i [Anslut till internet via en Ethernet-kabel](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_repeater.jpg){class="glboxshadow"}

    1. Leta reda på avsnittet Repeater på sidan INTERNET i webbadministrationspanelen och klicka på **Connect**.
    2. Välj ett Wi-Fi-nätverk bland de tillgängliga nätverken.
    3. Ange lösenordet och klicka sedan på **Apply**.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Repeater på sidan INTERNET. Mer information finns i [Anslut till internet via ett befintligt Wi-Fi-nätverk](../../interface_guide/internet_repeater.md).

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_tethering.jpg){class="glboxshadow"}

    1. Anslut den mobila enheten (t.ex. en smartphone eller USB-dongel) till routerns USB-port med en USB-kabel.
    2. Öppna Settings på den mobila enheten och aktivera USB Tethering.
    3. Klicka på **Connect** i avsnittet Tethering på sidan INTERNET i webbadministrationspanelen.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Tethering på sidan INTERNET. Mer information finns i [Anslut till internet via internetdelning med USB](../../interface_guide/internet_tethering.md).

    **Obs**: Om anslutningen misslyckas kontrollerar du att USB PD-adaptern stöder 9V/3A eller 12V/2.5A. Om effekten är för låg kan USB-porten ha svårt att ge den anslutna enheten tillräckligt med ström. Upprepa sedan stegen ovan eller logga in på webbens administrationspanel för att kontrollera status för internetdelning.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_cellular.jpg){class="glboxshadow"}

    Anslut ett USB-modem för mobilnät till USB-porten på Slate 7. På så sätt kan internetanslutningen från USB-modemet delas med alla anslutna enheter.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Cellular på sidan INTERNET. Mer information finns i [Connect to the Internet via cellular](../../interface_guide/internet_cellular.md).

---

Följande avsnitt beskriver varje meny i navigeringsfältet till vänster i webbadministrationspanelen för Slate 7.

## Internet {#internet}

Gå till **INTERNET** till vänster i webbadministrationspanelen.

Den här sidan visar routerns internetanslutningsstatus, Wi-Fi-status och antalet anslutna enheter. Du kan också konfigurera upp till fyra metoder för internetåtkomst: Ethernet, Repeater, Tethering och Cellular, beroende på routermodell. Du kan använda Setup Wizard för att få hjälp med att konfigurera internetåtkomsten. Mer information finns i [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Gå till **WIRELESS** till vänster i webbadministrationspanelen.

På sidan Wireless kan du konfigurera MLO Wi-Fi, Main Network, Guest Network och IoT Network. Välj både 2.4 GHz och 5 GHz när du skapar ett MLO Wi-Fi-nätverk. För Main-, Guest- och IoT-nätverken kan du konfigurera varje band separat. Mer information finns i [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Gå till **MESH** till vänster i webbadministrationspanelen.

Mesh är en funktion baserad på standarden Wi-Fi EasyMesh™ som utökar Wi-Fi-täckningen i hela hemmet och möjliggör sömlös roaming. Om du har flera GL.iNet-routrar ställer du in en som huvudrouter och resten som mesh-noder för sömlös Wi-Fi-roaming i hemmet. Mer information finns i [Mesh](../../interface_guide/mesh.md).

## Clients {#clients}

Gå till **CLIENTS** till vänster i webbadministrationspanelen.

På sidan Clients visas information om anslutna enheter. För varje klient visas namn, IP- och MAC-adresser, nedladdnings- och uppladdningshastighet samt total trafik. Du kan även blockera klienten eller utföra andra åtgärder. Mer information finns i [Clients](../../interface_guide/clients.md).

## Molntjänster {#cloud-services}

Gå till **CLOUD SERVICES** till vänster i webbadministrationspanelen.

=== "GL.iNet Account"

    Med GL.iNet Account kan du ansluta och hantera enheter och molntjänster. Du får smidig åtkomst till både GoodCloud och glinet App för en säkrare och bättre upplevelse. Det gör det enklare att hantera nätverket när och var som helst. Mer information finns i [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} är ett enkelt sätt att fjärransluta till och hantera GL.iNet-routrar. Mer information finns i [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS är en nätverksfunktion för sömlös fjärråtkomst och enhetshantering. Den använder AmneziaWG-protokollet med trafikobfuskering för att minska risken för att VPN-anslutningar upptäcks och avlyssnas. Med GoodPAS kan du upprätta säkra anslutningar mellan en Main Node och en eller flera Client Nodes. Slate 7 kan fungera som Client Node och ansluta till en Main Node. Om du konfigurerar en Main Node i hemnätverket kan enheter som är anslutna till Slate 7 få fjärråtkomst till hemnätverket och routa internettrafik genom det. Mer information finns i [GoodPAS](../../interface_guide/goodpas.md).

## VPN {#vpn}

Gå till **VPN** till vänster i webbadministrationspanelen.

Ett VPN (virtuellt privat nätverk) skapar en säker, krypterad trafiktunnel mellan din enhet och VPN-servern. Det ger VPN-klienten ett extra lager av integritet och säkerhet och låter dig få åtkomst till ett fjärrnätverk på VPN-serverns sida.

Klicka på flikarna nedan för att läsa om VPN-funktionerna på GL.iNet-routrar.

=== "VPN Dashboard"

    VPN-instrumentpanelen visar anslutningsuppgifter som routningsregler, ansluten server, trafikstatistik, klientens virtuella IP-adress och anslutningslogg. Du kan också konfigurera avancerade inställningar som VPN Kill Switch, IP-maskering och MTU. Mer information finns i [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    På sidan VPN Client Profile kan du hantera VPN-klientanslutningar enklare. Du kan logga in på vissa integrerade VPN-tjänster och enkelt hämta deras profiler för VPN-anslutningen, eller manuellt ladda upp konfigurationsfiler som du har exporterat från en annan VPN-leverantörs webbplats. Mer information finns i [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Om du vill konfigurera routern som OpenVPN-klient, se [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Om du vill konfigurera routern som WireGuard-klient, se [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN är ett VPN-protokoll med öppen källkod som använder tekniker för virtuella privata nätverk för att upprätta säkra plats-till-plats- eller punkt-till-punkt-anslutningar. Du kan konfigurera routern som OpenVPN-server. Mer information finns i [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® är ett enkelt, snabbt och modernt VPN som använder avancerad kryptografi. Målet är att vara snabbare, enklare, resurssnålare och mer användbart än IPSec, utan dess komplexitet. Du kan konfigurera routern som WireGuard-server. Mer information finns i [WireGuard Server](../../interface_guide/wireguard_server.md).

## Network {#network}

Gå till **NETWORK** till vänster i webbadministrationspanelen.

=== "Multi-WAN"

    Multi-WAN är en nätverksfunktion som gör att du kan konfigurera routern med flera internetanslutningar (t.ex. mobilnät, repeater och Ethernet) samtidigt. Om den aktuella internetanslutningen slutar fungera växlar routern automatiskt till en annan internetanslutning. Det ger en smidig och oavbruten internetåtkomst. Mer information finns i [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    På den här sidan kan du konfigurera och hantera **Main Network**, **Guest Network**, **IoT Network** och egna **VLAN Networks** centralt. Du kan skapa och hantera flera subnät för att isolera olika typer av enheter eller trafik. Mer information finns i [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    På sidan Ethernet Port kan du visa anslutningsstatusen för varje port, hantera Ethernet-portroller (WAN/LAN) och visa uppgifter som MAC-adress och förhandlad hastighet. Du kan också tilldela fysiska portar till de subnät som du har skapat. Mer information finns i [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

<br>

=== "DNS"

    På sidan DNS kan du ange anpassade DNS-servrar, aktivera skydd mot DNS-rebinding-attacker, åsidosätta DNS-inställningarna för alla klienter och tillåta att anpassad DNS åsidosätter VPN-DNS. Du kan använda DNS-servrar som hämtas automatiskt från uppströmsenheter eller ange anpassade DNS-servrar manuellt. Mer information finns i [DNS](../../interface_guide/dns.md).

=== "IPv6"

    IPv6, eller Internet Protocol version 6, är den senaste versionen av internetprotokollet och är avsett att ersätta IPv4. Det erbjuder ett mycket större adressutrymme med ett praktiskt taget obegränsat antal unika IP-adresser, vilket är viktigt för att hantera det växande antalet enheter som är anslutna till internet. Mer information finns i [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping är en teknik för nätverksoptimering som används i Ethernet-switchar för att hantera och styra multicast-trafik. Mer information finns i [IGMP Snooping](../../interface_guide/igmp_snooping.md).

<br>

=== "Network Mode"

    På sidan Network Mode kan du konfigurera routerns driftroll för olika nätverksbehov. Du kan välja mellan lägen för allt från Wi-Fi-täckning i hemmet till multilänknätverk på företagsnivå. Varje läge aktiverar eller inaktiverar särskilda routerfunktioner för att optimera prestandan. Mer information finns i [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    En drop-in-gateway utökar huvudrouterns funktioner med bland annat AdGuard Home, krypterad DNS och VPN-klient. Mer information finns i [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "Network Acceleration"

    Nätverksacceleration kan minska processorbelastningen och påskynda vidarebefordran av trafikpaket. Mer information finns i [Network Acceleration](../../interface_guide/network_acceleration.md).

## Flow Control {#flow-control}

Gå till **FLOW CONTROL** till vänster i webbadministrationspanelen.

=== "DPI Engine"

    DPI (Deep Packet Inspection) är en central funktion för intelligent nätverkshantering. Den övervinner begränsningen hos traditionella routrar, som endast identifierar käll- eller destinationsadresser, genom att analysera datapaketens nyttolast på djupet och exakt identifiera program och webbplatser som användaren öppnar genom jämförelse med ett funktionsbibliotek. Det möjliggör detaljerad klassificering och styrning av trafiken.
    
    GL.iNets DPI-funktion är integrerad med [Netify](https://www.netify.ai/){target="_blank"} och använder ett resurssnålt inbäddat insticksprogram för effektiv distribution. Netifys signaturdatabas uppdateras online och möjliggör tillförlitlig hantering, vilket gör nätverksstyrningen mer exakt och effektiv. Mer information finns i [DPI Engine](../../interface_guide/dpi_engine.md).

=== "Data Statistics"

    Data Statistics erbjuder en intelligent instrumentpanel för trafikinformation som kategoriserar och visualiserar nätverksanvändningen efter program. Den hjälper dig att övervaka trafik i realtid och historisk trafik för bättre insyn och kontroll över nätverket. Mer information finns i [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter ger intelligent säkerhet online med DPI-baserad klassificering. Funktionen blockerar automatiskt skadliga webbplatser för att hålla nätverket rent och säkert. Mer information finns i [Content Filter](../../interface_guide/content_filter.md).

<br>

=== "QoS"

    QoS (Quality of Service) optimerar bandbreddstilldelningen genom att prioritera viktiga aktiviteter (t.ex. videosamtal och spel) när nätverket är överbelastat. Det minskar latensen och förbättrar nätverkets övergripande prestanda. Observera att detta gäller lokal klienttrafik och tunneltrafik från VPN Client, men inte trafik som tas emot när routern fungerar som VPN Server. Mer information finns i [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) hanterar routerns nätverkstrafik intelligent för att minimera latens och ”bufferbloat”, vilket ger smidigare spel och röstsamtal. Mer information finns i [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control hjälper dig att hantera dina barns aktiviteter på nätet med flexibla scheman och innehållsbegränsningar. Du kan blockera olämpliga appar och webbplatser med ett klick eller ange domäner manuellt efter behov. Mer information finns i [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Security {#security}

Gå till **SECURITY** till vänster i webbadministrationspanelen.

=== "Port Forwarding"

    Portvidarebefordran gör det möjligt för fjärrservrar och enheter på internet att få åtkomst till enheter i ett privat nätverk. Mer information finns i [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "ACL"

    ACL, en förkortning av Access Control List, låter dig skapa regler för att hantera nätverkstrafik utifrån anslutningsprotokoll, enhetsadresser och portar. Funktionen styr om nätverksåtkomst ska tillåtas eller blockeras. Om flera ACL-regler står i konflikt tillämpar systemet regeln med högst prioritet. Mer information finns i [ACL](../../interface_guide/acl.md).

=== "Admin Access"

    Med Admin Access kan du konfigurera olika säkerhetsinställningar för att skydda nätverket och routern mot obehörig åtkomst. Sidan innehåller följande alternativ:

    * Local Access Control: Hantera och begränsa åtkomsten till routerns gränssnitt från enheter som är anslutna till det lokala nätverket.
    * Remote Access Control: Konfigurera och begränsa åtkomsten till routerns gränssnitt från fjärrplatser via internet för att förbättra skyddet mot externa hot.
    * Open Ports on Router: Styr vilka portar som är öppna på routern för att begränsa möjliga sårbarheter och obehörig åtkomst.

    Mer information finns i [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    På sidan NAT Mode kan du aktivera eller inaktivera funktionerna Full Cone NAT och SIP ALG. Mer information finns i [NAT Mode](../../interface_guide/nat_settings.md).

## Program {#applications}

Gå till **APPLICATIONS** till vänster i webbadministrationspanelen.

=== "Plug-ins"

    Ett insticksprogram är en programvarukomponent som lägger till särskilda funktioner i ett befintligt datorprogram. På så sätt kan programmets funktioner anpassas och utökas. Mer information finns i [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) identifierar och uppdaterar automatiskt IP-adressen som är kopplad till en domän i realtid. Tjänsten kopplar ett domännamn till routerns dynamiska offentliga IP-adress, så att du kan fjärransluta till nätverket utan en statisk IP-adress. Mer information finns i [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Nätverkslagring är en central lösning för datalagring där flera användare och enheter kan komma åt och dela filer via ett nätverk. Mer information finns i [Network Storage](../../interface_guide/network_storage.md).

<br>

=== "AdGuard Home"

    AdGuard Home är en lösning som blockerar annonser och spårare i hela nätverket. Den fungerar som en DNS-server som filtrerar oönskat innehåll på alla enheter som är anslutna till hemnätverket. Mer information finns i [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale är en VPN-tjänst som ger dig åtkomst till dina enheter och program oavsett var du befinner dig. Mer information finns i [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier är en programvarudefinierad nätverkslösning som låter dig skapa säkra virtuella nätverk över internet och ansluta enheter som om de fanns i samma lokala nätverk. Mer information finns i [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor, en förkortning av The Onion Router, är ett integritetsfokuserat nätverk som möjliggör anonym kommunikation över internet. Internettrafiken dirigeras genom flera servrar (noder) som drivs av frivilliga för att dölja användarens plats och aktivitet. Det gör det svårt att spåra aktiviteter online. Mer information finns i [Tor](../../interface_guide/tor.md).

## System {#system}

Gå till **SYSTEM** till vänster i webbadministrationspanelen.

=== "Overview"

    Sidan Overview ger en heltäckande översikt över routerns aktuella status och prestandamätvärden. På sidan kan du visa:

    * CPU Average Load: Övervaka den genomsnittliga belastningen på routerns processor för att bedöma prestandan och identifiera möjliga flaskhalsar.
    * Memory Usage: Kontrollera hur mycket av routerns minne som används för att underlätta resurshanteringen.
    * LED Control: Slå på eller av routerns LED-lampor för att anpassa enhetens visuella indikatorer.
    * Flash Usage: Visa användningen av routerns flashlagring och kontrollera att det finns tillräckligt med utrymme för firmware och konfigurationsdata.
    * Device Info: Visa detaljerad information om routersystemet, däribland drifttid, värdnamn, modell, arkitektur, OpenWrt-version, kärnversion, enhets-ID, enhetens MAC-adress och enhetens serienummer.
    * External Storage: Kontrollera statusen för externa lagringsenheter som är anslutna till routern, till exempel USB-enheter och TF-kort.

    Dessa funktioner ger viktig information och viktiga kontroller som hjälper dig att effektivt hantera och övervaka routern. Mer information finns i [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    På sidan Admin Password kan du hantera lösenordet för routerns administratörsgränssnitt, så att endast behöriga användare kan ändra inställningarna. Mer information finns i [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    På sidan Upgrade kan du uppdatera routerns firmware till den senaste versionen för att få bättre prestanda, högre säkerhet och nya funktioner. Sidan erbjuder två uppgraderingsalternativ:

    * Firmware Online Upgrade: Sök automatiskt efter den senaste firmwareversionen på tillverkarens server. Du kan installera den senaste versionen om den är tillgänglig online.
    * Firmware Local Upgrade: Ladda upp en firmwarefil manuellt från datorn för att uppdatera routern. På så sätt styr du uppgraderingsversionen och tidpunkten.

    Med dessa alternativ kan du hålla routern uppdaterad med de senaste förbättringarna och korrigeringarna. Mer information finns i [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    På sidan Scheduled Tasks kan du automatisera olika routerfunktioner enligt ett fördefinierat schema för enklare och effektivare användning. Sidan innehåller bland annat följande funktioner:

    * LED Display Schedule: Ange ett schema som automatiskt slår på eller av routerns LED-lampor och minskar ljusstörningar under vissa tider.
    * Schedule Reboot: Konfigurera routern så att den startas om automatiskt med angivna intervall för att upprätthålla optimal prestanda och stabilitet.
    * Wi-Fi Status Schedule: Ange ett schema som styr Wi-Fi-banden 5GHz/2.4GHz/MLO för bättre hantering av nätverkets tillgänglighet och strömförbrukning.
    
    Dessa schemaläggningsalternativ ger dig större kontroll över routerns funktioner, så att den kan uppfylla dina särskilda behov och önskemål. Mer information finns i [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    Sidan Display Management innehåller en komplett uppsättning funktioner för att hantera pekskärmen och tillhörande inställningar.
    
    - Function Management: Hantera vilka funktioner som visas på pekskärmen och anpassa skärmen efter dina behov.
    - Lock Screen: Anpassa inställningarna för låsskärmen. Du kan ange bakgrundsbild och skärmaktivering.
    - Brightness: Justera pekskärmens ljusstyrka med reglaget eller ange en nivå mellan 1 och 10 efter ljusförhållandena.
    - Auto Lock: Ange hur lång tid utan aktivitet som ska gå innan skärmen låses automatiskt. Intervallet är 1 till 30 minuter.
    - Screen Always On: Växla alternativet för att ange om pekskärmen ska vara på hela tiden eller stängas av efter inaktivitet.
    - Enable Screen Passcode: Aktivera en kod för pekskärmen som ett extra säkerhetslager.

    Mer information finns i [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    På sidan Time Zone kan du ange rätt tidszon för routern. Då tidsstämplas alla schemalagda uppgifter, loggar och systemhändelser korrekt enligt din lokala tid. Inställningen är viktig för korrekta register och för att tidsbaserade konfigurationer ska köras på rätt sätt. Mer information finns i [Time Zone](../../interface_guide/time_zone.md).

<br>

=== "Toggle Button Settings"

    På sidan Toggle Button Settings kan du konfigurera routerns fysiska växlingsknapp och tilldela den särskilda funktioner för snabb åtkomst och styrning. Funktionen ger praktiska genvägar till vanliga uppgifter och inställningar och förenklar routerhanteringen. Mer information finns i [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

=== "Reset Firmware"

    På sidan Reset Firmware kan du återställa routerns aktuella firmwareversion till standardinställningarna. Alla anpassade konfigurationer raderas. Processen återställer routern till standardinställningarna för den installerade firmwareversionen. Det kan vara användbart vid felsökning av återkommande problem eller om du vill börja om med standardkonfigurationen för aktuell firmware. Mer information finns i [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Sidan Log ger åtkomst till olika loggar som registrerar routerns aktiviteter och händelser. De hjälper till vid felsökning och prestandaövervakning. Sidan innehåller:

    * System Log: Detaljerade loggar över händelser och aktiviteter på systemnivå.
    * Kernel Log: Loggar som rör kärnans åtgärder och händelser.
    * Crash Log: Poster över systemkrascher och fel som är användbara vid diagnostisering av allvarliga problem.
    * Cloud Log: Loggar över interaktioner och aktiviteter som rör GoodCloud-tjänster som är integrerade med routern.
    * Nginx Log: Loggar från Nginx-webbservern, om den används av routern, med information om webbtrafik och serveråtgärder.
    
    Sidan har dessutom knappen Export Log, som låter dig exportera alla insamlade loggar för analys av den tekniska supporten. Funktionen är mycket användbar för diagnostisering av komplicerade problem och för att få professionell hjälp. Mer information finns i [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Sidan Advanced Settings ger åtkomst till avancerade konfigurationsalternativ via OpenWrt LuCI-gränssnittet. Erfarna användare kan finjustera routerns inställningar och funktioner utöver alternativen i det grundläggande gränssnittet. Det omfattar detaljerade nätverkskonfigurationer, brandväggsinställningar och andra avancerade systemanpassningar. Mer information finns i [Advanced Settings](../../interface_guide/advanced_settings.md).
