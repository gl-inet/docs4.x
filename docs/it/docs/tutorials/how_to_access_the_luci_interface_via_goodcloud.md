# Come accedere all'interfaccia LuCI tramite GoodCloud {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} supera i limiti geografici e offre un modo pratico per la gestione remota del router. Tramite GoodCloud puoi accedere all'interfaccia LuCI del router in qualsiasi momento e ovunque, eseguire varie impostazioni sul router e gestire facilmente la rete.

## Preparazione {#preparation}

- Hardware: un router GL.iNet già configurato per l'accesso a Internet e funzionante correttamente.
- Ambiente di rete: la rete a cui il router è connesso deve essere stabile e avere normale accesso a Internet.
- Associazione del dispositivo: devi [associare il router GL.iNet al tuo account GoodCloud](../interface_guide/cloud.md#bind-devices-to-cloud). Se non hai un account GoodCloud, [registrane](https://www.goodcloud.xyz/){target="_blank"} uno.

**Nota**: Assicurati che LuCI sia installato sul router prima di procedere. Se non è installato, vai su **SYSTEM** -> **Advanced Settings** per installarlo.

## Passaggi di accesso {#access-steps}

### Per firmware v4.7 e successivi {#for-firmware-v47-and-later}

Dalla versione v4.7, gli utenti possono accedere direttamente alla pagina LuCI dalla piattaforma GoodCloud senza passare dal pannello di amministrazione web del router.

1. Accedi al tuo account GoodCloud [qui](https://www.goodcloud.xyz/){target="_blank"}.

2. Nella barra laterale sinistra, seleziona **Devices** -> **Bound Devices**. Fai clic sul nome del dispositivo a cui vuoi accedere; vedrai il pulsante **Remote GUI** nell’angolo in alto a destra.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    Fai clic su **Remote GUI**, seleziona **HTTP** o **HTTPS** e inserisci la porta corrispondente.

    - **HTTP**: Imposta la porta su `8080`, quindi fai clic su **Apply**.

        ![change port 1](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS** (firmware v4.8 e successivi): Imposta la porta su `8443`, quindi fai clic su **Apply**.

        ![change port 2](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. Verrai reindirizzato alla pagina di accesso di LuCI. Inserisci la password di amministratore per accedere.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. Avrai così effettuato correttamente l’accesso a LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### Per firmware v4.6 e precedenti {#for-firmware-v46-and-earlier}

1. Accedi al tuo account GoodCloud [qui](https://www.goodcloud.xyz/){target="_blank"}.

2. Nella barra laterale sinistra, seleziona **Devices** -> **Bound Devices**. Fai clic sul nome del dispositivo a cui vuoi accedere; vedrai il pulsante **Remote Web Access** nell’angolo in alto a destra.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    Fai clic su **Remote Web Access**. La finestra pop-up mostra la porta `80`. Fai clic su **Apply**.

    ![visit web apply](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. Verrai quindi reindirizzato alla pagina di accesso del pannello di amministrazione GL.iNet. Inserisci la password di amministratore per accedere.

    ![admin panel login](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. Dopo l’accesso, nella barra laterale sinistra seleziona **SYSTEM** -> **Advanced Settings**. Fai clic sul collegamento per aprire l’interfaccia LuCI.

    ![advanced settings](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    Verrai reindirizzato alla pagina di accesso di LuCI. Inserisci la stessa password di amministratore per accedere.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. Avrai così effettuato correttamente l’accesso a LuCI.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
