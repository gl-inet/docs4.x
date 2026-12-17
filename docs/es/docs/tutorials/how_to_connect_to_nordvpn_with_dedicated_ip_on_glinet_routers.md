# Cómo conectarse a NordVPN con una IP dedicada en routers GL.iNet {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

Este artículo presenta los pasos para configurar una conexión de NordVPN con una IP dedicada en routers GL.iNet.

En los siguientes pasos se utiliza el Slate AX (GL-AXT1800) como ejemplo. Los menús pueden variar ligeramente según la versión del firmware.

1. Inicie sesión en su cuenta de Nord y revise los detalles de la IP dedicada.

    Como se muestra a continuación, la IP asignada es **193.32.211.142** y el servidor es **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Vaya a [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} y busque el archivo de configuración de **United Kingdom 1625**. Descargue el archivo de configuración UDP o TCP.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Vuelva a la página de su cuenta de Nord, vaya a **Manual Setup** y haga clic en **Set up NordVPN Manually** para obtener sus **credenciales del servicio**.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    A continuación se muestran las credenciales del servicio.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Inicie sesión en el panel de administración web de su router. Vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **OpenVPN** en la esquina superior derecha. En la versión v4.8 del firmware y anteriores, vaya a **VPN** -> **OpenVPN Client**. A continuación, haga clic en **Add Manually**.

    ![Añadir manualmente](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. Se creará automáticamente un grupo en la barra lateral izquierda. Puede asignarle un nombre descriptivo. A continuación, haga clic en el icono de verificación.

    Cargue el archivo de configuración descargado en el paso 2, introduzca las credenciales del servicio obtenidas en el paso 3 y haga clic en **Apply**.

    ![Cargar el archivo de configuración](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Haga clic en el icono de los tres puntos a la derecha y, a continuación, haga clic en **Start** para iniciar la conexión.

    ![Iniciar la conexión](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    También puede ir a **VPN Dashboard**, seleccionar el archivo de configuración y definir su política de VPN antes de establecer la conexión.

7. Cuando el router se conecte a NordVPN, abra un navegador y visite [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} o cualquier otro sitio web de consulta de direcciones IP. Si la dirección IP que aparece coincide con la IP dedicada que le asignó NordVPN, la conexión VPN se ha establecido correctamente.

    ![Verificar la dirección IP](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.