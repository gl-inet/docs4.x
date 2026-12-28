# Guía de usuario de Mango (GL-MT300N-V2) {#mango-gl-mt300n-v2-user-guide}

## Descripción general del producto {#product-overview}

Mango (GL-MT300N-V2) es un mini router de bolsillo, diseñado para ser portátil y adecuado para viajes, con una velocidad de transmisión inalámbrica de hasta 300 Mbps. Mango ofrece funciones de seguridad avanzadas, incluida compatibilidad con OpenVPN, WireGuard® y un servidor DNS. No solo le permite convertir una red pública en una Wi-Fi privada para navegar de forma segura, sino también cargar archivos de configuración VPN de más de 30 proveedores de servicios VPN y configurarlo como cliente VPN, lo que añade una capa extra de privacidad y seguridad al crear tráfico cifrado entre su dispositivo y el servidor VPN.

![mt300n-v2 illustration](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/product_info/mt300n_v2_overview.png){class="glboxshadow"}

## Cómo configurar Mango {#how-to-set-up-mango}

Para configurar Mango, utilizará uno de los cuatro métodos de conexión a Internet compatibles: Ethernet, Repeater, Tethering y Cellular. Siga los pasos indicados a continuación.

### 1. Encendido {#1-power-on}

Conecte el cable de alimentación Micro USB al puerto de alimentación del router y, a continuación, conecte el otro extremo a un adaptador de corriente de 5 V/2 A (no incluido) y enchúfelo a una toma de corriente.

### 2. Conectar un dispositivo {#2-connect-device}

Conecte un dispositivo, por ejemplo un ordenador, portátil o smartphone, al router mediante Wi-Fi o Ethernet.

- Ethernet

    Conecte su dispositivo al puerto LAN del router mediante un cable Ethernet.

- Wi-Fi

    En su dispositivo, vaya a Settings -> WLAN, localice el nombre de la red Wi-Fi del router en la lista de redes disponibles e introduzca la contraseña. Puede encontrar el nombre y la contraseña predeterminados impresos en la etiqueta inferior del router.

### 3. Iniciar sesión en el panel de administración web {#3-log-in-to-web-admin-panel}

Abra un navegador web, introduzca `192.168.8.1` en la barra de direcciones e inicie sesión. Elija su idioma y establezca la contraseña de administrador; a continuación, haga clic en **Apply**.

Tenga en cuenta que, si cambia la información de Wi‑Fi, deberá volver a conectar su dispositivo al Wi‑Fi del router utilizando las credenciales actualizadas.

### 4. Configuración de Internet {#4-internet-setup}

**Nota:** Las siguientes instrucciones se aplican a los usuarios que configuran el router a través del panel de administración web de GL.iNet. Si prefiere usar la aplicación GL.iNet, [descargue la aplicación](https://www.gl-inet.com/app/){target="_blank"} y siga las instrucciones que aparecen en pantalla.

Configure su Mango utilizando uno de los métodos de conexión a Internet compatibles: Ethernet, Repeater, Tethering y Cellular. Si desea usar la función [Multi-WAN](../../interface_guide/multi-wan.md), configure más de una conexión a Internet.

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/ethernet.png){class="glboxshadow"}

    Conecte un cable Ethernet entre el puerto WAN del router y un dispositivo ascendente, como un módem.

    Una vez conectado correctamente a Internet, aparecerá un punto verde en la sección Ethernet de la página INTERNET. Consulte [Connect to the Internet via an Ethernet cable](../../interface_guide/internet_ethernet.md) para obtener más información.

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/repeater.png){class="glboxshadow"}

    1. En la página INTERNET del panel de administración web, localice la sección Repeater y haga clic en **Connect**.
    2. Seleccione una red Wi-Fi de entre las redes disponibles.
    3. Introduzca la contraseña y haga clic en **Apply**.

    Una vez conectado correctamente a Internet, aparecerá un punto verde en la sección Repeater de la página INTERNET. Consulte [Connect to the Internet via an existing Wi-Fi network](../../interface_guide/internet_repeater.md) para obtener más información.

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/tethering.png){class="glboxshadow"}

    1. Conecte su dispositivo móvil, por ejemplo un smartphone o un dongle USB, al puerto USB del router mediante un cable USB.
    2. En su dispositivo móvil, vaya a Settings y active USB Tethering.
    3. En la página INTERNET del panel de administración web, haga clic en **Connect** en la sección Tethering.

    Una vez conectado correctamente a Internet, aparecerá un punto verde en la sección Tethering de la página INTERNET. Consulte [Connect to the Internet via USB tethering](../../interface_guide/internet_tethering.md) para obtener más información.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mt300n-v2/internet_setup/usb_modem.png){class="glboxshadow"}

    Este método es útil para compartir Internet desde un módem USB con todos los dispositivos conectados.

    1. Inserte un módem USB con capacidad celular en el puerto USB del router.
    2. En la página INTERNET del panel de administración web, localice la sección Cellular y haga clic en **Connect**.
    3. Una vez conectado correctamente a Internet, aparecerá un punto verde en la sección Cellular de la página INTERNET.

    Consulte [Connect to the Internet via a USB modem](../../interface_guide/internet_cellular.md) para obtener más información.

---

Las siguientes secciones describen cada menú de la barra de navegación izquierda del panel de administración web de Mango.

## Internet {#internet}

En el menú lateral izquierdo del panel de administración web, vaya a **INTERNET**.

Esta página muestra el estado de la conexión a Internet del router, el estado de Wi-Fi y el número de dispositivos conectados. También permite configurar hasta cuatro métodos de acceso a Internet: Ethernet, Repeater, Tethering y Cellular, según el modelo de router. Consulte [Internet](../../interface_guide/internet.md) para obtener más información.

## Wireless {#wireless}

En el menú lateral izquierdo del panel de administración web, vaya a **WIRELESS**.

La página Wireless permite configurar los ajustes de las redes Wi-Fi de 2.4 GHz, incluidos la activación de Wi-Fi, la potencia de transmisión, el nombre de Wi-Fi (SSID), el modo de seguridad y la contraseña de Wi-Fi, la visibilidad del SSID, el modo Wi-Fi, el ancho de banda y el canal. Consulte [Wireless](../../interface_guide/wireless_v4.8.md) para obtener más información.

## Clients {#clients}

En el menú lateral izquierdo del panel de administración web, vaya a **CLIENTS**.

La página Clients muestra información sobre los dispositivos conectados. Para cada cliente, muestra el nombre, las direcciones IP y MAC, las velocidades de descarga y carga, el tráfico total, y permite bloquear el cliente o realizar otras acciones. Consulte [Clients](../../interface_guide/clients.md) para obtener más información.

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

## Aplicaciones {#applications}

En el menú lateral izquierdo del panel de administración web, vaya a **APPLICATIONS**.

=== "Plug-ins"

    Plug-ins son funciones adicionales que amplían la funcionalidad del router. Consulte [Plug-ins](../../interface_guide/plugins.md) para obtener más información.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) detecta y actualiza automáticamente en tiempo real la dirección IP asociada a un dominio. Asigna un nombre de dominio a la dirección IP pública dinámica de su router, de modo que pueda acceder a su red de forma remota sin necesidad de una dirección IP estática. Consulte [Dynamic DNS](../../interface_guide/ddns.md) para obtener más información.

=== "GoodCloud"

    El servicio de gestión en la nube [GoodCloud](https://www.goodcloud.xyz){target="_blank"} de GL.iNet proporciona una forma sencilla de acceder y gestionar remotamente routers GL.iNet. Consulte [GoodCloud](../../interface_guide/cloud.md) para obtener más información.

## Network {#network}

En el menú lateral izquierdo del panel de administración web, vaya a **NETWORK**.

=== "Firewall"

    La página Firewall proporciona mejoras de seguridad esenciales para su red. Incluye funciones como Port Forwarding, Open Ports y DMZ. Estas herramientas le permiten gestionar y personalizar el flujo de tráfico de su red y reforzar su seguridad.

    * Port Forwarding: Redirige tráfico específico de Internet a dispositivos concretos dentro de su red, lo que permite acceder a servicios como servidores de juegos o servidores web.
    * Open Ports: Supervisa y controla qué puertos del router están abiertos, lo que ayuda a evitar accesos no autorizados y posibles amenazas de seguridad.
    * DMZ (Demilitarized Zone): Expone un dispositivo a Internet reenviándole todo el tráfico entrante.

    Consulte [Firewall](../../interface_guide/firewall.md) para obtener más información.

=== "Multi-WAN"

    Multi-WAN es una función de red que le permite configurar el router con varias conexiones a Internet, por ejemplo cellular, repeater y ethernet, al mismo tiempo. Si falla la conexión actual, el router cambiará automáticamente a otra conexión a Internet. Esto garantiza un acceso a Internet fluido e ininterrumpido. Consulte [Multi-WAN](../../interface_guide/multi-wan.md) para obtener más información.

=== "LAN"

    La página LAN le permite gestionar y configurar la red de área local del router. Entre las funciones clave disponibles en esta página se incluyen:

    * Router IP Address: Modifique la dirección IP del router para adaptarla mejor a la configuración de la red.
    * Netmask: Configure la máscara de subred de la red, que determina su tamaño y el rango de direcciones IP.
    * DHCP: Active o configure el protocolo Dynamic Host Configuration Protocol, que asigna automáticamente direcciones IP a los dispositivos de la red.
    * Address Reservation: Reserve direcciones IP específicas para determinados dispositivos, garantizando que siempre reciban la misma dirección IP del servidor DHCP.

    Consulte [LAN](../../interface_guide/lan.md) para obtener más información.

<br>

=== "DNS"

    La página DNS ofrece opciones para personalizar la configuración del sistema de nombres de dominio del router, mejorando tanto la seguridad como el rendimiento. Entre las funciones clave disponibles en esta página se incluyen:

    * Encrypted DNS: Configure DNS cifrado para proteger sus datos de navegación frente a supervisión o manipulación, garantizando privacidad y seguridad.
    * Manual DNS: Configure manualmente los servidores DNS que prefiera, lo que permite un control personalizado sobre las consultas DNS y tiempos de resolución potencialmente más rápidos.
    * DNS Proxy: Active un proxy DNS para enrutar las solicitudes DNS de sus dispositivos a través de un servidor DNS específico, añadiendo una capa adicional de control sobre el tráfico DNS.

    Estas opciones le permiten optimizar el rendimiento y la seguridad DNS de su red según sus necesidades específicas. Consulte [DNS](../../interface_guide/dns.md) para obtener más información.

=== "Network Mode"

    La página Network Mode le permite configurar el router para funcionar en distintos modos, ofreciendo flexibilidad para cubrir varias necesidades de red. Los modos disponibles incluyen:

    * Router: Funciona como un router estándar, gestionando el tráfico entre la red local e Internet, y proporcionando funciones como NAT, firewall y DHCP.
    * Access Point: Funciona como punto de acceso, ampliando la red cableada existente mediante conectividad inalámbrica sin enrutar tráfico.
    * Extender: Funciona como extensor de alcance, reforzando la señal de la red inalámbrica existente para cubrir una zona mayor y eliminar zonas muertas.
    * WDS (Wireless Distribution System): Similar a Extender; elija WDS si su router principal admite el modo WDS.

    Consulte [Network Mode](../../interface_guide/network_mode.md) para obtener más información.

=== "IPv6"

    La página IPv6 le permite configurar los ajustes IPv6 de la red, proporcionando compatibilidad con el protocolo de Internet más reciente. En esta página puede activar IPv6 y seleccionar entre cuatro modos distintos según las necesidades de su red:

    * Native: Obtiene una dirección IPv6 directamente del ISP, permitiendo conectividad IPv6 nativa de forma directa y eficiente.
    * Passthrough: Permite que el tráfico IPv6 atraviese el router hasta los dispositivos de la red, actuando como puente sin que el router gestione el enrutamiento IPv6 por sí mismo.
    * NAT6: Utiliza Network Address Translation para IPv6 (NAT6) para traducir entre direcciones IPv6 internas y externas, de forma similar a cómo funciona NAT para IPv4.
    * Static IPv6: Configura manualmente una dirección IPv6 estática para el router, proporcionando una dirección fija para una conectividad constante y una gestión más sencilla de los servicios de red.

    Estos modos ofrecen opciones flexibles de configuración de IPv6 para adaptarse a distintos entornos de red. Consulte [IPv6](../../interface_guide/ipv6.md) para obtener más información.

<br>

=== "MAC Address"

    La página MAC Address le permite ver y gestionar las direcciones MAC asociadas al router. Entre las funciones clave disponibles en esta página se incluyen:

    * Factory Default: Muestra las direcciones MAC predeterminadas para los modos Ethernet y Repeater del router, lo que sirve de referencia para la configuración original del hardware.
    * Clone: Clona la dirección MAC de un dispositivo cliente específico. Esto resulta especialmente útil en entornos donde el acceso a la red está restringido a determinados dispositivos.
    * Manual: Especifique manualmente una dirección MAC personalizada para el router. Además, puede usar el botón Random para generar una dirección MAC aleatoria, proporcionando flexibilidad y mayor privacidad.

    Estas funciones le permiten gestionar eficazmente las direcciones MAC del router, garantizando compatibilidad y flexibilidad en distintos entornos de red. Consulte [MAC Address](../../interface_guide/mac_address.md) para obtener más información.

=== "Drop-in Gateway"

    Drop-in Gateway amplía la funcionalidad del router principal con funciones que podría no tener, incluidas AdGuard Home, DNS cifrado y VPN. Consulte [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) para obtener más información.

=== "IGMP Snooping"

    La página IGMP Snooping le permite configurar opciones que optimizan la gestión del tráfico multicast dentro de la red. IGMP Snooping escucha y extrae información de paquetes del protocolo IGMP, estableciendo y manteniendo tablas de reenvío multicast de capa 2. Esto garantiza que los datos de grupos multicast se reenvíen únicamente a los hosts que se han unido al grupo multicast, evitando que tráfico multicast no deseado llegue a otros hosts.

    Estas opciones ayudan a optimizar el rendimiento y la eficiencia de la red, especialmente en entornos con tráfico multicast importante, como streaming de video o juegos en línea. Consulte [IGMP Snooping](../../interface_guide/igmp_snooping.md) para obtener más información.

## Sistema {#system}

En el menú lateral izquierdo del panel de administración web, vaya a **SYSTEM**.

=== "Overview"

    La página Overview ofrece una visión completa del estado actual del router y de sus métricas de rendimiento. En esta página puede ver:

    * CPU Average Load: Supervise la carga media de la CPU del router, lo que ayuda a evaluar el rendimiento e identificar posibles cuellos de botella.
    * Memory Usage: Compruebe cuánta memoria del router está en uso, lo que facilita la gestión de recursos.
    * Flash Usage: Consulte el uso del almacenamiento flash del router, asegurándose de que haya espacio suficiente para firmware y datos de configuración.
    * LED Control: Active o desactive las luces LED del router, lo que permite personalizar los indicadores visuales del dispositivo.
    * System Info: Acceda a información detallada sobre el sistema del router, incluida la versión del firmware, el tiempo de actividad y el estado de la red.

    Estas funciones proporcionan información y controles esenciales, ayudándole a gestionar y supervisar eficazmente el funcionamiento del router. Consulte [Overview](../../interface_guide/system_overview.md) para obtener más información.

=== "Upgrade"

    La página Upgrade se utiliza para actualizar el firmware del router a la versión más reciente, garantizando mejoras de rendimiento, seguridad y nuevas funciones. Esta página ofrece dos opciones de actualización:

    * Online Upgrade: Comprueba automáticamente en el servidor del fabricante si existe una versión más reciente del firmware. Puede instalarla si está disponible en línea.
    * Local Upgrade: Carga manualmente un archivo de firmware desde su ordenador para actualizar el router, proporcionando control sobre la versión y el momento de la actualización.

    Estas opciones le permiten mantener el router actualizado con las últimas mejoras y correcciones. Consulte [Upgrade](../../interface_guide/upgrade.md) para obtener más información.

=== "Scheduled Tasks"

    La página Scheduled Tasks le permite automatizar varias funciones del router según una programación predefinida, mejorando la comodidad y la eficiencia. Entre las funciones clave de esta página se incluyen:

    * LED Display Schedule: Establezca una programación para encender o apagar automáticamente las luces LED del router, reduciendo la contaminación lumínica en determinadas horas.
    * Schedule Reboot: Configure el router para reiniciarse automáticamente a intervalos especificados, lo que ayuda a mantener un rendimiento y una estabilidad óptimos.
    * 2.4GHz Wi-Fi Status Schedule: Establezca una programación para controlar la banda Wi-Fi de 2.4 GHz, lo que permite una mejor gestión de la disponibilidad de la red y del consumo energético.

    Estas opciones de programación le proporcionan un mayor control sobre el funcionamiento del router, garantizando que se adapte a sus necesidades y preferencias específicas. Consulte [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) para obtener más información.

<br>

=== "Admin Password"

    La página Admin Password le permite establecer o cambiar la contraseña de la interfaz administrativa del router, garantizando que solo los usuarios autorizados puedan acceder y modificar la configuración del router. Esta contraseña es fundamental para mantener la seguridad e integridad de la red, protegiéndola frente a accesos no autorizados y cambios de configuración. Consulte [Admin Password](../../interface_guide/admin_password.md) para obtener más información.

=== "Time Zone"

    La página Time Zone le permite establecer la zona horaria correcta para el router, garantizando que todas las tareas programadas, los registros y los eventos del sistema tengan marcas de tiempo precisas según su hora local. Esta configuración es fundamental para mantener registros exactos y para la correcta ejecución de configuraciones basadas en tiempo. Consulte [Time Zone](../../interface_guide/time_zone.md) para obtener más información.

=== "Toggle Button Settings"

    La página Toggle Button Settings le permite configurar el interruptor físico del router, lo que permite asignar funciones específicas al botón para un acceso y control rápidos. Esta función proporciona accesos directos prácticos para tareas y ajustes habituales, mejora la experiencia de uso y simplifica la gestión del router. Consulte [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) para obtener más información.

<br>

=== "Log"

    La página Log proporciona acceso a varios registros que documentan las actividades y los eventos del router, ayudando en la resolución de problemas y la supervisión del rendimiento. Esta página incluye:

    * System Log: Registros detallados de eventos y actividades a nivel del sistema.
    * Kernel Log: Registros relacionados con las operaciones y eventos del kernel.
    * Crash Log: Registros de fallos del sistema y errores, útiles para diagnosticar problemas críticos.
    * Cloud Log: Registros de interacciones y actividades relacionadas con los servicios GoodCloud integrados en el router.
    * Nginx Log: Registros del servidor web Nginx, si lo utiliza el router, que detallan el tráfico web y las operaciones del servidor.

    Además, la página incluye un botón Export Log, que le permite exportar todos los registros recopilados para que el soporte técnico los analice. Esta función es muy valiosa para diagnosticar problemas complejos y obtener asistencia profesional. Consulte [Log](../../interface_guide/log.md) para obtener más información.

=== "Reset Firmware"

    La página Reset Firmware le permite restablecer la versión actual del firmware del router a su configuración predeterminada, borrando todas las configuraciones personalizadas. Este proceso restaurará el router a la configuración predeterminada de la versión de firmware actualmente instalada. Esto puede resultar útil para solucionar problemas persistentes o para comenzar de nuevo con la configuración predeterminada del firmware actual. Consulte [Reset Firmware](../../interface_guide/reset_firmware.md) para obtener más información.

=== "Advanced Settings"

    La página Advanced Settings proporciona acceso a opciones de configuración avanzadas a través de la interfaz OpenWrt LuCI, permitiendo a los usuarios experimentados ajustar con precisión la configuración y las funciones del router más allá de las opciones de la interfaz básica. Esto incluye configuraciones detalladas de red, ajustes del firewall y otras personalizaciones avanzadas del sistema. Consulte [Advanced Settings](../../interface_guide/advanced_settings.md) para obtener más información.
