# Ethernet Port {#ethernet-port}

**Obs!** Den här sidan gäller firmware v4.10 och senare. Om enheten kör en annan firmwareversion använder du väljaren nedan för att byta till motsvarande guide.

<div class="gl-link-select" data-label="Firmwareversion" data-placeholder="Firmware v4.10 och senare" markdown="1">

- [Firmware v4.9 and earlier](ethernet_port.md)

</div>

---

Öppna **NETWORK** -> **Ethernet Port** på vänster sida i webbadministrationspanelen.

Sidan visar alla routergränssnitt. Du kan visa anslutningsstatus för varje gränssnitt, hantera Ethernet-portroller (WAN eller LAN) och visa information som MAC-adress och förhandlad hastighet. Du kan dessutom tilldela fysiska gränssnitt till skapade subnät.

I följande exempel används Slate 7 (GL-BE3600). Tillgängliga portar kan variera beroende på modell.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: När portikonen är blå är den fysiska länken aktiv.

- **Link Down**: När portikonen är grå är den fysiska länken inaktiv.

- **Speed**: Ethernet-portens förhandlade överföringshastighet.

- **MAC**: Portens MAC-adress.

- **VLAN Mode**: LAN-portarnas driftläge kan anges till Standard Mode eller Multiple VLANs Mode.

- **Native Network**:  Default untagged subnet assigned to the LAN port.

- **Allowed VLANs**: Anger vilka taggade VLAN som får passera porten i Multiple VLANs Mode.

- **Settings**: Klicka för att öppna konfigurationssidan för respektive port.

## WAN {#wan}

Avsnittet visar Port Mode (WAN eller LAN), MAC-adress och förhandlad hastighet.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: Aktuellt driftläge för den fysiska WAN-porten. Du kan ändra det till LAN vid behov.

- **MAC Mode**: Factory Mode används som standard. Du kan byta till Clone Mode eller Random Mode.

- **MAC Address**: WAN-gränssnittets MAC-adress.

- **Negotiated Network Port Rate**: WAN-gränssnittets förhandlade länkhastighet. Visas endast när en giltig länk identifieras.

## LAN {#lan}

I det här avsnittet kan du visa LAN-portens förhandlade länkhastighet och konfigurera dess VLAN-läge och nätverkstilldelningar.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: Anger portrollen för den fysiska LAN-porten. Standardvärdet är **LAN**.

    På modeller som stöder funktionen kan en särskild LAN-port konfigureras som sekundär WAN-port. Se [Dual-Ethernet WAN](#dual-ethernet-wan) för mer information.

- **Negotiated Network Port Rate**: LAN-gränssnittets förhandlade länkhastighet. Visas endast när en giltig länk identifieras.

- **Mode**: Du kan välja mellan två VLAN-lägen (**Standard Mode** och **Multiple VLANs Mode**) efter behov. Se nedan för mer information.

    ??? "Standard Mode"

        Standard Mode gör att en port kan överföra otaggad trafik för ett enda VLAN och används vanligtvis för att ansluta slutenheter, till exempel datorer, skrivare och IP-kameror.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: Anger vilket nätverk som otaggad trafik som tas emot på porten tilldelas. Trafik som tillhör valt VLAN skickas via porten utan VLAN-taggar. Du kan välja ett nätverk för porten i listrutan: antingen ett av standardnätverken (`main (1)`, `guest (9)` eller `iot (10)`) eller ett subnät som du har skapat.

            Om du till exempel väljer `guest (9)` som Native Network för LAN-porten och ansluter en dator till den, tilldelas otaggad trafik från datorn till `VLAN 9`. Datorn ansluts till gästnätverket och följer dess åtkomstregler.

    ??? "Multiple VLANs Mode"

        Multiple VLANs Mode gör att en port kan överföra taggad trafik för flera VLAN och, valfritt, otaggad trafik för ett nativt nätverk. Läget används vanligtvis för att ansluta switchar eller åtkomstpunkter som stöder VLAN.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: Anger standardnätverket för otaggad trafik på porten. Du kan välja ett nätverk i listrutan eller välja **Drop Untagged Packets** för att kassera all inkommande trafik utan VLAN-taggar.

        - **Allowed Tagged Networks**: Anger vilka VLAN som får passera porten i taggat läge. Välj VLAN-nätverk i listan; endast matchande trafik vidarebefordras.

            Ange till exempel Native Network till `main (1)` och välj `guest (9)` och `iot (10)` under Allowed Tagged Networks. Porten överför otaggad trafik för huvudnätverket och taggad trafik för gäst- och IoT-nätverken via en enda Ethernet-kabel.

## Dual-Ethernet WAN {#dual-ethernet-wan}

Med Dual-Ethernet WAN kan du ändra en Ethernet-port som normalt är LAN till en sekundär WAN-port för internetåtkomst via två Ethernet-anslutningar. Det ger en tillförlitlig reservanslutning och stöder bandbreddsaggregering där det är kompatibelt. Du kan även ansluta till två oberoende nätverk, till exempel arbete och privat, samtidigt utan extra maskinvara.

??? "Supported Models"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **Obs!** GL-E5800 (Mudi 7) har en Ethernet-port (LAN som standard, kan ändras till WAN) och en **OTG-aktiverad USB-C-port**. Lägg till en andra Ethernet-port för Dual-Ethernet WAN genom att ansluta en separat såld USB‑C-till-Ethernet-adapter till USB‑C-porten.

??? "Unsupported Models"
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

Följ stegen nedan för att ändra en LAN-port till en WAN-port. I exemplet används Slate 7 (GL-BE3600).

1. Klicka på **Settings** för den LAN-port som du vill konfigurera på sidan **Ethernet Port**.

    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    Ändra sedan portrollen till **WAN** och klicka på **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Återgå till sidan Ethernet Port och kontrollera att portrollen har ändrats till WAN.

    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. Den valda porten fungerar nu som WAN-port. Fortsätt med att konfigurera Multi-WAN [här](multi-wan.md).

## VLAN {#vlan}

### Vad är ett VLAN? {#what-is-vlan}

VLAN (Virtual Local Area Network, virtuellt lokalt nätverk) är en teknik som delar upp ett fysiskt nätverk i flera logiska nätverk. Den hjälper dig att separera trafik från olika grupper av enheter och hantera deras behörigheter för nätverksåtkomst oberoende av varandra.

Enheter som är anslutna till samma switch kan tilldelas olika VLAN. Enheter i samma VLAN kan normalt kommunicera direkt, medan olika VLAN är isolerade på lager 2. Kommunikation mellan VLAN kräver routning på lager 3 och måste tillåtas av tillämpliga brandväggs- eller åtkomstregler.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### Användningsområden för VLAN {#vlan-use-cases}

VLAN rekommenderas i följande situationer:

- **Separera kontors- och gästnätverk**: Tilldela kontorsenheter och gästenheter olika VLAN. Ge gäster tillgång till internet och använd åtkomstregler för att begränsa deras åtkomst till interna resurser, till exempel kontorsdatorer och NAS-enheter.

- **Hantera IoT-enheter separat**: Placera kameror, smarta hemenheter och andra IoT-enheter i ett separat nätverk med egna åtkomstbehörigheter.

- **Överför flera nätverk via en Ethernet-kabel**: Anslut en switch eller AP som stöder VLAN för att överföra kontors-, gäst- och andra nätverk via en enda kabel och minska kabeldragningen.

### VLAN-ID och VLAN-tagg {#vlan-id-vs-vlan-tag}

Nätverksenheter använder **VLAN-ID:n** för att skilja mellan VLAN och **VLAN-taggar** för att överföra VLAN-information i Ethernet-ramar.

- Ett **VLAN-ID** är en numerisk identifierare för ett VLAN, från **1** till **4094**, till exempel `VLAN 8` eller `VLAN 20`.

- En **VLAN-tagg** är ett fält som infogas i en Ethernet-ram och innehåller VLAN-ID:t, så att nätverksenheter kan avgöra vilket VLAN trafiken tillhör.

Trafik kan vara **otaggad** eller **taggad**, beroende på om den har en VLAN-tagg:

- **Otaggad trafik**: Trafik utan VLAN-tagg. Slutenheter, till exempel datorer och skrivare, skickar vanligtvis otaggad trafik. Den mottagande porten tilldelar trafiken till ett VLAN utifrån portens konfiguration. Om du till exempel anger Native Network för en port till ett nätverk med VLAN-ID 20 tilldelas inkommande otaggad trafik till `VLAN 20`.

- **Taggad trafik**: Trafik som har en VLAN-tagg. Den används ofta på länkar mellan routrar, switchar eller AP:er för att överföra flera VLAN via en enda Ethernet-kabel. VLAN-ID:t i varje tagg skiljer trafiken åt, och de anslutna enheterna måste konfigureras för att hantera motsvarande VLAN.

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
