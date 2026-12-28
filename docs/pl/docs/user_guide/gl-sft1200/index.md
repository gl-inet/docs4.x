# Przewodnik użytkownika Opal (GL-SFT1200) {#opal-gl-sft1200-user-guide}

## Przegląd produktu {#product-overview}

Opal (GL-SFT1200) to kieszonkowy router podróżny obsługujący bezprzewodową prędkość transmisji 1200 Mb/s. Został zaprojektowany w kompaktowej formie do użytku przenośnego i może spełnić potrzeby bezprzewodowego dostępu do Internetu małych firm, małych mieszkań lub podróżujących służbowo.

![gl-sft1200 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-sft1200/first_time_setup/gl-sft1200.jpg){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

- 1 x Opal (GL-SFT1200)
- 1 x Instrukcja obsługi
- 1 x Kabel Ethernet
- 1 x Karta z podziękowaniem
- 1 x Zasilacz
- 1 x Adapter (zależnie od kraju dostawy)

![gl-sft1200 unboxing](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-sft1200/first_time_setup/sft1200_unboxing.png){class="glboxshadow"}

## Jak skonfigurować Opal {#how-to-set-up-opal}

Obejrzyj poniższy film instruktażowy lub postępuj zgodnie z poniższymi krokami.

<iframe width="560" height="315" src="https://www.youtube.com/embed/ZAVn92F5RV8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(W tym filmie wykorzystano inny router GL.iNet do demonstracji konfiguracji, ale kroki są takie same dla Opal i innych modeli routerów.)</small>

### 1. Włączenie zasilania {#1-power-on}

Złóż dwuczęściowy zasilacz. Podłącz go do routera i włóż do gniazdka. Router uruchomi się automatycznie.

### 2. Podłączenie urządzenia {#2-connect-device}

Podłącz urządzenie (np. komputer, laptop lub smartfon) do routera za pomocą Wi-Fi lub kabla Ethernet.

- Ethernet

    Podłącz urządzenie do portu LAN routera za pomocą kabla Ethernet.

- Wi-Fi

    Na urządzeniu przejdź do Ustawienia -> WLAN, znajdź nazwę sieci Wi-Fi routera na liście dostępnych sieci i wprowadź hasło. Domyślną nazwę sieci i hasło znajdziesz na etykiecie na spodzie routera.

### 3. Logowanie do panelu administracyjnego {#3-log-in-to-web-admin-panel}

Otwórz przeglądarkę internetową, wpisz `192.168.8.1` w pasku adresu i zaloguj się. Wybierz język i ustaw hasło administratora, a następnie kliknij **Apply**.

Pamiętaj, że jeśli zmienisz dane sieci Wi-Fi, konieczne będzie ponowne połączenie urządzenia z siecią Wi-Fi routera przy użyciu zaktualizowanych danych.

### 4. Konfiguracja Internetu {#4-internet-setup}

**Uwaga:** Poniższe instrukcje dotyczą użytkowników konfigurujących router za pomocą panelu administracyjnego GL.iNet. Jeśli wolisz korzystać z aplikacji GL.iNet, [pobierz aplikację](https://www.gl-inet.com/app/){target="_blank"} i postępuj zgodnie z instrukcjami wyświetlanymi na ekranie.

Skonfiguruj router Opal za pomocą jednej z obsługiwanych metod połączenia: Ethernet, Repeater, Tethering i Cellular. Jeśli chcesz korzystać z funkcji [Multi-WAN](../../interface_guide/multi-wan.md), skonfiguruj więcej niż jedno połączenie internetowe.

=== "Ethernet"
    
    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-sft1200/internet/sft1200_ethernet.png){class="glboxshadow"}

    Podłącz kabel Ethernet między portem WAN routera a urządzeniem nadrzędnym, takim jak modem.
    
    Po pomyślnym połączeniu z Internetem w sekcji Ethernet na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połączenie z Internetem przez kabel Ethernet](../../interface_guide/internet_ethernet.md).

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-sft1200/internet/sft1200_repeater.png){class="glboxshadow"}

    1. Na stronie INTERNET panelu administracyjnego znajdź sekcję Repeater i kliknij **Connect**.
    2. Wybierz sieć Wi-Fi z listy dostępnych sieci.
    3. Wprowadź hasło, a następnie kliknij **Apply**.
    
    Po pomyślnym połączeniu z Internetem w sekcji Repeater na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połączenie z Internetem przez istniejącą sieć Wi-Fi](../../interface_guide/internet_repeater.md).

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-sft1200/internet/sft1200_tethering.png){class="glboxshadow"}

    1. Podłącz urządzenie mobilne (np. smartfon lub modem USB) do portu USB routera za pomocą kabla USB.
    2. Na urządzeniu mobilnym przejdź do Ustawień i włącz Tethering USB.
    3. Na stronie INTERNET panelu administracyjnego kliknij **Connect** w sekcji Tethering.
    
    Po pomyślnym połączeniu z Internetem w sekcji Tethering na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połączenie z Internetem przez tethering USB](../../interface_guide/internet_tethering.md).

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-sft1200/internet/sft1200_cellular.png){class="glboxshadow"}

    Podłącz modem USB z obsługą sieci komórkowej do portu USB routera. Jest to przydatne do udostępniania Internetu z modemu USB wszystkim podłączonym urządzeniom.

    Po pomyślnym połączeniu z Internetem w sekcji Cellular na stronie INTERNET pojawi się zielona kropka. Więcej informacji znajdziesz w artykule [Połączenie z Internetem przez sieć komórkową](../../interface_guide/internet_cellular.md).

---

Poniższe sekcje opisują poszczególne menu na lewym pasku nawigacyjnym panelu administracyjnego routera Opal.

## Internet {#internet}

Po lewej stronie panelu administracyjnego przejdź do **INTERNET**.

Ta strona wyświetla stan połączenia routera z Internetem, stan Wi-Fi oraz liczbę podłączonych urządzeń. W zależności od modelu routera pozwala również skonfigurować maksymalnie cztery metody dostępu do Internetu: Ethernet, Repeater, Tethering i Cellular. Kreator Setup Wizard prowadzi przez konfigurację dostępu do Internetu. Więcej informacji znajdziesz w artykule [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

Po lewej stronie panelu administracyjnego przejdź do **WIRELESS**.

Strona Wireless umożliwia konfigurację ustawień sieci Wi-Fi 5 GHz i 2,4 GHz, w tym włączanie Wi-Fi, ustawianie mocy TX, określanie nazwy sieci Wi-Fi (SSID), włączanie losowego BSSID, wybór trybu zabezpieczeń Wi-Fi i hasła, konfigurację widoczności SSID, wybór trybu Wi-Fi, pasma i kanału. Więcej informacji znajdziesz w artykule [Wireless](../../interface_guide/wireless_v4.8.md).

## CLIENTS {#clients}

Po lewej stronie panelu administracyjnego przejdź do **CLIENTS**.

Strona Clients wyświetla informacje o podłączonych urządzeniach. Dla każdego klienta pokazuje nazwę, adresy IP i MAC, prędkości pobierania i wysyłania, całkowity ruch oraz umożliwia zablokowanie klienta lub wykonanie innych czynności. Więcej informacji znajdziesz w artykule [Clients](../../interface_guide/clients.md).

## Usługi chmurowe {#cloud-services}

Po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES**.

=== "GoodCloud"

    Usługa GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} zapewnia łatwy i prosty sposób zdalnego dostępu do routerów GL.iNet i zarządzania nimi. Więcej informacji znajdziesz w artykule [GoodCloud](../../interface_guide/cloud.md).

=== "AstroWarp"

    AstroWarp to platforma sieciowa przeznaczona do płynnego zdalnego łączenia sieci i zdalnego zarządzania urządzeniami. Zbudowana specjalnie do integracji z routerami GL.iNet, AstroWarp obsługuje kompleksowe zarządzanie urządzeniami w całych sieciach, umożliwiając kontrolę zarówno urządzeń nadrzędnych, jak i podrzędnych. Koncentrując się na zarządzaniu całą siecią i przyszłej obsłudze kontroli na poziomie sprzętowym, AstroWarp oferuje bardziej niezawodne rozwiązanie do zarządzania urządzeniami i utrzymywania bezpiecznych, stabilnych sieci. Więcej informacji znajdziesz w artykule [AstroWarp](../../interface_guide/astrowarp.md).

    **Uwaga:** Przed skorzystaniem z tej funkcji zaktualizuj firmware routera do wersji 4.8 lub nowszej.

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

## Sieć {#network}

Po lewej stronie panelu administracyjnego przejdź do **NETWORK**.

=== "Multi-WAN"

    Multi-WAN to funkcja sieciowa, która pozwala skonfigurować router z wieloma połączeniami internetowymi (np. Cellular, Repeater i Ethernet) jednocześnie. Jeśli bieżące połączenie internetowe przestanie działać, router automatycznie przełączy się na inne połączenie. Zapewnia to płynny, nieprzerwany dostęp do Internetu. Więcej informacji znajdziesz w artykule [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    LAN (Local Area Network) to sieć łącząca komputery i urządzenia w ograniczonym obszarze geograficznym, takim jak dom lub biuro. Umożliwia szybki transfer danych i współdzielenie zasobów, pozwalając urządzeniom na efektywną komunikację. Więcej informacji znajdziesz w artykule [LAN](../../interface_guide/lan.md).

=== "Guest Network"

    Pozwala ustawić podsieć w zakresach prywatnych adresów IPv4 192.168.0.0/16, 172.16.0.0/12 lub 10.0.0.0/8, określić adresy IP bramy i maski podsieci oraz skonfigurować ustawienia zabezpieczeń, takie jak izolacja AP dla sieci gościnnej. Więcej informacji znajdziesz w artykule [Guest Network](../../interface_guide/guest_network.md).

=== "DNS"

    Strona DNS umożliwia ustawienie niestandardowych serwerów DNS, włączenie ochrony przed atakami DNS rebinding, nadpisanie ustawień DNS wszystkich klientów oraz zezwolenie niestandardowym serwerom DNS na zastąpienie DNS VPN. Możesz korzystać z serwerów DNS automatycznie uzyskanych z urządzeń nadrzędnych lub ręcznie wskazać niestandardowe serwery DNS. Więcej informacji znajdziesz w artykule [DNS](../../interface_guide/dns.md).

<br>

=== "Ethernet Port"

    Strona Ethernet Port umożliwia konfigurację portów WAN i LAN, ustawienie interfejsu WAN/LAN jako Ethernet, określenie trybu MAC i adresu MAC dla interfejsu WAN oraz wyświetlanie wynegocjowanej szybkości portu sieciowego. Więcej informacji znajdziesz w artykule [Ethernet Port](../../interface_guide/ethernet_port.md).

=== "IPv6"

    IPv6 (Internet Protocol version 6) to najnowsza wersja protokołu internetowego, zaprojektowana jako następca IPv4. Zapewnia znacznie większą przestrzeń adresową, umożliwiając praktycznie nieograniczoną liczbę unikalnych adresów IP, co jest niezbędne w obliczu rosnącej liczby urządzeń podłączonych do Internetu. Więcej informacji znajdziesz w artykule [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping to technika optymalizacji sieci stosowana w przełącznikach Ethernet do zarządzania i kontroli ruchu multicastowego. Więcej informacji znajdziesz w artykule [IGMP Snooping](../../interface_guide/igmp_snooping.md).

<br>

=== "Network Mode"

    Tryb sieci odnosi się do ustawień konfiguracyjnych określających sposób, w jaki urządzenie łączy się z siecią i komunikuje z innymi urządzeniami. Więcej informacji znajdziesz w artykule [Network Mode](../../interface_guide/network_mode.md).


=== "Drop-in Gateway"

    Drop-in Gateway rozszerza funkcjonalność głównego routera o takie funkcje jak AdGuard Home, szyfrowany DNS i klient VPN. Więcej informacji znajdziesz w artykule [Drop-in Gateway](../../interface_guide/drop-in_gateway.md).

=== "Network Acceleration"

    Akceleracja sieciowa pozwala zmniejszyć obciążenie procesora i przyspieszyć przekazywanie pakietów ruchu sieciowego. Więcej informacji znajdziesz w artykule [Network Acceleration](../../interface_guide/network_acceleration.md).

## Bezpieczeństwo {#security}

Po lewej stronie panelu administracyjnego przejdź do **SECURITY**.

=== "Port Forwarding"

    Przekierowanie portów umożliwia zdalnym serwerom i urządzeniom w Internecie dostęp do urządzeń w sieci prywatnej. Więcej informacji znajdziesz w artykule [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Management Control"

    Management Control umożliwia konfigurację różnych ustawień bezpieczeństwa w celu ochrony sieci i routera przed nieautoryzowanym dostępem. Ta strona obejmuje następujące opcje:

    * Local Access Control: Zarządzaj i ograniczaj dostęp do interfejsu routera z urządzeń podłączonych do sieci lokalnej.
    * Remote Access Control: Konfiguruj i ograniczaj dostęp do interfejsu routera z lokalizacji zdalnych przez Internet, zwiększając bezpieczeństwo przed zagrożeniami zewnętrznymi.
    * Open Ports on Router: Kontroluj, które porty są otwarte na routerze, ograniczając potencjalne luki w zabezpieczeniach i nieautoryzowany dostęp.

    Te ustawienia pomagają utrzymać bezpieczne środowisko sieciowe, chroniąc zarówno router, jak i podłączone urządzenia.

=== "NAT Mode"

    Strona NAT Mode umożliwia włączenie albo wyłączenie funkcji Full Cone NAT i SIP ALG. Więcej informacji znajdziesz w artykule [NAT Mode](../../interface_guide/nat_settings.md).

## Aplikacje {#applications}

Po lewej stronie panelu administracyjnego przejdź do **APPLICATIONS**.

=== "Plug-ins"

    Wtyczka (plug-in) to komponent oprogramowania, który dodaje określone funkcje lub możliwości do istniejącego programu, umożliwiając jego dostosowanie i rozszerzenie. Więcej informacji znajdziesz w artykule [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) automatycznie wykrywa i aktualizuje adres IP powiązany z domeną w czasie rzeczywistym. Mapuje nazwę domeny na dynamiczny publiczny adres IP routera, dzięki czemu możesz zdalnie uzyskiwać dostęp do swojej sieci bez statycznego adresu IP. Więcej informacji znajdziesz w artykule [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Sieciowa pamięć masowa to scentralizowane rozwiązanie do przechowywania danych, które umożliwia wielu użytkownikom i urządzeniom dostęp do plików i ich udostępnianie przez sieć. Więcej informacji znajdziesz w artykule [Network Storage](../../interface_guide/network_storage.md).

    **Uwaga:** Przed skorzystaniem z tej funkcji zaktualizuj firmware routera do wersji 4.8 lub nowszej.

## System {#system}

Po lewej stronie panelu administracyjnego przejdź do **SYSTEM**.

=== "Overview"

    Strona Overview zawiera kompleksowy przegląd bieżącego stanu i wskaźników wydajności routera. Na tej stronie możesz sprawdzić:

    * Średnie obciążenie CPU: Monitoruj średnie obciążenie procesora routera, co pomaga ocenić wydajność i zidentyfikować potencjalne wąskie gardła.
    * Użycie pamięci: Sprawdź, ile pamięci routera jest wykorzystywane, co ułatwia zarządzanie zasobami.
    * Sterowanie LED: Włączaj i wyłączaj diody LED routera, umożliwiając dostosowanie wizualnych wskaźników urządzenia.
    * Użycie pamięci Flash: Sprawdź wykorzystanie pamięci flash routera, upewniając się, że jest wystarczająco dużo miejsca na firmware i dane konfiguracyjne.
    * Informacje o urządzeniu: Dostęp do szczegółowych informacji o systemie routera, w tym czasu pracy, nazwy hosta, modelu, architektury, wersji OpenWrt, wersji jądra, identyfikatora urządzenia, adresu MAC i numeru seryjnego.
    * Pamięć zewnętrzna: Sprawdź stan urządzeń pamięci zewnętrznej podłączonych do routera, takich jak dyski USB lub karty TF.
    
    Te funkcje zapewniają istotne informacje i narzędzia kontroli, pomagając efektywnie zarządzać routerem i monitorować jego pracę. Więcej informacji znajdziesz w artykule [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    Strona Admin Password umożliwia ustawienie albo zmianę hasła do interfejsu administracyjnego routera.

    Hasło administratora musi spełniać następujące wymagania:

    * Minimum 10 znaków i maksimum 63 znaki.
    * Dozwolone są litery (z rozróżnianiem wielkości liter), cyfry i symbole `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ ``.
    * Wymagane są co najmniej dwa z następujących elementów: wielkie litery, małe litery, cyfry i symbole.

=== "Upgrade"

    Strona Upgrade służy do aktualizacji firmware routera do najnowszej wersji, zapewniając lepszą wydajność, bezpieczeństwo i nowe funkcje. Ta strona oferuje dwie opcje aktualizacji:

    * Aktualizacja firmware online: Automatyczne sprawdzanie dostępności najnowszej wersji firmware na serwerze producenta. Jeśli jest dostępna online, możesz ją zainstalować.
    * Lokalna aktualizacja firmware: Ręczne przesłanie pliku firmware z komputera w celu aktualizacji routera, dające kontrolę nad wersją i czasem aktualizacji.

    Te opcje pozwalają utrzymywać router z najnowszymi ulepszeniami i poprawkami. Więcej informacji znajdziesz w artykule [Upgrade](../../interface_guide/upgrade.md).

<br>

=== "Scheduled Tasks"

    Strona Scheduled Tasks umożliwia automatyzację różnych funkcji routera według ustalonego harmonogramu, zwiększając wygodę i efektywność. Główne funkcje na tej stronie to:

    * Harmonogram wyświetlania LED: Ustaw harmonogram automatycznego włączania i wyłączania diod LED routera, redukując zanieczyszczenie świetlne o określonych porach.
    * Zaplanowany restart: Skonfiguruj automatyczny restart routera w określonych odstępach czasu, pomagając utrzymać optymalną wydajność i stabilność.
    * Harmonogram stanu Wi-Fi: Ustaw harmonogram sterowania pasmem Wi-Fi 5 GHz / 2,4 GHz, umożliwiając lepsze zarządzanie dostępnością sieci i zużyciem energii.
    
    Te opcje harmonogramowania zapewniają większą kontrolę nad działaniem routera, pozwalając dostosować go do indywidualnych potrzeb i preferencji. Więcej informacji znajdziesz w artykule [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Time Zone"

    Strona Time Zone umożliwia ustawienie prawidłowej strefy czasowej routera, zapewniając dokładne znaczniki czasu dla wszystkich zaplanowanych zadań, logów i zdarzeń systemowych zgodnie z czasem lokalnym. To ustawienie jest kluczowe dla prowadzenia precyzyjnych zapisów i prawidłowego wykonywania konfiguracji opartych na czasie. Więcej informacji znajdziesz w artykule [Time Zone](../../interface_guide/time_zone.md).

=== "Toggle Button Settings"

    Strona Toggle Button Settings umożliwia konfigurację fizycznego przełącznika na routerze, pozwalając przypisać do niego określone funkcje zapewniające szybki dostęp i kontrolę. Ta funkcja zapewnia wygodne skróty do typowych zadań i ustawień, ułatwiając zarządzanie routerem. Więcej informacji znajdziesz w artykule [Toggle Button Settings](../../interface_guide/toggle_button_settings.md).

<br>

=== "Reset Firmware"

    Strona Reset Firmware umożliwia przywrócenie bieżącej wersji firmware routera do ustawień domyślnych, usuwając wszystkie niestandardowe konfiguracje. Ten proces przywróci router do domyślnych ustawień aktualnie zainstalowanej wersji firmware. Może to być przydatne przy rozwiązywaniu uporczywych problemów lub przy rozpoczynaniu od nowa z domyślną konfiguracją bieżącego firmware. Więcej informacji znajdziesz w artykule [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    Strona Log zapewnia dostęp do różnych logów rejestrujących aktywność i zdarzenia routera, pomagając w rozwiązywaniu problemów i monitorowaniu wydajności. Strona zawiera:

    * System Log: Szczegółowe logi zdarzeń i aktywności na poziomie systemu.
    * Kernel Log: Logi związane z operacjami i zdarzeniami jądra.
    * Crash Log: Zapisy awarii i błędów systemu, przydatne do diagnozowania krytycznych problemów.
    * Cloud Log: Logi interakcji i aktywności związanych z usługami GoodCloud zintegrowanymi z routerem.
    * Nginx Log: Logi z serwera WWW Nginx, jeśli jest używany przez router, zawierające szczegóły ruchu sieciowego i operacji serwera.
    
    Ponadto strona zawiera przycisk Export Log, umożliwiający eksport wszystkich zebranych logów do analizy przez wsparcie techniczne. Ta funkcja jest nieoceniona przy diagnozowaniu złożonych problemów i uzyskiwaniu profesjonalnej pomocy. Więcej informacji znajdziesz w artykule [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    Strona Advanced Settings zapewnia dostęp do zaawansowanych opcji konfiguracji poprzez interfejs OpenWrt LuCI, umożliwiając doświadczonym użytkownikom precyzyjne dostosowywanie ustawień i funkcji routera wykraczające poza podstawowe opcje interfejsu. Obejmuje to szczegółowe konfiguracje sieciowe, ustawienia zapory sieciowej i inne zaawansowane dostosowania systemu. Więcej informacji znajdziesz w artykule [Advanced Settings](../../interface_guide/advanced_settings.md).

## Deklaracja zgodności {#declaration-of-conformity}

Niniejszym GL TECHNOLOGIES (HONG KONG) LIMITED oświadcza, że typ urządzenia radiowego [AC1200 Wireless Travel Router, GL-SFT1200] jest zgodny z zasadniczymi wymaganiami oraz innymi odpowiednimi postanowieniami dyrektywy 2014/53/UE. Pełny tekst deklaracji zgodności UE jest dostępny pod następującym adresem internetowym: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
