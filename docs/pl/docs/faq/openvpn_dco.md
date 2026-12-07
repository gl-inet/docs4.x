# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) to funkcja przyspieszająca OpenVPN. Gdy urządzenie korzysta z tej funkcji, szyfrowanie i odszyfrowywanie pakietów odbywa się w jądrze zamiast w procesie OpenVPN działającym w przestrzeni użytkownika. Znacznie zwiększa to przepustowość VPN i zmniejsza obciążenie procesora.

W tym artykule opisano, czym jest OpenVPN DCO, jak działa na routerach GL.iNet oraz jak sprawdzić, czy urządzenie obsługuje tę funkcję.

## 1. Co to jest OpenVPN DCO? {#1-what-is-openvpn-dco}

Połączenie OpenVPN składa się z dwóch części:

* **Kanał sterowania** – uzgadnianie TLS, uwierzytelnianie, negocjowanie kluczy i zarządzanie sesją.

* **Kanał danych** – szyfrowanie, odszyfrowywanie i przekazywanie każdego pakietu przesyłanego przez tunel.

Tradycyjnie obie części działają w procesie `openvpn` w przestrzeni użytkownika. Każdy pakiet jest kopiowany z jądra do procesu OpenVPN, szyfrowany lub odszyfrowywany, a następnie kopiowany z powrotem do jądra i przekazywany dalej. Podwójne kopiowanie i przetwarzanie w jednym wątku to główne powody, dla których przepustowość OpenVPN jest zwykle ograniczona do kilkuset Mbps nawet na wydajnym sprzęcie.

OpenVPN DCO (Data Channel Offload, zapisywane także jako `ovpn-dco`) przenosi **kanał danych** do jądra za pomocą dedykowanego modułu jądra. Proces `openvpn` w przestrzeni użytkownika obsługuje wyłącznie **kanał sterowania** i odpowiada za funkcje sterujące:

* Pakiety są szyfrowane, odszyfrowywane i przekazywane bezpośrednio w jądrze, bez przesyłania ich do procesu w przestrzeni użytkownika i z powrotem.

* Przetwarzanie można rozdzielić między wiele rdzeni procesora, dzięki czemu jeden proces nie ogranicza przepustowości.

* Certyfikaty, uwierzytelnianie i pełna poufność przekazywania (Perfect Forward Secrecy) działają jak wcześniej. Kanał danych musi używać obsługiwanego szyfru AEAD.

W tabeli przedstawiono najważniejsze różnice:

| | OpenVPN bez DCO | OpenVPN z DCO |
| -------------------- | ------------------------------------------ | ------------------------------------------- |
| Kanał danych | Przestrzeń użytkownika (proces `openvpn`) | Przestrzeń jądra (moduł jądra DCO) |
| Kanał sterowania | Przestrzeń użytkownika | Przestrzeń użytkownika (bez zmian) |
| Kopiowanie pakietów | Z jądra do przestrzeni użytkownika i z powrotem | Minimalne, w obrębie jądra |
| Wykorzystanie wielu rdzeni | Jeden wątek ograniczony do jednego rdzenia procesora | Równolegle na wielu rdzeniach procesora |
| Szyfr kanału danych | AEAD i zgodne szyfry bez AEAD | Tylko AEAD, np. AES-GCM lub CHACHA20-POLY1305 |
| Typowa przepustowość | Setki Mbps | Do kilku Gbps, zależnie od sprzętu |

OpenVPN DCO wymaga **OpenVPN 2.6.0 lub nowszej wersji** i odpowiedniego modułu jądra DCO. Jeśli konfiguracja zawiera opcję niezgodną z DCO, np. kompresję, OpenVPN może wyłączyć DCO i skorzystać z tradycyjnego kanału danych w przestrzeni użytkownika.

## 2. OpenVPN DCO na routerach GL.iNet {#2-openvpn-dco-on-glinet-routers}

### 2.1 Korzyści {#21-benefits}

Na routerach GL.iNet OpenVPN DCO jest częścią oprogramowania sprzętowego i nie wymaga instalowania dodatkowego pakietu. Gdy router korzysta z odpowiedniej wersji oprogramowania, a tunel uzgodniony z drugim urządzeniem jest zgodny z DCO, router obsługuje kanał danych w jądrze.

Funkcja zapewnia następujące korzyści:

* **Znacznie większa przepustowość OpenVPN.** W zależności od modelu OpenVPN może osiągać kilkaset Mbps, a nawet 1.5 Gbps. Pozwala to efektywnie korzystać z OpenVPN na łączach gigabitowych.

* **Mniejsze obciążenie procesora i niższe opóźnienia.** Szyfrowanie nie zajmuje wszystkich zasobów procesora. Router nadal szybko reaguje, a funkcje takie jak Wi-Fi, blokowanie reklam i statystyki ruchu działają jak zwykle.

* **Większa stabilność długich sesji.** Przetwarzanie w jądrze zapobiega ograniczeniom wydajności procesu w przestrzeni użytkownika przy dużym natężeniu ruchu. Jest to przydatne w połączeniach site-to-site i stale aktywnych tunelach.

DCO działa zarówno wtedy, gdy router GL.iNet jest **klientem OpenVPN** i łączy się z usługą VPN lub zdalnym serwerem, jak i wtedy, gdy jest **serwerem OpenVPN** i przyjmuje połączenia od zdalnych klientów.

Szybkość OpenVPN zależy także od urządzenia po drugiej stronie tunelu. Jeśli urządzenie nie obsługuje DCO, przetwarza pakiety w przestrzeni użytkownika i ogranicza szybkość tunelu.

### 2.2 Obsługiwane modele {#22-supported-models}

OpenVPN DCO jest dostępne na routerach GL.iNet, które można zaktualizować do **oprogramowania sprzętowego v4.8 lub nowszego**. Modele te mają już **OpenVPN 2.6.0 lub nowszą wersję**, co spełnia minimalne wymagania funkcji DCO.

??? "Obsługiwane modele"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **Uwaga**: Modele oznaczone symbolem ※ obsługują OpenVPN DCO w oprogramowaniu sprzętowym od wersji beta v4.8.2.

??? "Nieobsługiwane modele"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

### 2.3 Jak włączyć OpenVPN DCO {#23-how-to-enable-it}

Na obsługiwanych routerach GL.iNet funkcja OpenVPN DCO jest wbudowana w oprogramowanie sprzętowe i działa automatycznie.

Jeśli router GL.iNet spełnia wszystkie poniższe wymagania, używa DCO automatycznie przy każdym nawiązaniu tunelu OpenVPN. To, czy urządzenie po drugiej stronie również korzysta z DCO, należy sprawdzić osobno na tym urządzeniu. Zobacz [3.2 Sprawdzanie zgodności](#32-compatibility-check).

1. Użyj obsługiwanego modelu. Zobacz [2.2 Obsługiwane modele](#22-supported-models).
2. Zaktualizuj oprogramowanie sprzętowe do wersji v4.8 lub nowszej.
3. Skonfiguruj [klienta OpenVPN](../interface_guide/openvpn_client.md) lub [serwer OpenVPN](../interface_guide/openvpn_server.md) na routerze GL.iNet.
4. Użyj trybu **Tun** i odpowiedniego profilu klienta TUN. Zachowaj domyślny szyfr **AES-256-GCM** lub wybierz inny obsługiwany szyfr AEAD, np. CHACHA20-POLY1305. Sprawdź, czy profil nie zawiera opcji niezgodnych z DCO, np. `compress` lub `disable-dco`.

## 3. OpenVPN DCO na innych urządzeniach {#3-openvpn-dco-on-other-devices}

### 3.1 Typowy scenariusz {#31-typical-scenario}

W typowym scenariuszu router GL.iNet działa jako **serwer OpenVPN** w domu, w biurze lub na routerze podróżnym z publicznym adresem IP. Wyeksportowany plik konfiguracji klienta importuje się na innym urządzeniu obsługującym OpenVPN DCO, na przykład:

* na innym routerze GL.iNet, używanym jako klient tunelu site-to-site lub tunelu dostępu zdalnego,

* na komputerze z systemem Linux, minikomputerze lub serwerze x86 z OpenVPN 2.6.0 lub nowszą wersją i modułem jądra DCO,

* na dowolnym innym routerze, urządzeniu NAS lub urządzeniu sieciowym, którego oprogramowanie zawiera OpenVPN 2.6.0 lub nowszą wersję z włączonym DCO.

### 3.2 Sprawdzanie zgodności {#32-compatibility-check}

Upewnij się, że urządzenie po drugiej stronie spełnia wszystkie poniższe warunki.

??? "Warunek 1: OpenVPN 2.6.0 lub nowsza wersja i odpowiadająca jej obsługa DCO w jądrze"

    Uruchom na urządzeniu następujące polecenie:

    ```
    openvpn --version
    ```

    Wymagana jest wersja **2.6.0 lub nowsza**. OpenVPN musi być skompilowany z obsługą DCO, a dla uruchomionego jądra musi być dostępny odpowiedni moduł DCO. Sam numer wersji nie wystarczy.

    W OpenVPN 2.6 znacznik `[DCO]` w informacjach o wersji oznacza, że OpenVPN skompilowano z obsługą DCO. Sam znacznik nie potwierdza, że moduł jądra jest dostępny lub że tunel korzysta z DCO.

    W systemie Linux uruchom tunel i sprawdź dziennik uruchamiania OpenVPN. Komunikat taki jak `DCO device tun0 opened` potwierdza otwarcie interfejsu DCO przez OpenVPN. Nazwa interfejsu może być inna. Jeśli w dzienniku znajduje się komunikat "Kernel support for ovpn-dco missing, disabling data channel offload", wymagane wsparcie jądra jest niedostępne, a DCO jest wyłączone.

??? "Warunek 2: używany jest szyfr AES-GCM lub CHACHA20-POLY1305"

    DCO obsługuje wyłącznie szyfry AEAD. Sprawdź ustawienie `data-ciphers` lub `cipher` w opcjach przekazywanych przez serwer lub w profilu klienta:

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    Na routerze GL.iNet domyślna wartość **Encryption Algorithm** to **AES-256-GCM**. W OpenVPN 2.6 sprawdź ustawienia `data-ciphers` w obu punktach końcowych i upewnij się, że tunel negocjuje obsługiwany szyfr AEAD.

    Jeżeli tunel używa starszego szyfru, takiego jak AES-256-CBC, DCO nie jest używane.

??? "Warunek 3: konfiguracja nie zawiera opcji niezgodnych z DCO"

    Ustaw **Device Mode** serwera na **Tun** i użyj odpowiedniego profilu klienta TUN. Sprawdź konfigurację lokalną w obu punktach końcowych i opcje przekazywane przez serwer pod kątem ustawień wyłączających DCO:

    * `disable-dco`

    * `compress`

    * pozostałe opcje niezgodne z DCO

    Jeśli taka opcja jest obecna, OpenVPN automatycznie wyłącza DCO.

**Skrócona lista kontrolna**

| Element do sprawdzenia | Wymaganie |
| ---------------------------- | ----------------------------------------------------------------- |
| `openvpn --version` | 2.6.0 lub nowsza wersja |
| Obsługa DCO | OpenVPN skompilowano z obsługą DCO, odpowiedni moduł jądra jest dostępny, a dzienniki uruchamiania potwierdzają użycie DCO. |
| Szyfr danych | AES-GCM lub CHACHA20-POLY1305 |
| Opcje przekazywane przez serwer lub profil klienta | Brak opcji `disable-dco`, `compress` i innych opcji niezgodnych z DCO. |

### 3.3 Konfiguracja {#33-setup-steps}

Kroki są takie same niezależnie od urządzenia używanego jako klient:

1. Na routerze GL.iNet przejdź do **VPN** -> **OpenVPN Server**. Kliknij **Generate Configuration**, aby rozpocząć konfigurację. Sprawdź, czy **Device Mode** ma wartość **TUN**, a **Encryption Algorithm** ma wartość **AES-256-GCM**. Następnie kliknij **Export Client Configuration**.
2. Uruchom serwer OpenVPN.
3. Zaimportuj plik `.ovpn` na drugim urządzeniu wraz z danymi logowania, jeśli są wymagane.
4. Uruchom tunel. Każde urządzenie samodzielnie sprawdza warunki w sekcji [3.2 Sprawdzanie zgodności](#32-compatibility-check) i przenosi obsługę kanału danych do jądra, jeśli warunki są spełnione.

Pamiętaj o następujących zasadach:

* **Każdy punkt końcowy sprawdza własną konfigurację.** Klient i serwer OpenVPN wymagają lokalnej obsługi DCO oraz zgodnych ustawień tunelu.
* **Każdy punkt końcowy przenosi obsługę kanału danych niezależnie.** Urządzenie używa DCO, jeśli jego konfiguracja i uzgodnione ustawienia tunelu są zgodne z DCO. Jeśli drugie urządzenie nie obsługuje DCO, tunel nadal jest nawiązywany normalnie. Tamto urządzenie przetwarza pakiety w przestrzeni użytkownika, co ogranicza ogólną szybkość. Po Twojej stronie DCO nadal działa.
* **Publiczne usługi VPN często nie używają DCO.** Wielu komercyjnych dostawców nie włączyło tej funkcji na swoich serwerach. Router nadal może korzystać z DCO, ale szybkość tunelu ogranicza wtedy serwer dostawcy działający w przestrzeni użytkownika. Aby korzystać z DCO po obu stronach, użyj samodzielnie utrzymywanego serwera, np. na routerze GL.iNet.

---

Powiązane artykuły:

* [Klient OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [Serwer OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN Data Channel Offload (oficjalny plik README)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: większa wydajność VPN](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

Masz pytania? Odwiedź [forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
