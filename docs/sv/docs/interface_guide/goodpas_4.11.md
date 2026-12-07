# GoodPAS {#goodpas}

**Obs!** Den här sidan gäller firmware **v4.11.1** och senare. Om din enhet kör en annan firmwareversion väljer du motsvarande guide nedan.

<div class="gl-link-select" data-label="Firmwareversion" data-placeholder="Firmware v4.11.1 och senare" markdown="1">

- [Firmware v4.11.0 och tidigare](goodpas.md)

</div>

---

Öppna **CLOUD SERVICES** -> **GoodPAS** på vänster sida i webbadministrationspanelen.

GoodPAS är en lösning från GL.iNet för privat fjärråtkomst som kombinerar maskinvara och programvara. På GL.iNet-routrar använder GoodPAS protokollet AmneziaWG med inbyggd maskering av trafik för stabila och säkra fjärranslutningar.

GoodPAS upprättar säkra anslutningar mellan en huvudnod och en eller flera klientnoder. Huvudnoden ger åtkomst till sitt lokala nätverk och fungerar som utgångsnod till internet för klientnoderna. Klientnodernas internettrafik går ut via huvudnodens nätverk och använder dess offentliga IP-adress.

Hemroutrar och GoodPAS-donglar kan bara fungera som huvudnoder. Reseroutrar och enheter som kör GoodPAS-appen kan bara fungera som klientnoder.

Du kan ansluta klientnoder till huvudnoden med en tillfällig åtkomstkod som huvudnoden genererar. Du behöver varken skapa ett konto eller logga in för att komma åt hemnätverket när du reser eller arbetar på distans.

**Obs!**

1. För att ansluta en enhet med GoodPAS-appen (klientnod) till en router (huvudnod) måste routern köra firmware v4.11.1 eller senare.

2. Undvik att använda GoodPAS samtidigt med OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale eller Tor. Det kan orsaka routningskonflikter.

3. Network Mode går inte att använda när GoodPAS är aktiverat.

4. När GoodPAS är aktiverat har det högsta routningsprioritet och kan inte kopplas i kedja med VPN Client.

    Om router A och router B till exempel bildar ett GoodPAS-nätverk med router B som utgångsnod går den vidarebefordrade trafiken ut på internet via router B:s offentliga WAN-IP-adress, även när VPN Client är aktiverat på router B. Trafiken går inte genom VPN-klientens tunnel på router B.

## Snabbkonfiguration {#quick-setup}

I det här exemplet används **Flint 2 (GL-MT6000)** och **Beryl AX (GL-MT3000)** för att konfigurera ett GoodPAS-nätverk.

Flint 2 fungerar som hemrouter (huvudnod). Beryl AX fungerar som reserouter (klientnod) och leder trafiken via Flint 2 för internetåtkomst.

![Nätverkstopologi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Anslut Flint 2 till internet.

    Logga in på webbadministrationspanelen på Flint 2 och öppna sidan **INTERNET**. Anslut routern till internet via Ethernet, en repeater, internetdelning eller mobilnät.

    I exemplet nedan är Flint 2 ansluten till internetleverantörens modem (Hong Kong Broadband Network Ltd) med en Ethernet-kabel.

    ![Hemrouterns internetanslutning](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Skapa en åtkomstkod.

    Öppna **CLOUD SERVICES** -> **GoodPAS** på webbadministrationspanelen på Flint 2. Klicka på **Get Started**.

    ![Huvudnod](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    Klicka på **Generate Access Code** under **Client Invitations**.

    ![Knapp för att skapa åtkomstkod](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    En åtkomstkod skapas. Använd koden för att ansluta en GL.iNet-reserouter eller en enhet med GoodPAS-appen till huvudnoden.

    Om du använder GoodPAS-appen på en mobil enhet kan du även skanna QR-koden för att ansluta.

    **Obs!** Åtkomstkoden gäller i **30** minuter. När giltighetstiden löper ut behöver du skapa en ny kod. Du kan ha upp till 5 väntande åtkomstkoder samtidigt. Ta bort en oanvänd kod innan du skapar en ny om gränsen har nåtts.

    ![Åtkomstkod och QR-kod](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Anslut Beryl AX till internet.

    Logga in på webbadministrationspanelen på Beryl AX och öppna sidan **INTERNET**. Anslut routern till internet via Ethernet, en repeater, internetdelning eller mobilnät.

    I exemplet nedan är Beryl AX ansluten till den personliga surfzonen på en iPhone 17 i Shenzhen som använder China Unicoms nät i Guangdongprovinsen.

    ![Reserouterns nätverk](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Ange åtkomstkoden.

    Öppna **CLOUD SERVICES** -> **GoodPAS** på webbadministrationspanelen på Beryl AX. Klicka på **Get Started**.

    ![Klientnod](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Ange åtkomstkoden från steg 2.

    ![Ange åtkomstkoden](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Vänta tills verifieringen är klar.

    ![Verifiering pågår](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX ansluter till Flint 2. Du kan nu surfa säkert via ditt hemnätverk.

5. Hantera GoodPAS-anslutningen.

    På reseroutern kan du kontrollera anslutningsstatus, testa länkens hastighet och synkronisera Wi-Fi-inställningarna.

    ![Anslutning på reseroutern](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    På hemroutern kan du även visa anslutna enheter och hur länge de har varit anslutna, koppla från enheter och hantera åtkomstkoder som har löpt ut.

    ![Anslutna klienter på hemroutern](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## Testa anslutningen {#test-connectivity}

1. Anslut en bärbar dator eller telefon till Beryl AX:s Wi-Fi.

2. Öppna en webbläsare och gå till [ipcheck.ing](https://ipcheck.ing/){target="_blank"} eller en annan webbplats som visar din offentliga IP-adress.

    Webbplatsen visar Flint 2:s offentliga IP-adress. Det bekräftar att Beryl AX använder Flint 2 för internetåtkomst.

    ![Offentlig IP-adress för Flint 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Koppla från GoodPAS på Beryl AX och uppdatera sedan webbsidan för att söka efter IP-adressen igen.

    Webbplatsen visar nu Beryl AX:s offentliga IP-adress. Det bekräftar att Beryl AX använder sitt lokala nätverk för internetåtkomst.

    ![Offentlig IP-adress för Beryl AX](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Testa länkens hastighet {#link-speed-test}

Med **Link Speed Test** kan du mäta hastigheten mellan huvudnoden och klientnoden över GoodPAS-länken.

**Obs!** Testet mäter endast kapaciteten i GoodPAS-länken. Det mäter inte hastigheten på din internetanslutning.

![Test av länkhastighet](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Klicka på **Run Speedtest** och vänta på resultatet som visas nedan.

![Testresultat](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency** anger fördröjningen i millisekunder (ms).

- **Link Speed** anger länkens hastighet i megabit per sekund (Mbps).

- **Last Time** visar datum och tid för det senaste testet.

## Synkronisera Wi-Fi-inställningar {#sync-wireless-settings}

Med **Sync Wireless Settings** kan din reserouter (klientnod) hämta Wi-Fi-namn (SSID) och lösenord från din hemrouter (huvudnod). Enheter som redan har sparat uppgifterna kan ansluta utan att du anger ett nytt Wi-Fi-namn eller lösenord.

**Obs!** Funktionen är bara tillgänglig på routrar som är konfigurerade som klientnoder.

Klicka på **Get Now** i det här avsnittet för att hämta de tillgängliga Wi-Fi-näten från hemnätverket.

![Hämta tillgängliga Wi-Fi-nätverk](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Välj ett eller flera nätverk att synkronisera. Om du till exempel bara väljer hemrouterns 5 GHz-nätverk används dess Wi-Fi-namn och lösenord i reserouterns 5 GHz-nätverk. Klicka på **Sync**.

![Välj Wi-Fi-nätverk](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

Det synkroniserade Wi-Fi-nätverket visas nu i avsnittet.

![Synkroniserade Wi-Fi-nätverk](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

Du kan också kontrollera de uppdaterade Wi-Fi-inställningarna på sidan **WIRELESS** på reseroutern. Nätverk som du inte valde behåller sina inställningar.

![Uppdaterade Wi-Fi-inställningar](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. Synkroniseringen ändrar bara de valda Wi-Fi-näten på reseroutern. Enheter på ett berört nätverk kan kopplas från och behöva ansluta igen med de synkroniserade uppgifterna.

    2. Om du kopplar från eller återställer GoodPAS på reseroutern återställs de tidigare Wi-Fi-inställningarna inte automatiskt. Öppna sidan **WIRELESS** och ändra inställningarna manuellt.

## Åtkomstläge {#access-mode}

Öppna **Access Mode** på reseroutern för att aktivera eller inaktivera **Visible on LAN** efter behov.

![Inställningen Visible on LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Enabled**. Dina enheter kan kommunicera direkt med lokala enheter. All internettrafik går fortfarande genom den säkra tunneln. Det kan hända att du inte kan komma åt huvudnodens lokala nätverk.

- **Disabled**. Dina enheter är dolda för andra enheter på klientnodens lokala nätverk. Lokala tjänster som CarPlay, skärmdelning och uppkopplade hemfunktioner kanske inte fungerar. Du kan komma åt huvudnodens lokala nätverk och all internettrafik går genom den säkra tunneln.

## Vanliga frågor {#faq}

1. **Vilket format har den dynamiska åtkomstkoden och hur länge gäller den?**

    Koden består av 8 versaler och gäller i **30** minuter.

2. **Kan jag använda samma åtkomstkod på flera enheter?**

    Varje åtkomstkod kan bara ansluta en enhet. Skapa en ny kod för att ansluta ytterligare en enhet.

3. **Vad händer om jag tar bort en klientnod från GoodPAS-klientlistan på huvudnoden?**

    Klientnoden kopplas från GoodPAS och använder sitt lokala nätverk för internetåtkomst. Skapa en ny åtkomstkod på huvudnoden och ange den på klientnoden för att ansluta igen.

4. **När går reseroutern över till vänteläge?**

    Reseroutern går över till vänteläge om huvudnoden förlorar sin internetåtkomst.

5. **Vad gör knappen Reset längst upp till höger på reserouterns GoodPAS-sida?**

    Den raderar all nuvarande GoodPAS-konfiguration på reseroutern och kopplar från den säkra länken. Reseroutern återgår till sidan **GoodPAS**. Åtgärden kan inte ångras.

    ![Återställ klientnoden](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Vad händer med reseroutern om jag återställer GoodPAS på hemroutern?**

    När GoodPAS återställs på hemroutern tas de anslutna klienterna bort och får internetåtkomst via sina lokala nätverk. Hemroutern återgår till sidan **GoodPAS**.

    ![Återställ huvudnoden](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Varför kan enheter med GoodPAS-appen inte ansluta till min hemrouter?**

    Kontrollera att hemroutern kör firmware v4.11.1 eller senare och att åtkomstkoden är oanvänd och fortfarande giltig. Skapa en ny kod om den har använts eller löpt ut.

---

Har du fler frågor? Besök vårt [forum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
