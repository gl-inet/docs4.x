# Användarhandbok för Mango 2 (GL-MG1300) {#mango-2-gl-mg1300-user-guide}

## Produktöversikt {#product-overview}

Mango 2 (GL-MG1300) är GL.iNets första Wi‑Fi 5-minireserouter med dubbla band och en mycket tunn, bärbar design. Den levererar teoretiska hastigheter på 400 Mbps (2.4 GHz) och 866 Mbps (5 GHz) med en 2×2 MIMO-konfiguration. OpenVPN och WireGuard är förinstallerade. Routern stöder över 30 VPN-tjänster som krypterar nätverkstrafiken när VPN-klienten är aktiverad och möjliggör fjärrhantering via GoodCloud, vilket ger en god balans mellan prestanda, praktisk användning och säkerhet.

![mg1300 illustration](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/mg1300_overview.jpg){class="glboxshadow"}

## Förpackningens innehåll {#package-contents}

- 1 x Mango 2 (GL-MG1300)
- 1 x användarhandbok
- 1 x USB-C-till-USB-C-strömkabel
- 1 x tackkort

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/unboxing.png){class="glboxshadow"}

Titta på uppackningsvideon för Mango 2 nedan.

<iframe width="560" height="315" src="https://www.youtube.com/embed/xwHgLdWPwPc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Konfigurera Mango 2 {#how-to-set-up-mango-2}

Titta på installationsvideon eller följ stegen nedan.

<iframe width="560" height="315" src="https://www.youtube.com/embed/-dct81JynMY" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Slå på {#1-power-on}

Anslut USB Type-C-strömkabeln till routerns strömport. Anslut den andra änden till en 5V/2A-nätadapter (medföljer inte) och anslut adaptern till ett eluttag.

### 2. Anslut en enhet {#2-connect-device}

Anslut en enhet (t.ex. en stationär eller bärbar dator eller en smartphone) till routern via Wi-Fi eller Ethernet.

- Ethernet

    Anslut enheten till routerns LAN-port med en Ethernet-kabel.

- Wi-Fi

    Öppna Settings -> WLAN på enheten, leta reda på routerns Wi-Fi-nätverksnamn i listan över tillgängliga nätverk och ange lösenordet. Standardnamnet och standardlösenordet för nätverket finns på etiketten på routerns undersida.

### 3. Logga in på webbadministrationspanelen {#3-log-in-to-web-admin-panel}

Öppna en webbläsare, ange `192.168.8.1` i adressfältet och logga in. Välj språk och ange administratörslösenordet. Klicka sedan på **Apply**.

Observera att enheten måste anslutas till routerns Wi-Fi igen med de uppdaterade inloggningsuppgifterna om du ändrar Wi-Fi-informationen.

### 4. Konfigurera internet {#4-internet-setup}

**Obs!** Följande anvisningar gäller när du konfigurerar routern via GL.iNet Web Admin Panel. Om du föredrar att använda GL.iNet-appen kan du [hämta appen](https://www.gl-inet.com/app/){target="_blank"} och följa anvisningarna på skärmen.

Konfigurera Mango 2 med någon av de internetanslutningsmetoder som stöds: Ethernet, Repeater, Tethering och Cellular. Om du vill använda funktionen [Multi-WAN](../../interface_guide/multi-wan.md) konfigurerar du fler än en internetanslutningar.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_ethernet.png){class="glboxshadow"}

    Anslut WAN-porten på Mango 2 till en uppströms enhet (t.ex. ett modem) med en Ethernet-kabel.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Ethernet på sidan INTERNET.

    Detaljerade anvisningar finns i [Anslut till internet via en Ethernet-kabel](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_repeater.png){class="glboxshadow"}

    1. Leta reda på avsnittet Repeater på sidan INTERNET i webbadministrationspanelen och klicka på **Connect**.
    2. Välj ett Wi-Fi-nätverk bland de tillgängliga nätverken.
    3. Ange lösenordet och klicka sedan på **Apply**.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Repeater på sidan INTERNET.

    Detaljerade anvisningar finns i [Anslut till internet via ett befintligt Wi-Fi-nätverk](../../interface_guide/internet_repeater.md).

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_tethering.png){class="glboxshadow"}

    1. Anslut den mobila enheten (t.ex. en smartphone eller USB-dongel) till routerns USB-port med en USB-kabel.
    2. Öppna Settings på den mobila enheten och aktivera **USB Tethering** eller **Personal Hotspot**. På iPhone trycker du på **Trust This Device** om du uppmanas att göra det.
    3. Klicka på **Connect** i avsnittet Tethering på sidan INTERNET i webbadministrationspanelen.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Tethering på sidan INTERNET.

    Detaljerade anvisningar finns i [Anslut till internet via internetdelning med USB](../../interface_guide/internet_tethering.md).

=== "Cellular"

     ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_cellular.png){class="glboxshadow"}

    Till Mango 2 kan du ansluta ett USB-C-modem direkt eller använda en USB-C-till-USB-A-adapter för att ansluta ett USB-A-modem.

    Anslut ett USB-modem för mobilnät till USB-porten på Mango 2. På så sätt kan internetanslutningen från USB-modemet delas med alla anslutna enheter.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Cellular på sidan INTERNET.

    Detaljerade anvisningar finns i [Connect to the Internet via cellular](../../interface_guide/internet_cellular.md).

---

Följande avsnitt beskriver varje meny i navigeringsfältet till vänster i webbadministrationspanelen för Mango 2.

## Internet {#internet}

Gå till **INTERNET** till vänster i webbadministrationspanelen.

Den här sidan visar routerns internetanslutningsstatus, Wi-Fi-status och antalet anslutna enheter. Du kan också konfigurera upp till fyra metoder för internetåtkomst: Ethernet, Repeater, Tethering och Cellular, beroende på routermodell. Du kan använda Setup Wizard för att få hjälp med att konfigurera internetåtkomsten. Mer information finns i [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Gå till **DNS** till vänster i webbadministrationspanelen.

Routerns DNS-inställningar styr hur domännamn översätts till IP-adresser. På den här sidan kan du använda DNS-servrar som hämtas automatiskt från uppströmsenheter eller ange egna servrar. Du kan också konfigurera DNS-alternativ och redigera statiska värdregler. Mer information finns i [DNS](../../interface_guide/dns_v4.11.md).

## Wireless {#wireless}

Gå till **WIRELESS** till vänster i webbadministrationspanelen.

På sidan Wireless kan du konfigurera Wi-Fi-nätverken på Mango 2, däribland Main Network, Guest Network och IoT Network. Varje nätverk stöder banden 2.4 GHz och 5 GHz, som du kan konfigurera separat. Mer information finns i [Wireless](../../interface_guide/wireless.md).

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

    GoodPAS är en nätverksfunktion för sömlös fjärråtkomst och enhetshantering. Den använder AmneziaWG-protokollet med trafikobfuskering för att minska risken för att VPN-anslutningar upptäcks och avlyssnas. Med GoodPAS kan du upprätta säkra anslutningar mellan en Main Node och en eller flera Client Nodes. Mango 2 kan fungera som Client Node och ansluta till en Main Node. Om du konfigurerar en Main Node i hemnätverket kan enheter som är anslutna till Mango 2 få fjärråtkomst till hemnätverket och routa internettrafik genom det. Mer information finns i [GoodPAS](../../interface_guide/goodpas_4.11.md).

## VPN {#vpn}

Gå till **VPN** till vänster i webbadministrationspanelen.

Ett VPN (virtuellt privat nätverk) skapar en säker, krypterad tunnel mellan din enhet och VPN-servern. Det ger VPN-klienten ett extra lager av integritet och säkerhet och låter dig få åtkomst till ett fjärrnätverk på VPN-serverns sida.

Klicka på flikarna nedan för att läsa om VPN-funktionerna på GL.iNet-routrar.

=== "VPN Dashboard"

    VPN-instrumentpanelen visar anslutningsuppgifter som routningsregler, ansluten server, trafikstatistik, klientens virtuella IP-adress och anslutningslogg. Du kan också konfigurera avancerade inställningar som VPN Kill Switch, IP-maskering och MTU. Mer information finns i [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    På sidan VPN Client Profile kan du hantera VPN-klientanslutningar enklare. Du kan logga in på vissa integrerade VPN-tjänster och enkelt hämta deras profiler för VPN-anslutningen, eller manuellt ladda upp konfigurationsfiler som du har exporterat från en annan VPN-leverantörs webbplats. Mer information finns i [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Om du vill konfigurera routern som OpenVPN-klient, se [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Om du vill konfigurera routern som WireGuard-klient, se [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN är ett VPN-protokoll med öppen källkod som använder tekniker för virtuella privata nätverk för att upprätta säkra plats-till-plats- eller punkt-till-punkt-anslutningar.

    Mango 2 och andra GL.iNet-routrar stöder OpenVPN-protokollet och kan konfigureras som OpenVPN-server. Mer information finns i [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® är ett enkelt, snabbt och modernt VPN som använder avancerad kryptografi. Målet är att vara snabbare, enklare, resurssnålare och mer användbart än IPSec, utan dess komplexitet.

    Mango 2 och andra GL.iNet-routrar stöder WireGuard-protokollet och kan konfigureras som WireGuard-server. Mer information finns i [WireGuard Server](../../interface_guide/wireguard_server.md).

## Network {#network}

Gå till **NETWORK** till vänster i webbadministrationspanelen.

=== "Multi-WAN"

    Multi-WAN är en nätverksfunktion som gör att du kan konfigurera routern med flera internetanslutningar (t.ex. mobilnät, repeater och Ethernet) samtidigt. Om den aktuella internetanslutningen slutar fungera växlar routern automatiskt till en annan internetanslutning. Det ger en smidig och oavbruten internetåtkomst. Mer information finns i [Multi-WAN](../../interface_guide/multi-wan.md).


=== "LAN"

    På sidan LAN kan du konfigurera och hantera Main Network, Guest Network, IoT Network och anpassade VLAN-nätverk centralt. Du kan skapa och hantera flera subnät för att isolera olika typer av enheter eller trafik. Mer information finns i [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    På sidan Ethernet Port kan du visa anslutningsstatusen för varje port, hantera Ethernet-portroller (WAN/LAN) och visa uppgifter som MAC-adress och förhandlad hastighet. Du kan också tilldela fysiska portar till de subnät som du har skapat. Mer information finns i [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

<br>

=== "IPv6"

    IPv6, eller Internet Protocol version 6, är den senaste versionen av internetprotokollet och är avsett att ersätta IPv4. Det erbjuder ett mycket större adressutrymme med ett praktiskt taget obegränsat antal unika IP-adresser, vilket är viktigt för att hantera det växande antalet enheter som är anslutna till internet. Mer information finns i [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping är en teknik för nätverksoptimering som används i Ethernet-switchar för att hantera och styra multicast-trafik. Mer information finns i [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    På sidan Network Mode kan du konfigurera routerns driftroll för olika nätverksbehov. Du kan välja mellan lägen för allt från Wi-Fi-täckning i hemmet till multilänknätverk på företagsnivå. Varje läge aktiverar eller inaktiverar särskilda routerfunktioner för att optimera prestandan. Mer information finns i [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    Nätverksacceleration kan minska processorbelastningen och påskynda vidarebefordran av trafikpaket. Mer information finns i [Network Acceleration](../../interface_guide/network_acceleration.md).

## Flow Control {#flow-control}

Gå till **FLOW CONTROL** till vänster i webbadministrationspanelen. Här kan du aktivera Parental Control.

Du kan ange tider då internetåtkomsten ska blockeras för enheter som ditt barn ofta använder, till exempel smartphones och surfplattor, och blockera olämpliga appar och webbplatser. På så sätt skyddar du barnets sömnkvalitet och miljö på nätet. Mer information finns i [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Security {#security}

Gå till **SECURITY** till vänster i webbadministrationspanelen.

=== "Port Forwarding"

    Portvidarebefordran gör det möjligt för fjärrservrar och enheter på internet att få åtkomst till enheter i ett privat nätverk. Mer information finns i [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Med Admin Access kan du konfigurera olika säkerhetsinställningar som skyddar nätverket och routern mot obehörig åtkomst. Mer information finns i [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    På sidan NAT Mode kan du aktivera eller inaktivera funktionerna Full Cone NAT och SIP ALG (Application Layer Gateway). Mer information finns i [NAT Mode](../../interface_guide/nat_settings.md).

## Program {#applications}

Gå till **APPLICATIONS** till vänster i webbadministrationspanelen.

=== "Plug-ins"

    Ett insticksprogram är en programvarukomponent som lägger till särskilda funktioner i ett befintligt datorprogram. På så sätt kan programmets funktioner anpassas och utökas. Mer information finns i [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) identifierar och uppdaterar automatiskt IP-adressen som är kopplad till en domän i realtid. Tjänsten kopplar ett domännamn till routerns dynamiska offentliga IP-adress, så att du kan fjärransluta till nätverket utan en statisk IP-adress. Mer information finns i [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Nätverkslagring är en central lösning för datalagring där flera användare och enheter kan komma åt och dela filer via ett nätverk. Mer information finns i [Network Storage](../../interface_guide/network_storage.md).

=== "Tailscale"

    Tailscale är en VPN-tjänst som ger dig åtkomst till dina enheter och program oavsett var du befinner dig. Mer information finns i [Tailscale](../../interface_guide/tailscale.md).

## System {#system}

Gå till **SYSTEM** till vänster i webbadministrationspanelen.

=== "Overview"

    Sidan Overview ger en heltäckande översikt över routerns aktuella status och prestandamätvärden. På sidan kan du visa:

    * CPU Average Load: Övervaka den genomsnittliga belastningen på routerns processor för att bedöma prestandan och identifiera möjliga flaskhalsar.
    * Memory Usage: Kontrollera hur mycket av routerns minne som används för att underlätta resurshanteringen.
    * LED Control: Slå på eller av routerns LED-lampor för att anpassa enhetens visuella indikatorer.
    * Flash: Visa användningen av routerns flashlagring och kontrollera att det finns tillräckligt med utrymme för firmware och konfigurationsdata.
    * Device Info: Visa detaljerad information om routersystemet, däribland drifttid, värdnamn, modell, arkitektur, OpenWrt-version, kärnversion, enhets-ID, enhetens MAC-adress och enhetens serienummer.
    * External Storage: Kontrollera statusen för externa lagringsenheter som är anslutna till routern, till exempel USB-enheter och TF-kort.

    Dessa funktioner ger viktig information och viktiga kontroller som hjälper dig att effektivt hantera och övervaka routern. Mer information finns i [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    På sidan Admin Password kan du ange eller ändra lösenordet för routerns administratörsgränssnitt. Lösenordet måste uppfylla följande krav:

    * Minst 10 och högst 63 tecken.
    * Bokstäver (skiftlägeskänsliga), siffror och symbolerna `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ `` tillåts.
    * Minst två av följande teckentyper krävs: versaler, gemener, siffror och symboler.

    Mer information finns i [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    På sidan Upgrade kan du uppdatera routerns firmware till den senaste versionen för att få bättre prestanda, högre säkerhet och nya funktioner. Sidan erbjuder två uppgraderingsalternativ:

    * Firmware Online Upgrade: Sök automatiskt efter den senaste firmwareversionen på tillverkarens server. Du kan installera den senaste versionen om den är tillgänglig online.
    * Firmware Local Upgrade: Ladda upp en firmwarefil manuellt från datorn för att uppdatera routern. På så sätt styr du uppgraderingsversionen och tidpunkten.

    Med dessa alternativ kan du hålla routern uppdaterad med de senaste förbättringarna och korrigeringarna. Mer information finns i [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    På sidan Scheduled Tasks kan du automatisera olika routerfunktioner enligt ett fördefinierat schema för enklare och effektivare användning. Sidan innehåller bland annat följande funktioner:

    * LED Control: Slå på eller av routerns LED-lampor för att anpassa enhetens visuella indikatorer.
    * Schedule Reboot: Konfigurera routern så att den startas om automatiskt med angivna intervall för att upprätthålla optimal prestanda och stabilitet.
    * Wi-Fi Status Schedule: Ange ett schema som styr banden 5GHz/2.4GHz för bättre hantering av nätverkets tillgänglighet och strömförbrukning.

    Dessa schemaläggningsalternativ ger dig större kontroll över routerns funktioner, så att den kan uppfylla dina särskilda behov och önskemål. Mer information finns i [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Time Zone"

    På sidan Time Zone kan du ange rätt tidszon för routern. Då tidsstämplas alla schemalagda uppgifter, loggar och systemhändelser korrekt enligt din lokala tid. Inställningen är viktig för korrekta register och för att tidsbaserade konfigurationer ska köras på rätt sätt. Mer information finns i [Time Zone](../../interface_guide/time_zone.md).

=== "Toggle Button Settings"

    På sidan Toggle Button Settings kan du konfigurera routerns fysiska växlingsknapp och tilldela den särskilda funktioner för snabb åtkomst och styrning. Funktionen ger praktiska genvägar till vanliga uppgifter och inställningar och förenklar routerhanteringen. Mer information finns i [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

---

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
