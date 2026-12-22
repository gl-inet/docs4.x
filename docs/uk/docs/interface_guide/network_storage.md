# Мережеве сховище {#network-storage}

## Вступ {#introduction}

Мережеве сховище дає змогу ділитися файлами з USB-накопичувача або карти microSD, підключених до маршрутизатора. Пристрої в мережі можуть отримувати доступ до спільних папок за допомогою підтримуваного протоколу спільного доступу до файлів відповідно до налаштованих дозволів доступу.

Залежно від моделі маршрутизатори GL.iNet мають слот для карти microSD (TF), порт USB для флешнакопичувачів і портативних зовнішніх жорстких дисків або обидва роз’єми. Можна ділитися файлами через Samba, WebDAV або DLNA залежно від служб, які підтримує ваша модель. Підтримувані файлові системи включають NTFS, FAT32 та ext4.

!!! Note

    1. Жорстким дискам USB може знадобитися більше живлення, ніж здатен забезпечити порт USB маршрутизатора. Використовуйте зовнішнє джерело живлення, якщо воно потрібне накопичувачу.

    2. Деякі моделі мають порт USB, але не підтримують мережеве сховище через обмежений обсяг внутрішньої флешпам’яті.

    3. Вебпанель адміністрування дає змогу налаштовувати спільні папки, але не керувати файлами. Для керування файлами на накопичувачі використовуйте сумісний клієнт, як описано нижче, або [мобільний застосунок](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Підтримувані моделі {#supported-models}

У таблиці нижче наведено моделі, які підтримують мережеве сховище, та служби, доступні для кожної моделі.

Моделі з обсягом внутрішньої флешпам’яті 32 MB або менше не підтримують мережеве сховище.

| Модель маршрутизатора | Samba | WebDAV | DLNA | Порт USB | Карта MicroSD |
| :------------------------------------- | :---: | :---: | :---: | :------: | :----------: |
| GL-MT6000 (Fortify)                    | √     | √     | √     | √        | -            |
| GL-MG1300 (Mango 2)                    | √     | -     | -     | √        | -            |
| GL-BE14000 (Flint 4)                   | √     | √     | √     | √        | -            |
| GL-BE10000 (Slate 7 Pro)               | √     | √     | √     | √        | -            |
| GL-E5800 (Mudi 7)                      | √     | √     | √     | √        | -            |
| GL-MT3600BE (Beryl 7)                  | √     | √     | √     | √        | -            |
| GL-MT5000 (Brume 3)                    | √     | √     | √     | √        | -            |
| GL-BE9300 (Flint 3)                    | √     | √     | √     | √        | -            |
| GL-BE6500 (Flint 3e)                   | √     | √     | √     | √        | -            |
| GL-BE3600 (Slate 7)                    | √     | √     | √     | √        | -            |
| GL-X2000 (Spitz Plus)                  | √     | √     | √     | √        | -            |
| GL-MT6000 (Flint 2)                    | √     | √     | √     | √        | -            |
| GL-XE3000 (Puli AX)                    | √     | √     | √     | √        | √            |
| GL-X3000 (Spitz AX)                    | √     | √     | √     | √        | √            |
| GL-MT3000 (Beryl AX)                   | √     | √     | √     | √        | -            |
| GL-MT2500/GL-MT2500A (Brume 2)         | √     | √     | √     | √        | -            |
| GL-AXT1800 (Slate AX)                  | √     | √     | √     | √        | √            |
| GL-AX1800 (Flint)                      | √     | √     | √     | √        | -            |
| GL-A1300 (Slate Plus)                  | √     | √     | √     | √        | -            |
| GL-S1300 (Convexa-S)                   | √     | √     | √     | √        | -            |
| GL-SFT1200 (Opal)<br>**FW 4.8+**     | √     | -     | -     | √        | -            |
| GL-E750V2 (Mudi V2)<br>**FW 4.8+**   | √     | -     | -     | √        | √            |
| GL-AR750S-EXT (Slate)<br>**FW 4.7+** | √     | -     | -     | √        | √            |

## Підключення накопичувача {#connect-storage-device}

Щоб вставити карту microSD (TF), вимкніть маршрутизатор, вставте карту та знову ввімкніть маршрутизатор.

Підключіть USB-накопичувач до порту USB маршрутизатора. Якщо накопичувачу потрібне зовнішнє джерело живлення, підключіть і його.

Увійдіть у вебпанель адміністрування маршрутизатора та відкрийте **APPLICATIONS** -> **Network Storage**.

![Мережеве сховище](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Коли маршрутизатор виявить накопичувач, на сторінці з’являться відомості про нього, як показано нижче.

![Накопичувач виявлено](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Налаштування Samba {#set-up-samba}

1. Увімкніть **Enable Samba** та натисніть **Apply**.

    ![Увімкнення Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN**: увімкніть цю опцію, щоб дозволити пристроям у мережі з боку WAN маршрутизатора отримувати доступ до служби Samba.

2. Натисніть **Quick Setup Share**, щоб налаштувати спільну папку.

    ![Швидке налаштування спільного доступу Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Додайте користувача та натисніть **Next**. Цей крок пропускається, якщо обліковий запис користувача для спільного доступу до файлів уже існує.

    ![Додавання користувача Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Натисніть піктограму трикутника, щоб розгорнути список папок. Виберіть папку для спільного доступу та натисніть **Next**. Щоб надати доступ до всіх папок у певному записі сховища, виберіть його назву (наприклад, `disk1_part1`).

    ![Вибір спільної папки Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Налаштуйте спільну папку.

    Нового користувача за замовчуванням додано до **Read-Only User**. Щоб дозволити йому змінювати або видаляти файли, вилучіть його з **Read-Only User** і додайте до **Read-Write User**. Натисніть **Apply**, щоб зберегти налаштування.

    З міркувань безпеки залиште **Anonymous Access** вимкненим.

    ![Права доступу до спільної папки Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Скопіюйте посилання для доступу до папки.

    На сторінці відображаються посилання для доступу з Windows і Unix-подібних операційних систем, зокрема macOS, Linux, Android та iOS.

    Використовуйте відповідне посилання для доступу до спільної папки. Інструкції наведено в розділі [Клієнт Samba](#samba-client).

    ![Посилання для доступу до папки Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Примітка:** якщо увімкнено **Allow Access Samba from WAN** і ви отримуєте доступ до спільної папки з мережі з боку WAN маршрутизатора, замініть у посиланні IP-адресу LAN (за замовчуванням 192.168.8.1) на IP-адресу WAN маршрутизатора, наведену на сторінці **INTERNET** у вебпанелі адміністрування.

---

## Налаштування WebDAV {#set-up-webdav}

1. Увімкніть **Enable WebDAV** і натисніть **Apply**.

    ![Увімкнення WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: увімкніть цю опцію, щоб дозволити пристроям у мережі з боку WAN маршрутизатора отримувати доступ до служби WebDAV.

    * **WebDAV Protocol**: **HTTP** не шифрує трафік. **HTTPS** шифрує трафік і використовує самопідписаний сертифікат.

    * **WebDAV Port**: залиште порт за замовчуванням, якщо він не конфліктує з іншою службою. Якщо змінюєте його, використовуйте порт із рекомендованого діапазону 1024–65535.

2. Натисніть **Quick Setup Share**, щоб налаштувати спільну папку.

    ![Швидке налаштування спільного доступу через WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Додайте користувача та натисніть **Next**. Цей крок пропускається, якщо обліковий запис користувача для спільного доступу до файлів уже існує.

    ![Додавання користувача WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Натисніть піктограму трикутника, щоб розгорнути список папок. Виберіть папку для спільного доступу та натисніть **Next**. Щоб надати доступ до всіх папок у певному записі сховища, виберіть його назву (наприклад, `disk1_part1`).

    ![Вибір спільної папки WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Налаштуйте спільну папку.

    Нового користувача за замовчуванням додано до **Read-Only User**. Щоб дозволити йому змінювати або видаляти файли, вилучіть його з **Read-Only User** і додайте до **Read-Write User**. Натисніть **Apply**, щоб зберегти налаштування.

    З міркувань безпеки залиште **Anonymous Access** вимкненим.

    ![Права доступу до спільної папки WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Скопіюйте посилання для доступу до папки.

    На сторінці відображаються посилання для доступу з Windows і Unix-подібних операційних систем, зокрема macOS, Linux, Android та iOS.

    Використовуйте відповідне посилання для доступу до спільної папки. Інструкції наведено в розділі [Клієнт WebDAV](#webdav-client).

    ![Посилання для доступу до папки WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Примітка:** якщо увімкнено **Allow Access WebDAV from WAN** і ви отримуєте доступ до спільної папки з мережі з боку WAN маршрутизатора, замініть у посиланні IP-адресу LAN (за замовчуванням 192.168.8.1) на IP-адресу WAN маршрутизатора, наведену на сторінці **INTERNET** у вебпанелі адміністрування.

---

## Налаштування DLNA {#set-up-dlna}

1. Увімкніть **Enable DLNA** і натисніть **Apply**.

    ![Увімкнення DLNA](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. За потреби змініть **Share Path**.

    ![Шлях спільного ресурсу DLNA](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Підключіть телевізор Smart TV із підтримкою DLNA до мережі маршрутизатора, а потім знайдіть сервер DLNA за допомогою медіаплеєра телевізора.

---

## Клієнт Samba {#samba-client}

=== "Windows"

    У цьому прикладі використано Windows 11. У Windows 10 кроки подібні, хоча пункти меню можуть відрізнятися.

    Відкрийте Провідник і натисніть правою кнопкою миші **This PC** у лівій панелі. У контекстному меню виберіть **Show more options** -> **Add a network location**.

    ![Додавання мережевого розташування у Windows 11](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Виберіть **Choose a custom network location** і натисніть **Next**.

    ![Додавання мережевого розташування у Windows 11](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Введіть посилання для доступу з Windows, наведене в налаштуваннях Samba, і натисніть **Next**.

    ![Додавання мережевого розташування у Windows 11](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Введіть назву цього мережевого розташування та натисніть **Next**.

    ![Додавання мережевого розташування у Windows 11](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Натисніть **Finish**.

    ![Додавання мережевого розташування у Windows 11](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Якщо з’явиться запит, введіть ім’я користувача та пароль для спільного доступу до файлів і натисніть **OK**.

    ![Додавання мережевого розташування у Windows 11](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Використовуйте Finder, щоб отримати доступ до спільної папки через SMB.

    Відкрийте Finder і виберіть **Go** -> **Connect to Server** у рядку меню. Вставте посилання для доступу з Unix-подібних систем, наведене в налаштуваннях Samba.

    ![Підключення до сервера у Finder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Коли з’явиться запит, введіть ім’я користувача та пароль, створені під час налаштування спільної папки.

    Якщо **Anonymous Access** увімкнено, натомість виберіть **Guest**.

    ![Облікові дані Samba у Finder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Натисніть **Continue**. Підключений сервер з’явиться на бічній панелі Finder.

    ![Підключений ресурс Samba у Finder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Багато застосунків Android підтримують спільний доступ до файлів через SMB. У цьому прикладі використано [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    На головній сторінці натисніть **NETWORK**.

    ![Налаштування підключення у Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Натисніть **New Location**.

    ![Нове розташування в Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Натисніть **SMB**.

    ![Вибір служби SMB у Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Введіть **Host**, **Username** і **Password**. Якщо увімкнено **Anonymous Access**, установіть прапорець **Anonymous**.

    ![Параметри підключення через SMB у Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    Застосунок [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} для iOS підтримує спільний доступ до файлів через SMB. Також можна використовувати інші застосунки, наприклад [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Нижче наведено приклади доступу до спільної папки за допомогою кожного застосунку.

    - Підключення до сервера Samba за допомогою застосунку [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"}.

        Відкрийте застосунок **Files**. Якщо ви раніше видалили його, встановіть його повторно з App Store.

        ![Пошук застосунку Files на iPhone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Натисніть вкладку **Browse** внизу екрана, а потім кнопку **More** (три крапки) у верхньому правому куті.

        ![Налаштування SMB у застосунку Files для iOS](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Натисніть **Connect to Server**. Введіть посилання для доступу з Unix-подібних систем, отримане в розділі [Налаштування Samba](#set-up-samba), і натисніть **Connect**.

        ![Налаштування SMB у застосунку Files для iOS](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Виберіть **Registered User** і введіть ім’я користувача та пароль для спільного доступу до файлів у поля **Name** і **Password**. Якщо **Anonymous Access** увімкнено, натомість виберіть **Guest**.

        ![Налаштування SMB у застосунку Files для iOS](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Натисніть **Next**, щоб підключитися до сервера й переглянути доступні спільні папки.

        ![Налаштування SMB у застосунку Files для iOS](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        Підключений сервер з’явиться під заголовком **Shared** на вкладці **Browse**.

        ![Налаштування SMB у застосунку Files для iOS](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Підключення до сервера Samba за допомогою застосунку [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

        Натисніть кнопку з плюсом у нижньому правому куті.

        ![Налаштування Samba у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Натисніть **Add Connection**.

        ![Налаштування Samba у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Натисніть **Windows SMB**.

        ![Налаштування Samba у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Введіть назву з’єднання в **Title**, посилання для доступу в **URL**, а ім’я користувача та пароль для спільного доступу до файлів — у **Login** і **Password**. Якщо **Anonymous Access** увімкнено, залиште **Login** і **Password** порожніми.

        Натисніть **Done**, щоб зберегти з’єднання.

        ![Налаштування Samba у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## Клієнт WebDAV {#webdav-client}

=== "Windows"

    WebDAV підтримують різні програми, наприклад [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} і [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.

    У цьому прикладі використано RaiDrive.

    Натисніть кнопку **Add** угорі.

    ![Налаштування WebDAV у RaiDrive](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    У розділі **Storage** виберіть **NAS** -> **WebDAV**.

    У розділі **Address** установіть або зніміть прапорець біля **Address**, щоб вибрати HTTPS або HTTP, а потім введіть адресу. Використовуйте протокол, налаштований у параметрах WebDAV маршрутизатора.

    У розділі **Account** введіть ім’я користувача та пароль для спільного доступу до файлів. Якщо на маршрутизаторі увімкнено **Anonymous Access**, натомість виберіть **Anonymous**.

    Натисніть **Connect**. Спільна папка з’явиться у Провіднику під вибраною літерою диска.

    ![Налаштування WebDAV у RaiDrive](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    WebDAV підтримують різні застосунки, наприклад [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"} і [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    У цьому прикладі використано FE File Explorer.

    Натисніть кнопку **Add** угорі.

    ![Налаштування WebDAV у FE File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Виберіть **WebDAV**.

    ![Налаштування WebDAV у FE File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Введіть параметри з’єднання. Якщо на маршрутизаторі увімкнено **Anonymous Access**, залиште **User Name** і **Password** порожніми. Натисніть **Save & Connect**.

    ![Налаштування WebDAV у FE File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    Під час підключення через HTTPS може з’явитися попередження про сертифікат, оскільки маршрутизатор використовує самопідписаний сертифікат. Перш ніж прийняти сертифікат, переконайтеся, що адреса сервера відповідає адресі маршрутизатора.

=== "Android"

    Багато застосунків Android підтримують WebDAV. У цьому прикладі використано [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Примітка:** Cx File Explorer не підтримує анонімний доступ для з’єднань WebDAV.

    На головній сторінці натисніть **NETWORK**.

    ![Налаштування підключення у Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Натисніть **New Location**.

    ![Нове розташування в Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Натисніть **WebDAV**.

    ![Вибір служби WebDAV у Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Введіть **Host**, **Port**, **Username** і **Password**.

    ![Параметри підключення через WebDAV у Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Багато застосунків iOS підтримують WebDAV. У цьому прикладі використано [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Натисніть кнопку з плюсом у нижньому правому куті.

    ![Налаштування WebDAV у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Натисніть **Add Connection**.

    ![Налаштування WebDAV у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Натисніть **WebDAV Server**.

    ![Налаштування WebDAV у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Введіть назву з’єднання в **Title**, посилання для доступу в **URL**, а ім’я користувача та пароль для спільного доступу до файлів — у **Login** і **Password**.

    Натисніть **Done**, щоб зберегти з’єднання.

    ![Налаштування WebDAV у Documents](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Використання мобільного застосунку {#using-mobile-app}

Вебпанель адміністрування дає змогу налаштовувати спільні папки, але не керувати файлами. Для керування файлами можна використовувати [мобільний застосунок](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}, коли ви підключені до маршрутизатора через локальну мережу.

- Коли ви підключаєтеся до маршрутизатора через застосунок у **локальній мережі**, можна переглядати накопичувач і його місткість, а також читати й записувати файли.

- Коли ви підключаєтеся до маршрутизатора через застосунок за допомогою **хмари**, можна переглядати накопичувач і його місткість, але не читати й записувати файли.

---

Пов’язані статті:

- [macOS не може записувати файли в спільний ресурс Samba](../faq/macos_cannot_write_samba.md)
- [Як отримати доступ до спільних файлів через WinSCP](../tutorials/winscp_share_file.md)

Маєте запитання? Відвідайте наш [форум спільноти](https://forum.gl-inet.com){target="_blank"} або [зв’яжіться з нами](https://www.gl-inet.com/contacts/){target="_blank"}.
