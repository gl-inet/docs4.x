# Port Ethernet {#ethernet-port}

**Uwaga**: Ta strona dotyczy firmware w wersji v4.10 i nowszych. Jeśli urządzenie korzysta z innej wersji oprogramowania sprzętowego, użyj poniższego selektora, aby przejść do odpowiedniego przewodnika.

<div class="gl-link-select" data-label="Wersja firmware" data-placeholder="Firmware v4.10 i nowsze" markdown="1">

- [Oprogramowanie sprzętowe v4.9 i starsze](ethernet_port.md)

</div>

---

W panelu administracyjnym po lewej stronie przejdź do **NETWORK** -> **Ethernet Port**.

Na tej stronie są wyświetlane wszystkie interfejsy routera. Można sprawdzić stan połączenia każdego interfejsu, zarządzać rolami portów Ethernet (WAN lub LAN) oraz wyświetlać szczegóły portu, takie jak adres MAC i wynegocjowana prędkość. Można również przypisać interfejsy fizyczne do dowolnej utworzonej podsieci.

W poniższym przykładzie użyto Slate 7 (GL-BE3600). Dostępne porty mogą się różnić w zależności od modelu.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: niebieskie podświetlenie ikony portu oznacza aktywne łącze fizyczne.

- **Link Down**: szara ikona portu oznacza nieaktywne łącze fizyczne.

- **Speed**: wynegocjowana szybkość transmisji portu Ethernet.

- **MAC**: adres MAC portu.

- **VLAN Mode**: tryb działania portów LAN można ustawić na Standard Mode lub Multiple VLANs Mode.

- **Native Network**: domyślna nieoznaczona podsieć przypisana do portu LAN.

- **Allowed VLANs**: określa oznaczone sieci VLAN, które mogą przechodzić przez port w trybie Multiple VLANs Mode.

- **Settings**: kliknij, aby otworzyć stronę konfiguracji danego portu.

## WAN {#wan}

W tej sekcji są wyświetlane: tryb portu (WAN lub LAN), adres MAC i wynegocjowana prędkość.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: bieżący tryb działania fizycznego portu WAN. W razie potrzeby można ustawić go jako LAN.

- **MAC Mode**: domyślnie ustawiony jest Factory Mode. Można przełączyć na Clone Mode lub Random Mode.

- **MAC Address**: adres MAC interfejsu WAN.

- **Negotiated Network Port Rate**: wynegocjowana prędkość łącza interfejsu WAN, wyświetlana wyłącznie po wykryciu prawidłowego połączenia.

## LAN {#lan}

W tej sekcji można sprawdzić wynegocjowaną prędkość łącza portu LAN oraz skonfigurować jego tryb VLAN i przypisania sieci.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: określa rolę fizycznego portu LAN. Domyślne ustawienie to **LAN**.

    W obsługiwanych modelach wyznaczony port LAN można skonfigurować jako dodatkowy port WAN. Szczegółowe informacje zawiera sekcja [Dual-Ethernet WAN](#dual-ethernet-wan).

- **Negotiated Network Port Rate**: wynegocjowana prędkość łącza interfejsu LAN, wyświetlana wyłącznie po wykryciu prawidłowego połączenia.

- **Mode**: w zależności od potrzeb można wybrać jeden z dwóch trybów VLAN (**Standard Mode** lub **Multiple VLANs Mode**). Szczegóły znajdują się poniżej.

    ??? "Standard Mode"

        Tryb Standard Mode umożliwia przesyłanie przez port nieoznaczonego ruchu dla jednej sieci VLAN i jest zwykle używany do podłączania urządzeń końcowych, takich jak komputery, drukarki i kamery IP.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: określa sieć, do której jest przypisywany nieoznaczony ruch odbierany na tym porcie. Ruch należący do wybranej sieci VLAN jest wysyłany przez ten port bez znaczników VLAN. Z listy rozwijanej można wybrać jedną z domyślnych sieci (`main (1)`, `guest (9)` lub `iot (10)`) albo utworzoną wcześniej podsieć.

            Na przykład po wybraniu `guest (9)` jako Native Network dla tego portu LAN i podłączeniu do niego komputera nieoznaczony ruch odbierany z komputera zostanie przypisany do `VLAN 9`. Komputer dołączy do sieci gościnnej i będzie podlegać jej regułom kontroli dostępu.

    ??? "Multiple VLANs Mode"

        Tryb Multiple VLANs Mode umożliwia przesyłanie przez port oznaczonego ruchu dla wielu sieci VLAN oraz opcjonalnie nieoznaczonego ruchu dla sieci natywnej. Jest zwykle używany do podłączania przełączników lub punktów dostępowych obsługujących VLAN.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: określa domyślną sieć dla nieoznaczonego ruchu na tym porcie. Można wybrać sieć z listy rozwijanej lub wybrać **Drop Untagged Packets**, aby odrzucać cały ruch przychodzący bez znaczników VLAN.

        - **Allowed Tagged Networks**: określa sieci VLAN, które mogą przechodzić przez port w trybie oznaczonym. Z listy można wybrać sieci VLAN; przekazywany będzie tylko pasujący ruch.

            Na przykład ustaw Native Network na `main (1)`, a w Allowed Tagged Networks wybierz `guest (9)` i `iot (10)`. Port będzie przesyłać jednym kablem Ethernet nieoznaczony ruch sieci głównej oraz oznaczony ruch sieci gościnnej i IoT.

## Dual-Ethernet WAN {#dual-ethernet-wan}

Funkcja Dual-Ethernet WAN umożliwia przełączenie domyślnego portu Ethernet LAN na dodatkowy port WAN i korzystanie z dwóch połączeń Ethernet z Internetem. Zapewnia niezawodne połączenie zapasowe i, w zgodnych konfiguracjach, agregację przepustowości na potrzeby zadań wymagających dużego pasma. Pozwala także jednocześnie łączyć się z dwiema niezależnymi sieciami, na przykład służbową i prywatną, zwiększając elastyczność bez dodatkowego sprzętu.

??? "Obsługiwane modele"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **Uwaga**: GL-E5800 (Mudi 7) jest wyposażony w jeden port Ethernet (domyślnie LAN, z możliwością przełączenia na WAN) oraz **port USB-C z obsługą OTG**. Aby dodać drugi port Ethernet dla funkcji Dual-Ethernet WAN, podłącz do portu USB‑C sprzedawany oddzielnie adapter USB‑C do Ethernet.

??? "Nieobsługiwane modele"
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

Poniżej opisano sposób przełączenia portu LAN na WAN na przykładzie Slate 7 (GL-BE3600).

1. Na stronie **Ethernet Port** kliknij **Settings** dla portu LAN, który chcesz skonfigurować.
   
    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    Następnie przełącz rolę portu na **WAN** i kliknij **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Wróć do strony Ethernet Port i sprawdź, czy rola portu została przełączona na WAN.
   
    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. Wybrany port będzie teraz działać jako port WAN. Następnie można skonfigurować Multi-WAN [tutaj](multi-wan.md).

## VLAN {#vlan}

### Czym jest VLAN? {#what-is-vlan}

VLAN (Virtual Local Area Network) to technologia dzieląca sieć fizyczną na wiele sieci logicznych. Pozwala oddzielić ruch różnych grup urządzeń i niezależnie zarządzać ich uprawnieniami dostępu do sieci.

Urządzenia podłączone do tego samego przełącznika można przypisać do różnych sieci VLAN. Urządzenia w tej samej sieci VLAN mogą zazwyczaj komunikować się bezpośrednio, natomiast różne sieci VLAN są odizolowane w warstwie 2. Komunikacja między sieciami VLAN wymaga routingu w warstwie 3 i musi być dozwolona przez odpowiednie reguły zapory lub kontroli dostępu.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### Zastosowania VLAN {#vlan-use-cases}

Korzystanie z sieci VLAN jest zalecane w następujących sytuacjach:

- **Oddzielenie sieci biurowej od gościnnej**: przypisz urządzenia biurowe i urządzenia gości do różnych sieci VLAN. Zezwól gościom na dostęp do Internetu, jednocześnie ograniczając regułami kontroli dostępu ich dostęp do zasobów wewnętrznych, takich jak komputery biurowe i urządzenia NAS.

- **Osobne zarządzanie urządzeniami IoT**: umieść kamery, urządzenia inteligentnego domu i inne urządzenia IoT w osobnej sieci z własnymi uprawnieniami dostępu.

- **Przesyłanie wielu sieci jednym kablem Ethernet**: podłącz przełącznik lub punkt dostępowy obsługujący VLAN, aby przesyłać sieć biurową, gościnną i inne sieci jednym kablem, ograniczając ilość okablowania.

### Identyfikator VLAN a znacznik VLAN {#vlan-id-vs-vlan-tag}

Urządzenia sieciowe używają **identyfikatorów VLAN** do rozróżniania sieci VLAN oraz **znaczników VLAN** do przenoszenia informacji o VLAN w ramkach Ethernet.

- **Identyfikator VLAN** to liczbowy identyfikator sieci VLAN z zakresu od **1** do **4094**, na przykład `VLAN 8` lub `VLAN 20`.

- **Znacznik VLAN** to pole dodawane do ramki Ethernet, które zawiera identyfikator VLAN. Dzięki niemu urządzenia sieciowe mogą ustalić, do której sieci VLAN należy ruch.

Ruch może być **nieoznaczony** lub **oznaczony**, w zależności od tego, czy zawiera znacznik VLAN:

- **Ruch nieoznaczony**: ruch bez znacznika VLAN. Urządzenia końcowe, takie jak komputery i drukarki, zwykle wysyłają nieoznaczony ruch. Port odbierający przypisuje go do sieci VLAN na podstawie swojej konfiguracji. Na przykład ustawienie Native Network portu na sieć o identyfikatorze VLAN 20 przypisuje przychodzący nieoznaczony ruch do `VLAN 20`.

- **Ruch oznaczony**: ruch zawierający znacznik VLAN. Jest powszechnie używany na połączeniach między routerami, przełącznikami lub punktami dostępowymi do przesyłania wielu sieci VLAN jednym kablem Ethernet. Identyfikator VLAN w każdym znaczniku pozwala rozróżnić ruch, a podłączone urządzenia muszą być skonfigurowane do obsługi odpowiednich sieci VLAN.

---

Masz dodatkowe pytania? Odwiedź nasze [forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
