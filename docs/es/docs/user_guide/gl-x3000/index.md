# Spitz AX (GL-X3000) Guía del usuario {#spitz-ax-gl-x3000-user-guide}

## Descripción general del producto {#product-overview}

Spitz AX (GL-X3000) es una puerta de enlace celular Wi-Fi 6 con doble SIM diseñada para ofrecer conexiones rápidas y fiables, especialmente en zonas remotas y durante viajes por carretera. Ofrece cuatro métodos de acceso a Internet: Cellular (tarjetas SIM), ethernet, repeater y tethering. Es compatible con multi-WAN (failover y balanceo de carga), VPN (OpenVPN y WireGuard), control parental, AdGuard Home, reenvío de puertos, Tailscale y mucho más.

![x3000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/hardware_info/gl-x3000_interface.jpg){class="glboxshadow"}

## Contenido del paquete {#package-contents}

- 1 x Spitz AX (GL-X3000)
- 1 x Manual del usuario
- 1 x Tarjeta de agradecimiento
- 1 x Cable Ethernet
- 1 x Kit de montaje en pared
- 1 x Adaptador de corriente
- 4 x Convertidores

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/first_time_setup/x3000_unboxing.jpg){class="glboxshadow"}

## Indicadores LED {#led-indicators}

A continuación se describen los estados de los LED para distintos eventos. Para consultar todos los estados de cada LED, consulte [Estado de los indicadores LED del GL-X3000](../../faq/led.md#gl-x3000){target="_blank"}.

| Estado del dispositivo                    | Power                  | Internet               | 2.4GHz                 | 5GHz                   | Cellular               |
| ----------------------------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- |
| Internet conectado (Cellular activa)      | Green On               | Green On               | Green On               | Green On               | Green On               |
| Internet conectado (Cellular inactiva)    | Green On               | Green On               | Green On               | Green On               | Off                    |
| Sin conexión a Internet                   | Green On               | Off                    | Green On               | Green On               | Off                    |
| Actualización de firmware                 | Green On               | Flashing every 0.5s    | Flashing every 0.5s    | Flashing every 0.5s    | Green On               |
| Restablecimiento de red (mantenga pulsado reset durante 5 s) | Flashing every 1s    | Green On               | Green On               | Green On               | Green On               |
| Restablecimiento de fábrica (pulse reset 10s) | Flashing every 0.25s | Green On             | Green On               | Green On               | Green On               |

**Consejo**: Cuando esté conectado a Internet, un LED 2.4GHz o 5GHz parpadeando significa que hay dispositivos Wi-Fi conectados y transmitiendo datos activamente.

## Cómo configurar Spitz AX {#how-to-set-up-spitz-ax}

Vea este video de configuración o siga los pasos a continuación.

<iframe width="560" height="315" src="https://www.youtube.com/embed/64C7dqHG2EI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

!!! note "Antes de empezar, siga estos pasos (si se conecta mediante cellular)"

    Se requiere al menos una tarjeta nano SIM para conectarse a Internet mediante el método cellular. Cuando tenga lista la(s) tarjeta(s) nano SIM, siga estos pasos:

    1. Active la(s) tarjeta(s) SIM si así lo requiere el operador.
    2. Apague el router.
    3. Oriente cada tarjeta SIM con los contactos metálicos hacia la parte superior del router y la esquina recortada arriba a la derecha. Manténgala horizontal y deslícela con cuidado en la ranura hasta que encaje. (**Nota:** Solo puede haber una tarjeta SIM activa a la vez. La otra sirve como respaldo.)

        Para extraer la tarjeta SIM, presiónela de nuevo hacia dentro y suéltela. La tarjeta sobresaldrá un poco para que pueda retirarla.

### 1. Encendido {#1-power-on}

Monte las dos piezas del adaptador de corriente. Conéctelo al router y enchúfelo a una toma de corriente. Se iniciará automáticamente.

### 2. Conecte un dispositivo {#2-connect-device}

Conecte un dispositivo (por ejemplo, un ordenador, un portátil o un smartphone) al router mediante Wi-Fi o Ethernet.

- Ethernet

    Conecte su dispositivo al puerto LAN del router mediante un cable Ethernet.

- Wi-Fi

    En su dispositivo, vaya a Settings -> WLAN, localice el nombre de la red Wi-Fi del router en la lista de redes disponibles e introduzca la contraseña. Puede encontrar el nombre de red y la contraseña predeterminados impresos en la etiqueta del router.

### 3. Inicie sesión en el panel de administración web {#3-log-in-to-web-admin-panel}

Abra un navegador web, introduzca `192.168.8.1` en la barra de direcciones e inicie sesión. Elija su idioma y establezca la contraseña de administrador; después, haga clic en **Apply**.

Al confirmar los datos de Wi‑Fi, tenga en cuenta que si cambia la información de Wi‑Fi, deberá volver a conectar su dispositivo al Wi‑Fi del router con las credenciales actualizadas.

### 4. Configuración de Internet {#4-internet-setup}

**Nota:** Las siguientes instrucciones se aplican a los usuarios que configuran el router mediante el panel de administración web de GL.iNet. Si prefiere usar la aplicación GL.iNet, [descargue la app](https://www.gl-inet.com/app/){target="_blank"} y siga las instrucciones en pantalla.

Configure su Spitz AX usando uno de los métodos de conexión a Internet admitidos: Cellular, Ethernet, Repeater y Tethering. Si desea usar la función [Multi-WAN](../../interface_guide/multi-wan.md), configure más de una conexión a Internet.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_cellular.jpg){class="glboxshadow"}

    Si ya ha insertado la tarjeta SIM en el router, Internet debería conectarse automáticamente. (Debería ver el nombre de su operador SIM y un punto verde en la sección Cellular).

    Si no es así, haga clic en la opción **Auto Setup** si aparece. Consulte [Conectarse a Internet mediante cellular](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models) para obtener más información.

    Aprenda a usar la tarjeta física eSIM en un router GL.iNet [aquí](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md)

    Si encuentra algún problema, consulte la [Guía de resolución de problemas de red cellular](../../faq/cellular_network_troubleshooting_guide.md).

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_ethernet.jpg){class="glboxshadow"}

    Conecte un cable Ethernet entre el puerto WAN del router y un dispositivo ascendente, como un módem.

    Cuando se conecte correctamente a Internet, aparecerá un punto verde en la sección Ethernet de la página INTERNET. Consulte [Conectarse a Internet mediante un cable Ethernet](../../interface_guide/internet_ethernet.md) para obtener más información.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_repeater.jpg){class="glboxshadow"}

    1. En la página INTERNET del panel de administración web, localice la sección Repeater y haga clic en **Connect**.
    2. Seleccione una red Wi-Fi entre las redes disponibles.
    3. Introduzca la contraseña y haga clic en **Apply**.

    Cuando se conecte correctamente a Internet, aparecerá un punto verde en la sección Repeater de la página INTERNET. Consulte [Conectarse a Internet mediante una red Wi-Fi existente](../../interface_guide/internet_repeater.md) para obtener más información.

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_tethering.jpg){class="glboxshadow"}

    1. Conecte su dispositivo móvil (por ejemplo, un smartphone o un dongle USB) al puerto USB del router mediante un cable USB.
    2. En su dispositivo móvil, vaya a Settings y active USB Tethering.
    3. En la página INTERNET del panel de administración web, haga clic en **Connect** en la sección Tethering.

    Cuando se conecte correctamente a Internet, aparecerá un punto verde en la sección Tethering de la página INTERNET. Consulte [Conectarse a Internet mediante USB tethering](../../interface_guide/internet_tethering.md) para obtener más información.

---

Las siguientes secciones describen cada menú de la barra de navegación izquierda del panel de administración web de Spitz AX.

## Internet {#internet}

En el menú lateral izquierdo del panel de administración web, vaya a **INTERNET**.

Esta página muestra el estado de la conexión a Internet del router, el estado de Wi-Fi y el número de dispositivos conectados. También permite configurar hasta cuatro métodos de acceso a Internet: Ethernet, Repeater, Tethering y Cellular, según el modelo de router. Puede utilizar Setup Wizard para guiarle en la configuración del acceso a Internet. Consulte [Internet](../../interface_guide/internet.md) para obtener más información.

## Wireless {#wireless}

En el menú lateral izquierdo del panel de administración web, vaya a **WIRELESS**.

La página Wireless le permite configurar ajustes para las redes Wi-Fi de 5 GHz y 2,4 GHz, lo que incluye activar el Wi-Fi, ajustar la potencia TX, especificar el nombre de la red Wi-Fi (SSID), activar el BSSID aleatorio, seleccionar el modo de seguridad Wi-Fi y la contraseña, configurar la visibilidad del SSID, y elegir el modo Wi-Fi, el ancho de banda y el canal. Consulte [Wireless](../../interface_guide/wireless_v4.8.md) para obtener más información.

## Clients {#clients}

En el menú lateral izquierdo del panel de administración web, vaya a **CLIENTS**.

La página Clients muestra información sobre los dispositivos conectados. Para cada cliente, muestra el nombre, las direcciones IP y MAC, las velocidades de descarga y carga, el tráfico total, y ofrece la posibilidad de bloquear el cliente o realizar otras acciones. Consulte [Clients](../../interface_guide/clients.md) para obtener más información.

## Servicios en la nube {#cloud-services}

En el menú lateral izquierdo del panel de administración web, vaya a **CLOUD SERVICES**.

=== "GoodCloud"

    El servicio GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} ofrece una forma sencilla de acceder de forma remota a los routers GL.iNet y administrarlos. Consulte [GoodCloud](../../interface_guide/cloud.md) para obtener más información.

=== "AstroWarp"

    AstroWarp es una plataforma de red avanzada diseñada para proporcionar redes remotas sin interrupciones y gestión remota de dispositivos. Diseñada específicamente para integrarse con los routers GL.iNet, AstroWarp admite una gestión integral de dispositivos en redes completas, lo que permite controlar tanto dispositivos superiores como inferiores. Gracias a su enfoque en la gestión de toda la red y al futuro soporte para control a nivel de hardware, AstroWarp ofrece una solución más sólida y fiable para administrar dispositivos y mantener redes seguras y estables. Consulte [AstroWarp](../../interface_guide/astrowarp.md) para obtener más información.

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

=== "Tor"

    Tor, abreviatura de The Onion Router, es una red centrada en la privacidad que permite la comunicación anónima a través de Internet. Enruta el tráfico de Internet a través de una serie de servidores (nodos) gestionados por voluntarios para ocultar la ubicación y el uso del usuario, dificultando el rastreo de la actividad en línea. Consulte [Cómo configurar Tor](../../interface_guide/tor.md) para obtener más información.

## Aplicaciones {#applications}

En el menú lateral izquierdo del panel de administración web, vaya a **APPLICATIONS**.

=== "Plug-ins"

    Un complemento es un componente de software que añade funciones o características específicas a un programa existente, lo que permite personalizarlo y ampliar sus capacidades. Consulte [Plug-ins](../../interface_guide/plugins.md) para obtener más información.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) detecta y actualiza automáticamente en tiempo real la dirección IP asociada a un dominio. Asigna un nombre de dominio a la dirección IP pública dinámica de su router, de modo que pueda acceder a su red de forma remota sin necesidad de una dirección IP estática. Consulte [Dynamic DNS](../../interface_guide/ddns.md) para obtener más información.

=== "Network Storage"

    El almacenamiento en red hace referencia a una solución centralizada de almacenamiento de datos que permite a varios usuarios y dispositivos acceder a archivos y compartirlos a través de una red. Consulte [Network Storage](../../interface_guide/network_storage.md) para obtener más información.

=== "AdGuard Home"

    AdGuard Home es una solución de bloqueo de anuncios y rastreadores para toda la red que actúa como servidor DNS para filtrar contenido no deseado en todos los dispositivos conectados a una red doméstica. Consulte [AdGuard Home](../../interface_guide/adguardhome.md) para obtener más información.

<br>

=== "Parental Control"

    El control parental es un conjunto de ajustes diseñado para ayudarle a administrar y controlar los dispositivos de sus hijos. Incluye limitar su tiempo de pantalla y restringir el acceso a determinados contenidos. Consulte [Parental controls](../../interface_guide/parental_control.md) para obtener más información.

=== "ZeroTier"

    ZeroTier es una solución de red definida por software que permite a los usuarios crear redes virtuales seguras a través de Internet, conectando dispositivos como si estuvieran en la misma red local. Consulte [ZeroTier](../../interface_guide/zerotier.md) para obtener más información.

=== "Tailscale"

    Tailscale es un servicio VPN que le permite acceder a sus dispositivos y aplicaciones desde cualquier lugar. Consulte [Tailscale](../../interface_guide/tailscale.md) para obtener más información.

=== "eSIM Management"

    eSIM Management permite comprobar el estado de la tarjeta eSIM física y gestionar los perfiles eSIM. Consta de dos partes: Current eSIM Status y eSIM Profile List. Consulte [eSIM Management](../../interface_guide/esim_management.md) para obtener más información.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Configuración de red {#network-settings}

En el menú lateral izquierdo del panel de administración web, vaya a **NETWORK SETTINGS**.

=== "Port forwarding"

    El reenvío de puertos permite que servidores y dispositivos remotos en Internet accedan a dispositivos dentro de una red privada. Para configurar el reenvío de puertos, consulte [Port Forwards](../../interface_guide/port_forwarding.md).

=== "Multi-WAN"

    Multi-WAN es una función de red que le permite configurar el router con varias conexiones a Internet (por ejemplo, cellular, repeater y ethernet) al mismo tiempo. Si la conexión a Internet actual falla, el router cambiará automáticamente a otra conexión. Esto garantiza un acceso a Internet fluido e ininterrumpido. Consulte [Multi-WAN](../../interface_guide/multi-wan.md) para obtener más información.

=== "LAN"

    LAN, o red de área local, es una red que conecta ordenadores y dispositivos dentro de un área geográfica limitada, como una casa u oficina. Permite transferencias de datos a alta velocidad y el uso compartido de recursos, lo que facilita que los dispositivos se comuniquen entre sí de forma eficiente. Consulte [Lan Tutorial](../../interface_guide/lan.md) para obtener más información.

=== "Guest Network"

    Le permite establecer una subred dentro de los rangos de direcciones privadas IPv4 192.168.0.0/16, 172.16.0.0/12 o 10.0.0.0/8, especificar las direcciones IP de gateway y máscara de red, y configurar ajustes de seguridad como el aislamiento de AP para la red de invitados. Consulte [Guest Network](../../interface_guide/guest_network.md) para obtener más información.

<br>

=== "DNS"

    La página DNS le permite establecer servidores DNS personalizados, activar la protección contra ataques de reenlace DNS, anular la configuración DNS de todos los clientes y permitir que el DNS personalizado anule el DNS de la VPN. Puede utilizar servidores DNS obtenidos automáticamente de los dispositivos de la red superior o especificar manualmente servidores DNS personalizados. Consulte [DNS](../../interface_guide/dns.md) para obtener más información.

=== "Ethernet Port"

    La página Ethernet Port le permite configurar los puertos WAN y LAN, establecer la interfaz WAN/LAN en Ethernet, especificar el modo MAC y la dirección MAC para la interfaz WAN, y mostrar la velocidad negociada del puerto de red. Consulte [Ethernet Port](../../interface_guide/ethernet_port.md) para obtener más información.

=== "Network Mode"

    El modo de red hace referencia a los ajustes de configuración que determinan cómo un dispositivo se conecta a una red y se comunica con otros dispositivos. Consulte [Network Mode](../../interface_guide/network_mode.md) para obtener más información.

=== "IPv6"

    IPv6, o Protocolo de Internet versión 6, es la versión más reciente del Protocolo de Internet diseñada para sustituir a IPv4. Proporciona un espacio de direcciones mucho mayor, lo que permite un número prácticamente ilimitado de direcciones IP únicas, algo esencial para dar cabida al creciente número de dispositivos conectados a Internet. Consulte [IPv6](../../interface_guide/ipv6.md) para obtener más información.

<br>

=== "Drop-in Gateway"

    Drop-in Gateway amplía la funcionalidad de su router principal con funciones que quizá no tenga, incluidas AdGuard Home, DNS cifrado y VPN. Consulte [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) para obtener más información.

=== "IGMP Snooping"

    IGMP snooping es una técnica de optimización de red utilizada en switches Ethernet para gestionar y controlar el tráfico multicast. Consulte [IGMP Snooping](../../interface_guide/igmp_snooping.md) para obtener más información.

=== "Network Acceleration"

    La aceleración por hardware hace referencia al uso de componentes de hardware especializados para realizar tareas específicas de forma más eficiente que las CPU de propósito general. Consulte [Network Acceleration](../../interface_guide/network_acceleration.md) para obtener más información.

=== "NAT Settings"

    La página NAT Settings le permite activar o desactivar las funciones Full Cone NAT y SIP ALG (Application Layer Gateway). Consulte [NAT Settings](../../interface_guide/nat_settings.md) para obtener más información.

## Sistema {#system}

En el menú lateral izquierdo del panel de administración web, vaya a **SYSTEM**.

=== "Overview"

    La página Overview ofrece una visión general completa del estado actual y de las métricas de rendimiento de su router. En esta página puede ver:

    * Carga media de CPU: supervise la carga media de la CPU del router para evaluar el rendimiento e identificar posibles cuellos de botella.
    * Uso de memoria: compruebe cuánta memoria del router está en uso para facilitar la gestión de recursos.
    * Control LED: active o desactive las luces LED del router para personalizar los indicadores visuales del dispositivo.
    * Uso de flash: vea el uso del almacenamiento flash del router para asegurarse de que haya suficiente espacio para el firmware y los datos de configuración.
    * Información del dispositivo: acceda a información detallada del sistema del router, incluidos el tiempo de actividad, el nombre de host, el modelo, la arquitectura, la versión de OpenWrt, la versión del kernel, el ID del dispositivo, la MAC del dispositivo y el número de serie.
    * Almacenamiento externo: consulte el estado de los dispositivos de almacenamiento externo conectados al router, como unidades USB o tarjetas TF.

    Estas funciones le proporcionan información esencial y controles útiles para administrar y supervisar eficazmente el funcionamiento del router. Consulte [Overview](../../interface_guide/system_overview.md) para obtener más información.

=== "Upgrade"

    La página Upgrade se utiliza para actualizar el firmware del router a la versión más reciente, lo que garantiza mejor rendimiento, mayor seguridad y nuevas funciones. Esta página ofrece cuatro opciones de actualización:

    * Firmware Online Upgrade: comprueba automáticamente en el servidor del fabricante si existe una versión más reciente del firmware. Puede instalarla si está disponible en línea.
    * Firmware Local Upgrade: cargue manualmente un archivo de firmware desde su ordenador para actualizar el router, lo que le da control sobre la versión y el momento de la actualización.
    * Module Online Upgrade: comprueba automáticamente en el servidor del fabricante si existe una versión más reciente del módulo 4G/5G. Puede instalarla si está disponible en línea.
    * Module Local Upgrade: cargue manualmente un archivo del módulo desde su ordenador para actualizar el módulo 4G/5G.

    Estas opciones le permiten mantener el router actualizado con las mejoras y correcciones más recientes. Consulte [Upgrade](../../interface_guide/upgrade.md) para obtener más información.

=== "Scheduled Tasks"

    La página Scheduled Tasks le permite automatizar diversas funciones del router según un horario predefinido, mejorando la comodidad y la eficiencia. Entre las funciones principales de esta página se incluyen:

    * Programación de la pantalla LED: establezca un horario para encender o apagar automáticamente las luces LED del router y reducir la contaminación lumínica en determinados momentos.
    * Reinicio programado: configure el router para que se reinicie automáticamente a intervalos específicos, lo que ayuda a mantener un rendimiento y una estabilidad óptimos.
    * Programación del estado del Wi-Fi de 5 GHz: establezca un horario para controlar la banda Wi-Fi de 5 GHz, lo que permite gestionar mejor la disponibilidad de la red y el consumo de energía.
    * Programación del estado del Wi-Fi de 2,4 GHz: establezca un horario para controlar la banda Wi-Fi de 2,4 GHz, lo que permite gestionar mejor la disponibilidad de la red y el consumo de energía.

    Estas opciones de programación le proporcionan un mayor control sobre el funcionamiento del router y garantizan que se adapte a sus necesidades y preferencias específicas. Consulte [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) para obtener más información.

=== "Time Zone"

    La página Time Zone le permite establecer la zona horaria correcta para el router, garantizando que todas las tareas programadas, los registros y los eventos del sistema tengan marcas de tiempo precisas según su hora local. Este ajuste es fundamental para mantener registros exactos y para el correcto funcionamiento de las configuraciones basadas en el tiempo. Consulte [Time Zone](../../interface_guide/time_zone.md) para obtener más información.

<br>

=== "Log"

    La página Log proporciona acceso a varios registros que documentan las actividades y eventos del router, lo que ayuda a la resolución de problemas y a la supervisión del rendimiento. Esta página incluye:

    * Registro del sistema: registros detallados de eventos y actividades a nivel del sistema.
    * Registro del kernel: registros relacionados con las operaciones y eventos del kernel.
    * Registro de fallos: registros de bloqueos y errores del sistema, útiles para diagnosticar problemas críticos.
    * Registro de la nube: registros de interacciones y actividades relacionadas con los servicios GoodCloud integrados en el router.
    * Registro de Nginx: registros del servidor web Nginx, si el router lo utiliza, con detalles sobre el tráfico web y las operaciones del servidor.

    Además, la página incluye un botón Export Log que le permite exportar todos los registros recopilados para su análisis por parte del soporte técnico. Esta función es muy útil para diagnosticar problemas complejos y obtener ayuda profesional. Consulte [Log](../../interface_guide/log.md) para obtener más información.

=== "Security"

    La página Security le permite configurar varios ajustes de seguridad para proteger su red y su router frente a accesos no autorizados. Esta página incluye opciones para:

    * Admin Password: establecer o cambiar la contraseña de la interfaz administrativa del router para garantizar que solo los usuarios autorizados puedan modificar la configuración.
    * Local Access Control: administrar y restringir el acceso a la interfaz del router desde dispositivos conectados a su red local.
    * Remote Access Control: configurar y restringir el acceso a la interfaz del router desde ubicaciones remotas a través de Internet, reforzando la seguridad frente a amenazas externas.
    * Open Ports on Router: controlar qué puertos están abiertos en el router para limitar posibles vulnerabilidades y accesos no autorizados.

    Estos ajustes le ayudan a mantener un entorno de red seguro, protegiendo tanto el router como los dispositivos conectados. Consulte [Security](../../interface_guide/security.md) para obtener más información.

=== "Reset Firmware"

    La página Reset Firmware le permite restablecer la versión actual del firmware del router a sus ajustes predeterminados, eliminando todas las configuraciones personalizadas. Este proceso restaurará el router a los ajustes predeterminados de la versión de firmware instalada actualmente. Puede resultar útil para solucionar problemas persistentes o para empezar de nuevo con la configuración predeterminada del firmware actual. Consulte [Reset Firmware](../../interface_guide/reset_firmware.md) para obtener más información.

=== "Advanced Settings"

    La página Advanced Settings ofrece acceso a opciones de configuración avanzada a través de la interfaz OpenWrt LuCI, lo que permite a los usuarios con experiencia ajustar con precisión la configuración y las funciones del router más allá de las opciones básicas. Esto incluye configuraciones detalladas de red, ajustes del firewall y otras personalizaciones avanzadas del sistema. Consulte [Advanced Settings](../../interface_guide/advanced_settings.md) para obtener más información.

## Declaración de Conformidad {#declaration-of-conformity}

Por la presente, GL TECHNOLOGIES (HONG KONG) LIMITED declara que el tipo de equipo de radio [Router Wi-Fi 6 5G NR, GL-X3000NR / Router Wi-Fi 6 4G LTE, GL-X3000C16] cumple los requisitos esenciales y demás disposiciones pertinentes de la Directiva 2014/53/UE. El texto completo de la declaración UE de conformidad está disponible en la siguiente dirección de internet: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
