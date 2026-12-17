# Konfigurera en OpenVPN-klient på GL.iNet-routrar {#how-to-set-up-openvpn-client-on-glinet-routers}

Den här guiden visar hur du konfigurerar en OpenVPN-klient på GL.iNet-routrar.

Titta på videon eller följ stegen nedan.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Kontrollera innan du börjar att du har en aktiv prenumeration hos en VPN-tjänsteleverantör som stöder manuell OpenVPN-konfiguration. Om du är osäker på hur du får tag på konfigurationsfilen kan du följa [de här anvisningarna](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) eller kontakta leverantörens support.

Följ stegen nedan för att konfigurera en OpenVPN-klient via routerns webbadministrationspanel.

1. Logga in på routern.

    Öppna en webbläsare och gå till routerns webbadministrationspanel (standard-IP: 192.168.8.1). Logga in med administratörslösenordet.

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Gå till **VPN** -> **VPN Client Profile** och välj fliken **OpenVPN** uppe till höger. Om du använder firmware v4.8 eller tidigare går du till **VPN** -> **OpenVPN Client**.

    Om du har en NordVPN-prenumeration klickar du på **NordVPN** för att logga in. Annars klickar du på **Add Manually** för att ladda upp konfigurationsfilerna för OpenVPN.

    ![openvpn client initial](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Följ avsnittet för den VPN-tjänsteleverantör som du använder.

    ??? "NordVPN"

        1. Klicka på **NordVPN**.

            ![nordvpn 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Ange tjänstens inloggningsuppgifter och klicka sedan på **Save and Continue**.

            Obs! Använd tjänstens inloggningsuppgifter från NordVPN Dashboard på NordVPN:s webbplats. Använd inte kontots e-postadress och lösenord.

            ![nordvpn 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Välj platserna för de VPN-servrar du vill ansluta till och klicka på **Apply**. Då visas en lista med konfigurationsfiler.

            ![nordvpn 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Välj den VPN-server du vill ansluta till, klicka på ikonen med tre punkter till höger och välj **Start**.

            ![nordvpn 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Andra OpenVPN-leverantörer"

        1. Klicka på **Add Manually**.

            ![add manually 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. En grupp skapas automatiskt i vänster sidofält. Ge gruppen ett beskrivande namn och klicka på bockikonen.

            ![add manually 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Kontrollera att du har laddat ned konfigurationsfilen från VPN-tjänsteleverantören och eventuella tjänsteuppgifter. Om du är osäker på hur du får tag på konfigurationsfilen kan du följa [de här anvisningarna](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) eller kontakta leverantörens support.

        4. Ladda upp konfigurationsfilen som du hämtade. Ange tjänstens inloggningsuppgifter om de krävs och klicka sedan på **Apply**.

            ![add manually 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Klicka på ikonen med tre punkter till höger och sedan på **Start** för att ansluta.

            ![add manually 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Verifiera VPN-anslutningen.

    Öppna en webbläsare och sök efter din IP-adress och plats. Om de stämmer överens med VPN-serverns IP-adress och plats i stället för internetleverantörens har VPN-anslutningen upprättats.

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
