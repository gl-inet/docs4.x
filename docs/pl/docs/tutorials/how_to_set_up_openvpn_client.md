# Jak skonfigurować klienta OpenVPN na routerach GL.iNet {#how-to-set-up-openvpn-client-on-glinet-routers}

Ten poradnik pokazuje, jak skonfigurować klienta OpenVPN na routerach GL.iNet.

Obejrzyj ten film lub zapoznaj się z poniższymi krokami.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Przed rozpoczęciem upewnij się, że masz aktywną subskrypcję u dostawcy usług VPN, który obsługuje ręczną konfigurację OpenVPN. Jeśli nie wiesz, jak uzyskać plik konfiguracyjny, zapoznaj się z [tą instrukcją](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) lub skontaktuj się z działem pomocy technicznej dostawcy.

Poniżej opisano, jak skonfigurować klienta OpenVPN w panelu administracyjnym routera za pomocą przeglądarki.

1. Zaloguj się do routera.

    Otwórz przeglądarkę internetową i przejdź do panelu administracyjnego routera (domyślny adres IP: 192.168.8.1). Zaloguj się za pomocą hasła administratora.

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **OpenVPN** w prawym górnym rogu. W przypadku oprogramowania układowego w wersji v4.8 lub wcześniejszej przejdź do **VPN** -> **OpenVPN Client**.

    Jeśli masz subskrypcję NordVPN, kliknij **NordVPN**, aby się zalogować. W przeciwnym razie kliknij **Add Manually**, aby przesłać pliki konfiguracyjne OpenVPN.

    ![openvpn client initial](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Postępuj zgodnie z poniższymi instrukcjami dla swojego dostawcy usług VPN.

    ??? "NordVPN"

        1. Kliknij **NordVPN**.

            ![nordvpn 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Wprowadź dane logowania do usługi, a następnie kliknij **Save and Continue**.

            Uwaga: użyj danych logowania do usługi uzyskanych w panelu NordVPN Dashboard na stronie NordVPN. Nie używaj adresu e-mail ani hasła do swojego konta.

            ![nordvpn 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Wybierz lokalizacje serwerów VPN, z którymi chcesz się połączyć, a następnie kliknij **Apply**. Pojawi się lista plików konfiguracyjnych.

            ![nordvpn 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Wybierz serwer VPN, z którym chcesz się połączyć, kliknij ikonę trzech kropek po prawej stronie i wybierz **Start**.

            ![nordvpn 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Inni dostawcy usług OpenVPN"

        1. Kliknij **Add Manually**.

            ![add manually 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. Na lewym pasku bocznym automatycznie pojawi się nowa grupa. Nadaj jej opisową nazwę, a następnie kliknij ikonę znacznika wyboru.

            ![add manually 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Upewnij się, że masz pobrany plik konfiguracyjny od dostawcy usług VPN oraz dane logowania, jeśli są wymagane. Jeśli nie wiesz, jak uzyskać plik konfiguracyjny, zapoznaj się z [tą instrukcją](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) lub skontaktuj się z działem pomocy technicznej dostawcy.

        4. Prześlij pobrany plik konfiguracyjny. Wprowadź dane logowania, jeśli są wymagane, a następnie kliknij **Apply**.

            ![add manually 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Kliknij ikonę trzech kropek po prawej stronie, a następnie kliknij **Start**, aby nawiązać połączenie.

            ![add manually 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Sprawdź połączenie VPN.

    Otwórz przeglądarkę i sprawdź swój adres IP oraz lokalizację. Jeśli widzisz adres IP i lokalizację serwera VPN zamiast danych dostawcy usług internetowych, połączenie VPN zostało nawiązane pomyślnie.

---

Masz jeszcze pytania? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
