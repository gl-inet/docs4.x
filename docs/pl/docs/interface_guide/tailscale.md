# Tailscale {#tailscale}

Tailscale to usługa VPN umożliwiająca bezpieczny i bezproblemowy dostęp do posiadanych urządzeń i aplikacji z dowolnego miejsca na świecie. Więcej informacji na temat Tailscale znajdziesz na [oficjalnej stronie Tailscale](https://tailscale.com/){target="_blank"}.

Funkcja Tailscale w routerach GL.iNet, dostępna od wersji oprogramowania v4.2, umożliwia routerowi dołączenie do wirtualnej sieci Tailscale. Po nawiązaniu połączenia możesz zdalnie uzyskiwać dostęp do routera, w tym do jego zasobów WAN i LAN.

**Uwaga**:

1. Ponieważ Tailscale jest oparty na WireGuard, nie zaleca się jednoczesnego używania Tailscale z żadną z poniższych funkcji ani usług, gdyż może to powodować konflikty routingu: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp, GoodPAS.

2. Ta funkcja jest obecnie w wersji beta i może zawierać błędy.

3. Niektóre modele, mimo że działają na oprogramowaniu v4.2 lub nowszym, nie obsługują Tailscale z powodu niewystarczającej ilości pamięci.

## Obsługiwane modele {#supported-models}

??? "Obsługiwane modele"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Nieobsługiwane modele"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Konfiguracja sieci Tailscale {#set-up-tailscale-network}

Poniżej pokazano przykład z użyciem modelu GL-MT3000.

1. Powiąż urządzenia.

    Najpierw zarejestruj konto Tailscale, a następnie powiąż jedno lub dwa urządzenia (np. smartfon, laptop) ze swoim kontem Tailscale do celów testowych.

    Po powiązaniu zobaczysz urządzenia i ich stan w konsoli administracyjnej Tailscale.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Włącz Tailscale na routerze GL.iNet.

    Zaloguj się do panelu administracyjnego routera i przejdź do **APPLICATIONS** -> **Tailscale**.

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Włącz Tailscale przełącznikiem, a następnie kliknij **Apply**.

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. Po krótkiej chwili interfejs wyświetli **Device Bind Link**. Kliknij Device Bind Link.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    W wyskakującym oknie pojawi się link Tailscale. Kliknij go, aby przejść na stronę Tailscale i się zalogować.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    Po zalogowaniu zostaniesz poproszony o potwierdzenie urządzenia, z którym chcesz się połączyć. Kliknij **Connect**.

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    Po pomyślnym nawiązaniu połączenia zostaniesz automatycznie przekierowany do konsoli administracyjnej Tailscale. Zobaczysz, że adres IP modelu GL-MT3000 to `100.91.130.16`. Teraz możesz używać tego adresu IP do uzyskiwania dostępu do routera.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Przetestuj łączność.

    Na urządzeniach podłączonych do tej samej sieci Tailscale możesz przetestować łączność na trzy sposoby.

    * Użyj polecenia ping

        ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * Połącz się z routerem przez SSH

        ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Uzyskaj dostęp do panelu administracyjnego w przeglądarce

        ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Rozgłaszanie podsieci WAN {#advertise-wan-subnets}

**Uwaga**: W firmware v4.8 i starszych ta funkcja nosi nazwę **Allow Remote Access WAN**.

Po włączeniu tej opcji zasoby po stronie WAN urządzenia są dostępne przez wirtualną sieć Tailscale. Trasy zaczynają działać dopiero po zatwierdzeniu w Tailscale Admin Console.

Na przykład w pokazanej poniżej topologii po włączeniu tej funkcji możesz uzyskać dostęp do `GL-BE9300` przez jego adres IP (`192.168.8.1`) z laptopa Holly `gl-inet-07`. Wynika to z tego, że `GL-BE9300` jest urządzeniem nadrzędnym względem `GL-MT3000`, a ten ostatni jest podłączony do tej samej sieci Tailscale co `gl-inet-07`.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Wykonaj poniższe kroki, aby skonfigurować **Advertise WAN Subnets**.

1. Zaloguj się do panelu administracyjnego routera i przejdź do **APPLICATIONS** -> **Tailscale**.

    Włącz **Advertise WAN Subnets** i kliknij **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Przejdź do konsoli administracyjnej Tailscale. Pojawi się alert informujący, że GL-MT3000 ma podsieci.

    Kliknij ikonę trzech kropek po prawej stronie GL-MT3000 i wybierz **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    W wyskakującym oknie wybierz podsieć WAN routera (`192.168.8.0/24` w tym przykładzie), a następnie kliknij **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    Etykieta **Subnets** pod **GL-MT3000** zmieni kolor na niebieski.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Teraz możesz uzyskać dostęp do GL-BE9300 przez jego adres IP (`192.168.8.1`) z innych urządzeń. W praktyce możesz uzyskać dostęp do wszystkich urządzeń w podsieci `192.168.8.0/24`.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Rozgłaszanie podsieci LAN {#advertise-lan-subnets}

**Uwaga**: W firmware v4.8 i starszych ta funkcja nosi nazwę **Allow Remote Access LAN**.

Po włączeniu tej opcji zasoby po stronie LAN urządzenia są dostępne przez wirtualną sieć Tailscale. Trasy zaczynają działać dopiero po zatwierdzeniu w Tailscale Admin Console.

Na przykład w pokazanej poniżej topologii po włączeniu tej opcji możesz uzyskać dostęp do `GL-MT3000` przez jego adres IP (`192.168.8.165`) z laptopa Holly `gl-inet-07`. Wynika to z tego, że `GL-BE9300` i `gl-inet-07` są podłączone do tej samej sieci Tailscale.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Wykonaj poniższe kroki, aby skonfigurować **Advertise LAN Subnets**.

1. Zaloguj się do panelu administracyjnego routera i przejdź do **APPLICATIONS** -> **Tailscale**.

    Włącz **Advertise LAN Subnets** i kliknij **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Przejdź do konsoli administracyjnej Tailscale. Pojawi się alert informujący, że GL-BE9300 ma podsieci.

    Kliknij ikonę trzech kropek po prawej stronie GL-BE9300 i wybierz **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    W wyskakującym oknie wybierz podsieć LAN routera (`192.168.8.0/24` w tym przykładzie), a następnie kliknij **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    Etykieta **Subnets** pod **GL-BE9300** zmieni kolor na niebieski.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. Po zatwierdzeniu trasy podsieci możesz uzyskać dostęp do urządzeń w podsieci `192.168.8.0/24` z innego urządzenia w tej samej sieci Tailscale, pod warunkiem że urządzenie docelowe zezwala na dostęp do żądanej usługi.

    Na przykład możesz połączyć się przez SSH z GL-MT3000 pod adresem `192.168.8.165`, jak pokazano poniżej.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Własne węzły wyjściowe {#custom-exit-nodes}

Domyślnie Tailscale działa jako sieć nakładkowa: kieruje ruch wyłącznie między urządzeniami z uruchomionym Tailscale i nie przetwarza publicznego ruchu internetowego — na przykład podczas przeglądania witryn takich jak Google.

Mogą jednak zaistnieć sytuacje, w których chcesz, aby Tailscale kierował Twój publiczny ruch internetowy. Na przykład, gdy jesteś poza domem lub podróżujesz za granicę i potrzebujesz dostępu do usług online (np. bankowości) dostępnych wyłącznie w Twoim kraju, możesz ustawić domowy laptop (`gl-inet-07`) z publicznym adresem IP jako Exit Node, a następnie skonfigurować inne urządzenia w tej samej sieci Tailnet — takie jak `GL-BE9300` i `GL-MT3000` widoczne na poniższym obrazku — aby kierowały przez niego swój ruch. Dzięki temu cały publiczny ruch internetowy będzie przekazywany przez Exit Node.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

Gdy cały ruch jest kierowany przez Exit Node, efektywnie korzystasz z domyślnych tras (0.0.0.0/0, ::/0), co działa podobnie jak zwykłe połączenie VPN.

Podsumowując, Exit Node kieruje wychodzący ruch internetowy z urządzeń w sieci Tailnet, działając w praktyce jak serwer VPN. Po połączeniu z Exit Node cały ruch internetowy niebędący ruchem Tailscale wygląda tak, jakby pochodził z jego lokalizacji, co pomaga uzyskać dostęp do treści ograniczonych geograficznie i zwiększa prywatność online. Urządzenie obsługujące to przekazywanie ruchu jest określane jako „Exit Node”.

**Uwaga**: Jeśli serwer DNS routera używa prywatnego adresu IP dostępnego wyłącznie w sieci lokalnej, po uruchomieniu Exit Node możesz utracić dostęp do Internetu. Aby rozwiązać ten problem, zaloguj się do routera, przejdź do **NETWORK** -> **DNS** i ręcznie ustaw publiczny serwer DNS, na przykład 8.8.8.8.

---

W poniższym przykładzie router GL.iNet **GL-MT3000** i domowy laptop **gl-inet-07** znajdują się w tej samej sieci Tailnet.

Poniżej opisano kroki konfiguracji gl-inet-07 jako Exit Node. Alternatywną metodę konfiguracji niestandardowego Exit Node opisano w sekcji [Maskowanie IP](#ip-masquerading).

1. Włącz i zatwierdź trasy podsieci LAN routera.

    W panelu administracyjnym GL-MT3000 przejdź do **APPLICATIONS** -> **Tailscale**, włącz **Advertise LAN Subnets** i kliknij **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Otwórz konsolę administracyjną Tailscale, kliknij ikonę trzech kropek obok GL-MT3000 i wybierz **Edit route settings**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    W wyskakującym oknie zatwierdź trasy podsieci LAN routera i kliknij **Save**.

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. Na urządzeniu, które ma pełnić rolę Exit Node, takim jak gl-inet-07 w tym przykładzie, wybierz **Run exit node**. Poniżej przykład dla systemu Windows.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    Następnie kliknij **Yes**.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. W konsoli administracyjnej Tailscale kliknij ikonę trzech kropek po prawej stronie gl-inet-07 i wybierz **Edit exit node**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    W wyskakującym oknie wybierz **Allow exit node routing for gl-inet-07** i kliknij **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Zaloguj się do panelu administracyjnego GL-MT3000, przejdź do **APPLICATIONS** -> **Tailscale** i włącz **Custom Exit Node**.

    Kliknij przycisk odświeżania, wybierz adres IP gl-inet-07 z menu rozwijanego, a następnie kliknij **Apply**.

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    Urządzenia podłączone do routera będą wtedy kierować swój ruch przez Exit Node, aby uzyskać dostęp do Internetu, a cały ruch internetowy będzie wyglądał tak, jakby pochodził z lokalizacji Exit Node.

5. **Rozwiązywanie problemów**: Jeśli po włączeniu **Custom Exit Node** urządzenia podłączone do routera GL.iNet nie mają dostępu do Internetu, sprawdź, czy w konsoli administracyjnej Tailscale włączono trasy podsieci LAN routera.

    W panelu administracyjnym routera może pojawić się odpowiedni komunikat, jak pokazano poniżej.

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    Aby rozwiązać problem, włącz trasy podsieci routera w konsoli administracyjnej Tailscale zgodnie z **Krokiem 1** powyżej.

## Run Exit Node {#run-exit-node}

> Ta funkcja została wprowadzona w firmware v4.9.

Uruchomienie węzła wyjściowego na routerze pozwala innym urządzeniom w tailnet kierować cały wychodzący ruch internetowy przez publiczny adres IP tego routera.

W poniższej topologii laptop znajduje się w Bostonie, a router GL-MT3000 w Hongkongu. Oba urządzenia zostały dodane do tego samego tailnet Tailscale. Po ustawieniu GL-MT3000 jako węzła wyjściowego cały ruch wychodzący laptopa będzie wychodził do Internetu przez ten router w Hongkongu, a zewnętrzny publiczny adres IP laptopa będzie rozpoznawany jako adres IP z Hongkongu, a nie z Bostonu.

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Wskazówka**: Zalecamy wyłączenie wygasania klucza dla węzła wyjściowego, aby uniknąć przerw w łączności po wygaśnięciu klucza uwierzytelniania.*

Wykonaj te kroki, aby skonfigurować GL-MT3000 jako Exit Node.

1. Dodaj GL-MT3000 i laptop podróżny do tego samego tailnet Tailscale.

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. W panelu administracyjnym urządzenia GL-MT3000 włącz **Run Exit Node** i kliknij **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. W Tailscale Admin Console pod GL-MT3000 pojawi się etykieta "Exit Node".

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Kliknij ikonę trzech kropek obok GL-MT3000 i wybierz **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. W wyskakującym oknie wybierz **Allow exit node routing for gl-mt3000** i kliknij **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    Po zastosowaniu zmian etykieta Exit Node pod GL-MT3000 zmieni kolor na niebieski.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Wyłącz wygasanie klucza.

    Ze względów bezpieczeństwa użytkownicy muszą okresowo ponownie uwierzytelniać się na każdym ze swoich urządzeń. Aby uniknąć przerw w łączności po wygaśnięciu klucza uwierzytelniania węzła wyjściowego, zalecamy wyłączenie wygasania klucza dla węzła wyjściowego. Kliknij [tutaj](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"}, aby dowiedzieć się więcej o wygasaniu kluczy.

    Kliknij ikonę trzech kropek po prawej stronie GL-MT3000 i wybierz **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    Po zastosowaniu ustawienia pod GL-MT3000 pojawi się etykieta "Expiry disabled".

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Wybierz GL-MT3000 jako węzeł wyjściowy dla laptopa podróżnego.

    Uruchom Tailscale na laptopie podróżnym. Ikona Tailscale pojawi się w zasobniku systemowym w prawym dolnym rogu.

    Kliknij ikonę prawym przyciskiem myszy, kliknij **Exit nodes** i wybierz **gl-mt3000**.

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    Od tej chwili cały ruch wychodzący z tego laptopa podróżnego będzie wychodził do Internetu przez GL-MT3000.

8. Przetestuj łączność.

    1. Na laptopie podróżnym otwórz przeglądarkę i odwiedź [ipcheck.ing](https://ipcheck.ing/){target="_blank"} lub inną stronę do sprawdzania IP. Strona wyświetli publiczny adres IP należący do węzła wyjściowego Tailscale, potwierdzając, że laptop uzyskuje dostęp do Internetu przez ten węzeł wyjściowy, w tym przykładzie przez GL-MT3000 w Hongkongu.

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Naciśnij `Win+R`, wpisz `cmd`, aby uruchomić Wiersz polecenia, a następnie uruchom `tracert google.com`, aby prześledzić trasy ruchu wychodzącego. Wynik polecenia pokazuje wszystkie przeskoki routingu dla ruchu internetowego. Jeśli konfiguracja jest poprawna, przy pierwszym przeskoku powinien pojawić się adres `100.79.239.16` (adres IP Tailscale routera MT3000), jak pokazano poniżej. Oznacza to, że wychodzący ruch internetowy jest kierowany przez ten router.

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Odłącz węzeł wyjściowy, aby wykonać test porównawczy.

        Kliknij prawym przyciskiem myszy ikonę Tailscale w zasobniku systemowym w prawym dolnym rogu, kliknij **Exit nodes**, a następnie wybierz **None**, aby przestać używać węzła wyjściowego.

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Otwórz nową kartę przeglądarki i odwiedź [ipcheck.ing](https://ipcheck.ing/){target="_blank"} lub inny serwis sprawdzania IP. Teraz zostanie pokazany natywny publiczny adres IP laptopa, co dowodzi, że urządzenie używa lokalnego połączenia internetowego, w tym przykładzie z Bostonu.

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

Więcej informacji zawiera strona [Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}.

## Maskowanie IP {#ip-masquerading}

**Uwaga**: Ta funkcja została wprowadzona w firmware v4.9.

Maskowanie IP to mechanizm maskowania adresów sieciowych. Po włączeniu tej opcji na routerze źródłowe adresy IP pakietów pochodzących od klientów LAN są automatycznie zastępowane adresem IP interfejsu Tailscale routera. Oznacza to, że inne węzły w sieci Tailscale rozpoznają cały ruch przekazywany przez router podsieci jako pochodzący z samego routera, a nie z pierwotnego klienta LAN.

Maskowanie IP jest zalecane w następujących sytuacjach:

- Podczas konfigurowania niestandardowego Exit Node, jeśli nie chcesz konfigurować tras podsieci w konsoli administracyjnej Tailscale i wolisz, aby router przekazywał cały ruch klientów w prostszy sposób.

- Gdy na urządzeniach LAN nie można zainstalować Tailscale, ale muszą one uzyskiwać dostęp do sieci Tailscale za pośrednictwem routera.

W poniższym przykładzie routery GL.iNet GL-BE9300 i GL-MT3000 znajdują się w tej samej sieci Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Wykonaj poniższe kroki, aby skonfigurować **niestandardowy Exit Node** na GL-BE9300.

1. Zaloguj się do panelu administracyjnego GL-BE9300, przejdź do **APPLICATIONS** -> **Tailscale**, włącz **IP Masquerading**, a następnie kliknij **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    Po włączeniu maskowania IP nie trzeba konfigurować tras podsieci w konsoli administracyjnej Tailscale. Klienci LAN połączeni z routerem mogą uzyskiwać bezpośredni dostęp do sieci Tailscale za pośrednictwem wirtualnego adresu IP Tailscale routera.

    W tym przykładzie GL-BE9300 (`100.90.133.4`) i GL-MT3000 (`100.79.239.16`) mają wirtualne adresy IP Tailscale. Komputer połączony z GL-BE9300 może uzyskać bezpośredni dostęp do panelu administracyjnego GL-MT3000, używając adresu IP interfejsu Tailscale routera GL-BE9300 jako adresu źródłowego.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Wybierz urządzenie, którego chcesz użyć jako Exit Node, na przykład GL-MT3000 w tym przykładzie, i włącz **Run exit node**.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    Następnie kliknij **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. W konsoli administracyjnej Tailscale skonfiguruj GL-MT3000 jako Exit Node.

    Kliknij ikonę trzech kropek po prawej stronie GL-MT3000 i wybierz **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    W wyskakującym oknie wybierz **Allow exit node routing for gl-mt3000** i kliknij **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    Po zastosowaniu zmian etykieta Exit Node pod GL-MT3000 zmieni kolor na niebieski.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. Aby uniknąć przerw w łączności po wygaśnięciu klucza uwierzytelniania Exit Node, możesz włączyć **Disable Key Expiry**.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    Po zastosowaniu ustawienia pod GL-MT3000 pojawi się etykieta "Expiry disabled".

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Wróć do panelu administracyjnego GL-BE9300, przejdź do **APPLICATIONS** -> **Tailscale** i włącz **Custom Exit Nodes**. Kliknij przycisk odświeżania, wybierz adres IP GL-MT3000 z menu rozwijanego, a następnie kliknij **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

Po zakończeniu konfiguracji urządzenia połączone z routerem GL-BE9300 będą kierować ruch przez Exit Node GL-MT3000, aby uzyskiwać dostęp do Internetu, a cały ruch internetowy będzie wyglądał tak, jakby pochodził z lokalizacji Exit Node.

---

Nadal masz pytania? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
