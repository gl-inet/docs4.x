# Ethernet Port {#ethernet-port}

**Opmerking**: Deze pagina geldt voor firmware v4.10 en hoger. Als je apparaat een andere firmwareversie gebruikt, selecteer je hieronder de bijbehorende handleiding.

<div class="gl-link-select" data-label="Firmwareversie" data-placeholder="Firmware v4.10 en hoger" markdown="1">

- [Firmware v4.9 en ouder](ethernet_port.md)

</div>

---

Ga links in het webbeheerpaneel naar **NETWORK** -> **Ethernet Port**.

Deze pagina toont alle interfaces van de router. Je kunt de verbindingsstatus van elke interface bekijken, de rollen van Ethernet-poorten (WAN of LAN) beheren en poortgegevens, zoals het MAC-adres en de onderhandelde snelheid, bekijken. Daarnaast kun je fysieke interfaces aan gemaakte subnets toewijzen.

In het volgende voorbeeld wordt Slate 7 (GL-BE3600) gebruikt. De beschikbare poorten kunnen per model verschillen.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: wanneer het poortpictogram blauw is gemarkeerd, is de fysieke link actief.

- **Link Down**: wanneer het poortpictogram grijs is, is de fysieke link inactief.

- **Speed**: onderhandelde overdrachtssnelheid van de Ethernet-poort.

- **MAC**: MAC-adres van de poort.

- **VLAN Mode**: de bedrijfsmodus van LAN-poorten kan worden ingesteld op Standard Mode of Multiple VLANs Mode.

- **Native Network**: het standaard niet-getagde subnet dat aan de LAN-poort is toegewezen.

- **Allowed VLANs**: bepaalt welke getagde VLAN's in Multiple VLANs Mode via deze poort mogen worden doorgestuurd.

- **Settings**: klik om de configuratiepagina van een afzonderlijke poort te openen.

## WAN {#wan}

Dit gedeelte toont Port Mode (WAN of LAN), het MAC-adres en de onderhandelde snelheid.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: de huidige bedrijfsmodus van de fysieke WAN-poort. Je kunt deze zo nodig op LAN instellen.

- **MAC Mode**: standaard Factory Mode. Je kunt overschakelen naar Clone Mode of Random Mode.

- **MAC Address**: het MAC-adres van de WAN-interface.

- **Negotiated Network Port Rate**: de onderhandelde linksnelheid van de WAN-interface. Deze wordt alleen weergegeven wanneer een geldige link wordt gedetecteerd.

## LAN {#lan}

In dit gedeelte kun je de onderhandelde linksnelheid van de LAN-poort bekijken en de VLAN-modus en netwerktoewijzingen configureren.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: bepaalt de poortrol van de fysieke LAN-poort. De standaardwaarde is **LAN**.

    Op ondersteunde modellen kun je een aangewezen LAN-poort als secundaire WAN-poort configureren. Zie [Dual-Ethernet WAN](#dual-ethernet-wan) voor meer informatie.

- **Negotiated Network Port Rate**: de onderhandelde linksnelheid van de LAN-interface. Deze wordt alleen weergegeven wanneer een geldige link wordt gedetecteerd.

- **Mode**: je kunt naar behoefte kiezen tussen twee VLAN-modi (**Standard Mode** en **Multiple VLANs Mode**). Hieronder vind je meer informatie.

    ??? "Standard Mode"

        Met Standard Mode kan een poort niet-getagd verkeer voor één VLAN doorgeven. Deze modus wordt doorgaans gebruikt om eindapparaten, zoals computers, printers en IP-camera's, aan te sluiten.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: bepaalt aan welk netwerk niet-getagd verkeer dat op deze poort wordt ontvangen, wordt toegewezen. Verkeer dat tot de geselecteerde VLAN behoort, wordt zonder VLAN-tags via deze poort verzonden. Je kunt in de vervolgkeuzelijst een netwerk voor deze poort selecteren: een van de standaardnetwerken (`main (1)`, `guest (9)` of `iot (10)`) of een subnet dat je hebt gemaakt.

            Als je bijvoorbeeld `guest (9)` als Native Network voor deze LAN-poort selecteert en er een computer op aansluit, wordt niet-getagd verkeer van de computer aan `VLAN 9` toegewezen. De computer maakt deel uit van het gastnetwerk en volgt de toegangsregels van dat netwerk.

    ??? "Multiple VLANs Mode"

        Met Multiple VLANs Mode kan een poort getagd verkeer voor meerdere VLAN's doorgeven en optioneel niet-getagd verkeer voor een native netwerk. Deze modus wordt doorgaans gebruikt om switches of access points met VLAN-ondersteuning aan te sluiten.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: bepaalt het standaardnetwerk voor niet-getagd verkeer op deze poort. Je kunt een netwerk uit de vervolgkeuzelijst selecteren of **Drop Untagged Packets** kiezen om al het inkomende verkeer zonder VLAN-tags te verwijderen.

        - **Allowed Tagged Networks**: bepaalt welke VLAN's met tags via deze poort mogen worden doorgestuurd. Selecteer VLAN-netwerken uit de lijst; alleen overeenkomend verkeer wordt doorgestuurd.

            Stel bijvoorbeeld Native Network in op `main (1)` en selecteer `guest (9)` en `iot (10)` onder Allowed Tagged Networks. De poort geeft niet-getagd verkeer voor het hoofdnetwerk en getagd verkeer voor het gastnetwerk en IoT-netwerk door via één Ethernet-kabel.

## Dual-Ethernet WAN {#dual-ethernet-wan}

Met Dual-Ethernet WAN kun je een standaard LAN-Ethernet-poort omschakelen naar een secundaire WAN-poort voor internettoegang via twee Ethernet-verbindingen. Dit biedt een betrouwbare back-upverbinding en ondersteunt, indien compatibel, bandbreedteaggregatie voor toepassingen met veel bandbreedte. Je kunt ook tegelijk verbinding maken met twee onafhankelijke netwerken, bijvoorbeeld voor werk en privé, zonder extra hardware.

??? "Ondersteunde modellen"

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

    **Opmerking**: GL-E5800 (Mudi 7) heeft één Ethernet-poort, standaard LAN maar omschakelbaar naar WAN, en een **USB-C-poort met OTG-ondersteuning**. Sluit een afzonderlijk verkrijgbare USB‑C-naar-Ethernet-adapter aan op de USB‑C-poort om een tweede Ethernet-poort voor Dual-Ethernet WAN toe te voegen.

??? "Niet-ondersteunde modellen"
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

Volg de onderstaande stappen om een LAN-poort naar een WAN-poort om te schakelen. Slate 7 (GL-BE3600) wordt als voorbeeld gebruikt.

1. Klik op de pagina **Ethernet Port** op **Settings** voor de LAN-poort die je wilt configureren.

    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    Wijzig vervolgens de poortrol in **WAN** en klik op **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Je kunt naar de pagina Ethernet Port terugkeren om te controleren of de poortrol naar WAN is gewijzigd.

    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. De geselecteerde poort werkt nu als WAN-poort. Je kunt [hier](multi-wan.md) verdergaan met de configuratie van Multi-WAN.

## VLAN {#vlan}

### Wat is een VLAN? {#what-is-vlan}

VLAN (Virtual Local Area Network) is een technologie die een fysiek netwerk in meerdere logische netwerken verdeelt. Hiermee kun je verkeer van verschillende groepen apparaten scheiden en hun toegangsrechten tot het netwerk onafhankelijk beheren.

Apparaten die met dezelfde switch zijn verbonden, kunnen aan verschillende VLAN's worden toegewezen. Apparaten in dezelfde VLAN kunnen normaal gesproken rechtstreeks communiceren, terwijl verschillende VLAN's op laag 2 van elkaar zijn geïsoleerd. Communicatie tussen VLAN's vereist routering op laag 3 en moet door de toepasselijke firewall- of toegangsregels worden toegestaan.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### Toepassingen van VLAN's {#vlan-use-cases}

VLAN's worden aanbevolen in de volgende situaties:

- **Kantoor- en gastnetwerken scheiden**: wijs kantoorapparaten en apparaten van gasten aan verschillende VLAN's toe. Geef gasten toegang tot internet en gebruik toegangsregels om hun toegang tot interne bronnen, zoals kantoorcomputers en NAS-apparaten, te beperken.

- **IoT-apparaten afzonderlijk beheren**: plaats camera's, smarthomeapparaten en andere IoT-apparaten in een afzonderlijk netwerk met eigen toegangsrechten.

- **Meerdere netwerken via één Ethernet-kabel doorgeven**: sluit een switch of AP met VLAN-ondersteuning aan om kantoor-, gast- en andere netwerken via één kabel door te geven en zo minder bekabeling te gebruiken.

### VLAN-ID en VLAN-tag {#vlan-id-vs-vlan-tag}

Netwerkapparaten gebruiken **VLAN-ID's** om VLAN's te onderscheiden en **VLAN-tags** om VLAN-informatie in Ethernet-frames op te nemen.

- Een **VLAN-ID** is een numerieke identificatie voor een VLAN, van **1** tot **4094**, zoals `VLAN 8` of `VLAN 20`.

- Een **VLAN-tag** is een veld dat in een Ethernet-frame wordt ingevoegd en de VLAN-ID bevat. Hiermee kunnen netwerkapparaten bepalen tot welke VLAN het verkeer behoort.

Verkeer kan **niet-getagd** of **getagd** zijn, afhankelijk van of het een VLAN-tag bevat:

- **Niet-getagd verkeer**: verkeer zonder VLAN-tag. Eindapparaten, zoals computers en printers, verzenden doorgaans niet-getagd verkeer. De ontvangende poort wijst dit op basis van de poortconfiguratie aan een VLAN toe. Als je bijvoorbeeld Native Network van een poort instelt op een netwerk met VLAN-ID 20, wordt inkomend niet-getagd verkeer aan `VLAN 20` toegewezen.

- **Getagd verkeer**: verkeer dat een VLAN-tag bevat. Dit wordt vaak gebruikt op verbindingen tussen routers, switches of AP's om meerdere VLAN's via één Ethernet-kabel door te geven. De VLAN-ID in elke tag onderscheidt het verkeer, en de aangesloten apparaten moeten zijn geconfigureerd om de bijbehorende VLAN's te verwerken.

---

Heb je nog vragen? Bezoek ons [Community Forum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
