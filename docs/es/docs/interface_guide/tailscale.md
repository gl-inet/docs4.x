# Tailscale {#tailscale}

Tailscale es un servicio VPN que hace que los dispositivos y aplicaciones que posee sean accesibles desde cualquier lugar del mundo, de forma segura y sencilla. Para obtener más información sobre Tailscale, visite el [sitio web oficial de Tailscale](https://tailscale.com/){target="_blank"}.

La función Tailscale en los routers GL.iNet, disponible desde el firmware v4.2, permite que el router se una a una red virtual de Tailscale. Una vez conectado, podrá acceder al router de forma remota, incluidos sus recursos WAN y LAN.

**Nota**:

1. Como Tailscale se basa en WireGuard, no se recomienda usar Tailscale al mismo tiempo que cualquiera de las siguientes funciones o servicios, ya que puede causar conflictos de enrutamiento: OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp y GoodPAS.

2. Esta función se encuentra actualmente en fase beta y puede presentar algunos errores.

3. Algunos modelos, aunque ejecuten el firmware v4.2 o superior, no admiten Tailscale por memoria insuficiente.

## Modelos compatibles {#supported-models}

??? "Modelos compatibles"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Modelos no compatibles"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Configurar la red Tailscale {#set-up-tailscale-network}

A continuación se muestra un ejemplo con el GL-MT3000.

1. Vincule sus dispositivos.

   Primero registre una cuenta de Tailscale y, a continuación, vincule uno o dos dispositivos, por ejemplo un smartphone o un portátil, a su cuenta de Tailscale para realizar pruebas.

   Después de la vinculación, podrá ver sus dispositivos y su estado en la consola Tailscale Admin.

   ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Habilite Tailscale en el router GL.iNet.

   Inicie sesión en el panel de administración web del router y vaya a **APPLICATIONS** -> **Tailscale**.

   ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

   Active Tailscale y luego haga clic en **Apply**.

   ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. Después de un momento, la interfaz mostrará un **Device Bind Link**. Haga clic en ese enlace.

   ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

   En la ventana emergente se mostrará un enlace de Tailscale. Haga clic en el enlace para ir al sitio web de Tailscale e iniciar sesión.

   ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

   Una vez iniciada la sesión, se le pedirá que confirme el dispositivo que desea conectar. Haga clic en **Connect**.

   ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

   Cuando la conexión se realice correctamente, será redirigido automáticamente a la consola Tailscale Admin. Podrá ver que la dirección IP del GL-MT3000 es `100.91.130.16`. Ahora puede usar esta IP para acceder al router.

   ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Probar la conectividad.

   En los dispositivos conectados a la misma red Tailscale, puede probar la conectividad de las tres formas siguientes.
   - Usar el comando ping

     ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

   - Acceder al router mediante SSH

     ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

   - Acceder al panel de administración web

     ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Anunciar subredes WAN {#advertise-wan-subnets}

**Nota**: En el firmware v4.8 y versiones anteriores, esta función se llama **Allow Remote Access WAN**.

Si esta opción está habilitada, se podrá acceder a los recursos del lado WAN del dispositivo a través de la red virtual de Tailscale. Las rutas solo surtirán efecto después de aprobarse en la consola Tailscale Admin.

Por ejemplo, como se muestra en la topología siguiente, si esta función está habilitada, puede acceder al `GL-BE9300` mediante su dirección IP (`192.168.8.1`) desde el portátil de Holly `gl-inet-07`. Esto se debe a que el `GL-BE9300` es el dispositivo de nivel superior del `GL-MT3000`, y este último está conectado a la misma red Tailscale que `gl-inet-07`.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Siga estos pasos para configurar **Advertise WAN Subnets**.

1. Inicie sesión en el panel de administración web del router y vaya a **APPLICATIONS** -> **Tailscale**.

    Habilite **Advertise WAN Subnets** y haga clic en **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Vaya a la consola Tailscale Admin y verá una alerta indicando que el GL-MT3000 tiene subredes.

    Haga clic en el icono de tres puntos situado a la derecha del GL-MT3000 y seleccione **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    En la ventana emergente, seleccione la subred WAN del router (`192.168.8.0/24` en este ejemplo) y haga clic en **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    A continuación, la etiqueta **Subnets** bajo **GL-MT3000** se volverá azul.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Ahora puede acceder al GL-BE9300 mediante su dirección IP (`192.168.8.1`) desde otros dispositivos. De hecho, puede acceder a todos los dispositivos dentro de la subred `192.168.8.0/24`.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Anunciar subredes LAN {#advertise-lan-subnets}

**Nota**: En el firmware v4.8 y versiones anteriores, esta función se llama **Allow Remote Access LAN**.

Si esta opción está habilitada, se podrá acceder a los recursos del lado LAN del dispositivo a través de la red virtual de Tailscale. Las rutas solo surtirán efecto después de aprobarse en la consola Tailscale Admin.

Por ejemplo, como se muestra en la topología siguiente, si esta opción está habilitada, puede acceder al `GL-MT3000` mediante su dirección IP (`192.168.8.165`) desde el portátil de Holly `gl-inet-07`. Esto se debe a que el `GL-BE9300` y `gl-inet-07` están conectados a la misma red Tailscale.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Siga estos pasos para configurar **Advertise LAN Subnets**.

1. Inicie sesión en el panel de administración web del router y vaya a **APPLICATIONS** -> **Tailscale**.

    Habilite **Advertise LAN Subnets** y haga clic en **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Vaya a la consola Tailscale Admin y verá una alerta indicando que el GL-BE9300 tiene subredes.

    Haga clic en el icono de tres puntos situado a la derecha del GL-BE9300 y seleccione **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    En la ventana emergente, seleccione la subred LAN del router (`192.168.8.0/24` en este ejemplo) y haga clic en **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    A continuación, la etiqueta **Subnets** bajo **GL-BE9300** se volverá azul.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. Una vez aprobada la ruta de subred, puede acceder a los dispositivos de la subred `192.168.8.0/24` desde otro dispositivo de la misma red Tailscale, siempre que el dispositivo de destino permita el servicio solicitado.

    Por ejemplo, puede conectarse al GL-MT3000 mediante SSH en `192.168.8.165`, como se muestra a continuación.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Custom Exit Nodes {#custom-exit-nodes}

De forma predeterminada, Tailscale actúa como una red superpuesta: solo enruta tráfico entre dispositivos que ejecutan Tailscale y no procesa su tráfico de Internet público, por ejemplo, cuando navega por sitios web como Google.

Sin embargo, puede haber situaciones en las que quiera que Tailscale enrute también su tráfico de Internet público. Por ejemplo, si está fuera de casa o viajando al extranjero y necesita acceder a servicios en línea, como la banca electrónica, que solo están disponibles en su país de origen, puede configurar su portátil doméstico (`gl-inet-07`) con IP pública como Exit Node y hacer que otros dispositivos del mismo Tailnet —como el `GL-BE9300` y el `GL-MT3000` que aparecen en la imagen inferior— envíen su tráfico a través de él. Así, todo su tráfico público de Internet se reenviará a través del Exit Node.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

Cuando todo el tráfico se enruta a través de un Exit Node, en la práctica se están utilizando las rutas predeterminadas (0.0.0.0/0, ::/0), lo que funciona de forma similar a una conexión VPN tradicional.

En resumen, un Exit Node enruta el tráfico saliente de Internet de sus dispositivos del Tailnet y actúa, en la práctica, como un servidor VPN. Cuando se conecta a un Exit Node, todo el tráfico de Internet que no es de Tailscale parece originarse desde su ubicación, lo que puede ayudarle a acceder a contenido restringido geográficamente y mejorar su privacidad en línea. El dispositivo que se encarga de reenviar ese tráfico se denomina “exit node”.

**Nota**: Si el servidor DNS del router usa una dirección IP privada accesible solo desde la red local, puede perder la conectividad a Internet al usar un Exit Node. Para solucionarlo, inicie sesión en el router, vaya a **NETWORK** -> **DNS** y configure manualmente un servidor DNS público, como `8.8.8.8`.

---

En el siguiente ejemplo, un router GL.iNet **GL-MT3000** y un portátil doméstico **gl-inet-07** están en el mismo Tailnet.

A continuación se indican los pasos para configurar gl-inet-07 como Exit Node. Para consultar un método alternativo de configuración de Exit Nodes personalizados, consulte [Enmascaramiento de IP](#ip-masquerading).

1. Habilite y apruebe las rutas de subred LAN del router.

    En el panel de administración web del GL-MT3000, vaya a **APPLICATIONS** -> **Tailscale**, habilite **Advertise LAN Subnets** y haga clic en **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Abra la consola Tailscale Admin, haga clic en el icono de tres puntos junto al GL-MT3000 y seleccione **Edit route settings**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    En la ventana emergente, apruebe las rutas de subred LAN del router y haga clic en **Save**.

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. En el dispositivo que quiera usar como Exit Node, por ejemplo gl-inet-07 en este caso, seleccione **Run exit node**. A continuación se muestra un ejemplo en Windows.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    A continuación, haga clic en **Yes**.

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. En la consola Tailscale Admin, haga clic en el icono de tres puntos situado a la derecha de gl-inet-07 y seleccione **Edit exit node**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    En la ventana emergente, seleccione **Allow exit node routing for gl-inet-07** y haga clic en **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Inicie sesión en el panel de administración web del GL-MT3000, vaya a **APPLICATIONS** -> **Tailscale** y habilite **Custom Exit Node**.

    Haga clic en el botón de actualización, seleccione en el menú desplegable la dirección IP de gl-inet-07 y haga clic en **Apply**.

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    A partir de ese momento, los dispositivos conectados al router enrutarán su tráfico a través del Exit Node para acceder a Internet, y todo el tráfico de Internet parecerá originarse desde la ubicación del Exit Node.

5. **Solución de problemas**: Después de habilitar **Custom Exit Node**, si los dispositivos conectados al router GL.iNet no pueden acceder a Internet, compruebe si las rutas de subred LAN del router están habilitadas en la consola Tailscale Admin.

    Puede aparecer un aviso correspondiente en el panel de administración web del router, como se muestra a continuación.

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    Para resolverlo, habilite las rutas de subred del router en la consola Tailscale Admin, tal como se indica en el **Paso 1** anterior.

## Run Exit Node {#run-exit-node}

> Esta función se introdujo en el firmware v4.9.

Ejecutar un nodo de salida en el router permite que otros dispositivos del tailnet enruten todo su tráfico saliente de Internet a través de la IP pública de este router.

En la topología siguiente, un portátil está en Boston y el router GL-MT3000 está en Hong Kong. Ambos se han añadido al mismo tailnet de Tailscale. Si configura el GL-MT3000 como nodo de salida, todo el tráfico saliente del portátil saldrá a Internet a través de este router de Hong Kong, y la IP pública externa del portátil se resolverá como una dirección IP de Hong Kong en lugar de una de Boston.

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Consejo**: Recomendamos deshabilitar la caducidad de la clave del nodo de salida para evitar interrupciones cuando expire la clave de autenticación.*

Siga estos pasos para configurar el GL-MT3000 como Exit Node.

1. Añada el GL-MT3000 y el portátil de viaje al mismo tailnet de Tailscale.

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. En el panel de administración web del GL-MT3000, habilite **Run Exit Node** y haga clic en **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. En la consola Tailscale Admin aparecerá la etiqueta "Exit Node" bajo el GL-MT3000.

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Haga clic en el icono de tres puntos junto al GL-MT3000 y seleccione **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. En la ventana emergente, seleccione **Allow exit node routing for gl-mt3000** y haga clic en **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    Una vez aplicados los cambios, la etiqueta Exit Node bajo el GL-MT3000 se volverá azul.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Deshabilite la caducidad de la clave.

    Como función de seguridad, los usuarios deben volver a autenticarse periódicamente en cada uno de sus dispositivos. Para evitar interrupciones de conectividad cuando caduque la clave de autenticación del nodo de salida, recomendamos deshabilitar la caducidad de la clave para el nodo de salida. Haga clic [aquí](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"} para obtener más detalles sobre la caducidad de claves.

    Haga clic en el icono de tres puntos situado a la derecha del GL-MT3000 y seleccione **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    Una vez aplicados los cambios, aparecerá la etiqueta "Expiry disabled" bajo el GL-MT3000.

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Seleccione GL-MT3000 como nodo de salida para el portátil de viaje.

    Ejecute Tailscale en el portátil de viaje. El icono de Tailscale aparecerá en la bandeja del sistema, en la esquina inferior derecha.

    Haga clic con el botón derecho en el icono, haga clic en **Exit nodes** y seleccione **gl-mt3000**.

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    A partir de ahora, todo el tráfico saliente de este portátil de viaje saldrá a Internet a través del GL-MT3000.

8. Pruebe la conectividad.

    1. En el portátil de viaje, abra un navegador web y visite [ipcheck.ing](https://ipcheck.ing/){target="_blank"} u otro sitio de consulta de IP. La página mostrará la dirección IP pública perteneciente al nodo de salida de Tailscale, confirmando que el portátil accede a Internet mediante ese nodo de salida, en este ejemplo el GL-MT3000 ubicado en Hong Kong.

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Pulse `Win+R`, escriba `cmd` para abrir el símbolo del sistema y ejecute `tracert google.com` para trazar las rutas del tráfico saliente. La salida del comando enumera todos los saltos de enrutamiento del tráfico de Internet. Si está configurado correctamente, el primer salto debería mostrar `100.79.239.16` (la dirección IP de Tailscale del MT3000), como se muestra a continuación, lo que indica que el tráfico saliente de Internet se enruta a través de este router.

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Desconecte el nodo de salida para una prueba comparativa.

        Haga clic con el botón derecho en el icono de Tailscale en la bandeja del sistema, en la esquina inferior derecha, haga clic en **Exit nodes** y seleccione **None** para dejar de usar el nodo de salida.

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Abra una nueva pestaña del navegador y visite [ipcheck.ing](https://ipcheck.ing/){target="_blank"} u otro servicio de consulta de IP. Ahora se mostrará la IP pública nativa del portátil, lo que demuestra que el dispositivo está usando la conexión local a Internet, Boston en este ejemplo.

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

Para obtener más información, consulte [Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}.

## Enmascaramiento de IP {#ip-masquerading}

**Nota**: Esta función se incorporó en el firmware v4.9.

El enmascaramiento de IP es un mecanismo de enmascaramiento de direcciones de red. Al habilitar esta opción en el router, las direcciones IP de origen de los paquetes de los clientes LAN se sustituyen automáticamente por la dirección IP de la interfaz Tailscale del router. De este modo, los demás nodos de la red Tailscale reconocen todo el tráfico reenviado por el router de subred como procedente del propio router, y no del cliente LAN original.

Se recomienda usar el enmascaramiento de IP en los siguientes casos:

- Al configurar un Exit Node personalizado, si prefiere no configurar rutas de subred en la consola Tailscale Admin y quiere que el router reenvíe todo el tráfico de los clientes de una forma más sencilla.

- Cuando sus dispositivos LAN no pueden instalar Tailscale, pero necesitan acceder a redes Tailscale a través del router.

En el siguiente ejemplo, los routers GL.iNet GL-BE9300 y GL-MT3000 están en el mismo Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Siga estos pasos para configurar un **Exit Node personalizado** en el GL-BE9300.

1. Inicie sesión en el panel de administración web del GL-BE9300, vaya a **APPLICATIONS** -> **Tailscale**, habilite **IP Masquerading** y haga clic en **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    Cuando el enmascaramiento de IP está habilitado, no es necesario configurar rutas de subred en la consola Tailscale Admin. Los clientes LAN conectados al router pueden acceder directamente a la red Tailscale mediante la IP virtual de Tailscale del router.

    En este ejemplo, el GL-BE9300 (`100.90.133.4`) y el GL-MT3000 (`100.79.239.16`) tienen direcciones IP virtuales de Tailscale. Si un PC está conectado al GL-BE9300, puede acceder directamente al panel de administración web del GL-MT3000 usando la IP de la interfaz Tailscale del GL-BE9300 como dirección de origen.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Seleccione el dispositivo que quiera usar como Exit Node, por ejemplo el GL-MT3000 en este caso, y habilite **Run exit node**.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    A continuación, haga clic en **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. En la consola Tailscale Admin, configure el GL-MT3000 como Exit Node.

    Haga clic en el icono de tres puntos situado a la derecha del GL-MT3000 y seleccione **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    En la ventana emergente, seleccione **Allow exit node routing for gl-mt3000** y haga clic en **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    Una vez aplicados los cambios, la etiqueta Exit Node bajo el GL-MT3000 se volverá azul.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. Para evitar interrupciones de la conexión cuando caduque la clave de autenticación del Exit Node, puede habilitar **Disable Key Expiry**.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    Una vez aplicados los cambios, aparecerá la etiqueta "Expiry disabled" bajo el GL-MT3000.

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Regrese al panel de administración web del GL-BE9300, vaya a **APPLICATIONS** -> **Tailscale** y habilite **Custom Exit Nodes**. Haga clic en el botón de actualización, seleccione la dirección IP del GL-MT3000 en el menú desplegable y haga clic en **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

Una vez completada la configuración, los dispositivos conectados al router GL-BE9300 enrutarán su tráfico a través del Exit Node GL-MT3000 para acceder a Internet, y todo el tráfico de Internet parecerá proceder de la ubicación del Exit Node.

---

¿Todavía tiene preguntas? Visite nuestro [foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
