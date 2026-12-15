# Gebruikershandleiding Velica 7 Mesh Node (GL-VB3600BE) {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Productoverzicht {#product-overview}

De Velica 7 Mesh Node (GL-VB3600BE) is een dualband Wi-Fi 7-uitbreiding voor de Velica 7 Mesh Hub (GL-VB7200BE) of een andere compatibele GL.iNet-router die de mesh-functie ondersteunt. Met deze los verkrijgbare node breid je de Wi-Fi-dekking van een bestaand netwerk uit naar andere kamers of een andere verdieping. Elke node biedt een gecombineerde Wi-Fi-snelheid tot 3.6 Gbps en heeft twee 2.5GbE-Ethernet-poorten voor bekabelde backhaul of het aansluiten van clients. De node ondersteunt bekabelde en draadloze backhaul en neemt na verbinding met het mesh-netwerk de Wi-Fi-naam en het wachtwoord van de hoofdrouter over.

![Aansluitingen van de GL-VB3600BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Velica 7 Node instellen {#how-to-set-up-velica-7-node}

> **Gebruik je de Velica 7 Mesh System-set?** De hub en de twee meegeleverde nodes zijn in de fabriek al gekoppeld. Volg bij het eerste gebruik de stappen in [Het mesh-systeem instellen](../gl-vb7200be/index.md#set-up-the-mesh-system).

Volg de onderstaande stappen om een los aangeschafte node toe te voegen aan het netwerk van je hoofdrouter. Als hoofdrouter kun je de Velica 7 Mesh Hub gebruiken of een andere compatibele GL.iNet-router die de mesh-functie ondersteunt.

### Voordat je begint {#before-you-begin}

1. Controleer of de hoofdrouter is ingeschakeld, de eerste installatie is voltooid en de router met internet is verbonden.
2. Plaats de node voor het koppelen in de buurt van de hoofdrouter.
3. Schakel de node in met de meegeleverde USB-C-voedingsadapter van **5V/3A**.
4. Wacht tot de statusled van de node **langzaam blauw knippert**. De node is dan klaar om te koppelen.

### Koppeling starten {#start-pairing}

Kies een van de volgende methoden om de node aan de hoofdrouter te koppelen.

??? note "Methode 1 – De Mesh-knoppen gebruiken"

    Deze methode werkt alleen als je de Velica 7 Mesh Hub (GL-VB7200BE) als hoofdrouter gebruikt.

    1. Druk eenmaal op de knop **Mesh** op de GL-VB7200BE-hub om de koppeling te starten. De hub blijft 2 minuten in de koppelingsmodus.
    2. Druk binnen 2 minuten eenmaal op de knop **Mesh** op de GL-VB3600BE-node om de koppeling te starten.
    3. Laat beide apparaten ingeschakeld en dicht bij elkaar staan. Wacht tot de node verbinding heeft gemaakt met het mesh-netwerk en de Wi-Fi-instellingen van de hub heeft overgenomen.
    4. Controleer op het touchscreen van de hub of op de pagina **MESH** in het webbeheerpaneel of de node online is.

??? note "Methode 2 – Zoeken vanaf de hoofdrouter"

    1. Verbind een apparaat (bijvoorbeeld een computer, laptop of smartphone) met het netwerk van de hoofdrouter.
    2. Open op het verbonden apparaat een webbrowser en voer het beheeradres van de hoofdrouter in. Dit is standaard [http://192.168.8.1](http://192.168.8.1). Als je het adres hebt gewijzigd, gebruik je het nieuwe adres. Meld je aan met het beheerderswachtwoord.
    3. Ga na het aanmelden naar de pagina **MESH**. Selecteer de modus **Main Router** en klik op **Start Scanning**.

        ![Zoeken via Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Selecteer je GL-VB3600BE-node en klik op **Add**.

        ![Node selecteren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Wacht tot de node verbinding maakt en de configuratie synchroniseert. Zodra de node is toegevoegd aan het netwerk van de hoofdrouter, verschijnt deze als online in de mesh-topologie, zoals hieronder weergegeven.

        ![Mesh-topologie](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Optioneel) Wil je meer GL-VB3600BE-nodes toevoegen, klik dan op **Add** en selecteer **Wi-Fi Scan** om het zoeken te starten.

        ![Node toevoegen](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Methode 3 – Bekabelde backhaul"

    Ga in het webbeheerpaneel van de hoofdrouter naar **MESH** en selecteer **Main Router** als deze modus nog niet actief is. Verbind een LAN-poort van de hoofdrouter met een van de twee Ethernet-poorten van de node. Gebruik hiervoor een kabel van categorie Cat6/Cat6A of hoger. Wacht tot de configuratie is gesynchroniseerd en controleer de mesh-topologie in het webbeheerpaneel van de hoofdrouter.

    Op de vrije poort kun je een bekabelde client aansluiten.

> **Node niet gevonden?** Controleer of de node zich in de buurt van de hoofdrouter bevindt en de led langzaam blauw knippert. Zoek vervolgens opnieuw.

> Brandt de led continu blauw of knippert deze snel blauw, wacht dan tot het opstarten, het koppelen of de firmware-update is voltooid.

> Was de node aan een andere router gekoppeld, houd dan de knop **Reset** aan de onderkant van de ingeschakelde node **10 seconden** ingedrukt. Hiermee wis je alle gegevens, inclusief de koppelingsgegevens. Wacht tot de led langzaam blauw knippert en probeer de node opnieuw toe te voegen.

### De node plaatsen {#place-the-node}

Verplaats de node na het koppelen naar de plek waar je meer dekking nodig hebt. Houd de node bij draadloze backhaul binnen het Wi-Fi-bereik van het bestaande mesh-netwerk en plaats de node dichter bij de hoofdrouter als de verbinding zwak is. Sluit bij bekabelde backhaul de Ethernet-kabel weer aan op een LAN-aansluiting die met de hoofdrouter is verbonden. Sluit de node weer aan op de voeding en controleer of de node weer online komt.

Na het verbinden gebruikt de node dezelfde Wi-Fi-naam en hetzelfde wachtwoord als de hoofdrouter. Verbind je apparaten met het bestaande netwerk om het mesh-netwerk in het hele huis te gebruiken.

## De node beheren {#manage-your-node}

Meld je op een apparaat dat met het mesh-netwerk is verbonden aan bij het webbeheerpaneel van de hoofdrouter. Open de pagina **MESH** om de onlinestatus, het type backhaul en de verbindingskwaliteit van de node te bekijken.

![Nodes beheren](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Klik in de topologie op een mesh-node om de details van de node te bekijken en de beschikbare beheeracties uit te voeren.

![Gegevens van de node](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
