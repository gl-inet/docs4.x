# Gebruikershandleiding voor PAS100 (GL-PAS100) {#pas100-gl-pas100-user-guide}

## Productoverzicht {#product-overview}

PAS100 (GL-PAS100) is een dongle voor privétoegang waarmee je op afstand toegang krijgt tot je thuis- of kantoornetwerk en via dat netwerk kunt internetten. Je sluit het apparaat aan via ethernet of Wi-Fi en kunt je bestaande router blijven gebruiken. Via het ingebouwde aanraakscherm stel je het apparaat in en genereer je een toegangscode zonder webportaal. Onderweg gebruik je de GoodPAS-app of een compatibele GL.iNet-reisrouter om een versleutelde verbinding met PAS100 tot stand te brengen. Daarmee heb je toegang tot bestanden, interne webpagina’s, NAS-apparaten en andere bronnen die normaal alleen binnen je thuis- of kantoornetwerk beschikbaar zijn.

![Aansluitingen en bediening van PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Inhoud van de verpakking {#package-contents}

De verpakking bevat:

- 1 x PAS100 (GL-PAS100)
- 1 x Gebruikershandleiding
- 1 x Bedankkaart
- 1 x Ethernetkabel
- 1 x Voedingskabel
- 1 x Voedingsadapter
- 1 x Stekkeradapter (afhankelijk van het land van levering)

## Aanraakscherm {#touchscreen}

| Schermweergave | Beschrijving |
| :-------------------------------- | :------------------ |
| ![Opstarten](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Opstarten** |
| ![Schermvergrendelingscode instellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Schermvergrendelingscode instellen**<br>Stel een vergrendelingscode in op PAS100 om je privacy te beschermen. |
| ![Netwerkverbinding instellen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Netwerkverbinding**<br>Stel een internetverbinding in via ethernet of Wi-Fi. |
| ![Startscherm](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Startscherm**<br>Met **Account** genereer je een koppelingscode om PAS100 aan je account te koppelen voor beheer op afstand via de GoodPAS-app.<br>Met **Device** genereer je een toegangscode voor externe toegang en beheer je verbonden clients.<br>Onder **Settings** beheer je de vergrendelingscode van het aanraakscherm, firmware-updates en netwerkinstellingen. |
| ![Basisinstellingen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Basisinstellingen**<br>Onder **Passcode** schakel je de schermvergrendeling in of uit, of wijzig je de vergrendelingscode.<br>Met **Update** werk je de firmware van het apparaat bij.<br>Onder **Network** stel je internetverbindingen en failover in. |
| ![Netwerkinstellingen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Netwerkinstellingen**<br>Met **Ethernet** stel je de bekabelde netwerkverbinding in.<br>Met **Wi-Fi** maak je verbinding met een Wi-Fi-netwerk.<br>Als **Failover** is ingeschakeld, schakelt PAS100 automatisch over op Wi-Fi als de ethernetverbinding wegvalt. |

## Verbinding maken met PAS100 {#how-to-connect-to-pas100}

### 1. Inschakelen {#1-power-on}

Zet de tweedelige voedingsadapter in elkaar. Sluit de adapter aan op PAS100 en steek de stekker in het stopcontact. PAS100 start automatisch op.

### 2. Verbinden met internet {#2-connect-to-the-internet}

Stel op PAS100 een internetverbinding in via ethernet of Wi-Fi.

- Ethernet

    Sluit de ethernetpoort van PAS100 met een ethernetkabel aan op een router, netwerkswitch of ethernetaansluiting in de muur die internettoegang biedt.

- Wi-Fi

    Tik op het Wi-Fi-pictogram op het aanraakscherm om te zoeken naar beschikbare netwerken. Selecteer het netwerk waarmee je verbinding wilt maken, voer het wachtwoord in en tik op **Apply**.

Zodra PAS100 met het netwerk is verbonden, verschijnt ‘IP Obtained’ op het aanraakscherm.

### 3. Schermvergrendelingscode instellen {#3-set-a-screen-lock-passcode}

Volg de aanwijzingen op het scherm om een vergrendelingscode in te stellen voor het aanraakscherm van PAS100. Ga naar **Settings** -> **Passcode** om de schermvergrendeling in of uit te schakelen of de vergrendelingscode te wijzigen.

### 4. Externe toegang instellen {#4-set-up-remote-access}

PAS100 werkt in een GoodPAS-netwerk alleen als hoofdknooppunt (Main Node) en brengt beveiligde verbindingen tot stand met een of meer clientknooppunten (Client Nodes). Verbonden clientknooppunten krijgen toegang tot apparaten en diensten op het lokale netwerk waarmee PAS100 is verbonden. Ze kunnen via dat netwerk en het bijbehorende openbare IP-adres ook internetten.

Als clientknooppunt kun je een compatibele GL.iNet-reisrouter of een apparaat met de GoodPAS-app gebruiken. Volg een van de onderstaande procedures om externe toegang in te stellen.

#### Met de GoodPAS-app {#using-the-goodpas-app}

In dit voorbeeld stellen we een GoodPAS-netwerk in met PAS100 en een laptop waarop de GoodPAS-app is geïnstalleerd.

1. Installeer de GoodPAS-app.

    De GoodPAS-app is beschikbaar voor Windows, macOS, Android en iOS. Scan de QR-code op het aanraakscherm of ga naar de [downloadpagina van de GoodPAS-app](https://www.gl-inet.com/pages/app-pas){target="_blank"} om de app te downloaden en te installeren op bijvoorbeeld een telefoon of computer.

    ![GoodPAS-app downloaden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Verbind je laptop via Wi-Fi of ethernet met een netwerk dat internettoegang biedt.

3. Genereer een toegangscode.

    Tik op het pictogram **Device** op het aanraakscherm van PAS100 om een toegangscode te genereren, zoals hieronder weergegeven.

    ![Toegangscode genereren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Opmerking**: de toegangscode is **30** minuten geldig. Als de code is verlopen, genereer je een nieuwe om verbinding te maken.

4. Voer de toegangscode in.

    Open de GoodPAS-app op je laptop en voer de toegangscode in. De app maakt automatisch verbinding met PAS100.

    Als je de GoodPAS-app op een mobiel apparaat gebruikt, kun je ook de QR-code scannen om verbinding te maken zonder de toegangscode handmatig in te voeren.

    ![Toegangscode invoeren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    Zodra de verbinding tot stand is gebracht, zie je op het startscherm van de GoodPAS-app het IP-adres van het uitgangsknooppunt en de verbindingsstatus.

    ![Startscherm van de GoodPAS-app](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### Met een GL.iNet-reisrouter {#using-a-glinet-travel-router}

In dit voorbeeld stellen we een GoodPAS-netwerk in met **PAS100** en **Beryl AX (GL-MT3000)**.

**Opmerking**: de reisrouter moet GoodPAS ondersteunen en firmware v4.11.1 of later gebruiken.

1. Tik op het pictogram **Device** op het aanraakscherm van PAS100 om een toegangscode te genereren, zoals hieronder weergegeven.

    ![Toegangscode genereren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Opmerking**: de toegangscode is **30** minuten geldig. Als de code is verlopen, genereer je een nieuwe om verbinding te maken.

2. Meld je aan bij het webbeheerpaneel van Beryl AX en ga naar **INTERNET**. Verbind de router met internet via een van de ondersteunde verbindingsmethoden: ethernet, repeater, tethering of een mobiel netwerk.

    In het voorbeeld hieronder is Beryl AX verbonden met de persoonlijke hotspot van een iPhone 17 in Shenzhen die het netwerk van China Unicom in de provincie Guangdong gebruikt.

    ![Internetverbinding van de reisrouter](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. Ga in het webbeheerpaneel van Beryl AX naar **CLOUD SERVICES** -> **GoodPAS**. Klik op **Get Started**.

    ![GoodPAS instellen op de reisrouter](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    Voer de in stap 1 gegenereerde toegangscode in.

    ![Toegangscode invoeren op de reisrouter](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    Wacht tot de verificatie is voltooid. Beryl AX maakt daarna verbinding met PAS100. Je kunt nu internetten via het netwerk waarmee PAS100 is verbonden.

    ![Actieve GoodPAS-verbinding](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    Op de GoodPAS-pagina van de reisrouter kun je de verbindingsstatus bekijken, de verbindingssnelheid meten en de toegangsmodus instellen. Zie de [GoodPAS-handleiding](../../interface_guide/goodpas_4.11.md) voor meer informatie.

## Beheer via de GoodPAS-app {#goodpas-app-management}

De GoodPAS-app is door GL.iNet ontwikkeld voor externe toegang en het beheer van PAS-apparaten. Koppel in de app PAS100 aan je account om de apparaatgegevens te bekijken en clients op afstand te beheren.

### Aanmelden en een apparaat koppelen {#sign-in-and-bind-a-device}

1. Ga in de GoodPAS-app naar **Sign in** en meld je aan met je GL.iNet-account. Maak eerst een account aan als je er nog geen hebt.

    ![Aanmelden](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Tik op het pictogram **Account** op het aanraakscherm van PAS100 om een koppelingscode te genereren, zoals hieronder weergegeven.

    ![Koppelingscode genereren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Opmerking**: de koppelingscode is **1** minuut geldig. Als de code is verlopen, genereer je een nieuwe.

3. Ga in de GoodPAS-app naar **My Devices** en voer de koppelingscode in om PAS100 aan je account te koppelen. Je kunt het gekoppelde account ook bekijken op het aanraakscherm van PAS100.

    ![Koppelingscode invoeren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    Als je meerdere PAS100-apparaten hebt, klik je rechtsonder op **+** en voer je de koppelingscode van elk apparaat in om het aan je account toe te voegen.

    ![Meer apparaten koppelen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    Nadat je PAS100 aan je account hebt gekoppeld, selecteer je het apparaat om de beheerpagina te openen. Hier kun je de basisgegevens bekijken, de verbindingsstatus van clients controleren en nieuwe clients toevoegen.

### Clients beheren {#manage-clients}

De clientlijst toont per client de verbindingsstatus en de verbindingsduur of het tijdstip van de laatste verbinding. Hier kun je op afstand clients toevoegen, hernoemen of verwijderen.

**Opmerking**: een groene stip geeft aan dat een client is verbonden. Een grijze stip geeft aan dat de verbinding is verbroken.

![Clientgegevens](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

Klik in de clientlijst op het potloodpictogram om een client te hernoemen of op het prullenbakpictogram om een client te verwijderen.

Wil je op afstand een nieuw clientapparaat met PAS100 verbinden, klik dan bovenaan de beheerpagina op **Add Client** en voer een naam voor de client in.

![Client toevoegen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

Er wordt automatisch een toegangscode gegenereerd. Klik op **Copy** om de code te kopiëren, op **QR Code** om de QR-code te tonen of op **Share** om de code te delen.

![Toegangscode voor de nieuwe client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Voer de toegangscode in op het nieuwe clientapparaat om het met PAS100 te verbinden. Zodra het is verbonden, verschijnt het apparaat in de clientlijst, zoals hieronder weergegeven.

![Nieuwe client in de clientlijst](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### Apparaatgegevens bekijken {#view-device-information}

Klap **Basic info** uit om de naam, apparaat-ID, het MAC-adres en de firmwareversie van PAS100 te bekijken.

![Basisgegevens van het apparaat](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

Klik op het potloodpictogram naast de apparaatnaam om een eigen naam in te stellen.

![Apparaatnaam wijzigen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Het apparaat ontkoppelen {#unbind-the-device}

Klik onderaan de pagina op **Unbind** om PAS100 te ontkoppelen van je account. De accountkoppeling wordt ook van PAS100 verwijderd.

![Apparaat ontkoppelen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## Veelgestelde vragen {#faq}

1. **Wat is GoodPAS en hoe werkt het samen met PAS100?**

    GoodPAS is een systeem voor privétoegang (Private Access System, PAS) dat hardware en software combineert. Hiermee krijgen gebruikers via versleutelde tunnels vanuit een extern netwerk toegang tot apparaten en diensten op hun thuis- of kantoornetwerk.

    PAS100 is een zelfstandig apparaat waarmee je een GoodPAS-server kunt instellen. Sommige GL.iNet-routers hebben ook een ingebouwde GoodPAS-functie, afhankelijk van het model en de firmwareversie.

2. **Tot welke apparaten en diensten kan ik op afstand toegang krijgen via PAS100?**

    Je krijgt op afstand toegang tot bereikbare apparaten en diensten binnen het thuis- of kantoornetwerk waarmee PAS100 is verbonden, zoals NAS-apparaten, IP-camera’s, printers en interne systemen. Welke bronnen toegankelijk zijn, hangt af van je netwerkinstellingen en toegangsrechten.

3. **Kan PAS100 tegelijk met ethernet en Wi-Fi zijn verbonden? Kan ik handmatig kiezen welke verbinding wordt gebruikt?**

    PAS100 kan tegelijk met ethernet en Wi-Fi zijn verbonden en gebruikt één verbinding tegelijk voor internettoegang. Ethernet heeft voorrang. Handmatig overschakelen wordt niet ondersteund. Als failover is ingeschakeld, schakelt PAS100 automatisch over op Wi-Fi als de ethernetverbinding wegvalt.

4. **Kan mijn router als clientknooppunt verbinding maken met PAS100?**

    Ja. GL.iNet-reisrouters die GoodPAS ondersteunen en firmware v4.11.1 of later gebruiken, kunnen als clientknooppunt verbinding maken met PAS100. Thuisrouters kunnen niet als clientknooppunt worden gebruikt.
