# Konfiguracja klienta WireGuard na routerach GL.iNet {#set-up-wireguard-client-on-glinet-routers}

Ta strona dotyczy firmware w wersji v4.7 i nowszych. Jeśli urządzenie używa innej wersji firmware, użyj poniższego selektora, aby przejść do odpowiedniego przewodnika.

<div class="gl-link-select" data-label="Wersja firmware" data-placeholder="Firmware v4.7 i nowsze" markdown="1">

- [Firmware v4.6 and earlier](wireguard_client_v4.6.md)

</div>

---

WireGuard® to niezwykle prosty, szybki i nowoczesny protokół VPN wykorzystujący najnowocześniejszą kryptografię. Jest szybszy, prostszy i bardziej przydatny niż IPsec, a przy tym znacznie wydajniejszy niż OpenVPN.

Aby skonfigurować klienta WireGuard na routerze GL.iNet, obejrzyj poniższy film lub postępuj zgodnie z opisanymi krokami.

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. v4.7 / v4.8: **VPN** -> **WireGuard Client**

Routery GL.iNet oferują wbudowaną obsługę WireGuard dla następujących dostawców VPN. Jeśli masz aktywną subskrypcję, wybierz poniżej swojego dostawcę VPN, aby wyświetlić instrukcje.

* [Konfiguracja AzireVPN](#set-up-azirevpn)
* [Konfiguracja Hide.me](#set-up-hideme)
* [Konfiguracja IPVanish](#set-up-ipvanish)
* [Konfiguracja Mullvad](#set-up-mullvad)
* [Konfiguracja NordVPN](#set-up-nordvpn)
* [Konfiguracja PIA (Private Internet Access)](#set-up-pia-private-internet-access)
* [Konfiguracja PureVPN](#set-up-purevpn)
* [Konfiguracja Surfshark](#set-up-surfshark)
* [Konfiguracja Windscribe](#set-up-windscribe)
* [Konfiguracja X-VPN](#set-up-x-vpn)

Jeśli korzystasz z innego dostawcy usług WireGuard, pobierz plik konfiguracyjny z jego strony internetowej, a następnie prześlij go do routera, aby nawiązać połączenie VPN.

* [Ręczna konfiguracja klienta WireGuard (dla innych dostawców)](#set-up-wireguard-client-manually-for-other-providers)

## Konfiguracja AzireVPN {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} to usługa VPN nastawiona na prywatność, oferująca bezpieczne, nowoczesne i wydajne tunele, takie jak WireGuard.

Obejrzyj ten film, aby skonfigurować AzireVPN na routerach GL.iNet za pomocą panelu administracyjnego lub aplikacji mobilnej.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

Możesz też wykonać poniższe kroki, aby skonfigurować AzireVPN za pomocą panelu administracyjnego.

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **AzireVPN**.

1. Wprowadź **Username** i **Password**, a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![azirevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![azirevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![azirevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

3. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![azirevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. Odnawianie subskrypcji.

    Kliknięcie **Go Renew** spowoduje przekierowanie na oficjalną stronę w celu odnowienia subskrypcji.

    ![azirevpn go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![azirevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![azirevpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta AzireVPN.

    ![azirevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Konfiguracja Hide.me {#set-up-hideme}

[Oficjalna strona](https://hide.me/en/){target="_blank"}

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **Hide.me**.

1. Wprowadź **Username** i **Password**, a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![hideme login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![hideme start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![hideme connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

3. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![hideme update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![hide.me delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![hideme edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta Hide.me.

    ![hide.me logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## Konfiguracja IPVanish {#set-up-ipvanish}

[Oficjalna strona](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **IPVanish**.

1. Wprowadź **Username** i **Password**, a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![ipvanish login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. Wybierz serwery.

    Wybierz serwery, z którymi chcesz się połączyć, i kliknij **Apply**.

    ![ipvanish select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![ipvanish start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![ipvanish connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

4. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![ipvanish update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![ipvanish delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![ipvanish edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta IPVanish.

    ![ipvanish logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Konfiguracja Mullvad {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"} to usługa VPN, która chroni Twoją aktywność online, tożsamość i lokalizację.

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **Mullvad**.

1. Wprowadź swój numer konta Mullvad (**Account**, 16-cyfrowy numer), a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![mullvad login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. Wybierz serwery.

    Wybierz serwery, z którymi chcesz się połączyć, i kliknij **Apply**.

    ![mullvad select server](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![mullvad start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![mullvad connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

4. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![mullvad update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. Odnawianie subskrypcji.

    Kliknięcie **Go Renew** spowoduje przekierowanie na oficjalną stronę w celu odnowienia subskrypcji.

    ![mullvad go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![mullvad delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![mullvad edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta Mullvad.

    ![mullvad logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## Konfiguracja NordVPN {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"} to internetowa usługa VPN łącząca szybkość i bezpieczeństwo.

1. Kliknij [tutaj](https://my.nordaccount.com/){target="_blank"}, aby zalogować się na swoje konto NordVPN.

    ![nordvpn](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}

    Po zalogowaniu do Nord Dashboard kliknij **NordVPN** w menu po lewej stronie, znajdź sekcję **Access Token**, a następnie kliknij **Get Access token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    Na następnej stronie kliknij **Generate new token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    W wyskakującym oknie wybierz datę wygaśnięcia tokena, a następnie kliknij **Generate token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    Następnie zostanie wyświetlony token dostępu. Skopiuj go do późniejszego użycia.

    **Uwaga**: token dostępu jest wyświetlany tylko raz. Pamiętaj, aby skopiować go i użyć teraz. Po zamknięciu tego okna token nie będzie już widoczny. Jeśli go nie zapiszesz, trzeba będzie wygenerować nowy token.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **NordVPN**.

    Wprowadź **Token**, a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![nordvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. Wybierz serwery.

    Wybierz serwery, z którymi chcesz się połączyć, i kliknij **Apply**.

    ![nordvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![nordvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![nordvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

5. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![nordvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![nordvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zaktualizować token NordVPN.

    ![nordvpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta NordVPN.

    ![nordvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## Konfiguracja PIA (Private Internet Access) {#set-up-pia-private-internet-access}

[Oficjalna strona](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **PIA**.

1. Wprowadź **Username** i **Password**, a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![pia login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. Wybierz serwery.

    Wybierz serwery, z którymi chcesz się połączyć, i kliknij **Apply**.

    ![pia select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![pia start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![pia connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

4. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![pia update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![pia delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![pia edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta PIA.

    ![pia logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## Konfiguracja PureVPN {#set-up-purevpn}

[Oficjalna strona](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[PureVPN – 15-dniowy okres próbny](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. Kliknij [tutaj](https://www.purevpn.com/){target="_blank"}, aby zalogować się do panelu PureVPN.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}

    Po zalogowaniu kliknij **Subscriptions** w menu po lewej stronie, przewiń na dół, aby znaleźć swoje **dane logowania**. Skopiuj nazwę użytkownika i hasło — będą potrzebne później.

    ![purevpn credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **PureVPN**.

    Wprowadź skopiowane **Username** i **Password**, a następnie kliknij **Save and Continue**.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    Zostaną wygenerowane wszystkie dostępne pliki konfiguracyjne.

    ![purevpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![purevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![purevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

4. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![purevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![purevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![purevpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta PureVPN.

    ![purevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Konfiguracja Surfshark {#set-up-surfshark}

[Oficjalna strona](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **Surfshark**.

1. Wprowadź **Username** i **Password**, a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![surfshark login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. Wybierz serwery.

    Wybierz serwery, z którymi chcesz się połączyć, i kliknij **Apply**.

    ![surfshark select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![surfshark start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![surfshark connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

4. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![surfshark update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. Odśwież.

    Jeśli nie możesz połączyć się z serwerem VPN, kliknij **Refresh**, aby zaktualizować klucz publiczny.

    ![surfshark refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![surfshark delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![surfshark edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta Surfshark.

    ![surfshark logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Konfiguracja Windscribe {#set-up-windscribe}

[Oficjalna strona](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **Windscribe**.

1. Wprowadź **Username** i **Password**, a następnie kliknij **Save and Continue**. Zostaną wygenerowane pliki konfiguracyjne dla każdego serwera.

    ![windscribe login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. Wybierz serwery.

    Wybierz serwery, z którymi chcesz się połączyć, i kliknij **Apply**.

    ![windscribe select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    Zostanie wyświetlona lista plików konfiguracyjnych odpowiadających wybranym serwerom.

    ![windscribe config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![windscribe start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![windscribe connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

4. Aktualizacja serwerów.

    Możesz kliknąć **Update Servers**, aby pobrać najnowszą listę dostępnych serwerów, unikając błędów połączenia spowodowanych konserwacją lub wyłączeniem serwerów.

    ![windscribe update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. Odśwież.

    Jeśli nie możesz połączyć się z serwerem VPN, kliknij **Refresh**, aby zaktualizować klucz publiczny.

    ![windscribe refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. Usuwanie konfiguracji

    Kliknij koło zębate po prawej stronie i wybierz **Delete Configurations**. Zaznacz wybrane lub wszystkie pliki konfiguracyjne i kliknij **Delete**.

    ![windscribe delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. Zmiana danych logowania

    Kliknij koło zębate po prawej stronie i wybierz **Modify Authentication Information**. Tutaj możesz zmienić dane logowania.

    ![windscribe edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. Wylogowanie

    Kliknij koło zębate po prawej stronie i wybierz **Logout**. Spowoduje to wylogowanie z konta Windscribe.

    ![windscribe logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## Konfiguracja X-VPN {#set-up-x-vpn}

[Oficjalna strona](https://xvpn.io/){target="_blank"}

**Note**: X-VPN jest zintegrowany z routerami GL.iNet od firmware v4.11.

1. Najpierw uzyskaj token X-VPN na oficjalnej stronie.

    Kliknij [tutaj](https://xvpn.io/login){target="_blank"}, aby zalogować się do konta webowego X-VPN.

    ![xvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    Po zalogowaniu kliknij **Settings** w lewym menu. Znajdź **Login Token** i kliknij **Generate**.

    ![xvpn settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    Strona wygeneruje token ważny przez 15 minut. Skopiuj token do późniejszego użycia.

    ![xvpn generate token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. Następnie kliknij **X-VPN**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    Wprowadź token i kliknij **Save and Continue**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. Wybierz serwery, z którymi chcesz się połączyć, i kliknij **Apply**.

    ![xvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    Następnie pojawi się lista plików konfiguracyjnych odpowiadających wybranym serwerom.

    ![xvpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. Uruchom połączenie.

    Kliknij trzy kropki obok wybranego serwera i wybierz **Start**, aby nawiązać połączenie.

    ![xvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    Po połączeniu obok pliku konfiguracyjnego pojawi się zielona kropka.

    ![xvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    Szczegóły połączenia VPN można także sprawdzić w **VPN Dashboard**, gdzie można tworzyć i zarządzać tunelami VPN oraz politykami.

5. Zaktualizuj serwery.

    Kliknij **Update Servers**, aby pobrać najnowszą dostępną listę serwerów i uniknąć problemów z połączeniem spowodowanych konserwacją lub wyłączeniem serwerów.

    ![xvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. Odnów.

    Po kliknięciu **Go Renew** nastąpi przekierowanie na oficjalną stronę w celu odnowienia subskrypcji.

    ![xvpn renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. Usuń konfiguracje.

    Kliknij ikonę koła zębatego po prawej stronie i wybierz **Delete Configurations**, aby jednym kliknięciem usunąć wybrane lub wszystkie pliki konfiguracyjne.

    ![xvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. Zmień informacje uwierzytelniania.

    Kliknij ikonę koła zębatego po prawej stronie i wybierz **Modify Authentication Information**, aby w razie potrzeby edytować token logowania.

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. Wyloguj się.

    Kliknij ikonę koła zębatego po prawej stronie i wybierz **Logout**, aby w razie potrzeby się wylogować. Spowoduje to usunięcie z routera danych konta, powiązanego klucza publicznego, klucza prywatnego oraz plików konfiguracyjnych. Zachowaj ostrożność.

    ![xvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## Ręczna konfiguracja klienta WireGuard (dla innych dostawców) {#set-up-wireguard-client-manually-for-other-providers}

Jeśli korzystasz z innego dostawcy usług WireGuard, pobierz plik konfiguracyjny z jego strony internetowej, a następnie wykonaj poniższe kroki, aby skonfigurować klienta WireGuard. Jeśli nie wiesz, jak pobrać pliki konfiguracyjne, zapoznaj się z [tym przewodnikiem](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md) lub skontaktuj się z pomocą techniczną dostawcy.

W internetowym panelu administracyjnym przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **WireGuard** w prawym górnym rogu. v4.7 / v4.8: **VPN** -> **WireGuard Client**

1. Kliknij **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. Na lewym pasku bocznym zostanie utworzona grupa.

    ![add a new group](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. Nadaj grupie opisową nazwę (np. azirevpn). Następnie prześlij plik konfiguracyjny (obsługiwane formaty: zip, tar, gz, conf, txt) lub ręcznie wprowadź szczegóły konfiguracji (w formie tekstowej).

    ![set the new group name](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **Prześlij plik konfiguracyjny**.

        Kliknij obszar przesyłania, aby przesłać plik konfiguracyjny WireGuard, a następnie kliknij **Apply**.

        ![upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![after upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **Ręczne dodanie konfiguracji**.

        Kliknij **Manually Add Configuration** u dołu obszaru przesyłania.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        Podaj opisową nazwę i wklej konfigurację w pole tekstowe. Następnie kliknij **Apply**.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Text Mode)</small>

        Jeśli chcesz zweryfikować poszczególne elementy, możesz przełączyć się do trybu Item i sprawdzić szczegóły konfiguracji. Następnie kliknij **Apply**.

        ![add wireguard by item mode](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Item Mode)</small>

4. Kliknij ikonę trzech kropek po prawej stronie, aby uruchomić połączenie.

    ![start the profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    Po nawiązaniu połączenia obok pliku konfiguracyjnego pojawi się zielona kropka.

    Możesz też sprawdzić szczegóły połączenia VPN na stronie **VPN Dashboard**.

## Konfiguracja klienta WireGuard przez aplikację mobilną {#set-up-wireguard-client-via-mobile-app}

Możesz też skonfigurować klienta WireGuard za pomocą [aplikacji mobilnej](https://www.gl-inet.com/app/#download-app-glinet).

Aplikacja mobilna integruje niektórych dostawców usług WireGuard, takich jak AzireVPN, Mullvad VPN, OVPN, StrongVPN i PIA VPN. Możesz łatwo skonfigurować klienta WireGuard, wprowadzając dane logowania do subskrybowanej usługi WireGuard.

Zainstaluj aplikację i postępuj zgodnie z instrukcjami wyświetlanymi na ekranie.

## Konfiguracja serwera WireGuard na routerze GL.iNet {#set-up-wireguard-server-on-glinet-router}

Nie chcesz subskrybować zewnętrznych usług VPN? Możesz zakupić dwa routery GL.iNet – jeden skonfigurować jako serwer WireGuard, a drugi jako klienta WireGuard.

Jest to szczególnie przydatne w scenariuszach, w których dostawca internetu przydziela Twojej sieci domowej publiczny adres IP i chcesz łączyć się z siecią domową przez VPN podczas pobytu poza domem, aby zapewnić bezpieczeństwo i dostęp do zasobów sieci wewnętrznej. Eliminuje to koszty i niedogodności związane z ciągłą subskrypcją komercyjnych usług VPN.

Aby skonfigurować serwer WireGuard, zapoznaj się z dokumentacją [tutaj](wireguard_server.md).

---

WireGuard® jest zarejestrowanym znakiem towarowym Jason A. Donenfeld.

---

Masz pytania? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
