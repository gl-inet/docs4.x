# Cómo configurar un cliente OpenVPN en routers GL.iNet {#how-to-set-up-openvpn-client-on-glinet-routers}

Este tutorial le muestra cómo configurar un cliente OpenVPN en routers GL.iNet.

Vea este vídeo o siga los pasos que se indican a continuación.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Antes de empezar, asegúrese de tener una suscripción activa con un proveedor de servicios VPN que admita la configuración manual de OpenVPN. Si no sabe cómo obtener el archivo de configuración, consulte [esta guía](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) o póngase en contacto con el servicio de asistencia de su proveedor.

A continuación se indican los pasos para configurar un cliente OpenVPN mediante el panel de administración web del router.

1. Inicie sesión en su router.

    Abra un navegador web y acceda al panel de administración web del router, con IP predeterminada `192.168.8.1`. Inicie sesión con su contraseña de administrador.

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **OpenVPN** en la esquina superior derecha. En la versión v4.8 del firmware y anteriores, vaya a **VPN** -> **OpenVPN Client**.

    Si tiene una suscripción a NordVPN, haga clic en **NordVPN** para iniciar sesión. De lo contrario, haga clic en **Add Manually** para cargar los archivos de configuración de OpenVPN.

    ![Vista inicial del cliente OpenVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Siga las instrucciones correspondientes a su proveedor de servicios VPN.

    ??? "NordVPN"

        1. Haga clic en **NordVPN**.

            ![NordVPN 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Introduzca sus credenciales del servicio y haga clic en **Save and Continue**.

            Nota: Utilice las credenciales del servicio que encontrará en el panel de control de NordVPN en el sitio web de NordVPN. No utilice la dirección de correo electrónico ni la contraseña de su cuenta.

            ![NordVPN 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Seleccione las ubicaciones de los servidores VPN a los que desea conectarse y haga clic en **Apply**. Aparecerá una lista de archivos de configuración.

            ![NordVPN 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Seleccione el servidor VPN al que desea conectarse, haga clic en el icono de los tres puntos a la derecha y seleccione **Start**.

            ![NordVPN 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Otros proveedores de servicios OpenVPN"

        1. Haga clic en **Add Manually**.

            ![Añadir manualmente 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. Se creará automáticamente un grupo en la barra lateral izquierda. Asígnele un nombre descriptivo y haga clic en el icono de verificación.

            ![Añadir manualmente 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Asegúrese de haber descargado el archivo de configuración de su proveedor de servicios VPN y las credenciales, si las hay. Si no sabe cómo obtener el archivo de configuración, consulte [esta guía](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) o póngase en contacto con el servicio de asistencia de su proveedor.

        4. Cargue el archivo de configuración que descargó. Introduzca las credenciales si es necesario y haga clic en **Apply**.

            ![Añadir manualmente 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Haga clic en el icono de los tres puntos a la derecha y luego en **Start** para establecer la conexión.

            ![Añadir manualmente 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Compruebe la conexión VPN.

    Abra un navegador web y busque su dirección IP y su ubicación. Si coinciden con la IP del servidor VPN, en lugar de la IP de su proveedor de servicios de Internet, y con la ubicación del servidor VPN, la conexión VPN se ha establecido correctamente.

---

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
