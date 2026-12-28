# Tailscale {#tailscale}

Tailscale is een VPN-dienst waarmee je overal ter wereld veilig en eenvoudig toegang hebt tot je apparaten en toepassingen. Ga voor meer informatie naar de [officiële Tailscale-website](https://tailscale.com/){target="_blank"}.

De Tailscale-functie op GL.iNet-routers is beschikbaar sinds firmware v4.2 en laat de router deelnemen aan een virtueel Tailscale-netwerk. Daarna kun je op afstand de router en zijn WAN- en LAN-bronnen openen.

**Opmerking**:

1. Omdat Tailscale op WireGuard is gebaseerd, wordt gelijktijdig gebruik met OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp of GoodPAS wegens mogelijke routeringsconflicten afgeraden.

2. Deze functie is momenteel in bèta en kan fouten bevatten.

3. Sommige modellen ondersteunen Tailscale wegens onvoldoende geheugen niet, ook niet met firmware v4.2 of hoger.

## Ondersteunde modellen {#supported-models}

??? "Ondersteunde modellen"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Niet-ondersteunde modellen"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Tailscale-netwerk instellen {#set-up-tailscale-network}

GL-MT3000 wordt hieronder als voorbeeld gebruikt.

1. Koppel je apparaten.

    Maak eerst een Tailscale-account en koppel voor een test één of twee apparaten, zoals een smartphone of laptop.

    Na het koppelen zie je de apparaten en hun status in Tailscale Admin.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Schakel Tailscale op de GL.iNet-router in.

    Meld je aan bij het webbeheerpaneel en ga naar **APPLICATIONS** -> **Tailscale**.

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Schakel Tailscale in en klik op **Apply**.

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. Na korte tijd toont de interface een **Device Bind Link**. Klik op de link.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    In het pop-upvenster verschijnt een Tailscale-link. Klik erop en meld je aan op de Tailscale-website.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    Na het aanmelden wordt gevraagd het apparaat te bevestigen. Klik op **Connect**.

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    Na een geslaagde verbinding wordt Tailscale Admin geopend. Het IP-adres van GL-MT3000 is `100.91.130.16`; gebruik dit om de router te openen.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Test de verbinding.

    Op apparaten in hetzelfde Tailscale-netwerk kun je de verbinding op drie manieren testen.

    * Gebruik de ping-opdracht

        ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * Meld je via SSH bij de router aan

        ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Open het webbeheerpaneel

        ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Advertise WAN Subnets {#advertise-wan-subnets}

**Opmerking**: in firmware v4.8 en eerder heet deze functie **Allow Remote Access WAN**.

Wanneer deze optie is ingeschakeld, zijn bronnen aan de WAN-zijde van het apparaat via het virtuele Tailscale-netwerk toegankelijk. Routes werken pas na goedkeuring in Tailscale Admin.

In de onderstaande topologie kun je na inschakeling vanaf Holly's laptop `gl-inet-07` de `GL-BE9300` via zijn IP-adres (`192.168.8.1`) openen. De `GL-BE9300` is het upstreamapparaat van de `GL-MT3000`, en deze laatste is verbonden met hetzelfde Tailscale-netwerk als `gl-inet-07`.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Volg deze stappen om Advertise WAN Subnets in te stellen.

1. Meld je aan bij het webbeheerpaneel van je router en ga naar **APPLICATIONS** -> **Tailscale**.

    Schakel **Advertise WAN Subnets** in en klik op **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Open Tailscale Admin. Er verschijnt een melding dat GL-MT3000 subnets heeft.

    Klik rechts van GL-MT3000 op het pictogram met drie stippen en selecteer **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    Selecteer in het pop-upvenster het WAN-subnet van de router (`192.168.8.0/24` in dit voorbeeld) en klik op **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    Het label **Subnets** onder **GL-MT3000** wordt vervolgens blauw.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Je kunt GL-BE9300 vanaf andere apparaten via zijn IP-adres (`192.168.8.1`) openen, evenals alle apparaten in het subnet `192.168.8.0/24`.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Advertise LAN Subnets {#advertise-lan-subnets}

**Opmerking**: in firmware v4.8 en eerder heet deze functie **Allow Remote Access LAN**.

Wanneer deze optie is ingeschakeld, zijn bronnen aan de LAN-zijde van het apparaat via het virtuele Tailscale-netwerk toegankelijk. Routes werken pas na goedkeuring in Tailscale Admin.

In de onderstaande topologie kun je na inschakeling vanaf Holly's laptop `gl-inet-07` de `GL-MT3000` via zijn IP-adres (`192.168.8.165`) openen. Dit is mogelijk omdat `GL-BE9300` en `gl-inet-07` met hetzelfde Tailscale-netwerk zijn verbonden.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Volg deze stappen om Advertise LAN Subnets in te stellen.

1. Meld je aan bij het webbeheerpaneel van je router en ga naar **APPLICATIONS** -> **Tailscale**.

    Schakel **Advertise LAN Subnets** in en klik op **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Open Tailscale Admin. Er verschijnt een melding dat GL-BE9300 subnets heeft.

    Klik rechts van GL-BE9300 op het pictogram met drie stippen en selecteer **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    Selecteer in het pop-upvenster het LAN-subnet van de router (`192.168.8.0/24` in dit voorbeeld) en klik op **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    Het label **Subnets** onder **GL-BE9300** wordt vervolgens blauw.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. Nadat de subnetroute is goedgekeurd, kun je vanaf een ander apparaat in hetzelfde Tailscale-netwerk apparaten in het subnet `192.168.8.0/24` openen, mits het doelapparaat de gevraagde dienst toestaat.

    Je kunt bijvoorbeeld via SSH verbinding maken met GL-MT3000 op `192.168.8.165`, zoals hieronder getoond.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Aangepaste exit nodes {#custom-exit-nodes}

Tailscale werkt standaard als overlaynetwerk: het routeert alleen verkeer tussen Tailscale-apparaten en verwerkt geen openbaar internetverkeer.

Je kunt Tailscale ook je openbare internetverkeer laten routeren. Als je bijvoorbeeld van huis bent of in het buitenland reist en online diensten zoals bankieren wilt gebruiken die alleen in je thuisland beschikbaar zijn, kun je je laptop thuis (`gl-inet-07`) met een openbaar IP-adres als exit node instellen. Laat andere apparaten in dezelfde Tailnet, zoals de `GL-BE9300` en `GL-MT3000` in de onderstaande afbeelding, hun verkeer via deze laptop sturen. Zo wordt al je openbare internetverkeer via de exit node doorgestuurd.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

Wanneer al het verkeer via een Exit Node loopt, worden de standaardroutes 0.0.0.0/0 en ::/0 gebruikt, vergelijkbaar met een gewone VPN.

Een exit node routeert uitgaand internetverkeer van Tailnet-apparaten en werkt als VPN-server. Niet-Tailscale-internetverkeer lijkt vanaf de locatie van de exit node te komen, voor geografisch beperkte inhoud en meer privacy.

**Opmerking**: als de DNS-server van de router een privé-IP-adres gebruikt dat alleen binnen het lokale netwerk bereikbaar is, kun je de internetverbinding verliezen wanneer je een exit node gebruikt. Meld je aan bij de router en stel onder **NETWORK** -> **DNS** handmatig een openbare DNS-server in, zoals 8.8.8.8.

---

In het volgende voorbeeld bevinden een GL.iNet-router **GL-MT3000** en een laptop thuis **gl-inet-07** zich in dezelfde Tailnet.

Volg de stappen om gl-inet-07 als exit node in te stellen. Raadpleeg [IP-masquerading](#ip-masquerading) voor een alternatieve methode om een aangepaste exit node in te stellen.

1. Schakel de LAN-subnetroutes van de router in en keur ze goed.

    Ga in het webbeheerpaneel van GL-MT3000 naar **APPLICATIONS** -> **Tailscale**, schakel **Advertise LAN Subnets** in en klik op **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Open Tailscale Admin, klik naast GL-MT3000 op het pictogram met drie stippen en selecteer **Edit route settings**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    Keur in het pop-upvenster de LAN-subnetroutes van de router goed en klik op **Save**.

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. Selecteer op het apparaat dat als exit node moet werken, hier gl-inet-07, **Run exit node**. Windows wordt als voorbeeld gebruikt.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    Klik vervolgens op **Yes**.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. Klik in Tailscale Admin rechts van gl-inet-07 op het pictogram met drie stippen en selecteer **Edit exit node**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    Selecteer in het pop-upvenster **Allow exit node routing for gl-inet-07** en klik op **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Meld je aan bij het webbeheerpaneel van GL-MT3000, ga naar **APPLICATIONS** -> **Tailscale** en schakel **Custom Exit Node** in.

    Klik op de vernieuwknop, selecteer het IP-adres van gl-inet-07 in het vervolgkeuzemenu en klik op **Apply**.

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    Verbonden apparaten routeren hun verkeer vervolgens via de exit node om internet te gebruiken. Al je internetverkeer lijkt vanaf de locatie van de exit node te komen.

5. **Probleemoplossing**: als apparaten die met de GL.iNet-router zijn verbonden na het inschakelen van Custom Exit Node geen internettoegang hebben, controleer dan in Tailscale Admin of de LAN-subnetroutes van de router zijn ingeschakeld.

    In het webbeheerpaneel kan de onderstaande melding verschijnen.

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    Schakel de subnetroutes van de router in Tailscale Admin in zoals beschreven in **stap 1**.

## Als exit node werken {#run-exit-node}

**Opmerking**: deze functie is geïntroduceerd in firmware v4.9.

Als de router als exit node werkt, kunnen andere Tailnet-apparaten al hun uitgaande internetverkeer via het openbare IP-adres van deze router sturen.

In de onderstaande topologie staat een laptop in Boston en de GL-MT3000-router in Hongkong. Beide zijn toegevoegd aan dezelfde Tailscale-tailnet. Met GL-MT3000 als exit node loopt al het uitgaande internetverkeer van de laptop via deze router in Hongkong. Het externe openbare IP-adres van de laptop wordt daardoor weergegeven als een IP-adres uit Hongkong in plaats van Boston.

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Tip**: schakel key expiry voor de exit node uit om onderbrekingen bij het verlopen van de verificatiesleutel te voorkomen.*

Volg deze stappen om GL-MT3000 als Exit Node in te stellen.

1. Voeg GL-MT3000 en de reislaptop aan dezelfde Tailscale Tailnet toe.

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. Schakel in het webbeheerpaneel van GL-MT3000 **Run Exit Node** in en klik op **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. Open Tailscale Admin. Onder GL-MT3000 staat de tag "Exit Node".

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Klik rechts van GL-MT3000 op het pictogram met drie stippen en selecteer **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. Selecteer in het pop-upvenster **Allow exit node routing for gl-mt3000** en klik op **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    Zodra de wijzigingen zijn toegepast, wordt het label Exit Node onder GL-MT3000 blauw.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Schakel het verlopen van sleutels uit.

    Gebruikers moeten zich periodiek opnieuw verifiëren. Schakel key expiry voor de exit node uit om onderbrekingen te voorkomen. Klik [hier](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"} voor meer informatie.

    Klik rechts van GL-MT3000 op het pictogram met drie stippen en selecteer **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    Daarna verschijnt onder GL-MT3000 de tag "Expiry disabled".

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Selecteer GL-MT3000 als exit node voor de reislaptop.

    Start Tailscale op de reislaptop. Het Tailscale-pictogram verschijnt rechtsonder in het systeemvak.

    Klik met rechts op het pictogram, klik op **Exit nodes** en selecteer **gl-mt3000**.

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    Al het uitgaande verkeer van de reislaptop loopt nu via GL-MT3000.

8. Test de verbinding.

    1. Open op de reislaptop [ipcheck.ing](https://ipcheck.ing/){target="_blank"} of een andere IP-zoeksite. Het openbare IP-adres van de Tailscale-exit node bevestigt dat de laptop via GL-MT3000 in Hongkong internet gebruikt.

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Druk op `Win+R`, voer `cmd` in en voer `tracert google.com` uit. De uitvoer toont alle routeringshops. Bij een juiste configuratie zou de eerste hop `100.79.239.16` (het Tailscale-IP-adres van de MT3000) moeten tonen, zoals hieronder weergegeven. Dit geeft aan dat je uitgaande internetverkeer via deze router wordt geleid.

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Verbreek de exit node voor een vergelijkingstest.

        Klik met rechts op het Tailscale-pictogram, klik op **Exit nodes** en selecteer **None**.

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Open [ipcheck.ing](https://ipcheck.ing/){target="_blank"} opnieuw. Het eigen openbare IP-adres van de laptop toont dat de lokale verbinding wordt gebruikt.

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}


Raadpleeg [Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"} voor meer informatie.

## IP Masquerading {#ip-masquerading}

**Opmerking**: deze functie is geïntroduceerd in firmware v4.9.

IP Masquerading herschrijft bron-IP-adressen van LAN-clients naar het Tailscale-interfaceadres van de router. Andere Tailscale-nodes zien doorgestuurd verkeer daardoor als afkomstig van de router en niet van de oorspronkelijke client.

IP Masquerading wordt aanbevolen wanneer:

- Je een aangepaste exit node instelt zonder subnetroutes in Tailscale Admin te configureren.

- LAN-apparaten Tailscale niet kunnen installeren maar via de router toegang nodig hebben.

In het onderstaande voorbeeld bevinden de GL.iNet-routers GL‑BE9300 en GL-MT3000 zich in dezelfde Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Volg de onderstaande stappen om een **aangepaste exit node** op GL‑BE9300 te configureren.

1. Meld je aan bij het webbeheerpaneel van GL-BE9300, ga naar **APPLICATIONS** -> **Tailscale**, schakel **IP Masquerading** in en klik op **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    Wanneer IP-masquerading is ingeschakeld, hoeven geen subnetroutes in Tailscale Admin te worden ingesteld. LAN-clients die met de router zijn verbonden, hebben rechtstreeks via het virtuele Tailscale-IP-adres van de router toegang tot het Tailscale-netwerk.

    In dit voorbeeld hebben GL-BE9300 (100.90.133.4) en GL-MT3000 (100.79.239.16) virtuele Tailscale-IP-adressen. Een pc die met GL‑BE9300 is verbonden, kan het webbeheerpaneel van GL‑MT3000 rechtstreeks openen met het IP-adres van de Tailscale-interface van GL‑BE9300 als bronadres.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Selecteer het apparaat dat als exit node moet werken, hier GL-MT3000, en schakel **Run exit node** in.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    Klik vervolgens op **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. Stel GL-MT3000 in Tailscale Admin als exit node in.

    Klik rechts van GL-MT3000 op het pictogram met drie stippen en selecteer **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    Selecteer in het pop-upvenster **Allow exit node routing for gl-mt3000** en klik op **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    Zodra de wijzigingen zijn toegepast, wordt het label Exit Node onder GL-MT3000 blauw.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. Om onderbrekingen bij het verlopen van de verificatiesleutel van de exit node te voorkomen, kun je **Disable Key Expiry** inschakelen.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    Nadat de wijziging is toegepast, verschijnt onder GL-MT3000 het label "Expiry disabled".

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Ga terug naar het webbeheerpaneel van GL-BE9300, ga naar **APPLICATIONS** -> **Tailscale** en schakel **Custom Exit Nodes** in. Klik op de vernieuwknop, selecteer het IP-adres van GL-MT3000 in het vervolgkeuzemenu en klik op **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

Na configuratie routeren apparaten die met GL-BE9300 zijn verbonden hun internetverkeer via exit node GL-MT3000. Al je internetverkeer lijkt vanaf de locatie van deze exit node te komen.

---

Heb je nog vragen? Bezoek ons [Community Forum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
