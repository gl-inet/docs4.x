# Användarhandbok för PAS100 (GL-PAS100) {#pas100-gl-pas100-user-guide}

## Produktöversikt {#product-overview}

PAS100 (GL-PAS100) är en dongel för privat åtkomst. Du kan använda den för att nå nätverket hemma eller på kontoret på distans och komma ut på internet via det nätverket. Den ansluts via Ethernet eller Wi-Fi och fungerar med din befintliga router. Med den inbyggda pekskärmen kan du konfigurera enheten och skapa en åtkomstkod utan en webbportal. När du är borta kan du upprätta en krypterad anslutning till PAS100 med GoodPAS-appen eller en kompatibel GL.iNet-reserouter. Då kan du komma åt filer, interna webbsidor, NAS-enheter och andra resurser som vanligtvis bara är tillgängliga i nätverket hemma eller på kontoret.

![Portar och skärm på GL-PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Förpackningens innehåll {#package-contents}

I förpackningen ingår följande.

- 1 x PAS100 (GL-PAS100)
- 1 x användarhandbok
- 1 x tackkort
- 1 x Ethernet-kabel
- 1 x strömkabel
- 1 x nätadapter
- 1 x kontaktadapter (beroende på leveransland)

## Pekskärm {#touchscreen}

| Skärmbild | Beskrivning |
| :-------------------------------- | :------------------ |
| ![Start](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Startar** |
| ![Inställning av skärmlåskod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Ställ in en skärmlåskod**<br>Skydda din integritet genom att ställa in en skärmlåskod på din PAS100. |
| ![Nätverksanslutning](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Nätverksanslutning**<br>Konfigurera en internetanslutning via Ethernet eller Wi-Fi. |
| ![Startskärm](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Startskärm**<br>Med **Account** skapar du en kopplingskod för att koppla PAS100 till ditt konto och hantera den på distans via GoodPAS-appen.<br>Med **Device** skapar du en åtkomstkod för fjärråtkomst och hanterar anslutna klienter.<br>Med **Settings** hanterar du skärmlåskoden, firmwareuppdateringar och nätverksinställningar. |
| ![Grundinställningar](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Grundinställningar**<br>Med **Passcode** aktiverar eller inaktiverar du skärmlåset eller ändrar koden.<br>Med **Update** uppdaterar du enhetens firmware.<br>Med **Network** konfigurerar du internetanslutningar och reservanslutning. |
| ![Nätverksinställningar](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Nätverksinställningar**<br>Med **Ethernet** konfigurerar du den trådbundna anslutningen.<br>Med **Wi-Fi** ansluter du till ett Wi-Fi-nätverk.<br>När **Failover** är aktiverat växlar enheten automatiskt till Wi-Fi om Ethernet-länken bryts. |

## Anslut till PAS100 {#how-to-connect-to-pas100}

### 1. Slå på enheten {#1-power-on}

Sätt ihop nätadapterns två delar. Anslut den till din PAS100 och sätt den i ett eluttag. PAS100 startar automatiskt.

### 2. Anslut till internet {#2-connect-to-the-internet}

Konfigurera en internetanslutning för PAS100 via Ethernet eller Wi-Fi.

- Ethernet

    Anslut Ethernet-porten på PAS100 med en Ethernet-kabel till en router, nätverksswitch eller ett nätverksuttag med internetåtkomst.

- Wi-Fi

    Tryck på Wi-Fi-ikonen på pekskärmen för att söka efter tillgängliga nätverk. Välj nätverk, ange lösenordet och tryck på **Apply**.

När PAS100 har anslutit till nätverket visar pekskärmen ”IP Obtained”.

### 3. Ställ in en skärmlåskod {#3-set-a-screen-lock-passcode}

Följ anvisningarna på skärmen för att ställa in en skärmlåskod och skydda din PAS100. Under **Settings** -> **Passcode** kan du aktivera, inaktivera eller ändra koden.

### 4. Konfigurera fjärråtkomst {#4-set-up-remote-access}

PAS100 fungerar endast som huvudnod i ett GoodPAS-nätverk och upprättar säkra anslutningar till en eller flera klientnoder. Anslutna klientnoder kan nå enheter och tjänster i det lokala nätverk som PAS100 är ansluten till. De kan också komma ut på internet via det nätverket med dess offentliga IP-adress.

Du kan använda en kompatibel GL.iNet-reserouter eller en enhet som kör GoodPAS-appen som klientnod. Följ någon av anvisningarna nedan för att konfigurera fjärråtkomst.

#### Med GoodPAS-appen {#using-the-goodpas-app}

I det här exemplet används PAS100 och en bärbar dator med GoodPAS-appen för att skapa ett GoodPAS-nätverk.

1. Installera GoodPAS-appen.

    GoodPAS-appen finns för Windows, macOS, Android och iOS. Skanna QR-koden på pekskärmen eller öppna [nedladdningssidan för GoodPAS-appen](https://www.gl-inet.com/pages/app-pas){target="_blank"} för att ladda ner och installera appen på exempelvis en telefon eller dator.

    ![Ladda ner appen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Anslut din bärbara dator till ett nätverk med internetåtkomst via Wi-Fi eller Ethernet.

3. Skapa en åtkomstkod.

    Tryck på ikonen **Device** på pekskärmen på din PAS100 för att skapa en åtkomstkod enligt bilden nedan.

    ![Skapa åtkomstkod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Obs!** Åtkomstkoden gäller i **30** minuter. Om den löper ut behöver du skapa en ny kod för att ansluta.

4. Ange åtkomstkoden.

    Öppna GoodPAS-appen på din bärbara dator och ange åtkomstkoden. Appen ansluter automatiskt till PAS100.

    I mobilappen kan du också skanna QR-koden för att ansluta utan att ange åtkomstkoden manuellt.

    ![Ange åtkomstkod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    När anslutningen har upprättats visas den utgående IP-adressen och anslutningsstatusen på startsidan i GoodPAS-appen.

    ![Appens startsida](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### Med en GL.iNet-reserouter {#using-a-glinet-travel-router}

I det här exemplet används **PAS100** och **Beryl AX (GL-MT3000)** för att konfigurera ett GoodPAS-nätverk.

**Obs!** Reseroutern måste ha stöd för GoodPAS och köra firmware v4.11.1 eller senare.

1. Tryck på ikonen **Device** på pekskärmen på din PAS100 för att skapa en åtkomstkod enligt bilden nedan.

    ![Skapa åtkomstkod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Obs!** Åtkomstkoden gäller i **30** minuter. Om den löper ut behöver du skapa en ny kod för att ansluta.

2. Logga in på webbadministrationspanelen på Beryl AX och öppna sidan **INTERNET**. Anslut routern till internet via Ethernet, en repeater, internetdelning eller mobilnät.

    I exemplet nedan är Beryl AX ansluten till den personliga surfzonen på en iPhone 17 i Shenzhen som använder China Unicoms nät i Guangdongprovinsen.

    ![Reserouterns nätverk](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. Öppna **CLOUD SERVICES** -> **GoodPAS** på webbadministrationspanelen på Beryl AX. Klicka på **Get Started**.

    ![Starta GoodPAS på reseroutern](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    Ange åtkomstkoden från steg 1.

    ![Ange koden på reseroutern](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    Vänta tills verifieringen är klar. Beryl AX ansluter sedan till PAS100. Du kan nu komma åt internet via nätverket som PAS100 är ansluten till.

    ![Anslutningen är klar](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    På reserouterns GoodPAS-sida kan du kontrollera anslutningsstatus, testa länkens hastighet och konfigurera åtkomstläget. Mer information finns i [GoodPAS-guiden](../../interface_guide/goodpas_4.11.md).

## Hantera PAS100 med GoodPAS-appen {#goodpas-app-management}

GL.iNet har utvecklat GoodPAS-appen för fjärråtkomst och hantering av PAS-enheter. Koppla PAS100 till ditt konto i appen om du vill se enhetsinformation och hantera klienter på distans.

### Logga in och koppla en enhet {#sign-in-and-bind-a-device}

1. Öppna sidan **Sign in** i GoodPAS-appen och logga in på ditt GL.iNet-konto. Skapa ett konto först om du inte har något.

    ![Logga in](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Tryck på ikonen **Account** på pekskärmen på din PAS100 för att skapa en kopplingskod enligt bilden nedan.

    ![Skapa kopplingskod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Obs!** Kopplingskoden gäller i **1** minut. Om den löper ut behöver du skapa en ny kod.

3. Öppna sidan **My Devices** i GoodPAS-appen och ange kopplingskoden för att koppla PAS100 till ditt konto. Du kan också se vilket konto som är kopplat på pekskärmen på PAS100.

    ![Ange kopplingskod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    Om du har flera PAS100-enheter trycker du på **+** längst ner till höger och anger kopplingskoden för varje enhet som du vill lägga till.

    ![Koppla fler enheter](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    När PAS100 är kopplad till ditt konto väljer du enheten för att öppna hanteringssidan. Där kan du läsa grundläggande enhetsinformation, kontrollera klienternas anslutningsstatus och lägga till klienter.

### Hantera klienter {#manage-clients}

Klientlistan visar varje klients anslutningsstatus samt anslutningstid eller tidpunkt för den senaste anslutningen. Här kan du lägga till, byta namn på eller ta bort klienter på distans.

**Obs!** En grön punkt visar att klienten är ansluten. En grå punkt visar att den är frånkopplad.

![Klientinformation](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

Klicka på pennikonen i klientlistan för att byta namn på en klient eller på papperskorgen för att ta bort den.

Om du vill ansluta en ny klient till din PAS100 när du är på annan plats klickar du på **Add Client** överst på hanteringssidan och anger ett namn för klienten.

![Namnge klienten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

En åtkomstkod skapas automatiskt. Klicka på **Copy** för att kopiera den, **QR Code** för att visa QR-koden eller **Share** för att dela den.

![Åtkomstkod för klienten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Ange åtkomstkoden på den nya klienten för att ansluta den till PAS100. När klienten är ansluten visas den i listan enligt bilden nedan.

![Ansluten klient](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### Visa enhetsinformation {#view-device-information}

Öppna avsnittet **Basic info** för att visa namn, enhets-ID, MAC-adress och firmwareversion för PAS100.

![Grundläggande enhetsinformation](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

Klicka på pennikonen bredvid enhetens namn om du vill byta namn på den.

![Byt namn på enheten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Koppla bort enheten från kontot {#unbind-the-device}

Klicka på **Unbind** längst ner på sidan för att koppla bort PAS100 från ditt konto. Kontokopplingen tas även bort från din PAS100.

![Koppla bort enheten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## Vanliga frågor {#faq}

1. **Vad är GoodPAS och hur hör det ihop med PAS100?**

    GoodPAS är ett system för privat åtkomst (Private Access System, PAS) som kombinerar maskinvara och programvara. Det använder krypterade tunnlar för att ge åtkomst till enheter och tjänster i nätverket hemma eller på kontoret från ett externt nätverk.

    PAS100 är en fristående enhet som fungerar som GoodPAS-server. Vissa GL.iNet-routrar har även en inbyggd GoodPAS-funktion, beroende på modell och firmwareversion.

2. **Vilka enheter och tjänster kan jag komma åt på distans via PAS100?**

    Du kan komma åt nåbara enheter och tjänster i nätverket hemma eller på kontoret som PAS100 är ansluten till, till exempel NAS-enheter, IP-kameror, skrivare och interna system. Vilka resurser du kan nå beror på nätverkskonfigurationen och dina åtkomstbehörigheter.

3. **Kan PAS100 vara ansluten till Ethernet och Wi-Fi samtidigt? Kan jag välja anslutning manuellt?**

    PAS100 kan vara ansluten till Ethernet och Wi-Fi samtidigt, men använder bara en anslutning i taget för internetåtkomst. Ethernet har företräde och manuellt val stöds inte. När reservanslutning är aktiverad växlar PAS100 automatiskt till Wi-Fi om Ethernet-länken bryts.

4. **Kan min router ansluta till PAS100 som klientnod?**

    Ja. GL.iNet-reseroutrar som stöder GoodPAS och kör firmware v4.11.1 eller senare kan ansluta till PAS100 som klientnoder. Hemroutrar kan inte fungera som klientnoder.
