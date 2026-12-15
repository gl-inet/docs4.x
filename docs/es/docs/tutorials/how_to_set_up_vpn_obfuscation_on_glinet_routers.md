# Cómo configurar VPN Obfuscation en los routers GL.iNet {#how-to-set-up-vpn-obfuscation-on-glinet-routers}

**Nota**: Los routers GL.iNet admiten AmneziaWG con el firmware v4.9 o posterior. Actualice primero el router a una versión de firmware compatible.

Este tutorial presenta dos escenarios para configurar la ofuscación de AmneziaWG en routers GL.iNet.

## Usar dos routers GL.iNet {#using-two-glinet-routers}

Este escenario utiliza dos routers GL.iNet para establecer una conexión VPN ofuscada mediante el protocolo AmneziaWG.

- Brume 3 (GL-MT5000): actúa como servidor VPN para uso doméstico.
- Beryl AX (GL-MT3000): actúa como cliente VPN portátil para uso fuera de casa.

### Configurar el servidor VPN {#set-up-vpn-server}

1. Inicie sesión en el panel de administración web del Brume 3.

   Conecte un dispositivo, por ejemplo su portátil o PC, al puerto LAN del Brume 3 mediante un cable Ethernet. Abra un navegador, introduzca la dirección de administración predeterminada, normalmente `192.168.8.1`, e inicie sesión con su contraseña de administrador.

2. Complete la configuración inicial del Brume 3 para el acceso a Internet.

   Si el Brume 3 se utiliza como router principal, conecte su puerto WAN a la red ascendente, como un módem del ISP.

   Si no es el router principal, es decir, hay otro dispositivo ascendente, como un router del ISP, actuando como router principal, deberá configurar **port forwarding** en su router principal. Consulte [Configurar el reenvío de puertos en el router principal](how_to_set_up_port_forwarding.md).

3. Habilite DDNS, opcional.

   Active la función DDNS si su IP pública no es estática, sino dinámica.

   En la barra lateral izquierda, vaya a **APPLICATIONS** -> **Dynamic DNS**. Active **Enable DDNS**, acepte los **Terms of Service & Privacy Policy** y haga clic en **Apply**.

   ![enable ddns](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/enable_ddns.png){class="glboxshadow"}

4. Habilite la ofuscación.

   En la barra lateral izquierda, vaya a **VPN** > **WireGuard Server** -> **Configurations** tab, active **Enable Obfuscation** y haga clic en **Apply**.

   ![enable obfuscation](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation1.png){class="glboxshadow"}

    Si necesita configurar los parámetros de ofuscación manualmente, haga clic en **Set Obfuscation Parameters** para mostrar los campos. Ajuste los valores según sea necesario y haga clic en **Apply**. Recomendamos conservar los valores predeterminados y cambiarlos solo si conoce bien los parámetros. Consulte [Ofuscación con AmneziaWG en routers GL.iNet](../faq/amneziawg_obfuscation.md).

    ![enable obfuscation](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_obfuscation2.jpg){class="glboxshadow"}

    A partir del firmware v4.11.1 también puede cambiar la versión de ofuscación. Seleccione la versión en la lista desplegable, haga clic en **Regenerate** y luego en **Apply**.

    El siguiente vídeo muestra cómo hacerlo.

    <video src="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4"
        controls playsinline preload="metadata" width="800" style="max-width:100%;height:auto">
    Su navegador no admite vídeo integrado. Abra la demostración en una pestaña nueva. <a href="https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/select_version.mp4" target="_blank" rel="noopener">select_version.mp4</a>
    </video>

5. Exporte el archivo de configuración.

   En la página **WireGuard Server**, cambie a la pestaña **Profiles** y haga clic en el botón **Add** para crear un archivo de configuración que permita conectar el Beryl AX.

   ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles1.png){class="glboxshadow"}

   Establezca un nombre descriptivo, por ejemplo Travel Router, y haga clic en **Apply**.

   ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add_profiles2.png){class="glboxshadow"}

   En la ventana emergente, haga clic en **Export** para descargar la configuración en su equipo local, que usará más adelante.

   ![add profiles](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/wg_config_qrcode.png){class="glboxshadow"}

6. Inicie el servidor VPN.

   En la parte superior de la página **WireGuard Server**, haga clic en el botón **Start** para ejecutar el servidor.

   ![server start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start1.png){class="glboxshadow"}

   Con esto, su servidor VPN con ofuscación AmneziaWG quedará habilitado. Ahora puede conectarse a este servidor VPN del Brume 3 mediante la app de AmneziaWG o con un router GL.iNet que ejecute un firmware compatible con la ofuscación AmneziaWG.

   **Nota: Los clientes que no admiten la ofuscación AmneziaWG no podrán conectarse.**

   ![server start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_start2.png){class="glboxshadow"}

### Configurar el cliente VPN {#set-up-vpn-client}

1. Inicie sesión en el panel de administración web del Beryl AX.

   Conecte un dispositivo, por ejemplo su portátil o PC, a la red Wi-Fi o al puerto LAN del Beryl AX mediante un cable Ethernet. Abra un navegador, introduzca la dirección de administración predeterminada, normalmente `192.168.8.1`, e inicie sesión con su contraseña de administrador.

2. Complete la configuración inicial del Beryl AX para el acceso a Internet.

   **Consejo**: conecte el Beryl AX a una red distinta de la del Brume 3. Por ejemplo, puede habilitar un punto de acceso móvil para que el Beryl AX se conecte a él.

3. Suba el archivo de configuración.

    En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    Aparecerá un grupo nuevo en la barra lateral izquierda. Puede darle un nombre descriptivo (por ejemplo, Home Router).

   ![client add a group](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_add_group.png){class="glboxshadow"}

   Suba en la parte derecha el archivo de configuración exportado anteriormente.

   ![client upload file](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_upload_file.png){class="glboxshadow"}

   Después de subir el archivo de configuración y de que pase la verificación, haga clic en **Apply**.

   ![client uploaded](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_uploaded.png){class="glboxshadow"}

   La página se actualizará y se mostrará un archivo de configuración en la lista.

4. Inicie la conexión VPN.

   Haga clic en el icono de tres puntos y seleccione **Start**.

   ![client start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_start.png){class="glboxshadow"}

   Espere aproximadamente 1 minuto. Si el indicador de estado se vuelve verde, significa que la conexión VPN se ha establecido correctamente.

   ![client connected](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_connected.png){class="glboxshadow"}

   Vaya a **VPN Dashboard** y verá que el Beryl AX se ha conectado al router doméstico Brume 3.

   ![client dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_home.png){class="glboxshadow"}

5. Vuelva a comprobarlo, opcional.

   Inicie sesión en el panel de administración web del Brume 3 y vaya a **VPN** -> **WireGuard Server**. También verá un cliente en línea, que es el Beryl AX, conectado actualmente a este servidor VPN del Brume 3.

   ![server online client](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/server_online_client.png){class="glboxshadow"}

   La conexión VPN ya está completa. Todos los dispositivos del Beryl AX acceden ahora a Internet a través de la puerta de enlace del Brume 3, lo que habilita una conexión VPN ofuscada.

## Usar un solo router GL.iNet {#using-a-single-glinet-router}

Este escenario usa un único router GL.iNet, **Brume 3 (GL-MT5000)**, como cliente VPN para conectarse a un servidor AmneziaVPN.

En este caso, no necesita desplegar su propio servidor. Solo tiene que descargar un archivo de configuración AmneziaWG desde el [sitio web oficial de Amnezia](https://amnezia.org/){target="_blank"} o desde cualquier proveedor VPN que integre AmneziaWG y, a continuación, subir ese archivo a su router GL.iNet. Después podrá establecer una conexión VPN con la ofuscación habilitada.

### Descargar la configuración {#download-configuration}

<u>Opción 1</u>: Descargue una configuración desde Amnezia Official (requiere suscripción Premium).

1. Inicie sesión en el [Amnezia Premium Dashboard](https://cp.amnezia.org/en/login){target="_blank"} con su Subscription Key.

   ![amnezia login](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_login.png){class="glboxshadow"}

2. En el panel de Amnezia, vaya a **Connection Assets** -> **Configuration Files**, seleccione un país y descargue un archivo de configuración en su equipo local para usarlo después.

   ![amnezia config](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/amnezia_config.png){class="glboxshadow"}

<u>Opción 2</u>: Descargue una configuración desde otro proveedor VPN que integre AmneziaWG.

Tomemos StarVPN como ejemplo.

1. Vaya a los [planes de precios](https://www.starvpn.com/#pricing){target="_blank"} de StarVPN y elija el plan VPN que mejor se adapte a sus necesidades. Puede registrar una cuenta StarVPN durante la compra o directamente [aquí](https://www.starvpn.com/dashboard/register.php){target="_blank"}.

2. Inicie sesión en el [Dashboard de StarVPN](https://www.starvpn.com/dashboard){target="_blank"}, localice **VPN Configuration** y haga clic en **AmneziaWG Config** para descargar el archivo de configuración.

    ![starvpn amneziawg config download](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_starvpn.png){class="glboxshadow"}

3. La configuración puede contener una dirección IPv6. Para evitar problemas de compatibilidad y conectividad, abra el archivo `.conf` y elimine la dirección IPv6, como se muestra a continuación.

    ![starvpn remove ipv6](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/awg_remove_ipv6.png){class="glboxshadow"}

    Después, siga los pasos siguientes para configurar el cliente VPN.

### Configurar el cliente VPN {#using-a-single-glinet-router-set-up-vpn-client}

1. Inicie sesión en el panel de administración web del Brume 3.

   Conecte un dispositivo, por ejemplo su portátil o PC, al puerto LAN del Brume 3 mediante un cable Ethernet. Abra un navegador, introduzca la dirección de administración predeterminada, normalmente `192.168.8.1`, e inicie sesión con su contraseña de administrador.

2. Complete la configuración inicial del Brume 3 para el acceso a Internet.

3. Suba el archivo de configuración.

    En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/add-manually.png){class="glboxshadow"}

    Aparecerá un grupo nuevo en la barra lateral izquierda. Puede darle un nombre descriptivo (por ejemplo, AmneziaVPN).

   ![client amnezia add a group](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_add_group.png){class="glboxshadow"}

   Suba en la parte derecha el archivo de configuración de AmneziaVPN exportado previamente.

   ![client amnezia upload](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_upload.png){class="glboxshadow"}

   Después de subir el archivo de configuración y de que pase la verificación, haga clic en **Apply**.

   ![client amnezia uploaded](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_uploaded.png){class="glboxshadow"}

   La página se actualizará y se mostrará un archivo de configuración en la lista.

4. Inicie la conexión VPN.

   Haga clic en el icono de tres puntos y seleccione **Start**.

   ![client amnezia start](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_start.png){class="glboxshadow"}

   Espere aproximadamente 1 minuto. Si el indicador de estado se vuelve verde, significa que la conexión VPN se ha establecido correctamente.

   ![client amnezia connected](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_amnezia_connected.png){class="glboxshadow"}

   Vaya a **VPN Dashboard** y verá que el Brume 3 se ha conectado a un servidor de AmneziaVPN.

   ![client amnezia dashboard](https://static.gl-inet.com/docs/router/en/4/tutorials/vpn_obfuscation/client_dashboard_amnezia.png){class="glboxshadow"}

   La conexión VPN ya está completa. Todos los dispositivos del Brume 3 acceden ahora a Internet a través del servidor de AmneziaVPN, lo que habilita una conexión VPN ofuscada.

---

Artículos relacionados:

- [Documentación oficial de AmneziaWG](https://docs.amnezia.org/documentation/amnezia-wg/){target="_blank"}
- [Ofuscación con AmneziaWG en routers GL.iNet](../faq/amneziawg_obfuscation.md)

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
