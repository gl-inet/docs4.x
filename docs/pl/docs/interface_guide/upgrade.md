# Aktualizacja oprogramowania {#upgrade}

W lewym panelu bocznym panelu administracyjnego przejdź do **SYSTEM** -> **Upgrade**, aby zaktualizować firmware routera.

W przypadku niektórych modeli komórkowych możesz również w razie potrzeby zaktualizować wersję modułu. Zobacz [Aktualizacja modemu](#modem-upgrade).

!!! Warning

    Podczas aktualizacji nie odłączaj zasilania. **NIE** wyłączaj routera. Po zakończeniu aktualizacji urządzenie automatycznie uruchomi się ponownie, co może potrwać kilka minut.

## Aktualizacja firmware {#firmware-upgrade}

### Aktualizacja online {#online-upgrade}

Aktualizacja online automatycznie sprawdza przez Internet dostępność najnowszego oficjalnego firmware, a następnie pobiera je i instaluje bezpośrednio na routerze. Jest to wygodny sposób aktualizacji oficjalnego firmware jednym kliknięciem, o ile router jest połączony z Internetem.

Aktualną wersję firmware znajdziesz w sekcji **Firmware Online Upgrade**.

![upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_upgrade.png){class="glboxshadow"}

- **Accept Preview Plan**

    Po włączeniu tej opcji można wypróbować nowe funkcje przed wydaniem wersji finalnej i przekazać opinię. Te aktualizacje mogą być niestabilne.


**Uwaga**: Jeśli podczas próby aktualizacji online pojawi się komunikat **Download Failed**, przejdź do **SYSTEM** -> **Time Zone** i popraw ustawienia strefy czasowej (synchronizacja z przeglądarką).

![online download failed](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_download_failed.jpg){class="glboxshadow" width="360"}

![time zone](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/time_zone.png){class="glboxshadow"}

### Aktualizacja lokalna {#local-upgrade}

Najpierw pobierz plik firmware z naszego [centrum pobierania](https://dl.gl-inet.com){target="_blank"}, a następnie przejdź do **Firmware Local Upgrade**.

![local upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade.png){class="glboxshadow"}

Wybierz plik lub przeciągnij go i upuść w obszarze przesyłania. System zweryfikuje firmware.

![local upgrade uploaded](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade_uploaded.png){class="glboxshadow"}

- **Keep Settings:** Po włączeniu tej opcji bieżące ustawienia zostaną zachowane. **NIE** zaznaczaj tej opcji podczas obniżania wersji firmware.

    **Uwaga**: Jeśli przed aktualizacją zainstalowano dodatkowe pakiety, upewnij się, że po aktualizacji router jest połączony z Internetem. Następnie otwórz **APPLICATIONS** -> **Plug-ins**, aby rozpocząć ich automatyczne pobieranie i ponowną instalację.

Kliknij **Install**, aby przeprowadzić aktualizację.

## Aktualizacja modemu {#modem-upgrade}

Routery komórkowe GL.iNet umożliwiają aktualizację firmware modemu komórkowego z poziomu panelu administracyjnego.

Aktualizację modułu komórkowego warto rozważyć, gdy połączenie komórkowe nie działa lub jest niestabilne. Przed rozpoczęciem aktualizacji modemu zalecamy kontakt z pomocą techniczną w celu diagnozy problemu.

### Aktualizacja online {#online-upgrade_1}

Tutaj możesz sprawdzić aktualną wersję modemu komórkowego. Jeśli router jest podłączony do Internetu, automatycznie sprawdzi na serwerze producenta dostępność najnowszej wersji modemu, co upraszcza cały proces aktualizacji.

![modem online upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_online_upgrade.png){class="glboxshadow"}

### Aktualizacja lokalna {#local-upgrade_1}

W razie potrzeby ręcznie prześlij z komputera plik firmware modemu, aby zaktualizować modem komórkowy.

![modem local upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_local_upgrade.png){class="glboxshadow"}

## Aktualizacja DPI online {#dpi-online-upgrade}

**Uwaga**: Ta funkcja została wprowadzona w firmware v4.11.

Aktualizacja DPI online sprawdza i aktualizuje silnik DPI oraz jego bazę sygnatur, zapewniając dokładne rozpoznawanie ruchu dla statystyk danych, filtra treści i innych funkcji korzystających z DPI.

Gdy dostępna jest nowa wersja bazy danych DPI, zostanie wyświetlona na tej stronie. Kliknij **Upgrade**, aby zaktualizować ją do najnowszej wersji.

![dostępna aktualizacja DPI](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/dpi_upgrade111.png){class="glboxshadow"}

---

Masz pytania? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
