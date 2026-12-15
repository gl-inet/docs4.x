# Guía del usuario de PAS100 (GL-PAS100) {#pas100-gl-pas100-user-guide}

## Descripción del producto {#product-overview}

PAS100 (GL-PAS100) es un adaptador de acceso privado que le permite acceder de forma remota a la red de su casa u oficina y conectarse a Internet a través de ella. Se conecta por Ethernet o Wi-Fi sin que tenga que sustituir su router. La pantalla táctil integrada le permite configurar el dispositivo y generar un código de acceso sin usar un portal web. Desde fuera de casa o de la oficina, use la aplicación GoodPAS o un router de viaje GL.iNet compatible para establecer una conexión cifrada con PAS100. Así podrá acceder a archivos, páginas web internas, dispositivos NAS y otros recursos que normalmente solo están disponibles en la red de su casa u oficina.

![Vista general de PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Contenido de la caja {#package-contents}

La caja incluye:

- 1 x PAS100 (GL-PAS100)
- 1 x manual del usuario
- 1 x tarjeta de agradecimiento
- 1 x cable Ethernet
- 1 x cable de alimentación
- 1 x adaptador de corriente
- 1 x adaptador de enchufe (según el país de destino)

## Pantalla táctil {#touchscreen}

| Pantalla | Descripción |
| :------- | :---------- |
| ![Inicio del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Starting up** |
| ![Configuración del código de bloqueo de pantalla](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Set up a screen lock passcode**<br>Configure un código de bloqueo de pantalla en PAS100 para proteger su privacidad. |
| ![Configuración de red](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Conexión de red**<br>Configure una conexión a Internet por Ethernet o Wi-Fi. |
| ![Pantalla de inicio](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Pantalla de inicio**<br>**Account**: Genere un código para vincular PAS100 a su cuenta y gestionarlo a distancia desde la aplicación GoodPAS.<br>**Device**: Genere un código de acceso remoto y gestione los clientes conectados.<br>**Settings**: Gestione el código de bloqueo de la pantalla táctil, las actualizaciones de firmware y los ajustes de red. |
| ![Ajustes básicos](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Ajustes básicos**<br>**Passcode**: Active o desactive el bloqueo de la pantalla táctil o cambie su código.<br>**Update**: Actualice el firmware del dispositivo.<br>**Network**: Configure las conexiones a Internet y la conmutación por error. |
| ![Ajustes de red](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Ajustes de red**<br>**Ethernet**: Configure la conexión de red por cable.<br>**Wi-Fi**: Conéctese a una red Wi-Fi.<br>**Failover**: Si activa esta opción, PAS100 cambiará automáticamente a Wi-Fi cuando se desconecte el enlace Ethernet. |

## Cómo conectarse a PAS100 {#how-to-connect-to-pas100}

### 1. Encender el dispositivo {#1-power-on}

Ensamble las dos piezas del adaptador de corriente. Conéctelo a PAS100 y enchúfelo a una toma de corriente. PAS100 se encenderá automáticamente.

### 2. Conectarse a Internet {#2-connect-to-the-internet}

Configure una conexión a Internet para PAS100 por Ethernet o Wi-Fi.

- Ethernet

    Use un cable Ethernet para conectar el puerto Ethernet de PAS100 a un router, un conmutador de red o una toma de pared Ethernet con acceso a Internet.

- Wi-Fi

    Toque el icono de Wi-Fi en la pantalla táctil para buscar redes disponibles. Seleccione la red a la que desea conectarse, introduzca su contraseña y toque **Apply**.

Cuando PAS100 se conecte a la red, la pantalla táctil mostrará «IP Obtained».

### 3. Configurar un código de bloqueo de pantalla {#3-set-a-screen-lock-passcode}

Por seguridad, siga las indicaciones en pantalla para configurar un código de bloqueo de la pantalla táctil de PAS100. Vaya a **Settings** -> **Passcode** para activar o desactivar el bloqueo o cambiar el código.

### 4. Configurar el acceso remoto {#4-set-up-remote-access}

PAS100 solo funciona como nodo principal en una red GoodPAS y establece conexiones seguras con uno o varios nodos cliente. Los nodos cliente conectados pueden acceder a los dispositivos y servicios de la red local a la que está conectado PAS100 y acceder a Internet a través de esa red con su dirección IP pública.

Puede usar un router de viaje GL.iNet compatible o un dispositivo que ejecute la aplicación GoodPAS como nodo cliente. Siga una de las opciones siguientes para configurar el acceso remoto.

#### Usar la aplicación GoodPAS {#using-the-goodpas-app}

En este ejemplo se utilizan PAS100 y un portátil con la aplicación GoodPAS para configurar una red GoodPAS.

1. Instale la aplicación GoodPAS.

    La aplicación GoodPAS está disponible para Windows, macOS, Android e iOS. Escanee el código QR de la pantalla táctil o visite la [página de descarga de la aplicación GoodPAS](https://www.gl-inet.com/pages/app-pas){target="_blank"} para descargarla e instalarla en sus teléfonos, ordenadores u otros dispositivos.

    ![Descarga de la aplicación](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Conecte su portátil a una red con acceso a Internet por Wi-Fi o Ethernet.

3. Genere un código de acceso.

    Toque el icono **Device** en la pantalla táctil de PAS100 para generar un código de acceso, como se muestra a continuación.

    ![Generación del código de acceso](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Nota**: El código de acceso es válido durante **30** minutos. Si caduca, deberá generar otro para conectarse.

4. Introduzca el código de acceso.

    Abra la aplicación GoodPAS en su portátil e introduzca el código de acceso. La aplicación se conectará automáticamente a PAS100.

    Si usa la aplicación GoodPAS en un dispositivo móvil, también puede escanear el código QR para conectarse sin introducir el código de acceso manualmente.

    ![Introducción del código de acceso](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    Una vez establecida la conexión, la pantalla de inicio de la aplicación GoodPAS mostrará la dirección IP de salida y el estado de la conexión.

    ![Pantalla de inicio de GoodPAS](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### Usar un router de viaje GL.iNet {#using-a-glinet-travel-router}

En este ejemplo se utilizan **PAS100** y **Beryl AX (GL-MT3000)** para configurar una red GoodPAS.

**Nota**: El router de viaje debe ser compatible con GoodPAS y ejecutar el firmware v4.11.1 o posterior.

1. Toque el icono **Device** en la pantalla táctil de PAS100 para generar un código de acceso, como se muestra a continuación.

    ![Generación del código de acceso](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Nota**: El código de acceso es válido durante **30** minutos. Si caduca, deberá generar otro para conectarse.

2. Inicie sesión en el panel de administración web de Beryl AX y vaya a **INTERNET**. Conecte el router a Internet mediante uno de los métodos compatibles: **Ethernet**, **Repeater**, **Tethering** o **Cellular**.

    En la imagen siguiente, Beryl AX está conectado al punto de acceso personal de un iPhone 17 situado en Shenzhen, que utiliza la red de China Unicom de la provincia de Guangdong.

    ![Conexión del router de viaje](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. En el panel de administración web de Beryl AX, vaya a **CLOUD SERVICES** -> **GoodPAS**. Haga clic en **Get Started**.

    ![Inicio de la configuración de GoodPAS](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    Introduzca el código de acceso obtenido en el paso 1.

    ![Campo del código de acceso](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    Espere a que termine la verificación. Beryl AX se conectará a PAS100 y podrá acceder a Internet a través de la red a la que está conectado PAS100.

    ![Conexión GoodPAS establecida](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    En la página GoodPAS del router de viaje puede consultar el estado de la conexión, realizar una prueba de velocidad del enlace y configurar **Access Mode**. Para obtener más información, consulte la [guía de GoodPAS](../../interface_guide/goodpas_4.11.md).

## Gestión desde la aplicación GoodPAS {#goodpas-app-management}

La aplicación GoodPAS de GL.iNet permite acceder de forma remota a los dispositivos PAS y gestionarlos. En la aplicación puede vincular PAS100 a su cuenta para consultar la información del dispositivo y gestionar sus clientes a distancia.

### Iniciar sesión y vincular un dispositivo {#sign-in-and-bind-a-device}

1. Vaya a **Sign in** en la aplicación GoodPAS e inicie sesión con su cuenta de GL.iNet. Si aún no tiene una cuenta, créela primero.

    ![Inicio de sesión](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Toque el icono **Account** en la pantalla táctil de PAS100 para generar un código de vinculación, como se muestra a continuación.

    ![Generación del código de vinculación](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Nota**: El código de vinculación es válido durante **1** minuto. Si caduca, deberá generar otro.

3. En la aplicación GoodPAS, vaya a **My Devices** e introduzca el código de vinculación para vincular PAS100 a su cuenta. También puede ver la cuenta vinculada en la pantalla táctil de PAS100.

    ![Introducción del código de vinculación](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    Si tiene varios dispositivos PAS100, haga clic en **+** en la esquina inferior derecha e introduzca el código de vinculación de cada dispositivo para añadirlo a su cuenta.

    ![Vinculación de otros dispositivos](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    Después de vincular PAS100 a su cuenta, haga clic en el dispositivo correspondiente para abrir su página de gestión. Allí podrá consultar su información básica, comprobar el estado de conexión de sus clientes y añadir otros.

### Gestionar los clientes {#manage-clients}

La lista de clientes muestra el estado de conexión de cada cliente, junto con la duración de la conexión o la hora de la última conexión. En esta sección puede añadir, renombrar o eliminar clientes a distancia.

**Nota**: Un punto verde indica que el cliente está conectado y un punto gris indica que está desconectado.

![Información de los clientes](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

En la lista de clientes, haga clic en el icono del lápiz para cambiar el nombre de un cliente o en el de la papelera para eliminarlo.

Si quiere conectar un nuevo dispositivo cliente a PAS100 a distancia, haga clic en **Add Client** en la parte superior de la página de gestión e introduzca un nombre para el cliente.

![Opción para añadir un cliente](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

Se generará automáticamente un código de acceso. Haga clic en **Copy** para copiarlo, en **QR Code** para mostrar su código QR o en **Share** para compartirlo.

![Código de acceso para el cliente](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Introduzca el código de acceso en el nuevo dispositivo cliente para conectarlo a PAS100. Una vez conectado, el cliente aparecerá en la lista, como se muestra a continuación.

![Nuevo cliente en la lista](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### Consultar la información del dispositivo {#view-device-information}

Despliegue la sección **Basic info** para ver el nombre de PAS100, su ID de dispositivo, su dirección MAC y su versión de firmware.

![Información básica del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

Puede hacer clic en el icono del lápiz junto al nombre del dispositivo para cambiarlo.

![Edición del nombre del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Desvincular el dispositivo {#unbind-the-device}

Para desvincular PAS100 de su cuenta, haga clic en **Unbind** en la parte inferior de la página. Los datos de vinculación de la cuenta también se borrarán de PAS100.

![Desvinculación del dispositivo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## Preguntas frecuentes {#faq}

1. **¿Qué es GoodPAS y qué relación tiene con PAS100?**

    GoodPAS es un sistema de acceso privado (Private Access System, PAS) que combina hardware y software. Utiliza túneles cifrados para permitir el acceso a dispositivos y servicios de la red de su casa u oficina desde una red externa.

    PAS100 es un dispositivo independiente que permite instalar un servidor GoodPAS. Algunos routers GL.iNet también incorporan GoodPAS, según el modelo del dispositivo y la versión de firmware.

2. **¿A qué dispositivos y servicios puedo acceder de forma remota a través de PAS100?**

    Puede acceder de forma remota a los dispositivos y servicios disponibles en la red de su casa u oficina a la que está conectado PAS100, como dispositivos NAS, cámaras IP, impresoras y sistemas internos. Los recursos accesibles dependen de la configuración de la red y de los permisos de acceso.

3. **¿Puede PAS100 conectarse a Ethernet y a Wi-Fi al mismo tiempo? ¿Puedo elegir manualmente qué conexión se utiliza?**

    PAS100 puede conectarse a Ethernet y a Wi-Fi al mismo tiempo y utiliza una sola conexión a la vez para acceder a Internet. Ethernet tiene prioridad y la selección manual de la conexión no está disponible. Si habilita la conmutación por error, PAS100 cambiará automáticamente a Wi-Fi si se desconecta el enlace Ethernet.

4. **¿Puede mi router conectarse a PAS100 como nodo cliente?**

    Sí. Los routers de viaje GL.iNet compatibles con GoodPAS que ejecuten el firmware v4.11.1 o posterior pueden conectarse a PAS100 como nodos cliente. Los routers domésticos no pueden desempeñar esta función.

## Declaración de Conformidad {#declaration-of-conformity}

Por la presente, GL TECHNOLOGIES (HONG KONG) LIMITED declara que el tipo de equipo radioeléctrico [Dongle de acceso privado, GL-PAS100] cumple los requisitos esenciales y demás disposiciones pertinentes de la Directiva 2014/53/UE. El texto completo de la declaración UE de conformidad está disponible en la siguiente dirección de internet: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
