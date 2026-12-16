# Användarhandbok för Velica 7 Mesh Node (GL-VB3600BE) {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Produktöversikt {#product-overview}

Velica 7 Mesh Node (GL-VB3600BE) är en tilläggsenhet med Wi-Fi 7 på två frekvensband för Velica 7 Mesh Hub (GL-VB7200BE) eller en annan kompatibel GL.iNet-router med stöd för mesh-funktionen. Noden säljs separat och gör att du kan utöka Wi-Fi-täckningen i ett befintligt nätverk till fler rum eller ett annat våningsplan. Varje nod har en sammanlagd Wi-Fi-hastighet på upp till 3.6 Gbps och två Ethernet-portar på 2.5GbE för kabelansluten backhaul eller anslutning av klienter. Noden har stöd för både kabelansluten och trådlös backhaul. När den ansluts till mesh-nätverket hämtar den Wi-Fi-nätverkets namn och lösenord från huvudroutern.

![Anslutningar på GL-VB3600BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Konfigurera Velica 7 Node {#how-to-set-up-velica-7-node}

> **Använder du paketet Velica 7 Mesh System?** Hubben och de två medföljande noderna är parkopplade från fabrik. Följ anvisningarna i [Konfigurera mesh-systemet](../gl-vb7200be/index.md#set-up-the-mesh-system) vid den första installationen.

Följ stegen nedan för att lägga till en separat inköpt nod i huvudrouterns nätverk. Som huvudrouter kan du använda Velica 7 Mesh Hub eller en annan kompatibel GL.iNet-router med stöd för mesh-funktionen.

### Innan du börjar {#before-you-begin}

1. Kontrollera att huvudroutern är påslagen och ansluten till internet och att den första konfigurationen är klar.
2. Placera noden nära huvudroutern inför parkopplingen.
3. Slå på noden med den medföljande USB-C-nätadaptern på **5V/3A**.
4. Vänta tills nodens statuslampa **blinkar långsamt med blått ljus**. Då är noden redo för parkoppling.

### Starta parkopplingen {#start-pairing}

Välj en av följande metoder för att parkoppla noden med huvudroutern.

??? note "Metod 1 – Använd Mesh-knapparna"

    Den här metoden fungerar bara om huvudroutern är en Velica 7 Mesh Hub (GL-VB7200BE).

    1. Tryck en gång på knappen **Mesh** på hubben GL-VB7200BE för att starta parkopplingen. Hubben är kvar i parkopplingsläge i 2 minuter.
    2. Tryck en gång på knappen **Mesh** på noden GL-VB3600BE inom 2 minuter för att starta parkopplingen.
    3. Låt båda enheterna vara påslagna och stå nära varandra. Vänta tills noden har anslutit till mesh-nätverket och synkroniserat Wi-Fi-inställningarna med hubben.
    4. Kontrollera att noden är online på hubbens pekskärm eller på sidan **MESH** i webbadministrationspanelen.

??? note "Metod 2 – Sök från huvudroutern"

    1. Anslut en enhet (t.ex. en stationär dator, en bärbar dator eller en smarttelefon) till huvudrouterns nätverk.
    2. Öppna en webbläsare på den anslutna enheten och ange huvudrouterns administrationsadress. Standardadressen är [http://192.168.8.1](http://192.168.8.1). Om du har ändrat adressen använder du den nya. Logga in med administratörslösenordet.
    3. Gå till sidan **MESH** när du har loggat in. Välj läget **Main Router** och klicka på **Start Scanning**.

        ![Starta Wi-Fi-sökning](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Välj noden GL-VB3600BE och klicka på **Add**.

        ![Välj nod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Vänta tills noden har anslutit och synkroniserat konfigurationen. När noden har lagts till i huvudrouterns nätverk visas den som online i mesh-topologin, som på bilden nedan.

        ![Mesh-topologi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Valfritt) Om du vill lägga till fler GL-VB3600BE-noder klickar du på **Add** och väljer **Wi-Fi Scan** för att starta sökningen.

        ![Lägg till nod](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Metod 3 – Kabelansluten backhaul"

    Gå till **MESH** i huvudrouterns webbadministrationspanel och välj **Main Router** om det läget inte redan är aktivt. Anslut en av huvudrouterns LAN-portar till valfri Ethernet-port på noden med en kabel av kategori Cat6/Cat6A eller högre. Vänta tills konfigurationen har synkroniserats och kontrollera mesh-topologin i huvudrouterns webbadministrationspanel.

    Du kan ansluta en klient med kabel till den andra porten.

> **Hittas inte noden?** Kontrollera att den står nära huvudroutern och att lampan blinkar långsamt med blått ljus. Sök sedan igen.

> Om lampan lyser med fast blått sken eller blinkar snabbt med blått ljus väntar du tills starten, parkopplingen eller firmwareuppdateringen är klar.

> Om noden har varit parkopplad med en annan router håller du knappen **Reset** på undersidan av noden intryckt i **10 sekunder** medan noden är påslagen. Då raderas alla data, inklusive parkopplingsinformationen. Vänta tills lampan blinkar långsamt med blått ljus och försök sedan lägga till noden igen.

### Placera noden {#place-the-node}

När parkopplingen är klar flyttar du noden till den plats där du behöver bättre täckning. Vid trådlös backhaul ska noden vara inom det befintliga mesh-nätverkets Wi-Fi-räckvidd. Flytta den närmare huvudroutern om anslutningen är svag. Vid kabelansluten backhaul ansluter du Ethernet-kabeln igen till ett LAN-uttag som är kopplat till huvudroutern. Anslut noden till strömmen igen och kontrollera att den åter är online.

När noden har anslutit använder den samma Wi-Fi-namn och lösenord som huvudroutern. Anslut dina enheter till det befintliga nätverket för att använda mesh-nätverket i hela hemmet.

## Hantera noden {#manage-your-node}

Logga in på huvudrouterns webbadministrationspanel från en enhet som är ansluten till mesh-nätverket. Öppna sidan **MESH** för att se om noden är online, vilken typ av backhaul den använder och hur bra anslutningen är.

![Hantera noder](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Klicka på en mesh-nod i topologin för att visa information om noden och utföra de hanteringsåtgärder som är tillgängliga.

![Nodinformation](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
