# Як підключитися до NordVPN із виділеною IP-адресою на маршрутизаторах GL.iNet? {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

У цій статті описано налаштування з’єднання NordVPN із виділеною IP-адресою на маршрутизаторах GL.iNet.

У прикладі використано Slate AX (GL-AXT1800). Меню можуть дещо відрізнятися залежно від версії прошивки.

1. Увійдіть у Nord Account і перевірте відомості про виділену IP-адресу.

    У цьому прикладі призначена IP-адреса — **193.32.211.142**, а сервер — **United Kingdom 1625**.

    ![Відомості про виділену IP-адресу NordVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Перейдіть на [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} і знайдіть файл конфігурації для **United Kingdom 1625**. Завантажте конфігурацію UDP або TCP.

    ![Завантаження конфігурації виділеної IP-адреси NordVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Поверніться до Nord Account, перейдіть до **Manual Setup** і натисніть **Set up NordVPN Manually**, щоб отримати **облікові дані служби**.

    ![Ручне налаштування NordVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    Нижче показано облікові дані служби.

    ![Облікові дані служби NordVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Увійдіть у вебпанель адміністрування маршрутизатора. Перейдіть до **VPN** -> **VPN Client Profile** і виберіть вкладку **OpenVPN** у верхньому правому куті. У прошивці v4.8 і попередніх версіях перейдіть до **VPN** -> **OpenVPN Client**. Потім натисніть **Add Manually**.

    ![Додавання вручну](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. На лівій бічній панелі автоматично з’явиться група. Дайте їй описову назву й натисніть значок галочки.

    Завантажте на маршрутизатор файл конфігурації, отриманий на кроці 2, введіть облікові дані служби з кроку 3 й натисніть **Apply**.

    ![Завантаження конфігурації](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Щоб підключитися, натисніть значок із трьома крапками праворуч і виберіть **Start**.

    ![Початок підключення](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    Перед підключенням можна також перейти до **VPN Dashboard**, вибрати файл конфігурації та налаштувати політику VPN.

7. Коли маршрутизатор підключиться до NordVPN, відкрийте в браузері [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} або інший сайт для перевірки IP-адреси.

    Якщо показана IP-адреса збігається з виділеною IP-адресою від NordVPN, VPN-з’єднання встановлено успішно.

    ![Перевірка IP-адреси](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Маєте запитання? Відвідайте наш [форум спільноти](https://forum.gl-inet.com){target="_blank"} або [зв’яжіться з нами](https://www.gl-inet.com/contacts/){target="_blank"}.
