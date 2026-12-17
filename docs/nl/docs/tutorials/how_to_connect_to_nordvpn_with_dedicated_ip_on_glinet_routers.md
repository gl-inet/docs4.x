# Verbinding maken met NordVPN Dedicated IP op GL.iNet-routers {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

Dit artikel beschrijft hoe je NordVPN met een vast IP-adres op GL.iNet-routers instelt.

We gebruiken de Slate AX (GL-AXT1800) als voorbeeld. De menu’s kunnen per firmwareversie iets verschillen.

1. Meld je aan bij je Nord Account en controleer de gegevens van het vaste IP-adres.

    In dit voorbeeld is het toegewezen IP **193.32.211.142** en de server **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Ga naar [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} en zoek het configuratiebestand voor **United Kingdom 1625**. Download het UDP- of TCP-configuratiebestand.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Ga terug naar Nord Account, open **Manual Setup** en klik op **Set up NordVPN Manually** om je **service credentials** op te halen.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    Hieronder zie je de serviceaanmeldgegevens.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Meld je aan bij het webbeheerpaneel van de router. Ga naar **VPN** -> **VPN Client Profile** en selecteer rechtsboven het tabblad **OpenVPN**. Ga bij firmware v4.8 en eerder naar **VPN** -> **OpenVPN Client**. Klik vervolgens op **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. In de linkerzijbalk wordt automatisch een groep gemaakt. Geef de groep een beschrijvende naam en klik op het vinkje.

    Upload het configuratiebestand uit stap 2, voer de serviceaanmeldgegevens uit stap 3 in en klik op **Apply**.

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Klik rechts op het pictogram met drie stippen en klik op **Start** om verbinding te maken.

    ![Verbinding starten](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    Je kunt ook naar **VPN Dashboard** gaan, het configuratiebestand selecteren en je VPN-beleid instellen voordat je verbinding maakt.

7. Zodra de router verbinding heeft met NordVPN, open je een browser en ga je naar [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} of een andere website waar je je IP-adres kunt opzoeken.

    Als het getoonde IP-adres overeenkomt met je vaste IP-adres van NordVPN, is de VPN-verbinding geslaagd.

    ![IP-adres controleren](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Heb je nog vragen? Bezoek ons [communityforum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
