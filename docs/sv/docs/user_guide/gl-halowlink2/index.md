# Användarguide för HaLowLink 2 {#halowlink-2-user-guide}

## Produktöversikt {#product-overview}

HaLowLink 2 är en Wi-Fi HaLow-router med lång räckvidd för IoT-anslutningar i bostäder, på gårdar, i lager och i fristående byggnader. Wi-Fi HaLow bygger på IEEE 802.11ah och använder frekvensbandet under 1 GHz för längre räckvidd och bättre genomträngning av väggar och andra hinder än vanlig Wi-Fi på högre frekvenser. HaLowLink 2 kombinerar Wi-Fi HaLow med 2.4 GHz Wi-Fi och Ethernet-anslutningar för WAN/LAN. Använd den för att ansluta HaLow-kompatibla enheter, eller parkoppla två enheter för att utöka nätverket till vanliga Wi-Fi-enheter och kabelanslutna enheter på en avlägsen plats.

![Produktöversikt för HaLowLink 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## Konfigurera HaLowLink 2 {#how-to-set-up-halowlink-2}

### 1. Installera antennen {#1-install-the-antenna}

1. Fäst HaLow-antennen i routerns antennanslutning.
2. Sätt routern i stativet och håll antennen upprätt.
3. Slå på routern med en 5V/2A-strömadapter och vänta tills den har startat.

![Installera antennen](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Anslut din enhet {#2-connect-your-device}

Anslut din enhet, till exempel en dator eller smartphone, till den HaLowLink 2 som du konfigurerar med någon av metoderna nedan.

- **Ethernet:** Anslut enheten till routerns **LAN**-port med en Ethernet-kabel.
- **Wi-Fi:** Gå till Settings -> WLAN på enheten och leta upp HaLowLink 2:s Wi-Fi-nätverksnamn (**SSID**) i listan över tillgängliga nätverk. Ange **Wi-Fi Key** för att ansluta. Standardnamnet och lösenordet står på etiketten på undersidan av HaLowLink 2.

!!! Tip

    Vanliga telefoner och bärbara datorer ansluter till HaLowLink 2 via dess 2.4 GHz Wi-Fi eller LAN-port. För att ansluta till nätverket Sub-1 GHz Wi-Fi HaLow krävs en HaLow-kompatibel enhet.

### 3. Logga in på webbadministrationspanelen {#3-log-in-to-web-admin-panel}

Öppna en webbläsare på den anslutna enheten och ange [http://192.168.8.1](http://192.168.8.1) i adressfältet. Följ anvisningarna på skärmen för att ange ett administratörslösenord, konfigurera Wi-Fi-nätverken och slutföra den första installationen.

![Webbinloggning: administratörslösenord](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Ange administratörslösenordet)</small>

![Webbinloggning: Wi-Fi-nätverk](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Konfigurera Wi-Fi-nätverken)</small>

### 4. Konfigurera routerns internetanslutning {#4-router-internet-setup}

Anslut HaLowLink 2-routern till internet via Ethernet eller Repeater. Om du vill använda Multi-WAN för redundansväxling (failover) eller lastbalansering av internetanslutningen konfigurerar du både Ethernet och Repeater.

=== "Ethernet"

    1. Anslut **WAN**-porten på HaLowLink 2 till ett modem eller en uppströmsrouter med en Ethernet-kabel.
    2. Om anslutningen är aktiv lyser statuslampan på HaLowLink 2-enheten med fast grönt sken.
    3. Logga in på webbadministrationspanelen för HaLowLink 2 och gå till **INTERNET** -> **Ethernet**. Om anslutningen är aktiv visas Ethernet-uppgifter som IP-adress och gateway här.

=== "Repeater"

    1. Logga in på webbadministrationspanelen för HaLowLink 2 och gå till **INTERNET** -> **Repeater**.
    2. Klicka på **Connect** för att söka efter Wi-Fi-nätverk i närheten.
    3. Välj uppströmsrouterns Wi-Fi i listan över tillgängliga nätverk, ange rätt lösenord och anslut.
    4. Om anslutningen är aktiv lyser statuslampan på HaLowLink 2-enheten med fast grönt sken, och Repeater-uppgifter som IP-adress och gateway visas på sidan INTERNET.

### 5. Anslut enheter till HaLowLink 2 {#5-connect-to-halowlink-2}

Anslut kameran, sensorn, datorn eller en annan enhet till HaLowLink 2 via en **Ethernet-kabel**, **2.4 GHz Wi-Fi** eller **HaLow Sub-1 GHz Wi-Fi**.

Kontrollera att de anslutna enheterna kan nå nätverket. Om HaLow-länken är svag eller instabil flyttar du enheten närmare och håller enheterna borta från stora hinder och metallskåp.

*Wi-Fi HaLow kan ha en räckvidd på upp till 1 km (0.6 miles), beroende på hinder, störningar och installationsmiljön.*

## Utöka täckningen med en enda enhet {#using-a-single-unit-to-extend-coverage}

Om den befintliga huvudroutern inte stöder Sub-1 GHz Wi-Fi kan räckvidden vara för begränsad för att nå avlägsna IoT-enheter. Lägg till en HaLowLink 2-router för att utöka täckningen över långa avstånd med dess Sub-1 GHz-radio (HaLow), som når upp till 1 km (0.6 miles), och hålla avlägsna kameror, sensorer och andra smarta enheter anslutna.

![Nätverkstopologi med en enda enhet](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

Som visas ovan ansluter **HaLowLink 2** `192.168.20.0/24` till huvudroutern **GL-BE9300 Flint 3** `192.168.8.0/24` uppströms via en Ethernet-kabel eller Wi-Fi. För Wi-Fi konfigurerar du HaLowLink 2 som repeater. Enheter som kameror och sensorer kan därmed fortfarande ansluta till Wi-Fi via 2.4 GHz eller Sub-1 GHz, även om de befinner sig långt bort.

## Nå längre med två enheter {#using-two-units-for-further-distance}

Om kameror, sensorer och andra IoT-enheter befinner sig för långt från huvudbyggnaden kan du installera två HaLowLink 2-enheter. Huvudenheten ansluter till internet via Ethernet, medan fjärrenheten ansluter tillbaka via en Sub-1 GHz Wi-Fi-anslutning (HaLow) med lång räckvidd, upp till 1 km*, och tillhandahåller 2.4 GHz Wi-Fi på den avlägsna platsen.

![Nätverkstopologi med två enheter](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*Wi-Fi HaLow kan ha en räckvidd på upp till 1 km (0.6 miles), beroende på hinder, störningar och installationsmiljön.*

!!! note "Kontrollera subnätskonflikter"

    När du använder två HaLowLink 2-enheter ska uppströmsroutern, om sådan finns, HaLowLink 2-huvudenheten och HaLowLink 2-fjärrenheten använda separata LAN-subnät. Om en enhet rapporterar en konflikt öppnar du **NETWORK** -> **Subnet** på den enheten, klickar på **Edit** under **Main Network** och ändrar **Router IP Address** till ett oanvänt subnät.

    Ändra till exempel standard-IP-adressen `192.168.8.1` till `192.168.20.1` endast om subnätet `192.168.20.0/24` inte redan används av en annan router i den här konfigurationen. Tillämpa ändringen, anslut enheten igen och logga in på den nya adressen. Använd den adressen i de följande konfigurationsstegen.

## Lokal åtkomst till kameror {#local-camera-access}

Det här avsnittet beskriver hur du når en kamera som är ansluten till HaLowLink 2-routern från en NVR eller dator på huvudrouterns LAN. Välj någon av metoderna nedan.

![Nätverkstopologi för lokal kameraåtkomst](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Innan du börjar {#before-you-begin}

- Logga in på både huvudroutern och HaLowLink 2-routern.
- Anteckna den WAN-IP-adress som huvudroutern har tilldelat HaLowLink 2. Du kan behöva den senare i konfigurationen.
- Anteckna kamerans MAC-adress och nuvarande IP-adress.
- Kontrollera vilka portar kameran använder. Tabellen nedan visar de vanligaste.

    | Port | Protokoll | Syfte |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | RTSP-videoström |
    | 80 / 8080 | TCP | HTTP-/ONVIF-styrning |
    | 8000 | TCP | Tillverkarens strömning (modellberoende) |
    | 3702 | UDP | ONVIF WS-Discovery (multicast `239.255.255.250`) |

### Metod 1. Access Point-läge {#method-1-access-point-mode}

I den här konfigurationen fungerar HaLowLink 2-routern som en åtkomstpunkt med NAT- och DHCP-funktionerna inaktiverade. Huvudroutern hanterar NAT och fungerar som DHCP-server. Alla enheter som är anslutna till huvudroutern eller HaLowLink 2 får adresser från huvudroutern och delar ett subnät.

**Obs**: När du byter till Access Point-läge blir webbadministrationspanelen för HaLowLink 2 otillgänglig via den ursprungliga LAN-IP-adressen. Logga i stället in på uppströmsroutern för att hitta den IP-adress som den tilldelar HaLowLink 2 och använd den adressen för att öppna webbadministrationspanelen. Om du inte har åtkomst till uppströmsroutern håller du Reset-knappen på HaLowLink 2 intryckt i **4 sekunder** för att återgå till standardläget Router.

Följ stegen nedan för att konfigurera HaLowLink 2 som åtkomstpunkt.

1. Anslut en LAN-port på huvudroutern till WAN-porten på HaLowLink 2 med en Ethernet-kabel. Låt HaLow-routerns LAN-port vara oansluten.

2. Logga in på webbadministrationspanelen för HaLowLink 2 och gå till **NETWORK** -> **Network Mode**. Välj läget **Access Point** och klicka på **Apply**.

3. Logga in på huvudroutern och skapa en DHCP-reservation för fjärrkameran. Tilldela en statisk IP-adress i huvudsubnätet, till exempel `192.168.8.100`, för att undvika IP-ändringar om routern eller kameran startas om.

4. Lägg till kameran i NVR-enheten, antingen automatiskt via identifiering eller manuellt med IP-adressen.

**Obs:** Den här metoden bevarar automatisk identifiering med ONVIF och mDNS, eftersom alla enheter finns kvar i samma broadcastdomän.

### Metod 2. Dubbel NAT med portvidarebefordran {#method-2-double-nat-with-port-forwarding}

Använd den här metoden om du vill behålla HaLowLink 2:s separata subnät, till exempel för att isolera broadcasttrafik.

Både HaLowLink 2 och huvudroutern behåller NAT- och DHCP-funktionerna, vilket resulterar i dubbel NAT i den här nätverkskonfigurationen.

1. Anslut en LAN-port på huvudroutern till WAN-porten på HaLowLink 2 med en Ethernet-kabel. Låt HaLow-routerns LAN-port vara oansluten.

    Om du föredrar en Wi-Fi-länk mellan huvudroutern och HaLowLink 2 konfigurerar du HaLowLink 2 som repeater.

2. Logga in på webbadministrationspanelen för HaLowLink 2 och gå till **NETWORK** -> **Subnet**. Klicka på **Edit** under **Main Network** och leta upp **Address Reservation**.

3. Skapa en DHCP-reservation för kameran och tilldela en statisk IP-adress, till exempel `192.168.20.100`, för att undvika IP-ändringar om routern eller kameran startas om.

4. Öppna **SECURITY** -> **Port Forwarding**. Skapa regler för portvidarebefordran för varje port som NVR-enheten behöver.

    Vidarebefordra till exempel `HaLowLink 2's WAN IP:554` till `Camera's IP:554`. Upprepa för HTTP-, ONVIF- och tillverkarens strömningsportar. Vidarebefordra inte kamerans portar till internet.

5. Lägg till kameran manuellt i NVR-enheten med den vidarebefordrade adressen, till exempel `rtsp://HaLowLink 2's WAN IP:554/...`.

### Kontrollera anslutningen {#verify-connection}

Om du använder metod 1 kör du `ping <camera-ip>` från NVR-enheten eller datorn som är ansluten till huvudroutern.

Om du använder metod 2 testar du den vidarebefordrade RTSP-porten från NVR-enheten eller datorn som är ansluten till huvudroutern, till exempel med `nc -vz <halowlink2-wan-ip> 554`. Öppna den vidarebefordrade RTSP-URL:en i VLC för att bekräfta att strömmen spelas upp.

## Internet {#internet}

Följande avsnitt beskriver varje meny i navigeringsfältet till vänster i webbadministrationspanelen för HaLowLink 2.

Gå till **INTERNET** till vänster i webbadministrationspanelen.

Den här sidan visar routerns internetanslutningsstatus, Wi-Fi-status och antalet anslutna enheter. Du kan också konfigurera två internetanslutningar: Ethernet och Repeater. Du kan använda Setup Wizard för att få hjälp med att konfigurera internetåtkomsten. Mer information finns i [Internet](../../interface_guide/internet.md).

## Trådlöst {#wireless}

Gå till **WIRELESS** till vänster i webbadministrationspanelen.

På sidan Wireless kan du konfigurera olika Wi-Fi-nätverk, däribland Main network, HaLow network (Sub-1 GHz), Guest network och IoT network. De Wi-Fi-band som stöds varierar beroende på modell. Mer information finns i [Wireless](../../interface_guide/wireless.md).

## Klienter {#clients}

Gå till **CLIENTS** till vänster i webbadministrationspanelen.

På sidan Clients visas information om anslutna enheter. För varje klient visas namn, IP- och MAC-adresser, nedladdnings- och uppladdningshastighet samt total trafik. Du kan även blockera klienten eller utföra andra åtgärder. Mer information finns i [Clients](../../interface_guide/clients.md).

## Molntjänster {#cloud-services}

Gå till **CLOUD SERVICES** till vänster i webbadministrationspanelen.

=== "GL.iNet Account"

    Med GL.iNet Account kan du ansluta och hantera enheter och molntjänster. Du får smidig åtkomst till både GoodCloud och glinet App för en säker och förbättrad upplevelse. Det gör det enklare att hantera nätverket när och var som helst. Mer information finns i [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} är ett enkelt sätt att fjärransluta till och hantera GL.iNet-routrar. Mer information finns i [GoodCloud](../../interface_guide/cloud.md).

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

    HaLowLink 2 och andra GL.iNet-routrar stöder OpenVPN-protokollet och kan konfigureras som OpenVPN-server. Mer information finns i [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® är ett enkelt, snabbt och modernt VPN som använder avancerad kryptografi. Målet är att vara snabbare, enklare, resurssnålare och mer användbart än IPSec, utan dess komplexitet.

    HaLowLink 2 och andra GL.iNet-routrar stöder WireGuard-protokollet och kan konfigureras som WireGuard-server. Mer information finns i [WireGuard Server](../../interface_guide/wireguard_server.md).

## Nätverk {#network}

Gå till **NETWORK** till vänster i webbadministrationspanelen.

=== "Multi-WAN"

    Med Multi-WAN kan du konfigurera internetanslutningar via Ethernet och Repeater. Om den aktiva anslutningen slutar fungera i läget Failover växlar routern automatiskt till den andra tillgängliga anslutningen. Mer information finns i [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    På sidan Subnet kan du konfigurera och hantera Main Network, Guest Network, IoT Network och anpassade VLAN-nätverk centralt. Du kan skapa och hantera flera subnät för att isolera olika typer av enheter eller trafik. Mer information finns i [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    På sidan Ethernet Port visas alla routerns gränssnitt. Du kan visa anslutningsstatusen för varje gränssnitt, hantera Ethernet-portroller (WAN eller LAN) och visa portuppgifter som MAC-adress, förhandlad hastighet och aktuell länkstatus. Du kan även tilldela fysiska gränssnitt till de subnät som du har skapat. Mer information finns i [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "DNS"

    På sidan DNS kan du ange anpassade DNS-servrar, aktivera skydd mot DNS-rebinding-attacker, åsidosätta DNS-inställningarna för alla klienter och tillåta att anpassad DNS åsidosätter VPN-DNS. Du kan använda DNS-servrar som hämtas automatiskt från uppströmsenheter eller ange anpassade DNS-servrar manuellt. Mer information finns i [DNS](../../interface_guide/dns.md).

<br>

=== "IPv6"

    IPv6, eller Internet Protocol version 6, är den senaste versionen av internetprotokollet och är avsett att ersätta IPv4. Det erbjuder ett mycket större adressutrymme med ett praktiskt taget obegränsat antal unika IP-adresser, vilket är viktigt för att hantera det växande antalet enheter som är anslutna till internet. Mer information finns i [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping är en teknik för nätverksoptimering som används i Ethernet-switchar för att hantera och styra multicast-trafik. Mer information finns i [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Nätverksläget avgör hur en enhet ansluter till ett nätverk och kommunicerar med andra enheter. Mer information finns i [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    Nätverksacceleration kan minska processorbelastningen och påskynda vidarebefordran av trafikpaket. Mer information finns i [Network Acceleration](../../interface_guide/network_acceleration.md).

## Trafikstyrning {#flow-control}

Gå till **FLOW CONTROL** till vänster i webbadministrationspanelen. Här kan du aktivera Parental Control.

Du kan ange tider då internetåtkomsten ska blockeras för enheter som ditt barn ofta använder, till exempel smartphones och surfplattor, och blockera olämpliga appar och webbplatser. På så sätt skyddar du barnets sömnkvalitet och miljö på nätet. Mer information finns i [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Säkerhet {#security}

Gå till **SECURITY** till vänster i webbadministrationspanelen.

=== "Port Forwarding"

    Portvidarebefordran gör det möjligt för fjärrservrar och enheter på internet att få åtkomst till enheter i ett privat nätverk. Mer information finns i [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Med Admin Access kan du konfigurera olika säkerhetsinställningar för att skydda nätverket och routern mot obehörig åtkomst. Sidan innehåller följande alternativ:

    * Local Access Control: hantera och begränsa åtkomsten till routerns gränssnitt från enheter som är anslutna till det lokala nätverket.
    * Remote Access Control: konfigurera och begränsa åtkomsten till routerns gränssnitt från fjärrplatser via internet för att förbättra skyddet mot externa hot.
    * Open Ports on Router: styr vilka portar som är öppna på routern för att begränsa möjliga sårbarheter och obehörig åtkomst.

    Mer information finns i [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    På sidan NAT Mode kan du aktivera eller inaktivera funktionerna Full Cone NAT och SIP ALG. Mer information finns i [NAT Mode](../../interface_guide/nat_settings.md).

## Program {#applications}

Gå till **APPLICATIONS** till vänster i webbadministrationspanelen.

=== "Plug-ins"

    Ett insticksprogram är en programvarukomponent som lägger till särskilda funktioner i ett befintligt datorprogram. På så sätt kan programmets funktioner anpassas och utökas. Mer information finns i [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) identifierar och uppdaterar automatiskt IP-adressen som är kopplad till en domän i realtid. Tjänsten kopplar ett domännamn till routerns dynamiska offentliga IP-adress, så att du kan fjärransluta till nätverket utan en statisk IP-adress. Mer information finns i [Dynamic DNS](../../interface_guide/ddns.md).

## System {#system}

Gå till **SYSTEM** till vänster i webbadministrationspanelen.

=== "Overview"

    På sidan Overview visas en omfattande översikt över routerns aktuella status och prestanda. Här kan du visa:

    * CPU Average Load: övervaka routerns genomsnittliga processorbelastning för att bedöma prestandan och identifiera möjliga flaskhalsar.
    * Memory Usage: se hur mycket av routerns minne som används för att underlätta resurshanteringen.
    * LED Control: tänd eller släck routerns lysdioder för att anpassa enhetens visuella indikatorer.
    * Flash Usage: visa användningen av routerns flashlagring för att säkerställa att det finns tillräckligt med utrymme för firmware och konfigurationsdata.
    * Device Info: visa detaljerad information om routerns system, däribland drifttid, värdnamn, modell, arkitektur, OpenWrt-version, kärnversion, enhets-ID, enhetens MAC-adress och enhetens S/N.
    * External Storage: kontrollera statusen för externa lagringsenheter som är anslutna till routern, till exempel USB-enheter eller TF-kort.

    Dessa funktioner ger viktig information och styrmöjligheter som hjälper dig att hantera och övervaka routerns drift effektivt. Mer information finns i [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    På sidan Admin Password kan du hantera lösenordet för routerns administrationsgränssnitt så att endast behöriga användare kan ändra inställningarna. Mer information finns i [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    På sidan Upgrade kan du uppdatera routerns firmware till den senaste versionen för förbättrad prestanda, säkerhet och nya funktioner. Sidan erbjuder två uppdateringsalternativ:

    * Firmware Online Upgrade: kontrollera automatiskt tillverkarens server efter den senaste firmwareversionen. Du kan installera den om den finns tillgänglig online.
    * Firmware Local Upgrade: ladda manuellt upp en firmwarefil från datorn för att uppdatera routern och styra vilken version som används och när uppdateringen sker.

    Med dessa alternativ håller du routern uppdaterad med de senaste förbättringarna och korrigeringarna. Mer information finns i [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    På sidan Scheduled Tasks kan du automatisera olika routerfunktioner enligt ett fördefinierat schema för ökad bekvämlighet och effektivitet. Viktiga funktioner på sidan är:

    * LED Display Schedule: ange ett schema för att automatiskt tända eller släcka routerns lysdioder och minska ljusföroreningar under vissa tider.
    * Schedule Reboot: konfigurera routern att starta om automatiskt med angivna intervall för att bibehålla optimal prestanda och stabilitet.
    * Wi-Fi Status Schedule: ange ett schema för 2.4GHz Wi-Fi för att bättre hantera nätverkets tillgänglighet och strömförbrukning.

    Dessa schemaalternativ ger dig större kontroll över routerns drift så att den uppfyller dina behov och önskemål. Mer information finns i [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    På sidan Time Zone kan du ange rätt tidszon för routern så att alla schemalagda uppgifter, loggar och systemhändelser tidsstämplas korrekt enligt lokal tid. Inställningen är viktig för korrekta loggar och för att tidsbaserade konfigurationer ska köras som avsett. Mer information finns i [Time Zone](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    På sidan Reset Firmware kan du återställa routerns aktuella firmwareversion till standardinställningarna och radera alla anpassade konfigurationer. Routern återställs till standardkonfigurationen för den firmwareversion som är installerad. Det kan vara användbart vid bestående problem eller om du vill börja om med standardkonfigurationen för den aktuella versionen. Mer information finns i [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    På sidan Log kan du visa olika loggar över routerns aktiviteter och händelser för felsökning och prestandaövervakning. Sidan innehåller:

    * System Log: detaljerade loggar över händelser och aktiviteter på systemnivå.
    * Kernel Log: loggar över kärnans åtgärder och händelser.
    * Crash Log: loggar över systemkrascher och fel som kan användas för att diagnostisera allvarliga problem.
    * Cloud Log: loggar över interaktioner och aktiviteter som rör GoodCloud-tjänsterna i routern.
    * Nginx Log: loggar från webbservern Nginx, om den används av routern, med uppgifter om webbtrafik och serveråtgärder.

    Med knappen Export Log kan du exportera alla insamlade loggar för analys av teknisk support. Funktionen hjälper dig att diagnostisera komplexa problem och få professionell hjälp. Mer information finns i [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    På sidan Advanced Settings får du åtkomst till avancerade konfigurationsalternativ via OpenWrt LuCI-gränssnittet. Erfarna användare kan finjustera routerns inställningar och funktioner utöver alternativen i det grundläggande gränssnittet, däribland detaljerade nätverkskonfigurationer, brandväggsinställningar och andra avancerade systemanpassningar. Mer information finns i [Advanced Settings](../../interface_guide/advanced_settings.md).
