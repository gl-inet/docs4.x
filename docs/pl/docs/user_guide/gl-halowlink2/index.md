# Instrukcja obsługi HaLowLink 2 {#halowlink-2-user-guide}

## Przegląd produktu {#product-overview}

HaLowLink 2 to router Wi-Fi HaLow o dużym zasięgu, przeznaczony do łączności IoT w domach, gospodarstwach rolnych, magazynach i oddzielnych budynkach. Wi-Fi HaLow opiera się na standardzie IEEE 802.11ah i działa w paśmie poniżej 1 GHz, zapewniając większy zasięg i lepsze przenikanie przez ściany oraz inne przeszkody niż tradycyjne Wi-Fi o wyższych częstotliwościach. HaLowLink 2 łączy Wi-Fi HaLow z Wi-Fi 2.4 GHz i łącznością Ethernet WAN/LAN. Użyj go do podłączenia urządzeń obsługujących HaLow lub połącz dwie jednostki, aby rozszerzyć sieć na standardowe urządzenia Wi-Fi i przewodowe w odległej lokalizacji.

![Przegląd HaLowLink 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## Jak skonfigurować HaLowLink 2 {#how-to-set-up-halowlink-2}

### 1. Zamontuj antenę {#1-install-the-antenna}

1. Podłącz antenę HaLow do złącza antenowego routera.
2. Umieść router w podstawce i ustaw antenę pionowo.
3. Włącz router za pomocą zasilacza 5V/2A i poczekaj na jego uruchomienie.

![Montaż anteny](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Podłącz urządzenie {#2-connect-your-device}

Podłącz swoje urządzenie, np. komputer lub smartfon, do konfigurowanego HaLowLink 2, korzystając z jednej z poniższych metod.

- **Ethernet:** Podłącz urządzenie do portu **LAN** routera za pomocą kabla Ethernet.
- **Wi-Fi:** Na urządzeniu przejdź do Settings -> WLAN i znajdź nazwę sieci Wi-Fi HaLowLink 2 (**SSID**) na liście dostępnych sieci. Wprowadź **Wi-Fi Key**, aby się połączyć. Domyślna nazwa sieci i hasło są wydrukowane na etykiecie na spodzie HaLowLink 2.

!!! Tip

    Standardowe telefony i laptopy łączą się z HaLowLink 2 przez Wi-Fi 2.4 GHz lub port LAN. Do połączenia z siecią Wi-Fi HaLow w paśmie poniżej 1 GHz wymagane jest urządzenie obsługujące HaLow.

### 3. Zaloguj się do panelu administracyjnego {#3-log-in-to-web-admin-panel}

Otwórz przeglądarkę internetową na podłączonym urządzeniu i wpisz [http://192.168.8.1](http://192.168.8.1) w pasku adresu. Postępuj zgodnie z instrukcjami na ekranie, aby ustawić hasło administratora, skonfigurować sieci Wi-Fi i zakończyć konfigurację początkową.

![Logowanie w przeglądarce: hasło administratora](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Ustawianie hasła administratora)</small>

![Logowanie w przeglądarce: sieci Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Konfiguracja sieci Wi-Fi)</small>

### 4. Skonfiguruj dostęp routera do Internetu {#4-router-internet-setup}

Połącz router HaLowLink 2 z Internetem przez Ethernet lub Repeater. Jeśli chcesz używać Multi-WAN do przełączenia awaryjnego lub równoważenia obciążenia, skonfiguruj oba połączenia: Ethernet i Repeater.

=== "Ethernet"

    1. Podłącz port **WAN** HaLowLink 2 do modemu lub routera nadrzędnego za pomocą kabla Ethernet.
    2. Gdy połączenie jest aktywne, dioda stanu HaLowLink 2 świeci ciągłym zielonym światłem.
    3. Zaloguj się do panelu administracyjnego HaLowLink 2 i przejdź do **INTERNET** -> sekcja **Ethernet**. Jeśli połączenie jest aktywne, wyświetlane są tu jego szczegóły, takie jak adres IP i brama.

=== "Repeater"

    1. Zaloguj się do panelu administracyjnego HaLowLink 2 i przejdź do **INTERNET** -> sekcja **Repeater**.
    2. Kliknij **Connect** i wyszukaj pobliskie sieci Wi-Fi.
    3. Wybierz sieć Wi-Fi routera nadrzędnego z listy dostępnych sieci, wprowadź prawidłowe hasło i połącz się.
    4. Gdy połączenie jest aktywne, dioda stanu HaLowLink 2 świeci ciągłym zielonym światłem, a na stronie INTERNET wyświetlane są szczegóły połączenia Repeater, takie jak adres IP i brama.

### 5. Połącz się z HaLowLink 2 {#5-connect-to-halowlink-2}

Podłącz kamerę, czujnik, komputer lub inne urządzenie do HaLowLink 2 przez **kabel Ethernet**, **Wi-Fi 2.4 GHz** lub **Wi-Fi HaLow w paśmie poniżej 1 GHz**.

Sprawdź, czy podłączone urządzenia mają dostęp do sieci. Jeśli sygnał HaLow jest słaby lub niestabilny, zbliż urządzenia do siebie i odsuń je od dużych przeszkód oraz metalowych szaf.

*Zasięg Wi-Fi HaLow może wynosić do 1 km (0.6 mili), zależnie od przeszkód, zakłóceń i warunków instalacji.*

## Rozszerzenie zasięgu za pomocą jednej jednostki {#using-a-single-unit-to-extend-coverage}

Jeśli główny router nie obsługuje Wi-Fi w paśmie poniżej 1 GHz, jego zasięg może być niewystarczający do połączenia z odległymi urządzeniami IoT. Dodaj router HaLowLink 2, aby rozszerzyć zasięg dzięki modułowi radiowemu HaLow w paśmie poniżej 1 GHz, który może sięgać do 1 km (0.6 mili). Pozwala to utrzymać połączenie z odległymi kamerami, czujnikami i innymi urządzeniami inteligentnymi.

![Topologia z jedną jednostką](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

Jak pokazano powyżej, **HaLowLink 2** `192.168.20.0/24` łączy się z głównym routerem nadrzędnym **GL-BE9300 Flint 3** `192.168.8.0/24` przez kabel Ethernet lub Wi-Fi. W przypadku połączenia Wi-Fi skonfiguruj go jako repeater. Dzięki temu urządzenia, takie jak kamery i czujniki, mogą nadal łączyć się z Wi-Fi w paśmie 2.4 GHz lub poniżej 1 GHz, nawet z dużej odległości.

## Połączenie na większą odległość za pomocą dwóch jednostek {#using-two-units-for-further-distance}

Jeśli kamery, czujniki i inne urządzenia IoT znajdują się zbyt daleko od głównego budynku, możesz zastosować parę jednostek HaLowLink 2. Jednostka główna łączy się z Internetem przez Ethernet. Jednostka zdalna łączy się z nią przez Wi-Fi HaLow w paśmie poniżej 1 GHz o zasięgu do 1 km* i udostępnia Wi-Fi 2.4 GHz w odległej lokalizacji.

![Topologia z dwiema jednostkami](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*Zasięg Wi-Fi HaLow może wynosić do 1 km (0.6 mili), zależnie od przeszkód, zakłóceń i warunków instalacji.*

!!! note "Sprawdź konflikty podsieci"

    Korzystając z dwóch jednostek HaLowLink 2, upewnij się, że router nadrzędny (jeśli jest używany), główna jednostka HaLowLink 2 i zdalna jednostka HaLowLink 2 używają osobnych podsieci LAN. Jeśli jednostka zgłasza konflikt, otwórz na niej **NETWORK** -> **Subnet**, kliknij **Edit** w sekcji **Main Network** i zmień **Router IP Address**, aby użyć wolnej podsieci.

    Na przykład zmień domyślny adres IP `192.168.8.1` na `192.168.20.1` tylko wtedy, gdy podsieć `192.168.20.0/24` nie jest już używana przez inny router w tej konfiguracji. Zastosuj zmianę, ponownie podłącz urządzenie i zaloguj się pod nowym adresem. Używaj tego adresu w kolejnych krokach konfiguracji.

## Lokalny dostęp do kamery {#local-camera-access}

Ta sekcja opisuje, jak uzyskać dostęp do kamery podłączonej do HaLowLink 2 z rejestratora NVR lub komputera w sieci LAN routera głównego. Wybierz jedną z poniższych metod.

![Topologia dostępu do kamery](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Zanim zaczniesz {#before-you-begin}

- Zaloguj się do routera głównego i routera HaLowLink 2.
- Zapisz adres IP WAN HaLowLink 2 przydzielony przez router główny. Może być potrzebny w dalszej części konfiguracji.
- Zapisz adres MAC i aktualny adres IP kamery.
- Sprawdź porty używane przez kamerę. Poniższa tabela zawiera typowe porty.

    | Port | Protokół | Przeznaczenie |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | Strumień wideo RTSP |
    | 80 / 8080 | TCP | Sterowanie HTTP / ONVIF |
    | 8000 | TCP | Strumieniowanie producenta (zależne od modelu) |
    | 3702 | UDP | ONVIF WS-Discovery (multicast `239.255.255.250`) |

### Metoda 1. Tryb Access Point {#method-1-access-point-mode}

W tej konfiguracji HaLowLink 2 działa jako punkt dostępowy z wyłączonymi funkcjami NAT i DHCP, a router główny obsługuje NAT i pełni funkcję serwera DHCP. Wszystkie urządzenia podłączone do routera głównego i HaLowLink 2 otrzymują adresy od routera głównego i należą do tej samej podsieci.

**Uwaga**: Po przełączeniu w tryb Access Point panel administracyjny HaLowLink 2 nie będzie dostępny pod pierwotnym adresem IP LAN. Zaloguj się do routera nadrzędnego, aby sprawdzić adres IP przydzielony HaLowLink 2, a następnie użyj tego adresu, aby uzyskać dostęp do jego panelu administracyjnego. Jeśli nie masz dostępu do routera nadrzędnego, przytrzymaj przycisk Reset na HaLowLink 2 przez **4 sekundy**, aby wrócić do domyślnego trybu Router.

Wykonaj poniższe kroki, aby ustawić HaLowLink 2 jako punkt dostępowy.

1. Podłącz port LAN routera głównego do portu WAN HaLowLink 2 za pomocą kabla Ethernet. Pozostaw port LAN routera HaLow niepodłączony.

2. Zaloguj się do panelu administracyjnego HaLowLink 2 i przejdź do **NETWORK** -> **Network Mode**. Wybierz tryb **Access Point** i kliknij **Apply**.

3. Zaloguj się do routera głównego i utwórz rezerwację DHCP dla zdalnej kamery. Przydziel jej stały adres IP w głównej podsieci, np. `192.168.8.100`, aby uniknąć zmian adresu IP po ponownym uruchomieniu routera lub kamery.

4. Dodaj kamerę do NVR automatycznie za pomocą wykrywania lub ręcznie, podając adres IP.

**Uwaga:** Ta metoda zachowuje automatyczne wykrywanie ONVIF i mDNS, ponieważ wszystkie urządzenia pozostają w tej samej domenie rozgłoszeniowej.

### Metoda 2. Podwójny NAT z przekierowaniem portów {#method-2-double-nat-with-port-forwarding}

Użyj tej metody, jeśli chcesz zachować osobną podsieć HaLowLink 2, na przykład w celu odizolowania ruchu rozgłoszeniowego.

HaLowLink 2 i router główny zachowują funkcje NAT i DHCP, co powoduje podwójny NAT w tej konfiguracji sieci.

1. Podłącz port LAN routera głównego do portu WAN HaLowLink 2 za pomocą kabla Ethernet. Pozostaw port LAN routera HaLow niepodłączony.

    Jeśli wolisz połączenie Wi-Fi między routerem głównym a HaLowLink 2, skonfiguruj HaLowLink 2 jako repeater.

2. Zaloguj się do panelu administracyjnego HaLowLink 2 i przejdź do **NETWORK** -> **Subnet**. Kliknij **Edit** w sekcji **Main Network** i znajdź **Address Reservation**.

3. Utwórz rezerwację DHCP dla kamery i przydziel jej stały adres IP, np. `192.168.20.100`, aby uniknąć zmian adresu IP po ponownym uruchomieniu routera lub kamery.

4. Otwórz **SECURITY** -> **Port Forwarding**. Utwórz reguły przekierowania dla każdego portu wymaganego przez NVR.

    Na przykład przekieruj `HaLowLink 2's WAN IP:554` na `Camera's IP:554`. Powtórz tę czynność dla portów HTTP, ONVIF i strumieniowania producenta. Nie przekierowuj portów kamery do Internetu.

5. W NVR dodaj kamerę ręcznie, używając przekierowanego adresu, np. `rtsp://HaLowLink 2's WAN IP:554/...`.

### Sprawdź połączenie {#verify-connection}

Jeśli używasz metody 1, uruchom `ping <camera-ip>` z NVR lub komputera podłączonego do routera głównego.

Jeśli używasz metody 2, przetestuj przekierowany port RTSP z NVR lub komputera podłączonego do routera głównego, np. poleceniem `nc -vz <halowlink2-wan-ip> 554`. Otwórz przekierowany adres URL RTSP w VLC, aby sprawdzić, czy strumień jest odtwarzany.

## Internet {#internet}

Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego HaLowLink 2.

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem, stan Wi-Fi oraz liczbę podłączonych urządzeń. Pozwala również skonfigurować dwa połączenia internetowe: Ethernet i Repeater. Kreator Setup Wizard prowadzi przez konfigurację dostępu do Internetu. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## Sieć bezprzewodowa {#wireless}

Po lewej stronie panelu administracyjnego przejdź do **WIRELESS**.

Strona Wireless umożliwia konfigurację różnych sieci Wi-Fi, w tym Main Network, HaLow Network (poniżej 1 GHz), Guest Network i IoT Network. Obsługiwane pasma Wi-Fi zależą od modelu. Więcej informacji znajdziesz w artykule [Wireless](../../interface_guide/wireless.md).

## Klienci {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Clients wyświetla informacje o podłączonych urządzeniach. Dla każdego klienta pokazuje nazwę, adresy IP i MAC, prędkości pobierania i wysyłania oraz łączny ruch. Umożliwia również zablokowanie klienta lub wykonanie innych działań. Więcej informacji znajdziesz w artykule [Clients](../../interface_guide/clients.md).

## Usługi chmurowe {#cloud-services}

Po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account umożliwia łączenie urządzeń i usług chmurowych oraz zarządzanie nimi. Zapewnia płynny dostęp do GoodCloud i glinet App oraz bezpieczne i wygodniejsze korzystanie z nich. Ułatwia to zarządzanie siecią z dowolnego miejsca i o dowolnej porze. Więcej informacji znajdziesz w artykule [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} umożliwia łatwy zdalny dostęp do routerów GL.iNet i zarządzanie nimi. Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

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

    OpenVPN to protokół VPN typu open source, który wykorzystuje techniki wirtualnej sieci prywatnej do ustanawiania bezpiecznych połączeń site-to-site lub punkt-punkt.

    HaLowLink 2 i inne routery GL.iNet obsługują protokół OpenVPN i mogą być skonfigurowane jako serwer OpenVPN. Więcej informacji znajdziesz w artykule [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® to prosty, szybki i nowoczesny VPN, który wykorzystuje najnowsze techniki kryptograficzne. Jego celem jest większa szybkość, prostota, lekkość i użyteczność niż IPSec, bez związanej z nim złożoności.

    HaLowLink 2 i inne routery GL.iNet obsługują protokół WireGuard i mogą być skonfigurowane jako serwer WireGuard. Więcej informacji znajdziesz w artykule [WireGuard Server](../../interface_guide/wireguard_server.md).

## Sieć {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN umożliwia konfigurację połączeń internetowych Ethernet i Repeater. W trybie Failover, jeśli aktywne połączenie ulegnie awarii, router automatycznie przełączy się na drugie dostępne połączenie. Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    Strona Subnet umożliwia centralną konfigurację sieci Main Network, Guest Network, IoT Network i niestandardowych sieci VLAN oraz zarządzanie nimi. Możesz tworzyć wiele podsieci i zarządzać nimi, aby izolować różne typy urządzeń lub ruchu. Więcej informacji znajdziesz w artykule [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    Strona Ethernet Port wyświetla wszystkie interfejsy routera. Możesz sprawdzać stan połączenia każdego interfejsu, zarządzać rolami portów Ethernet (WAN lub LAN) oraz wyświetlać szczegóły portów, takie jak adres MAC, wynegocjowana prędkość i bieżący stan łącza. Możesz również przypisywać interfejsy fizyczne do dowolnych utworzonych podsieci. Więcej informacji znajdziesz w artykule [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "DNS"

    Strona DNS umożliwia ustawianie własnych serwerów DNS, włączenie ochrony przed atakami DNS rebinding, nadpisywanie ustawień DNS wszystkich klientów oraz zezwolenie własnym serwerom DNS na zastępowanie DNS VPN. Możesz używać serwerów DNS pobranych automatycznie z urządzeń nadrzędnych lub ręcznie wskazać własne. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns.md).

<br>

=== "IPv6"

    IPv6 (Internet Protocol version 6) to najnowsza wersja protokołu internetowego zaprojektowana jako następca IPv4. Oferuje znacznie większą przestrzeń adresową, pozwalającą na praktycznie nieograniczoną liczbę unikalnych adresów IP, co jest niezbędne przy rosnącej liczbie urządzeń podłączonych do Internetu. Więcej informacji znajdziesz w artykule [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping to technika optymalizacji sieci stosowana w przełącznikach Ethernet do zarządzania ruchem multicast i kontrolowania go. Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Tryb sieciowy określa ustawienia, które decydują o sposobie połączenia urządzenia z siecią i komunikacji z innymi urządzeniami. Więcej informacji znajdziesz w artykule [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    Przyspieszenie sieciowe może zmniejszyć obciążenie procesora i przyspieszyć przekazywanie pakietów. Więcej informacji znajdziesz w artykule [Network Acceleration](../../interface_guide/network_acceleration.md).

## Kontrola ruchu {#flow-control}

Po lewej stronie panelu administracyjnego przejdź do **FLOW CONTROL**. Tutaj możesz włączyć Parental Control.

Funkcja ta pozwala ustawić godziny blokowania Internetu na urządzeniach często używanych przez dziecko, np. smartfonach i tabletach, oraz blokować nieodpowiednie aplikacje i witryny, chroniąc jakość snu dziecka i jego środowisko online. Więcej informacji znajdziesz w artykule [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Bezpieczeństwo {#security}

Po lewej stronie panelu administracyjnego przejdź do **SECURITY**.

=== "Port Forwarding"

    Przekierowanie portów umożliwia zdalnym serwerom i urządzeniom w Internecie dostęp do urządzeń w sieci prywatnej. Więcej informacji znajdziesz w artykule [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Admin Access umożliwia konfigurację różnych ustawień zabezpieczeń w celu ochrony sieci i routera przed nieautoryzowanym dostępem. Ta strona zawiera następujące opcje:

    * Local Access Control: Zarządzaj dostępem do interfejsu routera z urządzeń podłączonych do sieci lokalnej i ograniczaj go.
    * Remote Access Control: Konfiguruj i ograniczaj dostęp do interfejsu routera ze zdalnych lokalizacji przez Internet, zwiększając ochronę przed zagrożeniami zewnętrznymi.
    * Open Ports on Router: Kontroluj otwarte porty routera, ograniczając potencjalne luki w zabezpieczeniach i nieautoryzowany dostęp.

    Więcej informacji znajdziesz w artykule [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Strona NAT Mode umożliwia włączenie lub wyłączenie Full Cone NAT i SIP ALG. Więcej informacji znajdziesz w artykule [NAT Mode](../../interface_guide/nat_settings.md).

## Aplikacje {#applications}

Po lewej stronie panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Wtyczka to komponent oprogramowania, który dodaje określone funkcje do istniejącego programu komputerowego, umożliwiając jego dostosowanie i rozszerzenie. Więcej informacji znajdziesz w artykule [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatycznie wykrywa i aktualizuje adres IP powiązany z domeną w czasie rzeczywistym. Przypisuje nazwę domeny do dynamicznego publicznego adresu IP routera, umożliwiając zdalny dostęp do sieci bez stałego adresu IP. Więcej informacji znajdziesz w artykule [Dynamic DNS](../../interface_guide/ddns.md).

## System {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Overview zapewnia kompleksowy przegląd bieżącego stanu routera i wskaźników jego wydajności. Możesz na niej sprawdzić:

    * CPU Average Load: Monitoruj średnie obciążenie procesora routera, aby ocenić wydajność i wykryć potencjalne wąskie gardła.
    * Memory Usage: Sprawdź zużycie pamięci routera, aby zarządzać zasobami.
    * LED Control: Włączaj i wyłączaj diody routera, dostosowując wskaźniki wizualne urządzenia.
    * Flash Usage: Sprawdź wykorzystanie pamięci flash, aby zapewnić wystarczającą ilość miejsca na firmware i dane konfiguracyjne.
    * Device Info: Sprawdź szczegółowe informacje o systemie routera, takie jak czas pracy, nazwa hosta, model, architektura, wersja OpenWrt, wersja jądra, identyfikator urządzenia, adres MAC urządzenia i numer seryjny urządzenia.
    * External Storage: Sprawdź stan zewnętrznych urządzeń pamięci masowej podłączonych do routera, np. dysków USB lub kart TF.

    Te funkcje dostarczają informacji i narzędzi potrzebnych do skutecznego zarządzania działaniem routera i monitorowania go. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Admin Password umożliwia zarządzanie hasłem interfejsu administracyjnego routera, tak aby tylko upoważnieni użytkownicy mogli zmieniać ustawienia. Więcej informacji znajdziesz w artykule [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Strona Upgrade służy do aktualizacji firmware routera do najnowszej wersji, zapewniającej poprawę wydajności, bezpieczeństwa i nowe funkcje. Oferuje dwie opcje aktualizacji:

    * Firmware Online Upgrade: Automatycznie sprawdź dostępność najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Firmware Local Upgrade: Ręcznie prześlij plik firmware z komputera, aby zaktualizować router, wybierając wersję i czas aktualizacji.

    Opcje te pozwalają korzystać z najnowszych ulepszeń i poprawek. Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    Strona Scheduled Tasks umożliwia automatyzację różnych funkcji routera zgodnie z określonym harmonogramem, zwiększając wygodę i efektywność. Najważniejsze funkcje to:

    * LED Display Schedule: Ustaw harmonogram automatycznego włączania i wyłączania diod routera, ograniczając zanieczyszczenie światłem w określonych godzinach.
    * Schedule Reboot: Skonfiguruj automatyczne ponowne uruchamianie routera w określonych odstępach czasu, aby utrzymać wydajność i stabilność.
    * Wi-Fi Status Schedule: Ustaw harmonogram sterowania Wi-Fi 2.4GHz, aby lepiej zarządzać dostępnością sieci i zużyciem energii.

    Te opcje dają większą kontrolę nad działaniem routera, umożliwiając dostosowanie go do własnych potrzeb i preferencji. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie prawidłowej strefy czasowej routera, aby wszystkie zaplanowane zadania, dzienniki i zdarzenia systemowe miały dokładne znaczniki czasu zgodne z czasem lokalnym. Jest to kluczowe dla prowadzenia poprawnych zapisów i prawidłowego wykonywania konfiguracji zależnych od czasu. Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    Strona Reset Firmware umożliwia przywrócenie domyślnych ustawień bieżącej wersji firmware routera, usuwając wszystkie konfiguracje użytkownika. Proces ten przywraca ustawienia domyślne aktualnie zainstalowanej wersji firmware. Może pomóc w rozwiązywaniu uporczywych problemów lub rozpoczęciu pracy od konfiguracji domyślnej bieżącego firmware. Więcej informacji znajdziesz w artykule [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Strona Log zapewnia dostęp do dzienników rejestrujących działania i zdarzenia routera, pomagając w rozwiązywaniu problemów i monitorowaniu wydajności. Zawiera:

    * System Log: Szczegółowe dzienniki zdarzeń i działań na poziomie systemu.
    * Kernel Log: Dzienniki operacji i zdarzeń jądra.
    * Crash Log: Zapisy awarii i błędów systemu, pomocne w diagnozowaniu poważnych problemów.
    * Cloud Log: Dzienniki interakcji i działań związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log: Dzienniki serwera internetowego Nginx, jeśli jest używany przez router, zawierające szczegóły ruchu internetowego i operacji serwera.

    Strona zawiera również przycisk Export Log, który pozwala wyeksportować wszystkie zebrane dzienniki do analizy przez pomoc techniczną. Funkcja ta jest przydatna w diagnozowaniu złożonych problemów i uzyskiwaniu profesjonalnej pomocy. Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji przez interfejs OpenWrt LuCI. Doświadczeni użytkownicy mogą dostosowywać ustawienia i funkcje routera wykraczające poza podstawowy interfejs. Obejmuje to szczegółową konfigurację sieci, ustawienia zapory i inne zaawansowane modyfikacje systemu. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).
