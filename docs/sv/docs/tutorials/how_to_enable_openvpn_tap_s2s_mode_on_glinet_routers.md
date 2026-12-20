# Aktivera OpenVPN TAP-S2S-läge på GL.iNet-routrar {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

OpenVPN-läget TAP-S2S (plats-till-plats, site-to-site) ansluter LAN-näten på två GL.iNet-routrar via en OpenVPN-tunnel.

TAP-S2S är användbart när du behöver:

- Ansluta två separata LAN-nät så att enheter i båda näten kan kommunicera med varandra.
- Routa internettrafik från klientens LAN via serverroutern.

I den här guiden fungerar **GL-MT6000** som OpenVPN-serverrouter och **GL-X3000** som OpenVPN-klientrouter.

## TAP-S2S jämfört med TUN-läge {#tap-s2s-vs-tun-mode}

I OpenVPN använder TAP Ethernet-bryggning på lager 2, medan TUN använder IP-routning på lager 3.

Nätverkstopologierna ser ut så här:

![TAP-S2S-topologi](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(TAP-S2S-nätverkstopologi)</small>

![TUN-topologi](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(TUN-nätverkstopologi)</small>

Tabellen nedan visar de viktigaste skillnaderna.

| Beteende | TAP-S2S-läge | TUN-läge |
|---|---|---|
| Åtkomst till administrationspanelen på GL-MT6000 från GL-X3000:s LAN | Använder ingen virtuell IP-adress | Använder en virtuell IP-adress |
| Åtkomst till administrationspanelen på GL-X3000 från GL-X3000:s LAN | Använder en virtuell IP-adress | Använder ingen virtuell IP-adress |
| Åtkomst från GL-X3000:s LAN till en enhet på GL-MT6000:s LAN med målenhetens IP-adress | Direkt åtkomst | Ytterligare routning eller konfiguration krävs |
| Internetåtkomst från GL-X3000:s nätverk | Trafiken går via GL-MT6000 | Trafiken använder GL-X3000:s internetanslutning direkt |
| VPN-policy som tillämpas på klientnätverket | GL-MT6000:s policy gäller | GL-X3000:s policy kan gälla |

Välj TAP-S2S när du behöver direkt kommunikation mellan de två LAN-näten. Välj TUN-läge när du behöver routad VPN-åtkomst och oberoende nätverkspolicyer på klientsidan.

## Förutsättningar {#prerequisites}

Innan du börjar:

- Båda routrarna måste använda firmware v4.5 eller senare. Uppdatera båda routrarna till den senaste versionen av firmware för bästa kompatibilitet och tillgång till de senaste korrigeringarna.
- Serverroutern måste ha en offentlig IP-adress.
- Serverroutern måste köra OpenVPN-servern.
- Klientroutern måste köra OpenVPN-klienten.
- Kontrollera att båda routrarna är anslutna till internet.

## Konfigurera OpenVPN-servern {#set-up-openvpn-server}

1. Logga in på GL-MT6000:s webbadministrationspanel och gå till **VPN** -> **OpenVPN Server**.

2. Välj **TAP-S2S** som enhetsläge och klicka sedan på **Apply**.

    ![Välj TAP-S2S-läge](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Klicka på **Export Client Configuration** längst ned på sidan OpenVPN Server.

    ![Exportera klientkonfiguration](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    Klicka på **Export** i popupfönstret för att ladda ned en klientkonfigurationsfil för senare användning.

    ![Ladda ned klientkonfiguration](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "Tips"

        1. Adressen som visas ovan är serveradressen som används i VPN-konfigurationen. Den kan vara serverns offentliga IP-adress, en DDNS-domän eller den aktuella WAN-IP-adressen.

        2. Om serverns offentliga IP-adress ändras ofta kan du aktivera DDNS för att använda en DDNS-domän som serveradress.

        3. Sedan firmware v4.8 kan du välja serveradress bland den offentliga IP-adressen, DDNS-domänen och den aktuella WAN-IP-adressen. När adressen ändras uppdateras serveradressen i konfigurationsfilen samtidigt.

4. Klicka på **Start** längst upp till höger för att starta servern.

    ![Starta servern](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## Konfigurera OpenVPN-klienten {#set-up-openvpn-client}

1. Logga in på GL-X3000:s webbadministrationspanel, gå till **VPN** -> **VPN Client Profile** och välj fliken **OpenVPN** längst upp till höger. Med firmware v4.8 och tidigare går du till **VPN** -> **OpenVPN Client**.

2. Klicka på **Add Manually**.

    ![Lägg till klient manuellt](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. En grupp skapas automatiskt i det vänstra sidofältet. Ge gruppen ett beskrivande namn och klicka på bockikonen.

    Ladda upp konfigurationsfilen i uppladdningsområdet till höger.

    ![Ladda upp konfiguration](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Vänta tills konfigurationsfilen har godkänts vid verifieringen och klicka sedan på **Apply**.

    ![Tillämpa uppladdad konfiguration](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. Konfigurationsfilen laddas upp till den här klientroutern. Klicka på ikonen med tre punkter till höger och sedan på **Start** för att starta en anslutning.

    ![Starta anslutningen](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## Verifiera anslutningen {#verify-the-connection}

När TAP-S2S-anslutningen har upprättats bryggas klientrouterns huvudsakliga LAN till serverrouterns LAN. Enheter som är inställda på att hämta en IP-adress automatiskt bör få en adress från serverrouterns DHCP-server.

Du kan verifiera anslutningen med följande metoder.

??? note "Kontrollera VPN-status"

    Gå till **VPN** -> **VPN Dashboard** på klientroutern och kontrollera att OpenVPN-anslutningen är aktiv.

??? note "Kontrollera klientrouterns IP-adress"

    Klientrouterns IP-adress ändras när TAP-S2S är anslutet. Logga in på serverrouterns webbadministrationspanel och gå till **Clients** för att hitta den nya IP-adressen.

    Leta upp klientroutern och kontrollera dess tilldelade IP-adress enligt bilden nedan.

    ![Klientens nya IP-adress](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    Om något av följande inträffar återgår klientroutern till sitt tidigare nätverkstillstånd och dess ursprungliga IP-adress återställs.

    - Serverroutern förlorar sin nätverksanslutning.
    - OpenVPN-servern stängs av i serverrouterns webbadministrationspanel.
    - OpenVPN-klienten stängs av i klientrouterns webbadministrationspanel.

??? note "Kontrollera nätverksinställningarna på en ansluten enhet"

    Kontrollera IP-adressen, nätmasken och standardgatewayen på en dator som är ansluten till klientrouterns huvudsakliga LAN.

    Datorn bör ha en IP-adress i serverrouterns LAN-subnät och använda serverrouterns LAN-IP-adress som standardgateway.

    Om datorn fortfarande har en adress från klientrouterns ursprungliga subnät ansluter du den till nätverket igen eller förnyar dess DHCP-lease.

??? note "Testa åtkomst mellan de två platserna"

    Från en enhet som är ansluten till klientrouterns LAN öppnar du en enhet på serverrouterns LAN med målenhetens IP-adress. Öppna till exempel webbgränssnittet för en NAS eller en annan tillgänglig lokal tjänst.

    Upprepa testet i motsatt riktning för att verifiera åtkomst i båda riktningarna.

    Du kan också använda `ping` om målenheten tillåter ICMP-ekoförfrågningar. En misslyckad ping innebär inte i sig att det finns ett VPN-problem, eftersom målenhetens brandvägg kan blockera dessa förfrågningar.

## Begränsningar {#limitations}

TAP-S2S stöder endast läget **Global Proxy**. VPN-policyer som konfigurerats på klientroutern gäller inte medan TAP-S2S är aktiverat. Internettrafik från klientnätverket följer den VPN-policy som konfigurerats på serverroutern.

När OpenVPN-tunneln har upprättats i TAP-S2S-läge är följande funktioner inte tillgängliga på klientroutern:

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

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
