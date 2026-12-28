# Användarhandbok för Spitz AX (GL-X3000) {#spitz-ax-gl-x3000-user-guide}

## Produktöversikt {#product-overview}

Spitz AX (GL-X3000) är en Wi-Fi 6-mobilnätsgateway med dubbla SIM-kort för snabba och tillförlitliga anslutningar, särskilt i avlägsna områden och under bilresor. Den erbjuder fyra internetanslutningsmetoder: Cellular (SIM-kort), Ethernet, repeater och internetdelning. Den stöder Multi-WAN (failover och lastbalansering), VPN (OpenVPN och WireGuard), föräldrakontroll, AdGuard Home, portvidarebefordran, Tailscale med mera.

![x3000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/hardware_info/gl-x3000_interface.jpg){class="glboxshadow"}

## Förpackningens innehåll {#package-contents}

- 1 x Spitz AX (GL-X3000)
- 1 x användarhandbok
- 1 x tackkort
- 1 x Ethernet-kabel
- 1 x väggmonteringssats
- 1 x nätadapter
- 4 x adaptrar

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/first_time_setup/x3000_unboxing.jpg){class="glboxshadow"}

## LED-indikatorer {#led-indicators}

Nedan beskrivs LED-lägena för olika händelser. Alla lägen för varje LED finns i [LED-indikatorstatus för GL-X3000](../../faq/led.md#gl-x3000){target="_blank"}.

| Device Status                          | Power                  | Internet               | 2.4GHz                 | 5GHz                   | Cellular               |
| -------------------------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- |
| Internet connected (Cellular active)   | Green On               | Green On               | Green On               | Green On               | Green On               |
| Internet connected (Cellular inactive) | Green On               | Green On               | Green On               | Green On               | Off                    |
| No Internet connection                 | Green On               | Off                    | Green On               | Green On               | Off                    |
| Firmware updating                      | Green On               | Flashing every 0.5s    | Flashing every 0.5s    | Flashing every 0.5s    | Green On               |
| Network reset (press reset for 5s)     | Flashing every 1s      | Green On               | Green On               | Green On               | Green On               |
| Factory reset (press reset for 10s)    | Flashing every 0.25s   | Green On               | Green On               | Green On               | Green On               |

**Tips!** När internetanslutningen är aktiv visar en blinkande LED för 2.4GHz eller 5GHz att Wi-Fi-enheter är anslutna och aktivt överför data.

## Konfigurera Spitz AX {#how-to-set-up-spitz-ax}

Titta på konfigurationsvideon eller följ stegen nedan.

<iframe width="560" height="315" src="https://www.youtube.com/embed/64C7dqHG2EI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

!!! note "Innan du börjar följer du dessa steg (vid anslutning via mobilnät)"

    Minst ett nano-SIM-kort krävs för att ansluta till internet via mobilnätet. Följ dessa steg när nano-SIM-korten är klara:

    1. Aktivera SIM-kortet eller SIM-korten om mobiloperatören kräver det.
    2. Stäng av routern.
    3. Vänd varje SIM-kort så att metallkontakterna är riktade mot routerns ovansida och det avfasade hörnet är uppe till höger. Håll kortet plant och skjut försiktigt in det i kortplatsen tills det klickar på plats. (**Obs!** Endast ett SIM-kort kan vara aktivt åt gången. Det andra fungerar som reserv.)

        Tryck in SIM-kortet igen och släpp det för att ta ut det. Kortet fjädrar ut en bit så att du kan dra ut det.

### 1. Slå på {#1-power-on}

Sätt ihop nätadapterns två delar. Anslut den till routern och till ett eluttag. Routern startar automatiskt.

### 2. Anslut en enhet {#2-connect-device}

Anslut en enhet (t.ex. en stationär eller bärbar dator eller en smartphone) till routern via Wi-Fi eller Ethernet.

- Ethernet

    Anslut enheten till routerns LAN-port med en Ethernet-kabel.

- Wi-Fi

    Öppna Settings -> WLAN på enheten, leta reda på routerns Wi-Fi-nätverksnamn i listan över tillgängliga nätverk och ange lösenordet. Standardnamnet och standardlösenordet för nätverket finns på routerns etikett.

### 3. Logga in på webbadministrationspanelen {#3-log-in-to-web-admin-panel}

Öppna en webbläsare, ange `192.168.8.1` i adressfältet och logga in. Välj språk och ange administratörslösenordet. Klicka sedan på **Apply**.

När du bekräftar Wi-Fi-uppgifterna bör du tänka på att enheten måste anslutas till routerns Wi-Fi igen med de uppdaterade inloggningsuppgifterna om du ändrar Wi-Fi-informationen.

### 4. Konfigurera internet {#4-internet-setup}

**Obs!** Följande anvisningar gäller när du konfigurerar routern via GL.iNet Web Admin Panel. Om du föredrar att använda GL.iNet-appen kan du [hämta appen](https://www.gl-inet.com/app/){target="_blank"} och följa anvisningarna på skärmen.

Konfigurera Spitz AX med någon av de internetanslutningsmetoder som stöds: Cellular, Ethernet, Repeater och Tethering. Om du vill använda funktionen [Multi-WAN](../../interface_guide/multi-wan.md) konfigurerar du fler än en internetanslutningar.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_cellular.jpg){class="glboxshadow"}

    Om SIM-kortet redan sitter i routern bör internetanslutningen upprättas automatiskt. Namnet på mobiloperatören och en grön punkt ska visas i avsnittet Cellular.

    Om anslutningen inte upprättas klickar du på **Auto Setup** om alternativet visas. Mer information finns i [Connect to the Internet via cellular](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models).

    Läs [här](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md) om hur du använder det fysiska eSIM-kortet på en GL.iNet-router.

    Om du stöter på problem kan du läsa [felsökningsguiden för mobilnät](../../faq/cellular_network_troubleshooting_guide.md).

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_ethernet.jpg){class="glboxshadow"}

    Anslut routerns WAN-port till en uppströms enhet, till exempel ett modem, med en Ethernet-kabel.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Ethernet på sidan INTERNET. Mer information finns i [Anslut till internet via en Ethernet-kabel](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_repeater.jpg){class="glboxshadow"}

    1. Leta reda på avsnittet Repeater på sidan INTERNET i webbadministrationspanelen och klicka på **Connect**.
    2. Välj ett Wi-Fi-nätverk bland de tillgängliga nätverken.
    3. Ange lösenordet och klicka sedan på **Apply**.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Repeater på sidan INTERNET. Mer information finns i [Anslut till internet via ett befintligt Wi-Fi-nätverk](../../interface_guide/internet_repeater.md).

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_tethering.jpg){class="glboxshadow"}

    1. Anslut den mobila enheten (t.ex. en smartphone eller USB-dongel) till routerns USB-port med en USB-kabel.
    2. Öppna Settings på den mobila enheten och aktivera USB Tethering.
    3. Klicka på **Connect** i avsnittet Tethering på sidan INTERNET i webbadministrationspanelen.

    När internetanslutningen har upprättats visas en grön punkt i avsnittet Tethering på sidan INTERNET. Mer information finns i [Anslut till internet via internetdelning med USB](../../interface_guide/internet_tethering.md).

---

Följande avsnitt beskriver varje meny i navigeringsfältet till vänster i webbadministrationspanelen för Spitz AX.

## Internet {#internet}

Gå till **INTERNET** till vänster i webbadministrationspanelen.

Den här sidan visar routerns internetanslutningsstatus, Wi-Fi-status och antalet anslutna enheter. Du kan också konfigurera upp till fyra metoder för internetåtkomst: Ethernet, Repeater, Tethering och Cellular, beroende på routermodell. Du kan använda Setup Wizard för att få hjälp med att konfigurera internetåtkomsten. Mer information finns i [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Gå till **WIRELESS** till vänster i webbadministrationspanelen.

På sidan Wireless kan du konfigurera inställningarna för Wi-Fi-nätverk på 5 GHz och 2.4 GHz. Du kan bland annat aktivera Wi-Fi, ange sändningseffekt och Wi-Fi-namn (SSID), aktivera slumpmässig BSSID, välja Wi-Fi-säkerhetsläge och lösenord, konfigurera SSID-synlighet samt välja Wi-Fi-läge, bandbredd och kanal. Mer information finns i [Wireless](../../interface_guide/wireless_v4.8.md).

## Clients {#clients}

Gå till **CLIENTS** till vänster i webbadministrationspanelen.

På sidan Clients visas information om anslutna enheter. För varje klient visas namn, IP- och MAC-adresser, nedladdnings- och uppladdningshastighet samt total trafik. Du kan även blockera klienten eller utföra andra åtgärder. Mer information finns i [Clients](../../interface_guide/clients.md).

## Molntjänster {#cloud-services}

Gå till **CLOUD SERVICES** till vänster i webbadministrationspanelen.

=== "GoodCloud"

    GL.iNets tjänst [GoodCloud](https://www.goodcloud.xyz){target="_blank"} är ett enkelt sätt att fjärransluta till och hantera GL.iNet-routrar. Mer information finns i [GoodCloud](../../interface_guide/cloud.md).

=== "AstroWarp"

    AstroWarp är en avancerad nätverksplattform för smidiga fjärrnätverk och fjärrhantering av enheter. AstroWarp är särskilt utvecklat för integrering med GL.iNet-routrar och stöder heltäckande enhetshantering i hela nätverk, med styrning av både överordnade och underordnade enheter. Genom att fokusera på nätverksomfattande hantering och framtida stöd för styrning på maskinvarunivå erbjuder AstroWarp en robust och tillförlitlig lösning för enhetshantering och säkra, stabila nätverk. Mer information finns i [AstroWarp](../../interface_guide/astrowarp.md).

## VPN {#vpn}

Gå till **VPN** till vänster i webbadministrationspanelen.

Ett VPN (virtuellt privat nätverk) skapar en säker, krypterad tunnel mellan din enhet och VPN-servern. Det ger ett extra lager av integritet och säkerhet för VPN-klienten och låter dig nå ett fjärrnätverk på VPN-serverns sida.

OpenVPN är ett VPN-protokoll med öppen källkod som använder teknik för virtuella privata nätverk för att upprätta säkra plats-till-plats- eller punkt-till-punkt-anslutningar.

WireGuard® är ett enkelt, snabbt och modernt VPN som använder avancerad kryptografi. Det är avsett att vara snabbare, enklare, smidigare och mer användbart än IPSec, utan den tillhörande komplexiteten.

Klicka på flikarna nedan för mer information om VPN-funktioner på GL.iNet-routrar.

=== "VPN Dashboard"

    VPN Dashboard visar information om VPN-anslutningen, till exempel routningsregler, ansluten server, trafikstatistik, klientens virtuella IP-adress och anslutningslogg. Du kan även konfigurera avancerade inställningar som VPN Kill Switch, IP-maskering och MTU. Mer information finns i [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "OpenVPN Client"

    På sidan OpenVPN Client kan du logga in på den integrerade VPN-tjänsten NordVPN och hämta dess profiler för VPN-anslutning. Om du prenumererar på andra VPN-tjänster kan du även ladda upp dina konfigurationsfiler manuellt. Mer information finns i [OpenVPN Client](../../interface_guide/openvpn_client.md).

=== "OpenVPN Server"

    På sidan OpenVPN Server kan du konfigurera routern som en OpenVPN-server. Du kan ändra parametrar som tunnelns IP-adress, överföringsprotokoll, lyssningsport och autentiseringsmetod direkt på sidan innan du exporterar konfigurationsfilen som klienten använder för att ansluta. Mer information finns i [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Client"

    På sidan WireGuard Client kan du logga in på integrerade VPN-tjänster och hämta deras profiler för VPN-anslutning. Om du prenumererar på andra VPN-tjänster kan du även ladda upp dina konfigurationsfiler manuellt. Mer information finns i [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "WireGuard Server"

    På sidan WireGuard Server kan du konfigurera routern som en WireGuard-server. Du kan ändra parametrar som Tunnel IP, Listen Port och PrivateKey&PublicKey direkt på sidan innan du exporterar konfigurationsfilen som klienten använder för att ansluta. Mer information finns i [WireGuard Server](../../interface_guide/wireguard_server.md).

=== "Tor"

    Tor, en förkortning av The Onion Router, är ett integritetsfokuserat nätverk som möjliggör anonym kommunikation över internet. Internettrafiken dirigeras genom flera servrar (noder) som drivs av frivilliga för att dölja användarens plats och aktivitet. Det gör det svårt att spåra aktiviteter online. Mer information finns i [Konfigurera Tor](../../interface_guide/tor.md).

## Program {#applications}

Gå till **APPLICATIONS** till vänster i webbadministrationspanelen.

=== "Plug-ins"

    Ett insticksprogram är en programvarukomponent som lägger till särskilda funktioner i ett befintligt datorprogram. På så sätt kan programmets funktioner anpassas och utökas. Mer information finns i [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) identifierar och uppdaterar automatiskt IP-adressen som är kopplad till en domän i realtid. Tjänsten kopplar ett domännamn till routerns dynamiska offentliga IP-adress, så att du kan fjärransluta till nätverket utan en statisk IP-adress. Mer information finns i [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Nätverkslagring är en central lösning för datalagring där flera användare och enheter kan komma åt och dela filer via ett nätverk. Mer information finns i [Network Storage](../../interface_guide/network_storage.md).

=== "AdGuard Home"

    AdGuard Home är en lösning som blockerar annonser och spårare i hela nätverket. Den fungerar som en DNS-server som filtrerar oönskat innehåll på alla enheter som är anslutna till hemnätverket. Mer information finns i [AdGuard Home](../../interface_guide/adguardhome.md).

<br>

=== "Parental Control"

    Föräldrakontroll är en grupp inställningar som hjälper dig att hantera och styra dina barns enheter. De kan bland annat begränsa deras skärmtid och åtkomst till visst innehåll. Mer information finns i [Parental controls](../../interface_guide/parental_control.md).

=== "ZeroTier"

    ZeroTier är en programvarudefinierad nätverkslösning som låter dig skapa säkra virtuella nätverk över internet och ansluta enheter som om de fanns i samma lokala nätverk. Mer information finns i [ZeroTier](../../interface_guide/zerotier.md).

=== "Tailscale"

    Tailscale är en VPN-tjänst som ger dig åtkomst till dina enheter och program oavsett var du befinner dig. Mer information finns i [Tailscale](../../interface_guide/tailscale.md).

=== "eSIM Management"

    Med eSIM Management kan du kontrollera statusen för det fysiska eSIM-kortet och hantera eSIM-profiler. Det består av två delar: Current eSIM Status och eSIM Profile List. Mer information finns i [eSIM Management](../../interface_guide/esim_management.md).

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Nätverksinställningar {#network-settings}

Gå till **NETWORK SETTINGS** till vänster i webbadministrationspanelen.

=== "Port forwarding"

    Portvidarebefordran gör det möjligt för fjärrservrar och enheter på internet att få åtkomst till enheter i ett privat nätverk. Information om hur du konfigurerar portvidarebefordran finns i [Port Forwards](../../interface_guide/port_forwarding.md).

=== "Multi-WAN"

    Multi-WAN är en nätverksfunktion som gör att du kan konfigurera routern med flera internetanslutningar (t.ex. mobilnät, repeater och Ethernet) samtidigt. Om den aktuella internetanslutningen slutar fungera växlar routern automatiskt till en annan internetanslutning. Det ger en smidig och oavbruten internetåtkomst. Mer information finns i [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN, eller Local Area Network, är ett nätverk som ansluter datorer och enheter inom ett begränsat geografiskt område, till exempel ett hem eller ett kontor. Det möjliggör snabb dataöverföring och resursdelning, så att enheterna kan kommunicera effektivt med varandra. Mer information finns i [Lan Tutorial](../../interface_guide/lan.md).

=== "Guest Network"

    Du kan ange ett subnät inom de privata IPv4-adressintervallen 192.168.0.0/16, 172.16.0.0/12 eller 10.0.0.0/8, ange IP-adresserna för gateway och nätmask samt konfigurera säkerhetsinställningar som AP-isolering för gästnätverket. Mer information finns i [Guest Network](../../interface_guide/guest_network.md).

<br>

=== "DNS"

    På sidan DNS kan du ange anpassade DNS-servrar, aktivera skydd mot DNS-rebinding-attacker, åsidosätta DNS-inställningarna för alla klienter och tillåta att anpassad DNS åsidosätter VPN-DNS. Du kan använda DNS-servrar som hämtas automatiskt från uppströmsenheter eller ange anpassade DNS-servrar manuellt. Mer information finns i [DNS](../../interface_guide/dns.md).

=== "Ethernet Port"

    På sidan Ethernet Port kan du konfigurera WAN- och LAN-portarna, ange Ethernet för WAN/LAN-gränssnittet, ange MAC-läge och MAC-adress för WAN-gränssnittet samt visa nätverksportens förhandlade hastighet. Mer information finns i [Ethernet Port](../../interface_guide/ethernet_port.md).

=== "Network Mode"

    Nätverksläge avser de konfigurationsinställningar som avgör hur en enhet ansluter till ett nätverk och kommunicerar med andra enheter. Mer information finns i [Network Mode](../../interface_guide/network_mode.md).

=== "IPv6"

    IPv6, eller Internet Protocol version 6, är den senaste versionen av internetprotokollet och är avsett att ersätta IPv4. Det erbjuder ett mycket större adressutrymme med ett praktiskt taget obegränsat antal unika IP-adresser, vilket är viktigt för att hantera det växande antalet enheter som är anslutna till internet. Mer information finns i [IPV6](../../interface_guide/ipv6.md).

<br>

=== "Drop-in Gateway"

    Drop-in Gateway utökar huvudrouterns funktioner med funktioner som den kanske saknar, däribland AdGuard Home, krypterad DNS och VPN. Mer information finns i [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "IGMP Snooping"

    IGMP snooping är en teknik för nätverksoptimering som används i Ethernet-switchar för att hantera och styra multicast-trafik. Mer information finns i [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Acceleration"

    Maskinvaruacceleration innebär att specialiserade maskinvarukomponenter utför vissa uppgifter effektivare än generella processorer. Mer information finns i [Network Acceleration](../../interface_guide/network_acceleration.md).

=== "NAT Settings"

    På sidan NAT Settings kan du aktivera eller inaktivera funktionerna Full Cone NAT och SIP ALG (Application Layer Gateway). Mer information finns i [NAT Settings](../../interface_guide/nat_settings.md).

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

=== "Upgrade"

    På sidan Upgrade kan du uppdatera routerns firmware till den senaste versionen för att få bättre prestanda, högre säkerhet och nya funktioner. Sidan erbjuder fyra uppgraderingsalternativ:

    * Firmware Online Upgrade: Sök automatiskt efter den senaste firmwareversionen på tillverkarens server. Du kan installera den senaste versionen om den är tillgänglig online.
    * Firmware Local Upgrade: Ladda upp en firmwarefil manuellt från datorn för att uppdatera routern. På så sätt styr du uppgraderingsversionen och tidpunkten.
    * Module Online Upgrade: Sök automatiskt efter den senaste versionen av 4G/5G-modulen på tillverkarens server. Du kan installera den senaste versionen om den är tillgänglig online.
    * Module Local Upgrade: Ladda upp en modulfil manuellt från datorn för att uppdatera 4G/5G-modulen.

    Med dessa alternativ kan du hålla routern uppdaterad med de senaste förbättringarna och korrigeringarna. Mer information finns i [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    På sidan Scheduled Tasks kan du automatisera olika routerfunktioner enligt ett fördefinierat schema för enklare och effektivare användning. Sidan innehåller bland annat följande funktioner:

    * LED Display Schedule: Ange ett schema som automatiskt slår på eller av routerns LED-lampor och minskar ljusstörningar under vissa tider.
    * Schedule Reboot: Konfigurera routern så att den startas om automatiskt med angivna intervall för att upprätthålla optimal prestanda och stabilitet.
    * 5GHz Wi-Fi Status Schedule: Ange ett schema som styr Wi-Fi-bandet 5GHz för bättre hantering av nätverkets tillgänglighet och strömförbrukning.
    * 2.4GHz Wi-Fi Status Schedule: Ange ett schema som styr Wi-Fi-bandet 2.4GHz för bättre hantering av nätverkets tillgänglighet och strömförbrukning.

    Dessa schemaläggningsalternativ ger dig större kontroll över routerns funktioner, så att den kan uppfylla dina särskilda behov och önskemål. Mer information finns i [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Time Zone"

    På sidan Time Zone kan du ange rätt tidszon för routern. Då tidsstämplas alla schemalagda uppgifter, loggar och systemhändelser korrekt enligt din lokala tid. Inställningen är viktig för korrekta register och för att tidsbaserade konfigurationer ska köras på rätt sätt. Mer information finns i [Time Zone](../../interface_guide/time_zone.md).

<br>

=== "Log"

    Sidan Log ger åtkomst till olika loggar som registrerar routerns aktiviteter och händelser. De hjälper till vid felsökning och prestandaövervakning. Sidan innehåller:

    * System Log: Detaljerade loggar över händelser och aktiviteter på systemnivå.
    * Kernel Log: Loggar som rör kärnans åtgärder och händelser.
    * Crash Log: Poster över systemkrascher och fel som är användbara vid diagnostisering av allvarliga problem.
    * Cloud Log: Loggar över interaktioner och aktiviteter som rör GoodCloud-tjänster som är integrerade med routern.
    * Nginx Log: Loggar från Nginx-webbservern, om den används av routern, med information om webbtrafik och serveråtgärder.

    Sidan har dessutom knappen Export Log, som låter dig exportera alla insamlade loggar för analys av den tekniska supporten. Funktionen är mycket användbar för diagnostisering av komplicerade problem och för att få professionell hjälp. Mer information finns i [Log](../../interface_guide/log.md).

=== "Security"

    På sidan Security kan du konfigurera olika säkerhetsinställningar för att skydda nätverket och routern mot obehörig åtkomst. Sidan innehåller alternativ för:

    * Admin Password: Ange eller ändra lösenordet för routerns administratörsgränssnitt så att endast behöriga användare kan ändra inställningarna.
    * Local Access Control: Hantera och begränsa åtkomsten till routerns gränssnitt från enheter som är anslutna till det lokala nätverket.
    * Remote Access Control: Konfigurera och begränsa åtkomsten till routerns gränssnitt från fjärrplatser via internet för att förbättra skyddet mot externa hot.
    * Open Ports on Router: Styr vilka portar som är öppna på routern för att begränsa möjliga sårbarheter och obehörig åtkomst.

    Dessa inställningar hjälper dig att upprätthålla en säker nätverksmiljö som skyddar både routern och anslutna enheter. Mer information finns i [Security](../../interface_guide/security.md).

=== "Reset Firmware"

    På sidan Reset Firmware kan du återställa routerns aktuella firmwareversion till standardinställningarna. Alla anpassade konfigurationer raderas. Processen återställer routern till standardinställningarna för den installerade firmwareversionen. Det kan vara användbart vid felsökning av återkommande problem eller om du vill börja om med standardkonfigurationen för aktuell firmware. Mer information finns i [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Advanced Settings"

    Sidan Advanced Settings ger åtkomst till avancerade konfigurationsalternativ via OpenWrt LuCI-gränssnittet. Erfarna användare kan finjustera routerns inställningar och funktioner utöver alternativen i det grundläggande gränssnittet. Det omfattar detaljerade nätverkskonfigurationer, brandväggsinställningar och andra avancerade systemanpassningar. Mer information finns i [Advanced Settings](../../interface_guide/advanced_settings.md).
