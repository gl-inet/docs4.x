# Guía del usuario de HaLowLink 2 {#halowlink-2-user-guide}

## Descripción del producto {#product-overview}

HaLowLink 2 es un router Wi-Fi HaLow de largo alcance diseñado para conectar dispositivos IoT en viviendas, granjas, almacenes y edificios independientes. Basado en IEEE 802.11ah, Wi-Fi HaLow funciona en la banda inferior a 1 GHz para ofrecer mayor alcance y mejor penetración a través de paredes y otros obstáculos que el Wi-Fi convencional de frecuencias más altas. HaLowLink 2 combina Wi-Fi HaLow con Wi-Fi de 2.4 GHz y conectividad Ethernet WAN/LAN. Utilícelo para conectar dispositivos compatibles con HaLow o empareje dos unidades para ampliar su red a dispositivos Wi-Fi convencionales y dispositivos cableados en una ubicación remota.

![Descripción de HaLowLink 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## Cómo configurar HaLowLink 2 {#how-to-set-up-halowlink-2}

### 1. Instale la antena {#1-install-the-antenna}

1. Conecte la antena HaLow al conector de antena del router.
2. Coloque el router en su soporte y mantenga la antena en posición vertical.
3. Encienda el router con un adaptador de alimentación de 5V/2A y espere a que se inicie.

![Instalar la antena](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Conecte su dispositivo {#2-connect-your-device}

Conecte su dispositivo, por ejemplo un ordenador o un smartphone, al HaLowLink 2 que esté configurando mediante uno de los siguientes métodos.

- **Ethernet:** Conecte su dispositivo al puerto **LAN** del router mediante un cable Ethernet.
- **Wi-Fi:** En su dispositivo, vaya a Settings -> WLAN y busque el nombre de la red Wi-Fi de HaLowLink 2 (**SSID**) en la lista de redes disponibles. Introduzca la **Wi-Fi Key** para conectarse. El nombre de red y la contraseña predeterminados están impresos en la etiqueta inferior de HaLowLink 2.

!!! Tip

    Los teléfonos y portátiles convencionales se conectan a HaLowLink 2 a través de su Wi-Fi de 2.4 GHz o su puerto LAN. Para conectarse a su red Wi-Fi HaLow Sub-1 GHz, se necesita un dispositivo compatible con HaLow.

### 3. Inicie sesión en el panel de administración web {#3-log-in-to-web-admin-panel}

Abra un navegador web en el dispositivo conectado e introduzca [http://192.168.8.1](http://192.168.8.1) en la barra de direcciones. Siga las instrucciones en pantalla para establecer una contraseña de administrador, configurar sus redes Wi-Fi y completar la configuración inicial.

![Inicio de sesión web 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Establezca su contraseña de administrador)</small>

![Inicio de sesión web 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Configure sus redes Wi-Fi)</small>

### 4. Configure el acceso a Internet del router {#4-router-internet-setup}

Conecte su router HaLowLink 2 a Internet mediante Ethernet o Repeater. Si desea utilizar la función Multi-WAN para la conmutación por error o el equilibrio de carga del acceso a Internet, configure tanto la conexión Ethernet como la conexión Repeater.

=== "Ethernet"

    1. Conecte el puerto **WAN** de HaLowLink 2 a un módem o un router de la red superior mediante un cable Ethernet.
    2. Si la conexión está activa, el indicador LED de estado de la unidad HaLowLink 2 se ilumina en verde fijo.
    3. Inicie sesión en el panel de administración web de HaLowLink 2 y vaya a **INTERNET** -> sección **Ethernet**. Si la conexión está activa, se mostrarán aquí los detalles de Ethernet, como la dirección IP y la puerta de enlace.

=== "Repeater"

    1. Inicie sesión en el panel de administración web de HaLowLink 2 y vaya a **INTERNET** -> sección **Repeater**.
    2. Haga clic en **Connect** para buscar redes Wi-Fi cercanas.
    3. Seleccione la red Wi-Fi de su router de la red superior en la lista de redes disponibles, introduzca la contraseña correcta y conéctese.
    4. Si la conexión está activa, el indicador LED de estado de la unidad HaLowLink 2 se ilumina en verde fijo y se muestran los detalles de Repeater, como la dirección IP y la puerta de enlace, en la página INTERNET.

### 5. Conecte dispositivos a HaLowLink 2 {#5-connect-to-halowlink-2}

Conecte su cámara, sensor, ordenador u otro dispositivo a HaLowLink 2 mediante un **cable Ethernet**, **Wi-Fi de 2.4 GHz** o **Wi-Fi HaLow Sub-1 GHz**.

Compruebe que los dispositivos conectados puedan acceder a la red. Si el enlace HaLow es débil o inestable, acerque el dispositivo y mantenga los equipos alejados de obstáculos grandes y armarios metálicos.

*El alcance de Wi-Fi HaLow puede llegar hasta 1 km (0.6 millas), dependiendo de los obstáculos, las interferencias y el entorno de instalación.*

## Ampliar la cobertura con una sola unidad {#using-a-single-unit-to-extend-coverage}

Si su router principal no admite Wi-Fi Sub-1 GHz, su alcance puede ser insuficiente para llegar a dispositivos IoT lejanos. Añada un router HaLowLink 2 para ampliar la cobertura a largas distancias mediante su radio Sub-1 GHz (HaLow), que alcanza hasta 1 km (0.6 millas), y mantener conectados cámaras remotas, sensores y otros dispositivos inteligentes.

![Topología 1](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

Como se muestra arriba, **HaLowLink 2** `192.168.20.0/24` se conecta al router principal **GL-BE9300 Flint 3** `192.168.8.0/24` de la red superior mediante un cable Ethernet o Wi-Fi, es decir, configurándolo como repetidor. Así, dispositivos como cámaras y sensores pueden seguir conectándose a Wi-Fi mediante 2.4 GHz o Sub-1 GHz, incluso si están lejos.

## Cubrir mayores distancias con dos unidades {#using-two-units-for-further-distance}

Si sus cámaras, sensores y otros dispositivos IoT se encuentran demasiado lejos de su edificio principal, puede instalar un par de unidades HaLowLink 2. La unidad principal se conecta a Internet mediante Ethernet, mientras que la unidad remota se enlaza con ella mediante una conexión Wi-Fi Sub-1 GHz (HaLow) de largo alcance, de hasta 1 km*, y proporciona Wi-Fi de 2.4 GHz en la ubicación remota.

![Topología 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*El alcance de Wi-Fi HaLow puede llegar hasta 1 km (0.6 millas), dependiendo de los obstáculos, las interferencias y el entorno de instalación.*

!!! note "Compruebe que no haya conflictos de subred"

    Cuando utilice dos unidades HaLowLink 2, asegúrese de que el router de la red superior, si lo hay, la unidad principal HaLowLink 2 y la unidad remota HaLowLink 2 utilicen subredes LAN distintas. Si una unidad informa de un conflicto, abra **NETWORK** -> **Subnet** en esa unidad, haga clic en **Edit** en **Main Network** y cambie **Router IP Address** a una subred que no esté en uso.

    Por ejemplo, cambie la IP predeterminada `192.168.8.1` a `192.168.20.1` solo si ningún otro router de esta configuración utiliza ya la subred `192.168.20.0/24`. Aplique el cambio, vuelva a conectar su dispositivo e inicie sesión en la nueva dirección. Utilice esa dirección en los siguientes pasos de configuración.

## Acceso local a cámaras {#local-camera-access}

Esta sección describe cómo acceder a una cámara conectada al router HaLowLink 2 desde un NVR o un PC de la LAN del router principal. Elija uno de los siguientes métodos.

![Topología 3](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Antes de empezar {#before-you-begin}

- Inicie sesión tanto en el router principal como en el router HaLowLink 2.
- Anote la dirección IP WAN que el router principal haya asignado a HaLowLink 2. Puede necesitarla más adelante durante la configuración.
- Anote la dirección MAC y la dirección IP actual de la cámara.
- Confirme qué puertos utiliza la cámara. La siguiente tabla muestra los más habituales.

    | Puerto | Protocolo | Finalidad |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | Transmisión de vídeo RTSP |
    | 80 / 8080 | TCP | Control HTTP / ONVIF |
    | 8000 | TCP | Transmisión del fabricante (depende del modelo) |
    | 3702 | UDP | ONVIF WS-Discovery (multicast `239.255.255.250`) |

### Método 1. Modo Access Point {#method-1-access-point-mode}

En esta configuración, el router HaLowLink 2 funciona como punto de acceso con sus funciones NAT y DHCP desactivadas, y el router principal realiza NAT y actúa como servidor DHCP. Todos los dispositivos conectados al router principal y a HaLowLink 2 reciben direcciones del router principal y comparten una sola subred.

**Nota**: Al cambiar al modo Access Point, el panel de administración web de HaLowLink 2 dejará de estar disponible a través de su dirección IP LAN original. Deberá iniciar sesión en el router de la red superior para averiguar qué dirección IP le ha asignado a HaLowLink 2 y utilizarla para acceder a su panel de administración web. Si no tiene acceso al router de la red superior, mantenga pulsado el botón Reset de HaLowLink 2 durante **4 segundos** para volver al modo Router predeterminado.

Siga estos pasos para configurar HaLowLink 2 como punto de acceso.

1. Conecte un puerto LAN del router principal al puerto WAN de HaLowLink 2 mediante un cable Ethernet. Deje sin conectar el puerto LAN del router HaLow.

2. Inicie sesión en el panel de administración web de HaLowLink 2 y vaya a **NETWORK** -> **Network Mode**. Seleccione el modo **Access Point** y haga clic en **Apply**.

3. Inicie sesión en el router principal y cree una reserva DHCP para la cámara remota. Asígnele una dirección IP estática de la subred principal, como `192.168.8.100`, para evitar cambios de IP al reiniciar el router o la cámara.

4. Añada la cámara al NVR, ya sea automáticamente mediante detección o manualmente por su dirección IP.

**Nota:** Este método conserva la detección automática ONVIF y mDNS, ya que todos los dispositivos permanecen en el mismo dominio de difusión.

### Método 2. Doble NAT con reenvío de puertos {#method-2-double-nat-with-port-forwarding}

Utilice este método si desea mantener la subred independiente de HaLowLink 2, por ejemplo para aislar el tráfico de difusión.

Tanto HaLowLink 2 como el router principal conservan sus funciones NAT y DHCP, lo que da lugar a doble NAT en esta configuración de red.

1. Conecte un puerto LAN del router principal al puerto WAN de HaLowLink 2 mediante un cable Ethernet. Deje sin conectar el puerto LAN del router HaLow.

    Si prefiere un enlace Wi-Fi entre el router principal y HaLowLink 2, configure HaLowLink 2 como repetidor.

2. Inicie sesión en el panel de administración web de HaLowLink 2 y vaya a **NETWORK** -> **Subnet**. Haga clic en **Edit** en **Main Network** y busque **Address Reservation**.

3. Cree una reserva DHCP para la cámara y asígnele una dirección IP estática, como `192.168.20.100`, para evitar cambios de IP al reiniciar el router o la cámara.

4. Abra **SECURITY** -> **Port Forwarding**. Cree reglas de reenvío de puertos para cada puerto que necesite el NVR.

    Por ejemplo, reenvíe `HaLowLink 2's WAN IP:554` a `Camera's IP:554`. Repita el proceso para los puertos HTTP, ONVIF y de transmisión del fabricante. No reenvíe los puertos de la cámara a Internet.

5. En el NVR, añada la cámara manualmente utilizando la dirección reenviada, por ejemplo `rtsp://HaLowLink 2's WAN IP:554/...`.

### Verifique la conexión {#verify-connection}

Si utiliza el método 1, ejecute `ping <camera-ip>` desde el NVR o el PC conectado al router principal.

Si utiliza el método 2, pruebe el puerto RTSP reenviado desde el NVR o el PC conectado al router principal, por ejemplo con `nc -vz <halowlink2-wan-ip> 554`. Abra la URL RTSP reenviada en VLC para confirmar que se reproduce el vídeo.

## Internet {#internet}

Las siguientes secciones describen cada menú de la barra de navegación izquierda del panel de administración web de HaLowLink 2.

En el menú lateral izquierdo del panel de administración web, vaya a **INTERNET**.

Esta página muestra el estado de la conexión a Internet del router, el estado de Wi-Fi y el número de dispositivos conectados. También permite configurar dos conexiones a Internet: Ethernet y Repeater. Puede utilizar Setup Wizard para guiarle en la configuración del acceso a Internet. Para obtener más información, consulte [Internet](../../interface_guide/internet.md).

## Wireless {#wireless}

En el menú lateral izquierdo del panel de administración web, vaya a **WIRELESS**.

La página Wireless permite configurar distintas redes Wi-Fi, incluidas Main network, HaLow network (Sub-1 GHz), Guest network e IoT network. Las bandas Wi-Fi compatibles varían según el modelo. Para obtener más información, consulte [Wireless](../../interface_guide/wireless.md).

## Clientes {#clients}

En el menú lateral izquierdo del panel de administración web, vaya a **CLIENTS**.

La página Clients muestra información sobre los dispositivos conectados. Para cada cliente, muestra el nombre, las direcciones IP y MAC, las velocidades de descarga y subida y el tráfico total, y permite bloquear al cliente o realizar otras acciones. Para obtener más información, consulte [Clients](../../interface_guide/clients.md).

## Servicios en la nube {#cloud-services}

En el menú lateral izquierdo del panel de administración web, vaya a **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account permite conectar y gestionar sus dispositivos y servicios en la nube. Puede acceder de forma integrada a GoodCloud y a la glinet App, con una experiencia segura y mejorada. Así puede gestionar su red de forma más cómoda desde cualquier lugar y en cualquier momento. Para obtener más información, consulte [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} proporciona una forma sencilla de acceder de forma remota a los routers GL.iNet y gestionarlos. Para obtener más información, consulte [GoodCloud](../../interface_guide/cloud.md).

## VPN {#vpn}

En el menú lateral izquierdo del panel de administración web, vaya a **VPN**.

Una VPN (red privada virtual) crea un túnel seguro y cifrado entre su dispositivo y el servidor VPN. Proporciona una capa adicional de privacidad y seguridad al cliente VPN y permite acceder a una red remota del lado del servidor VPN.

Haga clic en las siguientes pestañas para conocer las funciones VPN de los routers GL.iNet.

=== "VPN Dashboard"

    El panel VPN Dashboard muestra detalles de la conexión VPN, como las reglas de enrutamiento, el servidor conectado, las estadísticas de tráfico, la IP virtual del cliente y el registro de conexión, y permite configurar ajustes avanzados como el Kill Switch de la VPN, el enmascaramiento de IP y la MTU. Para obtener más información, consulte [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    La página VPN Client Profile simplifica la gestión de las conexiones del cliente VPN. Permite iniciar sesión en algunos servicios VPN integrados y descargar fácilmente sus perfiles para establecer la conexión VPN, o cargar manualmente los archivos de configuración exportados del sitio web de otro proveedor VPN. Para obtener más información, consulte [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Para configurar el router como cliente OpenVPN, consulte [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Para configurar el router como cliente WireGuard, consulte [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN es un protocolo VPN de código abierto que utiliza técnicas de red privada virtual para establecer conexiones seguras de sitio a sitio o de punto a punto.

    HaLowLink 2, al igual que otros routers GL.iNet, admite el protocolo OpenVPN y puede configurarse como servidor OpenVPN. Para obtener más información, consulte [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® es una VPN sencilla, rápida y moderna que utiliza criptografía de última generación. Su objetivo es ser más rápida, sencilla, ligera y útil que IPSec, evitando su complejidad.

    HaLowLink 2, al igual que otros routers GL.iNet, admite el protocolo WireGuard y puede configurarse como servidor WireGuard. Para obtener más información, consulte [WireGuard Server](../../interface_guide/wireguard_server.md).

## Red {#network}

En el menú lateral izquierdo del panel de administración web, vaya a **NETWORK**.

=== "Multi-WAN"

    Multi-WAN permite configurar las conexiones a Internet Ethernet y Repeater. En el modo Failover, si falla la conexión activa, el router cambia automáticamente a la otra conexión disponible. Para obtener más información, consulte [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    La página Subnet permite configurar y gestionar de forma centralizada Main Network, Guest Network, IoT Network y las redes VLAN personalizadas. Puede crear y gestionar varias subredes para aislar distintos tipos de dispositivos o tráfico. Para obtener más información, consulte [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    La página Ethernet Port muestra todas las interfaces del router. Puede consultar el estado de conexión de cada interfaz, gestionar las funciones de los puertos Ethernet (WAN o LAN) y ver detalles de los puertos, como la dirección MAC, la velocidad negociada y el estado actual del enlace. También puede asignar interfaces físicas a cualquiera de las subredes que haya creado. Para obtener más información, consulte [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "DNS"

    La página DNS permite establecer servidores DNS personalizados, activar la protección contra ataques de reenlace DNS, anular la configuración DNS de todos los clientes y permitir que el DNS personalizado anule el DNS de la VPN. Puede utilizar servidores DNS obtenidos automáticamente de los dispositivos de la red superior o especificar manualmente servidores DNS personalizados. Para obtener más información, consulte [DNS](../../interface_guide/dns.md).

<br>

=== "IPv6"

    IPv6, o Protocolo de Internet versión 6, es la versión más reciente del Protocolo de Internet diseñada para sustituir a IPv4. Proporciona un espacio de direcciones mucho mayor, lo que permite un número prácticamente ilimitado de direcciones IP únicas, esencial para dar cabida al creciente número de dispositivos conectados a Internet. Para obtener más información, consulte [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping es una técnica de optimización de red utilizada en switches Ethernet para gestionar y controlar el tráfico multicast. Para obtener más información, consulte [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    El modo de red determina cómo se conecta un dispositivo a una red y cómo se comunica con otros dispositivos. Para obtener más información, consulte [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    La aceleración de red puede reducir la carga de la CPU y acelerar el reenvío de paquetes de tráfico. Para obtener más información, consulte [Network Acceleration](../../interface_guide/network_acceleration.md).

## Control de flujo {#flow-control}

En el menú lateral izquierdo del panel de administración web, vaya a **FLOW CONTROL**. Aquí puede activar Parental Control.

Permite establecer horarios de bloqueo del acceso a Internet para los dispositivos que utilizan habitualmente sus hijos, por ejemplo smartphones y tabletas, así como bloquear aplicaciones y sitios web inapropiados, para proteger la calidad de su sueño y su entorno en línea. Para obtener más información, consulte [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Seguridad {#security}

En el menú lateral izquierdo del panel de administración web, vaya a **SECURITY**.

=== "Port Forwarding"

    El reenvío de puertos permite que servidores y dispositivos remotos de Internet accedan a dispositivos de una red privada. Para obtener más información, consulte [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Admin Access permite configurar distintos ajustes de seguridad para proteger su red y su router frente a accesos no autorizados. Esta página incluye las siguientes opciones:

    * Local Access Control: gestionar y restringir el acceso a la interfaz del router desde dispositivos conectados a la red local.
    * Remote Access Control: configurar y restringir el acceso a la interfaz del router desde ubicaciones remotas a través de Internet, reforzando la seguridad frente a amenazas externas.
    * Open Ports on Router: controlar qué puertos están abiertos en el router, limitando posibles vulnerabilidades y accesos no autorizados.

    Consulte [Admin Access](../../interface_guide/admin_access.md) para obtener más información.

=== "NAT Mode"

    La página NAT Mode permite activar o desactivar las funciones Full Cone NAT y SIP ALG. Para obtener más información, consulte [NAT Mode](../../interface_guide/nat_settings.md).

## Aplicaciones {#applications}

En el menú lateral izquierdo del panel de administración web, vaya a **APPLICATIONS**.

=== "Plug-ins"

    Un complemento es un componente de software que añade funciones o capacidades específicas a un programa existente, lo que permite personalizarlo y ampliar sus capacidades. Para obtener más información, consulte [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) detecta y actualiza automáticamente en tiempo real la dirección IP asociada a un dominio. Asigna un nombre de dominio a la dirección IP pública dinámica de su router, de modo que pueda acceder a su red de forma remota sin necesidad de una dirección IP estática. Para obtener más información, consulte [Dynamic DNS](../../interface_guide/ddns.md).

## Sistema {#system}

En el menú lateral izquierdo del panel de administración web, vaya a **SYSTEM**.

=== "Overview"

    La página Overview ofrece una visión general completa del estado actual del router y de sus métricas de rendimiento. En esta página puede ver:

    * CPU Average Load: supervise la carga media de la CPU del router para evaluar el rendimiento e identificar posibles cuellos de botella.
    * Memory Usage: compruebe cuánta memoria del router está en uso para facilitar la gestión de recursos.
    * LED Control: active o desactive las luces LED del router para personalizar los indicadores visuales del dispositivo.
    * Flash Usage: consulte el uso del almacenamiento flash del router para asegurarse de que haya espacio suficiente para el firmware y los datos de configuración.
    * Device Info: acceda a información detallada del sistema del router, como el tiempo de actividad, el nombre del host, el modelo, la arquitectura, la versión de OpenWrt, la versión del kernel, el ID del dispositivo, la MAC del dispositivo y el S/N del dispositivo.
    * External Storage: compruebe el estado de los dispositivos de almacenamiento externo conectados al router, como unidades USB o tarjetas TF.

    Estas funciones proporcionan información y controles esenciales para gestionar y supervisar el funcionamiento del router de forma eficaz. Para obtener más información, consulte [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La página Admin Password permite gestionar la contraseña de la interfaz de administración del router para garantizar que solo los usuarios autorizados puedan modificar la configuración. Para obtener más información, consulte [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La página Upgrade se utiliza para actualizar el firmware del router a la versión más reciente, con mejoras de rendimiento, seguridad y nuevas funciones. Esta página ofrece dos opciones de actualización:

    * Firmware Online Upgrade: comprueba automáticamente en el servidor del fabricante si existe una versión más reciente del firmware. Puede instalarla si está disponible en línea.
    * Firmware Local Upgrade: permite cargar manualmente un archivo de firmware desde el ordenador para actualizar el router, lo que le da control sobre la versión y el momento de la actualización.

    Estas opciones permiten mantener el router actualizado con las mejoras y correcciones más recientes. Para obtener más información, consulte [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    La página Scheduled Tasks permite automatizar distintas funciones del router según una programación predefinida para mejorar la comodidad y la eficiencia. Entre las funciones principales de esta página se incluyen:

    * LED Display Schedule: establezca un horario para encender o apagar automáticamente las luces LED del router y reducir la contaminación lumínica en determinados momentos.
    * Schedule Reboot: configure el router para que se reinicie automáticamente a intervalos específicos, lo que ayuda a mantener un rendimiento y una estabilidad óptimos.
    * Wi-Fi Status Schedule: establezca un horario para controlar el Wi-Fi de 2.4GHz y gestionar mejor la disponibilidad de la red y el consumo energético.

    Estas opciones de programación proporcionan un mayor control sobre el funcionamiento del router para adaptarlo a sus necesidades y preferencias. Para obtener más información, consulte [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    La página Time Zone permite establecer la zona horaria correcta del router para que todas las tareas programadas, los registros y los eventos del sistema tengan marcas de tiempo precisas según su hora local. Este ajuste es fundamental para mantener registros exactos y para el correcto funcionamiento de las configuraciones basadas en el tiempo. Para obtener más información, consulte [Time Zone](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    La página Reset Firmware permite restablecer la versión actual del firmware del router a sus ajustes predeterminados, eliminando todas las configuraciones personalizadas. Este proceso restaura el router a la configuración predeterminada de la versión del firmware instalada actualmente. Puede resultar útil para solucionar problemas persistentes o para empezar de nuevo con la configuración predeterminada del firmware actual. Para obtener más información, consulte [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La página Log proporciona acceso a distintos registros de las actividades y eventos del router para facilitar la resolución de problemas y la supervisión del rendimiento. Esta página incluye:

    * System Log: registros detallados de eventos y actividades del sistema.
    * Kernel Log: registros relacionados con las operaciones y los eventos del kernel.
    * Crash Log: registros de fallos del sistema y errores, útiles para diagnosticar problemas críticos.
    * Cloud Log: registros de interacciones y actividades relacionadas con los servicios GoodCloud integrados en el router.
    * Nginx Log: registros del servidor web Nginx, si lo utiliza el router, con detalles del tráfico web y las operaciones del servidor.

    Además, la página incluye un botón Export Log que permite exportar todos los registros recopilados para que el soporte técnico los analice. Esta función ayuda a diagnosticar problemas complejos y obtener asistencia profesional. Para obtener más información, consulte [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    La página Advanced Settings proporciona acceso a opciones de configuración avanzadas mediante la interfaz OpenWrt LuCI, lo que permite a los usuarios experimentados ajustar la configuración y las funciones del router más allá de las opciones de la interfaz básica. Incluye configuraciones detalladas de red, ajustes del firewall y otras personalizaciones avanzadas del sistema. Para obtener más información, consulte [Advanced Settings](../../interface_guide/advanced_settings.md).
