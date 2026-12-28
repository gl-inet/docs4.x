# Podręcznik użytkownika Slate 7 (GL-BE3600) {#slate-7-gl-be3600-user-guide}

## Przegląd produktu {#product-overview}

Slate 7 (GL-BE3600) to pierwszy przenośny router podróżny GL.iNet z dwupasmowym Wi-Fi 7, wyposażony w flagowe technologie Wi-Fi 7, w tym Multi-Link Operation i 4K QAM. Oferuje teoretyczne prędkości dwupasmowe 688 Mb/s (2,4 GHz) i 2882 Mb/s (5 GHz), zapewniając płynne strumieniowanie 8K i wygodną mobilną rozgrywkę. Ekran dotykowy umożliwia szybkie sprawdzanie stanu sieci i intuicyjną obsługę podstawowych funkcji.

Wyposażony w 2 porty Ethernet 2,5G (1 WAN + 1 LAN) oraz 1 port USB 3.0, router spełnia wymagania szybkich połączeń przewodowych i elastycznej rozbudowy pamięci. Obsługuje także zasilanie Type-C PD (5V/3A, 9V/3A, 12V/2.5A) i ma kompaktową, lekką konstrukcję ułatwiającą przenoszenie. Jest preinstalowany z AdGuard Home i kompatybilny z ponad 30 usługami VPN, dzięki czemu zapewnia solidne zabezpieczenia sieci. Łącząc mobilną wygodę z wydajnością klasy profesjonalnej, Slate 7 jest idealnym wyborem do pracy zdalnej i współdzielenia sieci w podróży.

![gl-be3600 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/hardware_info/be3600_interface.jpg){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

- 1 x Slate 7 (GL-BE3600)
- 1 x instrukcja obsługi
- 1 x karta z podziękowaniem
- 1 x kabel Ethernet
- 1 x przewód zasilający
- 1 x amerykański zasilacz
- 3 x przejściówki (wtyczki EU, UK i AU)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/first_time_setup/be3600_unboxing.jpg){class="glboxshadow"}

Poniżej znajdziesz film z rozpakowania Slate 7.

<iframe width="560" height="315" src="https://www.youtube.com/embed/bEuwGm0hQ5k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Ekran dotykowy {#touchscreen}

| Widok na ekranie                    | Opis         |
| :---------------------------------- | :----------- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/booting.png){width="400"} | Uruchamianie |
| ![network](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/network.png){width="400"} | Typy połączeń sieciowych i ich stan<br>**Zielony**: aktywne / połączone<br>**Żółty**: łączenie / nieprawidłowy stan<br>**Biały**: nieaktywne połączenie |
| ![wifi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/wifi-details.png){width="400"} | Szczegóły Wi‑Fi, w tym SSID, hasło, kod QR i przycisk włączania/wyłączania |
| ![vpn](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/vpn_client.png){width="400"} | Stan VPN. Wymaga wstępnej konfiguracji w panelu administracyjnym |
| ![adguard home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/adguard_home.png){width="400"} | AdGuard Home |
| ![tor](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/tor.png){width="400"} | Tor |
| ![traffic statistics](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/traffic_statistics.png){width="400"} | Statystyki ruchu<br>Średnia prędkość całego ruchu przechodzącego przez router, obliczana co 3 sekundy |
| ![system usage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/overview.png){width="400"} | Użycie systemu |
| ![time zone](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/time.png){width="400"} | Strefa czasowa |
| ![system menu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/system_settings.png){width="400"} | Menu systemowe<br>Przesuń od góry do dołu, aby otworzyć menu systemowe |
| ![unlock](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-unlock.png){width="400"} | Dotknij ekranu, aby go wybudzić, a następnie przesuń od lewej do prawej, aby odblokować |
| ![reboot](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-reboot.png){width="400"} | Po kliknięciu „Reboot” przesuń od lewej do prawej, aby potwierdzić |

## Jak skonfigurować Slate 7 {#how-to-set-up-slate-7}

Obejrzyj film instruktażowy lub wykonaj poniższe kroki.

<iframe width="560" height="315" src="https://www.youtube.com/embed/YMHQK8wSQGM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(W tym filmie pokazujemy konfigurację Slate 7 w trybie Repeater. Jeśli chcesz skonfigurować Slate 7 inną metodą połączenia z internetem, skorzystaj z poniższych kroków.)</small>

### 1. Włączenie zasilania {#1-power-on}

Złóż dwuczęściowy zasilacz. Podłącz go do routera i włóż do gniazdka. Router uruchomi się automatycznie.

### 2. Podłączenie urządzenia {#2-connect-device}

Podłącz urządzenie (np. komputer, laptop lub smartfon) do routera za pomocą Wi-Fi lub kabla Ethernet.

- Ethernet

    Podłącz urządzenie do portu LAN routera za pomocą kabla Ethernet.

- Wi-Fi

    Na urządzeniu odszukaj nazwę sieci Wi-Fi routera na liście dostępnych sieci i wpisz hasło, aby połączyć się z siecią. Domyślną nazwę sieci i hasło znajdziesz na etykiecie routera.

### 3. Logowanie do panelu administracyjnego {#3-log-in-to-web-admin-panel}

Otwórz przeglądarkę internetową, wpisz `192.168.8.1` w pasku adresu i zaloguj się. Wybierz język i ustaw hasło administratora, a następnie kliknij **Apply**.

### 4. Konfiguracja internetu {#4-internet-setup}

**Uwaga:** Poniższe instrukcje dotyczą użytkowników konfigurujących router przez panel GL.iNet Web Admin Panel. Jeśli wolisz użyć aplikacji GL.iNet, [pobierz aplikację](https://www.gl-inet.com/app/){target="_blank"} i postępuj zgodnie z instrukcjami wyświetlanymi na ekranie.

Skonfiguruj Slate 7, korzystając z jednej z obsługiwanych metod połączenia z internetem: Ethernet, Repeater, Tethering i Cellular. Jeśli chcesz korzystać z funkcji [Multi-WAN](../../interface_guide/multi-wan.md), skonfiguruj więcej niż jedno połączenie internetowe.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_ethernet.jpg){class="glboxshadow"}
    
    Podłącz port WAN Slate 7 do urządzenia nadrzędnego, np. modemu, za pomocą kabla Ethernet.
    
    Po prawidłowym połączeniu z internetem w sekcji Ethernet na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połącz z internetem przez kabel Ethernet](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_repeater.jpg){class="glboxshadow"}

    1. Na ekranie INTERNET w panelu administracyjnym znajdź sekcję Repeater i kliknij **Connect**.
    2. Wybierz sieć Wi-Fi z listy dostępnych sieci.
    3. Wpisz hasło, a następnie kliknij **Apply**.
    
    Po prawidłowym połączeniu z internetem w sekcji Repeater na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połącz z internetem przez istniejącą sieć Wi-Fi](../../interface_guide/internet_repeater.md).

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_tethering.jpg){class="glboxshadow"}

    1. Podłącz urządzenie mobilne (np. smartfon lub modem USB) do portu USB routera za pomocą kabla USB.
    2. Na urządzeniu mobilnym przejdź do Settings i włącz USB Tethering.
    3. Na ekranie INTERNET w panelu administracyjnym kliknij **Connect** w sekcji Tethering.
    
    Po prawidłowym połączeniu z internetem w sekcji Tethering na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połącz z internetem przez USB tethering](../../interface_guide/internet_tethering.md).

    **Uwaga**: Jeśli połączenie się nie powiedzie, upewnij się, że używasz zasilacza USB PD obsługującego 9V/3A lub 12V/2.5A. Przy zbyt małej mocy port USB może nie zapewnić podłączonemu urządzeniu odpowiedniego zasilania. Następnie powtórz powyższe kroki lub zaloguj się do panelu administracyjnego, aby sprawdzić stan połączenia Tethering.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_cellular.jpg){class="glboxshadow"}

    Podłącz modem USB z obsługą sieci komórkowej do portu USB Slate 7. Ta metoda jest przydatna do udostępniania internetu z modemu USB wszystkim podłączonym urządzeniom.

    Po prawidłowym połączeniu z internetem w sekcji Cellular na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połącz z internetem przez połączenie komórkowe](../../interface_guide/internet_cellular.md).

---

Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego routera Slate 7.

## Internet {#internet}

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem, stan Wi-Fi oraz liczbę podłączonych urządzeń. W zależności od modelu routera pozwala również skonfigurować maksymalnie cztery metody dostępu do Internetu: Ethernet, Repeater, Tethering i Cellular. Kreator Setup Wizard prowadzi przez konfigurację dostępu do Internetu. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## Sieć bezprzewodowa {#wireless}

Po lewej stronie panelu administracyjnego przejdź do **WIRELESS**.

Strona Wireless umożliwia konfigurację MLO Wi-Fi oraz sieci Main Network, Guest Network i IoT Network. Podczas tworzenia sieci MLO Wi-Fi wybierz oba pasma: 2.4 GHz i 5 GHz. W sieciach Main Network, Guest Network i IoT Network możesz konfigurować każde pasmo osobno. Więcej informacji znajdziesz w artykule [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Po lewej stronie panelu administracyjnego przejdź do **MESH**.

Mesh to funkcja oparta na standardzie Wi-Fi EasyMesh™, która rozszerza zasięg Wi-Fi na cały dom i umożliwia płynny roaming. Jeśli masz kilka routerów GL.iNet, ustaw jeden jako router główny, a pozostałe jako węzły mesh, aby zapewnić płynny roaming Wi-Fi w całym domu. Więcej informacji znajdziesz w artykule [Mesh](../../interface_guide/mesh.md).

## Klienci {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Clients wyświetla informacje o podłączonych urządzeniach. Dla każdego klienta pokazuje nazwę, adresy IP i MAC, prędkości pobierania i wysyłania, całkowity ruch oraz umożliwia zablokowanie klienta lub wykonanie innych działań. Więcej informacji znajdziesz w artykule [Clients](../../interface_guide/clients.md).

## Usługi chmurowe {#cloud-services}

Po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account umożliwia łączenie urządzeń i usług chmurowych oraz zarządzanie nimi. Zapewnia łatwy dostęp do GoodCloud i glinet App, dzięki czemu można bezpiecznie i wygodnie zarządzać siecią z dowolnego miejsca i o każdej porze. Więcej informacji znajdziesz w artykule [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zapewnia łatwy i wygodny sposób zdalnego dostępu do routerów GL.iNet oraz zarządzania nimi. Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS to funkcja sieciowa przeznaczona do płynnego zdalnego dostępu i zarządzania urządzeniami. Wykorzystuje protokół AmneziaWG z zaciemnianiem ruchu, aby zmniejszyć prawdopodobieństwo wykrycia i przechwycenia połączeń VPN. GoodPAS umożliwia ustanowienie bezpiecznych połączeń między węzłem Main Node a co najmniej jednym węzłem Client Node. Slate 7 może działać jako Client Node i łączyć się z węzłem Main Node. Po skonfigurowaniu węzła Main Node w sieci domowej urządzenia podłączone do Slate 7 mogą zdalnie uzyskiwać dostęp do tej sieci i kierować przez nią ruch internetowy. Więcej informacji znajdziesz w artykule [GoodPAS](../../interface_guide/goodpas.md).

## VPN {#vpn}

Po lewej stronie panelu administracyjnego przejdź do **VPN**.

VPN (wirtualna sieć prywatna) tworzy bezpieczny, szyfrowany tunel ruchu między urządzeniem a serwerem VPN. Zapewnia dodatkową warstwę prywatności i bezpieczeństwa klientowi VPN oraz umożliwia dostęp do zdalnej sieci po stronie serwera VPN.

Kliknij poniższe karty, aby poznać funkcje VPN w routerach GL.iNet.

=== "VPN Dashboard"

    VPN Dashboard wyświetla szczegóły połączenia VPN, takie jak reguły routingu, podłączony serwer, statystyki ruchu, wirtualny adres IP klienta i dziennik połączeń. Umożliwia również konfigurację ustawień zaawansowanych, takich jak Kill Switch VPN, maskowanie IP i MTU. Więcej informacji znajdziesz w artykule [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    Strona VPN Client Profile upraszcza zarządzanie połączeniami klienta VPN. Umożliwia logowanie do niektórych zintegrowanych usług VPN i łatwe pobieranie ich profili połączeń lub ręczne przesyłanie plików konfiguracyjnych wyeksportowanych z witryny innego dostawcy VPN. Więcej informacji znajdziesz w artykule [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Aby skonfigurować router jako klienta OpenVPN, zobacz [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Aby skonfigurować router jako klienta WireGuard, zobacz [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN to protokół VPN typu open source, który wykorzystuje techniki wirtualnej sieci prywatnej do ustanawiania bezpiecznych połączeń site-to-site lub punkt-punkt. Możesz skonfigurować router jako serwer OpenVPN. Więcej informacji znajdziesz w artykule [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® to prosty, szybki i nowoczesny VPN, który wykorzystuje najnowsze techniki kryptograficzne. Jego celem jest większa szybkość, prostota, lekkość i użyteczność niż IPSec, bez związanej z nim złożoności. Możesz skonfigurować router jako serwer WireGuard. Więcej informacji znajdziesz w artykule [WireGuard Server](../../interface_guide/wireguard_server.md).

## Sieć {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN to funkcja sieciowa pozwalająca skonfigurować router z wieloma połączeniami internetowymi jednocześnie (np. cellular, repeater i ethernet). Jeśli bieżące połączenie internetowe przestanie działać, router automatycznie przełączy się na inne połączenie. Zapewnia to płynny i nieprzerwany dostęp do internetu. Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    Ta strona umożliwia centralną konfigurację i zarządzanie sieciami **Main Network**, **Guest Network**, **IoT Network** oraz niestandardowymi **VLAN Networks**. Możesz tworzyć wiele podsieci i zarządzać nimi, aby izolować różne typy urządzeń lub ruchu. Więcej informacji znajdziesz w artykule [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    Strona Ethernet Port umożliwia sprawdzanie stanu połączenia każdego portu, zarządzanie rolami portów Ethernet (WAN/LAN) oraz wyświetlanie szczegółów, takich jak adres MAC i wynegocjowana prędkość. Możesz również przypisywać porty fizyczne do dowolnych utworzonych podsieci. Więcej informacji znajdziesz w artykule [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

<br>

=== "DNS"

    Strona DNS umożliwia ustawienie niestandardowych serwerów DNS, włączenie ochrony przed atakami DNS rebinding, nadpisanie ustawień DNS wszystkich klientów oraz zezwolenie niestandardowym serwerom DNS na zastąpienie DNS VPN. Możesz korzystać z serwerów DNS automatycznie uzyskanych z urządzeń nadrzędnych lub ręcznie wskazać niestandardowe serwery DNS. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns.md).

=== "IPv6"

    IPv6 (Internet Protocol version 6) to najnowsza wersja protokołu internetowego, zaprojektowana jako następca IPv4. Zapewnia znacznie większą przestrzeń adresową, umożliwiając praktycznie nieograniczoną liczbę unikalnych adresów IP, co jest niezbędne przy stale rosnącej liczbie urządzeń podłączonych do internetu. Więcej informacji znajdziesz w artykule [IPv6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP Snooping to technika optymalizacji sieci stosowana w przełącznikach Ethernet do zarządzania i kontrolowania ruchu multicast. Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

<br>

=== "Network Mode"

    Strona Network Mode umożliwia dostosowanie roli operacyjnej routera do różnych potrzeb wdrożeniowych. Można wybrać tryby przeznaczone do scenariuszy od domowego zasięgu Wi-Fi po firmowe sieci wielołączowe; każdy tryb włącza lub wyłącza określone funkcje routera w celu optymalizacji wydajności. Więcej informacji znajdziesz w artykule [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway rozszerza funkcjonalność routera głównego, oferując m.in. AdGuard Home, szyfrowany DNS i klienta VPN. Więcej informacji znajdziesz w artykule [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "Network Acceleration"

    Akceleracja sieci pozwala zmniejszyć obciążenie procesora i przyspieszyć przekazywanie pakietów. Więcej informacji znajdziesz w artykule [Network Acceleration](../../interface_guide/network_acceleration.md).

## Kontrola ruchu {#flow-control}

Po lewej stronie panelu administracyjnego przejdź do **FLOW CONTROL**.

=== "DPI Engine"

    DPI (Deep Packet Inspection) jest podstawą inteligentnego zarządzania siecią. Eliminuje ograniczenie tradycyjnych routerów, które rozpoznają jedynie adres źródłowy lub docelowy, analizując szczegółowo zawartość pakietów. Porównanie z biblioteką sygnatur pozwala dokładnie identyfikować aplikacje i witryny używane przez użytkowników oraz precyzyjnie klasyfikować i kontrolować ruch.
    
    Funkcja DPI GL.iNet jest zintegrowana z [Netify](https://www.netify.ai/){target="_blank"} i wykorzystuje lekki, wbudowany moduł umożliwiający wydajne wdrożenie. Aktualizowana online baza sygnatur Netify zapewnia niezawodne zarządzanie oraz dokładniejszą i wydajniejszą kontrolę sieci. Więcej informacji znajdziesz w artykule [DPI Engine](../../interface_guide/dpi_engine.md).

=== "Data Statistics"

    Data Statistics to inteligentny panel analizy ruchu, który klasyfikuje i przedstawia wykorzystanie sieci według aplikacji. Pomaga monitorować ruch bieżący i historyczny oraz lepiej kontrolować sieć. Więcej informacji znajdziesz w artykule [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter zapewnia inteligentną ochronę online opartą na klasyfikacji DPI. Automatycznie blokuje szkodliwe lub złośliwe witryny, utrzymując sieć w bezpiecznym stanie. Więcej informacji znajdziesz w artykule [Content Filter](../../interface_guide/content_filter.md).

<br>

=== "QoS"

    QoS (Quality of Service) optymalizuje przydział pasma, nadając priorytet kluczowym działaniom, takim jak rozmowy wideo lub gry, podczas przeciążenia sieci. Zmniejsza opóźnienia i poprawia ogólną wydajność. Funkcja obejmuje ruch klientów lokalnych i ruch tunelu klienta VPN, ale nie ruch odbierany, gdy router działa jako serwer VPN. Więcej informacji znajdziesz w artykule [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) inteligentnie zarządza ruchem sieciowym routera, aby zminimalizować opóźnienia i „bufferbloat”, zapewniając płynniejsze działanie gier i połączeń głosowych. Więcej informacji znajdziesz w artykule [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control umożliwia zarządzanie aktywnością dzieci w Internecie za pomocą elastycznych harmonogramów i ograniczeń treści. Możesz jednym kliknięciem blokować nieodpowiednie aplikacje i witryny lub w razie potrzeby ręcznie wprowadzać domeny. Więcej informacji znajdziesz w artykule [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Bezpieczeństwo {#security}

Po lewej stronie panelu administracyjnego przejdź do **SECURITY**.

=== "Port Forwarding"

    Przekierowanie portów umożliwia zdalnym serwerom i urządzeniom w internecie dostęp do urządzeń w sieci prywatnej. Więcej informacji znajdziesz w artykule [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "ACL"

    ACL (Access Control List) umożliwia tworzenie reguł zarządzania ruchem na podstawie protokołów połączeń, adresów urządzeń i portów. Reguły określają, czy zezwalać na dostęp do sieci, czy go blokować. Jeśli kilka reguł ACL jest ze sobą sprzecznych, system stosuje regułę o wyższym priorytecie. Więcej informacji znajdziesz w artykule [ACL](../../interface_guide/acl.md).

=== "Admin Access"

    Admin Access umożliwia konfigurowanie różnych ustawień zabezpieczeń chroniących sieć i router przed nieuprawnionym dostępem. Strona zawiera następujące opcje:

    * Local Access Control: zarządzanie dostępem do interfejsu routera z urządzeń podłączonych do sieci lokalnej i jego ograniczanie.
    * Remote Access Control: konfiguracja i ograniczanie dostępu do interfejsu routera z lokalizacji zdalnych przez internet, co zwiększa ochronę przed zagrożeniami zewnętrznymi.
    * Open Ports on Router: kontrolowanie, które porty routera są otwarte, aby ograniczyć potencjalne podatności i nieautoryzowany dostęp.

    Więcej informacji znajdziesz w artykule [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Strona NAT Mode umożliwia włączenie albo wyłączenie funkcji Full Cone NAT i SIP ALG. Więcej informacji znajdziesz w artykule [NAT Mode](../../interface_guide/nat_settings.md).

## Aplikacje {#applications}

Po lewej stronie panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Plug-in to komponent oprogramowania, który dodaje określone funkcje do istniejącego programu komputerowego, umożliwiając dostosowanie i rozszerzenie jego możliwości. Więcej informacji znajdziesz w artykule [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatycznie wykrywa i aktualizuje adres IP powiązany z domeną w czasie rzeczywistym. Mapuje nazwę domeny na dynamiczny publiczny adres IP routera, dzięki czemu możesz zdalnie uzyskiwać dostęp do swojej sieci bez statycznego adresu IP. Więcej informacji znajdziesz w artykule [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Pamięć sieciowa to scentralizowane rozwiązanie do przechowywania danych, które pozwala wielu użytkownikom i urządzeniom uzyskiwać dostęp do plików i udostępniać je przez sieć. Więcej informacji znajdziesz w artykule [Network Storage](../../interface_guide/network_storage.md).

<br>

=== "AdGuard Home"

    AdGuard Home to rozwiązanie blokujące reklamy i mechanizmy śledzące w całej sieci, działające jako serwer DNS filtrujący niepożądane treści na wszystkich urządzeniach podłączonych do sieci domowej. Więcej informacji znajdziesz w artykule [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale to usługa VPN, która umożliwia dostęp do urządzeń i aplikacji z dowolnego miejsca. Więcej informacji znajdziesz w artykule [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier to rozwiązanie sieci definiowanej programowo, które umożliwia tworzenie bezpiecznych, wirtualnych sieci przez internet i łączenie urządzeń tak, jakby znajdowały się w tej samej sieci lokalnej. Więcej informacji znajdziesz w artykule [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor, skrót od The Onion Router, to sieć zorientowana na prywatność, umożliwiająca anonimową komunikację w internecie. Kieruje ruch internetowy przez serię serwerów (węzłów) obsługiwanych przez wolontariuszy, aby ukryć lokalizację użytkownika i sposób korzystania z sieci, co utrudnia śledzenie aktywności online. Więcej informacji znajdziesz w artykule [Tor](../../interface_guide/tor.md).

## System {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Overview zapewnia kompleksowy podgląd bieżącego stanu routera i jego parametrów wydajności. Możesz na niej sprawdzić:

    * CPU Average Load: średnie obciążenie procesora routera, co pomaga ocenić wydajność i zidentyfikować potencjalne wąskie gardła.
    * Memory Usage: ilość używanej pamięci routera, co pomaga w zarządzaniu zasobami.
    * LED Control: włączanie i wyłączanie diod LED routera, co pozwala dostosować wizualne wskaźniki urządzenia.
    * Flash Usage: wykorzystanie pamięci flash routera, aby upewnić się, że jest wystarczająco dużo miejsca na firmware i dane konfiguracyjne.
    * Device Info: szczegółowe informacje o systemie routera, w tym czas pracy, hostname, model, architekturę, wersję OpenWrt, wersję jądra, identyfikator urządzenia, adres MAC urządzenia i numer seryjny.
    * External Storage: stan wszelkich zewnętrznych urządzeń pamięci podłączonych do routera, takich jak dyski USB lub karty TF.
    
    Funkcje te zapewniają istotne informacje i narzędzia, które pomagają skutecznie zarządzać pracą routera i ją monitorować. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Admin Password umożliwia zarządzanie hasłem interfejsu administracyjnego routera, aby tylko uprawnieni użytkownicy mogli zmieniać ustawienia. Więcej informacji znajdziesz w artykule [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Strona Upgrade służy do aktualizacji firmware routera do najnowszej wersji, aby zapewnić lepszą wydajność, bezpieczeństwo i nowe funkcje. Dostępne są dwie opcje aktualizacji:

    * Firmware Online Upgrade: automatyczne sprawdzanie dostępności najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Firmware Local Upgrade: ręczne wgranie pliku firmware z komputera, co daje większą kontrolę nad wersją i momentem aktualizacji.

    Opcje te pozwalają utrzymywać router w aktualnym stanie, korzystając z najnowszych usprawnień i poprawek. Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    Strona Scheduled Tasks umożliwia automatyzację różnych funkcji routera według zdefiniowanego harmonogramu, zwiększając wygodę i efektywność. Dostępne funkcje obejmują:

    * LED Display Schedule: ustawienie harmonogramu automatycznego włączania i wyłączania diod LED routera, aby ograniczyć emisję światła w wybranych godzinach.
    * Schedule Reboot: skonfigurowanie automatycznego restartu routera w określonych odstępach czasu, co pomaga utrzymać optymalną wydajność i stabilność.
    * Wi-Fi Status Schedule: ustawienie harmonogramu sterowania pasmami Wi-Fi 5 GHz / 2,4 GHz / MLO, co pozwala lepiej zarządzać dostępnością sieci i zużyciem energii.
    
    Opcje te dają większą kontrolę nad działaniem routera, dzięki czemu można lepiej dopasować go do własnych potrzeb i preferencji. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    Strona Display Management oferuje pełny zestaw funkcji do zarządzania ekranem dotykowym i powiązanymi z nim ustawieniami.
    
    - Function Management: zarządzanie funkcjami wyświetlanymi na ekranie dotykowym, aby dostosować ekran do własnych potrzeb.
    - Lock Screen: dostosowanie ustawień ekranu blokady. Możesz ustawić tapetę i sposób wybudzania wyświetlacza.
    - Brightness: regulacja jasności ekranu dotykowego. Użyj suwaka lub wpisz konkretny poziom (zakres od 1 do 10), aby dopasować jasność do różnych warunków oświetleniowych.
    - Auto Lock: ustawienie opóźnienia automatycznej blokady ekranu przy braku aktywności. Zakres wynosi od 1 do 30 minut.
    - Screen Always On: przełącz tę opcję, aby zdecydować, czy ekran dotykowy ma być stale włączony, czy wyłączać się po okresie bezczynności.
    - Enable Screen Passcode: dodanie dodatkowej warstwy zabezpieczeń przez włączenie kodu dostępu do ekranu dotykowego.

    Więcej informacji znajdziesz w artykule [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie właściwej strefy czasowej routera, dzięki czemu wszystkie zaplanowane zadania, logi i zdarzenia systemowe mają poprawne znaczniki czasu zgodne z Twoim czasem lokalnym. Jest to istotne dla zachowania dokładnych rejestrów i prawidłowego działania konfiguracji zależnych od czasu. Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md).

<br>

=== "Toggle Button Settings"

    Strona Toggle Button Settings umożliwia skonfigurowanie fizycznego przełącznika routera, dzięki czemu możesz przypisać mu określone funkcje w celu szybkiego dostępu i sterowania. Funkcja ta zapewnia wygodne skróty do typowych zadań i ustawień, poprawiając komfort użytkowania oraz upraszczając zarządzanie routerem. Więcej informacji znajdziesz w artykule [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

=== "Reset Firmware"

    Strona Reset Firmware umożliwia przywrócenie bieżącej wersji firmware routera do ustawień domyślnych, usuwając wszystkie niestandardowe konfiguracje. Proces ten przywraca ustawienia domyślne aktualnie zainstalowanej wersji firmware. Może to być przydatne przy rozwiązywaniu uporczywych problemów lub gdy chcesz rozpocząć konfigurację od nowa z domyślnymi ustawieniami bieżącej wersji firmware. Więcej informacji znajdziesz w artykule [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Strona Log zapewnia dostęp do różnych dzienników rejestrujących działania i zdarzenia routera, co pomaga w diagnostyce i monitorowaniu wydajności. Obejmuje ona:

    * System Log: szczegółowe logi zdarzeń i działań na poziomie systemu.
    * Kernel Log: logi związane z działaniem i zdarzeniami jądra.
    * Crash Log: zapisy awarii i błędów systemu, przydatne przy diagnozowaniu krytycznych problemów.
    * Cloud Log: logi interakcji i działań związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log: logi serwera WWW Nginx, jeśli jest używany przez router, zawierające informacje o ruchu WWW i działaniu serwera.
    
    Dodatkowo strona zawiera przycisk Export Log, który pozwala wyeksportować wszystkie zebrane logi do analizy przez wsparcie techniczne. Funkcja ta jest bardzo przydatna przy diagnozowaniu złożonych problemów i uzyskiwaniu profesjonalnej pomocy. Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji przez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom precyzyjne dostrojenie ustawień i funkcji routera poza podstawowymi opcjami interfejsu. Obejmuje to szczegółową konfigurację sieci, ustawienia zapory i inne zaawansowane dostosowania systemowe. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).

## Deklaracja zgodności {#declaration-of-conformity}

Niniejszym GL TECHNOLOGIES (HONG KONG) LIMITED oświadcza, że typ urządzenia radiowego [Dwupasmowy router podróży Wi-Fi 7, GL-BE3600] spełnia zasadnicze wymagania i inne stosowne postanowienia dyrektywy 2014/53/UE. Pełny tekst deklaracji zgodności UE jest dostępny pod następującym adresem internetowym: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
