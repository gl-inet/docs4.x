# Przewodnik użytkownika Brume 3 (GL-MT5000) {#brume-3-gl-mt5000-user-guide}

## Przegląd produktu {#product-overview}

Brume 3 (GL-MT5000) to wydajna brama bezpieczeństwa działająca na systemie OpenWrt v21.02, wyposażona w czterordzeniowy procesor MediaTek Cortex-A53, 1 GB RAM i 8 GB pamięci eMMC do rozbudowy za pomocą wtyczek. Ma kompaktową konstrukcję, idealną do wdrożeń w miejscach o ograniczonej przestrzeni, i obsługuje domowe hostowanie VPN, site-to-site SD-WAN, a także ponad 30 usług VPN zapewniających bezpieczną łączność między lokalizacjami. Dodatkowo oferuje funkcję DPI od GL.iNet, a także Parental Control i AdGuard Home, odpowiadając na zróżnicowane potrzeby entuzjastów technologii i użytkowników biznesowych.

![gl-mt5000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/hardware_info/mt5000_interface.png){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

- 1 x Brume 3 (GL-MT5000)
- 1 x zasilacz
- 1 x kabel Ethernet
- 1 x instrukcja obsługi
- 1 x karta z podziękowaniem
- 1 x przejściówka (zależnie od kraju dostawy)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/unboxing.png){class="glboxshadow"}

Obejrzyj poniżej film z rozpakowania Brume 3.

<iframe width="560" height="315" src="https://www.youtube.com/embed/PupxjK_u8O8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Jak skonfigurować Brume 3 {#how-to-set-up-brume-3}

Obejrzyj ten film instruktażowy lub wykonaj poniższe kroki.

<iframe width="560" height="315" src="https://www.youtube.com/embed/RwbdUy79WHI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Włączenie zasilania {#1-power-on}

Połącz dwuczęściowy zasilacz. Podłącz go do Brume 3 i do gniazdka elektrycznego. Urządzenie uruchomi się automatycznie.

### 2. Podłączenie urządzenia {#2-connect-device}

Podłącz urządzenie przewodowe (np. komputer lub laptop) do portu LAN routera Brume 3 za pomocą kabla Ethernet.

### 3. Logowanie do panelu administracyjnego {#3-log-in-to-web-admin-panel}

**Note:** Poniższe instrukcje dotyczą użytkowników konfigurujących router przez panel GL.iNet Web Admin Panel.

Otwórz przeglądarkę internetową, wpisz `192.168.8.1` w pasku adresu i zaloguj się. Wybierz język i ustaw hasło administratora, a następnie kliknij **Apply**.

### 4. Konfiguracja Internetu {#4-internet-setup}

Skonfiguruj Brume 3 za pomocą jednej z obsługiwanych metod połączenia z Internetem: Ethernet, Tethering i Cellular (opcjonalnie). Jeśli chcesz korzystać z funkcji [Multi-WAN](../../interface_guide/multi-wan.md), skonfiguruj więcej niż jedno połączenie internetowe.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/internet/mt5000_ethernet.png){class="glboxshadow"}

    Podłącz port WAN urządzenia Brume 3 do urządzenia upstream (np. modemu) za pomocą kabla Ethernet.

    Po pomyślnym połączeniu Brume 3 z Internetem zielona kropka pojawi się obok pozycji „Ethernet” na stronie INTERNET w panelu Web Admin Panel, a fizyczna dioda LED na urządzeniu Brume 3 zacznie świecić ciągłym białym światłem. Więcej informacji znajdziesz w artykule [Connect to the Internet via an Ethernet cable](../../interface_guide/internet_ethernet.md).

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt5000/internet/mt5000_tethering.png){class="glboxshadow"}

    1. Podłącz urządzenie mobilne do portu USB Type-C urządzenia Brume 3 za pomocą kabla USB 3.0 do transmisji danych.
    2. W ustawieniach urządzenia mobilnego włącz USB tethering.
    3. Na stronie INTERNET webowego panelu administracyjnego routera kliknij **Connect** w sekcji „Tethering”.

    Po pomyślnym połączeniu Brume 3 z Internetem zielona kropka pojawi się obok pozycji „Tethering” na stronie INTERNET w panelu Web Admin Panel, a fizyczna dioda LED na urządzeniu Brume 3 zacznie świecić ciągłym białym światłem. Więcej informacji znajdziesz w artykule [Connect to the Internet via USB tethering](../../interface_guide/internet_tethering.md).

=== "Cellular"

    Do tej metody połączenia wymagany jest dodatkowy kabel-adapter USB-C do USB-A.

    Podłącz modem USB do sieci komórkowej do portu USB Type-C urządzenia Brume 3 za pomocą dodatkowego kabla-adaptera USB-C do USB-A. Jest to przydatne, gdy chcesz współdzielić Internet z modemu USB ze wszystkimi podłączonymi urządzeniami klienckimi.

    Po pomyślnym połączeniu Brume 3 z Internetem zielona kropka pojawi się obok pozycji „Cellular” na stronie INTERNET w panelu Web Admin Panel, a fizyczna dioda LED na urządzeniu Brume 3 zacznie świecić ciągłym białym światłem. Więcej informacji znajdziesz w artykule [Connect to the Internet via cellular](../../interface_guide/internet_cellular.md).

---

Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego routera Brume 3.

## Internet {#internet}

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem oraz liczbę podłączonych urządzeń. W zależności od modelu routera pozwala również skonfigurować maksymalnie trzy metody dostępu do Internetu: Ethernet, Tethering i Cellular. Kreator Setup Wizard prowadzi przez konfigurację dostępu do Internetu. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## CLIENTS {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Clients wyświetla informacje o podłączonych urządzeniach. Dla każdego klienta pokazuje nazwę, adresy IP i MAC, prędkość pobierania i wysyłania, całkowity ruch oraz umożliwia blokowanie klienta i wykonywanie innych działań. Więcej informacji znajdziesz w artykule [Clients](../../interface_guide/clients.md).

## Usługi chmurowe {#cloud-services}

Po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GoodCloud"

    Usługa zarządzania w chmurze GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zapewnia łatwy i prosty sposób zdalnego dostępu do routerów GL.iNet oraz zarządzania nimi. Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

=== "AstroWarp"

    AstroWarp to funkcja sieciowa przeznaczona do płynnego zdalnego łączenia sieci i zdalnego zarządzania urządzeniami. Stworzona specjalnie do integracji z routerami GL.iNet, AstroWarp obsługuje kompleksowe zarządzanie urządzeniami w całych sieciach, umożliwiając kontrolę urządzeń nadrzędnych i podrzędnych. Dzięki naciskowi na zarządzanie całą siecią oraz przyszłemu wsparciu dla sterowania na poziomie sprzętowym AstroWarp oferuje bardziej niezawodne i solidne rozwiązanie do zarządzania urządzeniami oraz utrzymania bezpiecznych i stabilnych sieci. Więcej informacji znajdziesz w artykule [AstroWarp](../../interface_guide/astrowarp.md).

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

## NETWORK {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN to funkcja sieciowa, która pozwala skonfigurować router z wieloma połączeniami internetowymi jednocześnie (np. Ethernet, Tethering i Cellular). Jeśli bieżące połączenie internetowe przestanie działać, router automatycznie przełączy się na inne połączenie internetowe. Zapewnia to płynny i nieprzerwany dostęp do Internetu. Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN (Local Area Network) to sieć łącząca komputery i urządzenia na ograniczonym obszarze, takim jak dom lub biuro. Umożliwia szybki transfer danych i współdzielenie zasobów, dzięki czemu urządzenia mogą sprawnie komunikować się ze sobą. Więcej informacji znajdziesz w artykule [LAN](../../interface_guide/lan.md).

=== "DNS"

    Strona DNS umożliwia ustawienie niestandardowych serwerów DNS, włączenie ochrony przed atakami DNS rebinding, nadpisanie ustawień DNS wszystkich klientów oraz zezwolenie niestandardowym serwerom DNS na zastąpienie DNS VPN. Możesz korzystać z serwerów DNS automatycznie uzyskanych z urządzeń nadrzędnych lub ręcznie wskazać niestandardowe serwery DNS. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns.md).

<br>

=== "Ethernet Port"

    Strona Ethernet Port umożliwia konfigurację portów WAN i LAN, ustawienie interfejsu WAN/LAN na Ethernet, określenie trybu MAC i adresu MAC dla interfejsu WAN oraz wyświetlenie wynegocjowanej prędkości portu sieciowego. Więcej informacji znajdziesz w artykule [Ethernet Port](../../interface_guide/ethernet_port.md).

=== "IPv6"

    IPv6, czyli Internet Protocol version 6, to najnowsza wersja protokołu internetowego zaprojektowana jako następca IPv4. Oferuje znacznie większą przestrzeń adresową, co pozwala obsłużyć praktycznie nieograniczoną liczbę unikalnych adresów IP, niezbędną przy stale rosnącej liczbie urządzeń podłączonych do Internetu. Więcej informacji znajdziesz w artykule [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping to technika optymalizacji sieci stosowana w przełącznikach Ethernet do zarządzania i kontrolowania ruchu multicast. Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

<br>

=== "Network Mode"

    Network mode odnosi się do ustawień konfiguracji określających sposób, w jaki urządzenie łączy się z siecią i komunikuje się z innymi urządzeniami. Więcej informacji znajdziesz w artykule [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in gateway"

    Drop-in gateway rozszerza funkcjonalność głównego routera, oferując m.in. AdGuard Home, szyfrowany DNS i klienta VPN. Więcej informacji znajdziesz w artykule [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "Network Acceleration"

    Network acceleration może zmniejszyć obciążenie CPU i przyspieszyć przekazywanie pakietów ruchu. Więcej informacji znajdziesz w artykule [Network Acceleration](../../interface_guide/network_acceleration.md).

## FLOW CONTROL {#flow-control}

Po lewej stronie panelu administracyjnego przejdź do **FLOW CONTROL**.

=== "DPI Engine"

    DPI (Deep Packet Inspection) to podstawowa funkcja inteligentnego zarządzania siecią. Pozwala przezwyciężyć ograniczenia tradycyjnych routerów, które identyfikują jedynie adresy źródłowe lub docelowe, analizować szczegółowo ładunek pakietów danych oraz dokładnie rozpoznawać aplikacje i strony internetowe odwiedzane przez użytkownika dzięki porównaniu z biblioteką sygnatur, co umożliwia precyzyjną klasyfikację i kontrolę ruchu.

    Zintegrowana z [Netify](https://www.netify.ai/){target="_blank"}, funkcja DPI GL.iNet wykorzystuje lekką wbudowaną wtyczkę, co pozwala na efektywne wdrożenie. Dzięki internetowo aktualizowanej bazie sygnatur Netify zapewnia niezawodne zarządzanie, sprawiając, że kontrola sieci jest dokładniejsza i bardziej efektywna. Więcej informacji znajdziesz w artykule [DPI Engine](../../interface_guide/dpi_engine.md).

=== "Data Statistics"

    Data Statistics oferuje inteligentny pulpit analityczny ruchu, który kategoryzuje i wizualizuje wykorzystanie sieci według aplikacji, pomagając monitorować ruch w czasie rzeczywistym i historyczny, aby lepiej rozumieć oraz kontrolować działanie sieci. Więcej informacji znajdziesz w artykule [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter zapewnia inteligentną ochronę online dzięki klasyfikacji opartej na DPI, automatycznie blokując szkodliwe lub złośliwe strony internetowe, aby utrzymać sieć w czystości i bezpieczeństwie. Więcej informacji znajdziesz w artykule [Content Filter](../../interface_guide/content_filter.md).

<br>

=== "QoS"

    QoS (Quality of Service) optymalizuje przydział przepustowości, nadając priorytet krytycznym aktywnościom (np. połączeniom wideo, grom) podczas przeciążenia sieci, zmniejszając opóźnienia i poprawiając ogólną wydajność sieci. Pamiętaj, że dotyczy to lokalnego ruchu urządzeń klienckich oraz ruchu tunelu klienta VPN, ale nie ruchu odbieranego, gdy router działa jako serwer VPN. Więcej informacji znajdziesz w artykule [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) inteligentnie zarządza ruchem sieciowym routera, aby zminimalizować opóźnienia i „bufferbloat”, zapewniając płynniejsze granie i połączenia głosowe. Więcej informacji znajdziesz w artykule [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control umożliwia zarządzanie aktywnością dzieci w Internecie za pomocą elastycznych harmonogramów i ograniczeń treści. Możesz jednym kliknięciem blokować nieodpowiednie aplikacje i witryny lub w razie potrzeby ręcznie wprowadzać domeny. Więcej informacji znajdziesz w artykule [Parental Control](../../interface_guide/parental_control_v4.9.md).

## SECURITY {#security}

Po lewej stronie panelu administracyjnego przejdź do **SECURITY**.

=== "Port Forwarding"

    Port forwarding umożliwia zdalnym serwerom i urządzeniom w Internecie dostęp do urządzeń w sieci prywatnej. Więcej informacji znajdziesz w artykule [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "ACL"

    ACL (Access Control List) umożliwia tworzenie reguł zarządzania ruchem na podstawie protokołów połączeń, adresów urządzeń i portów. Reguły określają, czy zezwalać na dostęp do sieci, czy go blokować. Jeśli kilka reguł ACL jest ze sobą sprzecznych, system stosuje regułę o wyższym priorytecie. Więcej informacji znajdziesz w artykule [ACL](../../interface_guide/acl.md).

=== "Admin Access"

    Admin Access umożliwia konfigurowanie różnych ustawień zabezpieczeń chroniących sieć i router przed nieuprawnionym dostępem. Strona zawiera następujące opcje:

    * Local Access Control: Zarządzanie dostępem do interfejsu routera z urządzeń podłączonych do sieci lokalnej oraz jego ograniczanie.
    * Remote Access Control: Konfigurowanie i ograniczanie dostępu do interfejsu routera ze zdalnych lokalizacji przez Internet, co zwiększa ochronę przed zagrożeniami zewnętrznymi.
    * Open Ports on Router: Kontrola tego, które porty są otwarte na routerze, co ogranicza potencjalne podatności i nieautoryzowany dostęp.

    Więcej informacji znajdziesz w artykule [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Strona NAT Mode umożliwia włączanie lub wyłączanie funkcji Full Cone NAT i SIP ALG (Application Layer Gateway). Więcej informacji znajdziesz w artykule [NAT Mode](../../interface_guide/nat_settings.md).

## APPLICATIONS {#applications}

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

    ZeroTier to rozwiązanie typu software-defined networking, które umożliwia tworzenie bezpiecznych, wirtualnych sieci przez Internet i łączenie urządzeń tak, jakby znajdowały się w tej samej sieci lokalnej. Więcej informacji znajdziesz w artykule [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor, skrót od The Onion Router, to sieć ukierunkowana na prywatność, umożliwiająca anonimową komunikację przez Internet. Przekierowuje ruch internetowy przez serię serwerów (węzłów) obsługiwanych przez wolontariuszy, aby ukryć lokalizację i sposób korzystania użytkownika, co utrudnia śledzenie aktywności online.

    * [How to set up Tor](../../interface_guide/tor.md)

## SYSTEM {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Overview zapewnia kompleksowy podgląd bieżącego stanu routera i wskaźników wydajności. Na tej stronie możesz sprawdzić:

    * CPU Average Load: Monitorowanie średniego obciążenia CPU routera, co pomaga ocenić wydajność i wykryć potencjalne wąskie gardła.
    * Memory Usage: Sprawdzenie, jaka część pamięci routera jest wykorzystywana, co ułatwia zarządzanie zasobami.
    * LED Control: Włączanie i wyłączanie diod LED routera, co pozwala dostosować wizualne wskaźniki urządzenia.
    * Flash Usage: Wyświetlanie wykorzystania pamięci flash routera, aby upewnić się, że jest wystarczająco dużo miejsca na firmware i dane konfiguracyjne.
    * Device Info: Dostęp do szczegółowych informacji o systemie routera, w tym czasu działania, nazwy hosta, modelu, architektury, wersji OpenWrt, wersji jądra, identyfikatora urządzenia, adresu MAC urządzenia i numeru seryjnego.
    * External Storage: Sprawdzenie stanu urządzeń pamięci zewnętrznej podłączonych do routera, takich jak dyski USB lub karty TF.

    Funkcje te zapewniają najważniejsze informacje i elementy sterowania, pomagając skutecznie zarządzać pracą routera i ją monitorować. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Admin Password umożliwia ustawienie lub zmianę hasła interfejsu administracyjnego routera, aby tylko uprawnieni użytkownicy mogli modyfikować ustawienia.

    Ze względów bezpieczeństwa zalecamy włączenie opcji **Prevent Weak Password**.

    Gdy opcja **Prevent Weak Password** jest włączona, nowe hasła muszą spełniać następujące wymagania.

    * Co najmniej 5 znaków i maksymalnie 63 znaki.
    * Dozwolone są litery (z rozróżnieniem wielkości), cyfry i symbole `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ ``.
    * Wymagane są co najmniej dwie z następujących kategorii: wielkie litery, małe litery, cyfry i symbole.

=== "Upgrade"

    Strona Upgrade służy do aktualizacji firmware routera do najnowszej wersji, aby zapewnić lepszą wydajność, bezpieczeństwo i nowe funkcje. Ta strona oferuje dwie opcje aktualizacji:

    * Firmware Online Upgrade: Automatyczne sprawdzanie dostępności najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Firmware Local Upgrade: Ręczne przesłanie pliku firmware z komputera w celu aktualizacji routera, co daje większą kontrolę nad wersją i czasem aktualizacji.

    Dzięki tym opcjom możesz utrzymywać router na bieżąco z najnowszymi ulepszeniami i poprawkami. Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    Strona Scheduled Tasks umożliwia automatyzację różnych funkcji routera według z góry określonego harmonogramu, zwiększając wygodę i efektywność. Główne funkcje tej strony obejmują:

    * LED Display Schedule: Ustawienie harmonogramu automatycznego włączania lub wyłączania diod LED routera, co ogranicza emisję światła w określonych porach.
    * Schedule Reboot: Skonfigurowanie automatycznego restartu routera w określonych odstępach czasu, co pomaga utrzymać optymalną wydajność i stabilność.

    Te opcje harmonogramu zapewniają większą kontrolę nad działaniem routera i pozwalają dopasować je do konkretnych potrzeb i preferencji. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie prawidłowej strefy czasowej routera, dzięki czemu wszystkie zaplanowane zadania, logi i zdarzenia systemowe są oznaczane zgodnie z czasem lokalnym. To ustawienie ma kluczowe znaczenie dla zachowania dokładnych zapisów i prawidłowego działania konfiguracji zależnych od czasu. Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    Strona Reset Firmware umożliwia zresetowanie bieżącej wersji firmware routera do ustawień domyślnych, usuwając wszystkie niestandardowe konfiguracje. Proces ten przywraca ustawienia domyślne aktualnie zainstalowanej wersji firmware. Może to być przydatne przy rozwiązywaniu uporczywych problemów lub gdy chcesz zacząć od nowa z domyślną konfiguracją bieżącego firmware. Więcej informacji znajdziesz w artykule [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Strona Log zapewnia dostęp do różnych dzienników rejestrujących działania i zdarzenia routera, pomagając w rozwiązywaniu problemów i monitorowaniu wydajności. Ta strona obejmuje:

    * System Log: Szczegółowe dzienniki zdarzeń i działań na poziomie systemu.
    * Kernel Log: Dzienniki związane z działaniem jądra systemu i jego zdarzeniami.
    * Crash Log: Rejestry awarii i błędów systemu, przydatne przy diagnozowaniu krytycznych problemów.
    * Cloud Log: Dzienniki interakcji i działań związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log: Dzienniki serwera WWW Nginx, jeśli jest używany przez router, opisujące ruch internetowy i działanie serwera.

    Dodatkowo strona zawiera przycisk Export Log, który umożliwia eksport wszystkich zebranych logów do analizy przez wsparcie techniczne. Funkcja ta jest bardzo przydatna przy diagnozowaniu złożonych problemów i uzyskiwaniu profesjonalnej pomocy. Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji przez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom precyzyjne dostrojenie ustawień i funkcji routera poza podstawowymi opcjami interfejsu. Obejmuje to szczegółową konfigurację sieci, ustawienia zapory sieciowej i inne zaawansowane dostosowania systemu. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).
