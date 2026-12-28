# Tailscale {#tailscale}

Tailscale är en VPN-tjänst som ger säker och enkel åtkomst till dina enheter och program var som helst. Mer information finns på [Tailscales webbplats](https://tailscale.com/){target="_blank"}.

Tailscale finns på GL.iNet-routrar från firmware v4.2 och låter routern ansluta till ett virtuellt nätverk för fjärråtkomst till WAN- och LAN-resurser.

**Obs!**

1. Eftersom Tailscale bygger på WireGuard bör det inte användas samtidigt med OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp eller GoodPAS eftersom routningskonflikter kan uppstå.

2. Funktionen är i beta och kan innehålla fel.

3. Vissa modeller stöder inte Tailscale på grund av otillräckligt minne, även om de kör firmware v4.2 eller senare.

## Modeller som stöds {#supported-models}

??? "Modeller som stöds"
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

??? "Modeller som inte stöds"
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

## Konfigurera Tailscale-nätverket {#set-up-tailscale-network}

GL-MT3000 används som exempel.

1. Koppla dina enheter.

    Registrera ett Tailscale-konto och koppla en eller två testenheter, till exempel telefon eller dator.

    Efter kopplingen visas enheterna och deras status i Tailscale Admin console.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Aktivera Tailscale på GL.iNet-routern.

    Logga in och öppna **APPLICATIONS** -> **Tailscale**.

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Aktivera Tailscale och klicka på **Apply**.

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. Efter en stund visas **Device Bind Link**. Klicka på länken.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    Klicka på Tailscale-länken i popup-fönstret och logga in på webbplatsen.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    Bekräfta enheten efter inloggning och klicka på **Connect**.

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    När anslutningen lyckas öppnas Tailscale Admin console. GL-MT3000 har IP-adressen `100.91.130.16`, som kan användas för åtkomst.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Testa anslutningen.

    Testa anslutningen från enheter i samma Tailscale-nätverk på följande tre sätt.

    * Använd kommandot ping

        ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * Logga in på routern via SSH

        ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Öppna webbadministrationspanelen

        ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Advertise WAN Subnets {#advertise-wan-subnets}

**Obs!** I firmware v4.8 och tidigare heter funktionen **Allow Remote Access WAN**.

När alternativet är aktiverat kan resurser på enhetens WAN-sida nås via det virtuella Tailscale-nätverket. Rutter gäller först efter godkännande i Tailscale Admin Console.

I topologin nedan kan du efter aktivering nå `GL-BE9300` via dess IP-adress (`192.168.8.1`) från Hollys bärbara dator `gl-inet-07`. `GL-BE9300` är uppströmsenheten för `GL-MT3000`, och den senare är ansluten till samma Tailscale-nätverk som `gl-inet-07`.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Följ stegen nedan för att konfigurera Advertise WAN Subnets.

1. Logga in på routerns webbadministrationspanel och öppna **APPLICATIONS** -> **Tailscale**.

    Aktivera **Advertise WAN Subnets** och klicka på **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Öppna Tailscale Admin Console. En varning visar att GL-MT3000 har subnät.

    Klicka på ikonen med tre punkter till höger om GL-MT3000 och välj **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    Välj routerns WAN-subnät (`192.168.8.0/24` i det här exemplet) i popup-fönstret och klicka på **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    Etiketten **Subnets** under **GL-MT3000** blir då blå.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Andra enheter kan nu nå GL-BE9300 via dess IP-adress (`192.168.8.1`) och alla enheter i subnätet `192.168.8.0/24`.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Advertise LAN Subnets {#advertise-lan-subnets}

**Obs!** I firmware v4.8 och tidigare heter funktionen **Allow Remote Access LAN**.

När alternativet är aktiverat kan resurser på enhetens LAN-sida nås via det virtuella Tailscale-nätverket. Rutter gäller först efter godkännande i Tailscale Admin Console.

I topologin nedan kan du efter aktivering nå `GL-MT3000` via dess IP-adress (`192.168.8.165`) från Hollys bärbara dator `gl-inet-07`. Detta är möjligt eftersom `GL-BE9300` och `gl-inet-07` är anslutna till samma Tailscale-nätverk.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Följ stegen nedan för att konfigurera Advertise LAN Subnets.

1. Logga in på routerns webbadministrationspanel och öppna **APPLICATIONS** -> **Tailscale**.

    Aktivera **Advertise LAN Subnets** och klicka på **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Öppna Tailscale Admin Console. En varning visar att GL-BE9300 har subnät.

    Klicka på ikonen med tre punkter till höger om GL-BE9300 och välj **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    Välj routerns LAN-subnät (`192.168.8.0/24` i det här exemplet) i popup-fönstret och klicka på **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    Etiketten **Subnets** under **GL-BE9300** blir då blå.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. När subnätsrutten har godkänts kan du nå enheter i subnätet `192.168.8.0/24` från en annan enhet i samma Tailscale-nätverk, förutsatt att målenheten tillåter den begärda tjänsten.

    Du kan till exempel ansluta till GL-MT3000 via SSH på `192.168.8.165`, som visas nedan.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Anpassade utgångsnoder {#custom-exit-nodes}

Som standard är Tailscale ett overlay-nätverk som endast dirigerar trafik mellan enheter som kör Tailscale och inte hanterar offentlig internettrafik, till exempel när du besöker webbplatser som Google.

Ibland vill du dock att Tailscale ska dirigera din offentliga internettrafik. Om du till exempel är hemifrån eller reser utomlands och behöver nå onlinetjänster, som banktjänster, som bara är tillgängliga i ditt hemland, kan du konfigurera din bärbara dator hemma (`gl-inet-07`) med en offentlig IP-adress som utgångsnod. Andra enheter i samma Tailnet, som `GL-BE9300` och `GL-MT3000` på bilden nedan, kan sedan skicka sin trafik via den. På så sätt vidarebefordras all din offentliga internettrafik via utgångsnoden.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

När all trafik går via en utgångsnod används standardrutterna (0.0.0.0/0, ::/0), liknande en vanlig VPN-anslutning.

En utgångsnod dirigerar utgående internettrafik från Tailnet-enheter och fungerar som en VPN-server. När du är ansluten till en utgångsnod ser all din internettrafik som inte är Tailscale-trafik ut att komma från nodens plats. Det kan hjälpa dig att nå geografiskt begränsat innehåll och förbättra integriteten online. Enheten som vidarebefordrar trafiken kallas en utgångsnod, eller ”exit node”.

**Obs!** Om routerns DNS-server använder en privat IP-adress som bara är tillgänglig inom det lokala nätverket kan du förlora internetanslutningen när du använder en utgångsnod. Logga då in på routern, öppna **NETWORK** -> **DNS** och ange en offentlig DNS-server som 8.8.8.8 manuellt.

---

I exemplet finns en GL.iNet-router **GL-MT3000** och en bärbar dator hemma **gl-inet-07** i samma Tailnet.

Följ stegen för att konfigurera gl-inet-07 som utgångsnod. Se [IP-maskering](#ip-masquerading) för en alternativ metod att konfigurera en anpassad utgångsnod.

1. Aktivera och godkänn routerns LAN-subnätsrutter.

    Öppna **APPLICATIONS** -> **Tailscale** i GL-MT3000:s webbadministrationspanel, aktivera **Advertise LAN Subnets** och klicka på **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Öppna Tailscale Admin Console, klicka på ikonen med tre punkter bredvid GL-MT3000 och välj **Edit route settings**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    Godkänn routerns LAN-subnätsrutter i popup-fönstret och klicka på **Save**.

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. Välj **Run exit node** på enheten som ska vara utgångsnod, här gl-inet-07. Exemplet använder Windows.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    Klicka sedan på **Yes**.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. Klicka på ikonen med tre punkter till höger om gl-inet-07 i Tailscale Admin Console och välj **Edit exit node**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    Välj **Allow exit node routing for gl-inet-07** i popup-fönstret och klicka på **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Logga in på GL-MT3000:s webbadministrationspanel, öppna **APPLICATIONS** -> **Tailscale** och aktivera **Custom Exit Node**.

    Klicka på uppdateringsknappen, välj gl-inet-07:s IP-adress i listrutan och klicka på **Apply**.

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    Enheter som är anslutna till routern dirigerar då sin trafik genom utgångsnoden för internetåtkomst, och all din internettrafik ser ut att komma från nodens plats.

5. **Felsökning**: Om enheter som är anslutna till GL.iNet-routern inte når internet efter att du har aktiverat Custom Exit Node kontrollerar du att routerns LAN-subnätsrutter är aktiverade i Tailscale Admin Console.

    En motsvarande uppmaning kan visas i routerns webbadministrationspanel, som nedan.

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    Aktivera routerns subnätsrutter i Tailscale Admin Console enligt **steg 1** ovan för att lösa problemet.

## Använd routern som utgångsnod {#run-exit-node}

**Obs!** Funktionen infördes i firmware v4.9.

En utgångsnod på routern låter andra enheter i ditt Tailnet dirigera all utgående internettrafik via routerns offentliga IP-adress.

I topologin nedan finns en bärbar dator i Boston och GL-MT3000-routern i Hongkong. Båda har lagts till i samma Tailscale-tailnet. Med GL-MT3000 som utgångsnod går all utgående trafik från datorn via routern i Hongkong för att nå internet. Datorns externa offentliga IP-adress visas då som en IP-adress från Hongkong i stället för Boston.

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Tips**: Vi rekommenderar att du inaktiverar nyckelns utgångstid för utgångsnoden för att undvika avbrott när nodens autentiseringsnyckel löper ut.*

Följ stegen för att konfigurera GL-MT3000 som utgångsnod.

1. Lägg till GL-MT3000 och resedatorn i samma Tailscale-tailnet.

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. Aktivera **Run Exit Node** i GL-MT3000:s webbadministrationspanel och klicka på **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. Öppna Tailscale Admin Console. Etiketten ”Exit Node” visas under GL-MT3000.

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Klicka på ikonen med tre punkter till höger om GL-MT3000 och välj **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. Välj **Allow exit node routing for gl-mt3000** i popup-fönstret och klicka på **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    När ändringarna har tillämpats blir etiketten Exit Node under GL-MT3000 blå.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Inaktivera nyckelns utgångstid.

    Av säkerhetsskäl måste användare regelbundet autentisera sig på nytt på varje enhet. Vi rekommenderar att du inaktiverar nyckelns utgångstid för utgångsnoden för att undvika avbrott när dess autentiseringsnyckel löper ut. Mer information om nycklars utgångstid finns [här](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"}.

    Klicka på ikonen med tre punkter till höger om GL-MT3000 och välj **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    När ändringen har tillämpats visas etiketten ”Expiry disabled” under GL-MT3000.

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Välj GL-MT3000 som utgångsnod för resedatorn.

    Starta Tailscale på resedatorn. Ikonen visas i systemfältet nere till höger.

    Högerklicka på ikonen, klicka på **Exit nodes** och välj **gl-mt3000**.

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    All utgående internettrafik från resedatorn går nu via GL-MT3000.

8. Testa anslutningen.

    1. Öppna en webbläsare på resedatorn och besök [ipcheck.ing](https://ipcheck.ing/){target="_blank"} eller en annan IP-söktjänst. Sidan visar utgångsnodens offentliga IP-adress och bekräftar att datorn når internet via utgångsnoden, i det här exemplet GL-MT3000 i Hongkong.

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Tryck på `Win+R`, ange `cmd` för att öppna kommandotolken och kör `tracert google.com` för att spåra utgående trafik. Resultatet visar alla routningshopp för internettrafiken. Vid korrekt konfiguration bör det första hoppet visa `100.79.239.16` (MT3000:s Tailscale-IP-adress), som nedan, vilket visar att din utgående internettrafik dirigeras via routern.

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Koppla från utgångsnoden för att göra ett jämförelsetest.

        Högerklicka på Tailscale-ikonen i systemfältet nere till höger, klicka på **Exit nodes** och välj **None** för att sluta använda utgångsnoden.

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Öppna en ny flik i webbläsaren och besök [ipcheck.ing](https://ipcheck.ing/){target="_blank"} eller en annan IP-söktjänst. Nu visas datorns vanliga offentliga IP-adress, vilket bekräftar att den använder den lokala internetanslutningen, i det här exemplet i Boston.

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

Mer information finns i [Utgångsnoder (dirigera all trafik)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}.

## IP-maskering {#ip-masquerading}

**Obs!** Funktionen infördes i firmware v4.9.

IP-maskering är en mekanism för att maskera nätverksadresser. När du aktiverar alternativet på routern skrivs käll-IP-adresserna för paket från LAN-klienter automatiskt om till IP-adressen för routerns Tailscale-gränssnitt. Andra noder i Tailscale-nätverket ser då all trafik som vidarebefordras av subnätsroutern som om den kommer från routern själv i stället för den ursprungliga LAN-klienten.

IP-maskering rekommenderas i följande fall:

- När du konfigurerar en anpassad utgångsnod och vill undvika att konfigurera subnätsrutter i Tailscale Admin Console samt låta routern vidarebefordra all klienttrafik på ett enklare sätt.

- När dina LAN-enheter inte kan installera Tailscale men behöver nå Tailscale-nätverk via routern.

I exemplet nedan finns GL.iNet-routrarna GL‑BE9300 och GL-MT3000 i samma Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Följ stegen nedan för att konfigurera en **anpassad utgångsnod** på GL‑BE9300.

1. Logga in på GL-BE9300:s webbadministrationspanel, öppna **APPLICATIONS** -> **Tailscale**, aktivera **IP Masquerading** och klicka på **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    När IP-maskering är aktiverad behövs inga subnätsrutter i Tailscale Admin Console. LAN-klienter som är anslutna till routern når Tailscale-nätverket direkt via routerns virtuella Tailscale-IP-adress.

    I det här exemplet har GL-BE9300 (100.90.133.4) och GL-MT3000 (100.79.239.16) virtuella Tailscale-IP-adresser. En dator som är ansluten till GL‑BE9300 kan öppna webbadministrationspanelen på GL‑MT3000 direkt med IP-adressen för GL‑BE9300:s Tailscale-gränssnitt som källadress.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Välj enheten som ska vara utgångsnod, här GL-MT3000, och aktivera **Run exit node**.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    Klicka sedan på **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. Konfigurera GL-MT3000 som utgångsnod i Tailscale Admin Console.

    Klicka på ikonen med tre punkter till höger om GL-MT3000 och välj **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    Välj **Allow exit node routing for gl-mt3000** i popup-fönstret och klicka på **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    När ändringarna har tillämpats blir etiketten Exit Node under GL-MT3000 blå.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. För att undvika avbrott när utgångsnodens autentiseringsnyckel löper ut kan du aktivera **Disable Key Expiry**.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    När ändringen har tillämpats visas etiketten ”Expiry disabled” under GL-MT3000.

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Återgå till GL-BE9300:s webbadministrationspanel, öppna **APPLICATIONS** -> **Tailscale** och aktivera **Custom Exit Nodes**. Klicka på uppdateringsknappen, välj GL-MT3000:s IP-adress i listrutan och klicka på **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

Efter konfiguration går trafiken från enheter som är anslutna till GL-BE9300 via utgångsnoden GL-MT3000 för internetåtkomst. All din internettrafik ser ut att komma från utgångsnodens plats.

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
