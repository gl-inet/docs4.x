# Guía del usuario de Velica 7 Mesh Hub (GL-VB7200BE) {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## Descripción general del producto {#product-overview}

Velica 7 Mesh Hub (GL-VB7200BE) es un router Wi-Fi 7 de doble banda que actúa como router principal del sistema Velica 7 Mesh System. Ofrece velocidades Wi-Fi combinadas de hasta 7.2 Gbps y dispone de cinco puertos Ethernet 2.5GbE, un puerto USB 3.0 y una pantalla táctil de 1.47 pulgadas para consultar el estado de la red y gestionar la configuración básica de la red Mesh. Puede utilizarlo por separado o emparejarlo con nodos Velica 7 Mesh Node para ampliar la cobertura Wi-Fi, con un enlace troncal por cable o inalámbrico según las necesidades de su hogar.

![Interfaz del GL-VB7200BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## Pantalla táctil {#touchscreen}

Desplácese horizontalmente o deslice el dedo hacia los lados para explorar las distintas vistas de la pantalla táctil.

<div class="gl-touchscreen-gallery" role="region" aria-label="Vistas de la pantalla táctil" tabindex="0" markdown="1">

<figure markdown="1">

![Inicio del sistema](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>Inicio del sistema</figcaption>
</figure>

<figure markdown="1">

![Idioma](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>Seleccione su idioma</figcaption>
</figure>

<figure markdown="1">

![Conexión](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Conecte un dispositivo al Hub por Wi-Fi o mediante un cable Ethernet para completar la configuración inicial.</figcaption>
</figure>

<figure markdown="1">

![Internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>Estado de las cuatro conexiones a Internet</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>Número de nodos conectados a este Hub. Toque <strong>Scan Nodes</strong> para buscar nodos Mesh cercanos.</figcaption>
</figure>

<figure markdown="1">

![Prueba de velocidad](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>Ejecute la prueba de velocidad para comprobar las velocidades de descarga y subida, el ping y el exceso de latencia por saturación de los búferes (bufferbloat).</figcaption>
</figure>

<figure markdown="1">

![Calidad de la red](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Active Network Quality para supervisar en tiempo real la latencia de la red, el DNS y la pérdida de paquetes.</figcaption>
</figure>

<figure markdown="1">

![Más ajustes](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Gestione otros ajustes, incluidos los de Wi-Fi, clientes, VPN y puertos.</figcaption>
</figure>

<figure markdown="1">

![Bloqueo de pantalla](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>Deslice el dedo hacia abajo desde el borde superior de la pantalla para ajustar el brillo o bloquear la pantalla.</figcaption>
</figure>

<figure markdown="1">

![Pantalla de activación](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>De forma predeterminada, al activar la pantalla se muestran el día de la semana, la fecha y la hora. Puede personalizar esta vista en el panel de administración web.</figcaption>
</figure>

<figure markdown="1">

![Reparación de la red](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption>Mantenga pulsado el botón <strong>Reset</strong> durante 4 segundos y suéltelo para reparar la red. No apague el Hub durante el proceso.</figcaption>
</figure>

<figure markdown="1">

![Restablecimiento de fábrica](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption>Mantenga pulsado el botón <strong>Reset</strong> durante 10 segundos y suéltelo para restablecer la configuración de fábrica del Hub. No apague el Hub durante el restablecimiento.</figcaption>
</figure>

</div>

## Cómo configurar Velica 7 Hub {#how-to-set-up-velica-7-hub}

Elija las instrucciones de configuración según el paquete adquirido.

- **Solo un Velica 7 Mesh Hub.** Consulte [Configuración de un único Hub](#set-up-a-single-hub).
- **Velica 7 Mesh System.** Consulte [Configuración del sistema Mesh](#set-up-the-mesh-system) si su kit incluye un Hub GL-VB7200BE y dos nodos GL-VB3600BE.

### Configuración de un único Hub {#set-up-a-single-hub}

1. Conecte el Velica 7 Mesh Hub a su fuente de acceso a Internet y, a continuación, enciéndalo.

    Si utiliza un módem, desconecte su adaptador de corriente y espere entre 1 y 2 minutos. Vuelva a conectarlo a la corriente y espere unos 2 minutos a que se inicie.

    Conecte un cable Ethernet del puerto LAN del módem al puerto **WAN** predeterminado del Hub. Si recibe la conexión a Internet a través de una toma Ethernet de pared, conecte la toma directamente al puerto WAN predeterminado del Hub.

    A continuación, encienda el Hub con el adaptador de corriente de 12V/3A incluido.

    ![Conexión al módem y encendido](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. Conecte un dispositivo, como un ordenador de sobremesa, un portátil o un teléfono inteligente, al Hub mediante uno de los siguientes métodos. También puede seguir las instrucciones de la pantalla táctil del Hub para conectar el dispositivo.

    - **Ethernet.** Conecte el dispositivo a un puerto LAN del Hub con un cable Ethernet.  
        ![Conexión Ethernet del cliente](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Código QR de Wi-Fi.** Escanee el código QR de la etiqueta de la parte inferior del Hub y toque **Join** cuando se le indique.  
        ![Conexión Wi-Fi mediante código QR](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Conexión Wi-Fi manual.** Busque la red Wi-Fi predeterminada en la lista de redes Wi-Fi del dispositivo. Conéctese con la contraseña Wi-Fi impresa en la etiqueta de la parte inferior del Hub. Consulte la etiqueta para conocer el nombre exacto de la red del Hub.  
        ![Conexión Wi-Fi manual](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. En el dispositivo conectado, abra un navegador web e introduzca [http://192.168.8.1](http://192.168.8.1){target="_blank"} en la barra de direcciones para acceder al panel de administración web.

    Elija el idioma que prefiera en la esquina superior derecha y cree su contraseña de administrador.

    ![Contraseña de administrador](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    A continuación, configure las redes Wi-Fi y complete la configuración inicial.

    ![Configuración de Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    También puede instalar la [aplicación GL.iNet](https://www.gl-inet.com/app/){target="_blank"}, conectar el teléfono a la red Wi-Fi del Hub e iniciar sesión en su cuenta. Añada un nuevo dispositivo y siga las instrucciones de configuración de la aplicación.

4. Compruebe la conexión a Internet.

    Abra un sitio web en el dispositivo conectado para comprobar que tiene acceso a Internet. También puede consultar el estado de la conexión en la pantalla táctil del Hub o en el panel de administración web.

    Si no se establece la conexión, compruebe el módem y el cable Ethernet. A continuación, revise la configuración de la conexión en la página INTERNET del panel de administración web. Para obtener más información, consulte [Configuración de la conexión Ethernet](../../interface_guide/internet_ethernet.md).

5. (Opcional) Si prefiere otro tipo de conexión a Internet, como el modo repetidor, la conexión compartida o la red móvil, consulte las instrucciones correspondientes.

    - [Configuración de la conexión mediante repetidor](../../interface_guide/internet_repeater.md)

    - [Configuración de la conexión compartida](../../interface_guide/internet_tethering.md)

    - [Configuración de la conexión móvil](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Configuración del sistema Mesh {#set-up-the-mesh-system}

El kit Velica 7 Mesh System incluye **un Hub GL-VB7200BE y dos nodos GL-VB3600BE**. Los tres dispositivos vienen emparejados de fábrica, por lo que los nodos incluidos pueden conectarse al Hub automáticamente.

1. Primero, siga las instrucciones de [Configuración de un único Hub](#set-up-a-single-hub) para completar la configuración inicial del Hub. Compruebe que el Hub esté en línea antes de encender los nodos.

2. Elija el tipo de enlace troncal que mejor se adapte a su instalación.

    - **Enlace troncal inalámbrico** (recomendado). No necesita un cable Ethernet. Coloque cada nodo dentro del alcance de la red Wi-Fi del Hub, en una zona donde necesite más cobertura.

    - **Enlace troncal por cable** (opcional). Conecte uno de los puertos LAN del Hub a cualquiera de los puertos Ethernet de un nodo con un cable Cat6/Cat6A o de categoría superior. Si utiliza una toma Ethernet de pared, compruebe que esté conectada por cable a la LAN del Hub.

3. Encienda cada nodo con el adaptador de corriente USB-C de 5V/3A incluido.

    Los nodos se unirán automáticamente a la red Mesh y sincronizarán el nombre y la contraseña de la red Wi-Fi con los del Hub. Consulte la pantalla táctil del Hub o la página MESH de su panel de administración web para comprobar que ambos nodos estén en línea.

4. Conecte sus dispositivos al sistema Mesh por Wi-Fi o mediante cables Ethernet. Ya puede utilizar la red Mesh Wi-Fi 7 en toda la casa.

## Iniciar sesión en el panel de administración web {#log-in-to-web-admin-panel}

Inicie sesión en el panel de administración web de Velica 7 para gestionar otros ajustes.

Primero, conecte un dispositivo, como un ordenador de sobremesa, un portátil o un teléfono inteligente, a la red Mesh de Velica 7 por Wi-Fi o mediante un cable Ethernet.

A continuación, abra un navegador web e introduzca `192.168.8.1` en la barra de direcciones para acceder a la página de inicio de sesión. Introduzca la contraseña de administrador para iniciar sesión en el panel de administración web de Velica 7.

Las siguientes secciones describen cada menú de la barra de navegación izquierda del panel de administración web.

## Internet {#internet}

En el lado izquierdo del panel de administración web, vaya a **INTERNET**.

Esta página muestra el estado de la conexión a Internet del router, el estado de la red Wi-Fi y el número de dispositivos conectados. Según el modelo del router, puede configurar hasta cuatro métodos de acceso a Internet (Ethernet, repetidor, conexión compartida y red móvil). Puede utilizar el asistente Setup Wizard para configurar el acceso a Internet paso a paso. Para obtener más información, consulte [Internet](../../interface_guide/internet.md).

## DNS {#dns}

En el lado izquierdo del panel de administración web, vaya a **DNS**.

El sistema de nombres de dominio (DNS) traduce los nombres de dominio en direcciones IP para que los dispositivos puedan acceder a los recursos de Internet. El router reenvía las consultas DNS de los dispositivos conectados a un servidor de resolución DNS de la red ascendente, devuelve los resultados y puede guardarlos en la caché local.

En esta página puede utilizar los servidores DNS que la red ascendente asigna automáticamente o especificar servidores DNS personalizados. También puede configurar las opciones de DNS y añadir entradas estáticas de host. Para obtener más información, consulte [DNS](../../interface_guide/dns_v4.11.md).

## Red inalámbrica {#wireless}

En el lado izquierdo del panel de administración web, vaya a **WIRELESS**.

En esta página puede configurar la red Wi-Fi MLO, la red principal, la red de invitados y la red IoT. Al crear una red Wi-Fi MLO, seleccione ambas bandas (2.4 GHz y 5 GHz). Para las redes principal, de invitados e IoT, puede configurar cada banda por separado. Para obtener más información, consulte [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

En el lado izquierdo del panel de administración web, vaya a **MESH**.

Mesh es una función basada en el estándar Wi-Fi EasyMesh™ que amplía la cobertura Wi-Fi en toda la casa y permite la itinerancia sin interrupciones. Los dos nodos incluidos en el kit Velica 7 Mesh System vienen emparejados de fábrica con el Hub y se conectan automáticamente durante la [configuración del sistema Mesh](#set-up-the-mesh-system). Para obtener información general sobre la gestión de nodos, consulte [Mesh](../../interface_guide/mesh.md#manage-nodes).

## Clientes {#clients}

En el lado izquierdo del panel de administración web, vaya a **CLIENTS**.

Esta página muestra información sobre los dispositivos conectados. Para cada cliente, muestra el nombre, las direcciones IP y MAC, las velocidades de descarga y subida y el tráfico total. También permite bloquear al cliente o realizar otras acciones. Para obtener más información, consulte [Clients](../../interface_guide/clients.md).

## Servicios en la nube {#cloud-services}

En el lado izquierdo del panel de administración web, vaya a **CLOUD SERVICES**.

=== "GL.iNet Account"

    La cuenta GL.iNet permite conectar y gestionar sus dispositivos y servicios en la nube. Con ella puede acceder de forma sencilla y segura tanto a GoodCloud como a la aplicación glinet, lo que facilita la gestión de su red desde cualquier lugar y en cualquier momento. Para obtener más información, consulte [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    [GoodCloud](https://www.goodcloud.xyz){target="_blank"} de GL.iNet permite acceder de forma remota a los routers GL.iNet y gestionarlos fácilmente. Para obtener más información, consulte [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS es una función de red avanzada diseñada para ofrecer acceso remoto y administración de dispositivos sin interrupciones. Creado específicamente para integrarse con routers GL.iNet, GoodPAS utiliza el protocolo AmneziaWG con ofuscación de tráfico integrada para proporcionar conexiones seguras y estables. GoodPAS permite acceder de forma remota a su red doméstica. Cuando el router de su casa actúa como nodo de salida de GoodPAS, el tráfico de Internet enviado a través de GoodPAS utiliza la dirección IP pública WAN de ese router. Para obtener más información, consulte [GoodPAS](../../interface_guide/goodpas.md).

## VPN {#vpn}

En el lado izquierdo del panel de administración web, vaya a **VPN**.

Una VPN (red privada virtual) crea un túnel de tráfico seguro y cifrado entre su dispositivo y el servidor VPN. Proporciona una capa adicional de privacidad y seguridad al cliente VPN y permite acceder a una red remota del lado del servidor VPN.

Haga clic en las siguientes pestañas para conocer las funciones VPN de los routers GL.iNet.

=== "VPN Dashboard"

    El panel VPN Dashboard muestra detalles de la conexión VPN, como las reglas de enrutamiento, el servidor conectado, las estadísticas de tráfico, la IP virtual del cliente y el registro de conexión, y permite configurar ajustes avanzados como el Kill Switch de la VPN, el enmascaramiento de IP y la MTU. Para obtener más información, consulte [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    La página VPN Client Profile simplifica la gestión de las conexiones del cliente VPN. Permite iniciar sesión en algunos servicios VPN integrados y descargar fácilmente sus perfiles para establecer la conexión VPN, o cargar manualmente los archivos de configuración exportados del sitio web de otro proveedor VPN. Para obtener más información, consulte [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Para configurar el router como cliente OpenVPN, consulte [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Para configurar el router como cliente WireGuard, consulte [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN es un protocolo VPN de código abierto que utiliza técnicas de red privada virtual para establecer conexiones seguras de sitio a sitio o de punto a punto.

    Velica 7 Mesh Hub, al igual que otros routers GL.iNet, admite el protocolo OpenVPN y puede configurarse como servidor OpenVPN. Para obtener más información, consulte [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® es una VPN sencilla, rápida y moderna que utiliza criptografía de última generación. Su objetivo es ser más rápida, sencilla, ligera y útil que IPSec, evitando su complejidad.

    Velica 7 Mesh Hub, al igual que otros routers GL.iNet, admite el protocolo WireGuard y puede configurarse como servidor WireGuard. Para obtener más información, consulte [WireGuard Server](../../interface_guide/wireguard_server.md).

## Red {#network}

En el lado izquierdo del panel de administración web, vaya a **NETWORK**.

=== "Multi-WAN"

    Multi-WAN permite configurar varias conexiones a Internet, como Ethernet, repetidor, conexión compartida por USB y red móvil. En el modo de conmutación por error, si falla la conexión activa, el router cambia a otra disponible. En el modo de equilibrio de carga, los enlaces se pueden utilizar simultáneamente para aumentar el ancho de banda y mejorar el rendimiento total. Para obtener más información, consulte [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Una LAN o red de área local conecta dispositivos en una zona geográfica limitada, como una casa o una oficina. Permite transferir datos a alta velocidad y compartir recursos para que los dispositivos se comuniquen entre sí de forma eficiente.

    Esta página centraliza la configuración y la gestión de la red principal, la red de invitados, la red IoT y las redes VLAN personalizadas. Puede crear y gestionar varias subredes para aislar distintos tipos de dispositivos o de tráfico. Para obtener más información, consulte [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    En esta página puede consultar el estado de la conexión de cada interfaz, gestionar la función de cada puerto Ethernet (WAN o LAN) y consultar datos de los puertos, como la dirección MAC, la velocidad negociada y el estado actual del enlace. También puede asignar interfaces físicas a cualquiera de las subredes que haya creado. Para obtener más información, consulte [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6, o Protocolo de Internet versión 6, es la versión más reciente del Protocolo de Internet diseñada para reemplazar IPv4. Proporciona un espacio de direcciones mucho mayor, lo que permite un número prácticamente ilimitado de direcciones IP únicas, lo cual es esencial para dar cabida al creciente número de dispositivos conectados a Internet. Para obtener más información, consulte [IPv6](../../interface_guide/ipv6.md).

---

=== "IGMP Snooping"

    La vigilancia IGMP es una técnica de optimización de red utilizada en conmutadores Ethernet para gestionar y controlar el tráfico de multidifusión. Para obtener más información, consulte [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    El modo de red determina las funciones que puede desempeñar un router para adaptarse a distintas necesidades de instalación. Entre los modos habituales se encuentran los de router, extensor y punto de acceso. Para obtener más información, consulte [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway es una función flexible que permite ampliar las capacidades de un router principal existente sin sustituirlo ni volver a configurarlo. Al establecer un router GL.iNet como Drop-in Gateway, puede incorporar a la infraestructura existente funciones avanzadas como AdGuard Home, VPN y DNS cifrado.

    Para configurar Drop-in Gateway, consulte los siguientes enlaces.

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [Cómo configurar Drop-in Gateway](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    La aceleración de red puede reducir la carga de la CPU y agilizar el reenvío de paquetes. Para obtener más información, consulte [Network Acceleration](../../interface_guide/network_acceleration.md).

## Control de flujo {#flow-control}

En el lado izquierdo del panel de administración web, vaya a **FLOW CONTROL**.

=== "Network Quality"

    El panel Network Quality supervisa la calidad de la conexión a internet en tiempo real. Evalúa la capacidad de respuesta, la latencia y el rendimiento DNS, y detecta caídas de conexión y pérdida de paquetes. Estas métricas ayudan a identificar inestabilidades de la red y problemas de conectividad que las pruebas de ancho de banda por sí solas pueden no revelar. Para obtener más información, consulte [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    El panel Data Statistics clasifica y representa gráficamente el uso de la red por aplicación. Permite supervisar tanto el tráfico en tiempo real como el histórico para conocer y controlar mejor el uso de la red. Para obtener más información, consulte [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter utiliza la clasificación basada en DPI para bloquear automáticamente los sitios web dañinos o maliciosos y proteger la red. Para obtener más información, consulte [Content Filter](../../interface_guide/content_filter.md).

---

=== "QoS"

    QoS (calidad de servicio) optimiza la asignación de ancho de banda al priorizar actividades críticas (por ejemplo, videollamadas, juegos) durante la congestión de la red, reduciendo la latencia y mejorando el rendimiento general de la red. Tenga en cuenta que esto se aplica al tráfico del cliente local y al tráfico del túnel del cliente VPN, pero no al tráfico recibido cuando el router funciona como servidor VPN. Para obtener más información, consulte [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) gestiona de forma inteligente el tráfico de red de su router para minimizar la latencia y el "bufferbloat", lo que garantiza juegos y llamadas de voz más fluidos. Para obtener más información, consulte [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control está diseñado para ayudarle a gestionar la actividad en línea de sus hijos mediante horarios flexibles y restricciones de contenido. Puede bloquear aplicaciones y sitios web inapropiados con un solo clic o introducir dominios manualmente según sea necesario. Para obtener más información, consulte [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Seguridad {#security}

En el lado izquierdo del panel de administración web, vaya a **SECURITY**.

=== "Security Scan"

    Security Scan comprueba la seguridad del router. Evalúa la configuración de seguridad y proporciona una puntuación, alertas de riesgo y sugerencias de mejora. Puede ajustar la configuración según los resultados del análisis para mejorar la seguridad del router. Para obtener más información, consulte [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    ACL, abreviatura de Lista de control de acceso, le permite crear reglas para administrar el tráfico de red en función de protocolos de conexión, direcciones de dispositivos y puertos. Controla si se permite o bloquea el acceso a la red. Si varias reglas de ACL entran en conflicto, el sistema aplica la que tiene mayor prioridad. Para obtener más información, consulte [ACL](../../interface_guide/acl.md).

=== "Port Forwarding"

    El reenvío de puertos permite que servidores y dispositivos remotos en Internet accedan a dispositivos en una red privada. Para obtener más información, consulte [Port Forwarding](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    UPnP (Universal Plug and Play) permite que los dispositivos y aplicaciones LAN compatibles soliciten automáticamente asignaciones de puertos en los routers GL.iNet. Estas asignaciones reenvían el tráfico WAN entrante a direcciones IP y puertos LAN específicos, permitiendo que los clientes externos se conecten a servicios locales sin configurar manualmente reglas de reenvío de puertos. Para obtener más información, consulte [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Admin Access permite configurar distintas opciones de seguridad para proteger la red y el router frente a accesos no autorizados. La página incluye las siguientes opciones.

    * Local Access Control permite gestionar y restringir el acceso a la interfaz del router desde dispositivos conectados a la red local.
    * Remote Access Control permite configurar y restringir el acceso a la interfaz del router desde ubicaciones remotas a través de Internet para mejorar la protección frente a amenazas externas.
    * Open Ports on Router permite controlar qué puertos están abiertos en el router para reducir las posibles vulnerabilidades y limitar los accesos no autorizados.

    Consulte [Admin Access](../../interface_guide/admin_access.md) para obtener más información.

=== "NAT Mode"

    En la página NAT Mode puede activar o desactivar las funciones Full Cone NAT y SIP ALG (puerta de enlace de capa de aplicación). Para obtener más información, consulte [NAT Mode](../../interface_guide/nat_settings.md).

## Aplicaciones {#applications}

En el lado izquierdo del panel de administración web, vaya a **APPLICATIONS**.

=== "Plug-ins"

    Un complemento es un componente de software que agrega características o funcionalidades específicas a un programa informático existente, lo que permite personalizar y mejorar sus capacidades. Para obtener más información, consulte [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    El DNS dinámico (DDNS) asocia un nombre de dominio a la dirección IP pública cambiante del router. Para el acceso remoto se requiere una dirección IP pública y un protocolo de acceso remoto habilitado. Para obtener más información, consulte [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    El almacenamiento en red se refiere a una solución de almacenamiento de datos centralizada que permite que múltiples usuarios y dispositivos accedan y compartan archivos a través de una red. Para obtener más información, consulte [Network Storage](../../interface_guide/network_storage.md).

---

=== "AdGuard Home"

    AdGuard Home es una solución de bloqueo de rastreadores y anuncios en toda la red que actúa como un servidor DNS para filtrar contenido no deseado en todos los dispositivos conectados a una red doméstica. Para obtener más información, consulte [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale es un servicio VPN que le permite acceder a sus dispositivos y aplicaciones desde cualquier lugar. Para obtener más información, consulte [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier es una solución de red definida por software que permite a los usuarios crear redes virtuales seguras a través de Internet, conectando dispositivos como si estuvieran en la misma red local. Para obtener más información, consulte [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor (The Onion Router) permite que el router dirija automáticamente el tráfico TCP de los dispositivos conectados con destino a Internet a través de la red Tor. No es necesario configurar un proxy en cada dispositivo. Los sitios web públicos a los que se accede mediante Tor ven la dirección IP del nodo de salida de Tor en lugar de su dirección IP pública. Para obtener más información, consulte [Tor](../../interface_guide/tor.md).

## Sistema {#system}

En el lado izquierdo del panel de administración web, vaya a **SYSTEM**.

=== "Overview"

    La página Overview resume el estado actual del router y sus métricas de rendimiento. En ella puede consultar los siguientes datos.

    * CPU Average Load. Supervise la carga media de la CPU del router para evaluar el rendimiento e identificar posibles cuellos de botella.
    * Memory Usage. Compruebe cuánta memoria del router está en uso para ayudar a gestionar los recursos.
    * Flash Usage. Consulte el uso del almacenamiento flash del router, asegurándose de que haya espacio suficiente para firmware y datos de configuración.
    * Device Info. Acceda a información detallada sobre el sistema del router, como tiempo de actividad, nombre del host, modelo, arquitectura, versión de OpenWrt, versión del kernel, ID del dispositivo, MAC del dispositivo y S/N del dispositivo.
    * External Storage. Compruebe el estado de los dispositivos de almacenamiento externo conectados al router, como unidades USB o tarjetas TF.

    Estas funciones proporcionan información y controles esenciales para ayudarle a gestionar y supervisar el funcionamiento del router de forma eficaz. Para obtener más información, consulte [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La página Admin Password permite administrar la contraseña de la interfaz de administración del router para garantizar que solo los usuarios autorizados puedan modificar la configuración. Para obtener más información, consulte [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La página Upgrade permite actualizar el firmware del router a la última versión para mejorar el rendimiento y la seguridad y obtener nuevas funciones.

    * Firmware Online Upgrade comprueba automáticamente si hay una versión nueva del firmware en el servidor del fabricante. Si está disponible en línea, puede instalarla.
    * Firmware Local Upgrade permite cargar manualmente un archivo de firmware desde el ordenador para actualizar el router, lo que le da control sobre la versión y el momento de la actualización.
    * DPI Online Upgrade busca e instala actualizaciones del motor DPI y su base de datos de firmas para identificar con precisión el tráfico en Data Statistics, Content Filter y otras funciones basadas en DPI.

    Consulte [Upgrade](../../interface_guide/upgrade.md) para obtener más información.

---

=== "Scheduled Tasks"

    La página Scheduled Tasks permite automatizar funciones del router según un horario predefinido para facilitar la gestión y mejorar la eficiencia. Entre sus funciones principales se incluyen las siguientes.

    * LCD Display Schedule. Establezca un horario para encender o apagar automáticamente la pantalla LCD del router, reduciendo la contaminación lumínica en determinados momentos.
    * Schedule Reboot. Configure el router para que se reinicie automáticamente en intervalos específicos, lo que ayuda a mantener un rendimiento y una estabilidad óptimos.
    * Wi-Fi Status Schedule permite programar el funcionamiento de Wi-Fi en 5GHz / 2.4GHz / MLO para gestionar la disponibilidad de la red y reducir el consumo de energía.

    Estas opciones de programación le proporcionan un mayor control sobre el funcionamiento del router, asegurando que se adapte a sus necesidades y preferencias. Para obtener más información, consulte [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    La página Display Management ofrece diversas funciones para gestionar la pantalla táctil y sus ajustes.

    - Function Management. Gestione qué funciones se muestran en la pantalla táctil, adaptando la visualización a sus necesidades.
    - Wallpaper. Personalice el fondo de pantalla y el estilo de activación.
    - Brightness permite ajustar el brillo de la pantalla táctil. Utilice el control deslizante o introduzca un porcentaje para adaptarlo a las condiciones de iluminación.
    - Auto Lock permite establecer el tiempo de inactividad tras el cual la pantalla se bloquea automáticamente. El intervalo es de 1 a 30 minutos.
    - Screen Always On. Active o desactive esta opción para decidir si la pantalla táctil permanece encendida continuamente o se apaga tras un periodo de inactividad.
    - Enable Screen Passcode permite establecer un código de acceso para la pantalla táctil y añadir una capa de seguridad.

    Consulte [Display Management](../../interface_guide/display_management.md) para obtener más información.

=== "Time Zone"

    La página Time Zone le permite establecer la zona horaria correcta para el router, garantizando que todas las tareas programadas, los registros y los eventos del sistema tengan marcas de tiempo precisas según su hora local. Este ajuste es fundamental para mantener registros exactos y para la correcta ejecución de las configuraciones basadas en el tiempo.

    Consulte [Time Zone](../../interface_guide/time_zone.md) para obtener más información.

---

=== "Reset Firmware"

    La página Reset Firmware le permite restablecer la versión actual del firmware del router a su configuración predeterminada, borrando todas las configuraciones personalizadas. Este proceso restaurará el router a la configuración predeterminada de la versión de firmware instalada en ese momento. Puede resultar útil para solucionar problemas persistentes o para comenzar de nuevo con la configuración predeterminada del firmware actual. Para obtener más información, consulte [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La página Log permite consultar los siguientes registros de actividades y eventos del router para solucionar problemas y supervisar el rendimiento.

    * System Log contiene registros detallados de eventos y actividades a nivel del sistema.
    * Kernel Log contiene registros relacionados con las operaciones y eventos del kernel.
    * Crash Log contiene registros de fallos y errores del sistema, útiles para diagnosticar problemas críticos.
    * Cloud Log contiene registros de interacciones y actividades relacionadas con los servicios GoodCloud integrados en el router.
    * Nginx Log contiene registros del servidor web Nginx, si se utiliza en el router, que detallan el tráfico web y las operaciones del servidor.

    Además, la página incluye un botón Export Log, que le permite exportar todos los registros recopilados para su análisis por parte del soporte técnico. Esta función es muy valiosa para diagnosticar problemas complejos y obtener asistencia profesional.

    Consulte [Log](../../interface_guide/log.md) para obtener más información.

=== "Advanced Settings"

    La página Advanced Settings ofrece acceso a opciones de configuración avanzada a través de la interfaz OpenWrt LuCI, lo que permite a los usuarios con experiencia ajustar con precisión la configuración y las funciones del router más allá de las opciones básicas de la interfaz. Esto incluye configuraciones detalladas de red, ajustes del firewall y otras personalizaciones avanzadas del sistema. Para obtener más información, consulte [Advanced Settings](../../interface_guide/advanced_settings.md).
