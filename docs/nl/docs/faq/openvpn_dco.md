# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) is een versnellingsfunctie van OpenVPN. Als een apparaat deze functie gebruikt, versleutelt en ontsleutelt de kernel de datapakketten in plaats van het OpenVPN-proces in de gebruikersruimte. Dit verhoogt de VPN-doorvoer aanzienlijk en vermindert het CPU-gebruik van het apparaat.

Dit artikel legt uit wat OpenVPN DCO is, hoe het op GL.iNet-routers werkt en hoe je nagaat of een apparaat het ondersteunt.

## 1. Wat is OpenVPN DCO {#1-what-is-openvpn-dco}

Een OpenVPN-verbinding bestaat uit twee delen:

* **Besturingskanaal** – TLS-handshake, verificatie, sleutelonderhandeling en sessiebeheer.

* **Datakanaal** – versleuteling, ontsleuteling en doorsturen van elk pakket dat door de tunnel gaat.

Traditioneel draaien beide delen in het proces `openvpn` in de gebruikersruimte. Elk pakket wordt van de kernel naar het OpenVPN-proces gekopieerd, daar versleuteld of ontsleuteld, vervolgens teruggekopieerd naar de kernel en doorgestuurd. Deze dubbele kopie in combinatie met verwerking op één thread is de belangrijkste reden dat de OpenVPN-doorvoer meestal beperkt blijft tot enkele honderden Mbps, ook op snelle hardware.

OpenVPN DCO (Data Channel Offload, ook geschreven als `ovpn-dco`) verplaatst het **datakanaal** met een speciale kernelmodule naar de kernel. Het proces `openvpn` in de gebruikersruimte behoudt alleen het **besturingskanaal** en verzorgt de aansturing:

* Pakketten worden rechtstreeks in de kernel versleuteld, ontsleuteld en doorgestuurd, zonder tussenkomst van het proces in de gebruikersruimte.

* De verwerking kan over meerdere CPU-kernen worden verdeeld, zodat één proces de doorvoer niet langer beperkt.

* Certificaten, verificatie en Perfect Forward Secrecy blijven op dezelfde manier werken. Het datakanaal moet een ondersteund AEAD-algoritme gebruiken.

De tabel vat de verschillen samen:

| | OpenVPN zonder DCO | OpenVPN met DCO |
| -------------------- | ------------------------------------------ | ------------------------------------------- |
| Datakanaal | Gebruikersruimte (proces `openvpn`) | Kernelruimte (DCO-kernelmodule) |
| Besturingskanaal | Gebruikersruimte | Gebruikersruimte (ongewijzigd) |
| Pakketkopieën | Van de kernel naar de gebruikersruimte en terug | Minimaal, binnen de kernel |
| Gebruik van meerdere kernen | Eén thread, beperkt tot één CPU-kern | Parallel, verdeeld over meerdere CPU-kernen |
| Versleuteling van het datakanaal | AEAD en compatibele algoritmen zonder AEAD | Alleen AEAD, zoals AES-GCM of CHACHA20-POLY1305 |
| Typische doorvoer | Honderden Mbps | Tot enkele Gbps, afhankelijk van de hardware |

OpenVPN DCO vereist **OpenVPN 2.6.0 of hoger** en een bijpassende DCO-kernelmodule. Bevat de configuratie een optie die niet samengaat met DCO, zoals compressie, dan kan OpenVPN DCO uitschakelen en het traditionele datakanaal in de gebruikersruimte gebruiken.

## 2. OpenVPN DCO op GL.iNet-routers {#2-openvpn-dco-on-glinet-routers}

### 2.1 Voordelen {#21-benefits}

Op GL.iNet-routers maakt OpenVPN DCO deel uit van de firmware. Je hoeft geen extra pakket te installeren. Zodra de router firmware met DCO gebruikt en een compatibele tunnel met de peer heeft onderhandeld, verwerkt de kernel van de router het datakanaal.

Dit heeft de volgende voordelen:

* **Aanzienlijk hogere OpenVPN-doorvoer.** Afhankelijk van het model haalt OpenVPN enkele honderden Mbps en maximaal 1.5 Gbps. Daardoor is OpenVPN geschikt voor gigabitbreedband.

* **Lagere CPU-belasting en minder vertraging.** Versleuteling neemt niet langer alle CPU-capaciteit in beslag. De router blijft goed reageren en andere functies, zoals Wi-Fi, advertentieblokkering en verkeersstatistieken, blijven normaal werken.

* **Stabielere lange sessies.** Bij veel verkeer voorkomt verwerking in de kernel knelpunten in de gebruikersruimte. Dit helpt bij site-to-siteverbindingen en tunnels die altijd actief zijn.

DCO werkt zowel wanneer de GL.iNet-router als **OpenVPN-client** verbinding maakt met een VPN-dienst of externe server, als wanneer hij als **OpenVPN-server** verbindingen van externe clients accepteert.

De OpenVPN-snelheid hangt ook af van het apparaat aan de andere kant. Ondersteunt dat apparaat geen DCO, dan verwerkt het de pakketten in de gebruikersruimte en begrenst het de tunnelsnelheid.

### 2.2 Ondersteunde modellen {#22-supported-models}

OpenVPN DCO is beschikbaar op GL.iNet-routers die je kunt upgraden naar **firmware v4.8 of hoger**. Deze modellen worden al geleverd met **OpenVPN 2.6.0 of hoger**, de minimumversie voor DCO.

??? "Ondersteunde modellen"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **Opmerking**: Modellen met ※ ondersteunen OpenVPN DCO vanaf bètafirmware v4.8.2.

??? "Niet-ondersteunde modellen"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

### 2.3 OpenVPN DCO activeren {#23-how-to-enable-it}

Op ondersteunde GL.iNet-routers is OpenVPN DCO ingebouwd in de firmware en wordt het automatisch gebruikt.

Als je GL.iNet-router aan alle onderstaande voorwaarden voldoet, gebruikt de router automatisch DCO wanneer een OpenVPN-tunnel wordt opgezet. Het apparaat aan de andere kant bepaalt zelf of het ook DCO kan gebruiken. Zie [3.2 Compatibiliteit controleren](#32-compatibility-check).

1. Gebruik een ondersteund model. Zie [2.2 Ondersteunde modellen](#22-supported-models).
2. Upgrade de firmware naar v4.8 of hoger.
3. Stel de [OpenVPN-client](../interface_guide/openvpn_client.md) of [OpenVPN-server](../interface_guide/openvpn_server.md) in op de GL.iNet-router.
4. Gebruik de modus **Tun** met een bijbehorend TUN-clientprofiel. Behoud het standaardalgoritme **AES-256-GCM** of kies een ander ondersteund AEAD-algoritme, zoals CHACHA20-POLY1305. Controleer het profiel op opties die niet compatibel zijn met DCO, zoals `compress` of `disable-dco`.

## 3. OpenVPN DCO op andere apparaten {#3-openvpn-dco-on-other-devices}

### 3.1 Gebruiksscenario {#31-typical-scenario}

Een gangbaar gebruiksscenario is om de GL.iNet-router als **OpenVPN-server** te gebruiken, bijvoorbeeld thuis, op kantoor of op een reisrouter met een openbaar IP-adres. Importeer het geëxporteerde clientconfiguratiebestand vervolgens op een ander apparaat dat ook OpenVPN DCO ondersteunt, bijvoorbeeld:

* een andere GL.iNet-router als client voor een site-to-sitetunnel of voor externe toegang.

* een Linux-pc, mini-pc of x86-server met OpenVPN 2.6.0 of hoger en de DCO-kernelmodule.

* een andere router, NAS of een ander apparaat waarvan de firmware OpenVPN 2.6.0 of hoger met ingeschakelde DCO bevat.

### 3.2 Compatibiliteit controleren {#32-compatibility-check}

Controleer of het andere apparaat aan alle onderstaande voorwaarden voldoet.

??? "Voorwaarde 1: OpenVPN 2.6.0 of hoger met bijpassende DCO-ondersteuning in de kernel"

    Voer deze opdracht uit op het apparaat:

    ```
    openvpn --version
    ```

    Het versienummer moet **2.6.0 of hoger** zijn, de OpenVPN-build moet DCO ondersteunen en er moet een bijpassende DCO-module beschikbaar zijn voor de actieve kernel. Het versienummer alleen is niet voldoende.

    In OpenVPN 2.6 betekent de aanduiding `[DCO]` in de versiegegevens dat de OpenVPN-build DCO ondersteunt. Je kunt hieruit niet afleiden of de kernelmodule beschikbaar is of de tunnel DCO gebruikt.

    Start op Linux de tunnel en controleer het OpenVPN-opstartlogboek. Een melding als `DCO device tun0 opened` bevestigt dat OpenVPN een DCO-interface heeft geopend. De naam van de interface kan afwijken. Staat er "Kernel support for ovpn-dco missing, disabling data channel offload", dan ontbreekt de vereiste kernelondersteuning en is DCO uitgeschakeld.

??? "Voorwaarde 2: Het versleutelingsalgoritme is AES-GCM of CHACHA20-POLY1305"

    DCO ondersteunt alleen AEAD-algoritmen. Controleer `data-ciphers` of `cipher` in de instellingen die de server doorstuurt of in het clientprofiel:

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    Op een GL.iNet-router is **AES-256-GCM** de standaardwaarde voor **Encryption Algorithm**. Controleer bij OpenVPN 2.6 de instelling `data-ciphers` op beide eindpunten en ga na of de tunnel een ondersteund AEAD-algoritme onderhandelt.

    Gebruikt de tunnel een ouder algoritme zoals AES-256-CBC, dan wordt DCO niet gebruikt.

??? "Voorwaarde 3: De configuratie bevat geen opties die niet samengaan met DCO"

    Stel **Device Mode** op de server in op **Tun** en gebruik een bijbehorend TUN-clientprofiel. Controleer vervolgens de lokale configuratie op beide eindpunten en de door de server doorgestuurde opties op instellingen die DCO uitschakelen:

    * `disable-dco`

    * `compress`

    * andere opties die niet samengaan met DCO

    Als een dergelijke optie aanwezig is, schakelt OpenVPN DCO automatisch uit.

**Beknopte controlelijst**

| Controle | Voorwaarde |
| ---------------------------- | ----------------------------------------------------------------- |
| `openvpn --version` | 2.6.0 of hoger |
| DCO-ondersteuning | De OpenVPN-build ondersteunt DCO, een bijpassende kernelmodule is beschikbaar en de opstartlogboeken bevestigen dat DCO wordt gebruikt. |
| Versleutelingsalgoritme | AES-GCM of CHACHA20-POLY1305 |
| Doorgestuurde serveropties of clientprofiel | Geen `disable-dco`, `compress` of andere opties die niet samengaan met DCO. |

### 3.3 Instellen {#33-setup-steps}

De stappen zijn hetzelfde, ongeacht welk apparaat je als client gebruikt:

1. Ga op de GL.iNet-router naar **VPN** -> **OpenVPN Server**. Klik voor de eerste configuratie op **Generate Configuration**. Controleer of **Device Mode** op **TUN** en **Encryption Algorithm** op **AES-256-GCM** staat. Klik vervolgens op **Export Client Configuration**.
2. Start de OpenVPN-server.
3. Importeer het `.ovpn`-bestand samen met eventuele inloggegevens op het andere apparaat.
4. Start de tunnel. Elk apparaat controleert zelf de voorwaarden in [3.2 Compatibiliteit controleren](#32-compatibility-check) en draagt de verwerking van het datakanaal over aan de kernel als het aan de voorwaarden voldoet.

Houd rekening met het volgende:

* **Elk eindpunt controleert zijn eigen configuratie.** De OpenVPN-client en -server moeten elk lokaal DCO ondersteunen en compatibele tunnelinstellingen gebruiken.
* **Elk eindpunt draagt de verwerking zelfstandig over.** Een apparaat gebruikt DCO wanneer zijn eigen configuratie en de onderhandelde tunnelinstellingen compatibel zijn. Ondersteunt de peer geen DCO, dan wordt de tunnel nog steeds normaal opgezet. De peer verwerkt pakketten dan in de gebruikersruimte, waardoor de totale snelheid wordt begrensd. Aan jouw kant blijft DCO actief.
* **Openbare VPN-diensten gebruiken vaak geen DCO.** Veel commerciële aanbieders hebben DCO niet op hun servers ingeschakeld. Je router kan zelf DCO gebruiken, maar de server van de aanbieder verwerkt pakketten in de gebruikersruimte en begrenst zo de tunnelsnelheid. Wil je aan beide kanten DCO gebruiken, dan is een server in eigen beheer, bijvoorbeeld een GL.iNet-router, een betrouwbare keuze.

---

Gerelateerde artikelen:

* [OpenVPN-client](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [OpenVPN-server](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN Data Channel Offload (officiële README)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: betere VPN-prestaties](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

Heb je nog vragen? Bezoek ons [forum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
