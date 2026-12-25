# De LuCI-interface via GoodCloud openen {#how-to-access-the-luci-interface-via-goodcloud}

Met GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} kun je routers op afstand beheren. Via GoodCloud open je de LuCI-interface overal om instellingen te wijzigen en het netwerk te beheren.

## Preparation {#preparation}

- Hardware: een werkende GL.iNet-router met internetverbinding.
- Netwerkomgeving: een stabiel netwerk met normale internettoegang.
- Apparaatkoppeling: [koppel je GL.iNet-router aan GoodCloud](../interface_guide/cloud.md#bind-devices-to-cloud). [Registreer](https://www.goodcloud.xyz/){target="_blank"} zo nodig eerst een account.

**Opmerking**: Zorg dat LuCI op je router is geïnstalleerd voordat je doorgaat. Als LuCI niet is geïnstalleerd, ga je naar **SYSTEM** -> **Advanced Settings** om het te installeren.

## Toegangsstappen {#access-steps}

### Voor firmware v4.7 en nieuwer {#for-firmware-v47-and-later}

Vanaf v4.7 kun je de LuCI-pagina rechtstreeks via GoodCloud openen zonder het webbeheerpaneel van de router te gebruiken.

1. Meld je [hier](https://www.goodcloud.xyz/){target="_blank"} aan bij je GoodCloud-account.

2. Selecteer in de linkerbalk **Devices** -> **Bound Devices**. Klik op de naam van het apparaat dat je wilt openen. Rechtsboven verschijnt de knop **Remote GUI**.

    ![Externe gebruikersinterface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    Klik op **Remote GUI**, selecteer **HTTP** of **HTTPS** en voer de bijbehorende poort in.

    - **HTTP**: Stel de poort in op `8080` en klik op **Apply**.

        ![HTTP-poort wijzigen](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS** (firmware v4.8 en nieuwer): Stel de poort in op `8443` en klik op **Apply**.

        ![HTTPS-poort wijzigen](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. Je wordt naar de LuCI-aanmeldpagina geleid. Voer je beheerderswachtwoord in om je aan te melden.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. Je bent nu aangemeld bij LuCI.

    ![LuCI-interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### Voor firmware v4.6 en ouder {#for-firmware-v46-and-earlier}

1. Meld je [hier](https://www.goodcloud.xyz/){target="_blank"} aan bij je GoodCloud-account.

2. Selecteer in de linkerbalk **Devices** -> **Bound Devices**. Klik op de naam van het apparaat dat je wilt openen. Rechtsboven verschijnt de knop **Remote Web Access**.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    Klik op **Remote Web Access**. Het pop-upvenster toont poort `80`. Klik op **Apply**.

    ![visit web apply](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. Je wordt naar de aanmeldpagina van het GL.iNet-beheerpaneel geleid. Voer je beheerderswachtwoord in om je aan te melden.

    ![admin panel login](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. Selecteer na aanmelding in de linkerbalk **SYSTEM** -> **Advanced Settings**. Klik op de link om de LuCI-interface te openen.

    ![advanced settings](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    Je wordt naar de LuCI-aanmeldpagina geleid. Meld je aan met hetzelfde beheerderswachtwoord.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. Je bent nu aangemeld bij LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
