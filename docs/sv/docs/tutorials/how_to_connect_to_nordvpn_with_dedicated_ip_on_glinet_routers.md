# Ansluta till NordVPN med en dedikerad IP-adress på GL.iNet-routrar {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

Artikeln beskriver hur du konfigurerar en NordVPN-anslutning med en dedikerad IP-adress på GL.iNet-routrar.

Vi använder Slate AX (GL-AXT1800) som exempel. Menyerna kan variera något beroende på firmwareversion.

1. Logga in på ditt Nord Account och kontrollera uppgifterna för den dedikerade IP-adressen.

    I exemplet nedan är den tilldelade IP-adressen **193.32.211.142** och servern **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Gå till [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} och leta reda på konfigurationsfilen för **United Kingdom 1625**. Ladda ned UDP- eller TCP-konfigurationsfilen.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Gå tillbaka till Nord Account-sidan, öppna **Manual Setup** och klicka på **Set up NordVPN Manually** för att hämta dina **service credentials**.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    Nedan visas tjänstens inloggningsuppgifter.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Logga in på routerns webbadministrationspanel. Gå till **VPN** -> **VPN Client Profile** och välj fliken **OpenVPN** uppe till höger. Om du använder firmware v4.8 eller tidigare går du till **VPN** -> **OpenVPN Client**. Klicka sedan på **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. En grupp skapas automatiskt i vänster sidofält. Ge gruppen ett beskrivande namn och klicka på bockikonen.

    Ladda upp konfigurationsfilen från steg 2, ange tjänstens inloggningsuppgifter från steg 3 och klicka på **Apply**.

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Klicka på ikonen med tre punkter till höger och klicka på **Start** för att ansluta.

    ![Starta anslutningen](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    Du kan också gå till **VPN Dashboard**, välja konfigurationsfilen och ange din VPN-policy innan du ansluter.

7. När routern har anslutit till NordVPN öppnar du en webbläsare och går till [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} eller en annan webbplats där du kan kontrollera din IP-adress.

    Om IP-adressen som visas stämmer överens med din dedikerade IP-adress från NordVPN har VPN-anslutningen upprättats.

    ![Kontrollera IP-adressen](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
