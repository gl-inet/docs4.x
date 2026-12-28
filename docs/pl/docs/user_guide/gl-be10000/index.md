# Przewodnik użytkownika Slate 7 Pro (GL-BE10000) {#slate-7-pro-gl-be10000-user-guide}

## Przegląd produktu {#product-overview}

Slate 7 Pro (GL-BE10000) to przenośny, trójpasmowy router podróżny Wi‑Fi 7. Jako ulepszona wersja Slate 7 (GL-BE3600) ma większy ekran dotykowy na górze obudowy oraz 1 GB pamięci DDR4 RAM i 512 MB pamięci flash NAND, co zapewnia stabilną pracę i zgodność z wtyczkami. Oferuje wysoką wydajność VPN — do 1100 Mb/s dla WireGuard® i 1000 Mb/s dla OpenVPN-DCO. Dzięki 2 portom Ethernet 2.5G (1 WAN + 1 LAN), 1 portowi USB-C 3.0 i obsłudze zasilania PD zapewnia wygodną i niezawodną łączność w podróży i zastosowaniach mobilnych.

![gl-be10000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/hardware/be10000_interface.png){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

W opakowaniu znajdują się:

- 1 x Slate 7 Pro (GL-BE10000)
- 1 x instrukcja obsługi
- 1 x karta z podziękowaniem
- 1 x kabel Ethernet
- 1 x kabel zasilający
- 1 x zasilacz
- 4 x przejściówki (wtyki US, EU, UK i AU)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/unboxing.png){class="glboxshadow"}

Poniżej możesz obejrzeć film z rozpakowania Slate 7 Pro.

<iframe width="560" height="315" src="https://www.youtube.com/embed/zNxb5gl2tfg" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Ekran dotykowy {#touchscreen}

| Ekran | Opis |
| :---- | :--- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/power_on.png){width="500"} | Uruchamianie |
| ![set admin password](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_admin.png){width="400"} | Ustawienie hasła administratora |
| ![set Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_wifi.png){width="400"} | Konfiguracja Wi-Fi |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/home.png){width="400"} | Ekran główny<br>**Lewa strona**: czas systemowy, prędkość sieci oraz skróty do Wi-Fi, Clients, VPN i innych funkcji.<br>**Prawa strona**: cztery tryby połączenia: Ethernet, Repeater, Tethering i Cellular |
| ![internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/internet.png){width="400"} | Stan sieci<br>**Niebieski**: aktywne / połączono z internetem<br>**Żółty**: łączenie / błąd sieci<br>**Biały**: połączenie nieaktywne |

## Jak skonfigurować Slate 7 Pro {#how-to-set-up-slate-7-pro}

### 1. Włącz zasilanie {#1-power-on}

Złóż dwuczęściowy zasilacz. Podłącz go do routera i do gniazdka. Router uruchomi się automatycznie.

### 2. Podłącz urządzenie {#2-connect-device}

Podłącz urządzenie (np. komputer, laptop lub smartfon) do routera przez Wi-Fi albo Ethernet.

- Ethernet

    Podłącz urządzenie do portu LAN routera za pomocą kabla Ethernet.

- Wi-Fi

    Na urządzeniu znajdź nazwę sieci Wi-Fi routera na liście dostępnych sieci i wprowadź hasło, aby połączyć się z siecią. Domyślna nazwa sieci (SSID) i hasło są wydrukowane na etykiecie routera.

### 3. Zaloguj się do web Admin Panel {#3-log-in-to-web-admin-panel}

Otwórz przeglądarkę internetową, wpisz `192.168.8.1` w pasku adresu i zaloguj się. Wybierz język i ustaw hasło administratora, a następnie kliknij **Apply**.

### 4. Konfiguracja internetu {#4-internet-setup}

Skonfiguruj Slate 7 Pro, używając jednej z obsługiwanych metod połączenia z internetem: Ethernet, Repeater, Tethering albo Cellular. Jeśli chcesz używać funkcji [Multi-WAN](../../interface_guide/multi-wan.md), skonfiguruj więcej niż jedno połączenie internetowe.
=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_ethernet.jpg){class="glboxshadow"}

    1. Podłącz port WAN urządzenia Slate 7 Pro do urządzenia nadrzędnego (np. modemu operatora, przełącznika sieciowego albo gniazda Ethernet w ścianie) za pomocą kabla Ethernet.
    2. Slate 7 Pro automatycznie spróbuje pobrać parametry sieciowe, takie jak adres IP, brama i serwer DNS, aby nawiązać połączenie Ethernet.
    3. Po pomyślnym połączeniu z internetem sekcja Ethernet na ekranie głównym stanie się niebieska (aktywna). Możesz dotknąć pozycji Ethernet na ekranie dotykowym albo zalogować się do web Admin Panel, aby sprawdzić szczegóły połączenia.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_repeater.jpg){class="glboxshadow"}

    1. Dotknij **Repeater** na ekranie dotykowym. Router rozpocznie skanowanie dostępnych sieci Wi‑Fi.
    2. Wybierz sieć Wi‑Fi, której zasięg ma rozszerzać Slate 7 Pro.
    3. Wpisz hasło i dotknij **Apply**.
    4. Po pomyślnym połączeniu z internetem sekcja Repeater na ekranie głównym stanie się niebieska (aktywna). Możesz dotknąć pozycji Repeater na ekranie dotykowym albo zalogować się do web Admin Panel, aby sprawdzić szczegóły połączenia.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_tethering.jpg){class="glboxshadow"}

    1. Podłącz urządzenie mobilne (np. smartfon albo modem USB) do portu USB routera za pomocą kabla USB.
    2. Na urządzeniu mobilnym przejdź do Ustawień i włącz **USB Tethering** albo **Personal Hotspot**. W przypadku iPhone'a stuknij **Trust This Device**, jeśli pojawi się taki komunikat.
    3. Na ekranie dotykowym Slate 7 Pro wybierz **Tethering** i dotknij **Connect**. Router połączy się z Twoim urządzeniem.
    4. Po pomyślnym połączeniu z internetem sekcja Tethering na ekranie głównym stanie się niebieska (aktywna). Możesz dotknąć pozycji Tethering na ekranie dotykowym albo zalogować się do web Admin Panel, aby sprawdzić szczegóły połączenia.

    **Uwaga**: jeśli połączenie się nie powiedzie, upewnij się, że używasz zasilacza USB PD obsługującego 9V/3A lub 12V/2.5A. Niewystarczająca moc może uniemożliwić portowi USB prawidłowe zasilanie podłączonego urządzenia. Następnie powtórz powyższe kroki albo zaloguj się do panelu administracyjnego i sprawdź stan połączenia Tethering.

=== "Cellular"

    ![cellular connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_cellular.jpg){class="glboxshadow"}

    1. Podłącz modem USB sieci komórkowej do portu USB Slate 7 Pro. To przydatne rozwiązanie, jeśli chcesz udostępnić internet z modemu USB wszystkim podłączonym urządzeniom.
    2. Po pomyślnym połączeniu z internetem sekcja Cellular na ekranie głównym stanie się niebieska (aktywna). Możesz dotknąć pozycji Cellular na ekranie dotykowym albo zalogować się do web Admin Panel, aby sprawdzić szczegóły połączenia.

---

Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego routera Slate 7 Pro.

## Internet {#internet}

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem, stan Wi-Fi oraz liczbę podłączonych urządzeń. W zależności od modelu routera pozwala również skonfigurować maksymalnie cztery metody dostępu do Internetu: Ethernet, Repeater, Tethering i Cellular. Kreator Setup Wizard prowadzi przez konfigurację dostępu do Internetu. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Po lewej stronie panelu administracyjnego przejdź do **WIRELESS**.

Strona Wireless umożliwia konfigurację ustawień sieci Wi‑Fi 6 GHz, 5 GHz i 2,4 GHz, w tym włączanie Wi‑Fi, ustawianie mocy TX, określanie nazwy sieci Wi‑Fi (SSID), włączanie losowego BSSID, wybór trybu zabezpieczeń Wi‑Fi i hasła, konfigurację widoczności SSID oraz wybór trybu Wi‑Fi, szerokości pasma i kanału.

Dodatkowo Slate 7 Pro obsługuje MLO Wi‑Fi, czyli Multi-Link Operation, które łączy jednocześnie wiele sieci bezprzewodowych, aby zapewnić większą przepustowość i bardziej niezawodne połączenia. Więcej informacji znajdziesz w artykule [Wireless](../../interface_guide/wireless.md).

## Clients {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Clients wyświetla informacje o podłączonych urządzeniach. Dla każdego klienta pokazuje nazwę, adresy IP i MAC, prędkości pobierania i wysyłania, całkowity ruch oraz umożliwia zablokowanie klienta lub wykonanie innych działań. Więcej informacji znajdziesz w artykule [Clients](../../interface_guide/clients.md).

## Usługi chmurowe {#cloud-services}

Po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zapewnia prosty i wygodny sposób zdalnego dostępu do routerów GL.iNet oraz zarządzania nimi. Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

=== "AstroWarp"

    AstroWarp to zaawansowana funkcja sieciowa zintegrowana z routerami GL.iNet. Umożliwia wygodny zdalny dostęp do sieci domowej bez rejestracji i logowania. Korzysta z protokołu AmneziaWG z wbudowanym maskowaniem ruchu, dzięki czemu połączenie pozostaje stabilne i bezpieczne, dlatego AstroWarp świetnie sprawdza się jako rozwiązanie do niezawodnego zdalnego dostępu z dowolnego miejsca. Użytkownicy mogą skonfigurować sieć AstroWarp bezpośrednio z poziomu panelu administracyjnego routera GL.iNet. Wystarczy sparować routery przy użyciu kodu dostępu, aby bezpiecznie połączyć router podróżny z siecią domową w kilka sekund. Więcej informacji znajdziesz w artykule [AstroWarp](../../interface_guide/astrowarp.md).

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

## Network {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN to funkcja sieciowa, która umożliwia jednoczesne skonfigurowanie routera z wieloma połączeniami internetowymi (np. Cellular, Repeater i Ethernet). Jeśli bieżące połączenie internetowe przestanie działać, router automatycznie przełączy się na inne połączenie internetowe. Zapewnia to płynny i nieprzerwany dostęp do internetu. Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN, czyli Local Area Network, to sieć łącząca komputery i urządzenia na ograniczonym obszarze geograficznym, takim jak dom lub biuro. Umożliwia szybki transfer danych i współdzielenie zasobów, dzięki czemu urządzenia mogą sprawnie komunikować się ze sobą. Więcej informacji znajdziesz w artykule [LAN](../../interface_guide/lan.md).

=== "Guest Network"

    Umożliwia ustawienie podsieci w prywatnych zakresach adresów IPv4 192.168.0.0/16, 172.16.0.0/12 albo 10.0.0.0/8, określenie adresów IP bramy i maski podsieci oraz konfigurację ustawień bezpieczeństwa, takich jak izolacja AP dla sieci gościnnej. Więcej informacji znajdziesz w artykule [Guest Network](../../interface_guide/guest_network.md).

<br>

=== "DNS"

    Strona DNS umożliwia ustawienie niestandardowych serwerów DNS, włączenie ochrony przed atakami DNS rebinding, nadpisanie ustawień DNS wszystkich klientów oraz zezwolenie niestandardowym serwerom DNS na zastąpienie DNS VPN. Możesz korzystać z serwerów DNS automatycznie uzyskanych z urządzeń nadrzędnych lub ręcznie wskazać niestandardowe serwery DNS. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns.md).

=== "Ethernet Port"

    Strona Ethernet Port umożliwia zarządzanie rolą portu Ethernet (WAN/LAN), określenie trybu MAC i adresu MAC interfejsu WAN oraz sprawdzenie wynegocjowanej prędkości portu sieciowego. Więcej informacji znajdziesz w artykule [Ethernet Port](../../interface_guide/ethernet_port.md).

=== "IPv6"

    IPv6, czyli Internet Protocol version 6, to najnowsza wersja protokołu internetowego zaprojektowana jako następca IPv4. Oferuje znacznie większą przestrzeń adresową, co pozwala obsłużyć praktycznie nieograniczoną liczbę unikalnych adresów IP, niezbędną przy stale rosnącej liczbie urządzeń podłączonych do internetu. Więcej informacji znajdziesz w artykule [IPV6](../../interface_guide/ipv6.md).

<br>

=== "IGMP Snooping"

    IGMP snooping to technika optymalizacji sieci stosowana w przełącznikach Ethernet do zarządzania i kontrolowania ruchu multicast. Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Tryb sieciowy określa role i funkcje operacyjne, które router może pełnić w zależności od potrzeb danego wdrożenia sieciowego. Typowe tryby obejmują tryb routera, wzmacniacza sygnału i punktu dostępowego. Więcej informacji znajdziesz w artykule [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway to elastyczna funkcja, która pozwala rozszerzyć możliwości istniejącego routera głównego bez jego wymiany ani ponownej konfiguracji. Ustawiając router GL.iNet jako Drop-in Gateway, możesz dodać do istniejącej infrastruktury sieciowej zaawansowane funkcje, takie jak AdGuard Home, VPN i szyfrowany DNS. Więcej informacji znajdziesz w artykule [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "Network Acceleration"

    Network acceleration może zmniejszyć obciążenie CPU i przyspieszyć przekazywanie pakietów ruchu. Więcej informacji znajdziesz w artykule [Network Acceleration](../../interface_guide/network_acceleration.md).

## Flow Control {#flow-control}

Po lewej stronie panelu administracyjnego przejdź do **FLOW CONTROL**.

=== "DPI Engine"

    DPI (Deep Packet Inspection) to podstawowa funkcja inteligentnego zarządzania siecią. Pozwala przezwyciężyć ograniczenia tradycyjnych routerów, które identyfikują jedynie adresy źródłowe lub docelowe, analizować szczegółowo ładunek pakietów danych oraz dokładnie rozpoznawać aplikacje i strony internetowe odwiedzane przez użytkownika dzięki porównaniu z biblioteką sygnatur, co umożliwia precyzyjną klasyfikację i kontrolę ruchu.

    Zintegrowana z [Netify](https://www.netify.ai/){target="_blank"}, funkcja DPI GL.iNet wykorzystuje lekką wbudowaną wtyczkę, co pozwala na efektywne wdrożenie. Dzięki internetowo aktualizowanej bazie sygnatur Netify zapewnia niezawodne zarządzanie, sprawiając, że kontrola sieci jest dokładniejsza i bardziej efektywna. Więcej informacji znajdziesz w artykule [DPI Engine](../../interface_guide/dpi_engine.md).

=== "Data Statistics"

    Data Statistics oferuje inteligentny pulpit analityczny ruchu, który kategoryzuje i wizualizuje wykorzystanie sieci według aplikacji, pomagając monitorować ruch w czasie rzeczywistym i historyczny, aby lepiej rozumieć oraz kontrolować działanie sieci. Więcej informacji znajdziesz w artykule [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter zapewnia inteligentną ochronę online dzięki klasyfikacji opartej na DPI, automatycznie blokując szkodliwe lub złośliwe strony internetowe, aby utrzymać sieć w czystości i bezpieczeństwie. Więcej informacji znajdziesz w artykule [Content Filter](../../interface_guide/content_filter.md).

<br>

=== "Parental Control"

    Parental Control pomaga zarządzać urządzeniami dzieci i kontrolować ich działanie. Obejmuje ograniczanie czasu spędzanego przed ekranem oraz blokowanie dostępu do określonych treści. Więcej informacji znajdziesz w artykule [Parental Control](../../interface_guide/parental_control.md).

=== "QoS"

    QoS (Quality of Service) optymalizuje przydział przepustowości, nadając priorytet krytycznym aktywnościom (np. połączeniom wideo, grom) podczas przeciążenia sieci, zmniejszając opóźnienia i poprawiając ogólną wydajność sieci. Pamiętaj, że dotyczy to lokalnego ruchu urządzeń klienckich oraz ruchu tunelu klienta VPN, ale nie ruchu odbieranego, gdy router działa jako serwer VPN. Więcej informacji znajdziesz w artykule [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) inteligentnie zarządza ruchem sieciowym routera, aby zminimalizować opóźnienia i „bufferbloat”, zapewniając płynniejsze granie i połączenia głosowe. Więcej informacji znajdziesz w artykule [SQM](../../interface_guide/sqm.md).

## Security {#security}

Po lewej stronie panelu administracyjnego przejdź do **SECURITY**.

=== "Port Forwarding"

    Port forwarding umożliwia zdalnym serwerom i urządzeniom w internecie dostęp do urządzeń w sieci prywatnej. Więcej informacji znajdziesz w artykule [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Admin Access umożliwia konfigurację różnych ustawień bezpieczeństwa w celu ochrony sieci i routera przed nieautoryzowanym dostępem. Ta strona obejmuje następujące opcje:

    * Local Access Control: Zarządzanie dostępem do interfejsu routera z urządzeń podłączonych do sieci lokalnej oraz jego ograniczanie.
    * Remote Access Control: Konfigurowanie i ograniczanie dostępu do interfejsu routera ze zdalnych lokalizacji przez internet, co zwiększa ochronę przed zagrożeniami zewnętrznymi.
    * Open Ports on Router: Kontrola tego, które porty są otwarte na routerze, co ogranicza potencjalne podatności i nieautoryzowany dostęp.

    Więcej informacji znajdziesz w artykule [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Strona NAT Mode umożliwia włączanie lub wyłączanie funkcji Full Cone NAT i SIP ALG (Application Layer Gateway). Więcej informacji znajdziesz w artykule [NAT Mode](../../interface_guide/nat_settings.md).

## Applications {#applications}

Po lewej stronie panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Wtyczka to komponent oprogramowania, który dodaje określone funkcje do istniejącego programu komputerowego, umożliwiając dostosowanie i rozszerzenie jego możliwości. Więcej informacji znajdziesz w artykule [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatycznie wykrywa i aktualizuje w czasie rzeczywistym adres IP powiązany z domeną. Mapuje nazwę domeny na dynamiczny publiczny adres IP routera, dzięki czemu możesz zdalnie uzyskiwać dostęp do swojej sieci bez statycznego adresu IP. Więcej informacji znajdziesz w artykule [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Network storage oznacza scentralizowane rozwiązanie do przechowywania danych, które pozwala wielu użytkownikom i urządzeniom uzyskiwać dostęp do plików oraz udostępniać je przez sieć. Więcej informacji znajdziesz w artykule [Network Storage](../../interface_guide/network_storage.md).

<br>

=== "AdGuard Home"

    AdGuard Home to rozwiązanie do blokowania reklam i elementów śledzących w całej sieci, działające jako serwer DNS filtrujący niepożądane treści na wszystkich urządzeniach podłączonych do sieci domowej. Więcej informacji znajdziesz w artykule [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale to usługa VPN, która umożliwia dostęp do urządzeń i aplikacji z dowolnego miejsca. Więcej informacji znajdziesz w artykule [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier to rozwiązanie typu software-defined networking, które umożliwia tworzenie bezpiecznych, wirtualnych sieci przez internet i łączenie urządzeń tak, jakby znajdowały się w tej samej sieci lokalnej. Więcej informacji znajdziesz w artykule [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor, skrót od The Onion Router, to sieć ukierunkowana na prywatność, umożliwiająca anonimową komunikację przez internet. Przekierowuje ruch internetowy przez serię serwerów (węzłów) obsługiwanych przez wolontariuszy, aby ukryć lokalizację i sposób korzystania użytkownika, co utrudnia śledzenie aktywności online. Więcej informacji znajdziesz w artykule [Tor](../../interface_guide/tor.md).

## System {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Overview zapewnia kompleksowy podgląd bieżącego stanu routera i wskaźników wydajności. Na tej stronie możesz sprawdzić:

    * CPU Average Load: Monitorowanie średniego obciążenia CPU routera, co pomaga ocenić wydajność i wykryć potencjalne wąskie gardła.
    * Memory Usage: Sprawdzenie, jaka część pamięci routera jest wykorzystywana, co ułatwia zarządzanie zasobami.
    * Flash Usage: Wyświetlanie wykorzystania pamięci flash routera, aby upewnić się, że jest wystarczająco dużo miejsca na firmware i dane konfiguracyjne.
    * Device Info: Dostęp do szczegółowych informacji o systemie routera, w tym czasu działania, nazwy hosta, modelu, architektury, wersji OpenWrt, wersji jądra, identyfikatora urządzenia, adresu MAC urządzenia i numeru seryjnego.
    * External Storage: Sprawdzenie stanu zewnętrznych urządzeń pamięci podłączonych do routera, takich jak dyski USB.

    Funkcje te zapewniają najważniejsze informacje i elementy sterowania, pomagając skutecznie zarządzać pracą routera i ją monitorować. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Admin Password umożliwia zarządzanie hasłem interfejsu administracyjnego routera, aby tylko uprawnieni użytkownicy mogli modyfikować ustawienia. Więcej informacji znajdziesz w artykule [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Strona Upgrade służy do aktualizacji firmware routera do najnowszej wersji, aby zapewnić lepszą wydajność, bezpieczeństwo i nowe funkcje. Ta strona oferuje dwie opcje aktualizacji:

    * Firmware Online Upgrade: Automatyczne sprawdzanie dostępności najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Firmware Local Upgrade: Ręczne przesłanie pliku firmware z komputera w celu aktualizacji routera, co daje większą kontrolę nad wersją i czasem aktualizacji.

    Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    Strona Scheduled Tasks umożliwia automatyzację różnych funkcji routera według z góry określonego harmonogramu, zwiększając wygodę i efektywność. Główne funkcje tej strony obejmują:

    * LCD Display Schedule: Ustawienie harmonogramu automatycznego włączania lub wyłączania ekranu LCD routera, co ogranicza emisję światła w określonych porach.
    * Schedule Reboot: Skonfigurowanie automatycznego restartu routera w określonych odstępach czasu, co pomaga utrzymać optymalną wydajność i stabilność.
    * Wi‑Fi Status Schedule: Ustawienie harmonogramu sterowania pasmami Wi‑Fi 6GHz / 5GHz / 2.4GHz / MLO, co umożliwia zarządzanie dostępnością sieci i ograniczenie zużycia energii.

    Te opcje harmonogramu zapewniają większą kontrolę nad działaniem routera i pozwalają dopasować je do konkretnych potrzeb i preferencji. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    Strona Display Management zapewnia pełen zestaw funkcji do zarządzania ekranem dotykowym i powiązanymi ustawieniami.

    ‒ Wallpaper: Dostosowanie tapety i stylu wybudzania ekranu.
    ‒ Brightness: Regulacja jasności ekranu dotykowego. Użyj suwaka albo wpisz konkretną wartość procentową, aby dopasować jasność do różnych warunków oświetleniowych.
    ‒ Auto Lock: Ustawienie czasu, po którym ekran zostanie automatycznie zablokowany przy braku aktywności. Zakres wynosi od 1 do 30 minut.
    ‒ Screen Always On: Włączenie lub wyłączenie opcji, czy ekran dotykowy ma pozostawać stale włączony, czy wyłączać się po okresie bezczynności.
    ‒ Enable Screen Passcode: Ustawienie kodu blokady ekranu dotykowego jako dodatkowej warstwy zabezpieczeń.

    Więcej informacji znajdziesz w artykule [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie prawidłowej strefy czasowej routera, dzięki czemu wszystkie zaplanowane zadania, logi i zdarzenia systemowe są oznaczane zgodnie z czasem lokalnym. To ustawienie ma kluczowe znaczenie dla zachowania dokładnych zapisów i prawidłowego działania konfiguracji zależnych od czasu. Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md).

<br>

=== "Toggle Button Settings"

    Strona Toggle Button Settings umożliwia skonfigurowanie fizycznego przycisku przełączania w routerze, dzięki czemu możesz przypisać mu konkretne funkcje i korzystać z nich szybko oraz wygodnie. To rozwiązanie zapewnia praktyczne skróty do typowych zadań i ustawień, poprawiając komfort użytkowania i upraszczając zarządzanie routerem. Więcej informacji znajdziesz w artykule [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

=== "Reset Firmware"

    Strona Reset Firmware umożliwia przywrócenie bieżącej wersji firmware routera do ustawień domyślnych, usuwając wszystkie niestandardowe konfiguracje. Proces ten przywraca domyślne ustawienia aktualnie zainstalowanej wersji firmware. Może to być przydatne przy rozwiązywaniu uporczywych problemów albo gdy chcesz rozpocząć od nowa z domyślną konfiguracją bieżącego firmware. Więcej informacji znajdziesz w artykule [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Strona Log zapewnia dostęp do różnych dzienników rejestrujących działania i zdarzenia routera, pomagając w rozwiązywaniu problemów i monitorowaniu wydajności. Ta strona obejmuje:

    * System Log: Szczegółowe dzienniki zdarzeń i działań na poziomie systemu.
    * Kernel Log: Dzienniki związane z działaniem jądra systemu i jego zdarzeniami.
    * Crash Log: Rejestry awarii systemu i błędów, przydatne przy diagnozowaniu krytycznych problemów.
    * Cloud Log: Dzienniki interakcji i działań związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log: Dzienniki serwera WWW Nginx, jeśli jest używany przez router, opisujące ruch sieciowy i działanie serwera.

    Dodatkowo strona oferuje przycisk Export Log, który pozwala wyeksportować wszystkie zebrane logi do analizy przez pomoc techniczną. Ta funkcja jest bardzo przydatna przy diagnozowaniu złożonych problemów i uzyskiwaniu profesjonalnego wsparcia. Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji przez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom szczegółowe dostrojenie ustawień i funkcji routera poza podstawowymi opcjami interfejsu. Obejmuje to szczegółową konfigurację sieci, ustawienia zapory i inne zaawansowane dostosowania systemu. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).

## Deklaracja zgodności {#declaration-of-conformity}

Niniejszym GL TECHNOLOGIES (HONG KONG) LIMITED oświadcza, że typ urządzenia radiowego [BE10000 Wi-Fi 7 Router, GL-BE10000] jest zgodny z zasadniczymi wymaganiami i innymi stosownymi postanowieniami dyrektywy 2014/53/UE. Pełny tekst deklaracji zgodności UE jest dostępny pod następującym adresem internetowym: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
