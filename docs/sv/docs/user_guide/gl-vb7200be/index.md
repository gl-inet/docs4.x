# Användarhandbok för Velica 7 Mesh Hub (GL-VB7200BE) {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## Produktöversikt {#product-overview}

Velica 7 Mesh Hub (GL-VB7200BE) är en Wi-Fi 7-router med två frekvensband som fungerar som huvudrouter i Velica 7 Mesh System. Hubben har en sammanlagd Wi-Fi-hastighet på upp till 7.2 Gbps, fem Ethernet-portar på 2.5GbE, en USB 3.0-port och en pekskärm på 1.47 tum. På pekskärmen kan du kontrollera nätverkets status och hantera grundläggande mesh-inställningar. Använd hubben separat eller parkoppla den med Velica 7 Mesh Nodes för att utöka Wi-Fi-täckningen. Välj kabelansluten eller trådlös backhaul beroende på vad som passar ditt hem.

![Anslutningar på GL-VB7200BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## Pekskärm {#touchscreen}

Rulla eller svep i sidled för att se de olika vyerna på pekskärmen.

<div class="gl-touchscreen-gallery" role="region" aria-label="Vyer på pekskärmen" tabindex="0" markdown="1">

<figure markdown="1">

![Start](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>Startar</figcaption>
</figure>

<figure markdown="1">

![Språkval](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>Välj språk</figcaption>
</figure>

<figure markdown="1">

![Anslut enhet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Anslut en enhet till hubben via Wi-Fi eller en Ethernet-kabel för att slutföra den första konfigurationen.</figcaption>
</figure>

<figure markdown="1">

![Internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>Status för fyra internetanslutningar</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>Antal noder som är anslutna till hubben. Tryck på <strong>Scan Nodes</strong> för att söka efter mesh-noder i närheten.</figcaption>
</figure>

<figure markdown="1">

![Hastighetstest](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>Kör hastighetstestet för att kontrollera nedladdnings- och uppladdningshastighet, ping och bufferbloat.</figcaption>
</figure>

<figure markdown="1">

![Nätverkskvalitet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Aktivera Network Quality för att övervaka nätverkslatens, DNS och paketförluster i realtid.</figcaption>
</figure>

<figure markdown="1">

![Fler inställningar](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Hantera fler inställningar, bland annat för Wi-Fi, klienter, VPN och portar.</figcaption>
</figure>

<figure markdown="1">

![Skärmlås](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>Svep nedåt från skärmens överkant för att justera ljusstyrkan eller låsa skärmen.</figcaption>
</figure>

<figure markdown="1">

![Vy när skärmen väcks](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>När skärmen väcks visas som standard veckodag, datum och tid. Du kan anpassa vyn i webbadministrationspanelen.</figcaption>
</figure>

<figure markdown="1">

![Reparera nätverket](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption>Håll knappen <strong>Reset</strong> intryckt i 4 sekunder och släpp den sedan för att reparera nätverket. Stäng inte av hubben under tiden.</figcaption>
</figure>

<figure markdown="1">

![Återställ fabriksinställningarna](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption>Håll knappen <strong>Reset</strong> intryckt i 10 sekunder och släpp den sedan för att återställa hubben till fabriksinställningarna. Stäng inte av hubben under återställningen.</figcaption>
</figure>

</div>

## Konfigurera Velica 7 Hub {#how-to-set-up-velica-7-hub}

Välj de anvisningar som gäller för ditt paket.

- **En separat Velica 7 Mesh Hub** – Följ anvisningarna i [Konfigurera en enskild hubb](#set-up-a-single-hub).
- **Velica 7 Mesh System** – För paketet med en GL-VB7200BE-hubb och två GL-VB3600BE-noder följer du anvisningarna i [Konfigurera mesh-systemet](#set-up-the-mesh-system).

### Konfigurera en enskild hubb {#set-up-a-single-hub}

1. Anslut Velica 7 Mesh Hub till din internetanslutning och slå sedan på hubben.

    Om du använder ett modem kopplar du bort modemets nätadapter och väntar i 1 till 2 minuter. Anslut modemet till strömmen igen och vänta i ungefär 2 minuter tills det har startat.

    Anslut en Ethernet-kabel från modemets LAN-port till den port på hubben som är inställd som **WAN** som standard. Om du får internet via ett Ethernet-uttag i väggen ansluter du uttaget direkt till hubbens förvalda WAN-port.

    Slå sedan på hubben med den medföljande nätadaptern på 12V/3A.

    ![Anslut modemet och slå på hubben](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. Anslut en enhet (t.ex. en stationär dator, en bärbar dator eller en smarttelefon) till hubben med någon av följande metoder. Du kan även följa anvisningarna på hubbens pekskärm för att ansluta enheten.

    - **Ethernet** – Anslut enheten till en LAN-port på hubben med en Ethernet-kabel.<br>
        ![Anslut klienten via Ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Wi-Fi via QR-kod** – Skanna QR-koden på etiketten på hubbens undersida och tryck på **Join** när du uppmanas att göra det.<br>
        ![Anslut klienten via QR-kod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Manuell Wi-Fi-anslutning** – Leta upp det förinställda Wi-Fi-nätverket i enhetens lista över Wi-Fi-nätverk. Anslut med Wi-Fi-lösenordet på etiketten på hubbens undersida. På etiketten står också det exakta nätverksnamnet för din hubb.<br>
        ![Anslut klienten manuellt via Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. Öppna en webbläsare på den anslutna enheten och ange [http://192.168.8.1](http://192.168.8.1){target="_blank"} i adressfältet för att öppna webbadministrationspanelen.

    Välj språk i det övre högra hörnet och skapa ett administratörslösenord.

    ![Administratörslösenord](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    Konfigurera sedan dina Wi-Fi-nätverk och slutför den första konfigurationen.

    ![Konfigurera Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    Du kan också installera [GL.iNet-appen](https://www.gl-inet.com/app/){target="_blank"}, ansluta telefonen till hubbens Wi-Fi-nätverk och logga in på ditt konto. Lägg till en ny enhet och följ anvisningarna i appen.

4. Kontrollera internetanslutningen.

    Öppna en webbplats på den anslutna enheten för att kontrollera att du har tillgång till internet. Du kan också kontrollera anslutningens status på hubbens pekskärm eller i webbadministrationspanelen.

    Om anslutningen inte upprättas kontrollerar du modemet och Ethernet-kabeln. Granska sedan anslutningsinställningarna på sidan INTERNET i webbadministrationspanelen. Mer information finns i [Konfigurera en Ethernet-anslutning](../../interface_guide/internet_ethernet.md).

5. (Valfritt) Om du föredrar andra typer av internetanslutningar, till exempel repeater, internetdelning (tethering) eller mobilnät, följer du motsvarande anvisningar nedan.

    - [Konfigurera en repeateranslutning](../../interface_guide/internet_repeater.md)

    - [Konfigurera internetdelning](../../interface_guide/internet_tethering.md)

    - [Konfigurera en mobilanslutning](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Konfigurera mesh-systemet {#set-up-the-mesh-system}

Velica 7 Mesh System innehåller **en GL-VB7200BE-hubb och två GL-VB3600BE-noder**. De tre enheterna är parkopplade från fabrik så att de medföljande noderna kan ansluta automatiskt till hubben.

1. Slutför först den inledande konfigurationen av hubben enligt anvisningarna i [Konfigurera en enskild hubb](#set-up-a-single-hub). Kontrollera att hubben är online innan du slår på noderna.

2. Välj den typ av backhaul som passar din installation.

    - **Trådlös backhaul** (rekommenderas) – Ingen Ethernet-kabel behövs. Placera varje nod inom hubbens Wi-Fi-räckvidd på en plats där du behöver bättre täckning.

    - **Kabelansluten backhaul** (valfritt) – Anslut en av hubbens LAN-portar till valfri Ethernet-port på en nod med en kabel av kategori Cat6/Cat6A eller högre. Om du använder ett Ethernet-uttag i väggen kontrollerar du att det är kopplat till hubbens LAN.

3. Slå på varje nod med den medföljande USB-C-nätadaptern på 5V/3A.

    Noderna ansluter automatiskt till mesh-nätverket och hämtar Wi-Fi-nätverkets namn och lösenord från hubben. Kontrollera på hubbens pekskärm eller på sidan MESH i hubbens webbadministrationspanel att båda noderna är online.

4. Anslut enheterna till mesh-systemet via Wi-Fi eller Ethernet-kablar. Nu kan du använda mesh-nätverket med Wi-Fi 7 i hela hemmet.

## Logga in på webbadministrationspanelen {#log-in-to-web-admin-panel}

Logga in på webbadministrationspanelen för Velica 7 för att hantera fler inställningar.

Anslut först en enhet (t.ex. en stationär dator, en bärbar dator eller en smarttelefon) till mesh-nätverket för Velica 7 via Wi-Fi eller en Ethernet-kabel.

Öppna sedan en webbläsare och ange `192.168.8.1` i adressfältet för att öppna inloggningssidan. Ange administratörslösenordet för att logga in på webbadministrationspanelen för Velica 7.

I följande avsnitt beskrivs varje meny i navigeringsfältet till vänster i webbadministrationspanelen.

## Internet {#internet}

Gå till **INTERNET** till vänster i webbadministrationspanelen.

På den här sidan visas status för routerns internetanslutning och Wi-Fi samt antalet anslutna enheter. Beroende på routermodell kan du konfigurera upp till fyra anslutningsmetoder via Ethernet, repeater, internetdelning (tethering) och mobilnät. Du kan använda installationsguiden för att konfigurera internetåtkomst steg för steg. Mer information finns i [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Gå till **DNS** till vänster i webbadministrationspanelen.

DNS (Domain Name System) översätter domännamn till IP-adresser så att enheter kan nå resurser på internet. Routern vidarebefordrar DNS-frågor från anslutna enheter till en uppströms DNS-server, returnerar resultaten och kan lagra dem i en lokal cache.

På den här sidan kan du använda de DNS-servrar som tilldelas automatiskt av nätverket uppströms eller ange egna DNS-servrar. Du kan också konfigurera DNS-alternativ och lägga till statiska värdposter. Mer information finns i [DNS](../../interface_guide/dns_v4.11.md).

## Trådlöst nätverk {#wireless}

Gå till **WIRELESS** till vänster i webbadministrationspanelen.

På den här sidan kan du konfigurera MLO-Wi-Fi, huvudnätverket, gästnätverket och IoT-nätverket. Välj både 2.4 GHz och 5 GHz när du skapar ett Wi-Fi-nätverk med MLO. För huvudnätverket, gästnätverket och IoT-nätverket kan du konfigurera varje band separat. Mer information finns i [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Gå till **MESH** till vänster i webbadministrationspanelen.

Mesh bygger på standarden Wi-Fi EasyMesh™ och utökar Wi-Fi-täckningen i hela hemmet med sömlös roaming. De två noder som ingår i Velica 7 Mesh System är parkopplade med hubben från fabrik och ansluter automatiskt när du [konfigurerar mesh-systemet](#set-up-the-mesh-system). Allmän information om hur du hanterar noder finns i [Mesh](../../interface_guide/mesh.md#manage-nodes).

## Klienter {#clients}

Gå till **CLIENTS** till vänster i webbadministrationspanelen.

På den här sidan visas information om anslutna enheter. För varje klient visas namn, IP-adress, MAC-adress, nedladdnings- och uppladdningshastighet samt total trafik. Du kan också blockera klienten eller utföra andra åtgärder. Mer information finns i [Clients](../../interface_guide/clients.md).

## Molntjänster {#cloud-services}

Gå till **CLOUD SERVICES** till vänster i webbadministrationspanelen.

=== "GL.iNet Account"

    Med GL.iNet Account kan du ansluta och hantera enheter och molntjänster. Du får smidig åtkomst till både GoodCloud och glinet App för en säkrare och bättre upplevelse. Det gör det enklare att hantera nätverket när och var som helst. Mer information finns i [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNets tjänst [GoodCloud](https://www.goodcloud.xyz){target="_blank"} är ett enkelt sätt att fjärransluta till och hantera GL.iNet-routrar. Mer information finns i [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS är en avancerad nätverksfunktion för smidig fjärråtkomst och enhetshantering. GoodPAS är särskilt utvecklat för integrering med GL.iNet-routrar och använder AmneziaWG-protokollet med inbyggd trafikobfuskering för säkra och stabila anslutningar. Med GoodPAS kan du fjärransluta till hemnätverket. När hemroutern fungerar som GoodPAS-utgångsnod använder internettrafik som skickas via GoodPAS routerns offentliga WAN-IP-adress. Mer information finns i [GoodPAS](../../interface_guide/goodpas.md).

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

    OpenVPN är ett VPN-protokoll med öppen källkod som använder tekniker för virtuella privata nätverk för att upprätta säkra plats-till-plats- eller punkt-till-punkt-anslutningar.

    Velica 7 Mesh Hub och andra GL.iNet-routrar stöder OpenVPN-protokollet och kan konfigureras som OpenVPN-server. Mer information finns i [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® är ett enkelt, snabbt och modernt VPN som använder avancerad kryptografi. Målet är att vara snabbare, enklare, resurssnålare och mer användbart än IPSec, utan dess komplexitet.

    Velica 7 Mesh Hub och andra GL.iNet-routrar stöder WireGuard-protokollet och kan konfigureras som WireGuard-server. Mer information finns i [WireGuard Server](../../interface_guide/wireguard_server.md).

## Nätverk {#network}

Gå till **NETWORK** till vänster i webbadministrationspanelen.

=== "Multi-WAN"

    Med Multi-WAN kan du konfigurera flera internetanslutningar, till exempel via Ethernet, repeater, internetdelning via USB och mobilnät. Vid redundansväxling (failover) växlar routern till en annan tillgänglig anslutning om den aktiva anslutningen bryts. Vid lastbalansering kan flera anslutningar användas samtidigt för att öka bandbredden och förbättra den totala överföringshastigheten. Mer information finns i [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Ett LAN (Local Area Network) är ett nätverk som kopplar samman enheter inom ett begränsat område, till exempel ett hem eller ett kontor. Enheterna kan överföra data med hög hastighet, dela resurser och kommunicera effektivt med varandra.

    LAN-sidan ger central konfiguration och hantering av huvudnätverket, gästnätverket, IoT-nätverket och anpassade VLAN-nätverk. Du kan skapa och hantera flera subnät för att isolera olika typer av enheter eller trafik. Mer information finns i [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    På den här sidan kan du se anslutningsstatus för varje gränssnitt, hantera Ethernet-portarnas portroller (WAN eller LAN) och visa portinformation som MAC-adress, förhandlad hastighet och aktuell länkstatus. Du kan även tilldela fysiska gränssnitt till de subnät du har skapat. Mer information finns i [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6, eller Internet Protocol version 6, är den senaste versionen av internetprotokollet och är avsett att ersätta IPv4. Det erbjuder ett mycket större adressutrymme med ett praktiskt taget obegränsat antal unika IP-adresser, vilket är viktigt för att hantera det växande antalet enheter som är anslutna till internet. Mer information finns i [IPv6](../../interface_guide/ipv6.md).

---

=== "IGMP Snooping"

    IGMP snooping är en teknik för nätverksoptimering som används i Ethernet-switchar för att hantera och styra multicast-trafik. Mer information finns i [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Nätverksläget avgör vilken roll och vilka funktioner routern har i olika nätverksmiljöer. Vanliga lägen är router, räckviddsförlängare och åtkomstpunkt. Mer information finns i [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Med Drop-in Gateway kan du utöka funktionerna i en befintlig huvudrouter utan att byta ut eller konfigurera om den. Genom att konfigurera en GL.iNet-router som Drop-in Gateway kan du lägga till avancerade funktioner som AdGuard Home, VPN och krypterad DNS i det befintliga nätverket.

    Följ guiderna nedan för att konfigurera Drop-in Gateway.

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [Konfigurera Drop-in Gateway](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    Nätverksacceleration kan minska processorbelastningen och påskynda vidarebefordran av paket. Mer information finns i [Network Acceleration](../../interface_guide/network_acceleration.md).

## Trafikstyrning {#flow-control}

Gå till **FLOW CONTROL** till vänster i webbadministrationspanelen.

=== "Network Quality"

    Instrumentpanelen Network Quality övervakar internetanslutningens kvalitet i realtid. Den utvärderar svarsförmåga, latens och DNS-prestanda och upptäcker anslutningsavbrott och paketförluster. Dessa mätvärden hjälper dig att identifiera instabilitet i nätverket och anslutningsproblem som enbart bandbreddstester kanske inte visar. Mer information finns i [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Data Statistics erbjuder en intelligent instrumentpanel för trafikinformation som kategoriserar och visualiserar nätverksanvändningen efter program. Den hjälper dig att övervaka trafik i realtid och historisk trafik för bättre insyn och kontroll över nätverket. Mer information finns i [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter ger intelligent säkerhet online med DPI-baserad klassificering. Funktionen blockerar automatiskt skadliga webbplatser för att hålla nätverket rent och säkert. Mer information finns i [Content Filter](../../interface_guide/content_filter.md).

---

=== "QoS"

    QoS (Quality of Service) optimerar bandbreddstilldelningen genom att prioritera viktiga aktiviteter (t.ex. videosamtal och spel) när nätverket är överbelastat. Det minskar latensen och förbättrar nätverkets övergripande prestanda. Observera att detta gäller lokal klienttrafik och tunneltrafik från VPN-klienten, men inte trafik som tas emot när routern fungerar som VPN-server. Mer information finns i [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) hanterar routerns nätverkstrafik intelligent för att minimera latens och ”bufferbloat”, vilket ger smidigare spel och röstsamtal. Mer information finns i [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control hjälper dig att hantera dina barns aktiviteter på nätet med flexibla scheman och innehållsbegränsningar. Du kan blockera olämpliga appar och webbplatser med ett klick eller ange domäner manuellt efter behov. Läs [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Säkerhet {#security}

Gå till **SECURITY** till vänster i webbadministrationspanelen.

=== "Security Scan"

    Security Scan utför en säkerhetskontroll av routern. Funktionen utvärderar routerns säkerhetsinställningar och ger en säkerhetspoäng tillsammans med riskvarningar och optimeringsförslag. Du kan justera konfigurationen utifrån skanningsresultaten för att förbättra routerns säkerhet. Mer information finns i [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    ACL, en förkortning av Access Control List, låter dig skapa regler för att hantera nätverkstrafik utifrån anslutningsprotokoll, enhetsadresser och portar. Funktionen styr om nätverksåtkomst ska tillåtas eller blockeras. Om flera ACL-regler står i konflikt tillämpar systemet regeln med högst prioritet. Mer information finns i [ACL](../../interface_guide/acl.md).

=== "Port Forwarding"

    Portvidarebefordran gör det möjligt för fjärrservrar och enheter på internet att få åtkomst till enheter i ett privat nätverk. Mer information finns i [Port Forwarding](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    UPnP (Universal Plug and Play) gör det möjligt för kompatibla LAN-enheter och program att automatiskt begära portmappningar på GL.iNet-routrar. Dessa mappningar vidarebefordrar inkommande WAN-trafik till angivna LAN-IP-adresser och portar, så att externa klienter kan ansluta till lokala tjänster utan manuellt konfigurerade regler för portvidarebefordran. Mer information finns i [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Med Admin Access kan du konfigurera olika säkerhetsinställningar för att skydda nätverket och routern mot obehörig åtkomst. Sidan innehåller följande alternativ:

    * Local Access Control – Hantera och begränsa åtkomsten till routerns gränssnitt från enheter som är anslutna till det lokala nätverket.
    * Remote Access Control – Konfigurera och begränsa åtkomsten till routerns gränssnitt från fjärrplatser via internet för att förbättra skyddet mot externa hot.
    * Open Ports on Router – Styr vilka portar som är öppna på routern för att begränsa möjliga sårbarheter och obehörig åtkomst.

    Mer information finns i [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    På sidan NAT Mode kan du aktivera eller inaktivera Full Cone NAT och SIP ALG (Application Layer Gateway). Mer information finns i [NAT Mode](../../interface_guide/nat_settings.md).

## Program {#applications}

Gå till **APPLICATIONS** till vänster i webbadministrationspanelen.

=== "Plug-ins"

    Ett insticksprogram är en programvarukomponent som lägger till särskilda funktioner i ett befintligt datorprogram. På så sätt kan programmets funktioner anpassas och utökas. Mer information finns i [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamisk DNS (DDNS) kopplar ett domännamn till routerns föränderliga offentliga IP-adress. Fjärråtkomst kräver en offentlig IP-adress och ett aktiverat protokoll för fjärråtkomst. Mer information finns i [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Nätverkslagring är en central lösning för datalagring där flera användare och enheter kan komma åt och dela filer via ett nätverk. Mer information finns i [Network Storage](../../interface_guide/network_storage.md).

---

=== "AdGuard Home"

    AdGuard Home är en lösning som blockerar annonser och spårare i hela nätverket. Den fungerar som en DNS-server som filtrerar oönskat innehåll på alla enheter som är anslutna till hemnätverket. Mer information finns i [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale är en VPN-tjänst som ger dig åtkomst till dina enheter och program oavsett var du befinner dig. Mer information finns i [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier är en programvarudefinierad nätverkslösning som låter dig skapa säkra virtuella nätverk över internet och ansluta enheter som om de fanns i samma lokala nätverk. Mer information finns i [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Med Tor (The Onion Router) kan routern automatiskt leda de anslutna enheternas TCP-trafik till internet via Tor-nätverket. Du behöver inte konfigurera en proxy på de enskilda enheterna. Offentliga webbplatser som du besöker via Tor ser Tor-utgångsnodens IP-adress i stället för din offentliga IP-adress. Mer information finns i [Tor](../../interface_guide/tor.md).

## System {#system}

Gå till **SYSTEM** till vänster i webbadministrationspanelen.

=== "Overview"

    Sidan Overview ger en heltäckande översikt över routerns aktuella status och prestandamätvärden. På sidan kan du visa:

    * CPU Average Load – Övervaka den genomsnittliga belastningen på routerns processor för att bedöma prestandan och identifiera möjliga flaskhalsar.
    * Memory Usage – Kontrollera hur mycket av routerns minne som används för att underlätta resurshanteringen.
    * Flash Usage – Visa användningen av routerns flashlagring och kontrollera att det finns tillräckligt med utrymme för firmware och konfigurationsdata.
    * Device Info – Visa detaljerad information om routersystemet, däribland drifttid, värdnamn, modell, arkitektur, OpenWrt-version, kärnversion, enhets-ID, enhetens MAC-adress och enhetens serienummer.
    * External Storage – Kontrollera statusen för externa lagringsenheter som är anslutna till routern, till exempel USB-enheter och TF-kort.

    Med den här informationen och de här funktionerna kan du hantera och övervaka routern effektivt. Mer information finns i [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    På sidan Admin Password kan du hantera lösenordet för routerns administratörsgränssnitt, så att endast behöriga användare kan ändra inställningarna. Mer information finns i [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    På sidan Upgrade kan du uppdatera routerns firmware till den senaste versionen för att få bättre prestanda, högre säkerhet och nya funktioner.

    * Firmware Online Upgrade – Routern söker automatiskt efter den senaste firmwareversionen på tillverkarens server. Du kan installera den senaste versionen om den är tillgänglig online.
    * Firmware Local Upgrade – Ladda upp en firmwarefil manuellt från datorn för att uppdatera routern. På så sätt styr du uppgraderingsversionen och tidpunkten.
    * DPI Online Upgrade – Routern söker efter uppdateringar för DPI-motorn och dess signaturdatabas och uppdaterar båda så att Data Statistics, Content Filter och andra DPI-baserade funktioner kan identifiera trafiken korrekt.

    Mer information finns i [Upgrade](../../interface_guide/upgrade.md).

---

=== "Scheduled Tasks"

    På sidan Scheduled Tasks kan du automatisera olika routerfunktioner enligt ett fördefinierat schema. Nedan beskrivs de viktigaste funktionerna.

    * LCD Display Schedule – Ange ett schema för att automatiskt slå på eller av routerns LCD-skärm och minska ljusstörningar vid vissa tider.
    * Schedule Reboot – Konfigurera routern så att den startas om automatiskt med angivna intervall för att upprätthålla optimal prestanda och stabilitet.
    * Wi-Fi Status Schedule – Schemalägg Wi-Fi för 5GHz / 2.4GHz / MLO för att styra nätverkets tillgänglighet och minska strömförbrukningen.

    Med dessa scheman kan du anpassa routerns funktioner efter dina behov och önskemål. Mer information finns i [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    På sidan Display Management kan du hantera pekskärmen och tillhörande inställningar.

    - Function Management – Välj vilka funktioner som ska visas på pekskärmen för att anpassa den efter dina behov.
    - Wallpaper – Anpassa bakgrundsbilden och utseendet på skärmen när den väcks.
    - Brightness – Justera pekskärmens ljusstyrka med reglaget eller ange ett procentvärde som passar ljusförhållandena.
    - Auto Lock – Ange hur länge skärmen kan vara inaktiv innan den låses automatiskt. Du kan välja mellan 1 och 30 minuter.
    - Screen Always On – Välj om pekskärmen ska vara på hela tiden eller stängas av efter en tids inaktivitet.
    - Enable Screen Passcode – Ange en kod för pekskärmen för extra säkerhet.

    Mer information finns i [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    På sidan Time Zone kan du ange rätt tidszon för routern. Då tidsstämplas alla schemalagda uppgifter, loggar och systemhändelser korrekt enligt din lokala tid. Inställningen är viktig för korrekta register och för att tidsbaserade konfigurationer ska köras på rätt sätt.

    Mer information finns i [Time Zone](../../interface_guide/time_zone.md).

---

=== "Reset Firmware"

    På sidan Reset Firmware kan du återställa standardinställningarna för den firmwareversion som är installerad på routern. Alla anpassade inställningar raderas. Det kan vara användbart om du vill lösa återkommande problem eller börja om med den aktuella firmwareversionens standardinställningar. Mer information finns i [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Sidan Log ger åtkomst till olika loggar som registrerar routerns aktiviteter och händelser. De hjälper till vid felsökning och prestandaövervakning. Sidan innehåller:

    * System Log – Detaljerade loggar över händelser och aktiviteter på systemnivå.
    * Kernel Log – Loggar som rör kärnans åtgärder och händelser.
    * Crash Log – Poster över systemkrascher och fel som är användbara vid diagnostisering av allvarliga problem.
    * Cloud Log – Loggar över interaktioner och aktiviteter som rör GoodCloud-tjänster som är integrerade med routern.
    * Nginx Log – Loggar från Nginx-webbservern, om den används av routern, med information om webbtrafik och serveråtgärder.

    Med knappen Export Log kan du exportera alla insamlade loggar för analys av den tekniska supporten. Det underlättar felsökning av komplicerade problem och hjälper dig att få professionell support.

    Mer information finns i [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Sidan Advanced Settings ger åtkomst till avancerade konfigurationsalternativ via OpenWrt LuCI-gränssnittet. Erfarna användare kan finjustera routerns inställningar och funktioner utöver alternativen i det grundläggande gränssnittet. Det omfattar detaljerade nätverkskonfigurationer, brandväggsinställningar och andra avancerade systemanpassningar. Mer information finns i [Advanced Settings](../../interface_guide/advanced_settings.md).
