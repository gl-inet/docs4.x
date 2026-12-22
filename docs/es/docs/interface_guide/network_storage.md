# Almacenamiento en red {#network-storage}

## Introducción {#introduction}

El almacenamiento en red permite compartir archivos de una unidad USB o una tarjeta microSD conectada al router. Los dispositivos de la red pueden acceder a las carpetas compartidas mediante un protocolo de uso compartido de archivos compatible y según los permisos de acceso configurados.

Según el modelo, los routers GL.iNet disponen de una ranura para tarjetas microSD (TF), un puerto USB para memorias USB y discos duros externos portátiles, o ambos. Puede compartir archivos mediante Samba, WebDAV o DLNA, según los servicios que admita su modelo. Los sistemas de archivos compatibles incluyen NTFS, FAT32 y ext4.

!!! note

    1. Los discos duros USB pueden requerir más energía de la que proporciona el puerto USB del router. Utilice una fuente de alimentación externa si la unidad lo requiere.

    2. Algunos modelos tienen un puerto USB, pero no admiten almacenamiento en red debido a su limitada capacidad de almacenamiento flash interno.

    3. El panel de administración web permite configurar carpetas compartidas, pero no administrar archivos. Para administrar archivos en el dispositivo de almacenamiento, utilice un cliente compatible como se describe a continuación o la [aplicación móvil](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Modelos compatibles {#supported-models}

La siguiente tabla muestra los modelos que admiten almacenamiento en red y los servicios disponibles en cada modelo.

Los modelos con 32 MB o menos de almacenamiento flash interno no admiten almacenamiento en red.

| Modelo de router                         | Samba | WebDAV | DLNA | Puerto USB | Tarjeta MicroSD |
| :--------------------------------------- | :---: | :----: | :---: | :--------: | :-------------: |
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

## Conectar dispositivo de almacenamiento {#connect-storage-device}

Para insertar una tarjeta microSD (TF), apague el router, inserte la tarjeta y vuelva a encender el router.

Conecte una unidad USB al puerto USB del router. Si la unidad requiere una fuente de alimentación externa, conéctela también.

Inicie sesión en el panel de administración web del router y vaya a **APPLICATIONS** -> **Network Storage**.

![almacenamiento en red](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Cuando el router detecte el dispositivo de almacenamiento, la página mostrará sus detalles, como se indica a continuación.

![almacenamiento en red, disco detectado](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Configurar Samba {#set-up-samba}

1. Active **Enable Samba** y haga clic en **Apply**.
    * **Allow Access Samba from WAN**: Active esta opción para permitir que los dispositivos de la red del lado WAN del router accedan al servicio Samba.

    ![samba 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}


2. Haga clic en **Quick Setup Share** para configurar una carpeta compartida.

    ![samba 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Añada un usuario y haga clic en **Next**. Este paso se omite si ya existe una cuenta de usuario para compartir archivos.

    ![samba 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Haga clic en el icono del triángulo para desplegar la lista de carpetas. Seleccione una carpeta para compartir y haga clic en **Next**. Para compartir todas las carpetas de una entrada de almacenamiento, seleccione su nombre (por ejemplo, `disk1_part1`).

    ![samba 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Configure la carpeta compartida.

    El nuevo usuario se añade a **Read-Only User** de forma predeterminada. Para permitirle modificar o eliminar archivos, quítelo de **Read-Only User** y añádalo a **Read-Write User**. Haga clic en **Apply** para guardar los ajustes.

    Por seguridad, deje **Anonymous Access** deshabilitado.

    ![samba 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Copie el enlace de acceso a la carpeta.

    La página muestra enlaces de acceso para Windows y sistemas operativos tipo Unix, incluidos macOS, Linux, Android e iOS.

    Utilice el enlace correspondiente para acceder a la carpeta compartida. Para obtener instrucciones, consulte [Cliente Samba](#samba-client).

    ![samba 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Nota:** Si **Allow Access Samba from WAN** está habilitado y accede a la carpeta compartida desde la red del lado WAN del router, sustituya la dirección IP LAN del enlace de acceso (192.168.8.1 de forma predeterminada) por la dirección IP WAN del router, que aparece en la página **INTERNET** del panel de administración web.

---

## Configurar WebDAV {#set-up-webdav}

1. Active **Enable WebDAV** y haga clic en **Apply**.
    * **Allow Access WebDAV from WAN**: Active esta opción para permitir que los dispositivos de la red del lado WAN del router accedan al servicio WebDAV.

    ![webdav 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    - **WebDAV Protocol**: **HTTP** no cifra el tráfico. **HTTPS** cifra el tráfico y utiliza un certificado autofirmado.

    - **WebDAV Port**: Mantenga el puerto predeterminado salvo que entre en conflicto con otro servicio. Si lo cambia, utilice un puerto del rango recomendado de 1024–65535.


2. Haga clic en **Quick Setup Share** para configurar una carpeta compartida.

    ![Configuración rápida del uso compartido mediante WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Añada un usuario y haga clic en **Next**. Este paso se omite si ya existe una cuenta de usuario para compartir archivos.

    ![webdav 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Haga clic en el icono del triángulo para desplegar la lista de carpetas. Seleccione una carpeta para compartir y haga clic en **Next**. Para compartir todas las carpetas de una entrada de almacenamiento, seleccione su nombre (por ejemplo, `disk1_part1`).

    ![webdav 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Configure la carpeta compartida.

    El nuevo usuario se añade a **Read-Only User** de forma predeterminada. Para permitirle modificar o eliminar archivos, quítelo de **Read-Only User** y añádalo a **Read-Write User**. Haga clic en **Apply** para guardar los ajustes.

    Por seguridad, deje **Anonymous Access** deshabilitado.

    ![webdav 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Copie el enlace de acceso a la carpeta.

    La página muestra enlaces de acceso para Windows y sistemas operativos tipo Unix, incluidos macOS, Linux, Android e iOS.

    Utilice el enlace correspondiente para acceder a la carpeta compartida. Para obtener instrucciones, consulte [Cliente WebDAV](#webdav-client).

    ![webdav 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Nota:** Si **Allow Access WebDAV from WAN** está habilitado y accede a la carpeta compartida desde la red del lado WAN del router, sustituya la dirección IP LAN del enlace de acceso (192.168.8.1 de forma predeterminada) por la dirección IP WAN del router, que aparece en la página **INTERNET** del panel de administración web.

---

## Configurar DLNA {#set-up-dlna}

1. Active **Enable DLNA** y haga clic en **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. Cambie **Share Path** si es necesario.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Conecte un televisor inteligente compatible con DLNA a la red del router y utilice el reproductor multimedia del televisor para buscar el servidor DLNA.

---

## Cliente Samba {#samba-client}

=== "Windows"

    El siguiente ejemplo utiliza Windows 11. Los pasos son similares en Windows 10, aunque las opciones de los menús pueden variar.

    Abra el Explorador de archivos y haga clic con el botón derecho en **This PC** (en el panel izquierdo). En el menú contextual que aparece, seleccione **Show more options** -> **Add a network location**.

    ![windows 11 agregar ubicación de red](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Haga clic en **Choose a custom network location** y después en **Next**.

    ![windows 11 agregar ubicación de red](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Introduzca el enlace de acceso para Windows que aparece en los ajustes de Samba y haga clic en **Next**.

    ![windows 11 agregar ubicación de red](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Introduzca un nombre para esta ubicación de red y haga clic en **Next**.

    ![windows 11 agregar ubicación de red](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Haga clic en **Finish**.

    ![windows 11 agregar ubicación de red](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Si se le solicita, introduzca su nombre de usuario y contraseña para compartir archivos y haga clic en **OK**.

    ![windows 11 agregar ubicación de red](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Utilice Finder para acceder a la carpeta compartida mediante SMB.

    Abra Finder y seleccione **Go** -> **Connect to Server** en la barra de menús. Pegue el enlace de acceso para sistemas tipo Unix que aparece en los ajustes de Samba.

    ![almacenamiento en red, finder de macOS conectar al servidor](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Cuando se le solicite, introduzca el nombre de usuario y la contraseña que creó al configurar la carpeta compartida.

    Si **Anonymous Access** está habilitado, seleccione **Guest** en su lugar.

    ![almacenamiento en red, finder de macOS conectar al servidor usuario contraseña](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Haga clic en **Continue**. El servidor conectado aparece en la barra lateral de Finder.

    ![almacenamiento en red, finder de macOS samba conectado](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Muchas aplicaciones de Android permiten compartir archivos mediante SMB. El siguiente ejemplo utiliza [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    En la pantalla de inicio, toque **NETWORK**.

    ![página principal de cx file explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Toque **New Location**.

    ![Nueva ubicación en Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Toque **SMB**.

    ![Selección del servicio SMB en Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Introduzca **Host**, **Username** y **Password**. Si utiliza acceso anónimo, marque la casilla **Anonymous**.

    ![Configuración de la conexión SMB en Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    La app [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} de iOS permite compartir archivos mediante SMB. También puede utilizar otras aplicaciones, como [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Los siguientes ejemplos muestran cómo acceder a la carpeta compartida con cada aplicación.

    - Conexión a un servidor Samba con la app [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"}.

        Abra la app **Files**. Si la eliminó anteriormente, vuelva a instalarla desde la App Store.

        ![buscar files en iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Toque la pestaña **Browse** en la parte inferior de la pantalla y, a continuación, el botón **More** (tres puntos) de la esquina superior derecha.

        ![ios files configurar SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Toque **Connect to Server**. Introduzca el enlace de acceso para sistemas tipo Unix obtenido en [Configurar Samba](#set-up-samba) y toque **Connect**.

        ![ios files configurar SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Seleccione **Registered User** e introduzca su nombre de usuario y contraseña para compartir archivos en los campos **Name** y **Password**. Si **Anonymous Access** está habilitado, seleccione **Guest** en su lugar.

        ![ios files configurar SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Toque **Next** para conectarse al servidor y ver las carpetas compartidas disponibles.

        ![ios files configurar SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        El servidor conectado aparece en **Shared**, en la pestaña **Browse**.

        ![ios files configurar SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Conexión a un servidor Samba con la app [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

        Toque el botón con el signo más en la esquina inferior derecha.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Toque **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Toque **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Introduzca un nombre para la conexión en **Title**, el enlace de acceso en **URL**, y su nombre de usuario y contraseña para compartir archivos en **Login** y **Password**. Si **Anonymous Access** está habilitado, deje **Login** y **Password** vacíos.

        Toque **Done** para guardar la conexión.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## Cliente WebDAV {#webdav-client}

=== "Windows"

    Muchas aplicaciones de Windows admiten WebDAV, incluidas [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} y [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.

    El siguiente ejemplo utiliza RaiDrive.

    Haga clic en el botón **Add** de la parte superior.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    En el área **Storage**, haga clic en **NAS** -> **WebDAV**.

    En el área **Address**, marque o desmarque la casilla situada junto a **Address** para elegir HTTPS o HTTP e introduzca la dirección. Utilice el protocolo configurado en los ajustes de WebDAV del router.

    En el área **Account**, introduzca su nombre de usuario y contraseña para compartir archivos. Si **Anonymous Access** está habilitado en el router, seleccione **Anonymous** en su lugar.

    Haga clic en **Connect**. La carpeta compartida aparece en el Explorador de archivos con la letra de unidad seleccionada.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    Hay muchas aplicaciones compatibles con WebDAV, por ejemplo [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"} y [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    El siguiente ejemplo utiliza FE File Explorer.

    Haga clic en el botón **Add** de la parte superior.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Seleccione **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Introduzca los ajustes de conexión. Si **Anonymous Access** está habilitado en el router, deje **User Name** y **Password** vacíos. Haga clic en **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    Al conectarse mediante HTTPS, puede aparecer una advertencia sobre el certificado porque el router utiliza un certificado autofirmado. Confirme que la dirección del servidor coincide con la de su router antes de aceptar el certificado.

=== "Android"

    Muchas aplicaciones de Android admiten WebDAV. El siguiente ejemplo utiliza [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Nota:** Cx File Explorer no admite acceso anónimo en conexiones WebDAV.

    En la pantalla de inicio, toque **NETWORK**.

    ![página principal de cx file explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Toque **New Location**.

    ![Nueva ubicación en Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Toque **WebDAV**.

    ![Selección del servicio WebDAV en Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Introduzca **Host**, **Port**, **Username** y **Password**.

    ![Configuración de la conexión WebDAV en Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    Muchas aplicaciones de iOS admiten WebDAV. El siguiente ejemplo utiliza [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Toque el botón con el signo más en la esquina inferior derecha.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Toque **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Toque **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Introduzca un nombre para la conexión en **Title**, el enlace de acceso en **URL**, y su nombre de usuario y contraseña para compartir archivos en **Login** y **Password**.

    Toque **Done** para guardar la conexión.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Uso de la aplicación móvil {#using-mobile-app}

El panel de administración web permite configurar carpetas compartidas, pero no administrar archivos. Puede utilizar la [aplicación móvil](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} para administrar archivos cuando se conecta al router a través de la red local.

- Cuando se conecta al router mediante la aplicación a través de la **red local**, puede ver el dispositivo de almacenamiento y su capacidad, y leer y escribir archivos.

- Cuando se conecta al router mediante la aplicación a través de la **nube**, puede ver el dispositivo de almacenamiento y su capacidad, pero no puede leer ni escribir archivos.

---

Artículos relacionados:

- [macOS no puede escribir en un recurso compartido Samba](../faq/macos_cannot_write_samba.md)
- [Usar WinSCP para acceder a sus archivos compartidos](../tutorials/winscp_share_file.md)

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
