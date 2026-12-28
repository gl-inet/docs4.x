# Przewodnik użytkownika Beryl 7 (GL-MT3600BE) {#beryl-7-gl-mt3600be-user-guide}

## Przegląd produktu {#product-overview}

Beryl 7 (GL-MT3600BE) to dwupasmowy przenośny router podróżny Wi-Fi 7, zaprojektowany specjalnie z myślą o zastosowaniach mobilnych, takich jak podróże służbowe i wakacje. Jako ulepszona wersja Beryl AX obsługuje technologie Wi-Fi 7, w tym Multi-Link Operation (MLO) oraz 4K QAM, osiągając teoretyczne dwupasmowe prędkości 688Mbps (2.4GHz) + 2882Mbps (5GHz), co pozwala sprostać wymaganiom szybkich zastosowań, takich jak streaming 8K i gry mobilne.

Router napędzany jest czterordzeniowym procesorem MediaTek i wyposażony w 512MB pamięci NAND flash, co zapewnia stabilną wielozadaniowość i kompatybilność z różnymi wtyczkami OpenWrt. Ma 2x porty Ethernet 2.5G oraz 1x port USB 3.0, dzięki czemu sprawdza się zarówno przy szybkich połączeniach przewodowych, jak i przy rozszerzaniu pamięci masowej. Dzięki zgodności z PD może być zasilany standardowym przewodem od ładowarki do telefonu, co zmniejsza wagę i liczbę akcesoriów w bagażu. Router może jednocześnie obsługiwać ponad 120 urządzeń, a jego smukła, przenośna konstrukcja została stworzona z myślą o podróży.

![gl-mt3600be interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt3600be/hardware_info/mt3600be_interface.png){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

- 1 x Beryl 7 (GL-MT3600BE)
- 1 x Zasilacz
- 1 x Kabel Ethernet
- 1 x Instrukcja obsługi
- 1 x Kartka z podziękowaniem
- 3 x Przejściówki (wtyczki EU, UK i AU)

Obejrzyj poniższy film z rozpakowania Beryl 7.

<iframe width="560" height="315" src="https://www.youtube.com/embed/xZHmP3B8VlA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Jak skonfigurować Beryl 7 {#how-to-set-up-beryl-7}

Obejrzyj ten film instruktażowy lub wykonaj poniższe kroki. 

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ey-Z3MEOPpw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Włączenie zasilania {#1-power-on}

Złóż dwuczęściowy zasilacz. Podłącz go do routera i do gniazdka elektrycznego. Urządzenie uruchomi się automatycznie.

### 2. Podłączenie urządzenia {#2-connect-device}

Podłącz komputer lub urządzenie mobilne do routera przez Wi-Fi lub Ethernet.

- Ethernet

    Podłącz urządzenie do portu LAN routera za pomocą kabla Ethernet. 

- Wi-Fi

    Na swoim urządzeniu przejdź do Settings -> WLAN, znajdź nazwę sieci Wi-Fi routera na liście dostępnych sieci i wprowadź hasło, aby połączyć się z siecią. (Domyślną nazwę sieci i hasło znajdziesz na etykiecie.)

### 3. Logowanie do panelu administracyjnego {#3-log-in-to-web-admin-panel}

Otwórz przeglądarkę internetową, wpisz `192.168.8.1` w pasku adresu i zaloguj się. Wybierz język i ustaw hasło administratora, a następnie kliknij **Apply**.

### 4. Konfiguracja Internetu {#4-internet-setup}

**Note:** Poniższe instrukcje dotyczą użytkowników konfigurujących router przez webowy panel administracyjny GL.iNet. Jeśli wolisz korzystać z aplikacji GL.iNet, [pobierz aplikację](https://www.gl-inet.com/app/){target="_blank"} i postępuj zgodnie z instrukcjami wyświetlanymi na ekranie.

Skonfiguruj Beryl 7, korzystając z jednej z obsługiwanych metod połączenia z Internetem: Ethernet, Repeater, Tethering i Cellular. Jeśli chcesz korzystać z funkcji [Multi-WAN](../../interface_guide/multi-wan.md), skonfiguruj więcej niż jedno połączenie internetowe.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt3600be/internet/mt3600be_ethernet.png){class="glboxshadow"}
    
    Podłącz port WAN routera Beryl 7 do urządzenia nadrzędnego (np. modemu) za pomocą kabla Ethernet.
    
    Po pomyślnym połączeniu z Internetem zielona kropka pojawi się w sekcji Ethernet na stronie INTERNET. Więcej informacji znajdziesz w artykule [Connect to the Internet via an Ethernet cable](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt3600be/internet/mt3600be_repeater.png){class="glboxshadow"}

    1. Na stronie INTERNET w webowym panelu administracyjnym przejdź do sekcji Repeater i kliknij **Connect**.
    2. Wybierz sieć Wi-Fi z listy dostępnych sieci. 
    3. Wprowadź hasło, a następnie kliknij **Apply**.
    
    Po pomyślnym połączeniu z Internetem zielona kropka pojawi się w sekcji Repeater na stronie INTERNET. Więcej informacji znajdziesz w artykule [Connect to the Internet via an existing Wi-Fi network](../../interface_guide/internet_repeater.md).

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt3600be/internet/mt3600be_tethering.png){class="glboxshadow"}

    1. Podłącz urządzenie mobilne (np. smartfon lub modem USB) do portu USB Beryl 7 za pomocą kabla USB. 
    2. Na urządzeniu mobilnym przejdź do Settings i włącz USB Tethering. 
    3. Na stronie INTERNET w webowym panelu administracyjnym kliknij **Connect** w sekcji Tethering. 
    
    Po pomyślnym połączeniu z Internetem zielona kropka pojawi się w sekcji Tethering na stronie INTERNET. Więcej informacji znajdziesz w artykule [Connect to the Internet via USB tethering](../../interface_guide/internet_tethering.md).

    **Uwaga**: Jeśli połączenie się nie powiedzie, upewnij się, że używasz zasilacza USB PD obsługującego 9V/3A lub 12V/2.5A. Przy zbyt małej mocy port USB może nie zapewnić podłączonemu urządzeniu odpowiedniego zasilania. Następnie powtórz powyższe kroki lub zaloguj się do panelu administracyjnego, aby sprawdzić stan połączenia Tethering.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt3600be/internet/mt3600be_cellular.png){class="glboxshadow"}

    Podłącz modem komórkowy USB do portu USB Beryl 7. To przydatne rozwiązanie, jeśli chcesz udostępnić Internet z modemu USB wszystkim podłączonym urządzeniom.

    Po pomyślnym połączeniu z Internetem zielona kropka pojawi się w sekcji Cellular na stronie INTERNET. Więcej informacji znajdziesz w artykule [Connect to the Internet via cellular](../../interface_guide/internet_cellular.md).

---

Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego routera Beryl 7.

## Internet {#internet}

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem, stan Wi-Fi oraz liczbę podłączonych urządzeń. W zależności od modelu routera pozwala również skonfigurować maksymalnie cztery metody dostępu do Internetu: Ethernet, Repeater, Tethering i Cellular. Kreator Setup Wizard prowadzi przez konfigurację dostępu do Internetu. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Po lewej stronie panelu administracyjnego przejdź do **WIRELESS**.

Strona Wireless umożliwia konfigurację MLO Wi-Fi oraz sieci Main Network, Guest Network i IoT Network. Podczas tworzenia sieci MLO Wi-Fi wybierz oba pasma: 2.4 GHz i 5 GHz. W sieciach Main Network, Guest Network i IoT Network możesz konfigurować każde pasmo osobno. Więcej informacji znajdziesz w artykule [Wireless](../../interface_guide/wireless.md).

## Clients {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Clients wyświetla informacje o podłączonych urządzeniach. Dla każdego klienta pokazuje nazwę, adresy IP i MAC, prędkości pobierania i wysyłania, całkowity transfer oraz umożliwia zablokowanie klienta lub wykonanie innych działań. Więcej informacji znajdziesz w artykule [Clients](../../interface_guide/clients.md).

## Usługi chmurowe {#cloud-services}

Po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zapewnia łatwy i wygodny sposób zdalnego dostępu do routerów GL.iNet oraz zarządzania nimi.  Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

=== "AstroWarp"

    AstroWarp to funkcja sieciowa przeznaczona do płynnego zdalnego łączenia sieci i zdalnego zarządzania urządzeniami. Stworzona specjalnie do integracji z routerami GL.iNet, AstroWarp obsługuje kompleksowe zarządzanie urządzeniami w całych sieciach, umożliwiając kontrolę zarówno urządzeń nadrzędnych, jak i podrzędnych. Dzięki naciskowi na zarządzanie całą siecią oraz planowanemu wsparciu dla kontroli na poziomie sprzętowym AstroWarp oferuje solidniejsze i bardziej niezawodne rozwiązanie do zarządzania urządzeniami oraz utrzymywania bezpiecznych, stabilnych sieci. Więcej informacji znajdziesz w artykule [AstroWarp](../../interface_guide/astrowarp.md).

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

## Network {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN to funkcja sieciowa, która umożliwia skonfigurowanie routera z wieloma połączeniami internetowymi (np. cellular, repeater i ethernet) jednocześnie. Jeśli bieżące połączenie internetowe przestanie działać, router automatycznie przełączy się na inne połączenie internetowe. Zapewnia to płynny i nieprzerwany dostęp do Internetu.  Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN, czyli Local Area Network, to sieć łącząca komputery i urządzenia na ograniczonym obszarze, takim jak dom lub biuro. Umożliwia szybki transfer danych i współdzielenie zasobów, dzięki czemu urządzenia mogą sprawnie komunikować się ze sobą.  Więcej informacji znajdziesz w artykule [LAN](../../interface_guide/lan.md).

=== "Guest Network"

    Strona Guest Network umożliwia ustawienie podsieci w zakresie prywatnych adresów IPv4 192.168.0.0/16, 172.16.0.0/12 lub 10.0.0.0/8, określenie adresów IP bramy i maski sieci oraz skonfigurowanie ustawień zabezpieczeń, takich jak izolacja AP dla sieci gościnnej. Więcej informacji znajdziesz w artykule [Guest Network](../../interface_guide/guest_network.md).

=== "IoT Network"

    Umożliwia utworzenie oddzielnej sieci Wi-Fi dla urządzeń IoT. Jest ona odizolowana od sieci głównej, co zapewnia lepszą zgodność i większe bezpieczeństwo. Więcej informacji znajdziesz w artykule [IoT Network](../../interface_guide/iot_network.md).

<br>

=== "DNS"

    Strona DNS umożliwia ustawienie niestandardowych serwerów DNS, włączenie ochrony przed atakami DNS rebinding, nadpisanie ustawień DNS wszystkich klientów oraz zezwolenie niestandardowym serwerom DNS na zastąpienie DNS VPN. Możesz korzystać z serwerów DNS automatycznie uzyskanych z urządzeń nadrzędnych lub ręcznie wskazać niestandardowe serwery DNS. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns.md).

=== "Ethernet Port"

    Strona Ethernet Port umożliwia konfigurację portów WAN i LAN, ustawienie interfejsu WAN/LAN jako Ethernet, określenie trybu MAC i adresu MAC dla interfejsu WAN oraz wyświetlenie wynegocjowanej prędkości portu sieciowego. Więcej informacji znajdziesz w artykule [Ethernet Port](../../interface_guide/ethernet_port.md).

=== "IPv6"

    IPv6, czyli Internet Protocol version 6, to najnowsza wersja protokołu internetowego zaprojektowana jako następca IPv4. Oferuje znacznie większą przestrzeń adresową, umożliwiając praktycznie nieograniczoną liczbę unikalnych adresów IP, co ma kluczowe znaczenie przy stale rosnącej liczbie urządzeń podłączonych do Internetu.  Więcej informacji znajdziesz w artykule [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping to technika optymalizacji sieci używana w przełącznikach Ethernet do zarządzania ruchem multicast i jego kontrolowania.  Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

<br>

=== "Network Mode"

    Network mode odnosi się do ustawień konfiguracyjnych określających, w jaki sposób urządzenie łączy się z siecią i komunikuje z innymi urządzeniami.  Więcej informacji znajdziesz w artykule [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway rozszerza funkcjonalność głównego routera o funkcje, których może nie mieć, w tym AdGuard Home, szyfrowany DNS i VPN. Więcej informacji znajdziesz w artykule [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "Network Acceleration"

    Network acceleration może zmniejszyć obciążenie CPU i przyspieszyć przekazywanie pakietów ruchu. Więcej informacji znajdziesz w artykule [Network Acceleration](../../interface_guide/network_acceleration.md).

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

    Port forwarding umożliwia zdalnym serwerom i urządzeniom w Internecie dostęp do urządzeń w sieci prywatnej.  Więcej informacji znajdziesz w artykule [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "ACL"

    ACL (Access Control List) umożliwia tworzenie reguł zarządzania ruchem na podstawie protokołów połączeń, adresów urządzeń i portów. Reguły określają, czy zezwalać na dostęp do sieci, czy go blokować. Jeśli kilka reguł ACL jest ze sobą sprzecznych, system stosuje regułę o wyższym priorytecie. Więcej informacji znajdziesz w artykule [ACL](../../interface_guide/acl.md).

=== "Admin Access"

    Admin Access umożliwia konfigurowanie różnych ustawień zabezpieczeń chroniących sieć i router przed nieuprawnionym dostępem. Strona zawiera następujące opcje:

    * Local Access Control: zarządzaj dostępem do interfejsu routera z urządzeń podłączonych do sieci lokalnej i ograniczaj go.
    * Remote Access Control: konfiguruj i ograniczaj dostęp do interfejsu routera z lokalizacji zdalnych przez Internet, zwiększając bezpieczeństwo przed zagrożeniami zewnętrznymi.
    * Open Ports on Router: kontroluj, które porty są otwarte na routerze, ograniczając potencjalne luki i nieautoryzowany dostęp.

    Więcej informacji znajdziesz w artykule [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Strona NAT Mode umożliwia włączenie albo wyłączenie funkcji Full Cone NAT i SIP ALG. Więcej informacji znajdziesz w artykule [NAT Mode](../../interface_guide/nat_settings.md).

## Applications {#applications}

Po lewej stronie panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Wtyczka to komponent oprogramowania, który dodaje określone funkcje lub możliwości do istniejącego programu komputerowego, umożliwiając jego dostosowanie i rozszerzenie.  Więcej informacji znajdziesz w artykule [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatycznie wykrywa i aktualizuje w czasie rzeczywistym adres IP powiązany z domeną. Mapuje nazwę domeny na dynamiczny publiczny adres IP routera, dzięki czemu możesz zdalnie uzyskiwać dostęp do swojej sieci bez statycznego adresu IP.  Więcej informacji znajdziesz w artykule [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Network storage oznacza scentralizowane rozwiązanie do przechowywania danych, które umożliwia wielu użytkownikom i urządzeniom dostęp do plików oraz ich współdzielenie przez sieć.  Więcej informacji znajdziesz w artykule [Network Storage](../../interface_guide/network_storage.md).

<br>

=== "AdGuard Home"

    AdGuard Home to działające w całej sieci rozwiązanie do blokowania reklam i mechanizmów śledzących, które działa jako serwer DNS filtrujący niechciane treści na wszystkich urządzeniach podłączonych do sieci domowej.  Więcej informacji znajdziesz w artykule [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale to usługa VPN, która umożliwia dostęp do urządzeń i aplikacji z dowolnego miejsca.  Więcej informacji znajdziesz w artykule [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier to rozwiązanie sieciowe definiowane programowo, które umożliwia tworzenie bezpiecznych, wirtualnych sieci przez Internet i łączenie urządzeń tak, jakby znajdowały się w tej samej sieci lokalnej.  Więcej informacji znajdziesz w artykule [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor, czyli The Onion Router, to sieć nastawiona na prywatność, która umożliwia anonimową komunikację w Internecie. Kieruje ruch internetowy przez serię serwerów obsługiwanych przez wolontariuszy (węzłów), aby ukryć lokalizację i sposób korzystania z sieci przez użytkownika, utrudniając śledzenie aktywności online. 
    
    * [How to set up Tor](../../interface_guide/tor.md)

## System {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Overview zapewnia kompleksowy podgląd bieżącego stanu routera i wskaźników wydajności. Na tej stronie możesz sprawdzić:

    * Średnie obciążenie CPU: monitoruj średnie obciążenie procesora routera, aby ocenić wydajność i zidentyfikować potencjalne wąskie gardła.
    * Użycie pamięci: sprawdzaj, jaka część pamięci routera jest aktualnie wykorzystywana, co pomaga w zarządzaniu zasobami.
    * Sterowanie diodami LED: włączaj lub wyłączaj diody LED routera, aby dostosować wizualne wskaźniki urządzenia.
    * Użycie pamięci flash: sprawdzaj wykorzystanie pamięci flash routera, aby upewnić się, że dostępna jest wystarczająca ilość miejsca na firmware i dane konfiguracyjne.
    * Informacje o urządzeniu: uzyskaj szczegółowe informacje o systemie routera, w tym czas działania, hostname, model, architekturę, wersję OpenWrt, wersję kernela, device ID, device MAC i device S/N.
    * Pamięć zewnętrzna: sprawdzaj stan urządzeń pamięci zewnętrznej podłączonych do routera, takich jak dyski USB czy karty TF.
    
    Funkcje te zapewniają najważniejsze informacje i elementy sterujące, pomagając skutecznie zarządzać pracą routera i ją monitorować. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Admin Password umożliwia zarządzanie hasłem interfejsu administracyjnego routera, aby tylko uprawnieni użytkownicy mogli zmieniać ustawienia. Więcej informacji znajdziesz w artykule [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Strona Upgrade służy do aktualizacji firmware routera do najnowszej wersji, aby zapewnić lepszą wydajność, bezpieczeństwo i nowe funkcje. Ta strona oferuje dwie opcje aktualizacji:

    * Firmware Online Upgrade: automatyczne sprawdzanie dostępności najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Firmware Local Upgrade: umożliwia ręczne przesłanie pliku firmware z komputera, co daje większą kontrolę nad wersją i terminem aktualizacji.

    Dzięki tym opcjom możesz utrzymywać router w aktualnym stanie i korzystać z najnowszych ulepszeń oraz poprawek. Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    Strona Scheduled Tasks umożliwia automatyzację różnych funkcji routera na podstawie zdefiniowanego harmonogramu, zwiększając wygodę i efektywność. Najważniejsze funkcje na tej stronie obejmują:

    * Harmonogram działania diod LED: ustaw harmonogram automatycznego włączania lub wyłączania diod LED routera, aby ograniczyć ilość światła w określonych godzinach.
    * Harmonogram restartu: skonfiguruj router tak, aby uruchamiał się ponownie automatycznie w określonych odstępach czasu, co pomaga utrzymać optymalną wydajność i stabilność.
    * Harmonogram statusu Wi-Fi: ustaw harmonogram sterowania pasmami Wi-Fi 5GHz / 2.4GHz / MLO, co ułatwia zarządzanie dostępnością sieci i zużyciem energii.
    
    Te opcje harmonogramu dają większą kontrolę nad pracą routera, dzięki czemu można dostosować go do własnych potrzeb i preferencji. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md){target="_blank"}.

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie prawidłowej strefy czasowej routera, dzięki czemu wszystkie zaplanowane zadania, logi i zdarzenia systemowe otrzymują dokładne znaczniki czasu zgodne z czasem lokalnym. To ustawienie ma kluczowe znaczenie dla prowadzenia precyzyjnych rejestrów i prawidłowego działania konfiguracji opartych na czasie. Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md){target="_blank"}.

=== "Toggle Button Settings"

    Strona Toggle Button Settings umożliwia konfigurację fizycznego przycisku przełączania na routerze, dzięki czemu możesz przypisać mu określone funkcje w celu szybkiego dostępu i sterowania. Ta funkcja zapewnia wygodne skróty do typowych zadań i ustawień, poprawiając wygodę korzystania z urządzenia i upraszczając zarządzanie routerem. Więcej informacji znajdziesz w artykule [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

<br>

=== "Reset Firmware"

    Strona Reset Firmware umożliwia przywrócenie bieżącej wersji firmware routera do ustawień domyślnych, usuwając wszystkie niestandardowe konfiguracje. Proces ten przywraca router do ustawień domyślnych aktualnie zainstalowanej wersji firmware. Może to być przydatne przy rozwiązywaniu uporczywych problemów lub gdy chcesz rozpocząć konfigurację od nowa z domyślnymi ustawieniami obecnego firmware. Więcej informacji znajdziesz w artykule [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Strona Log zapewnia dostęp do różnych logów rejestrujących działania i zdarzenia routera, co ułatwia rozwiązywanie problemów i monitorowanie wydajności. Ta strona obejmuje:

    * System Log: szczegółowe logi zdarzeń i działań na poziomie systemu.
    * Kernel Log: logi związane z działaniem kernela i zdarzeniami systemowymi.
    * Crash Log: zapisy awarii i błędów systemu, przydatne przy diagnozowaniu krytycznych problemów.
    * Cloud Log: logi interakcji i działań związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log: logi serwera WWW Nginx, jeśli jest używany przez router, przedstawiające ruch sieciowy i działanie serwera.
    
    Dodatkowo strona zawiera przycisk Export Log, który umożliwia wyeksportowanie wszystkich zebranych logów do analizy przez pomoc techniczną. Funkcja ta jest bardzo przydatna przy diagnozowaniu złożonych problemów i uzyskiwaniu profesjonalnej pomocy. Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji przez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom precyzyjne dostosowanie ustawień i funkcji routera wykraczających poza podstawowy interfejs. Obejmuje to szczegółowe konfiguracje sieci, ustawienia zapory sieciowej i inne zaawansowane dostosowania systemowe. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).

## Deklaracja zgodności {#declaration-of-conformity}

Niniejszym GL TECHNOLOGIES (HONG KONG) LIMITED oświadcza, że typ urządzenia radiowego [BE3600 Dual-band Wi-Fi 7 Travel Router, GL-MT3600BE] jest zgodny z zasadniczymi wymaganiami i innymi stosownymi postanowieniami dyrektywy 2014/53/UE. Pełny tekst deklaracji zgodności UE jest dostępny pod następującym adresem internetowym: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
