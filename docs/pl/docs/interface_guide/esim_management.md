# Zarzadzanie eSIM {#esim-management}

**Uwaga**:

1. Ten przewodnik dotyczy modeli obsługujących fizyczną kartę eSIM GL.iNet.

2. GL-E5800 (Mudi 7) ma wbudowaną kartę eSIM i nie obsługuje fizycznej karty eSIM GL.iNet. Na Mudi 7 fizyczna karta eSIM zostanie rozpoznana jako zwykła karta SIM bez funkcji eSIM.

## Obsługiwane modele {#supported-models}

!!! note "Obsługiwane modele"

    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-E750V2 (Mudi V2)
    - ※ GL-E750 (Mudi)
    - ※ GL-XE300 (Puli)
    - ※ GL-X750 (Spitz)
    - ※ GL-X300B (Collie)

    **Uwaga**:

    1. **W przypadku modeli oznaczonych symbolem ※** obsługa fizycznych kart eSIM zależy od używanego modułu.

        - Jeśli używasz modułu **EC25-AF**, **EC25-E** lub **EG25-G**, przed użyciem urządzenia z fizyczną kartą eSIM zainstaluj firmware obsługujący eSIM. [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}, aby uzyskać więcej informacji.

        - Jeśli używasz modułu **EP06-E**, zapoznaj się z [tym linkiem](https://forum.gl-inet.com/t/upgrade-ep06-e-firmware-to-support-esim/48907){target="_blank"}, aby najpierw zaktualizować firmware modułu, a następnie zainstalować firmware obsługujący eSIM.

        - Modele z modułem **EP06-A** nie obsługują fizycznych kart eSIM, ponieważ oprogramowanie Qualcomm nie udostępnia wymaganych poleceń AT.

    2. **GL-E750V2 <u>vSIM</u>** nie obsługuje fizycznych kart eSIM.

    3. **GL-E5800 (Mudi 7)** ma wbudowaną kartę eSIM. W związku z tym fizyczna karta eSIM zostanie rozpoznana na Mudi 7 jako zwykła karta SIM bez funkcji eSIM.

## Zarządzanie eSIM {#esim-management_1}

W Web Admin Panel po lewej stronie przejdź do **APPLICATIONS** -> **eSIM Management**.

Ta strona pozwala sprawdzić stan fizycznej karty eSIM i zarządzać profilami eSIM. Składa się z dwóch części: **Current eSIM Status** oraz **eSIM Profile List**.

![esim detected](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_detected.png){class="glboxshadow"}

## Current eSIM Status {#current-esim-status}

Ta sekcja wyswietla podstawowe informacje i szczegoly aktualnie aktywnego profilu eSIM.

![esim status](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_status.png){class="glboxshadow"}

- **EID:** Globalnie unikalny identyfikator eUICC (ukladu eSIM), uzywany do identyfikacji i zarzadzania profilami.
- **ICCID:** Integrated Circuit Card Identifier aktualnie aktywnego profilu eSIM.
- **IMSI:** International Mobile Subscriber Identity aktualnie aktywnego profilu eSIM.
- **eSIM OS Version:** Wersja systemu operacyjnego eUICC, ktora okresla jego zgodnosc i obslugiwane mozliwosci.
- **eSIM Storage (remain/total):** Dostepna i calkowita pojemnosc eUICC do przechowywania profili eSIM.
- **eSIM Profile Number:** Liczba profili eSIM aktualnie zapisanych na eUICC. Pamietaj, ze profile eSIM oferowane przez roznych operatorow moga miec rozne rozmiary, dlatego liczba profili, ktore mozna zapisac na eUICC, takze bedzie sie roznic.

## eSIM Profile List {#esim-profile-list}

Ta sekcja wyswietla informacje o profilu startowym i profilach standardowych.

![esim profile list](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_profile_list.png){class="glboxshadow"}

- **Seed Profile**: W tej sekcji możesz sprawdzić wykorzystanie profilu startowego, w tym pozostałą ilość danych, wielkość całego pakietu i datę jego wygaśnięcia.

    GL.iNet dostarcza wstępnie wgrany profil startowy do pierwszej konfiguracji i pobierania profili eSIM, gdy nie ma innego połączenia z Internetem. Dostępny pakiet danych zależy od produktu. Fizyczna karta eSIM GL.iNet obejmuje 100 MB danych na całym świecie i 1 GB danych w Europie i USA. Oba pakiety są ważne przez 1 rok od aktywacji. Wbudowana eSIM w Mudi 7 (GL-E5800) zawiera tylko pakiet testowy i nie obejmuje tych pakietów danych.

- **Normal Profile**: Jesli kupisz profil eSIM i wgrasz go za pomoca kodu QR lub kodu aktywacyjnego, profil zostanie wyswietlony tutaj.

### Doladowanie profilu startowego {#top-up-seed-profile}

Jesli wykorzystales juz wstepnie doladowane darmowe dane lub jesli wygasly i chcesz dalej korzystac z uslugi, mozesz doladowac profil startowy.

W sekcji **Seed Profile** kliknij **Top-up** po prawej stronie.

![top-up seed profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/top-up_seed1.png){class="glboxshadow"}

W wyskakujacym oknie zeskanuj kod QR i postepuj zgodnie z instrukcjami, aby zakonczyc doladowanie.

![top-up seed profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/top-up_seed2.png){class="glboxshadow" width="500"}

### Zakup profilu eSIM {#purchase-esim-profile}

Profile eSIM mozna kupic w naszych polecanych sklepach, sklepach przetestowanych lub u innych zewnetrznych dostawcow eSIM.

??? note "Opcja 1: zakup w naszych polecanych sklepach"

    Sa dwa polecane sklepy: [EIOTCLUB eSIM Store](https://www.eiotclub.com/pages/esim){target="_blank"} oraz [Tuge eSIM Store](https://esim_store.gl-inet.com){target="_blank"}.

    W sekcji **Normal Profile** kliknij **eSIM Profile Recommended Store** po prawej stronie.

    ![esim recommended store](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/recommended_store1.png){class="glboxshadow"}

    Zeskanuj kod QR lub kliknij linki, aby kupic profile eSIM.

    ![esim recommended store](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/recommended_store2.png){class="glboxshadow"}

    **Uwaga**: Wszystkie pakiety profili eSIM kupione w tych dwoch sklepach sa w pelni zgodne z routerami GL.iNet. W razie pytan skontaktuj sie z naszym zespolen wsparcia pod adresem [support@gl-inet.com](mailto:support@gl-inet.com).

??? note "Opcja 2: zakup w przetestowanych sklepach"

    Zapoznaj sie z [tym linkiem](https://forum.gl-inet.com/t/carriers-supported-by-gl-inet-physical-esim/54164){target="_blank"}, aby zobaczyc liste sklepow przetestowanych przez GL.iNet.

    **Uwaga**: Nie mozemy zagwarantowac pelnej zgodnosci z routerami GL.iNet dla wszystkich profili lub pakietow z tych sklepow. Poniewaz GL.iNet nie ma z nimi partnerstwa, nie mozemy zapewnic wsparcia posprzedazowego ani pomocy przy zwrotach.

??? note "Opcja 3: zakup u innych zewnetrznych dostawcow eSIM"

    Profile eSIM możesz kupić także od innych dostawców.

    Nie mozemy jednak zagwarantowac pelnej zgodnosci z routerami GL.iNet dla profili eSIM kupionych od innych zewnetrznych dostawcow. Kupuj wedlug wlasnego uznania. GL.iNet nie ponosi odpowiedzialnosci za problemy z niezgodnoscia.

    W sprawie wsparcia posprzedazowego lub zwrotu skontaktuj sie z odpowiednim dostawca eSIM.

### Wgrywanie profilu eSIM {#upload-esim-profile}

Po zakupie profilu eSIM zwykle otrzymasz kod QR lub kod aktywacyjny. Zapisz kod, a następnie wykonaj poniższe kroki, aby wgrać profil eSIM.

1. W sekcji **Normal Profile** kliknij **Add eSIM Profile** u dołu.

    ![add esim profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/add_esim_profile1.png){class="glboxshadow"}

2. Wgraj kod QR eSIM lub wpisz kod aktywacyjny, a nastepnie kliknij **Install**. Profil eSIM zostanie pobrany i zainstalowany na routerze.

    ![add esim profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/add_esim_profile2.png){class="glboxshadow"}

    **Uwaga:**

    1. Wiekszosc profili eSIM mozna pobrac i zainstalowac tylko raz.

    2. Poprawnie sformatowany kod QR wyswietli kod aktywacyjny rozpoczynajacy sie od **LPA:**. Jednak niektore niestandardowe kody QR moga zawierac jedynie surowy kod aktywacyjny bez prefiksu LPA. W takim przypadku przed kliknieciem **Install** recznie dodaj `LPA:` na poczatku kodu.

        ![esim activation code](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/activation_code.jpg){class="glboxshadow" width="550"}

    3. Jesli nie kupiles jeszcze zadnego profilu eSIM, mozesz kupic go w **eSIM Profile Recommended Store**. Kliknij [tutaj](#purchase-esim-profile), aby zobaczyc szczegoly.

3. Wlacz swoj profil eSIM.

    Po pomyslnym wgraniu nowy profil eSIM pojawi sie na liscie **Normal Profile**. Kliknij **Enable**, aby go aktywowac.

    ![enable profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/enable_profile.jpg){class="glboxshadow"}

4. Polacz sie z Internetem.

    Po włączeniu profilu eSIM przejdź do **INTERNET** -> **Cellular**. Kliknij **Connect**, aby nawiązać połączenie z Internetem.

    ![esim connect](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/esim_connect.png){class="glboxshadow"}

    **Uwaga**: Niektore profile eSIM moga wymagac dodatkowej konfiguracji, takiej jak ustawienia APN, PIN lub TTL. W razie potrzeby kliknij **Manual Setup** lub **SIM Card Settings**, aby dostosowac te parametry. W niektorych przypadkach moze byc konieczne ponowne uruchomienie urzadzenia w celu nawiazania polaczenia z Internetem.

### Eksport logu dla wsparcia {#export-log-for-support}

Kliknij **Export Log for Support**, aby wyświetlić wszystkie logi związane z eSIM. Jeśli potrzebujesz pomocy technicznej, wyeksportuj logi eSIM i przekaż je zespołowi wsparcia pod adresem [support@gl-inet.com](mailto:support@gl-inet.com).

![export log](https://static.gl-inet.com/docs/router/en/4/interface_guide/esim_management/export_log.png){class="glboxshadow"}

---

Powiazane artykuly:

- [Jak korzystac z fizycznej karty eSIM z routerami GL.iNet?](../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md)
- [Jak korzystac z fizycznej karty eSIM z urzadzeniami Android?](../tutorials/how_to_use_the_esim_physical_card_with_android_devices.md)

---

Masz jeszcze pytania? Odwiedz nasze [Community Forum](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj sie z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
