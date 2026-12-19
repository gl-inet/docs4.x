# OpenVPN TAP-S2S-modus inschakelen op GL.iNet-routers {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

De OpenVPN-modus TAP-S2S (site-to-site) verbindt de LAN's van twee GL.iNet-routers via een OpenVPN-tunnel.

TAP-S2S is handig wanneer je het volgende wilt doen:

- Twee afzonderlijke LAN's verbinden zodat apparaten op beide LAN's met elkaar kunnen communiceren.
- Internetverkeer van het client-LAN via de serverrouter routeren.

In deze handleiding dient de **GL-MT6000** als OpenVPN-serverrouter en de **GL-X3000** als OpenVPN-clientrouter.

## TAP-S2S vergeleken met TUN-modus {#tap-s2s-vs-tun-mode}

In OpenVPN gebruikt TAP Ethernet-bridging op laag 2, terwijl TUN IP-routering op laag 3 gebruikt.

De netwerktopologieën zien er als volgt uit:

![TAP-S2S-netwerktopologie](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(TAP-S2S-netwerktopologie)</small>

![TUN-netwerktopologie](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(TUN-netwerktopologie)</small>

De onderstaande tabel toont de belangrijkste verschillen.

| Gedrag | TAP-S2S-modus | TUN-modus |
|---|---|---|
| Het beheerpaneel van de GL-MT6000 openen vanaf het LAN van de GL-X3000 | Gebruikt geen virtueel IP-adres | Gebruikt een virtueel IP-adres |
| Het beheerpaneel van de GL-X3000 openen vanaf het LAN van de GL-X3000 | Gebruikt een virtueel IP-adres | Gebruikt geen virtueel IP-adres |
| Vanaf het LAN van de GL-X3000 een apparaat op het LAN van de GL-MT6000 bereiken via het IP-adres van het doelapparaat | Rechtstreekse toegang | Aanvullende routering of configuratie nodig |
| Internettoegang vanaf het netwerk van de GL-X3000 | Verkeer loopt via de GL-MT6000 | Verkeer gebruikt rechtstreeks de internetverbinding van de GL-X3000 |
| VPN-beleid dat op het clientnetwerk wordt toegepast | Het beleid van de GL-MT6000 geldt | Het beleid van de GL-X3000 kan gelden |

Kies TAP-S2S als je rechtstreekse communicatie tussen de twee LAN's nodig hebt. Kies TUN-modus als je gerouteerde VPN-toegang en onafhankelijk netwerkbeleid aan de clientzijde nodig hebt.

## Vereisten {#prerequisites}

Voordat je begint:

- Beide routers moeten firmware v4.5 of hoger gebruiken. Werk beide routers bij naar de nieuwste firmware voor de beste compatibiliteit en de nieuwste oplossingen voor fouten.
- De serverrouter moet een openbaar IP-adres hebben.
- De serverrouter moet de OpenVPN-server uitvoeren.
- De clientrouter moet de OpenVPN-client uitvoeren.
- Zorg dat beide routers met internet zijn verbonden.

## De OpenVPN-server instellen {#set-up-openvpn-server}

1. Meld je aan bij het webbeheerpaneel van de GL-MT6000 en ga naar **VPN** -> **OpenVPN Server**.

2. Selecteer **TAP-S2S** als apparaatmodus en klik op **Apply**.

    ![TAP-S2S-modus selecteren](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Klik op **Export Client Configuration** onderaan de pagina OpenVPN Server.

    ![Clientconfiguratie exporteren](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    Klik in het pop-upvenster op **Export** om een clientconfiguratiebestand te downloaden voor later gebruik.

    ![Clientconfiguratie downloaden](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "Tip"

        1. Het hierboven getoonde adres is het serveradres dat in de VPN-configuratie wordt gebruikt. Dit kan het openbare IP-adres van de server, een DDNS-domein of het huidige WAN-IP-adres zijn.

        2. Als het openbare IP-adres van je server vaak verandert, kun je DDNS inschakelen om een DDNS-domein als serveradres te gebruiken.

        3. Sinds firmware v4.8 kun je als serveradres kiezen uit het openbare IP-adres, het DDNS-domein en het huidige WAN-IP-adres. Bij een wijziging wordt het serveradres in het configuratiebestand tegelijkertijd bijgewerkt.

4. Klik rechtsboven op **Start** om de server te starten.

    ![Server starten](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## De OpenVPN-client instellen {#set-up-openvpn-client}

1. Meld je aan bij het webbeheerpaneel van de GL-X3000, ga naar **VPN** -> **VPN Client Profile** en selecteer rechtsboven het tabblad **OpenVPN**. Ga bij firmware v4.8 en ouder naar **VPN** -> **OpenVPN Client**.

2. Klik op **Add Manually**.

    ![Client handmatig toevoegen](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. Er wordt automatisch een groep gemaakt in de linkerzijbalk. Geef de groep een beschrijvende naam en klik op het vinkje.

    Upload het configuratiebestand in het uploadgedeelte aan de rechterkant.

    ![Configuratie uploaden](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Wacht tot het configuratiebestand de verificatie heeft doorstaan en klik op **Apply**.

    ![Geüploade configuratie toepassen](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. Het configuratiebestand wordt naar deze clientrouter geüpload. Klik op het pictogram met de drie puntjes aan de rechterkant en klik op **Start** om een verbinding te starten.

    ![Verbinding starten](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## De verbinding controleren {#verify-the-connection}

Zodra de TAP-S2S-verbinding tot stand is gebracht, wordt het hoofd-LAN van de clientrouter via een bridge verbonden met het LAN van de serverrouter. Apparaten die zijn ingesteld om automatisch een IP-adres te verkrijgen, zouden een adres moeten ontvangen van de DHCP-server van de serverrouter.

Je kunt de verbinding op de volgende manieren controleren.

??? note "De VPN-status controleren"

    Ga op de clientrouter naar **VPN** -> **VPN Dashboard** en controleer of de OpenVPN-verbinding actief is.

??? note "Het IP-adres van de clientrouter controleren"

    Het IP-adres van de clientrouter verandert wanneer TAP-S2S verbonden is. Meld je aan bij het webbeheerpaneel van de serverrouter en ga naar **Clients** om het nieuwe IP-adres te vinden.

    Zoek de clientrouter en controleer het toegewezen IP-adres, zoals hieronder weergegeven.

    ![Nieuw IP-adres van de client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    Als een van de volgende situaties optreedt, keert de clientrouter terug naar de vorige netwerkstatus en wordt het oorspronkelijke IP-adres hersteld.

    - De serverrouter verliest de netwerkverbinding.
    - De OpenVPN-server wordt uitgeschakeld in het webbeheerpaneel van de serverrouter.
    - De OpenVPN-client wordt uitgeschakeld in het webbeheerpaneel van de clientrouter.

??? note "De netwerkinstellingen van een verbonden apparaat controleren"

    Controleer op een computer die is verbonden met het hoofd-LAN van de clientrouter het IP-adres, het subnetmasker en de standaardgateway.

    De computer zou een IP-adres in het LAN-subnet van de serverrouter moeten hebben en het LAN-IP-adres van de serverrouter als standaardgateway moeten gebruiken.

    Als de computer nog steeds een adres uit het oorspronkelijke subnet van de clientrouter heeft, verbind deze dan opnieuw met het netwerk of vernieuw de DHCP-lease.

??? note "Toegang tussen de twee locaties testen"

    Open vanaf een apparaat op het LAN van de clientrouter een apparaat op het LAN van de serverrouter via het IP-adres van het doelapparaat. Open bijvoorbeeld de webinterface van een NAS of een andere beschikbare lokale dienst.

    Herhaal de test in de andere richting om toegang in beide richtingen te controleren.

    Je kunt ook `ping` gebruiken als het doelapparaat ICMP-echoverzoeken toestaat. Een mislukte ping alleen wijst niet noodzakelijk op een VPN-probleem, omdat de firewall van het doelapparaat deze verzoeken kan blokkeren.

## Beperkingen {#limitations}

TAP-S2S ondersteunt alleen de modus **Global Proxy**. VPN-beleid dat op de clientrouter is ingesteld, geldt niet zolang TAP-S2S is ingeschakeld. Internetverkeer van het clientnetwerk volgt het VPN-beleid dat op de serverrouter is ingesteld.

Wanneer de OpenVPN-tunnel in TAP-S2S-modus tot stand is gebracht, zijn de volgende functies niet beschikbaar op de clientrouter:

- VPN server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

Heb je nog vragen? Bezoek ons [communityforum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
