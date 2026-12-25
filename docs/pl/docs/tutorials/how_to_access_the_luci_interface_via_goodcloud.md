# Jak uzyskać dostęp do interfejsu LuCI przez GoodCloud {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} przełamuje ograniczenia geograficzne i zapewnia wygodny sposób zdalnego zarządzania routerem. Przez GoodCloud możesz uzyskać dostęp do interfejsu LuCI routera w dowolnym czasie i miejscu, wykonywać różne ustawienia na routerze i łatwo zarządzać siecią.

## Przygotowanie {#preparation}

- Sprzęt: Router GL.iNet skonfigurowany z dostępem do Internetu i działający normalnie.
- Środowisko sieciowe: Sieć, do której podłączony jest router, jest stabilna i może normalnie uzyskać dostęp do Internetu.
- Powiązanie urządzenia: Musisz [powiązać router GL.iNet z kontem GoodCloud](../interface_guide/cloud.md#bind-devices-to-cloud). Jeśli nie masz konta GoodCloud, [zarejestruj](https://www.goodcloud.xyz/){target="_blank"} je.

**Uwaga**: Przed kontynuowaniem upewnij się, że LuCI jest zainstalowane na routerze. Jeśli nie, przejdź do **SYSTEM** -> **Advanced Settings**, aby je zainstalować.

## Kroki dostępu {#access-steps}

### Dla firmware v4.7 i nowszych wersji {#for-firmware-v47-and-later}

Począwszy od v4.7, użytkownicy mogą bezpośrednio uzyskać dostęp do strony LuCI z platformy GoodCloud bez przechodzenia przez panel administratora routera.

1. Zaloguj się do swojego konta GoodCloud [tutaj](https://www.goodcloud.xyz/){target="_blank"}.

2. Na lewym pasku bocznym wybierz **Devices** -> **Bound Devices**. Kliknij nazwę urządzenia, do którego chcesz uzyskać dostęp. W prawym górnym rogu pojawi się przycisk **Remote GUI**.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    Kliknij **Remote GUI**, wybierz **HTTP** lub **HTTPS** i wprowadź odpowiedni port.

    - **HTTP**: Ustaw port na `8080`, a następnie kliknij **Apply**.

        ![Zmiana portu HTTP](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS** (firmware v4.8 i nowsze wersje): Ustaw port na `8443`, a następnie kliknij **Apply**.

        ![Zmiana portu HTTPS](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. Zostaniesz przekierowany do strony logowania LuCI. Wprowadź hasło administratora, aby się zalogować.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. Pomyślnie zalogowano do LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### Dla firmware v4.6 i starszych wersji {#for-firmware-v46-and-earlier}

1. Zaloguj się do swojego konta GoodCloud [tutaj](https://www.goodcloud.xyz/){target="_blank"}.

2. Na lewym pasku bocznym wybierz **Devices** -> **Bound Devices**. Kliknij nazwę urządzenia, do którego chcesz uzyskać dostęp. W prawym górnym rogu pojawi się przycisk **Remote Web Access**.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    Kliknij **Remote Web Access**. Wyskakujące okno wyświetla port `80`. Kliknij **Apply**.

    ![visit web apply](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. Zostaniesz wtedy przekierowany do strony logowania do panelu administratora GL.iNet. Wprowadź hasło administratora, aby się zalogować.

    ![admin panel login](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. Po zalogowaniu wybierz **SYSTEM** -> **Advanced Settings** na lewym pasku bocznym. Kliknij hiperłącze, aby przejść do interfejsu LuCI.

    ![advanced settings](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    Zostaniesz przekierowany do strony logowania LuCI. Wprowadź to samo hasło administratora, aby się zalogować.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. Pomyślnie zalogowano do LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

Masz jeszcze pytania? Odwiedź nasze [Forum społeczności](https://forum.gl-inet.com){target="_blank"} lub [Skontaktuj się z nami](https://www.gl-inet.com/contacts/){target="_blank"}.