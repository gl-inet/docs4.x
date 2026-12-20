# Jak włączyć tryb OpenVPN TAP-S2S na routerach GL.iNet? {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

Tryb OpenVPN TAP-S2S (site-to-site) łączy sieci LAN dwóch routerów GL.iNet przez tunel OpenVPN.

TAP-S2S przydaje się, gdy chcesz:

- Połączyć dwie oddzielne sieci LAN, aby urządzenia w obu sieciach mogły się ze sobą komunikować.
- Kierować ruch internetowy z sieci LAN klienta przez router serwera.

W tym przewodniku **GL-MT6000** pełni funkcję routera serwera OpenVPN, a **GL-X3000** — routera klienta OpenVPN.

## Porównanie trybów TAP-S2S i TUN {#tap-s2s-vs-tun-mode}

W OpenVPN TAP korzysta z mostkowania Ethernet w warstwie 2, a TUN z routingu IP w warstwie 3.

Ich topologie sieci wyglądają następująco:

![Topologia TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(Topologia sieci TAP-S2S)</small>

![Topologia TUN](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(Topologia sieci TUN)</small>

Poniższa tabela przedstawia główne różnice.

| Działanie | Tryb TAP-S2S | Tryb TUN |
|---|---|---|
| Dostęp do panelu administracyjnego GL-MT6000 z sieci LAN GL-X3000 | Nie używa wirtualnego adresu IP | Używa wirtualnego adresu IP |
| Dostęp do panelu administracyjnego GL-X3000 z sieci LAN GL-X3000 | Używa wirtualnego adresu IP | Nie używa wirtualnego adresu IP |
| Dostęp z sieci LAN GL-X3000 do urządzenia w sieci LAN GL-MT6000 przy użyciu adresu IP urządzenia docelowego | Bezpośredni dostęp | Wymagany dodatkowy routing lub konfiguracja |
| Dostęp do internetu z sieci GL-X3000 | Ruch przechodzi przez GL-MT6000 | Ruch korzysta bezpośrednio z połączenia internetowego GL-X3000 |
| Polityka VPN stosowana w sieci klienta | Obowiązuje polityka GL-MT6000 | Może obowiązywać polityka GL-X3000 |

Wybierz TAP-S2S, jeśli potrzebujesz bezpośredniej komunikacji między dwiema sieciami LAN. Wybierz tryb TUN, jeśli potrzebujesz routowanego dostępu VPN i niezależnych polityk sieciowych po stronie klienta.

## Wymagania wstępne {#prerequisites}

Zanim zaczniesz:

- Oba routery muszą korzystać z oprogramowania układowego v4.5 lub nowszego. Aby zapewnić najlepszą zgodność i dostęp do najnowszych poprawek, zaktualizuj oba routery do najnowszej wersji oprogramowania układowego.
- Router serwera musi mieć publiczny adres IP.
- Na routerze serwera musi działać serwer OpenVPN.
- Na routerze klienta musi działać klient OpenVPN.
- Upewnij się, że oba routery są połączone z internetem.

## Konfiguracja serwera OpenVPN {#set-up-openvpn-server}

1. Zaloguj się do internetowego panelu administracyjnego GL-MT6000 i przejdź do **VPN** -> **OpenVPN Server**.

2. Wybierz **TAP-S2S** jako tryb urządzenia, a następnie kliknij **Apply**.

    ![Wybór trybu TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Kliknij **Export Client Configuration** u dołu strony OpenVPN Server.

    ![Eksport konfiguracji klienta](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    W wyskakującym oknie kliknij **Export**, aby pobrać plik konfiguracji klienta do późniejszego użycia.

    ![Pobieranie konfiguracji klienta](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "Wskazówka"

        1. Adres pokazany powyżej to adres serwera używany w konfiguracji VPN. Może to być publiczny adres IP serwera, domena DDNS lub bieżący adres IP WAN.

        2. Jeśli publiczny adres IP serwera często się zmienia, możesz włączyć DDNS, aby używać domeny DDNS jako adresu serwera.

        3. Od wersji oprogramowania układowego v4.8 możesz wybrać adres serwera spośród publicznego adresu IP, domeny DDNS i bieżącego adresu IP WAN. Po zmianie adres serwera w pliku konfiguracji jest aktualizowany jednocześnie.

4. Kliknij **Start** w prawym górnym rogu, aby uruchomić serwer.

    ![Uruchamianie serwera](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## Konfiguracja klienta OpenVPN {#set-up-openvpn-client}

1. Zaloguj się do internetowego panelu administracyjnego GL-X3000, przejdź do **VPN** -> **VPN Client Profile** i wybierz kartę **OpenVPN** w prawym górnym rogu. W oprogramowaniu układowym v4.8 i starszym przejdź do **VPN** -> **OpenVPN Client**.

2. Kliknij **Add Manually**.

    ![Ręczne dodawanie klienta](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. Na lewym pasku bocznym zostanie automatycznie utworzona grupa. Nadaj jej opisową nazwę i kliknij ikonę znacznika wyboru.

    Prześlij plik konfiguracji w obszarze przesyłania po prawej stronie.

    ![Przesyłanie konfiguracji](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Poczekaj, aż plik konfiguracji przejdzie weryfikację, a następnie kliknij **Apply**.

    ![Zastosowanie przesłanej konfiguracji](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. Plik konfiguracji zostanie przesłany do tego routera klienta. Kliknij ikonę trzech kropek po prawej stronie, a następnie **Start**, aby nawiązać połączenie.

    ![Nawiązywanie połączenia](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## Weryfikacja połączenia {#verify-the-connection}

Po nawiązaniu połączenia TAP-S2S główna sieć LAN routera klienta zostaje połączona mostem z siecią LAN routera serwera. Urządzenia skonfigurowane do automatycznego uzyskiwania adresu IP powinny otrzymać adres z serwera DHCP routera serwera.

Możesz zweryfikować połączenie za pomocą poniższych metod.

??? note "Sprawdzenie stanu VPN"

    Na routerze klienta przejdź do **VPN** -> **VPN Dashboard** i potwierdź, że połączenie OpenVPN jest aktywne.

??? note "Sprawdzenie adresu IP routera klienta"

    Adres IP routera klienta zmienia się po połączeniu TAP-S2S. Aby znaleźć nowy adres IP, zaloguj się do internetowego panelu administracyjnego routera serwera i przejdź do **Clients**.

    Znajdź router klienta i sprawdź przypisany mu adres IP, jak pokazano poniżej.

    ![Nowy adres IP klienta](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    W każdej z poniższych sytuacji router klienta powróci do poprzedniego stanu sieci i zostanie przywrócony jego pierwotny adres IP.

    - Router serwera utraci połączenie sieciowe.
    - Serwer OpenVPN zostanie wyłączony w internetowym panelu administracyjnym routera serwera.
    - Klient OpenVPN zostanie wyłączony w internetowym panelu administracyjnym routera klienta.

??? note "Sprawdzenie ustawień sieciowych podłączonego urządzenia"

    Na komputerze podłączonym do głównej sieci LAN routera klienta sprawdź adres IP, maskę podsieci i bramę domyślną.

    Komputer powinien mieć adres IP w podsieci LAN routera serwera i używać adresu IP LAN routera serwera jako bramy domyślnej.

    Jeśli komputer nadal ma adres z pierwotnej podsieci routera klienta, podłącz go ponownie do sieci lub odnów dzierżawę DHCP.

??? note "Test dostępu między lokalizacjami"

    Z urządzenia podłączonego do sieci LAN routera klienta uzyskaj dostęp do urządzenia w sieci LAN routera serwera, używając adresu IP urządzenia docelowego. Na przykład otwórz interfejs internetowy serwera NAS lub inną dostępną usługę lokalną.

    Powtórz test w przeciwnym kierunku, aby sprawdzić dostęp dwukierunkowy.

    Możesz również użyć `ping`, jeśli urządzenie docelowe zezwala na żądania echa ICMP. Sam nieudany ping nie musi oznaczać problemu z VPN, ponieważ zapora urządzenia docelowego może blokować te żądania.

## Ograniczenia {#limitations}

TAP-S2S obsługuje wyłącznie tryb **Global Proxy**. Polityki VPN skonfigurowane na routerze klienta nie obowiązują, gdy TAP-S2S jest włączony. Ruch internetowy z sieci klienta podlega polityce VPN skonfigurowanej na routerze serwera.

Gdy tunel OpenVPN jest nawiązany w trybie TAP-S2S, na routerze klienta niedostępne są następujące funkcje:

- VPN server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

Masz więcej pytań? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
