# Öppna LuCI-gränssnittet via GoodCloud {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} överbryggar geografiska begränsningar och gör det enkelt att fjärrhantera routern. Via GoodCloud kan du öppna routerns LuCI-gränssnitt när och var som helst, göra olika inställningar på routern och enkelt hantera nätverket.

## Förberedelser {#preparation}

- Maskinvara: En GL.iNet-router som har konfigurerats med internetåtkomst och fungerar normalt.
- Nätverksmiljö: Nätverket som routern är ansluten till är stabilt och har normal internetåtkomst.
- Enhetskoppling: [Koppla GL.iNet-routern till ditt GoodCloud-konto](../interface_guide/cloud.md#bind-devices-to-cloud). Om du inte har ett GoodCloud-konto kan du [registrera](https://www.goodcloud.xyz/){target="_blank"} ett.

**Obs**: Kontrollera att LuCI är installerat på routern innan du fortsätter. Om det inte är installerat går du till **SYSTEM** -> **Advanced Settings** för att installera det.

## Steg för åtkomst {#access-steps}

### För firmware v4.7 och senare {#for-firmware-v47-and-later}

Från och med v4.7 kan användare öppna LuCI-sidan direkt från GoodCloud-plattformen utan att gå via routerns webbadministrationspanel.

1. Logga in på ditt GoodCloud-konto [här](https://www.goodcloud.xyz/){target="_blank"}.

2. Välj **Devices** -> **Bound Devices** i sidofältet till vänster. Klicka på namnet på enheten som du vill öppna. Knappen **Remote GUI** visas i det övre högra hörnet.

    ![Fjärrgränssnitt](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    Klicka på **Remote GUI**, välj **HTTP** eller **HTTPS** och ange motsvarande port.

    - **HTTP**: Ange port `8080` och klicka på **Apply**.

        ![Ändra HTTP-port](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS** (firmware v4.8 och senare): Ange port `8443` och klicka på **Apply**.

        ![Ändra HTTPS-port](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. Du omdirigeras till LuCI:s inloggningssida. Ange administratörslösenordet och logga in.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. Du har nu loggat in på LuCI.

    ![LuCI-gränssnitt](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### För firmware v4.6 och tidigare {#for-firmware-v46-and-earlier}

1. Logga in på ditt GoodCloud-konto [här](https://www.goodcloud.xyz/){target="_blank"}.

2. Välj **Devices** -> **Bound Devices** i sidofältet till vänster. Klicka på namnet på enheten som du vill öppna. Knappen **Remote Web Access** visas i det övre högra hörnet.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    Klicka på **Remote Web Access**. Dialogrutan visar port `80`. Klicka på **Apply**.

    ![visit web apply](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. Du omdirigeras till inloggningssidan för GL.iNet-administrationspanelen. Ange administratörslösenordet och logga in.

    ![admin panel login](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. Efter inloggningen väljer du **SYSTEM** -> **Advanced Settings** i sidofältet till vänster. Klicka på länken för att öppna LuCI-gränssnittet.

    ![advanced settings](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    Du omdirigeras till LuCI:s inloggningssida. Ange samma administratörslösenord och logga in.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. Du har nu loggat in på LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
