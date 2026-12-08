# GoodPAS {#goodpas}

**Nota**: El contenido de esta página se aplica al firmware **v4.11.1** y posteriores. Si su dispositivo ejecuta otra versión de firmware, use el selector siguiente para abrir la guía correspondiente.

<div class="gl-link-select" data-label="Versión de firmware" data-placeholder="Firmware v4.11.1 y posteriores" markdown="1">

- [Firmware v4.11.0 y anteriores](goodpas.md)

</div>

---

En el menú lateral izquierdo del panel de administración web, vaya a **CLOUD SERVICES** -> **GoodPAS**.

GoodPAS es una solución avanzada de acceso remoto privado de GL.iNet que combina hardware y software. En los routers GL.iNet, GoodPAS utiliza el protocolo AmneziaWG con ofuscación de tráfico integrada para ofrecer conexiones estables y seguras para el acceso remoto en cualquier momento y lugar.

GoodPAS establece conexiones seguras entre un nodo principal y uno o varios nodos cliente. El nodo principal da acceso a su red local y sirve como nodo de salida a Internet para los nodos cliente. El tráfico de Internet de los nodos cliente sale por la red del nodo principal y utiliza su dirección IP pública.

Los routers domésticos y los adaptadores GoodPAS solo pueden funcionar como nodos principales. Los routers de viaje y los dispositivos que ejecutan la aplicación GoodPAS solo pueden funcionar como nodos cliente.

Puede emparejar los nodos cliente con el nodo principal mediante un código de acceso temporal generado por el nodo principal, sin necesidad de crear una cuenta ni iniciar sesión. Así puede acceder fácilmente a su red doméstica cuando viaja o trabaja a distancia.

**Nota**:

1. Para conectar un dispositivo que ejecuta la aplicación GoodPAS (nodo cliente) a un router (nodo principal), el router debe ejecutar el firmware v4.11.1 o posterior.

2. Se recomienda evitar el uso simultáneo de GoodPAS y cualquiera de estas funciones, ya que puede provocar conflictos de enrutamiento: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale y Tor.

3. Mientras GoodPAS esté habilitado, la función Network Mode no estará disponible.

4. Cuando está habilitado, GoodPAS tiene la máxima prioridad de enrutamiento y no se puede encadenar con el cliente VPN.

    Por ejemplo, si los routers A y B establecen una red GoodPAS y el router B es el nodo de salida, el tráfico reenviado por GoodPAS saldrá a Internet a través de la IP pública de la WAN del router B, incluso si el cliente VPN está habilitado en ese router. Ese tráfico no pasará por el túnel del cliente VPN del router B.

## Configuración rápida {#quick-setup}

En este ejemplo se utilizan **Flint 2 (GL-MT6000)** y **Beryl AX (GL-MT3000)** para configurar una red GoodPAS.

Flint 2 actuará como router doméstico (nodo principal) y Beryl AX como router de viaje (nodo cliente). Beryl AX enviará el tráfico de red a Flint 2 para acceder a Internet.

![Topología](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Configure la conexión a Internet de Flint 2.

    Inicie sesión en el panel de administración web de Flint 2 y vaya a **INTERNET**. Conecte el router a Internet mediante uno de los métodos compatibles: **Ethernet**, **Repeater**, **Tethering** o **Cellular**.

    En la imagen siguiente, Flint 2 está conectado por cable Ethernet al módem del proveedor de Internet (Hong Kong Broadband Network Ltd).

    ![Conexión a Internet del router doméstico](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Genere un código de acceso.

    En el panel de administración web de Flint 2, vaya a **CLOUD SERVICES** -> **GoodPAS**. Haga clic en **Get Started**.

    ![Nodo principal](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    En **Client Invitations**, haga clic en **Generate Access Code**.

    ![Opción para generar un código de acceso](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    Se generará un código de acceso que podrá usar para conectar un router de viaje GL.iNet o un dispositivo que ejecute la aplicación GoodPAS a este nodo principal.

    Si usa la aplicación GoodPAS en un dispositivo móvil, también puede escanear el código QR para conectarse.

    **Nota**: El código de acceso es válido durante **30** minutos. Cuando caduque, deberá generar uno nuevo. Puede haber hasta 5 códigos de acceso pendientes a la vez. Si alcanza el límite, elimine un código sin usar antes de generar otro.

    ![Código de acceso generado](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Configure la conexión a Internet de Beryl AX.

    Inicie sesión en el panel de administración web de Beryl AX y vaya a **INTERNET**. Conecte el router a Internet mediante uno de los métodos compatibles: **Ethernet**, **Repeater**, **Tethering** o **Cellular**.

    En la imagen siguiente, Beryl AX está conectado al punto de acceso personal de un iPhone 17 situado en Shenzhen, que utiliza la red de China Unicom de la provincia de Guangdong.

    ![Conexión del router de viaje](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Introduzca el código de acceso.

    En el panel de administración web de Beryl AX, vaya a **CLOUD SERVICES** -> **GoodPAS**. Haga clic en **Get Started**.

    ![Nodo cliente](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Introduzca el código de acceso obtenido en el paso 2.

    ![Introducción del código de acceso](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Espere a que finalice la verificación.

    ![Verificación en curso](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX se conectará a Flint 2. Ya puede navegar por Internet de forma segura a través de su red doméstica.

5. Gestione la conexión GoodPAS.

    En el router de viaje, puede consultar el estado de la conexión, realizar una prueba de velocidad del enlace y sincronizar los ajustes de Wi-Fi.

    ![Conexión establecida en el router de viaje](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    En el router doméstico, también puede consultar los dispositivos conectados y la duración de sus conexiones, desconectar dispositivos y gestionar los códigos de acceso caducados.

    ![Conexión establecida en el router doméstico](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## Comprobar la conectividad {#test-connectivity}

1. Conecte un portátil o un teléfono a la red Wi-Fi de Beryl AX.

2. Abra un navegador y visite [ipcheck.ing](https://ipcheck.ing/){target="_blank"} u otro sitio de consulta de direcciones IP.

    El sitio mostrará la dirección IP pública que utiliza Flint 2. Esto indica que Beryl AX está accediendo a Internet a través de Flint 2.

    ![Consulta de la dirección IP de Flint 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Desconecte GoodPAS en Beryl AX y actualice la página web para repetir la consulta de la dirección IP.

    El sitio mostrará la dirección IP pública que utiliza Beryl AX. Esto indica que Beryl AX está accediendo a Internet a través de su red local.

    ![Consulta de la dirección IP de Beryl AX](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Prueba de velocidad del enlace {#link-speed-test}

Puede usar **Link Speed Test** para medir la velocidad de la conexión entre el nodo principal y el nodo cliente a través del enlace GoodPAS.

**Nota**: Esta prueba mide la tasa de transferencia del enlace GoodPAS. La velocidad de la conexión a Internet queda fuera de la medición.

![Prueba de velocidad del enlace](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Haga clic en **Run Speedtest** y espere los resultados, como se muestra a continuación.

![Resultados de la prueba de velocidad](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency**: Retardo de la conexión, medido en milisegundos (ms).

- **Link Speed**: Velocidad de la conexión, medida en megabits por segundo (Mbps).

- **Last Time**: Fecha y hora de la última prueba.

## Sincronizar los ajustes de Wi-Fi {#sync-wireless-settings}

**Sync Wireless Settings** permite que el router de viaje (nodo cliente) obtenga los nombres (SSID) y las contraseñas de las redes Wi-Fi del router doméstico (nodo principal). Los dispositivos que tengan guardadas esas credenciales pueden conectarse sin que tenga que introducir otro nombre de red Wi-Fi ni otra contraseña.

**Nota**: Esta función solo está disponible en los routers configurados como nodos cliente.

En esta sección, haga clic en **Get Now** para obtener las redes Wi-Fi disponibles en el router doméstico.

![Opción para obtener las redes Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Seleccione una o varias redes para sincronizarlas. Por ejemplo, seleccione solo la red de 5 GHz del router doméstico para aplicar su nombre y contraseña a la red de 5 GHz del router de viaje. Haga clic en **Sync**.

![Selección de las redes Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

La red Wi-Fi sincronizada aparecerá en esta sección, como se muestra a continuación.

![Red Wi-Fi sincronizada](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

También puede ir a la página **WIRELESS** del router de viaje para comprobar los ajustes de Wi-Fi actualizados. Las redes que no haya seleccionado conservarán sus ajustes.

![Ajustes de Wi-Fi actualizados](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. La sincronización modifica únicamente las redes Wi-Fi seleccionadas en el router de viaje. Los dispositivos conectados a esas redes pueden desconectarse y tener que volver a conectarse con las credenciales sincronizadas.

    2. Si desconecta o restablece GoodPAS en el router de viaje, tendrá que restaurar manualmente los ajustes de Wi-Fi anteriores en la página **WIRELESS**.

## Modo de acceso {#access-mode}

En el router de viaje, despliegue **Access Mode** para habilitar o deshabilitar **Visible on LAN** según sea necesario.

![Opción de visibilidad en la LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Habilitado**: Sus dispositivos pueden comunicarse directamente con los dispositivos locales y todo el tráfico de Internet sigue pasando por el túnel seguro. Es posible que el acceso a la red local del nodo principal no esté disponible.

- **Deshabilitado**: Sus dispositivos permanecen ocultos para los demás dispositivos de la red local del nodo cliente. Es posible que servicios locales como CarPlay, el uso compartido de pantalla y la conectividad domótica dejen de funcionar. Puede acceder a la red local del nodo principal y todo el tráfico de Internet pasa por el túnel seguro.

## Preguntas frecuentes {#faq}

1. **¿Qué formato tiene el código de acceso dinámico y durante cuánto tiempo es válido?**

    El código consta de 8 letras mayúsculas y es válido durante **30** minutos.

2. **¿Puedo compartir el mismo código de acceso con varios dispositivos?**

    Cada código de acceso permite conectar un solo dispositivo. Para conectar otro dispositivo, genere un código de acceso nuevo.

3. **¿Qué ocurre si elimino un nodo cliente de la lista de clientes de GoodPAS en el nodo principal?**

    El nodo cliente se desconectará de GoodPAS y accederá a Internet a través de su red local. Para volver a conectarlo, genere un código de acceso nuevo en el nodo principal e introdúzcalo en el nodo cliente.

4. **¿En qué situación queda pendiente la conexión del router de viaje?**

    La conexión quedará pendiente si el nodo principal pierde el acceso a Internet.

5. **¿Para qué sirve el botón Reset en la esquina superior derecha de la página GoodPAS del router de viaje?**

    Borra todos los ajustes de GoodPAS del router de viaje y desconecta el enlace seguro. El router de viaje volverá a la página **GoodPAS**. Esta acción es irreversible.

    ![Restablecimiento de GoodPAS en el nodo cliente](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **¿Qué ocurre con el router de viaje si restablezco GoodPAS en el router doméstico?**

    Al restablecer GoodPAS en el router doméstico, los clientes conectados se eliminarán y accederán a Internet por sus redes locales. El router doméstico volverá a la página **GoodPAS**.

    ![Restablecimiento de GoodPAS en el nodo principal](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **¿Por qué los dispositivos que ejecutan la aplicación GoodPAS no pueden conectarse a mi router doméstico?**

    Compruebe que el router doméstico ejecuta el firmware v4.11.1 o posterior y que el código de acceso sigue vigente y sin usar. Si el código ya se ha usado o ha caducado, genere uno nuevo.

---

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
