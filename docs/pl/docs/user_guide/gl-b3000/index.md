# Podręcznik użytkownika Marble (GL-B3000) {#marble-gl-b3000-user-guide}

## Przegląd produktu {#product-overview}

Router Marble (GL-B3000) to wyjątkowe urządzenie zaprojektowane w formie ramki na zdjęcie, dzięki czemu może eksponować ulubioną grafikę i jednocześnie stanowić ozdobę wnętrza. Oprócz atrakcyjnego wyglądu Marble (GL-B3000) zapewnia wysoką wydajność dzięki Wi-Fi 6 i obsłudze funkcji VPN.

![gl-b3000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/hardware_info/b3000_interface.png){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

- 1 x Marble (GL-B3000)
- 1 x instrukcja obsługi
- 1 x karta z podziękowaniem
- 1 x kabel Ethernet
- 1 x zestaw do montażu ściennego
- 1 x podkładka samoprzylepna
- 1 x podstawka pod router
- 1 x ramka na zdjęcie (opcjonalnie)
- 1 x zasilacz
- 1 x przejściówka (zależnie od kraju dostawy)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/first_time_setup/b3000_unboxing.jpg){class="glboxshadow"}

## Jak skonfigurować Marble {#how-to-set-up-marble}

Obejrzyj filmy dotyczące montażu i konfiguracji lub wykonaj poniższe kroki.

<iframe width="560" height="315" src="https://www.youtube.com/embed/AiIC_HdJfws" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<iframe width="560" height="315" src="https://www.youtube.com/embed/-U2WTVYRkPU" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Włączenie zasilania {#1-power-on}

Złóż dwuczęściowy zasilacz. Podłącz go do routera i włóż do gniazdka. Router uruchomi się automatycznie.

### 2. Podłączenie urządzenia {#2-connect-device}

Podłącz urządzenie (np. komputer, laptop lub smartfon) do routera za pomocą Wi-Fi lub kabla Ethernet.

- Ethernet

    Podłącz urządzenie do portu LAN routera za pomocą kabla Ethernet.

- Wi-Fi

    Na urządzeniu przejdź do Settings -> WLAN, odszukaj nazwę sieci Wi-Fi routera na liście dostępnych sieci i wpisz hasło. (Domyślną nazwę sieci i hasło znajdziesz na etykiecie routera).

### 3. Logowanie do panelu administracyjnego {#3-log-in-to-web-admin-panel}

Otwórz przeglądarkę internetową, wpisz `192.168.8.1` w pasku adresu i zaloguj się. Wybierz język i ustaw hasło administratora, a następnie kliknij **Apply**.

### 4. Konfiguracja internetu {#4-internet-setup}

**Uwaga:** Poniższe instrukcje dotyczą użytkowników konfigurujących router przez panel GL.iNet Web Admin Panel. Jeśli wolisz użyć aplikacji GL.iNet, [pobierz aplikację](https://www.gl-inet.com/app/){target="_blank"} i postępuj zgodnie z instrukcjami wyświetlanymi na ekranie.

Skonfiguruj Marble, korzystając z jednej z obsługiwanych metod połączenia z internetem: Ethernet i Repeater. Jeśli chcesz korzystać z funkcji [Multi-WAN](../../interface_guide/multi-wan.md), skonfiguruj dwa połączenia internetowe.

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/internet/b3000_ethernet.jpg){class="glboxshadow"}
    
    Podłącz kabel Ethernet między portem WAN routera a urządzeniem nadrzędnym, takim jak modem.
    
    Po prawidłowym połączeniu z internetem w sekcji Ethernet na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połącz z internetem przez kabel Ethernet](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-b3000/internet/b3000_repeater.jpg){class="glboxshadow"}

    1. Na stronie INTERNET w panelu administracyjnym znajdź sekcję Repeater i kliknij **Connect**.
    2. Wybierz sieć Wi-Fi z listy dostępnych sieci.
    3. Wpisz hasło sieci, a następnie kliknij **Apply**.
    
    Po prawidłowym połączeniu z internetem w sekcji Repeater na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połącz z internetem przez istniejącą sieć Wi-Fi](../../interface_guide/internet_repeater.md).


Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego routera Marble.

## Internet {#internet}

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem, stan Wi-Fi oraz liczbę podłączonych urządzeń. W zależności od modelu routera pozwala również skonfigurować maksymalnie dwie metody dostępu do Internetu: Ethernet i Repeater. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Po lewej stronie panelu administracyjnego przejdź do **WIRELESS**.

Strona Wireless umożliwia konfigurację ustawień sieci Wi-Fi 5 GHz i 2.4 GHz, w tym włączanie i wyłączanie Wi-Fi, ustawianie mocy nadawania, nazwy Wi-Fi (SSID), trybu zabezpieczeń i hasła Wi-Fi, widoczności SSID, trybu Wi-Fi, szerokości pasma i kanału. Więcej informacji znajdziesz w artykule [Wireless](../../interface_guide/wireless_v4.8.md).

## CLIENTS {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Clients wyświetla informacje o podłączonych urządzeniach. Dla każdego klienta pokazuje nazwę urządzenia, typ połączenia (np. Ethernet lub Wi-Fi), adresy IP i MAC, prędkości pobierania i wysyłania, całkowity ruch oraz umożliwia zablokowanie klienta lub wykonanie innych działań. Więcej informacji znajdziesz w artykule [Clients](../../interface_guide/clients.md).

## VPN {#vpn}

Po lewej stronie panelu administracyjnego przejdź do **VPN**.

VPN (wirtualna sieć prywatna) tworzy bezpieczny, szyfrowany tunel między Twoim urządzeniem a serwerem VPN. Zapewnia dodatkową warstwę prywatności i bezpieczeństwa klientowi VPN oraz umożliwia dostęp do sieci zdalnej po stronie serwera VPN.

OpenVPN to protokół VPN o otwartym kodzie źródłowym, który wykorzystuje techniki wirtualnych sieci prywatnych do nawiązywania bezpiecznych połączeń site-to-site lub punkt-punkt.

WireGuard® to prosty, szybki i nowoczesny VPN wykorzystujący najnowsze rozwiązania kryptograficzne. Jego celem jest zapewnienie większej szybkości, prostoty i użyteczności oraz mniejszego zapotrzebowania na zasoby niż IPSec, bez zbędnych komplikacji.

Kliknij poniższe karty, aby poznać funkcje VPN dostępne na routerach GL.iNet.

=== "VPN Dashboard"

    VPN Dashboard wyświetla szczegóły połączenia VPN, takie jak reguły routingu, połączony serwer, statystyki ruchu, wirtualny adres IP klienta i dziennik połączenia. Umożliwia też konfigurację ustawień zaawansowanych, takich jak wyłącznik awaryjny VPN, maskowanie IP i MTU. Więcej informacji znajdziesz w artykule [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "OpenVPN Client"

    Strona OpenVPN Client umożliwia zalogowanie się do zintegrowanej usługi VPN NordVPN i łatwe pobieranie profili do połączenia VPN. Jeśli korzystasz z innych usług VPN, możesz również ręcznie przesłać pliki konfiguracyjne. Więcej informacji znajdziesz w artykule [OpenVPN Client](../../interface_guide/openvpn_client.md).

=== "OpenVPN Server"

    Strona OpenVPN Server umożliwia skonfigurowanie routera jako serwera OpenVPN. Parametry, takie jak adres IP tunelu, protokół transmisji, port nasłuchu czy metoda uwierzytelniania, możesz zmienić bezpośrednio na tej stronie przed wyeksportowaniem pliku konfiguracyjnego, którego klient użyje do połączenia. Więcej informacji znajdziesz w artykule [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Client"

    Strona WireGuard Client umożliwia zalogowanie się do niektórych zintegrowanych usług VPN i łatwe pobieranie profili do połączenia VPN. Jeśli korzystasz z innych usług VPN, możesz również ręcznie przesłać pliki konfiguracyjne. Więcej informacji znajdziesz w artykule [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "WireGuard Server"

    Strona WireGuard Server umożliwia skonfigurowanie routera jako serwera WireGuard. Parametry, takie jak Tunnel IP, Listen Port czy PrivateKey&PublicKey, możesz zmienić bezpośrednio na tej stronie przed wyeksportowaniem pliku konfiguracyjnego, którego klient użyje do połączenia. Więcej informacji znajdziesz w artykule [WireGuard Server](../../interface_guide/wireguard_server.md).

=== "Tor"

    Tor to usługa zorientowana na prywatność, umożliwiająca anonimowe przeglądanie internetu. Aby skonfigurować Tor, skorzystaj z poniższego poradnika:

    * [Jak skonfigurować Tor](../../interface_guide/tor.md)

## Aplikacje {#applications}

Po lewej stronie panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Plug-ins to dodatkowe funkcje rozszerzające możliwości routera. Aby skonfigurować Plug-ins, zapoznaj się z [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatycznie wykrywa i aktualizuje adres IP powiązany z domeną w czasie rzeczywistym. Mapuje nazwę domeny na dynamiczny publiczny adres IP routera, dzięki czemu możesz zdalnie uzyskiwać dostęp do swojej sieci bez statycznego adresu IP. Aby skonfigurować Dynamic DNS, zapoznaj się z [Dynamic DNS](../../interface_guide/ddns.md).

=== "GoodCloud"

    Usługa GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zapewnia łatwy i wygodny sposób zdalnego dostępu do routerów GL.iNet oraz zarządzania nimi. Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

=== "AdGuard Home"

    AdGuard Home to zewnętrzne narzędzie blokujące reklamy i mechanizmy śledzące, co pomaga zwiększyć bezpieczeństwo. Więcej informacji znajdziesz w artykule [AdGuard Home](../../interface_guide/adguardhome.md).


=== "Parental Control"

    Parental Control to zestaw ustawień pomagających zarządzać urządzeniami dzieci i kontrolować sposób ich używania. Obejmuje ograniczanie czasu przed ekranem oraz blokowanie dostępu do określonych treści. Marble oferuje dwie opcje kontroli rodzicielskiej: lokalną wersję opracowaną przez GL.iNet oraz zintegrowaną wersję aplikacji Bark. Więcej informacji znajdziesz w artykule [Parental controls](../../interface_guide/parental_control.md).

=== "ZeroTier"

    ZeroTier to usługa VPN, która umożliwia podłączenie urządzeń do wirtualnej sieci. Aby skonfigurować ZeroTier, zapoznaj się z [ZeroTier](../../interface_guide/zerotier.md).

=== "Tailscale"
   
    Tailscale to usługa VPN, która umożliwia dostęp do urządzeń i aplikacji z dowolnego miejsca. Aby skonfigurować Tailscale, zapoznaj się z [Tailscale](../../interface_guide/tailscale.md).

## Sieć {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Firewall"

    Strona Firewall zapewnia podstawowe ulepszenia bezpieczeństwa sieci. Obejmuje funkcje takie jak Port Forwarding, Open Ports i DMZ. Narzędzia te umożliwiają zarządzanie przepływem ruchu w sieci oraz zwiększają jej bezpieczeństwo.

    * Port Forwarding: przekierowuje określony ruch z internetu do wskazanych urządzeń w sieci, umożliwiając dostęp do usług takich jak serwery gier lub serwery WWW.
    * Open Ports: pozwala monitorować i kontrolować, które porty routera są otwarte, pomagając zapobiegać nieautoryzowanemu dostępowi i potencjalnym zagrożeniom.
    * DMZ (Demilitarized Zone): udostępnia jedno urządzenie w Internecie, przekierowując do niego cały ruch przychodzący.

    Więcej informacji znajdziesz w artykule [Firewall](../../interface_guide/firewall.md).

=== "Multi-WAN"

    Multi-WAN to funkcja sieciowa pozwalająca skonfigurować router z wieloma połączeniami internetowymi jednocześnie (np. Ethernet i Repeater). Jeśli bieżące połączenie internetowe przestanie działać, router automatycznie przełączy się na inne połączenie. Zapewnia to płynny i nieprzerwany dostęp do internetu. Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN (Local Area Network) to sieć łącząca komputery i urządzenia na ograniczonym obszarze geograficznym, takim jak dom lub biuro. Strona LAN umożliwia zarządzanie i konfigurację ustawień sieci lokalnej routera. Dostępne są między innymi następujące funkcje:

    * Router IP Address: zmiana adresu IP routera tak, aby lepiej pasował do konfiguracji sieci.
    * Netmask: ustawienie maski podsieci, która określa wielkość sieci i zakres adresów IP.
    * DHCP: włączenie lub konfiguracja protokołu Dynamic Host Configuration Protocol, który automatycznie przypisuje adresy IP urządzeniom w sieci.
    * Address Reservation: rezerwacja określonych adresów IP dla wybranych urządzeń, aby zawsze otrzymywały ten sam adres z serwera DHCP.

    Więcej informacji znajdziesz w artykule [LAN](../../interface_guide/lan.md).

=== "Guest Network"

    Strona Guest Network umożliwia utworzenie i zarządzanie oddzielną siecią dla gości, zapewniając im dostęp do internetu przy zachowaniu bezpieczeństwa głównej sieci. Dostępne funkcje obejmują:

    * Gateway: ustaw adres IP bramy sieci gościnnej.
    * DHCP: konfigurację protokołu Dynamic Host Configuration Protocol dla sieci gościnnej, który automatycznie przypisuje adresy IP urządzeniom łączącym się z tą siecią.

    Sieć gościnna zapewnia gościom dostęp do internetu i izoluje ich ruch od sieci głównej, aby ograniczyć potencjalny wpływ na jej bezpieczeństwo i wydajność. Więcej informacji znajdziesz w artykule [Guest Network](../../interface_guide/guest_network.md).


=== "DNS"

    Strona DNS oferuje opcje dostosowania ustawień Domain Name System routera, poprawiając bezpieczeństwo i wydajność. Dostępne funkcje obejmują:

    * Encrypted DNS: konfigurację szyfrowanego DNS w celu ochrony danych przeglądania przed monitorowaniem lub manipulacją.
    * Manual DNS: ręczne ustawienie wybranych serwerów DNS, zapewniające większą kontrolę nad zapytaniami DNS i potencjalnie szybsze rozwiązywanie nazw.
    * DNS Proxy: włączenie proxy DNS do kierowania żądań DNS z urządzeń przez wskazany serwer DNS, zapewniającego dodatkową warstwę kontroli nad ruchem DNS.

    Ustawienia te pozwalają zoptymalizować wydajność i bezpieczeństwo DNS zgodnie z własnymi potrzebami. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns.md).

=== "Network Mode"

    Tryb sieciowy określa ustawienia konfiguracji decydujące o sposobie, w jaki urządzenie łączy się z siecią i komunikuje się z innymi urządzeniami. Strona Network Mode umożliwia skonfigurowanie routera do pracy w różnych trybach, zapewniając elastyczność dla różnych potrzeb sieciowych. Dostępne tryby obejmują:

    * Router: praca jako standardowy router zarządzający ruchem między siecią lokalną a internetem oraz zapewniający funkcje takie jak NAT, firewall i DHCP.
    * Access Point: praca jako punkt dostępowy, który rozszerza istniejącą sieć przewodową o łączność bezprzewodową bez routingu ruchu.
    * Extender: praca jako wzmacniacz zasięgu, który zwiększa zasięg istniejącej sieci bezprzewodowej i eliminuje martwe strefy.
    * WDS (Wireless Distribution System): podobnie jak Extender; wybierz WDS, jeśli główny router obsługuje tryb WDS.

    Więcej informacji znajdziesz w artykule [Network Mode](../../interface_guide/network_mode.md).

=== "IPv6"

    IPv6 (Internet Protocol version 6) to najnowsza wersja protokołu internetowego. Strona IPv6 umożliwia konfigurację ustawień IPv6 w sieci. Na tej stronie możesz włączyć IPv6 i wybrać jeden z czterech trybów odpowiednich dla swojej sieci:

    * Native: pobieranie adresu IPv6 bezpośrednio od dostawcy internetu, zapewniające prostą i wydajną natywną łączność IPv6.
    * Passthrough: przepuszczanie ruchu IPv6 przez router do urządzeń w sieci, skutecznie mostkując połączenie bez obsługi routingu IPv6 przez sam router.
    * NAT6: wykorzystanie translacji adresów sieciowych dla IPv6 (NAT6) do translacji między wewnętrznymi i zewnętrznymi adresami IPv6, podobnie jak NAT działa w IPv4.
    * Static IPv6: ręczna konfiguracja statycznego adresu IPv6 routera, zapewniająca stały adres dla stabilnej łączności i łatwiejszego zarządzania usługami sieciowymi.

    Tryby te zapewniają elastyczne opcje konfiguracji IPv6 dostosowane do różnych środowisk sieciowych. Więcej informacji znajdziesz w artykule [IPv6](../../interface_guide/ipv6.md).

=== "MAC Address"

    Strona MAC Address umożliwia podgląd i zarządzanie adresami Media Access Control (MAC) powiązanymi z routerem. Dostępne funkcje obejmują:

    * Factory Default: wyświetlenie domyślnych adresów MAC dla trybów Ethernet i Repeater jako odniesienia do oryginalnych ustawień sprzętowych.
    * Clone: sklonowanie adresu MAC konkretnego urządzenia klienckiego. Jest to szczególnie przydatne w sytuacjach, gdy dostęp do sieci jest ograniczony do wybranych urządzeń.
    * Manual: ręczne podanie niestandardowego adresu MAC routera. Dodatkowo możesz użyć przycisku Random, aby wygenerować losowy adres MAC, co zapewnia większą elastyczność i prywatność.

    Funkcje te umożliwiają skuteczne zarządzanie adresami MAC routera, zapewniając zgodność i elastyczność w różnych środowiskach sieciowych. Więcej informacji znajdziesz w artykule [MAC Address](../../interface_guide/mac_address.md).


=== "Drop-in Gateway"

    Drop-in Gateway rozszerza funkcjonalność routera głównego o funkcje, których może on nie mieć, w tym AdGuard Home, szyfrowany DNS i VPN. Aby skonfigurować Drop-in Gateway, zapoznaj się z [How to set up Drop-in Gateway](../../tutorials/how_to_set_up_drop_in_gateway.md).

=== "IGMP Snooping"

    IGMP Snooping to technika optymalizacji sieci stosowana do zarządzania i kontrolowania ruchu multicast. Strona IGMP Snooping umożliwia konfigurację ustawień optymalizujących zarządzanie ruchem multicast w sieci. IGMP Snooping nasłuchuje pakietów protokołu IGMP i wyodrębnia z nich informacje, tworząc oraz utrzymując tablice przekazywania multicast w warstwie 2. Dzięki temu dane grup multicast są przekazywane tylko do hostów, które dołączyły do danej grupy, co zapobiega kierowaniu niechcianego ruchu multicast do innych hostów.

    Ustawienia te pomagają zoptymalizować wydajność i efektywność sieci, szczególnie w środowiskach z dużą ilością ruchu multicast, takich jak strumieniowanie wideo lub gry online. Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Acceleration"

    Akceleracja sieci pozwala zmniejszyć obciążenie procesora i przyspieszyć przekazywanie pakietów. Strona Network Acceleration umożliwia włączenie tej funkcji w celu poprawy ogólnej wydajności sieci. Należy jednak pamiętać, że włączenie akceleracji sieci może powodować konflikty z niektórymi funkcjami. Więcej informacji znajdziesz w artykule [Network Acceleration](../../interface_guide/network_acceleration.md).

=== "NAT Settings"

    Strona NAT Settings umożliwia konfigurację ustawień translacji adresów sieciowych (NAT) w celu optymalizacji określonych aplikacji i poprawy wydajności sieci. Więcej informacji znajdziesz w artykule [NAT Settings](../../interface_guide/nat_settings.md).

## System {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Overview zapewnia kompleksowy podgląd bieżącego stanu routera i jego parametrów wydajności. Możesz na niej sprawdzić:

    * CPU Average Load: średnie obciążenie procesora routera, co pomaga ocenić wydajność i zidentyfikować potencjalne wąskie gardła.
    * Memory Usage: ilość używanej pamięci routera, co pomaga w zarządzaniu zasobami.
    * Flash Usage: wykorzystanie pamięci flash routera, aby upewnić się, że jest wystarczająco dużo miejsca na firmware i dane konfiguracyjne.
    * System Info: szczegółowe informacje o systemie routera, w tym wersję firmware, czas pracy i stan sieci.
    * LED Control: włączanie i wyłączanie diod LED routera, co pozwala dostosować wizualne wskaźniki urządzenia.
    
    Funkcje te zapewniają istotne informacje i narzędzia, które pomagają skutecznie zarządzać pracą routera i ją monitorować. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Upgrade"

    Strona Upgrade służy do aktualizacji firmware routera do najnowszej wersji, aby zapewnić lepszą wydajność, bezpieczeństwo i nowe funkcje. Dostępne są dwie opcje aktualizacji:

    * Online Upgrade: automatyczne sprawdzanie dostępności najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Local Upgrade: ręczne wgranie pliku firmware z komputera, co daje większą kontrolę nad wersją i momentem aktualizacji.

    Opcje te pozwalają utrzymywać router w aktualnym stanie, korzystając z najnowszych usprawnień i poprawek. Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    Strona Scheduled Tasks umożliwia automatyzację różnych funkcji routera na podstawie zdefiniowanego harmonogramu, zwiększając wygodę i efektywność. Najważniejsze funkcje tej strony obejmują:

    * Harmonogram diod LED: ustaw harmonogram automatycznego włączania i wyłączania diod LED routera, aby ograniczyć emisję światła w określonych godzinach.
    * Zaplanowane ponowne uruchomienie: skonfiguruj router tak, aby uruchamiał się ponownie automatycznie w określonych odstępach czasu, co pomaga utrzymać optymalną wydajność i stabilność.
    * 5GHz Wi-Fi Status Schedule: Utwórz harmonogram włączania lub wyłączania pasma Wi-Fi 5GHz o określonych porach, aby zoptymalizować wykorzystanie sieci i efektywność energetyczną.
    * Harmonogram stanu Wi-Fi 2.4GHz: ustaw harmonogram sterowania pasmem Wi-Fi 2.4GHz, aby lepiej zarządzać dostępnością sieci i zużyciem energii.
    
    Te opcje harmonogramu zapewniają większą kontrolę nad działaniem routera, dzięki czemu może on lepiej odpowiadać Twoim potrzebom i preferencjom. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie właściwej strefy czasowej routera, dzięki czemu wszystkie zaplanowane zadania, logi i zdarzenia systemowe mają poprawne znaczniki czasu zgodne z Twoim czasem lokalnym. Jest to istotne dla zachowania dokładnych rejestrów i prawidłowego działania konfiguracji zależnych od czasu. Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md).


=== "Log"

    Strona Log zapewnia dostęp do różnych dzienników rejestrujących działania i zdarzenia routera, co pomaga w diagnostyce i monitorowaniu wydajności. Obejmuje ona:

    * System Log: szczegółowe logi zdarzeń i działań na poziomie systemu.
    * Kernel Log: logi związane z działaniem i zdarzeniami jądra.
    * Crash Log: zapisy awarii i błędów systemu, przydatne przy diagnozowaniu krytycznych problemów.
    * Cloud Log: logi interakcji i działań związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log: logi serwera WWW Nginx, jeśli jest używany przez router, zawierające informacje o ruchu WWW i działaniu serwera.
    
    Dodatkowo strona zawiera przycisk Export Log, który pozwala wyeksportować wszystkie zebrane logi do analizy przez wsparcie techniczne. Funkcja ta jest bardzo przydatna przy diagnozowaniu złożonych problemów i uzyskiwaniu profesjonalnej pomocy. Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

---

=== "Security"

    Strona Security umożliwia konfigurację różnych ustawień zabezpieczeń w celu ochrony sieci i routera przed nieautoryzowanym dostępem. Obejmuje opcje takie jak:

    * Admin Password: ustawienie lub zmiana hasła do interfejsu administracyjnego routera, aby tylko upoważnieni użytkownicy mogli modyfikować ustawienia.
    * Local Access Control: zarządzanie dostępem do interfejsu routera z urządzeń podłączonych do sieci lokalnej i jego ograniczanie.
    * Remote Access Control: konfiguracja i ograniczanie dostępu do interfejsu routera z lokalizacji zdalnych przez internet, co zwiększa ochronę przed zagrożeniami zewnętrznymi.

    Ustawienia te pomagają utrzymać bezpieczne środowisko sieciowe, chroniąc zarówno router, jak i podłączone urządzenia. Więcej informacji znajdziesz w artykule [Security](../../interface_guide/security.md).

=== "Reset Firmware"

    Strona Reset Firmware umożliwia przywrócenie bieżącej wersji firmware routera do ustawień domyślnych, usuwając wszystkie niestandardowe konfiguracje. Proces ten przywraca ustawienia domyślne aktualnie zainstalowanej wersji firmware. Może to być przydatne przy rozwiązywaniu uporczywych problemów lub gdy chcesz rozpocząć konfigurację od nowa z domyślnymi ustawieniami bieżącej wersji firmware. Więcej informacji znajdziesz w artykule [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji przez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom precyzyjne dostrojenie ustawień i funkcji routera poza podstawowymi opcjami interfejsu. Obejmuje to szczegółową konfigurację sieci, ustawienia zapory i inne zaawansowane dostosowania systemowe. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).
