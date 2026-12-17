# Een OpenVPN-client instellen op GL.iNet-routers {#how-to-set-up-openvpn-client-on-glinet-routers}

In deze handleiding lees je hoe je een OpenVPN-client instelt op GL.iNet-routers.

Bekijk deze video of volg de onderstaande stappen.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Zorg voordat je begint dat je een actief abonnement hebt bij een VPN-serviceprovider die handmatige OpenVPN-configuratie ondersteunt. Weet je niet hoe je het configuratiebestand kunt verkrijgen? Raadpleeg dan [deze instructies](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) of neem contact op met de ondersteuning van je VPN-provider.

Hieronder vind je de stappen om een OpenVPN-client via het webbeheerpaneel van de router in te stellen.

1. Meld je aan bij je router.

    Open een webbrowser en ga naar het webbeheerpaneel van de router (standaard-IP-adres: 192.168.8.1). Meld je aan met je beheerderswachtwoord.

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Ga naar **VPN** -> **VPN Client Profile** en selecteer rechtsboven het tabblad **OpenVPN**. Ga bij firmware v4.8 en eerder naar **VPN** -> **OpenVPN Client**.

    Heb je een NordVPN-abonnement, klik dan op **NordVPN** om je aan te melden. Klik anders op **Add Manually** om de OpenVPN-configuratiebestanden te uploaden.

    ![openvpn client initial](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Raadpleeg het gedeelte voor de VPN-serviceprovider die je gebruikt.

    ??? "NordVPN"

        1. Klik op **NordVPN**.

            ![nordvpn 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Voer je serviceaanmeldgegevens in en klik op **Save and Continue**.

            Opmerking: gebruik de serviceaanmeldgegevens uit je NordVPN Dashboard op de NordVPN-website. Gebruik hiervoor niet het e-mailadres en wachtwoord van je account.

            ![nordvpn 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Selecteer de locaties van de VPN-servers waarmee je verbinding wilt maken en klik op **Apply**. Je ziet dan een lijst met configuratiebestanden.

            ![nordvpn 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Selecteer de gewenste VPN-server, klik rechts op het pictogram met drie stippen en kies **Start**.

            ![nordvpn 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Andere OpenVPN-providers"

        1. Klik op **Add Manually**.

            ![add manually 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. In de linkerzijbalk wordt automatisch een groep gemaakt. Geef de groep een beschrijvende naam en klik op het vinkje.

            ![add manually 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Zorg dat je het configuratiebestand van je VPN-serviceprovider en eventuele serviceaanmeldgegevens hebt gedownload. Weet je niet hoe je het configuratiebestand kunt verkrijgen? Raadpleeg dan [deze instructies](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) of neem contact op met de ondersteuning van je VPN-provider.

        4. Upload het gedownloade configuratiebestand. Voer indien nodig de serviceaanmeldgegevens in en klik op **Apply**.

            ![add manually 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Klik rechts op het pictogram met drie stippen en vervolgens op **Start** om verbinding te maken.

            ![add manually 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. De VPN-verbinding controleren.

    Open een webbrowser en zoek je IP-adres en locatie op. Als deze overeenkomen met het IP-adres en de locatie van de VPN-server, in plaats van die van je internetprovider, is de VPN-verbinding geslaagd.

---

Heb je nog vragen? Bezoek ons [communityforum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
