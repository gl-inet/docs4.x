# Як налаштувати клієнт OpenVPN на маршрутизаторах GL.iNet? {#how-to-set-up-openvpn-client-on-glinet-routers}

У цьому посібнику описано налаштування клієнта OpenVPN на маршрутизаторах GL.iNet.

Перегляньте відео або виконайте наведені нижче дії.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="Відеопрогравач YouTube" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Перед початком переконайтеся, що маєте активну підписку провайдера VPN, який підтримує налаштування OpenVPN вручну. Якщо ви не знаєте, як отримати файл конфігурації, перегляньте [цю інструкцію](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) або зверніться до служби підтримки провайдера.

Нижче наведено налаштування клієнта OpenVPN через вебпанель адміністрування маршрутизатора.

1. Увійдіть у вебпанель маршрутизатора.

    Відкрийте вебпанель адміністрування маршрутизатора у веббраузері (IP-адреса за замовчуванням: 192.168.8.1). Увійдіть за допомогою пароля адміністратора.

    ![Вхід у маршрутизатор](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Перейдіть до **VPN** -> **VPN Client Profile** і виберіть вкладку **OpenVPN** у верхньому правому куті. У прошивці v4.8 і попередніх версіях перейдіть до **VPN** -> **OpenVPN Client**.

    Якщо ви маєте підписку NordVPN, натисніть **NordVPN**, щоб увійти. В іншому разі натисніть **Add Manually**, щоб завантажити файли конфігурації OpenVPN.

    ![Налаштування клієнта OpenVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Скористайтеся розділом для вашого провайдера VPN.

    ??? "NordVPN"

        1. Натисніть **NordVPN**.

            ![Вибір NordVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Уведіть облікові дані служби та натисніть **Save and Continue**.

            Примітка. Використовуйте облікові дані служби з розділу NordVPN Dashboard на сайті NordVPN. Не використовуйте адресу електронної пошти й пароль свого облікового запису.

            ![Облікові дані служби](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Виберіть розташування серверів VPN, до яких потрібно підключитися, і натисніть **Apply**. З’явиться список файлів конфігурації.

            ![Вибір розташування серверів](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Виберіть потрібний сервер VPN, натисніть значок із трьома крапками праворуч і виберіть **Start**.

            ![Запуск клієнта NordVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Інші провайдери OpenVPN"

        1. Натисніть **Add Manually**.

            ![Ручне додавання провайдера](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. На лівій бічній панелі автоматично з’явиться група. Дайте їй описову назву й натисніть значок галочки.

            ![Назва групи](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Переконайтеся, що завантажили файл конфігурації від провайдера VPN та облікові дані служби, якщо вони потрібні. Якщо ви не знаєте, як отримати файл конфігурації, перегляньте [цю інструкцію](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) або зверніться до служби підтримки провайдера.

        4. Завантажте отриманий файл конфігурації. За потреби введіть облікові дані служби та натисніть **Apply**.

            ![Завантаження конфігурації](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Щоб установити з’єднання, натисніть значок із трьома крапками праворуч, а потім **Start**.

            ![Запуск клієнта OpenVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Перевірте з’єднання VPN.

    Відкрийте веббраузер і перевірте свою IP-адресу та місце розташування. Якщо вони відповідають IP-адресі й розташуванню сервера VPN, а не вашого інтернет-провайдера, з’єднання VPN успішне.

---

Маєте запитання? Відвідайте наш [форум спільноти](https://forum.gl-inet.com){target="_blank"} або [зв’яжіться з нами](https://www.gl-inet.com/contacts/){target="_blank"}.
