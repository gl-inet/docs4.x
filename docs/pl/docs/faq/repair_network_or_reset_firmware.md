# Jak naprawić sieć lub przywrócić ustawienia fabryczne? {#how-to-repair-network-or-factory-reset}

Wszystkie routery GL.iNet są wyposażone w fizyczny mechanizm resetowania (przycisk resetowania lub otwór na szpilkę). Naciśnięcie przycisku lub użycie otworu na szpilkę daje ten sam efekt: przywrócenie łączności sieciowej albo zresetowanie routera do ustawień fabrycznych.

W modelach z otworem na szpilkę użyj szpilki, wyprostowanego spinacza lub podobnego narzędzia.  

Przed wykonaniem resetu upewnij się, że router całkowicie się uruchomił. **NIE** naciskaj przycisku resetowania bezpośrednio po włączeniu zasilania, ponieważ może to uruchomić tryb U-Boot failsafe.

## Naprawa sieci {#network-repair}

Ta operacja uruchamia ponownie interfejs internetowy (WAN) i przywraca jego ustawienia domyślne. Jeśli na przykład połączenie WAN korzysta z Ethernetu, protokół połączenia zostanie zmieniony z powrotem na DHCP. Skonfigurowany statyczny adres IP, dane logowania PPPoE, niestandardowe ustawienia DNS i wartości MTU zostaną usunięte. Ustawienia Wi-Fi, adres IP sieci LAN i ustawienia VPN zostaną zachowane.

Naciśnij i przytrzymaj przycisk Reset przez **4 sekundy**, a następnie go zwolnij.

**Uwaga**:

1. **Informacje o WAN**: Bieżące połączenie z Internetem zostanie przerwane. Wszystkie tunele VPN korzystające z połączenia WAN zostaną rozłączone bez względu na to, czy router działa jako klient, czy jako serwer VPN. Po przywróceniu połączenia WAN klienci zdalni mogą potrzebować ponownego połączenia. Jeśli interfejs WAN otrzyma nowy adres IP, zaktualizuj konfigurację klientów zdalnych VPN korzystających ze stałego adresu IP. Klienci korzystający z DDNS mogą potrzebować kilku minut na ponowne połączenie.

2. **Informacje o LAN i VLAN**: Niestandardowe podsieci VLAN utworzone w webowym panelu administracyjnym zostaną usunięte wraz z ich mostami, ustawieniami DHCP, statycznymi przypisaniami DHCP i powiązanymi regułami zapory. Wszystkie fizyczne porty LAN powrócą do Main LAN (VLAN 1, bez tagowania), a ich niestandardowe przypisania VLAN zostaną wyczyszczone. Adres IP sieci Main LAN zostanie zachowany, ale DHCP zostanie ponownie włączone z domyślnymi ustawieniami puli adresów i czasu dzierżawy.

3. Ustawienia Wi-Fi zostaną zachowane. Jeśli Wi-Fi było wyłączone, zostanie ponownie włączone.

4. Tej operacji można też użyć, aby szybko wrócić do trybu routera z trybu AP, Extender, WDS lub Bridge.

## Przywracanie ustawień fabrycznych {#factory-reset}

Przywrócenie ustawień fabrycznych usuwa wszystkie ustawienia użytkownika, dane logowania (w tym hasło administratora) i logi. Urządzenie wraca do stanu fabrycznego.

**W modelach bez ekranu dotykowego** można zresetować oprogramowanie sprzętowe przyciskiem Reset lub z poziomu panelu administracyjnego WWW.

Obejrzyj film lub wykonaj poniższe kroki.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Metoda 1: użycie przycisku lub otworu resetowania**

    Naciśnij i przytrzymaj przycisk resetowania (lub włóż szpilkę do otworu) przez **10 sekund**, a następnie puść go, aby przywrócić router do ustawień fabrycznych. Wszystkie dane użytkownika zostaną usunięte.

    **Uwaga:** Jeśli przywracanie ustawień fabrycznych nie działa, może być konieczne skorzystanie z [samouczka U-Boot](debrick.md), aby odratować router.

- **Metoda 2: reset oprogramowania sprzętowego w panelu administracyjnym WWW**

    Zaloguj się do panelu administracyjnego WWW routera i przejdź do **SYSTEM -> Reset Firmware**. Kliknij przycisk, aby zresetować firmware.

    **Uwaga:** Wszystkie bieżące ustawienia i dane zostaną utracone. Proces potrwa około 2 minut. NIE wyłączaj routera w trakcie tego procesu.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**W modelach z ekranem dotykowym** reset firmware można wykonać na trzy sposoby: za pomocą ekranu dotykowego, przycisku resetowania lub panelu administracyjnego WWW.

Poniższy film pokazuje te metody na przykładzie Mudi 7 (GL-E5800). Te same kroki dotyczą wszystkich modeli z ekranem dotykowym.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen>
</iframe>
<small></small>

---

Masz więcej pytań? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.
