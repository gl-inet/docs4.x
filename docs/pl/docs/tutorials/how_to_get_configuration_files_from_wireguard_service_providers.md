# Jak pobrać pliki konfiguracyjne od dostawców usług WireGuard {#how-to-get-configuration-files-from-wireguard-service-providers}

??? "AzireVPN"
    ### AzireVPN {#azirevpn}

    [Oficjalna strona](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"}

    1. Przejdź na [oficjalną stronę AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} i zaloguj się, następnie otwórz [generator konfiguracji WireGuard](https://www.azirevpn.com/cfg/wireguard){target="_blank"}

        ![azirevpn wireguard configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/azirevpn/azirevpn_wireguard_generator.png){class="glboxshadow"}

    2. W opcji IP wybierz **IPv4**, a następnie kliknij **Download Configuration**.

        ![azirevpn wireguard configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/azirevpn/azirevpn_wireguard_generator_ip.png){class="glboxshadow"}

    3. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-azirevpn), aby kontynuować.

    4. Możesz również użyć [aplikacji mobilnej](../faq/mobile_app.md), aby skonfigurować AzireVPN.

??? "Hide.me VPN"
    ### Hide.me VPN {#hideme-vpn}

    [Oficjalna strona](https://hide.me/?friend=glinet){target="_blank"}

    Hide.me VPN oferuje prosty sposób korzystania z usługi WireGuard na routerze GL.iNet.

    1. Połącz się z routerem przez [SSH](https://docs.gl-inet.com/router/en/3/tutorials/ssh/){target="_blank"}.

    2. Skopiuj poniższy adres URL instalacyjny, wklej go do terminala i naciśnij Enter. (Kliknięcie prawym przyciskiem myszy wkleja treść.)

        `curl -fsSL https://raw.githubusercontent.com/eventure/hide.client.routers/master/glinet_v4/hidemevpn | sh -s install`

    3. Rozpocznie się instalacja, po czym zostaniesz poproszony o podanie nazwy użytkownika i hasła. Podczas wpisywania lub wklejania hasła terminal nie wyświetla żadnych znaków — po wpisaniu naciśnij Enter.

    4. Po zakończeniu przejdź do panelu administracyjnego w przeglądarce. Zobaczysz, że utworzono grupę Hide.me VPN z gotowymi plikami konfiguracyjnymi. Połącz się tak samo jak z każdym innym plikiem konfiguracyjnym.

    **Uwaga:** Klucz w pliku konfiguracyjnym Hide.me VPN jest generowany na nowo przed każdym połączeniem i traci ważność po rozłączeniu. Skopiowanie tego pliku konfiguracyjnego na inne urządzenie nie umożliwi nawiązania połączenia.

    Źródło: [hide.me VPN for Routers - GitHub](https://github.com/eventure/hide.client.routers){target="_blank"}

??? "Mullvad"
    ### Mullvad {#mullvad}

    [Oficjalna strona](https://mullvad.net/){target="_blank"}

    1. Przejdź na [oficjalną stronę Mullvad](https://mullvad.net/){target="_blank"} i zaloguj się, następnie otwórz [generator plików konfiguracyjnych WireGuard](https://mullvad.net/en/account/#/wireguard-config){target="_blank"}

    2. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-mullvad), aby kontynuować.
    3. Możesz też użyć [aplikacji mobilnej](../faq/mobile_app.md), aby skonfigurować Mullvad.

??? "PIA (Private Internet Access)"
    ### PIA (Private Internet Access) {#pia-private-internet-access}

    [Oficjalna strona](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

    Nie można pobrać konfiguracji WireGuard z tej strony internetowej, dlatego użyj [aplikacji mobilnej](../faq/mobile_app.md), aby skonfigurować PIA VPN.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/Fc7NTdQ9QFo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

??? "PureVPN"
    ### PureVPN {#purevpn}

    [Oficjalna strona](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

    Skorzystaj z [tego przewodnika](https://support.purevpn.com/router/how-to-setup-purevpn-on-glinet-router){target="_blank"} lub z poniższych kroków, aby ręcznie uzyskać plik konfiguracyjny PureVPN.

    1. Zaloguj się na swoje konto w [PureVPN Member Area](https://my.puremember.com/){target="_blank"}. Po zalogowaniu kliknij **Manual Configuration** w menu po lewej stronie.

        ![purevpn manual1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-1.png){class="glboxshadow"}

    2. Wybierz docelowe miasto i kliknij **Download** po prawej stronie.

        ![purevpn manual2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-2.png){class="glboxshadow"}

    3. W wyskakującym oknie wybierz **WireGuard** jako protokół.

        ![purevpn manual3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-3.png){class="glboxshadow"}

    4. Wybierz **Linux** jako typ urządzenia, a następnie kliknij **Generate Configuration**. Plik konfiguracyjny zostanie pobrany na urządzenie lokalne.

        ![purevpn manual4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/purevpn/purevpn-manual-4.png){class="glboxshadow"}

        **Uwaga**: Konfiguracja WireGuard wygasa po 30 minutach. Aktywuj połączenie w okresie ważności. W przeciwnym razie trzeba wygenerować nową.

    5. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers), aby dokończyć konfigurację.

    Źródło: [How to set up PureVPN on GL.iNet router](https://support.purevpn.com/router/how-to-setup-purevpn-on-glinet-router){target="_blank"}

??? "Surfshark"
    ### Surfshark {#surfshark}

    [Oficjalna strona](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

    1. Jeśli korzystasz z [Surfshark](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}, zaloguj się, a następnie przejdź na [tę stronę](https://my.surfshark.com/vpn/manual-setup/router){target="_blank"}, kliknij **Router** i wybierz **WireGuard**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_1.png){class="glboxshadow"}

    2. W następnym oknie wybierz **I don't have a key pair**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_2.png){class="glboxshadow"}

    3. Wybierz **Generate a new key pair**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_3.png){class="glboxshadow"}

    4. Gdy para kluczy zostanie wygenerowana, wybierz **Choose a location**.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_4.png){class="glboxshadow"}

    5. Na koniec wybierz lokalizację, którą chcesz skonfigurować, i kliknij przycisk **download** obok tej lokalizacji. Dzięki temu pobierzesz pliki konfiguracyjne.

        ![surfshark wireguard manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/surfshark/surfshark_wireguard_manual_setup_5.png){class="glboxshadow"}

    6. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-surfshark).

??? "Windscribe"
    ### Windscribe {#windscribe}

    [Oficjalna strona](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

    1. Zaloguj się do swojego konta Windscribe [tutaj](https://windscribe.com/login?auth_required){target="_blank"}, a następnie otwórz [WireGuard Config Generator](https://windscribe.com/getconfig/wireguard){target="_blank"}.

    2. Wybierz lokalizację serwera i port, którego chcesz użyć, a następnie kliknij **Download Config**.

        ![windscribe WireGuard Config Generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/windscribe/windscribe_01.jpg){class="glboxshadow"}

    3. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "X-VPN"
    ### X-VPN {#x-vpn}

    [Oficjalna strona](https://xvpn.io/go?aff_id=nk5bu995){target="_blank"}

    X-VPN jest zintegrowany z routerami GL.iNet od firmware v4.11.

    Jeśli router korzysta z firmware v4.11 lub nowszego, możesz zalogować się do X-VPN bezpośrednio w panelu administracyjnym GL.iNet za pomocą tokenu logowania. Szczegóły znajdziesz [tutaj](../interface_guide/wireguard_client.md#set-up-x-vpn).

    Jeśli router korzysta z firmware starszego niż v4.11 lub chcesz ręcznie pobrać plik konfiguracyjny X-VPN, wykonaj poniższe kroki.

    1. [Zaloguj się](https://xvpn.io/login){target="_blank"} do X-VPN, a następnie przejdź do **VPN** -> **VPN on Router**.

        ![xvpn wg config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn1.png){class="glboxshadow"}

    2. Po prawej stronie znajdź **Step 1** i wybierz **WireGuard** jako protokół.

        ![xvpn wg config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn2.png){class="glboxshadow"}

    3. W **Step 2** wybierz preferowane **Region** i **State/City**, a następnie kliknij przycisk **Search**.

        ![xvpn wg config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/xvpn/xvpn3.png){class="glboxshadow"}

    4. W wynikach wyszukiwania kliknij przycisk pobierania, aby pobrać plik konfiguracyjny dla wybranego serwera.

    Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "AirVPN"
    ### AirVPN {#airvpn}

    [Oficjalna strona](https://airvpn.org/?referred_by=402389){target="_blank"}

    1. Jeśli korzystasz z [AirVPN](https://airvpn.org/?referred_by=402389){target="_blank"}, zaloguj się na ich stronie internetowej, przejdź do [Client Area](https://airvpn.org/client/){target="_blank"} i kliknij [Config Generator](https://airvpn.org/generator/){target="_blank"}.

        ![airvpn configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_config_generator.png){class="glboxshadow" width="400"}

    2. Na stronie Config Generator w sekcji Protocols wybierz WireGuard.

        ![airvpn protocols](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_protocols.png){class="glboxshadow" width="600"}

    3. Wybierz serwer, przewiń stronę do końca i kliknij przycisk **Generate**. Spowoduje to pobranie pliku konfiguracyjnego.

        ![airvpn select server](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/airvpn/airvpn_select_server.png){class="glboxshadow" width="600"}

    4. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "Amnezia"
    ### Amnezia {#amnezia}

    [Oficjalna strona](https://amnezia.org/){target="_blank"}

    Aby skonfigurować Amnezia VPN na routerze GL.iNet, router musi obsługiwać protokół AmneziaWG. Sprawdź, czy urządzenie korzysta z firmware v4.9 lub nowszego, a następnie wykonaj poniższe kroki.

    1. Zaloguj się do [panelu Amnezia Premium](https://cp.amnezia.org/en/login){target="_blank"} przy użyciu aktywnego klucza subskrypcji (**Subscription Key**).

        ![amnezia1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia1.png){class="glboxshadow"}

    2. W panelu Amnezia przejdź do **Connection Assets** -> **Configuration Files**. Kliknij **Open** po prawej stronie.

        ![amnezia2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia2.png){class="glboxshadow"}

    3. Wybierz kraj, w którym znajduje się serwer VPN, a następnie kliknij przycisk pobierania po prawej stronie.

        ![amnezia3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia3.png){class="glboxshadow"}

    4. W wyskakującym oknie wybierz kraj, z którego się łączysz, i kliknij **Yes**, aby pobrać odpowiedni plik konfiguracyjny na urządzenie.

        ![amnezia4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/amnezia/amnazia4.png){class="glboxshadow"}

    5. Postępuj zgodnie z [przewodnikiem ręcznej konfiguracji klienta WireGuard](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) aby przesłać plik konfiguracyjny i nawiązać połączenie.

??? "Astrill"
    ### Astrill {#astrill}

    [Oficjalna strona](https://www.astrill.com/a/dik2masnw6ig){target="_blank"}

    Jeśli korzystasz z [Astrill](https://www.astrill.com/a/dik2masnw6ig){target="_blank"}, zaloguj się, a następnie otwórz [tę stronę](https://www.astrill.com/member-zone/tools/wireguard-configuration){target="_blank"}, aby wygenerować konfiguracje WireGuard.

    Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "IVPN"
    ### IVPN {#ivpn}

    [Oficjalna strona](https://www.ivpn.net/){target="_blank"}

    Jeśli korzystasz z [IVPN](https://www.ivpn.net/){target="_blank"}, musisz wygenerować konfigurację WireGuard ręcznie. Postępuj zgodnie z przewodnikiem odpowiednim dla swojego systemu operacyjnego.

    [Windows](https://www.ivpn.net/setup/windows-10-wireguard/){target="_blank"}, [macOS](https://www.ivpn.net/setup/macos-wireguard/){target="_blank"}, [Linux](https://www.ivpn.net/setup/linux-wireguard/){target="_blank"}

    Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "NVPN"
    ### NVPN {#nvpn}

    [Oficjalna strona](https://www.nvpn.net/){target="_blank"}

    Postępuj zgodnie z przewodnikiem [tutaj](https://support.nvpn.net/Knowledgebase/Article/View/428/0/how-to-use-our-wireguard#windows){target="_blank"}, aby utworzyć konfigurację.

    Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "OVPN"
    ### OVPN {#ovpn}

    [Oficjalna strona](https://www.ovpn.com/en?ref=glinet){target="_blank"}

    1. Zaloguj się na [www.ovpn.com](https://www.ovpn.com/en?ref=glinet){target="_blank"} i znajdź poniższe menu, aby uzyskać pliki konfiguracyjne WireGuard.

        ![ovpn dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/get_wireguard_configuration_files.jpg){class="glboxshadow"}

    2. Kliknij **Generate WireGuard keys**, wybierz serwer, którego chcesz użyć, a następnie pobierz konfigurację.

        ![ovpn generate wireguard keys](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/download_wireguard_configuration_files.jpg){class="glboxshadow"}

    3. Otwórz konfigurację w edytorze tekstu i skopiuj jej zawartość.

        Konfiguracja może zawierać adres IPv6. Aby uniknąć problemów ze zgodnością i łącznością, otwórz plik .conf i usuń adres IPv6. Zaznaczony poniżej fragment to ustawienia IPv6.

        ![remove wireguard ipv6 content](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/ovpn/remove_wireguard_ipv6_content.jpg){class="glboxshadow"}
    
    4. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

    5. Możesz też użyć [aplikacji mobilnej](../faq/mobile_app.md), aby skonfigurować OVPN.

??? "PrivateVPN"
    ### PrivateVPN {#privatevpn}

    [Oficjalna strona](https://affiliate.privatevpn.com/scripts/click.php?a_aid=5e3a511658bc3){target="_blank"}

    1. Zaloguj się, a następnie przejdź do [Control panel](https://privatevpn.com/control-panel){target="_blank"}.
    
        ![PrivateVPN Control panel](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_1.jpg){class="glboxshadow"}
    
    2. Wybierz serwer.
    
        ![select a server](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_2.jpg){class="glboxshadow"}
    
    3. Kliknij **GENERATE CONFIG**, a następnie skopiuj konfigurację.
    
        ![generate config](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privatevpn/privatevpn_wireguard_3.jpg){class="glboxshadow"}

    4. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "PrivadoVPN"
    ### PrivadoVPN {#privadovpn}

    [Oficjalna strona](https://privadovpn.com/#a_aid=GLINET){target="_blank"}

    Wejdź na stronę PrivadoVPN i zaloguj się.

    Na pulpicie znajdź sekcję Manual Configuration i kliknij WireGuard. Wybierz serwer, z którym chcesz się połączyć, a następnie kliknij Download Configuration.

    ![privadovpn wireguard manual configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privadovpn/privadovpn_wireguard_manual_configuration.png){class="glboxshadow"}

    ![privadovpn wireguard manual configuration download](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/privadovpn/privadovpn_wireguard_manual_configuration_download.png){class="glboxshadow"}

    Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "Proton VPN"
    ### Proton VPN {#proton-vpn}

    [Oficjalna strona](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"}

    Jeśli korzystasz z [Proton VPN](https://go.getproton.me/aff_c?offer_id=26&aff_id=1612){target="_blank"}, skorzystaj z przewodnika [tutaj](https://protonvpn.com/support/wireguard-configurations/){target="_blank"}, aby wygenerować plik konfiguracyjny WireGuard.

    Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "SpiderVPN"
    ### SpiderVPN {#spidervpn}

    [Oficjalna strona](https://spidervpn.org/#a_aid=5ddfa0372e7ff){target="_blank"}

    1. Zaloguj się na [www.spidervpn.org](https://spidervpn.org/#a_aid=5ddfa0372e7ff), znajdź sekcję pobierania konfiguracji VPN i wykonaj opisane tam kroki, aby uzyskać konfigurację.

        ![get spider vpn configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/spidervpn/spidervpn_config_1.jpg){class="glboxshadow"}

    2. Pobierz konfigurację VPN.

        ![download spider vpn configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/spidervpn/spidervpn_config_2.jpg){class="glboxshadow"}

    3. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "StarVPN"
    ### StarVPN {#starvpn}

    [Oficjalna strona](https://www.starvpn.com/dashboard/aff.php?aff=91){target="_blank"}

    1. **Zarejestruj konto w StarVPN**

        Przejdź do opcji [pricing plan](https://www.starvpn.com/#pricing){target="_blank"} i wybierz plan VPN odpowiadający Twoim potrzebom. Konto możesz założyć podczas płatności albo bezpośrednio [tutaj](https://www.starvpn.com/dashboard/register.php){target="_blank"}.

    2. **Pobierz konfigurację WireGuard**

        Zaloguj się do panelu klienta StarVPN [dashboard](https://www.starvpn.com/dashboard){target="_blank"}. Kliknij **WireGuard Config**, aby pobrać plik konfiguracyjny. Każdy slot zawiera unikalny plik konfiguracyjny WireGuard.

        ![starvpn wireguard config download](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/wgconfigdl.png){class="glboxshadow"}

        **Wskazówka:** Jeśli chcesz używać technik zaciemniania AmneziaWG, kliknij **AmneziaWG Config**, aby pobrać plik konfiguracyjny. Każdy slot zawiera unikalny plik konfiguracyjny AmneziaWG.
    
        ![starvpn amneziawg config download](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/amneziawgdl.png){class="glboxshadow"}

    3. **Edytuj plik konfiguracyjny (opcjonalnie)**
    
        Konfiguracja może zawierać adres IPv6. Aby uniknąć problemów ze zgodnością i łącznością, otwórz plik .conf i usuń adres IPv6, jak pokazano poniżej.

        ![startvpn wireguard configuration remove ipv6 content](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/starvpn/remove_ipv6.jpg){class="glboxshadow"}

    4. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers), aby przesłać plik konfiguracyjny do routera GL.iNet.

    Odnośniki:
    
    - [WireGuard VPN Setup with StarVPN on GL.iNet Router](https://www.starvpn.com/wireguard-setup-on-gl-inet-router/){target="_blank"}
    - [AmneziaWG VPN Setup with StarVPN](https://www.starvpn.com/amnezia-vpn-setup-with-starvpn){target="_blank"}

??? "StrongVPN"
    ### StrongVPN {#strongvpn}

    [Oficjalna strona](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"}

    1. Jeśli korzystasz z [StrongVPN](https://strongvpn.com/?tr_aid=5ac44bd241ca7){target="_blank"}, zaloguj się na [https://wg.strongvpn.com](https://wg.strongvpn.com){target="_blank"}.
    
    2. Wybierz lokalizację z listy rozwijanej, kliknij **GENERATE**, a następnie otwórz pobrany plik tekstowy.
    
        ![strongvpn wireguard configuration generator](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/strongvpn/strongvpn_wireguard_configuration_generator.png){class="glboxshadow"}
    
    3. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

    4. Możesz też użyć [aplikacji mobilnej](../faq/mobile_app.md), aby skonfigurować StrongVPN.

??? "TRUST.ZONE"
    ### TRUST.ZONE {#trustzone}

    [Oficjalna strona](https://trustzonevpn.info/r.php?RID=B-byr1v-MDAxNzE3NjgxMjM4){target="_blank"}

    1. Wejdź na [https://trust.zone/setup](https://trust.zone/setup) i zaloguj się.
    
    2. Przewiń do sekcji WireGuard, wybierz żądany port, a następnie pobierz konfigurację wybranego serwera lub plik ZIP ze wszystkimi konfiguracjami.

    3. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "VPN.AC"
    ### VPN.AC {#vpnac}

    [Oficjalna strona](https://vpn.ac/aff.php?aff=1424){target="_blank"}

    1. Jeśli korzystasz z [VPN.AC](https://vpn.ac/aff.php?aff=1424){target="_blank"}, zaloguj się do panelu sterowania i znajdź WireGuard Manager w menu „Services”.
    
        ![VPN.AC WireGuard Manager](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnac/vpn.ac_wireguard_manager.jpg){class="glboxshadow"}
    
    2. Utwórz konfigurację i pobierz ją.
    
        ![VPN.AC create wireguard profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnac/vpn.ac_create_wireguard_profiles.jpg){class="glboxshadow"}

    3. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

??? "VPN Safe"
    ### VPN Safe {#vpn-safe}

    [Oficjalna strona](https://secure.vpnsafe.net/aff.php?aff=6){target="_blank"}

    1. Zaloguj się do **VPN Safe Dashboard** i kliknij aktywną usługę VPN.

        ![vpnsafe1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe1.jpg){class="glboxshadow"}

    2. W szczegółach produktu przewiń w dół do **WireGuard Configuration**.

        ![vpnsafe2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe2.jpg){class="glboxshadow"}

    3. Konfiguracje WireGuard VPN Safe można pobrać na dwa sposoby, zależnie od liczby potrzebnych konfiguracji:

        - Aby pobrać pojedynczą konfigurację, wybierz z listy rozwijanej serwer, z którym chcesz się połączyć, a następnie kliknij **Download Config**. Możesz też zeskanować kod QR po prawej stronie w aplikacji WireGuard, aby szybko się połączyć.

            ![vpnsafe3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe3.jpg){class="glboxshadow"}

            ![vpnsafe4](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe4.jpg){class="glboxshadow"}

        - Aby pobrać wszystkie konfiguracje, kliknij **Download All**, aby uzyskać archiwum ZIP. Rozpakuj je, aby uzyskać wszystkie dostępne pliki konfiguracyjne.

            ![vpnsafe5](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnsafe/vpnsafe5.jpg){class="glboxshadow"}

    4. Następnie skorzystaj z [tego przewodnika](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers), aby kontynuować.

    Źródło: [How to Add a VPN Safe WireGuard Config to a GL.iNet Router](https://www.youtube.com/watch?v=W-ycLZPeygA&list=PLY3TuHSEidyQ&index=12){target="_blank"}

??? "VPNUK"
    ### VPNUK {#vpnuk}

    [Oficjalna strona](https://www.vpnuk.net/){target="_blank"}

    1. Zaloguj się do [WireGuard Config Manager](https://clientcp.vpnuk.info/vpnuk/clients/wireguard_v2.php){target="_blank"} przy użyciu nazwy użytkownika i hasła do aktywnego konta VPNUK.

        ![vpnuk1](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk1.png){class="glboxshadow"}

    2. Kliknij **Add New Config** u dołu, aby wygenerować plik konfiguracyjny WireGuard®.

        ![vpnuk2](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk2.png){class="glboxshadow"}

    3. System pobierze plik konfiguracyjny WireGuard® z serwera VPNUK. Aby pobrać plik na urządzenie, kliknij **Download** po prawej stronie. Jeśli chcesz nawiązać połączenie w aplikacji WireGuard, kliknij **QR** i zeskanuj kod w aplikacji.

        ![vpnuk3](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnuk/vpnuk3.png){class="glboxshadow"}

    4. Postępuj zgodnie z [przewodnikiem ręcznej konfiguracji klienta WireGuard](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers) aby przesłać plik konfiguracyjny i nawiązać połączenie.

    Zobacz także [Konfiguracja WireGuard® usługi VPNUK na routerach GL.iNet](https://www.vpnuk.net/setup-wireguard-vpn-on-glinet-routers/){target="_blank"}

??? "VPN Unlimited(KeepSolid)"
    ### VPN Unlimited(KeepSolid) {#vpn-unlimitedkeepsolid}

    [Oficjalna strona](https://www.vpnunlimited.com/){target="_blank"}

    1. Jeśli korzystasz z [VPN Unlimited](https://www.vpnunlimited.com/){target="_blank"}, zaloguj się do [User Office](https://my.keepsolid.com/){target="_blank"} > wybierz aplikację VPN Unlimited® > kliknij **Manage**.
    
        ![vpn unlimited setup on gl.inet router](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/01.jpg){class="glboxshadow"}
    
    2. Kliknij pole pod **Device** i wybierz **Manually create a new device…** > ustaw własną nazwę, na przykład WireGuard > wybierz odpowiednią lokalizację w polu **Server** > wybierz z listy rozwijanej protokół **WireGuard**® > kliknij **Generate**.
    
        ![vpn unlimited setup on gl.inet router](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/02.jpg){class="glboxshadow"}
    
    3. Parametry konfiguracji pojawią się poniżej w formacie tekstowym.
    
        ![vpn unlimited setup on gl.inet router](https://static.gl-inet.com/docs/router/en/4/tutorials/get_wg_configs/vpnunlimited/03.jpg){class="glboxshadow"}

        Złóż konfigurację według poniższego wzoru.

        <p>
        [Interface]<br>
        PrivateKey = <i>wklej PrivateKey z panelu User Office</i><br>
        ListenPort = <i>wklej wartość portu nasłuchu (ListenPort)</i><br>
        Address = <i>wklej informacje z pola Address</i><br>
        DNS = <i>wklej dane DNS z panelu User Office</i><br>
        <br>
        [Peer]<br>
        PublicKey = <i>wklej PublicKey z panelu User Office</i><br>
        PresharedKey = <i>wklej wartość PresharedKey</i><br>
        AllowedIPs = <i>wklej wartość AllowedIPs</i><br>
        Endpoint = <i>wklej informacje z pola Endpoint</i><br>
        </p>

    4. Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).
 
    Źródło: [How to Configure WireGuard Client on GLiNet Router](https://www.vpnunlimited.com/help/manuals/wireguard-setup-on-glinet-router){target="_blank"}

??? "12VPX"
    ### 12VPX {#12vpx}

    [Oficjalna strona](https://12vpx.com/?aff=1174){target="_blank"}

    Jeśli korzystasz z [12VPX](https://12vpx.com/?aff=1174){target="_blank"}, zaloguj się i otwórz [tę stronę](https://12vpx.com/setup/wireguard){target="_blank"}, gdzie zobaczysz konfiguracje wszystkich serwerów.

    Następnie postępuj zgodnie z [tym przewodnikiem](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers).

---

Masz jeszcze pytania? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
