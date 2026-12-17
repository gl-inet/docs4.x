# Jak połączyć się z NordVPN z dedykowanym IP na routerach GL.iNet? {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

W tym artykule wyjaśniamy, jak skonfigurować połączenie NordVPN z dedykowanym adresem IP na routerach GL.iNet.

Poniższe kroki przedstawiono na przykładzie routera Slate AX (GL-AXT1800). Menu mogą się nieznacznie różnić w zależności od wersji oprogramowania układowego.

1. Zaloguj się na swoje konto Nord i sprawdź szczegóły dedykowanego adresu IP.

    W poniższym przykładzie przypisany adres IP to **193.32.211.142**, a serwer to **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Przejdź do [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} i znajdź plik konfiguracyjny dla serwera **United Kingdom 1625**. Pobierz plik konfiguracyjny UDP lub TCP.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Wróć do strony swojego konta Nord, przejdź do **Manual Setup** i kliknij **Set up NordVPN Manually**, aby uzyskać **dane logowania do usługi**.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    Poniżej pokazano dane logowania do usługi.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Zaloguj się do panelu administracyjnego routera w przeglądarce. Przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **OpenVPN** w prawym górnym rogu. W przypadku oprogramowania układowego w wersji v4.8 lub wcześniejszej przejdź do **VPN** -> **OpenVPN Client**. Następnie kliknij **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. Na lewym pasku bocznym automatycznie pojawi się nowa grupa. Możesz nadać jej opisową nazwę, a następnie kliknąć ikonę znacznika wyboru.

    Prześlij plik konfiguracyjny pobrany w kroku 2, wprowadź dane logowania do usługi uzyskane w kroku 3, a następnie kliknij **Apply**.

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Kliknij ikonę trzech kropek po prawej stronie, a następnie kliknij **Start**, aby nawiązać połączenie.

    ![Uruchomienie połączenia](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    Możesz też przejść do **VPN Dashboard**, wybrać plik konfiguracyjny i ustawić politykę VPN przed nawiązaniem połączenia.

7. Gdy router połączy się z NordVPN, otwórz przeglądarkę i przejdź na stronę [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} lub inną stronę umożliwiającą sprawdzenie adresu IP. Jeśli bieżący adres IP jest zgodny z dedykowanym adresem IP od NordVPN, połączenie VPN zostało nawiązane pomyślnie.

    ![Weryfikacja adresu IP](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Masz więcej pytań? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
