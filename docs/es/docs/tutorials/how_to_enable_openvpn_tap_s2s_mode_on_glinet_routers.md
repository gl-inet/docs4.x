# Cómo habilitar el modo OpenVPN TAP-S2S en routers GL.iNet {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

El modo OpenVPN TAP-S2S (sitio a sitio) conecta las LAN de dos routers GL.iNet mediante un túnel OpenVPN.

TAP-S2S resulta útil cuando necesita:

- Conectar dos LAN independientes para que los dispositivos de ambas puedan comunicarse entre sí.
- Enrutar el tráfico de Internet de la LAN del cliente a través del router servidor.

En este tutorial, el **GL-MT6000** actúa como router servidor OpenVPN y el **GL-X3000** como router cliente OpenVPN.

## TAP-S2S frente a modo TUN {#tap-s2s-vs-tun-mode}

En OpenVPN, TAP utiliza un puente Ethernet de capa 2, mientras que TUN utiliza enrutamiento IP de capa 3.

Sus topologías de red son las siguientes:

![Topología de red TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(Topología de red TAP-S2S)</small>

![Topología de red TUN](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(Topología de red TUN)</small>

La siguiente tabla muestra las principales diferencias.

| Comportamiento | Modo TAP-S2S | Modo TUN |
|---|---|---|
| Acceder al panel de administración del GL-MT6000 desde la LAN del GL-X3000 | No utiliza una dirección IP virtual | Utiliza una dirección IP virtual |
| Acceder al panel de administración del GL-X3000 desde la LAN del GL-X3000 | Utiliza una dirección IP virtual | No utiliza una dirección IP virtual |
| Acceder desde la LAN del GL-X3000 a un dispositivo de la LAN del GL-MT6000 mediante la IP del dispositivo de destino | Acceso directo | Requiere enrutamiento o configuración adicional |
| Acceso a Internet desde la red del GL-X3000 | El tráfico pasa por el GL-MT6000 | El tráfico utiliza directamente la conexión a Internet del GL-X3000 |
| Política VPN aplicada a la red del cliente | Se aplica la política del GL-MT6000 | Puede aplicarse la política del GL-X3000 |

Elija TAP-S2S si necesita comunicación directa entre las dos LAN. Elija el modo TUN si necesita acceso VPN enrutado y políticas de red independientes en el cliente.

## Requisitos previos {#prerequisites}

Antes de comenzar:

- Ambos routers deben utilizar firmware v4.5 o posterior. Para obtener la mejor compatibilidad y las últimas correcciones, actualice ambos routers al firmware más reciente.
- El router servidor debe tener una dirección IP pública.
- El router servidor debe ejecutar el servidor OpenVPN.
- El router cliente debe ejecutar el cliente OpenVPN.
- Asegúrese de que ambos routers estén conectados a Internet.

## Configurar el servidor OpenVPN {#set-up-openvpn-server}

1. Inicie sesión en el panel de administración web del GL-MT6000 y vaya a **VPN** -> **OpenVPN Server**.

2. Seleccione **TAP-S2S** como modo del dispositivo y haga clic en **Apply**.

    ![Seleccionar el modo TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Haga clic en **Export Client Configuration** en la parte inferior de la página OpenVPN Server.

    ![Exportar la configuración del cliente](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    En la ventana emergente, haga clic en **Export** para descargar un archivo de configuración del cliente que utilizará más adelante.

    ![Descargar la configuración del cliente](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "Consejo"

        1. La dirección que se muestra arriba es la dirección del servidor utilizada en la configuración VPN. Puede ser la dirección IP pública del servidor, un dominio DDNS o la IP WAN actual.

        2. Si la IP pública de su servidor cambia con frecuencia, puede habilitar DDNS para utilizar un dominio DDNS como dirección del servidor.

        3. Desde el firmware v4.8, puede elegir la dirección del servidor entre la IP pública, el dominio DDNS y la IP WAN actual. Al cambiarla, la dirección del servidor en el archivo de configuración se actualiza simultáneamente.

4. Haga clic en **Start** en la esquina superior derecha para iniciar el servidor.

    ![Iniciar el servidor](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## Configurar el cliente OpenVPN {#set-up-openvpn-client}

1. Inicie sesión en el panel de administración web del GL-X3000, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **OpenVPN** en la esquina superior derecha. En firmware v4.8 y anteriores, vaya a **VPN** -> **OpenVPN Client**.

2. Haga clic en **Add Manually**.

    ![Añadir el cliente manualmente](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. Se creará automáticamente un grupo en la barra lateral izquierda. Asigne un nombre descriptivo al grupo y haga clic en el icono de verificación.

    Cargue el archivo de configuración en el área de carga de la derecha.

    ![Cargar la configuración](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Espere a que el archivo de configuración supere la verificación y haga clic en **Apply**.

    ![Aplicar la configuración cargada](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. El archivo de configuración se cargará en este router cliente. Haga clic en el icono de tres puntos de la derecha y después en **Start** para iniciar una conexión.

    ![Iniciar la conexión](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## Verificar la conexión {#verify-the-connection}

Una vez establecida la conexión TAP-S2S, la LAN principal del router cliente se conecta mediante un puente a la LAN del router servidor. Los dispositivos configurados para obtener una dirección IP automáticamente deberían recibirla del servidor DHCP del router servidor.

Puede verificar la conexión mediante los siguientes métodos.

??? note "Comprobar el estado de la VPN"

    En el router cliente, vaya a **VPN** -> **VPN Dashboard** y confirme que la conexión OpenVPN esté activa.

??? note "Comprobar la dirección IP del router cliente"

    La dirección IP del router cliente cambia cuando TAP-S2S está conectado. Para encontrar su nueva dirección IP, inicie sesión en el panel de administración web del router servidor y vaya a **Clients**.

    Localice el router cliente y compruebe la dirección IP asignada, como se muestra a continuación.

    ![Nueva dirección IP del cliente](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    Si se produce alguna de las siguientes situaciones, el router cliente volverá a su estado de red anterior y se restaurará su dirección IP original.

    - El router servidor pierde su conexión de red.
    - Se desactiva el servidor OpenVPN en el panel de administración web del router servidor.
    - Se desactiva el cliente OpenVPN en el panel de administración web del router cliente.

??? note "Comprobar la configuración de red de un dispositivo conectado"

    En un ordenador conectado a la LAN principal del router cliente, compruebe la dirección IP, la máscara de subred y la puerta de enlace predeterminada.

    El ordenador debería tener una dirección IP en la subred LAN del router servidor y utilizar la dirección IP LAN del router servidor como puerta de enlace predeterminada.

    Si el ordenador sigue teniendo una dirección de la subred original del router cliente, vuelva a conectarlo a la red o renueve su concesión DHCP.

??? note "Probar el acceso entre los dos sitios"

    Desde un dispositivo conectado a la LAN del router cliente, acceda a un dispositivo de la LAN del router servidor mediante la dirección IP del dispositivo de destino. Por ejemplo, abra la interfaz web de un NAS u otro servicio local disponible.

    Repita la prueba en sentido contrario para verificar el acceso bidireccional.

    También puede utilizar `ping` si el dispositivo de destino permite solicitudes de eco ICMP. Un ping fallido por sí solo no indica necesariamente un problema de VPN, ya que el firewall del dispositivo de destino puede bloquear estas solicitudes.

## Limitaciones {#limitations}

TAP-S2S solo admite el modo **Global Proxy**. Las políticas VPN configuradas en el router cliente no se aplican mientras TAP-S2S está habilitado. El tráfico de Internet de la red del cliente sigue la política VPN configurada en el router servidor.

Cuando el túnel OpenVPN se establece en modo TAP-S2S, las siguientes funciones no están disponibles en el router cliente:

- VPN server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
