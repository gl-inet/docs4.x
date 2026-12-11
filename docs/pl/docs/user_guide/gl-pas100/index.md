# Przewodnik użytkownika PAS100 (GL-PAS100) {#pas100-gl-pas100-user-guide}

## Przegląd produktu {#product-overview}

PAS100 (GL-PAS100) to adapter dostępu prywatnego, który umożliwia zdalny dostęp do sieci domowej lub biurowej oraz korzystanie z Internetu za jej pośrednictwem. Łączy się przez Ethernet lub Wi-Fi i nie wymaga wymiany routera. Wbudowany ekran dotykowy umożliwia skonfigurowanie urządzenia i wygenerowanie kodu dostępu bez korzystania z portalu internetowego. Poza domem lub biurem możesz nawiązać szyfrowane połączenie z PAS100 za pomocą aplikacji GoodPAS lub zgodnego routera podróżnego GL.iNet. Po połączeniu uzyskasz dostęp do plików, wewnętrznych stron internetowych, urządzeń NAS i innych zasobów dostępnych zwykle tylko w sieci domowej lub biurowej.

![Elementy urządzenia PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Zawartość opakowania {#package-contents}

Opakowanie zawiera:

- 1 x PAS100 (GL-PAS100)
- 1 x instrukcja obsługi
- 1 x karta z podziękowaniem
- 1 x kabel Ethernet
- 1 x przewód zasilający
- 1 x zasilacz
- 1 x przejściówka (zależnie od kraju dostawy)

## Ekran dotykowy {#touchscreen}

| Widok ekranu | Opis |
| :----------- | :--- |
| ![Uruchamianie](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Uruchamianie** |
| ![Ustawianie kodu blokady ekranu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Ustawianie kodu blokady ekranu**<br>Ustaw kod blokady ekranu PAS100, aby chronić swoją prywatność. |
| ![Konfiguracja sieci](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Połączenie sieciowe**<br>Skonfiguruj połączenie z Internetem przez Ethernet lub Wi-Fi. |
| ![Ekran główny](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Ekran główny**<br>**Account** umożliwia wygenerowanie kodu powiązania PAS100 z kontem na potrzeby zdalnego zarządzania w aplikacji GoodPAS.<br>**Device** umożliwia wygenerowanie kodu dostępu zdalnego i zarządzanie połączonymi klientami.<br>**Settings** umożliwia zarządzanie kodem blokady ekranu dotykowego, aktualizacjami firmware i ustawieniami sieci. |
| ![Ustawienia podstawowe](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Ustawienia podstawowe**<br>**Passcode** umożliwia włączenie lub wyłączenie blokady ekranu dotykowego albo zmianę jej kodu.<br>**Update** umożliwia aktualizację firmware urządzenia.<br>**Network** umożliwia skonfigurowanie połączeń internetowych i przełączenia awaryjnego. |
| ![Ustawienia sieci](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Ustawienia sieci**<br>**Ethernet** umożliwia skonfigurowanie połączenia przewodowego.<br>**Wi-Fi** umożliwia połączenie z siecią Wi-Fi.<br>**Failover** po włączeniu automatycznie przełącza urządzenie na Wi-Fi w przypadku rozłączenia łącza Ethernet. |

## Jak połączyć się z PAS100 {#how-to-connect-to-pas100}

### 1. Włącz zasilanie {#1-power-on}

Złóż dwuczęściowy zasilacz. Podłącz go do PAS100 i włóż do gniazdka elektrycznego. PAS100 uruchomi się automatycznie.

### 2. Połącz urządzenie z Internetem {#2-connect-to-the-internet}

Skonfiguruj połączenie PAS100 z Internetem przez Ethernet lub Wi-Fi.

- Ethernet

    Kablem Ethernet połącz port Ethernet urządzenia PAS100 z routerem, przełącznikiem sieciowym lub gniazdem ściennym Ethernet, które zapewnia dostęp do Internetu.

- Wi-Fi

    Dotknij ikony Wi-Fi na ekranie dotykowym, aby wyszukać dostępne sieci. Wybierz sieć, z którą chcesz się połączyć, wprowadź jej hasło i dotknij **Apply**.

Gdy PAS100 połączy się z siecią, na ekranie dotykowym pojawi się komunikat „IP Obtained”.

### 3. Ustaw kod blokady ekranu {#3-set-a-screen-lock-passcode}

Dla bezpieczeństwa postępuj zgodnie z instrukcją na ekranie i ustaw kod blokady ekranu dotykowego PAS100. W menu **Settings** -> **Passcode** możesz włączyć lub wyłączyć blokadę albo zmienić jej kod.

### 4. Skonfiguruj dostęp zdalny {#4-set-up-remote-access}

PAS100 działa w sieci GoodPAS wyłącznie jako węzeł główny i nawiązuje bezpieczne połączenia z co najmniej jednym węzłem klienckim. Połączone węzły klienckie mogą korzystać z urządzeń i usług w sieci lokalnej, do której podłączono PAS100, oraz uzyskiwać przez tę sieć dostęp do Internetu z użyciem jej publicznego adresu IP.

Węzłem klienckim może być zgodny router podróżny GL.iNet lub urządzenie z aplikacją GoodPAS. Wybierz jedną z poniższych metod konfiguracji dostępu zdalnego.

#### Za pomocą aplikacji GoodPAS {#using-the-goodpas-app}

W tym przykładzie skonfigurujesz sieć GoodPAS za pomocą PAS100 i laptopa z aplikacją GoodPAS.

1. Zainstaluj aplikację GoodPAS.

    Aplikacja GoodPAS jest dostępna na Windows, macOS, Android i iOS. Zeskanuj kod QR na ekranie dotykowym lub przejdź do [strony pobierania aplikacji GoodPAS](https://www.gl-inet.com/pages/app-pas){target="_blank"}, aby pobrać i zainstalować aplikację na swoich urządzeniach, na przykład telefonie lub komputerze.

    ![Pobieranie aplikacji](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Połącz laptop z siecią, która zapewnia dostęp do Internetu przez Wi-Fi lub Ethernet.

3. Wygeneruj kod dostępu.

    Na ekranie dotykowym PAS100 dotknij ikony **Device**, aby wygenerować kod dostępu, jak pokazano poniżej.

    ![Generowanie kodu dostępu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Uwaga**: kod dostępu jest ważny przez **30** minut. Jeśli wygaśnie, wygeneruj nowy kod, aby się połączyć.

4. Wprowadź kod dostępu.

    Otwórz aplikację GoodPAS na laptopie i wpisz kod dostępu. Aplikacja automatycznie połączy się z PAS100.

    W aplikacji mobilnej GoodPAS możesz też zeskanować kod QR, aby połączyć się bez wpisywania kodu dostępu ręcznie.

    ![Wprowadzanie kodu dostępu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    Po nawiązaniu połączenia ekran główny aplikacji GoodPAS pokaże wyjściowy adres IP oraz stan połączenia.

    ![Ekran główny aplikacji GoodPAS](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### Za pomocą routera podróżnego GL.iNet {#using-a-glinet-travel-router}

W tym przykładzie skonfigurujesz sieć GoodPAS za pomocą **PAS100** i **Beryl AX (GL-MT3000)**.

**Uwaga**: router podróżny musi obsługiwać GoodPAS i mieć firmware v4.11.1 lub nowsze.

1. Na ekranie dotykowym PAS100 dotknij ikony **Device**, aby wygenerować kod dostępu, jak pokazano poniżej.

    ![Generowanie kodu dostępu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Uwaga**: kod dostępu jest ważny przez **30** minut. Jeśli wygaśnie, wygeneruj nowy kod, aby się połączyć.

2. Zaloguj się do panelu administracyjnego Beryl AX i przejdź do strony **INTERNET**. Połącz router z Internetem, korzystając z jednej z obsługiwanych metod: **Ethernet**, **Repeater**, **Tethering** lub **Cellular**.

    W poniższym przykładzie router Beryl AX jest połączony z hotspotem osobistym iPhone’a 17 w Shenzhen, który korzysta z sieci China Unicom w prowincji Guangdong.

    ![Połączenie internetowe routera podróżnego](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. W panelu administracyjnym Beryl AX przejdź do **CLOUD SERVICES** -> **GoodPAS**. Kliknij **Get Started**.

    ![Rozpoczęcie konfiguracji GoodPAS](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    Wpisz kod dostępu uzyskany w kroku 1.

    ![Pole kodu dostępu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    Poczekaj na zakończenie weryfikacji. Beryl AX połączy się z PAS100. Możesz teraz korzystać z Internetu przez sieć, do której podłączono PAS100.

    ![Nawiązane połączenie GoodPAS](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    Na stronie GoodPAS routera podróżnego możesz sprawdzić stan połączenia, przeprowadzić test prędkości łącza i skonfigurować opcję **Access Mode**. Szczegóły znajdziesz w [przewodniku GoodPAS](../../interface_guide/goodpas_4.11.md).

## Zarządzanie za pomocą aplikacji GoodPAS {#goodpas-app-management}

GoodPAS to aplikacja GL.iNet do zdalnego dostępu i zarządzania urządzeniami PAS. W aplikacji możesz powiązać PAS100 ze swoim kontem, aby zdalnie sprawdzać informacje o urządzeniu i zarządzać jego klientami.

### Zaloguj się i powiąż urządzenie {#sign-in-and-bind-a-device}

1. W aplikacji GoodPAS przejdź do strony **Sign in** i zaloguj się na konto GL.iNet. Jeśli nie masz jeszcze konta, najpierw je utwórz.

    ![Ekran logowania](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Na ekranie dotykowym PAS100 dotknij ikony **Account**, aby wygenerować kod powiązania, jak pokazano poniżej.

    ![Generowanie kodu powiązania](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Uwaga**: kod powiązania jest ważny przez **1** minutę. Jeśli wygaśnie, wygeneruj nowy kod.

3. W aplikacji GoodPAS przejdź do strony **My Devices** i wpisz kod powiązania, aby powiązać PAS100 ze swoim kontem. Powiązane konto możesz też sprawdzić na ekranie dotykowym PAS100.

    ![Wprowadzanie kodu powiązania](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    Jeśli masz kilka urządzeń PAS100, kliknij przycisk **+** w prawym dolnym rogu i wpisz kod powiązania każdego urządzenia, aby dodać je do konta.

    ![Powiązanie kolejnych urządzeń](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    Po powiązaniu PAS100 z kontem kliknij wybrane urządzenie, aby otworzyć jego stronę zarządzania. Możesz tam wyświetlić podstawowe informacje, sprawdzić stan połączenia klientów i dodać nowych klientów.

### Zarządzaj klientami {#manage-clients}

Lista klientów pokazuje stan połączenia każdego klienta oraz czas trwania bieżącego połączenia lub godzinę ostatniego połączenia. W tej sekcji możesz zdalnie dodawać lub usuwać klientów oraz zmieniać ich nazwy.

**Uwaga**: zielona kropka oznacza połączonego klienta, a szara wskazuje klienta rozłączonego.

![Informacje o klientach](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

Na liście klientów kliknij ikonę ołówka, aby zmienić nazwę klienta, lub ikonę kosza, aby go usunąć.

Jeśli chcesz zdalnie połączyć nowe urządzenie klienckie z PAS100, kliknij **Add Client** u góry strony zarządzania i wpisz nazwę klienta.

![Dodawanie klienta](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

Aplikacja automatycznie wygeneruje kod dostępu. Kliknij **Copy**, aby go skopiować, **QR Code**, aby wyświetlić go jako kod QR, lub **Share**, aby go udostępnić.

![Kod dostępu dla klienta](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Wpisz kod dostępu na nowym urządzeniu klienckim, aby połączyć je z PAS100. Po nawiązaniu połączenia klient pojawi się na liście, jak pokazano poniżej.

![Nowy klient na liście](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### Sprawdź informacje o urządzeniu {#view-device-information}

Rozwiń sekcję **Basic info**, aby sprawdzić nazwę PAS100, identyfikator urządzenia, adres MAC i wersję firmware.

![Podstawowe informacje o urządzeniu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

Aby zmienić nazwę urządzenia, kliknij ikonę ołówka obok jego nazwy.

![Zmiana nazwy urządzenia](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Usuń powiązanie urządzenia {#unbind-the-device}

Aby usunąć powiązanie PAS100 z kontem, kliknij **Unbind** u dołu strony. Informacje o powiązaniu z kontem zostaną również usunięte z PAS100.

![Usuwanie powiązania urządzenia z kontem](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## Często zadawane pytania {#faq}

1. **Czym jest GoodPAS i jaki ma związek z PAS100?**

    GoodPAS to dedykowany system dostępu prywatnego (Private Access System, PAS), który łączy sprzęt i oprogramowanie. Za pomocą szyfrowanych tuneli umożliwia korzystanie z urządzeń i usług w sieci domowej lub biurowej z sieci zewnętrznej.

    PAS100 to samodzielne urządzenie do uruchamiania serwera GoodPAS. Niektóre routery GL.iNet również mają wbudowaną funkcję GoodPAS. Jej dostępność zależy od modelu urządzenia i wersji firmware.

2. **Z jakich urządzeń i usług mogę korzystać zdalnie przez PAS100?**

    Możesz zdalnie korzystać z osiągalnych urządzeń i usług w sieci domowej lub biurowej, do której podłączono PAS100. Są to na przykład urządzenia NAS, kamery IP, drukarki i systemy wewnętrzne. Dostępność zasobów zależy od konfiguracji sieci i uprawnień dostępu.

3. **Czy PAS100 może jednocześnie łączyć się przez Ethernet i Wi-Fi? Czy mogę ręcznie wybrać połączenie?**

    PAS100 może być jednocześnie połączony przez Ethernet i Wi-Fi. Dostęp do Internetu zapewnia tylko jedno połączenie naraz, a pierwszeństwo ma Ethernet. Ręczne przełączanie nie jest obsługiwane. Po włączeniu przełączenia awaryjnego PAS100 automatycznie przełączy się na Wi-Fi, jeśli połączenie Ethernet zostanie przerwane.

4. **Czy mój router może połączyć się z PAS100 jako węzeł kliencki?**

    Routery podróżne GL.iNet, które obsługują GoodPAS i mają firmware v4.11.1 lub nowsze, mogą łączyć się z PAS100 jako węzły klienckie. Routery domowe nie obsługują tej roli.

## Deklaracja zgodności {#declaration-of-conformity}

Niniejszym GL TECHNOLOGIES (HONG KONG) LIMITED oświadcza, że typ urządzenia radiowego [Klucz sprzętowy prywatnego dostępu, GL-PAS100] jest zgodny z zasadniczymi wymaganiami oraz innymi stosownymi postanowieniami dyrektywy 2014/53/UE. Pełny tekst deklaracji zgodności UE jest dostępny pod następującym adresem internetowym: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
