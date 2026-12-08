# GoodPAS {#goodpas}

**Uwaga**: ten przewodnik dotyczy firmware **v4.11.1** i nowszego. Jeśli urządzenie korzysta z innej wersji firmware, wybierz odpowiedni przewodnik z poniższej listy.

<div class="gl-link-select" data-label="Wersja oprogramowania układowego" data-placeholder="Firmware v4.11.1 i nowsze" markdown="1">

- [Firmware v4.11.0 i starsze](goodpas.md)

</div>

---

W menu po lewej stronie panelu administracyjnego przejdź do **CLOUD SERVICES** -> **GoodPAS**.

GoodPAS to rozwiązanie GL.iNet do prywatnego dostępu zdalnego, które łączy sprzęt i oprogramowanie. Na routerach GL.iNet GoodPAS korzysta z protokołu AmneziaWG z wbudowanym maskowaniem ruchu. Zapewnia w ten sposób stabilne, bezpieczne połączenia do zdalnego dostępu z dowolnego miejsca.

GoodPAS nawiązuje bezpieczne połączenia między węzłem głównym a co najmniej jednym węzłem klienckim. Węzeł główny udostępnia swoją sieć lokalną i pełni funkcję węzła wyjściowego do Internetu dla węzłów klienckich. Ruch internetowy z tych węzłów wychodzi przez sieć węzła głównego, korzystając z jej publicznego adresu IP.

Routery domowe i adaptery GoodPAS mogą działać wyłącznie jako węzły główne. Routery podróżne i urządzenia z aplikacją GoodPAS mogą działać wyłącznie jako węzły klienckie.

Węzły klienckie można sparować z węzłem głównym za pomocą tymczasowego kodu dostępu wygenerowanego przez węzeł główny. Rejestracja konta ani logowanie nie są wymagane. Dzięki temu możesz korzystać z sieci domowej w podróży lub podczas pracy zdalnej.

**Uwaga**:

1. Aby połączyć urządzenie z aplikacją GoodPAS (węzeł kliencki) z routerem (węzeł główny), router musi mieć firmware v4.11.1 lub nowsze.

2. Ze względu na możliwość wystąpienia konfliktów routingu unikaj jednoczesnego korzystania z GoodPAS i następujących funkcji: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale, Tor.

3. Gdy GoodPAS jest włączony, funkcja **Network Mode** jest niedostępna.

4. Po włączeniu GoodPAS ma najwyższy priorytet routingu i nie można go połączyć kaskadowo z klientem VPN.

    Jeśli na przykład routery A i B utworzą sieć GoodPAS, a router B będzie węzłem wyjściowym, ruch przesyłany przez GoodPAS wyjdzie do Internetu przez publiczny adres IP interfejsu WAN routera B. Dzieje się tak również wtedy, gdy na routerze B działa klient VPN. Ruch ten nie przechodzi przez tunel klienta VPN routera B.

## Szybka konfiguracja {#quick-setup}

W tym przykładzie skonfigurujesz sieć GoodPAS na routerach **Flint 2 (GL-MT6000)** i **Beryl AX (GL-MT3000)**.

Flint 2 będzie routerem domowym (węzłem głównym). Beryl AX będzie routerem podróżnym (węzłem klienckim) i będzie kierować ruch do Flint 2, aby uzyskać dostęp do Internetu.

![Topologia sieci](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Połącz Flint 2 z Internetem.

    Zaloguj się do panelu administracyjnego Flint 2 i przejdź do strony **INTERNET**. Połącz router z Internetem, korzystając z jednej z obsługiwanych metod: **Ethernet**, **Repeater**, **Tethering** lub **Cellular**.

    W poniższym przykładzie router Flint 2 jest podłączony kablem Ethernet do modemu dostawcy Internetu (Hong Kong Broadband Network Ltd).

    ![Połączenie internetowe routera domowego](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Wygeneruj kod dostępu.

    W panelu administracyjnym Flint 2 przejdź do **CLOUD SERVICES** -> **GoodPAS**. Kliknij **Get Started**.

    ![Węzeł główny](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    W sekcji **Client Invitations** kliknij **Generate Access Code**.

    ![Przycisk generowania kodu dostępu](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    Router wygeneruje kod dostępu. Za pomocą tego kodu możesz połączyć z tym węzłem głównym router podróżny GL.iNet lub urządzenie z aplikacją GoodPAS.

    Jeśli korzystasz z aplikacji GoodPAS na urządzeniu mobilnym, możesz też połączyć się, skanując kod QR.

    **Uwaga**: kod dostępu jest ważny przez **30** minut. Po jego wygaśnięciu wygeneruj nowy kod. Jednocześnie może oczekiwać na użycie maksymalnie 5 kodów dostępu. Jeśli osiągniesz ten limit, usuń nieużyty kod przed wygenerowaniem kolejnego.

    ![Wygenerowany kod dostępu](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Połącz Beryl AX z Internetem.

    Zaloguj się do panelu administracyjnego Beryl AX i przejdź do strony **INTERNET**. Połącz router z Internetem, korzystając z jednej z obsługiwanych metod: **Ethernet**, **Repeater**, **Tethering** lub **Cellular**.

    W poniższym przykładzie router Beryl AX jest połączony z hotspotem osobistym iPhone’a 17 w Shenzhen, który korzysta z sieci China Unicom w prowincji Guangdong.

    ![Połączenie internetowe routera podróżnego](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Wprowadź kod dostępu.

    W panelu administracyjnym Beryl AX przejdź do **CLOUD SERVICES** -> **GoodPAS**. Kliknij **Get Started**.

    ![Węzeł kliencki](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Wprowadź kod dostępu uzyskany w kroku 2.

    ![Wprowadzanie kodu dostępu](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Poczekaj na zakończenie weryfikacji.

    ![Trwa weryfikacja](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX połączy się z Flint 2. Możesz teraz bezpiecznie korzystać z Internetu przez sieć domową.

5. Zarządzaj połączeniem GoodPAS.

    Na routerze podróżnym możesz sprawdzić stan połączenia, uruchomić test prędkości łącza i zsynchronizować ustawienia Wi-Fi.

    ![Połączenie na routerze podróżnym](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    Na routerze domowym możesz także sprawdzić, które urządzenia są połączone i jak długo trwa ich połączenie, rozłączać urządzenia oraz zarządzać wygasłymi kodami dostępu.

    ![Połączenie na routerze domowym](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## Test łączności {#test-connectivity}

1. Połącz laptop lub smartfon z siecią Wi-Fi routera Beryl AX.

2. Otwórz przeglądarkę i przejdź do [ipcheck.ing](https://ipcheck.ing/){target="_blank"} lub innej strony do sprawdzania adresu IP.

    Strona wyświetli publiczny adres IP używany przez Flint 2. Oznacza to, że Beryl AX łączy się z Internetem przez Flint 2.

    ![Publiczny adres IP routera Flint 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Rozłącz połączenie GoodPAS na routerze Beryl AX i odśwież stronę, aby ponownie sprawdzić adres IP.

    Strona wyświetli publiczny adres IP używany przez Beryl AX. Oznacza to, że Beryl AX łączy się z Internetem przez swoją sieć lokalną.

    ![Publiczny adres IP routera Beryl AX](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Test prędkości łącza {#link-speed-test}

Funkcja **Link Speed Test** mierzy prędkość połączenia między węzłem głównym a węzłem klienckim przez łącze GoodPAS.

**Uwaga**: pomiar obejmuje wyłącznie przepustowość łącza GoodPAS. Rzeczywista prędkość połączenia internetowego nie jest mierzona.

![Test prędkości łącza](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Kliknij **Run Speedtest** i poczekaj na wyniki, jak pokazano poniżej.

![Wyniki testu prędkości łącza](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency** pokazuje opóźnienie połączenia w milisekundach (ms).

- **Link Speed** pokazuje prędkość połączenia w megabitach na sekundę (Mbps).

- **Last Time** wskazuje datę i godzinę ostatniego testu.

## Synchronizacja ustawień Wi-Fi {#sync-wireless-settings}

Funkcja **Sync Wireless Settings** pozwala routerowi podróżnemu (węzłowi klienckiemu) pobrać nazwy (SSID) i hasła sieci Wi-Fi z routera domowego (węzła głównego). Urządzenia, na których zapisano te dane, mogą się połączyć bez konieczności wprowadzania nowej nazwy sieci Wi-Fi lub hasła.

**Uwaga**: ta funkcja jest dostępna wyłącznie na routerach skonfigurowanych jako węzły klienckie.

W tej sekcji kliknij **Get Now**, aby pobrać listę dostępnych sieci Wi-Fi routera domowego.

![Pobieranie listy sieci Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Wybierz co najmniej jedną sieć do synchronizacji. Jeśli na przykład wybierzesz tylko sieć 5 GHz routera domowego, jej nazwa i hasło zostaną zastosowane w sieci 5 GHz routera podróżnego. Kliknij **Sync**.

![Wybór sieci Wi-Fi do synchronizacji](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

Zsynchronizowana sieć Wi-Fi pojawi się w tej sekcji, jak pokazano poniżej.

![Zsynchronizowana sieć Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

Zaktualizowane ustawienia Wi-Fi można też sprawdzić na stronie **WIRELESS** routera podróżnego. Sieci pominięte przy synchronizacji zachowują dotychczasowe ustawienia.

![Zaktualizowane ustawienia Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. Synchronizacja zmienia ustawienia wyłącznie wybranych sieci Wi-Fi na routerze podróżnym. Urządzenia połączone z taką siecią mogą zostać rozłączone i wymagać ponownego połączenia przy użyciu zsynchronizowanych danych.

    2. Rozłączenie lub zresetowanie GoodPAS na routerze podróżnym nie przywraca automatycznie poprzednich ustawień Wi-Fi. Aby je przywrócić, przejdź do strony **WIRELESS** i zmień je ręcznie.

## Tryb dostępu {#access-mode}

Na routerze podróżnym rozwiń sekcję **Access Mode**, aby włączyć lub wyłączyć opcję **Visible on LAN**.

![Opcja widoczności w sieci LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- Gdy opcja jest **włączona**, urządzenia mogą komunikować się bezpośrednio z urządzeniami lokalnymi, a cały ruch internetowy nadal przechodzi przez bezpieczny tunel. Dostęp do sieci lokalnej węzła głównego może być niedostępny.

- Gdy opcja jest **wyłączona**, urządzenia są ukryte przed innymi urządzeniami w sieci lokalnej, do której podłączony jest węzeł kliencki. Usługi lokalne, takie jak CarPlay, udostępnianie ekranu i łączność z urządzeniami inteligentnego domu, mogą przestać działać. Dostęp do sieci lokalnej węzła głównego jest możliwy, a cały ruch internetowy przechodzi przez bezpieczny tunel.

## Często zadawane pytania {#faq}

1. **Jaki format ma dynamiczny kod dostępu i jak długo jest ważny?**

    Kod składa się wyłącznie z 8 wielkich liter i jest ważny przez **30** minut.

2. **Czy mogę użyć tego samego kodu dostępu na kilku urządzeniach?**

    Każdy kod dostępu pozwala połączyć tylko jedno urządzenie. Aby połączyć kolejne, wygeneruj nowy kod dostępu.

3. **Co się stanie, jeśli usunę węzeł kliencki z listy klientów GoodPAS na węźle głównym?**

    Węzeł kliencki rozłączy się z GoodPAS i będzie uzyskiwać dostęp do Internetu przez swoją sieć lokalną. Aby ponownie nawiązać połączenie, wygeneruj nowy kod dostępu na węźle głównym i wprowadź go na węźle klienckim.

4. **Kiedy router podróżny przechodzi w stan oczekiwania?**

    Router podróżny przechodzi w stan oczekiwania, gdy węzeł główny utraci dostęp do Internetu.

5. **Jak działa przycisk Reset w prawym górnym rogu strony GoodPAS na routerze podróżnym?**

    Usuwa wszystkie bieżące ustawienia GoodPAS na routerze podróżnym i rozłącza bezpieczne łącze. W panelu routera podróżnego ponownie wyświetli się strona **GoodPAS**. Tej operacji nie można cofnąć.

    ![Resetowanie GoodPAS na węźle klienckim](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Co stanie się z routerem podróżnym, jeśli zresetuję GoodPAS na routerze domowym?**

    Zresetowanie GoodPAS na routerze domowym usuwa połączonych klientów. Będą oni uzyskiwać dostęp do Internetu przez swoje sieci lokalne. W panelu routera domowego ponownie wyświetli się strona **GoodPAS**.

    ![Resetowanie GoodPAS na węźle głównym](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Dlaczego urządzenia z aplikacją GoodPAS nie mogą połączyć się z moim routerem domowym?**

    Sprawdź, czy router domowy ma firmware v4.11.1 lub nowsze oraz czy kod dostępu jest nieużyty i nadal ważny. Jeśli kod został już użyty lub wygasł, wygeneruj nowy.

---

Masz dodatkowe pytania? Odwiedź nasze [forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
