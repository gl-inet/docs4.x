# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) är en funktion som accelererar OpenVPN. När en enhet använder DCO sköter kärnan kryptering och dekryptering av datapaketen i stället för OpenVPN-processen i användarutrymmet. Det ökar VPN-genomströmningen avsevärt och minskar enhetens CPU-belastning.

Här beskrivs vad OpenVPN DCO är, hur det fungerar på GL.iNet-routrar och hur du kontrollerar om en enhet stöder det.

## 1. Vad är OpenVPN DCO? {#1-what-is-openvpn-dco}

En OpenVPN-anslutning har två delar:

* **Kontrollkanal** – TLS-handskakning, autentisering, nyckelförhandling och sessionshantering.

* **Datakanal** – kryptering, dekryptering och vidarebefordran av varje paket som passerar genom tunneln.

Traditionellt körs båda delarna i processen `openvpn` i användarutrymmet. Varje paket måste kopieras från kärnan till OpenVPN-processen, krypteras eller dekrypteras där och sedan kopieras tillbaka till kärnan för vidarebefordran. Den dubbla kopieringen och bearbetningen i en enda tråd är huvudorsaken till att OpenVPN-genomströmningen normalt är begränsad till några hundra Mbps även på snabb maskinvara.

OpenVPN DCO (Data Channel Offload, även skrivet `ovpn-dco`) flyttar **datakanalen** till kärnan med en dedikerad kärnmodul. Processen `openvpn` i användarutrymmet behåller endast **kontrollkanalen** och sköter styrningen:

* Paketen krypteras, dekrypteras och vidarebefordras direkt i kärnan utan att skickas via processen i användarutrymmet.

* Bearbetningen kan fördelas över flera CPU-kärnor, så genomströmningen begränsas inte längre av en enda process.

* Certifikat, autentisering och Perfect Forward Secrecy fungerar som tidigare. Datakanalen måste använda ett AEAD-chiffer som stöds.

Tabellen sammanfattar skillnaderna:

| | OpenVPN utan DCO | OpenVPN med DCO |
| -------------------- | ------------------------------------------ | ------------------------------------------- |
| Datakanal | Användarutrymme (processen `openvpn`) | Kärnutrymme (DCO-kärnmodul) |
| Kontrollkanal | Användarutrymme | Användarutrymme (oförändrat) |
| Kopiering av paket | Från kärnan till användarutrymmet och tillbaka | Minimal, hanteras i kärnan |
| Användning av flera kärnor | En tråd, begränsad till en CPU-kärna | Parallell bearbetning på flera CPU-kärnor |
| Datakanalens chiffer | AEAD och kompatibla chiffer utan AEAD | Endast AEAD, till exempel AES-GCM eller CHACHA20-POLY1305 |
| Typisk genomströmning | Hundratals Mbps | Upp till flera Gbps, beroende på maskinvaran |

OpenVPN DCO kräver **OpenVPN 2.6.0 eller senare** och en motsvarande DCO-kärnmodul. Om konfigurationen innehåller ett alternativ som är inkompatibelt med DCO, till exempel komprimering, kan OpenVPN inaktivera DCO och använda den traditionella datakanalen i användarutrymmet.

## 2. OpenVPN DCO på GL.iNet-routrar {#2-openvpn-dco-on-glinet-routers}

### 2.1 Fördelar {#21-benefits}

På en GL.iNet-router ingår OpenVPN DCO i firmware och kräver inget extra paket. När routern kör firmware med DCO och tunneln som förhandlats med fjärrpeern är kompatibel med DCO, hanterar routern datakanalen i kärnan.

Fördelarna är följande:

* **Betydligt högre OpenVPN-genomströmning.** Beroende på modell kan OpenVPN nå flera hundra Mbps och upp till 1.5 Gbps. Det gör OpenVPN användbart på gigabitbredband.

* **Lägre CPU-belastning och fördröjning.** Krypteringen upptar inte längre hela CPU:n, så routern fortsätter svara snabbt och andra funktioner som Wi-Fi, annonsblockering och trafikstatistik påverkas inte.

* **Bättre stabilitet vid långa sessioner.** Vid hög trafik undviker bearbetning i kärnan flaskhalsar i användarutrymmet. Det hjälper vid plats-till-plats-anslutningar och tunnlar som alltid är aktiva.

DCO fungerar både när GL.iNet-routern är **OpenVPN-klient** och ansluter till en VPN-tjänst eller fjärrserver, och när den är **OpenVPN-server** och tar emot anslutningar från fjärrklienter.

OpenVPN-hastigheten beror också på fjärrenheten. Om den saknar stöd för DCO bearbetar den paketen i användarutrymmet och begränsar därmed tunnelns hastighet.

### 2.2 Modeller som stöds {#22-supported-models}

OpenVPN DCO finns på GL.iNet-routrar som kan uppgraderas till **firmware v4.8 eller senare**. Dessa modeller levereras redan med **OpenVPN 2.6.0 eller senare**, vilket är minimikravet för DCO.

??? "Modeller som stöds"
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

    **Obs!** Modeller märkta med ※ stöder OpenVPN DCO från betaversion v4.8.2 av firmware.

??? "Modeller som saknar stöd"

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

### 2.3 Aktivera OpenVPN DCO {#23-how-to-enable-it}

På GL.iNet-routrar som stöds ingår OpenVPN DCO i firmware och används automatiskt.

När din GL.iNet-router uppfyller alla krav nedan använder den automatiskt DCO varje gång en OpenVPN-tunnel upprättas. Om fjärrpeern också använder DCO avgörs separat på den sidan. Se [3.2 Kontrollera kompatibiliteten](#32-compatibility-check).

1. Använd en modell som stöds. Se [2.2 Modeller som stöds](#22-supported-models).
2. Uppgradera firmware till v4.8 eller senare.
3. Konfigurera [OpenVPN-klienten](../interface_guide/openvpn_client.md) eller [OpenVPN-servern](../interface_guide/openvpn_server.md) på GL.iNet-routern.
4. Använd läget **Tun** och en motsvarande TUN-klientprofil. Behåll standardchiffret **AES-256-GCM** eller använd ett annat AEAD-chiffer som stöds, till exempel CHACHA20-POLY1305. Kontrollera att profilen saknar alternativ som är inkompatibla med DCO, till exempel `compress` eller `disable-dco`.

## 3. OpenVPN DCO på andra enheter {#3-openvpn-dco-on-other-devices}

### 3.1 Typiskt användningsfall {#31-typical-scenario}

Ett vanligt användningsfall är att använda GL.iNet-routern som **OpenVPN-server** hemma, på kontoret eller på en reserouter med offentlig IP-adress. Importera sedan den exporterade klientkonfigurationen på en annan enhet som också stöder OpenVPN DCO, till exempel:

* en annan GL.iNet-router som är klient i en tunnel för plats-till-plats-anslutning eller fjärråtkomst

* en Linux-dator, minidator eller x86-server med OpenVPN 2.6.0 eller senare och DCO-kärnmodulen

* en annan router, NAS eller nätverksenhet där firmware innehåller OpenVPN 2.6.0 eller senare med aktiverat DCO.

### 3.2 Kontrollera kompatibiliteten {#32-compatibility-check}

Kontrollera att enheten i andra änden uppfyller samtliga villkor nedan.

??? "Villkor 1: OpenVPN 2.6.0 eller senare med motsvarande DCO-stöd i kärnan"

    Kör följande kommando på enheten:

    ```
    openvpn --version
    ```

    Versionsnumret måste vara **2.6.0 eller högre**, OpenVPN-versionen måste vara byggd med DCO-stöd och det måste finnas en motsvarande DCO-modul för den kärna som körs. Versionsnumret räcker inte för att bekräfta stöd.

    I OpenVPN 2.6 anger markeringen `[DCO]` i versionsinformationen att OpenVPN är byggt med DCO-stöd. Markeringen bekräftar inte att kärnmodulen är tillgänglig eller att tunneln använder DCO.

    På Linux startar du tunneln och kontrollerar OpenVPN:s startlogg. Ett meddelande som `DCO device tun0 opened` bekräftar att OpenVPN har öppnat ett DCO-gränssnitt. Gränssnittets namn kan variera. Om loggen visar "Kernel support for ovpn-dco missing, disabling data channel offload" saknas nödvändigt kärnstöd och DCO är inaktiverat.

??? "Villkor 2: Chiffret är AES-GCM eller CHACHA20-POLY1305"

    DCO stöder endast AEAD-chiffer. Kontrollera inställningen `data-ciphers` eller `cipher` bland alternativen som servern skickar eller i klientprofilen:

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    På en GL.iNet-router är **AES-256-GCM** standardvärdet för **Encryption Algorithm**. Med OpenVPN 2.6 kontrollerar du inställningen `data-ciphers` på båda ändpunkterna och verifierar att tunneln förhandlar fram ett AEAD-chiffer som stöds.

    Om tunneln är konfigurerad med ett äldre chiffer som AES-256-CBC används inte DCO.

??? "Villkor 3: Konfigurationen saknar alternativ som är inkompatibla med DCO"

    Ställ in **Device Mode** på **Tun** på servern och använd en motsvarande TUN-klientprofil. Kontrollera sedan den lokala konfigurationen på båda ändpunkterna och alternativen från servern för att upptäcka inställningar som inaktiverar DCO:

    * `disable-dco`

    * `compress`

    * andra alternativ som är inkompatibla med DCO

    Om ett sådant alternativ finns inaktiverar OpenVPN automatiskt DCO.

**Kort checklista**

| Kontroll | Godkänt villkor |
| ---------------------------- | ----------------------------------------------------------------- |
| `openvpn --version` | 2.6.0 eller senare |
| DCO-stöd | OpenVPN är byggt med DCO-stöd, en motsvarande kärnmodul finns och startloggarna bekräftar att DCO används. |
| Datachiffer | AES-GCM eller CHACHA20-POLY1305 |
| Serverns alternativ eller klientprofil | Varken `disable-dco`, `compress` eller andra alternativ som är inkompatibla med DCO. |

### 3.3 Konfigurera anslutningen {#33-setup-steps}

Stegen är desamma oavsett vilken enhet du använder som klient:

1. Gå till **VPN** -> **OpenVPN Server** på GL.iNet-routern. Klicka på **Generate Configuration** för att göra den första konfigurationen. Kontrollera att **Device Mode** är **TUN** och att **Encryption Algorithm** är **AES-256-GCM**. Klicka sedan på **Export Client Configuration**.
2. Starta OpenVPN-servern.
3. Importera `.ovpn`-filen tillsammans med eventuella inloggningsuppgifter på den andra enheten.
4. Starta tunneln. Varje enhet kontrollerar själv villkoren i [3.2 Kontrollera kompatibiliteten](#32-compatibility-check) och låter kärnan hantera datakanalen när villkoren är uppfyllda.

Tänk på följande:

* **Varje ändpunkt kontrollerar sin egen konfiguration.** OpenVPN-klienten och OpenVPN-servern behöver var sitt lokalt DCO-stöd och kompatibla tunnelinställningar.
* **Varje ändpunkt avlastar datakanalen oberoende av den andra.** Enheten använder DCO när dess egen konfiguration och de förhandlade tunnelinställningarna är kompatibla. Om fjärrpeern saknar DCO-stöd upprättas tunneln ändå som vanligt, men fjärrpeern bearbetar paketen i användarutrymmet och begränsar den totala hastigheten. Din ändpunkt fortsätter att använda DCO.
* **Publika VPN-tjänster använder ofta inte DCO.** Många kommersiella leverantörer har ännu inte aktiverat det på sina servrar. Routern kan fortfarande avlasta datakanalen lokalt, men hastigheten begränsas då av leverantörens server, som bearbetar paketen i användarutrymmet. För att säkerställa DCO på båda sidor kan du använda en egen server, till exempel en GL.iNet-router.

---

Relaterade artiklar:

* [OpenVPN-klient](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [OpenVPN-server](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN Data Channel Offload (officiell README)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: bättre VPN-prestanda](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

Har du fler frågor? Besök vårt [forum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
