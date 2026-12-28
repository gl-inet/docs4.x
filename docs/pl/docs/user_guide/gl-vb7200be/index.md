# Podręcznik użytkownika Velica 7 Mesh Hub (GL-VB7200BE) {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## Przegląd produktu {#product-overview}

Velica 7 Mesh Hub (GL-VB7200BE) to dwupasmowy router Wi-Fi 7, który pełni funkcję routera głównego w systemie Velica 7 Mesh System. Zapewnia łączną prędkość Wi-Fi do 7.2 Gbps. Ma pięć portów Ethernet 2.5GbE, port USB 3.0 i ekran dotykowy o przekątnej 1.47 cala, na którym można sprawdzać stan sieci i zarządzać podstawowymi ustawieniami sieci Mesh. Możesz używać huba samodzielnie lub sparować go z węzłami Velica 7 Mesh Node, aby zwiększyć zasięg Wi-Fi. W zależności od warunków w domu możesz wybrać przewodowe lub bezprzewodowe łącze dosyłowe.

![Interfejs GL-VB7200BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## Ekran dotykowy {#touchscreen}

Przewijaj w poziomie lub przesuwaj palcem w lewo lub w prawo, aby obejrzeć poszczególne widoki ekranu dotykowego.

<div class="gl-touchscreen-gallery" role="region" aria-label="Widoki ekranu dotykowego" tabindex="0" markdown="1">

<figure markdown="1">

![Uruchamianie](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>Uruchamianie</figcaption>
</figure>

<figure markdown="1">

![Język](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>Wybierz język</figcaption>
</figure>

<figure markdown="1">

![Łączenie](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Połącz urządzenie z hubem przez Wi-Fi lub za pomocą kabla Ethernet, aby zakończyć wstępną konfigurację.</figcaption>
</figure>

<figure markdown="1">

![Internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>Stan czterech połączeń internetowych</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>Liczba węzłów połączonych z tym hubem. Dotknij <strong>Scan Nodes</strong>, aby wyszukać pobliskie węzły Mesh.</figcaption>
</figure>

<figure markdown="1">

![Test prędkości](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>Uruchom test prędkości, aby sprawdzić prędkość pobierania i wysyłania, ping oraz opóźnienia spowodowane nadmiernym buforowaniem (bufferbloat).</figcaption>
</figure>

<figure markdown="1">

![Jakość sieci](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Włącz funkcję Network Quality, aby monitorować w czasie rzeczywistym opóźnienia sieciowe, działanie DNS i utratę pakietów.</figcaption>
</figure>

<figure markdown="1">

![Dodatkowe ustawienia](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Zarządzaj dodatkowymi ustawieniami, w tym ustawieniami Wi-Fi, klientów, VPN i portów.</figcaption>
</figure>

<figure markdown="1">

![Blokada ekranu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>Przesuń palcem w dół od górnej krawędzi ekranu, aby dostosować jasność lub zablokować ekran.</figcaption>
</figure>

<figure markdown="1">

![Ekran po wybudzeniu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>Domyślnie po wybudzeniu na ekranie widać dzień tygodnia, datę i godzinę. Możesz dostosować ten widok w internetowym panelu administracyjnym.</figcaption>
</figure>

<figure markdown="1">

![Naprawa sieci](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption>Przytrzymaj przycisk <strong>Reset</strong> przez 4 sekundy, a następnie go zwolnij, aby naprawić sieć. Nie wyłączaj huba podczas naprawy.</figcaption>
</figure>

<figure markdown="1">

![Przywracanie ustawień fabrycznych](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption>Przytrzymaj przycisk <strong>Reset</strong> przez 10 sekund, a następnie go zwolnij, aby przywrócić ustawienia fabryczne huba. Nie wyłączaj huba podczas resetowania.</figcaption>
</figure>

</div>

## Jak skonfigurować Velica 7 Hub {#how-to-set-up-velica-7-hub}

Wybierz instrukcje odpowiednie dla zakupionego produktu.

- **Sam Velica 7 Mesh Hub.** Przejdź do sekcji [Konfiguracja pojedynczego huba](#set-up-a-single-hub).
- **Velica 7 Mesh System.** Jeśli masz zestaw zawierający jeden hub GL-VB7200BE i dwa węzły GL-VB3600BE, przejdź do sekcji [Konfiguracja systemu Mesh](#set-up-the-mesh-system).

### Konfiguracja pojedynczego huba {#set-up-a-single-hub}

1. Podłącz Velica 7 Mesh Hub do źródła sygnału internetowego, a następnie go włącz.

    Jeśli używasz modemu, odłącz jego zasilacz i odczekaj od 1 do 2 minut. Ponownie podłącz modem do zasilania i poczekaj około 2 minut, aż się uruchomi.

    Za pomocą kabla Ethernet połącz port LAN modemu z domyślnym portem **WAN** huba. Jeśli korzystasz z dostępu do Internetu przez ścienne gniazdo Ethernet, połącz to gniazdo bezpośrednio z domyślnym portem WAN huba.

    Następnie włącz hub za pomocą dołączonego zasilacza 12V/3A.

    ![Podłączanie modemu i włączanie zasilania](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. Połącz urządzenie (np. komputer stacjonarny, laptop lub smartfon) z hubem jedną z poniższych metod. Możesz też postępować zgodnie z instrukcjami na ekranie dotykowym huba.

    - **Ethernet.** Podłącz urządzenie do portu LAN huba za pomocą kabla Ethernet.  
        ![Połączenie klienta przez Ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Kod QR sieci Wi-Fi.** Zeskanuj kod QR z etykiety na spodzie huba i dotknij **Join**, gdy pojawi się odpowiedni komunikat.  
        ![Połączenie Wi-Fi przez kod QR](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Ręczne łączenie z Wi-Fi.** Znajdź domyślną sieć Wi-Fi na liście sieci w urządzeniu. Połącz się z nią za pomocą hasła Wi-Fi z etykiety na spodzie huba. Dokładną nazwę sieci huba znajdziesz na tej samej etykiecie.  
        ![Ręczne połączenie Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. Na podłączonym urządzeniu otwórz przeglądarkę internetową i wpisz [http://192.168.8.1](http://192.168.8.1){target="_blank"} w pasku adresu, aby uzyskać dostęp do internetowego panelu administracyjnego.

    W prawym górnym rogu wybierz preferowany język i utwórz hasło administratora.

    ![Hasło administratora](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    Następnie skonfiguruj sieci Wi-Fi i zakończ wstępną konfigurację.

    ![Konfiguracja Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    Możesz też zainstalować [aplikację GL.iNet](https://www.gl-inet.com/app/){target="_blank"}, połączyć telefon z siecią Wi-Fi huba i zalogować się na swoje konto. Dodaj nowe urządzenie i postępuj zgodnie z instrukcjami konfiguracji w aplikacji.

4. Sprawdź połączenie z Internetem.

    Otwórz stronę internetową na podłączonym urządzeniu, aby sprawdzić dostęp do Internetu. Stan połączenia możesz też sprawdzić na ekranie dotykowym huba lub w internetowym panelu administracyjnym.

    Jeśli nie udało się nawiązać połączenia, sprawdź modem i kabel Ethernet, a następnie ustawienia połączenia na stronie INTERNET w internetowym panelu administracyjnym. Więcej informacji znajdziesz w artykule [Konfiguracja połączenia Ethernet](../../interface_guide/internet_ethernet.md).

5. (Opcjonalnie) Jeśli wolisz inny sposób połączenia z Internetem, np. tryb wzmacniacza, tethering lub sieć komórkową, skorzystaj z odpowiedniej instrukcji poniżej.

    - [Konfiguracja połączenia w trybie wzmacniacza](../../interface_guide/internet_repeater.md)

    - [Konfiguracja tetheringu](../../interface_guide/internet_tethering.md)

    - [Konfiguracja połączenia komórkowego](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Konfiguracja systemu Mesh {#set-up-the-mesh-system}

Zestaw Velica 7 Mesh System zawiera **jeden hub GL-VB7200BE i dwa węzły GL-VB3600BE**. Wszystkie trzy urządzenia są fabrycznie sparowane, dzięki czemu dołączone węzły mogą automatycznie połączyć się z hubem.

1. Najpierw zakończ wstępną konfigurację huba zgodnie z instrukcjami w sekcji [Konfiguracja pojedynczego huba](#set-up-a-single-hub). Przed włączeniem węzłów upewnij się, że hub jest online.

2. Wybierz rodzaj łącza dosyłowego odpowiedni dla swojej instalacji.

    - **Bezprzewodowe łącze dosyłowe** (zalecane). Kabel Ethernet nie jest potrzebny. Umieść każdy węzeł w zasięgu sieci Wi-Fi huba, w miejscu, w którym chcesz poprawić zasięg.

    - **Przewodowe łącze dosyłowe** (opcjonalne). Za pomocą kabla Cat6/Cat6A lub wyższej kategorii połącz jeden z portów LAN huba z dowolnym portem Ethernet węzła. Jeśli korzystasz ze ściennego gniazda Ethernet, upewnij się, że jest ono połączone przewodem z siecią LAN huba.

3. Włącz każdy węzeł za pomocą dołączonego do niego zasilacza USB-C 5V/3A.

    Węzły automatycznie dołączą do sieci Mesh i zsynchronizują nazwę sieci Wi-Fi oraz hasło z hubem. Na ekranie dotykowym huba lub na stronie MESH w jego internetowym panelu administracyjnym sprawdź, czy oba węzły są online.

4. Połącz urządzenia z systemem Mesh przez Wi-Fi lub za pomocą kabli Ethernet. Teraz możesz korzystać z sieci Mesh Wi-Fi 7 w całym domu.

## Logowanie do internetowego panelu administracyjnego {#log-in-to-web-admin-panel}

Zaloguj się do internetowego panelu administracyjnego Velica 7, aby zarządzać dodatkowymi ustawieniami.

Najpierw połącz urządzenie (np. komputer stacjonarny, laptop lub smartfon) z siecią Mesh Velica 7 przez Wi-Fi lub za pomocą kabla Ethernet.

Następnie otwórz przeglądarkę internetową i wpisz `192.168.8.1` w pasku adresu, aby przejść do strony logowania. Wpisz hasło administratora, aby zalogować się do internetowego panelu administracyjnego Velica 7.

W kolejnych sekcjach opisano poszczególne menu na lewym pasku nawigacyjnym internetowego panelu administracyjnego.

## Internet {#internet}

Po lewej stronie internetowego panelu administracyjnego przejdź do **INTERNET**.

Na tej stronie sprawdzisz stan połączenia routera z Internetem, stan sieci Wi-Fi i liczbę podłączonych urządzeń. W zależności od modelu routera możesz skonfigurować do czterech metod dostępu do Internetu (Ethernet, tryb wzmacniacza, tethering i sieć komórkowa). Kreator Setup Wizard może przeprowadzić Cię przez konfigurację dostępu do Internetu. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Po lewej stronie internetowego panelu administracyjnego przejdź do **DNS**.

System nazw domen (DNS) tłumaczy nazwy domen na adresy IP, aby urządzenia mogły uzyskać dostęp do zasobów internetowych. Router przekazuje zapytania DNS z podłączonych urządzeń do nadrzędnego serwera rozpoznawania nazw, zwraca wyniki i może je przechowywać w lokalnej pamięci podręcznej.

Na tej stronie możesz wybrać serwery DNS automatycznie przypisane przez sieć nadrzędną lub wskazać własne serwery DNS. Możesz też skonfigurować opcje DNS i dodać statyczne wpisy hostów. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns_v4.11.md).

## Sieć bezprzewodowa {#wireless}

Po lewej stronie internetowego panelu administracyjnego przejdź do **WIRELESS**.

Na tej stronie możesz skonfigurować sieć Wi-Fi MLO, sieć główną, sieć gościnną i sieć IoT. Podczas tworzenia sieci Wi-Fi MLO wybierz oba pasma (2.4 GHz i 5 GHz). W przypadku sieci głównej, gościnnej i IoT możesz skonfigurować każde pasmo oddzielnie. Więcej informacji znajdziesz w artykule [Sieć bezprzewodowa](../../interface_guide/wireless.md).

## Mesh {#mesh}

Po lewej stronie internetowego panelu administracyjnego przejdź do **MESH**.

Funkcja Mesh opiera się na standardzie Wi-Fi EasyMesh™, rozszerza zasięg Wi-Fi w całym domu i umożliwia płynne przełączanie między punktami dostępu. Dwa węzły dołączone do zestawu Velica 7 Mesh System są fabrycznie sparowane z hubem i dołączają do sieci automatycznie podczas [konfiguracji systemu Mesh](#set-up-the-mesh-system). Ogólne informacje o zarządzaniu węzłami znajdziesz w artykule [Mesh](../../interface_guide/mesh.md#manage-nodes).

## Klienci {#clients}

Po lewej stronie internetowego panelu administracyjnego przejdź do **CLIENTS**.

Ta strona zawiera informacje o podłączonych urządzeniach. Dla każdego klienta wyświetla nazwę, adresy IP i MAC, prędkości pobierania i wysyłania oraz łączny ruch. Możesz też zablokować klienta lub wykonać inne czynności. Więcej informacji znajdziesz w artykule [Klienci](../../interface_guide/clients.md).

## Usługi w chmurze {#cloud-services}

Po lewej stronie internetowego panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GL.iNet Account"

    Konto GL.iNet umożliwia łączenie urządzeń i usług w chmurze oraz zarządzanie nimi. Zapewnia wygodny i bezpieczny dostęp do usługi GoodCloud oraz aplikacji glinet, co ułatwia zarządzanie siecią z dowolnego miejsca i w dowolnym czasie. Więcej informacji znajdziesz w artykule [Konto GL.iNet](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} umożliwia łatwy zdalny dostęp do routerów GL.iNet i zarządzanie nimi. Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS to zaawansowana funkcja sieciowa zapewniająca płynny zdalny dostęp i zarządzanie urządzeniami. Rozwiązanie zaprojektowano specjalnie do integracji z routerami GL.iNet i wykorzystuje ono protokół AmneziaWG z wbudowanym maskowaniem ruchu, aby zapewnić bezpieczne i stabilne połączenia. GoodPAS umożliwia zdalny dostęp do sieci domowej. Gdy router domowy pełni funkcję węzła wyjściowego GoodPAS, ruch internetowy wysyłany przez GoodPAS korzysta z publicznego adresu IP WAN tego routera. Więcej informacji znajdziesz w artykule [GoodPAS](../../interface_guide/goodpas.md).

## VPN {#vpn}

Po lewej stronie internetowego panelu administracyjnego przejdź do **VPN**.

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

    Velica 7 Mesh Hub i inne routery GL.iNet obsługują protokół OpenVPN i mogą być skonfigurowane jako serwer OpenVPN. Więcej informacji znajdziesz w artykule [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® to prosty, szybki i nowoczesny VPN, który wykorzystuje najnowsze techniki kryptograficzne. Jego celem jest większa szybkość, prostota, lekkość i użyteczność niż IPSec, bez związanej z nim złożoności.

    Velica 7 Mesh Hub i inne routery GL.iNet obsługują protokół WireGuard i mogą być skonfigurowane jako serwer WireGuard. Więcej informacji znajdziesz w artykule [WireGuard Server](../../interface_guide/wireguard_server.md).

## Sieć {#network}

Po lewej stronie internetowego panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN umożliwia skonfigurowanie kilku połączeń internetowych, takich jak Ethernet, tryb wzmacniacza, tethering przez USB i sieć komórkowa. W trybie przełączenia awaryjnego po awarii aktywnego połączenia router przełącza się na inne dostępne połączenie. W trybie równoważenia obciążenia można korzystać z kilku łączy jednocześnie, aby zwiększyć dostępną przepustowość i łączną szybkość transmisji. Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Sieć lokalna (LAN) łączy urządzenia na ograniczonym obszarze, np. w domu lub biurze. Umożliwia szybkie przesyłanie danych i współdzielenie zasobów, dzięki czemu urządzenia mogą się sprawnie komunikować.

    Na tej stronie możesz centralnie konfigurować sieć główną, sieć gościnną, sieć IoT i własne sieci VLAN oraz nimi zarządzać. Możesz tworzyć wiele podsieci i zarządzać nimi, aby oddzielić różne typy urządzeń lub ruchu. Więcej informacji znajdziesz w artykule [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    Na tej stronie możesz sprawdzić stan połączenia każdego interfejsu, ustawić rolę portu Ethernet (WAN lub LAN) i wyświetlić szczegóły portu, takie jak adres MAC, wynegocjowana prędkość oraz bieżący stan łącza. Możesz też przypisać interfejsy fizyczne do dowolnych utworzonych podsieci. Więcej informacji znajdziesz w artykule [Port Ethernet](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6, czyli protokół internetowy w wersji 6, to najnowsza wersja protokołu internetowego zaprojektowana w celu zastąpienia protokołu IPv4. Zapewnia znacznie większą przestrzeń adresową, pozwalając na praktycznie nieograniczoną liczbę unikalnych adresów IP, co jest niezbędne do obsługi rosnącej liczby urządzeń podłączonych do Internetu. Więcej informacji znajdziesz w artykule [IPv6](../../interface_guide/ipv6.md).

---

=== "IGMP Snooping"

    IGMP snooping to technika optymalizacji sieci stosowana w przełącznikach Ethernet do zarządzania i kontrolowania ruchu multiemisji. Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Tryb sieci określa role i funkcje, jakie router może pełnić w różnych konfiguracjach sieci. Do najczęściej używanych należą tryby routera, wzmacniacza i punktu dostępu. Więcej informacji znajdziesz w artykule [Tryb sieci](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway to elastyczna funkcja, która pozwala rozszerzyć możliwości istniejącego routera głównego bez jego wymiany ani ponownej konfiguracji. Ustawiając router GL.iNet jako Drop-in Gateway, możesz dodać do istniejącej infrastruktury sieciowej zaawansowane funkcje, takie jak AdGuard Home, VPN i szyfrowany DNS.

    Aby skonfigurować Drop-in Gateway, skorzystaj z poniższych odsyłaczy.

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [Jak skonfigurować Drop-in Gateway](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    Akceleracja sieci może zmniejszyć obciążenie procesora i przyspieszyć przekazywanie pakietów. Więcej informacji znajdziesz w artykule [Akceleracja sieci](../../interface_guide/network_acceleration.md).

## Kontrola przepływu {#flow-control}

Po lewej stronie internetowego panelu administracyjnego przejdź do **FLOW CONTROL**.

=== "Network Quality"

    Panel Network Quality monitoruje jakość połączenia internetowego w czasie rzeczywistym. Ocenia szybkość reakcji, opóźnienia i wydajność DNS, wykrywając zerwania połączenia i utratę pakietów. Te wskaźniki pomagają identyfikować niestabilność sieci i problemy z łącznością, których same testy przepustowości mogą nie wykryć. Więcej informacji znajdziesz w artykule [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Panel Data Statistics analizuje ruch i przedstawia wykorzystanie sieci w podziale na aplikacje. Możesz monitorować bieżący ruch oraz przeglądać dane historyczne, aby lepiej rozumieć i kontrolować wykorzystanie sieci. Więcej informacji znajdziesz w artykule [Statystyki danych](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter wykorzystuje klasyfikację opartą na głębokiej inspekcji pakietów (DPI), aby automatycznie blokować szkodliwe lub złośliwe witryny i chronić sieć. Więcej informacji znajdziesz w artykule [Filtrowanie treści](../../interface_guide/content_filter.md).

---

=== "QoS"

    QoS (Quality of Service) optymalizuje alokację przepustowości, nadając priorytet krytycznym działaniom (np. rozmowom wideo i grom) podczas przeciążenia sieci, redukując opóźnienia i poprawiając ogólną wydajność sieci. Należy pamiętać, że dotyczy to ruchu klientów lokalnych i ruchu tunelowego klienta VPN, ale nie ruchu odbieranego, gdy router działa jako serwer VPN. Więcej informacji znajdziesz w artykule [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) zarządza ruchem sieciowym routera, aby zminimalizować opóźnienia i skutki nadmiernego buforowania (bufferbloat). Dzięki temu gry i rozmowy głosowe przebiegają płynniej. Więcej informacji znajdziesz w artykule [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control umożliwia zarządzanie aktywnością dzieci w Internecie za pomocą elastycznych harmonogramów i ograniczeń treści. Możesz jednym kliknięciem blokować nieodpowiednie aplikacje i witryny lub w razie potrzeby ręcznie wprowadzać domeny. Więcej informacji znajdziesz w artykule [Kontrola rodzicielska](../../interface_guide/parental_control_v4.9.md).

## Bezpieczeństwo {#security}

Po lewej stronie internetowego panelu administracyjnego przejdź do **SECURITY**.

=== "Security Scan"

    Security Scan sprawdza bezpieczeństwo routera. Ocenia ustawienia zabezpieczeń, podaje wynik punktowy, ostrzega o zagrożeniach i proponuje ulepszenia. Na podstawie wyników skanowania możesz zmienić konfigurację, aby poprawić bezpieczeństwo routera. Więcej informacji znajdziesz w artykule [Skanowanie zabezpieczeń](../../interface_guide/security_scan.md).

=== "ACL"

    Lista kontroli dostępu (ACL) umożliwia tworzenie reguł zarządzania ruchem sieciowym na podstawie protokołów połączeń, adresów urządzeń i portów. Reguły zezwalają na dostęp do sieci lub go blokują. W razie konfliktu reguł ACL system stosuje regułę o wyższym priorytecie. Więcej informacji znajdziesz w artykule [ACL](../../interface_guide/acl.md).

=== "Port Forwarding"

    Przekierowanie portów umożliwia zdalnym serwerom i urządzeniom w Internecie dostęp do urządzeń w sieci prywatnej. Więcej informacji znajdziesz w artykule [Port Forwarding](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    UPnP (Universal Plug and Play) umożliwia zgodnym urządzeniom i aplikacjom LAN automatyczne żądanie mapowania portów na routerach GL.iNet. Mapowania te przekierowują przychodzący ruch WAN na określone adresy IP i porty LAN, umożliwiając klientom zewnętrznym łączenie się z lokalnymi usługami bez ręcznego konfigurowania reguł przekierowania portów. Więcej informacji znajdziesz w artykule [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Na stronie Admin Access możesz skonfigurować poniższe opcje zabezpieczeń, aby chronić sieć i router przed nieautoryzowanym dostępem.

    * Local Access Control pozwala zarządzać dostępem do interfejsu routera z urządzeń podłączonych do sieci lokalnej i ograniczać ten dostęp.
    * Remote Access Control pozwala konfigurować i ograniczać zdalny dostęp do interfejsu routera przez Internet, co zwiększa ochronę przed zagrożeniami zewnętrznymi.
    * Open Ports on Router pozwala kontrolować, które porty routera są otwarte, aby ograniczyć potencjalne luki w zabezpieczeniach i nieautoryzowany dostęp.

    Więcej informacji znajdziesz w artykule [Admin Access](../../interface_guide/admin_access.md).

=== "NAT Mode"

    Na stronie NAT Mode możesz włączać i wyłączać funkcje Full Cone NAT i SIP ALG (brama warstwy aplikacji). Więcej informacji znajdziesz w artykule [Tryb NAT](../../interface_guide/nat_settings.md).

## Aplikacje {#applications}

Po lewej stronie internetowego panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Wtyczka to składnik oprogramowania, który dodaje określone cechy lub funkcjonalności do istniejącego programu komputerowego, umożliwiając dostosowywanie i zwiększanie jego możliwości. Więcej informacji znajdziesz w artykule [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamiczny DNS (DDNS) przypisuje nazwę domeny do zmieniającego się publicznego adresu IP routera. Zdalny dostęp wymaga publicznego adresu IP i włączonego protokołu dostępu zdalnego. Więcej informacji znajdziesz w artykule [Dynamiczny DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Magazyn sieciowy oznacza scentralizowane rozwiązanie do przechowywania danych, które umożliwia wielu użytkownikom i urządzeniom dostęp do plików i udostępnianie ich w sieci. Więcej informacji znajdziesz w artykule [Network Storage](../../interface_guide/network_storage.md).

---

=== "AdGuard Home"

    AdGuard Home to ogólnosieciowe rozwiązanie blokujące reklamy i moduły śledzące, które działa jako serwer DNS i filtruje niechciane treści na wszystkich urządzeniach podłączonych do sieci domowej. Więcej informacji znajdziesz w artykule [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale to usługa VPN, która umożliwia dostęp do urządzeń i aplikacji z dowolnego miejsca. Więcej informacji znajdziesz w artykule [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier to rozwiązanie sieciowe definiowane programowo, które umożliwia użytkownikom tworzenie bezpiecznych sieci wirtualnych za pośrednictwem Internetu, łącząc urządzenia tak, jakby znajdowały się w tej samej sieci lokalnej. Więcej informacji znajdziesz w artykule [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor (The Onion Router) umożliwia routerowi automatyczne kierowanie ruchu TCP z podłączonych urządzeń do Internetu przez sieć Tor. Na poszczególnych urządzeniach nie trzeba konfigurować serwera proxy. Publiczne witryny odwiedzane za pośrednictwem sieci Tor widzą adres IP węzła wyjściowego Tor zamiast Twojego publicznego adresu IP. Więcej informacji znajdziesz w artykule [Tor](../../interface_guide/tor.md).

## System {#system}

Po lewej stronie internetowego panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Na stronie Overview znajdziesz poniższe informacje o bieżącym stanie i wydajności routera.

    * CPU Average Load pokazuje średnie obciążenie procesora routera, co pomaga ocenić wydajność i wykryć potencjalne wąskie gardła.
    * Memory Usage pokazuje, jaka część pamięci routera jest używana, co ułatwia zarządzanie zasobami.
    * Flash Usage pozwala sprawdzić, czy w pamięci flash routera jest wystarczająco dużo miejsca na oprogramowanie układowe i dane konfiguracyjne.
    * Device Info zawiera szczegółowe informacje o systemie routera, w tym czas pracy, nazwę hosta, model, architekturę, wersję OpenWrt, wersję jądra, identyfikator urządzenia, adres MAC i numer seryjny.
    * External Storage pokazuje stan zewnętrznych urządzeń pamięci masowej podłączonych do routera, np. dysków USB lub kart TF.

    Funkcje te zapewniają najważniejsze informacje i elementy sterujące, pomagając skutecznie zarządzać pracą routera i ją monitorować. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Admin Password umożliwia zarządzanie hasłem interfejsu administracyjnego routera, aby tylko uprawnieni użytkownicy mogli zmieniać ustawienia. Więcej informacji znajdziesz w artykule [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    Na stronie Upgrade możesz zaktualizować oprogramowanie układowe routera do najnowszej wersji, aby zwiększyć wydajność i bezpieczeństwo oraz uzyskać dostęp do nowych funkcji.

    * Firmware Online Upgrade automatycznie sprawdza na serwerze producenta, czy jest dostępna nowa wersja oprogramowania układowego. Jeśli jest dostępna online, możesz ją zainstalować.
    * Firmware Local Upgrade pozwala ręcznie przesłać plik oprogramowania układowego z komputera, dzięki czemu możesz wybrać wersję i termin aktualizacji.
    * DPI Online Upgrade wyszukuje i instaluje aktualizacje silnika DPI i jego bazy sygnatur, aby zapewnić dokładne rozpoznawanie ruchu przez Data Statistics, Content Filter i inne funkcje oparte na DPI.

    Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

---

=== "Scheduled Tasks"

    Na stronie Scheduled Tasks możesz zautomatyzować różne funkcje routera według ustalonego harmonogramu. Poniższe opcje ułatwiają obsługę routera i zwiększają jej efektywność.

    * LCD Display Schedule pozwala zaplanować automatyczne włączanie i wyłączanie ekranu LCD routera, aby ograniczyć emisję światła w określonych porach.
    * Schedule Reboot pozwala ustawić automatyczne ponowne uruchamianie routera w określonych odstępach czasu, co pomaga utrzymać optymalną wydajność i stabilność.
    * Wi-Fi Status Schedule pozwala zaplanować działanie Wi-Fi (5GHz / 2.4GHz / MLO), aby zarządzać dostępnością sieci i ograniczać zużycie energii.

    Te opcje harmonogramu dają większą kontrolę nad pracą routera, dzięki czemu można dostosować go do własnych potrzeb i preferencji. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    Strona Display Management udostępnia funkcje zarządzania ekranem dotykowym i jego ustawieniami.

    - Function Management pozwala wybrać funkcje wyświetlane na ekranie dotykowym w zależności od potrzeb.
    - Wallpaper pozwala dostosować tapetę i wygląd ekranu po wybudzeniu.
    - Brightness pozwala ustawić jasność ekranu dotykowego. Użyj suwaka lub wpisz wartość procentową, aby dostosować jasność do oświetlenia.
    - Auto Lock pozwala ustawić czas bezczynności, po którym ekran zostanie automatycznie zablokowany. Możesz wybrać od 1 do 30 minut.
    - Screen Always On pozwala zdecydować, czy ekran dotykowy ma być stale włączony, czy wyłączać się po okresie bezczynności.
    - Enable Screen Passcode pozwala ustawić kod dostępu do ekranu dotykowego, aby zwiększyć bezpieczeństwo.

    Więcej informacji znajdziesz w artykule [Display Management](../../interface_guide/display_management.md).

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie prawidłowej strefy czasowej routera, dzięki czemu wszystkie zaplanowane zadania, logi i zdarzenia systemowe otrzymują dokładne znaczniki czasu zgodne z czasem lokalnym. To ustawienie ma kluczowe znaczenie dla prowadzenia precyzyjnych rejestrów i prawidłowego działania konfiguracji opartych na czasie.

    Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md).

---

=== "Reset Firmware"

    Na stronie Reset Firmware możesz przywrócić domyślne ustawienia aktualnie zainstalowanej wersji oprogramowania układowego routera. Spowoduje to usunięcie wszystkich ustawień niestandardowych. Może to pomóc w rozwiązaniu uporczywych problemów lub rozpoczęciu konfiguracji od nowa z domyślnymi ustawieniami bieżącej wersji. Więcej informacji znajdziesz w artykule [Resetowanie oprogramowania układowego](../../interface_guide/reset_firmware.md).

=== "Log"

    Na stronie Log znajdziesz poniższe dzienniki działań i zdarzeń routera, które ułatwiają rozwiązywanie problemów i monitorowanie wydajności.

    * System Log zawiera szczegółowe informacje o zdarzeniach i działaniach na poziomie systemu.
    * Kernel Log rejestruje działania i zdarzenia związane z jądrem systemu.
    * Crash Log zawiera informacje o awariach i błędach systemu przydatne w diagnozowaniu krytycznych problemów.
    * Cloud Log rejestruje interakcje i działania związane z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log zawiera szczegóły ruchu internetowego i działania serwera WWW Nginx, jeśli router z niego korzysta.

    Przycisk Export Log pozwala wyeksportować wszystkie zebrane dzienniki do analizy przez dział pomocy technicznej. Ułatwia to diagnozowanie złożonych problemów i uzyskanie fachowej pomocy.

    Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji przez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom precyzyjne dostosowanie ustawień i funkcji routera wykraczających poza podstawowy interfejs. Obejmuje to szczegółowe konfiguracje sieci, ustawienia zapory sieciowej i inne zaawansowane dostosowania systemowe. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).
