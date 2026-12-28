# Guía del usuario de Slate 7 Pro (GL-BE10000) {#slate-7-pro-gl-be10000-user-guide}

## Descripción general del producto {#product-overview}

Slate 7 Pro (GL-BE10000) es un router de viaje portátil tribanda con Wi-Fi 7. Como versión mejorada de Slate 7 (GL-BE3600), incorpora una pantalla táctil más grande en la parte superior y está equipado con 1 GB de RAM DDR4 y 512 MB de almacenamiento flash NAND para un rendimiento estable y compatibilidad con complementos. Ofrece velocidades VPN de hasta 1100 Mbps con WireGuard® y 1000 Mbps con OpenVPN-DCO. Con 2 puertos Ethernet 2.5G (1 WAN + 1 LAN), 1 puerto USB-C 3.0 y compatibilidad con alimentación PD, proporciona una conectividad sólida y gran comodidad para viajes y uso móvil.

![gl-be10000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/hardware/be10000_interface.png){class="glboxshadow"}

## Contenido del paquete {#package-contents}

El paquete incluye:

- 1 x Slate 7 Pro (GL-BE10000)
- 1 x Manual del usuario
- 1 x Tarjeta de agradecimiento
- 1 x Cable Ethernet
- 1 x Cable de alimentación
- 1 x Adaptador de corriente
- 4 x Convertidores (enchufes US, EU, UK y AU)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/unboxing.png){class="glboxshadow"}

Vea a continuación el vídeo de unboxing de Slate 7 Pro.

<iframe width="560" height="315" src="https://www.youtube.com/embed/zNxb5gl2tfg" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Pantalla táctil {#touchscreen}

| Pantalla | Descripción |
| :------- | :---------- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/power_on.png){width="500"} | Inicio |
| ![set admin password](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_admin.png){width="400"} | Establecer contraseña de administrador |
| ![set Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_wifi.png){width="400"} | Configurar Wi-Fi |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/home.png){width="400"} | Pantalla de inicio<br>**Izquierda**: hora del sistema, velocidad de red y accesos directos a Wi-Fi, Clients, VPN y otras funciones.<br>**Derecha**: cuatro modos de conexión: Ethernet, Repeater, Tethering y Cellular |
| ![internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/internet.png){width="400"} | Estado de red<br>**Azul**: activo / conectado a Internet<br>**Amarillo**: conectando / fallo de red<br>**Blanco**: conexión inactiva |

## Cómo configurar Slate 7 Pro {#how-to-set-up-slate-7-pro}

### 1. Encender {#1-power-on}

Monte las dos piezas del adaptador de corriente. Conéctelo al router y enchúfelo a una toma de corriente. Se iniciará automáticamente.

### 2. Conectar un dispositivo {#2-connect-device}

Conecte un dispositivo (por ejemplo, ordenador, portátil o smartphone) al router mediante Wi-Fi o Ethernet.

- Ethernet

    Conecte el dispositivo al puerto LAN del router con un cable Ethernet.

- Wi-Fi

    En su dispositivo, localice el nombre de la red Wi-Fi del router en la lista de redes disponibles e introduzca la contraseña para unirse a la red. Puede encontrar el nombre de red (SSID) y la contraseña predeterminados impresos en la etiqueta del router.

### 3. Inicie sesión en el panel de administración web {#3-log-in-to-web-admin-panel}

Abra un navegador web, introduzca `192.168.8.1` en la barra de direcciones e inicie sesión. Elija un idioma y establezca su contraseña de administrador; después haga clic en **Apply**.

### 4. Configuración de Internet {#4-internet-setup}

Configure Slate 7 Pro mediante uno de los métodos de conexión a Internet compatibles: Ethernet, Repeater, Tethering y Cellular. Si desea utilizar la función [Multi-WAN](../../interface_guide/multi-wan.md), configure más de una conexión a Internet.
=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_ethernet.jpg){class="glboxshadow"}

    1. Conecte el puerto WAN de Slate 7 Pro a un dispositivo ascendente, por ejemplo un módem del ISP, un switch de red o una toma Ethernet de pared, mediante un cable Ethernet.
    2. Slate 7 Pro intentará obtener automáticamente los parámetros de red, como la dirección IP, la puerta de enlace y el servidor DNS, para establecer una conexión Ethernet.
    3. Cuando se conecte correctamente a Internet, la sección Ethernet de la pantalla de inicio se pondrá azul (activa). Puede tocar Ethernet en la pantalla táctil o iniciar sesión en el panel de administración web para comprobar los detalles de la conexión.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_repeater.jpg){class="glboxshadow"}

    1. Toque **Repeater** en la pantalla táctil. Empezará a buscar redes Wi-Fi disponibles.
    2. Seleccione la red Wi-Fi que desea ampliar con Slate 7 Pro.
    3. Introduzca la contraseña y toque **Apply**.
    4. Cuando se conecte correctamente a Internet, la sección Repeater de la pantalla de inicio se pondrá azul (activa). Puede tocar Repeater en la pantalla táctil o iniciar sesión en el panel de administración web para comprobar los detalles de la conexión.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_tethering.jpg){class="glboxshadow"}

    1. Conecte su dispositivo móvil, por ejemplo un smartphone o un dongle USB, al puerto USB del router mediante un cable USB.
    2. En su dispositivo móvil, vaya a Settings y active **USB Tethering** o **Personal Hotspot**. Si usa iPhone, pulse **Trust This Device** si se lo solicita.
    3. En la pantalla táctil de Slate 7 Pro, seleccione **Tethering** y pulse **Connect**. El router se conectará a su dispositivo.
    4. Cuando se conecte correctamente a Internet, la sección Tethering de la pantalla de inicio se pondrá azul (activa). Puede tocar Tethering en la pantalla táctil o iniciar sesión en el panel de administración web para comprobar los detalles de la conexión.

    **Nota**: Si la conexión falla, asegúrese de utilizar un adaptador USB PD compatible con 9V/3A o 12V/2.5A, ya que una alimentación insuficiente puede impedir que el puerto USB suministre energía correctamente al dispositivo conectado. A continuación, repita los pasos anteriores o inicie sesión en el panel de administración web para comprobar el estado de la conexión Tethering.

=== "Cellular"

    ![cellular connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_cellular.jpg){class="glboxshadow"}

    1. Conecte un módem USB celular al puerto USB de Slate 7 Pro. Esto resulta útil para compartir Internet desde un módem USB con todos los dispositivos conectados.
    2. Cuando se conecte correctamente a Internet, la sección Cellular de la pantalla de inicio se pondrá azul (activa). Puede tocar Cellular en la pantalla táctil o iniciar sesión en el panel de administración web para comprobar los detalles de la conexión.

---

Las siguientes secciones describen cada menú de la barra de navegación izquierda del panel de administración web de Slate 7 Pro.

## Internet {#internet}

En el menú lateral izquierdo del panel de administración web, vaya a **INTERNET**.

Esta página muestra el estado de la conexión a Internet del router, el estado de Wi-Fi y el número de dispositivos conectados. También permite configurar hasta cuatro métodos de acceso a Internet: Ethernet, Repeater, Tethering y Cellular, según el modelo de router. Puede utilizar Setup Wizard para guiarle en la configuración del acceso a Internet. Consulte [Internet](../../interface_guide/internet.md) para obtener más información.

## Wireless {#wireless}

En el menú lateral izquierdo del panel de administración web, vaya a **WIRELESS**.

La página Wireless le permite configurar ajustes para las redes Wi-Fi de 6 GHz, 5 GHz y 2,4 GHz, incluyendo activar el Wi-Fi, ajustar la potencia TX, definir el nombre de la red Wi-Fi (SSID), activar el BSSID aleatorio, seleccionar el modo de seguridad Wi-Fi y la contraseña, configurar la visibilidad del SSID y elegir el modo Wi-Fi, el ancho de banda y el canal.

Además, Slate 7 Pro admite Wi-Fi MLO, es decir, Multi-Link Operation, combinando varias redes inalámbricas al mismo tiempo para lograr mayor ancho de banda y conexiones más fiables. Consulte [Wireless](../../interface_guide/wireless.md) para obtener más información.

## Clients {#clients}

En el menú lateral izquierdo del panel de administración web, vaya a **CLIENTS**.

La página Clients muestra información sobre los dispositivos conectados. Para cada cliente, muestra el nombre, las direcciones IP y MAC, las velocidades de descarga y carga, el tráfico total, y ofrece la posibilidad de bloquear el cliente o realizar otras acciones. Consulte [Clients](../../interface_guide/clients.md) para obtener más información.

## Servicios en la nube {#cloud-services}

En el menú lateral izquierdo del panel de administración web, vaya a **CLOUD SERVICES**.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} proporciona una forma sencilla de acceder de forma remota a los routers GL.iNet y gestionarlos. Consulte [GoodCloud](../../interface_guide/cloud.md) para obtener más información.

=== "AstroWarp"

    AstroWarp es una función de red avanzada integrada en los routers GL.iNet. Permite acceder de forma remota y sin interrupciones a su red doméstica sin necesidad de registrarse ni iniciar sesión. Gracias al protocolo AmneziaWG con ofuscación de tráfico integrada, mantiene la conexión estable y segura, por lo que resulta ideal para un acceso remoto fiable desde cualquier lugar. Los usuarios pueden configurar una red AstroWarp directamente desde el panel de administración del router GL.iNet. Solo tiene que emparejar sus routers con un código de acceso y podrá conectar de forma segura su router de viaje a su red doméstica en cuestión de segundos. Consulte [AstroWarp](../../interface_guide/astrowarp.md) para obtener más información.

## VPN {#vpn}

En el menú lateral izquierdo del panel de administración web, vaya a **VPN**.

Una VPN (red privada virtual) crea un túnel seguro y cifrado entre su dispositivo y el servidor VPN. Proporciona una capa adicional de privacidad y seguridad para el cliente VPN y permite acceder a una red remota del lado del servidor VPN.

OpenVPN es un protocolo VPN de código abierto que utiliza técnicas de redes privadas virtuales para establecer conexiones seguras de sitio a sitio o punto a punto.

WireGuard® es una VPN sencilla, rápida y moderna que utiliza criptografía de última generación. Su objetivo es ser más rápida, sencilla, ligera y útil que IPSec, evitando complicaciones.

Haga clic en las siguientes pestañas para conocer las funciones VPN de los routers GL.iNet.

=== "VPN Dashboard"

    VPN Dashboard muestra detalles de la conexión VPN, como las reglas de enrutamiento, el servidor conectado, las estadísticas de tráfico, la IP virtual del cliente y el registro de conexión, y permite configurar ajustes avanzados como el interruptor de corte de la VPN, el enmascaramiento de IP y la MTU. Consulte [VPN Dashboard](../../interface_guide/vpn_dashboard.md) para obtener más información.

=== "OpenVPN Client"

    La página OpenVPN Client permite iniciar sesión en el servicio VPN integrado NordVPN y descargar fácilmente sus perfiles para establecer una conexión VPN. Si está suscrito a otros servicios VPN, también puede cargar manualmente sus archivos de configuración. Consulte [OpenVPN Client](../../interface_guide/openvpn_client.md) para obtener más información.

=== "OpenVPN Server"

    La página OpenVPN Server permite configurar el router como servidor OpenVPN. Si desea cambiar parámetros como la IP del túnel, el protocolo de transmisión, el puerto de escucha o el método de autenticación, puede hacerlo directamente en esta página antes de exportar el archivo de configuración que utilizará el cliente para conectarse. Consulte [OpenVPN Server](../../interface_guide/openvpn_server.md) para obtener más información.

=== "WireGuard Client"

    La página WireGuard Client permite iniciar sesión en algunos servicios VPN integrados y descargar fácilmente sus perfiles para establecer una conexión VPN. Si está suscrito a otros servicios VPN, también puede cargar manualmente sus archivos de configuración. Consulte [WireGuard Client](../../interface_guide/wireguard_client.md) para obtener más información.

=== "WireGuard Server"

    La página WireGuard Server permite configurar el router como servidor WireGuard. Si desea cambiar parámetros como Tunnel IP, Listen Port o PrivateKey&PublicKey, puede hacerlo directamente en esta página antes de exportar el archivo de configuración que utilizará el cliente para conectarse. Consulte [WireGuard Server](../../interface_guide/wireguard_server.md) para obtener más información.

## Network {#network}

En el menú lateral izquierdo del panel de administración web, vaya a **NETWORK**.

=== "Multi-WAN"

    Multi-WAN es una función de red que le permite configurar el router con varias conexiones a Internet, por ejemplo cellular, repeater y ethernet, al mismo tiempo. Si falla la conexión a Internet actual, el router cambiará automáticamente a otra conexión. Esto garantiza un acceso a Internet fluido e ininterrumpido. Consulte [Multi-WAN](../../interface_guide/multi-wan.md) para obtener más información.

=== "LAN"

    LAN, o Local Area Network, es una red que conecta ordenadores y dispositivos dentro de un área geográfica limitada, como una vivienda u oficina. Permite transferencias de datos de alta velocidad y compartir recursos, lo que hace posible que los dispositivos se comuniquen entre sí de forma eficiente. Consulte [LAN](../../interface_guide/lan.md) para obtener más información.

=== "Guest Network"

    Le permite establecer una subred dentro de los rangos de direcciones privadas IPv4 192.168.0.0/16, 172.16.0.0/12 o 10.0.0.0/8, especificar las direcciones IP de puerta de enlace y máscara de red, y configurar ajustes de seguridad como el aislamiento AP para la red de invitados. Consulte [Guest Network](../../interface_guide/guest_network.md) para obtener más información.

<br>

=== "DNS"

    La página DNS le permite establecer servidores DNS personalizados, activar la protección contra ataques de reenlace DNS, anular la configuración DNS de todos los clientes y permitir que el DNS personalizado anule el DNS de la VPN. Puede utilizar servidores DNS obtenidos automáticamente de los dispositivos de la red superior o especificar manualmente servidores DNS personalizados. Consulte [DNS](../../interface_guide/dns.md) para obtener más información.

=== "Ethernet Port"

    La página Ethernet Port permite administrar la función de los puertos Ethernet (WAN/LAN), especificar el modo MAC y la dirección MAC de la interfaz WAN y consultar la velocidad negociada del puerto de red. Consulte [Ethernet Port](../../interface_guide/ethernet_port.md) para obtener más información.

=== "IPv6"

    IPv6, abreviatura de Internet Protocol version 6, es la versión más reciente del protocolo de Internet diseñada para sustituir a IPv4. Proporciona un espacio de direcciones muchísimo mayor, lo que permite un número prácticamente ilimitado de direcciones IP únicas, algo esencial para dar cabida al creciente número de dispositivos conectados a Internet. Consulte [IPv6](../../interface_guide/ipv6.md) para obtener más información.

<br>

=== "IGMP Snooping"

    IGMP Snooping es una técnica de optimización de red utilizada en switches Ethernet para gestionar y controlar el tráfico multicast. Consulte [IGMP Snooping](../../interface_guide/igmp_snooping.md) para obtener más información.

=== "Network Mode"

    Network Mode se refiere a las distintas funciones y modos de funcionamiento que puede asumir un router para satisfacer diferentes necesidades de implementación. Entre los modos habituales se incluyen el modo router, el modo extensor y el modo de punto de acceso. Consulte [Network Mode](../../interface_guide/network_mode.md) para obtener más información.

=== "Drop-in Gateway"

    Drop-in Gateway es una función flexible que permite ampliar las capacidades de un router principal existente sin sustituirlo ni volver a configurarlo. Al establecer un router GL.iNet como Drop-in Gateway, puede incorporar a la infraestructura existente funciones avanzadas como AdGuard Home, VPN y DNS cifrado. Consulte [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) para obtener más información.

=== "Network Acceleration"

    Network acceleration puede reducir la carga de la CPU y acelerar el reenvío de paquetes de tráfico. Consulte [Network Acceleration](../../interface_guide/network_acceleration.md) para obtener más información.

## Control de flujo {#flow-control}

En el menú lateral izquierdo del panel de administración web, vaya a **FLOW CONTROL**.

=== "DPI Engine"

    DPI, Deep Packet Inspection, es una capacidad central de la gestión inteligente de redes. Puede superar la limitación de los routers tradicionales, que solo identifican direcciones de origen o destino, analizar en profundidad la carga útil de los paquetes de datos e identificar con precisión las aplicaciones y sitios web a los que accede el usuario mediante la comparación con bibliotecas de firmas, lo que permite una clasificación y un control del tráfico más detallados.

    Integrada con [Netify](https://www.netify.ai/){target="_blank"}, la función DPI de GL.iNet adopta un complemento integrado ligero para un despliegue eficiente. Con la base de datos de firmas de Netify actualizada en línea, permite una gestión fiable y hace que el control de red sea más preciso y eficiente. Consulte [DPI Engine](../../interface_guide/dpi_engine.md) para obtener más información.

=== "Data Statistics"

    Data Statistics ofrece un panel inteligente de análisis de tráfico que clasifica y visualiza el uso de la red por aplicaciones, lo que le ayuda a supervisar el tráfico en tiempo real e histórico para lograr una mejor visibilidad y control de la red. Consulte [Data Statistics](../../interface_guide/data_statistics.md) para obtener más información.

=== "Content Filter"

    Content Filter proporciona seguridad inteligente en línea mediante clasificación basada en DPI y bloquea automáticamente sitios web dañinos o maliciosos para mantener su red limpia y segura. Consulte [Content Filter](../../interface_guide/content_filter.md) para obtener más información.

<br>

=== "Parental Control"

    Parental Control está diseñado para ayudarle a administrar y controlar los dispositivos de sus hijos. Incluye limitar el tiempo de pantalla y restringir el acceso a determinados contenidos. Consulte [Parental Control](../../interface_guide/parental_control.md) para obtener más información.

=== "QoS"

    QoS, Quality of Service, optimiza la asignación del ancho de banda al priorizar actividades críticas, por ejemplo videollamadas o juegos, durante la congestión de la red, reduciendo la latencia y mejorando el rendimiento general. Tenga en cuenta que esto se aplica al tráfico de clientes locales y al tráfico del túnel de cliente VPN, pero no al tráfico recibido cuando el router funciona como servidor VPN. Consulte [QoS](../../interface_guide/qos.md) para obtener más información.

=== "SQM"

    SQM, Smart Queue Management, gestiona de forma inteligente el tráfico de red del router para minimizar la latencia y el bufferbloat, garantizando una experiencia más fluida en juegos y llamadas de voz. Consulte [SQM](../../interface_guide/sqm.md) para obtener más información.

## Seguridad {#security}

En el menú lateral izquierdo del panel de administración web, vaya a **SECURITY**.

=== "Port Forwarding"

    El reenvío de puertos permite que servidores y dispositivos remotos en Internet accedan a dispositivos dentro de una red privada. Consulte [Port Forwarding](../../interface_guide/port_forwarding.md) para obtener más información.

=== "Admin Access"

    Admin Access le permite configurar varios ajustes de seguridad para proteger su red y su router frente a accesos no autorizados. Esta página incluye las siguientes opciones:

    * Local Access Control: administre y restrinja el acceso a la interfaz del router desde dispositivos conectados a su red local.
    * Remote Access Control: configure y restrinja el acceso a la interfaz del router desde ubicaciones remotas a través de Internet, reforzando la seguridad frente a amenazas externas.
    * Open Ports on Router: controle qué puertos están abiertos en el router para limitar posibles vulnerabilidades y accesos no autorizados.

    Consulte [Admin Access](../../interface_guide/admin_access.md) para obtener más información.

=== "NAT Mode"

    La página NAT Mode le permite activar o desactivar las funciones Full Cone NAT y SIP ALG, Application Layer Gateway. Consulte [NAT Mode](../../interface_guide/nat_settings.md) para obtener más información.

## Aplicaciones {#applications}

En el menú lateral izquierdo del panel de administración web, vaya a **APPLICATIONS**.

=== "Plug-ins"

    Un complemento es un componente de software que añade funciones o características específicas a un programa existente, lo que permite personalizarlo y ampliar sus capacidades. Consulte [Plug-ins](../../interface_guide/plugins.md) para obtener más información.

=== "Dynamic DNS"

    Dynamic DNS, DDNS, detecta y actualiza automáticamente en tiempo real la dirección IP asociada a un dominio. Asigna un nombre de dominio a la dirección IP pública dinámica de su router, de modo que pueda acceder a su red de forma remota sin necesidad de una dirección IP estática. Consulte [Dynamic DNS](../../interface_guide/ddns.md) para obtener más información.

=== "Network Storage"

    Network storage se refiere a una solución centralizada de almacenamiento de datos que permite a varios usuarios y dispositivos acceder a archivos y compartirlos a través de una red. Consulte [Network Storage](../../interface_guide/network_storage.md) para obtener más información.

<br>

=== "AdGuard Home"

    AdGuard Home es una solución de bloqueo de anuncios y rastreadores para toda la red que actúa como servidor DNS para filtrar contenido no deseado en todos los dispositivos conectados a la red doméstica. Consulte [AdGuard Home](../../interface_guide/adguardhome.md) para obtener más información.

=== "Tailscale"

    Tailscale es un servicio VPN que le permite acceder a sus dispositivos y aplicaciones desde cualquier lugar. Consulte [Tailscale](../../interface_guide/tailscale.md) para obtener más información.

=== "ZeroTier"

    ZeroTier es una solución de red definida por software que permite a los usuarios crear redes virtuales seguras a través de Internet, conectando dispositivos como si estuvieran en la misma red local. Consulte [ZeroTier](../../interface_guide/zerotier.md) para obtener más información.

=== "Tor"

    Tor, abreviatura de The Onion Router, es una red centrada en la privacidad que permite la comunicación anónima a través de Internet. Enruta el tráfico por Internet a través de una serie de servidores operados por voluntarios, nodos, para ocultar la ubicación y el uso del usuario, lo que dificulta rastrear sus actividades en línea. Consulte [Tor](../../interface_guide/tor.md) para obtener más información.

## Sistema {#system}

En el menú lateral izquierdo del panel de administración web, vaya a **SYSTEM**.

=== "Overview"

    La página Overview ofrece una visión completa del estado actual y de las métricas de rendimiento del router. En esta página puede ver:

    * CPU Average Load: supervise la carga media de la CPU del router para evaluar el rendimiento e identificar posibles cuellos de botella.
    * Memory Usage: compruebe cuánta memoria del router está en uso para ayudar a administrar los recursos.
    * Flash Usage: vea el uso del almacenamiento flash del router para asegurarse de que haya espacio suficiente para el firmware y los datos de configuración.
    * Device Info: acceda a información detallada sobre el sistema del router, incluyendo tiempo de actividad, hostname, modelo, arquitectura, versión de OpenWrt, versión del kernel, ID del dispositivo, MAC del dispositivo y S/N del dispositivo.
    * External Storage: compruebe el estado de cualquier dispositivo de almacenamiento externo conectado al router, como unidades USB o tarjetas TF.

    Estas funciones proporcionan información y controles esenciales para ayudarle a gestionar y supervisar eficazmente el funcionamiento del router. Consulte [Overview](../../interface_guide/system_overview.md) para obtener más información.

=== "Admin Password"

    La página Admin Password permite administrar la contraseña de la interfaz de administración del router para garantizar que solo los usuarios autorizados puedan modificar la configuración. Consulte [Admin Password](../../interface_guide/admin_password.md) para obtener más información.

=== "Upgrade"

    La página Upgrade se utiliza para actualizar el firmware del router a la versión más reciente, lo que garantiza un mejor rendimiento, seguridad y nuevas funciones. Esta página ofrece dos opciones de actualización:

    * Firmware Online Upgrade: comprueba automáticamente en el servidor del fabricante si existe una versión más reciente del firmware. Puede instalarla si está disponible en línea.
    * Firmware Local Upgrade: permite cargar manualmente un archivo de firmware desde su ordenador para actualizar el router, proporcionando control sobre la versión y el momento de la actualización.

    Consulte [Upgrade](../../interface_guide/upgrade.md) para obtener más información.

<br>

=== "Scheduled Tasks"

    La página Scheduled Tasks le permite automatizar varias funciones del router según una programación predefinida, mejorando la comodidad y la eficiencia. Las funciones clave de esta página incluyen:

    * LCD Display Schedule: establezca un horario para encender o apagar automáticamente la pantalla LCD del router, reduciendo la contaminación lumínica en determinados momentos.
    * Schedule Reboot: configure el reinicio automático del router a intervalos especificados para ayudar a mantener un rendimiento y una estabilidad óptimos.
    * Wi-Fi Status Schedule: establezca un horario para controlar las bandas Wi-Fi de 6 GHz / 5 GHz / 2,4 GHz / MLO, administrar la disponibilidad de la red y reducir el consumo de energía.

    Estas opciones de programación le ofrecen un mayor control sobre el funcionamiento del router, asegurando que se adapte a sus necesidades y preferencias específicas. Consulte [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) para obtener más información.

=== "Display Management"

    La página Display Management le ofrece una gama completa de funciones para gestionar la pantalla táctil y los ajustes relacionados.

    ‒ Wallpaper: personalice el fondo de pantalla y el estilo de activación de la pantalla.
    ‒ Brightness: ajuste el brillo de la pantalla táctil. Use el control deslizante o introduzca un porcentaje específico para adaptarlo a distintas condiciones de iluminación.
    ‒ Auto Lock: establezca el retardo para el bloqueo automático de la pantalla cuando no haya actividad. El rango es de 1 minuto a 30 minutos.
    ‒ Screen Always On: active o desactive esta opción para decidir si la pantalla táctil permanece encendida continuamente o se apaga tras un período de inactividad.
    ‒ Enable Screen Passcode: establezca un código de acceso para la pantalla táctil y añada una capa extra de seguridad.

    Consulte [Display Management](../../interface_guide/display_management.md) para obtener más información.

=== "Time Zone"

    La página Time Zone le permite establecer la zona horaria correcta para el router, asegurando que todas las tareas programadas, registros y eventos del sistema queden marcados con precisión según su hora local. Este ajuste es fundamental para mantener registros precisos y para la correcta ejecución de configuraciones basadas en tiempo. Consulte [Time Zone](../../interface_guide/time_zone.md) para obtener más información.

<br>

=== "Toggle Button Settings"

    La página Toggle Button Settings le permite configurar el botón físico de alternancia del router, de modo que pueda asignarle funciones específicas para un acceso y control rápidos. Esta función proporciona accesos directos prácticos para tareas y ajustes comunes, mejora la experiencia del usuario y simplifica la gestión del router. Consulte [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) para obtener más información.

=== "Reset Firmware"

    La página Reset Firmware le permite restablecer la versión de firmware actual del router a su configuración predeterminada y borrar todas las configuraciones personalizadas. Este proceso restaurará el router a la configuración predeterminada de la versión de firmware instalada actualmente. Puede resultar útil para resolver problemas persistentes o para empezar de nuevo con la configuración predeterminada del firmware actual. Consulte [Reset Firmware](../../interface_guide/reset_firmware.md) para obtener más información.

=== "Log"

    La página Log proporciona acceso a varios registros que documentan las actividades y eventos del router, lo que ayuda en la solución de problemas y la supervisión del rendimiento. Esta página incluye:

    * System Log: registros detallados de eventos y actividades a nivel del sistema.
    * Kernel Log: registros relacionados con las operaciones y eventos del kernel.
    * Crash Log: registros de fallos y errores del sistema, útiles para diagnosticar problemas críticos.
    * Cloud Log: registros de interacciones y actividades relacionadas con los servicios GoodCloud integrados en el router.
    * Nginx Log: registros del servidor web Nginx, si se utiliza en el router, con detalles del tráfico web y de las operaciones del servidor.

    Además, la página ofrece un botón Export Log, que le permite exportar todos los registros recopilados para su análisis por soporte técnico. Esta función es muy útil para diagnosticar problemas complejos y obtener asistencia profesional. Consulte [Log](../../interface_guide/log.md) para obtener más información.

=== "Advanced Settings"

    La página Advanced Settings proporciona acceso a opciones de configuración avanzadas a través de la interfaz LuCI de OpenWrt, lo que permite a los usuarios experimentados ajustar con precisión la configuración y las funciones del router más allá de las opciones básicas de la interfaz. Esto incluye configuraciones de red detalladas, ajustes del firewall y otras personalizaciones avanzadas del sistema. Consulte [Advanced Settings](../../interface_guide/advanced_settings.md) para obtener más información.

## Declaración de Conformidad {#declaration-of-conformity}

Por la presente, GL TECHNOLOGIES (HONG KONG) LIMITED declara que el tipo de equipo radioeléctrico [BE10000 Wi-Fi 7 Router, GL-BE10000] es conforme con los requisitos esenciales y demás disposiciones pertinentes de la Directiva 2014/53/UE. El texto completo de la declaración UE de conformidad está disponible en la dirección Internet siguiente: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.