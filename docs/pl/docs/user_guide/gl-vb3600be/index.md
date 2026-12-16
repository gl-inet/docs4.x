# Podręcznik użytkownika Velica 7 Mesh Node (GL-VB3600BE) {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Przegląd produktu {#product-overview}

Velica 7 Mesh Node (GL-VB3600BE) to dwupasmowy węzeł Wi-Fi 7, który można dodać do urządzenia Velica 7 Mesh Hub (GL-VB7200BE) lub dowolnego zgodnego routera GL.iNet obsługującego funkcję Mesh. Węzeł jest sprzedawany oddzielnie i pozwala rozszerzyć zasięg istniejącej sieci Wi-Fi na inne pomieszczenia lub piętra. Każdy węzeł zapewnia łączną prędkość Wi-Fi do 3.6 Gbps i ma dwa porty Ethernet 2.5GbE do przewodowego połączenia z routerem lub urządzeniami klienckimi. Obsługuje przewodowe i bezprzewodowe łącza dosyłowe. Po dołączeniu do sieci Mesh synchronizuje nazwę sieci Wi-Fi i hasło z routerem głównym.

![Interfejs GL-VB3600BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Jak skonfigurować Velica 7 Node {#how-to-set-up-velica-7-node}

> **Korzystasz z zestawu Velica 7 Mesh System?** Hub i dwa węzły wchodzące w skład zestawu są fabrycznie sparowane. Instrukcje pierwszej konfiguracji znajdziesz w sekcji [Konfiguracja systemu Mesh](../gl-vb7200be/index.md#set-up-the-mesh-system).

Wykonaj poniższe czynności, aby dodać oddzielnie zakupiony węzeł do sieci routera głównego. Routerem głównym może być Velica 7 Mesh Hub lub dowolny zgodny router GL.iNet obsługujący funkcję Mesh.

### Zanim zaczniesz {#before-you-begin}

1. Upewnij się, że router główny jest włączony, jego wstępna konfiguracja została zakończona i ma on połączenie z Internetem.
2. Umieść węzeł w pobliżu routera głównego na czas parowania.
3. Włącz węzeł za pomocą dołączonego zasilacza USB-C **5V/3A**.
4. Poczekaj, aż dioda stanu węzła zacznie **powoli migać na niebiesko**. Oznacza to, że węzeł jest gotowy do parowania.

### Rozpoczynanie parowania {#start-pairing}

Wybierz jedną z poniższych metod, aby sparować węzeł z routerem głównym.

??? note "Metoda 1. Użycie przycisków Mesh"

    Ta metoda jest dostępna tylko wtedy, gdy routerem głównym jest Velica 7 Mesh Hub (GL-VB7200BE).

    1. Naciśnij raz przycisk **Mesh** na hubie GL-VB7200BE, aby rozpocząć parowanie. Hub pozostanie w trybie parowania przez 2 minuty.
    2. W ciągu 2 minut naciśnij raz przycisk **Mesh** na węźle GL-VB3600BE, aby rozpocząć parowanie.
    3. Pozostaw oba urządzenia włączone i blisko siebie. Poczekaj, aż węzeł dołączy do sieci Mesh i zsynchronizuje ustawienia Wi-Fi z hubem.
    4. Sprawdź na ekranie dotykowym huba lub na stronie **MESH** w internetowym panelu administracyjnym, czy węzeł jest online.

??? note "Metoda 2. Wyszukiwanie z poziomu routera głównego"

    1. Połącz urządzenie (np. komputer stacjonarny, laptop lub smartfon) z siecią routera głównego.
    2. Na podłączonym urządzeniu otwórz przeglądarkę internetową i wpisz adres panelu administracyjnego routera głównego. Domyślny adres to [http://192.168.8.1](http://192.168.8.1). Jeśli adres został zmieniony, użyj nowego adresu. Zaloguj się za pomocą hasła administratora.
    3. Po zalogowaniu przejdź do strony **MESH**. Wybierz tryb **Main Router** i kliknij **Start Scanning**.

        ![Wyszukiwanie Wi-Fi, krok 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Wybierz węzeł GL-VB3600BE i kliknij **Add**.

        ![Wyszukiwanie Wi-Fi, krok 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Poczekaj, aż węzeł dołączy do sieci i zsynchronizuje konfigurację. Po dodaniu do sieci routera głównego węzeł pojawi się w topologii sieci Mesh ze statusem online, jak pokazano poniżej.

        ![Topologia sieci Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Opcjonalnie) Aby dodać kolejne węzły GL-VB3600BE, kliknij przycisk **Add** i wybierz **Wi-Fi Scan**, aby rozpocząć wyszukiwanie.

        ![Dodawanie węzła](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Metoda 3. Przewodowe łącze dosyłowe"

    W internetowym panelu administracyjnym routera głównego przejdź do **MESH** i wybierz tryb **Main Router**, jeśli nie jest jeszcze aktywny. Za pomocą kabla Cat6/Cat6A lub wyższej kategorii połącz jeden z portów LAN routera głównego z dowolnym z dwóch portów Ethernet węzła. Poczekaj na zakończenie synchronizacji konfiguracji i sprawdź topologię sieci Mesh w internetowym panelu administracyjnym routera głównego.

    Do drugiego portu możesz podłączyć urządzenie klienckie za pomocą kabla.

> **Nie można znaleźć węzła?** Upewnij się, że węzeł znajduje się w pobliżu routera głównego, a jego dioda powoli miga na niebiesko. Następnie ponów wyszukiwanie.

> Jeśli dioda świeci na niebiesko światłem ciągłym lub szybko miga na niebiesko, poczekaj na zakończenie uruchamiania, parowania lub aktualizacji oprogramowania układowego.

> Jeśli węzeł był sparowany z innym routerem, pozostaw go włączonego i przytrzymaj przycisk **Reset** na spodzie węzła przez **10 sekund**. Spowoduje to usunięcie wszystkich danych, w tym informacji o parowaniu. Poczekaj, aż dioda zacznie powoli migać na niebiesko, a następnie spróbuj ponownie dodać węzeł.

### Umiejscowienie węzła {#place-the-node}

Po zakończeniu parowania przenieś węzeł w miejsce, w którym chcesz poprawić zasięg. Jeśli korzystasz z bezprzewodowego łącza dosyłowego, umieść węzeł w zasięgu Wi-Fi istniejącej sieci Mesh. Jeśli sygnał jest słaby, przesuń węzeł bliżej routera głównego. W przypadku przewodowego łącza dosyłowego ponownie podłącz kabel Ethernet do gniazda połączonego z siecią LAN routera głównego. Ponownie podłącz węzeł do zasilania i sprawdź, czy wrócił do trybu online.

Po dołączeniu do sieci węzeł używa tej samej nazwy sieci Wi-Fi i tego samego hasła co router główny. Połącz urządzenia z istniejącą siecią, aby korzystać z sieci Mesh w całym domu.

## Zarządzanie węzłem {#manage-your-node}

Na urządzeniu połączonym z siecią Mesh zaloguj się do internetowego panelu administracyjnego routera głównego. Otwórz stronę **MESH**, aby sprawdzić, czy węzeł jest online, jakiego łącza dosyłowego używa i jaka jest jakość połączenia.

![Zarządzanie węzłem, widok 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Kliknij węzeł Mesh w widoku topologii, aby wyświetlić jego szczegóły i skorzystać z dostępnych funkcji zarządzania.

![Zarządzanie węzłem, widok 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
