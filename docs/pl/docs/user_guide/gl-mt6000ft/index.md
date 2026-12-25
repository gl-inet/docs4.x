# Podręcznik użytkownika Fortify (GL-MT6000) {#fortify-gl-mt6000-user-guide}

## Przegląd produktu {#product-overview}

Fortify (GL-MT6000) to router Wi-Fi 6 pod wspólną marką wydany wspólnie przez GL.iNet i ExpressVPN. Do każdej jednostki dołączona jest bezpłatna roczna subskrypcja ExpressVPN. Użytkownicy mogą wykupić subskrypcję i połączyć swoje konta bezpośrednio w internetowym panelu administracyjnym routera. Gdy tunel ExpressVPN jest połączony, router szyfruje ruch i kieruje go przez ten tunel zgodnie z ustawieniami polityk VPN.

![fortify gl-mt6000](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000-fortify_interface.png){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

- 1 x Fortify (GL-MT6000)
- 1 x Instrukcja obsługi
- 1 x Przewodnik aktywacji ExpressVPN
- 1 x Kabel Ethernet
- 1 x Zasilacz
- 1 x Karta z podziękowaniem
- 1 x Przejściówka (zależnie od kraju dostawy)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/unboxing.png){class="glboxshadow"}

Obejrzyj poniżej film z rozpakowania Fortify.

<iframe width="560" height="315" src="https://www.youtube.com/embed/IQEfj7Hff7U" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Jak skonfigurować Fortify {#how-to-set-up-fortify}

Obejrzyj ten film konfiguracyjny lub wykonaj poniższe kroki.

<iframe width="560" height="315" src="https://www.youtube.com/embed/FymI3LCRMTA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Włącz {#1-power-on}

Złóż razem dwuczęściowy zasilacz. Podłącz go do routera Fortify i podłącz do gniazdka. Uruchomi się automatycznie.

### 2. Podłącz urządzenie {#2-connect-device}

Podłącz urządzenie (np. komputer, laptop lub smartfon) do routera przez Wi-Fi lub Ethernet.

- Ethernetu

    Podłącz urządzenie do portu LAN routera za pomocą kabla Ethernet.

- Wi-Fi

    Na swoim urządzeniu przejdź do Ustawienia -> WLAN, znajdź nazwę sieci Wi-Fi swojego routera na liście dostępnych sieci i wprowadź hasło, aby dołączyć do sieci. Domyślną nazwę sieci i hasło można znaleźć na etykiecie routera.

### 3. Zaloguj się do internetowego panelu administracyjnego {#3-log-in-to-web-admin-panel}

Otwórz przeglądarkę internetową, wpisz `192.168.8.1` w pasku adresu i zaloguj się. W prawym górnym rogu wybierz swój język, ustaw hasło administratora, a następnie kliknij **Next**. Hasło musi mieć długość 10–63 znaków i zawierać co najmniej dwa z następujących elementów: wielkie litery, małe litery, cyfry i symbole specjalne.

![fortify login1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/login1.png){class="glboxshadow"}

Skonfiguruj Wi-Fi. Pamiętaj, że jeśli zmienisz informacje o Wi-Fi, konieczne będzie ponowne połączenie urządzenia z siecią Wi-Fi routera przy użyciu zaktualizowanych danych uwierzytelniających.

![fortify login2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/login2.png){class="glboxshadow"}

### 4. Konfiguracja Internetu {#4-internet-setup}

**Uwaga:** Poniższe instrukcje dotyczą użytkowników konfigurujących router za pośrednictwem internetowego panelu administracyjnego GL.iNet. Jeśli wolisz aplikację [GL.iNet](https://www.gl-inet.com/pages/app#download-app-glinet){target="_blank"}, pobierz ją i postępuj zgodnie z instrukcjami wyświetlanymi na ekranie.

Skonfiguruj Fortify, korzystając z jednej z obsługiwanych metod połączenia internetowego: Ethernet, Repeater, Tethering i Cellular. Jeśli chcesz korzystać z funkcji [Multi-WAN](../../interface_guide/multi-wan.md), skonfiguruj więcej niż jedno połączenie internetowe.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_ethernet.png){class="glboxshadow"}

    Podłącz kabel Ethernet pomiędzy portem WAN routera Fortify a urządzeniem nadrzędnym, takim jak modem.

    Po pomyślnym nawiązaniu połączenia z Internetem dioda LED routera zacznie świecić na biało.

    Szczegółowe instrukcje można znaleźć w [Podłączanie do Internetu za pomocą kabla Ethernet](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_repeater.png){class="glboxshadow"}

    1. W panelu administracyjnym WWW przejdź do sekcji INTERNET -> Repeater i kliknij **Connect**.
    2. Wybierz Wi-Fi z dostępnych sieci.
    3. Wprowadź hasło, a następnie kliknij **Apply**.

    Po pomyślnym nawiązaniu połączenia z Internetem dioda LED routera zacznie świecić na biało.

    Szczegółowe instrukcje można znaleźć w artykule [Połącz się z Internetem przez istniejącą sieć Wi-Fi](../../interface_guide/internet_repeater.md).

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_tethering.png){class="glboxshadow"}

    1. Podłącz smartfon do portu USB routera za pomocą kabla USB.
    2. Na smartfonie przejdź do Ustawień i włącz Tethering przez USB. W przypadku iPhone'a zaufaj temu urządzeniu i włącz Hotspot osobisty.
    3. W panelu administracyjnym WWW przejdź do sekcji INTERNET -> Tethering i kliknij **Connect**.

    Po pomyślnym nawiązaniu połączenia z Internetem dioda LED routera zacznie świecić na biało.

    Szczegółowe instrukcje można znaleźć w artykule [Połącz się z Internetem przez tethering przez USB](../../interface_guide/internet_tethering.md).

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt6000-fortify/mt6000_cellular.png){class="glboxshadow"}

    Podłącz modem komórkowy USB do portu USB routera. Jest to przydatne do udostępniania Internetu z modemu USB wszystkim podłączonym urządzeniom.

    Po pomyślnym nawiązaniu połączenia z Internetem dioda LED routera zacznie świecić na biało.

    Szczegółowe instrukcje można znaleźć w [Połącz się z Internetem przez sieć komórkową](../../interface_guide/internet_cellular.md).

---

Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego routera Fortify.

## Internet {#internet}

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem, stan Wi-Fi oraz liczbę podłączonych urządzeń. W zależności od modelu routera pozwala również skonfigurować maksymalnie cztery metody dostępu do Internetu: Ethernet, Repeater, Tethering i Cellular. Kreator Setup Wizard prowadzi przez konfigurację dostępu do Internetu.

Instrukcje konfiguracji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Po lewej stronie panelu administracyjnego przejdź do **DNS**.

Ustawienia DNS routera określają sposób tłumaczenia nazw domen na adresy IP. Na tej stronie możesz używać serwerów DNS pobranych automatycznie z urządzeń nadrzędnych lub ustawić własne. Możesz również konfigurować opcje DNS i edytować statyczne reguły hostów.

Instrukcje konfiguracji znajdziesz w artykule [DNS](../../interface_guide/dns_v4.11.md).

## Bezprzewodowe {#wireless}

Po lewej stronie panelu administracyjnego przejdź do **WIRELESS**.

Strona Bezprzewodowa umożliwia skonfigurowanie sieci Wi-Fi Fortify, w tym sieci głównej, sieci dla gości i sieci IoT. Każda sieć obsługuje pasma 2,4 GHz i 5 GHz.

Aby skonfigurować połączenie bezprzewodowe, patrz [Bezprzewodowe](../../interface_guide/wireless.md).

## Mesh {#mesh}

Po lewej stronie panelu administracyjnego przejdź do **MESH**.

Mesh to funkcja oparta na standardzie Wi-Fi EasyMesh™, która rozszerza zasięg Wi-Fi na cały dom i umożliwia płynny roaming. Jeśli masz kilka routerów GL.iNet, ustaw jeden jako router główny, a pozostałe jako węzły mesh, aby zapewnić płynny roaming Wi-Fi w całym domu.

Więcej informacji znajdziesz w sekcji [Mesh](../../interface_guide/mesh.md).

## Klienci {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Klienci wyświetla informacje o podłączonych urządzeniach, w tym nazwę urządzenia, typ połączenia, adresy IP i MAC, prędkość pobierania i wysyłania, ruch, a także zapewnia możliwość zablokowania określonego klienta jednym kliknięciem lub wykonania innych czynności.

Aby uzyskać szczegółowe informacje, zobacz [Klienci](../../interface_guide/clients.md).

## Usługi w chmurze {#cloud-services}

Po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account umożliwia łączenie urządzeń i usług chmurowych oraz zarządzanie nimi. Zapewnia łatwy dostęp do GoodCloud i glinet App, dzięki czemu można bezpiecznie i wygodnie zarządzać siecią z dowolnego miejsca i o każdej porze.

    Instrukcje konfiguracji zawiera strona [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zapewnia łatwy i prosty sposób zdalnego dostępu i zarządzania routerami GL.iNet.

    Szczegółowe informacje można znaleźć w [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS to zaawansowana funkcja sieciowa zaprojektowana z myślą o płynnym zdalnym dostępie i zarządzaniu urządzeniami. Funkcja GoodPAS wbudowana w routery GL.iNet korzysta z protokołu AmneziaWG z wbudowanym zaciemnianiem ruchu, aby zapewnić bezpieczne i stabilne połączenia.

    GoodPAS ustanawia bezpieczne połączenia między Main Node a co najmniej jednym Client Node. Router Fortify może działać jako Main Node w sieci domowej. Podłączone Client Nodes mogą uzyskiwać zdalny dostęp do tej sieci i kierować przez nią ruch internetowy.

    Instrukcje konfiguracji znajdziesz w artykule [GoodPAS](../../interface_guide/goodpas_4.11.md).

## VPN {#vpn}

Po lewej stronie panelu administracyjnego przejdź do **VPN**.

VPN (virtual private network) ustanawia bezpieczne, szyfrowane tunele ruchu pomiędzy Twoim urządzeniem lokalnym a serwerem VPN. Dodaje dodatkową warstwę prywatności i bezpieczeństwa do klienta VPN i umożliwia dostęp do zdalnej sieci serwerów VPN.

Fortify integruje się z [ExpressVPN](https://www.expressvpn.com/){target="_blank"}, umożliwiając aktywację połączenia ExpressVPN w ciągu kilku minut. Każde urządzenie Fortify jest objęte bezpłatną roczną subskrypcją ExpressVPN. Możesz wykupić subskrypcję i połączyć swoje konto ExpressVPN bezpośrednio w internetowym panelu administracyjnym routera. Gdy tunel ExpressVPN jest połączony, router szyfruje ruch i kieruje go przez ten tunel zgodnie z ustawieniami polityk VPN.

Aby skorzystać z bezpłatnej subskrypcji i skonfigurować tunel VPN, zapoznaj się z [Przewodnikiem aktywacji ExpressVPN](../../interface_guide/expressvpn_activation_guide.md).

Aby skonfigurować serwer OpenVPN, zapoznaj się z [Serwerem OpenVPN](../../interface_guide/openvpn_server.md).

Aby skonfigurować serwer WireGuard, patrz [Serwer WireGuard](../../interface_guide/wireguard_server.md).

## Sieć {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN to funkcja sieciowa, która umożliwia skonfigurowanie routera z wieloma połączeniami internetowymi (np. komórkowym, Repeater i Ethernet) jednocześnie. Jeśli Twoje obecne połączenie internetowe ulegnie awarii, router automatycznie przełączy się na inne połączenie internetowe. Zapewnia to płynny i nieprzerwany dostęp do Internetu.

    Aby uzyskać szczegółowe informacje, zobacz [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Strona LAN umożliwia centralną konfigurację sieci Main Network, Guest Network, IoT Network i niestandardowych sieci VLAN oraz zarządzanie nimi. Możesz tworzyć wiele podsieci i zarządzać nimi, aby izolować różne typy urządzeń lub ruchu.

    Więcej informacji znajdziesz w artykule [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    Strona Ethernet Port umożliwia sprawdzanie stanu połączenia każdego portu, zarządzanie rolami portów Ethernet (WAN/LAN) oraz wyświetlanie szczegółów, takich jak adres MAC i wynegocjowana prędkość. Możesz również przypisywać porty fizyczne do dowolnych utworzonych podsieci.

    Aby uzyskać szczegółowe informacje, zobacz [Port Ethernet](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6, czyli protokół internetowy w wersji 6, to najnowsza wersja protokołu internetowego zaprojektowana w celu zastąpienia protokołu IPv4. Zapewnia znacznie większą przestrzeń adresową, pozwalając na praktycznie nieograniczoną liczbę unikalnych adresów IP, co jest niezbędne do obsługi rosnącej liczby urządzeń podłączonych do Internetu.

    Aby uzyskać szczegółowe informacje, zobacz [IPV6](../../interface_guide/ipv6.md).

<br>

=== "IGMP Snooping"

    IGMP snooping to technika optymalizacji sieci stosowana w przełącznikach Ethernet do zarządzania i kontrolowania ruchu multiemisji.

    Aby uzyskać szczegółowe informacje, zobacz [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Tryb sieciowy odnosi się do ustawień konfiguracyjnych określających sposób, w jaki urządzenie łączy się z siecią i komunikuje się z innymi urządzeniami.

    Aby skonfigurować tryb sieciowy, patrz [Tryb sieciowy](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway rozszerza funkcjonalność głównego routera o funkcje, których może nie mieć, w tym AdGuard Home, szyfrowany DNS i VPN.

    Informacje na temat konfigurowania bramy typu drop-in można znaleźć w artykule [Jak skonfigurować bramkę typu drop-in](../../tutorials/how_to_set_up_drop_in_gateway.md).

=== "Network Acceleration"

    Przyspieszenie sieci może zmniejszyć obciążenie procesora i przyspieszyć przekazywanie pakietów ruchu.

    Aby skonfigurować przyspieszenie sieci, zapoznaj się z [Przyspieszenie sieci](../../interface_guide/network_acceleration.md).

## Kontrola przepływu {#flow-control}

Po lewej stronie panelu administracyjnego przejdź do **FLOW CONTROL**.

=== "Network Quality"

    Panel Network Quality monitoruje jakość połączenia internetowego w czasie rzeczywistym. Ocenia szybkość reakcji, opóźnienia i wydajność DNS, wykrywając zerwania połączenia i utratę pakietów. Te wskaźniki pomagają identyfikować niestabilność sieci i problemy z łącznością, których same testy przepustowości mogą nie wykryć.

    Więcej informacji znajdziesz w sekcji [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Data Statistics oferuje inteligentny panel analiz ruchu, który kategoryzuje i wizualizuje wykorzystanie sieci przez aplikacje, pomagając monitorować ruch w czasie rzeczywistym i historyczny, co zapewnia lepszą świadomość i kontrolę sieci.

    Aby uzyskać szczegółowe informacje, zobacz [Statystyki danych](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Filtr zawartości zapewnia inteligentne bezpieczeństwo w Internecie oparte na klasyfikacji opartej na DPI, automatycznie blokując szkodliwe lub złośliwe strony internetowe, aby utrzymać czystość i bezpieczeństwo sieci.

    Aby uzyskać szczegółowe informacje, zobacz [Filtr treści](../../interface_guide/content_filter.md).

<br>

=== "QoS"

    QoS (Quality of Service) optymalizuje alokację przepustowości, nadając priorytet krytycznym działaniom (np. rozmowom wideo i grom) podczas przeciążenia sieci, redukując opóźnienia i poprawiając ogólną wydajność sieci. Należy pamiętać, że dotyczy to ruchu klientów lokalnych i ruchu tunelowego klienta VPN, ale nie ruchu odbieranego, gdy router działa jako serwer VPN.

    Aby uzyskać szczegółowe informacje, zobacz [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) inteligentnie zarządza ruchem sieciowym routera, aby zminimalizować opóźnienia i „przepełnienie bufora”, zapewniając płynniejszą grę i połączenia głosowe.

    Szczegółowe informacje można znaleźć w [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control umożliwia zarządzanie aktywnością dzieci w Internecie za pomocą elastycznych harmonogramów i ograniczeń treści. Możesz jednym kliknięciem blokować nieodpowiednie aplikacje i witryny lub w razie potrzeby ręcznie wprowadzać domeny.

    Aby uzyskać szczegółowe informacje, zobacz [Kontrola rodzicielska](../../interface_guide/parental_control_v4.9.md).

## Bezpieczeństwo {#security}

Po lewej stronie panelu administracyjnego przejdź do **SECURITY**.

=== "Security Scan"

    Security Scan przeprowadza kontrolę bezpieczeństwa routera. Ocenia jego ustawienia zabezpieczeń i generuje wynik oceny bezpieczeństwa wraz z alertami o zagrożeniach i sugestiami optymalizacji. Możesz dostosować konfigurację na podstawie wyników skanowania, aby poprawić bezpieczeństwo routera.

    Więcej informacji znajdziesz w sekcji [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    ACL, skrót od listy kontroli dostępu, umożliwia tworzenie reguł zarządzania ruchem sieciowym w oparciu o protokoły połączeń, adresy urządzeń i porty. Kontroluje, czy zezwolić, czy zablokować dostęp do sieci. Jeśli istnieje konflikt wielu reguł ACL, system stosuje tę, która ma wyższy priorytet.

    Aby uzyskać szczegółowe informacje, zobacz [ACL](../../interface_guide/acl.md).

=== "Port forwarding"

    Przekierowanie portów umożliwia zdalnym serwerom i urządzeniom w Internecie dostęp do urządzeń w sieci prywatnej.

    Aby uzyskać szczegółowe informacje, zobacz [Przekierowanie portów](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    UPnP (Universal Plug and Play) umożliwia zgodnym urządzeniom i aplikacjom w sieci LAN automatyczne żądanie mapowania portów na routerach GL.iNet. Mapowania te przekazują przychodzący ruch WAN na wskazane adresy IP i porty LAN, pozwalając klientom zewnętrznym łączyć się z usługami lokalnymi bez ręcznego konfigurowania reguł przekierowania portów.

    Więcej informacji znajdziesz w artykule [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Dostęp administracyjny umożliwia skonfigurowanie różnych ustawień zabezpieczeń w celu ochrony sieci i routera przed nieautoryzowanym dostępem. Na tej stronie dostępne są następujące opcje:

    * Kontrola dostępu: Zarządzaj i ograniczaj dostęp do interfejsu routera z urządzeń podłączonych do Twojej sieci lokalnej.
    * Zdalna kontrola dostępu: konfiguruj i ograniczaj dostęp do interfejsu routera ze zdalnych lokalizacji za pośrednictwem Internetu, zwiększając bezpieczeństwo przed zagrożeniami zewnętrznymi.
    * Otwórz porty na routerze: kontroluj, które porty są otwarte na routerze, ograniczając potencjalne luki w zabezpieczeniach i nieautoryzowany dostęp.

    Aby uzyskać szczegółowe informacje, zobacz [Dostęp administratora](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Strona Tryb NAT umożliwia włączenie lub wyłączenie funkcji Full Cone NAT i SIP ALG (Application Layer Gateway).

    Aby uzyskać szczegółowe informacje, zobacz [Tryb NAT](../../interface_guide/nat_settings.md).

## Aplikacje {#applications}

Po lewej stronie panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Wtyczka to składnik oprogramowania, który dodaje określone cechy lub funkcjonalności do istniejącego programu komputerowego, umożliwiając dostosowywanie i zwiększanie jego możliwości.

    Aby uzyskać szczegółowe informacje, zobacz [Wtyczki](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamiczny DNS (DDNS) automatycznie wykrywa i aktualizuje adres IP powiązany z domeną w czasie rzeczywistym. Mapuje nazwę domeny na dynamiczny publiczny adres IP routera, dzięki czemu możesz zdalnie uzyskiwać dostęp do swojej sieci bez statycznego adresu IP.

    Aby uzyskać szczegółowe informacje, zobacz [Dynamiczny DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Magazyn sieciowy oznacza scentralizowane rozwiązanie do przechowywania danych, które umożliwia wielu użytkownikom i urządzeniom dostęp do plików i udostępnianie ich w sieci.

    Aby uzyskać szczegółowe informacje, zobacz [Pamięć sieciowa](../../interface_guide/network_storage.md).

=== "AdGuard Home"

    AdGuard Home to ogólnosieciowe rozwiązanie blokujące reklamy i moduły śledzące, które działa jako serwer DNS i filtruje niechciane treści na wszystkich urządzeniach podłączonych do sieci domowej.

    Aby uzyskać szczegółowe informacje, zobacz [Strona główna AdGuard](../../interface_guide/adguardhome.md).

<br>

=== "Bark"

    Usługa [Bark](https://www.bark.us/){target="_blank"} może pomóc chronić cyfrowy świat Twojego dziecka i zapewnić kompleksową ochronę w Internecie. Zwykle wymaga płatnej subskrypcji. Jednakże w ramach partnerstwa GL.iNet z firmą Bark oferujemy bezpłatny plan Bark Home na urządzeniu Fortify (GL-MT6000), zapewniający zaawansowane monitorowanie i alerty bez dodatkowych kosztów.

    Aby uzyskać szczegółowe informacje, zobacz [Bark](../../interface_guide/bark.md).

=== "Tailscale"

    Tailscale to usługa VPN, dzięki której posiadane urządzenia i aplikacje są dostępne w dowolnym miejscu na świecie, bezpiecznie i bez wysiłku.

    Fortify (GL-MT6000) integruje się z Tailscale, umożliwiając dołączenie routera do wirtualnej sieci Tailscale. Po podłączeniu możesz uzyskać do niego zdalny dostęp, w tym do zasobów sieci WAN i LAN.

    Aby uzyskać szczegółowe informacje, zapoznaj się z [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier to rozwiązanie sieciowe definiowane programowo, które umożliwia użytkownikom tworzenie bezpiecznych sieci wirtualnych za pośrednictwem Internetu, łącząc urządzenia tak, jakby znajdowały się w tej samej sieci lokalnej.

    Aby uzyskać szczegółowe informacje, zobacz [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor (nazwa pochodzi od The Onion Router) to bezpłatne oprogramowanie typu open source umożliwiające anonimową komunikację. Pomaga użytkownikom przeglądać Internet z zachowaniem prywatności.

    Szczegóły znajdziesz w [Tor](../../interface_guide/tor.md).

## Systemu {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Przegląd zawiera kompleksowy przegląd bieżącego stanu i wskaźników wydajności routera. Na tej stronie możesz zobaczyć:

    * Średnie obciążenie procesora: Monitoruj średnie obciążenie procesora routera, pomagając ocenić wydajność i zidentyfikować potencjalne wąskie gardła.
    * Użycie pamięci: Sprawdź, ile pamięci routera jest zajęte, pomagając w zarządzaniu zasobami.
    * Sterowanie diodami LED: włącza lub wyłącza diody LED routera, umożliwiając dostosowanie wskaźników wizualnych urządzenia.
    * Użycie pamięci flash: Wyświetl wykorzystanie pamięci flash routera, sprawdzając, czy jest wystarczająca ilość miejsca na oprogramowanie sprzętowe i dane konfiguracyjne.
    * Informacje o urządzeniu: Uzyskaj dostęp do szczegółowych informacji o systemie routera, w tym o czasie pracy, nazwie hosta, modelu, architekturze, wersji OpenWrt, wersji jądra, identyfikatorze urządzenia, adresie MAC urządzenia i numerze seryjnym urządzenia.
    * Pamięć zewnętrzna: Sprawdź stan wszelkich zewnętrznych urządzeń pamięci masowej podłączonych do routera, takich jak dyski USB lub karty TF.

    Funkcje te zapewniają niezbędny wgląd i kontrolę, pomagając w skutecznym zarządzaniu i monitorowaniu działania routera.

    Aby uzyskać szczegółowe informacje, zobacz [Przegląd](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Hasło administratora umożliwia ustawienie lub zmianę hasła do interfejsu administracyjnego routera.

    Aby uzyskać szczegółowe informacje, zobacz [Hasło administratora](../../interface_guide/admin_password.md).

=== "Upgrade"

    Strona Aktualizacja służy do aktualizacji oprogramowania sprzętowego routera do najnowszej wersji, co zapewnia lepszą wydajność, bezpieczeństwo i nowe funkcje. Na tej stronie dostępne są dwie opcje:

    * Aktualizacja oprogramowania sprzętowego online: automatyczne sprawdzanie dostępności najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Lokalna aktualizacja oprogramowania sprzętowego: ręcznie prześlij plik oprogramowania sprzętowego z komputera, aby zaktualizować router, zapewniając kontrolę nad wersją i czasem aktualizacji.

    Aby uzyskać szczegółowe informacje, zobacz [Aktualizacja](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    Strona Zaplanowane zadania umożliwia automatyzację różnych funkcji routera w oparciu o wstępnie zdefiniowany harmonogram, zwiększając wygodę i wydajność. Najważniejsze funkcje na tej stronie obejmują:

    * Harmonogram wyświetlania LED: Ustaw harmonogram automatycznego włączania i wyłączania świateł LED routera, redukując zanieczyszczenie światłem w określonych porach.
    * Zaplanuj ponowne uruchomienie: Skonfiguruj router tak, aby automatycznie uruchamiał się ponownie w określonych odstępach czasu, pomagając zachować optymalną wydajność i stabilność.
    * Harmonogram stanu Wi-Fi 5 GHz / 2,4 GHz: Ustaw harmonogram kontroli pasma Wi-Fi 5 GHz / 2,4 GHz, co pozwala na lepsze zarządzanie dostępnością sieci i zużyciem energii.

    Te opcje planowania zapewniają większą kontrolę nad działaniem routera, zapewniając, że spełnia on Twoje specyficzne potrzeby i preferencje.

    Aby uzyskać szczegółowe informacje, zobacz [Zaplanowane zadania](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    Strona Strefa czasowa umożliwia ustawienie prawidłowej strefy czasowej routera, dzięki czemu wszystkie zaplanowane zadania, dzienniki i zdarzenia systemowe są dokładnie oznaczone czasem lokalnym. To ustawienie jest kluczowe dla zachowania precyzyjnych zapisów i prawidłowego wykonania konfiguracji opartych na czasie.

    Aby uzyskać szczegółowe informacje, zobacz [Strefa czasowa](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    Strona Resetuj oprogramowanie układowe umożliwia zresetowanie bieżącej wersji oprogramowania sprzętowego routera do ustawień domyślnych, usuwając wszystkie niestandardowe konfiguracje. Ten proces przywróci router do ustawień domyślnych aktualnie zainstalowanej wersji oprogramowania. Może to być przydatne do rozwiązywania utrzymujących się problemów lub rozpoczynania od nowa z domyślną konfiguracją bieżącego oprogramowania sprzętowego.

    Aby uzyskać szczegółowe informacje, zobacz [Resetuj oprogramowanie sprzętowe](../../interface_guide/reset_firmware.md).

=== "Log"

    Strona Dziennik zapewnia dostęp do różnych dzienników rejestrujących działania i zdarzenia routera, pomagając w rozwiązywaniu problemów i monitorowaniu wydajności. Ta strona zawiera:

    * Dziennik systemowy: szczegółowe dzienniki zdarzeń i działań na poziomie systemu.
    * Dziennik jądra: Dzienniki związane z operacjami i zdarzeniami jądra.
    * Dziennik awarii: Zapisy awarii i błędów systemu, przydatne do diagnozowania krytycznych problemów.
    * Cloud Log: Logi interakcji i działań związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Dziennik Nginx: Dzienniki z serwera WWW Nginx, jeśli są używane przez router, zawierające szczegółowe informacje o ruchu sieciowym i operacjach serwera.

    Dodatkowo na stronie znajduje się przycisk Eksportuj Log, pozwalający na eksport wszystkich zebranych logów do analizy przez wsparcie techniczne. Funkcja ta jest nieoceniona przy diagnozowaniu skomplikowanych problemów i uzyskaniu profesjonalnej pomocy.

    Aby uzyskać szczegółowe informacje, zobacz [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Ustawienia zaawansowane zapewnia dostęp do zaawansowanych opcji konfiguracji poprzez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom dostrojenie ustawień i funkcjonalności routera wykraczających poza podstawowe opcje interfejsu. Obejmuje to szczegółowe konfiguracje sieci, ustawienia zapory sieciowej i inne zaawansowane dostosowania systemu.

    Aby uzyskać szczegółowe informacje, zobacz [Ustawienia zaawansowane](../../interface_guide/advanced_settings.md).
