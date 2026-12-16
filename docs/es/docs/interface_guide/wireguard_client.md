# Configurar el cliente WireGuard en routers GL.iNet {#set-up-wireguard-client-on-glinet-routers}

El contenido de esta página se aplica al firmware v4.7 y posteriores. Si su dispositivo ejecuta otra versión de firmware, use el selector siguiente para abrir la guía correspondiente.

<div class="gl-link-select" data-label="Versión de firmware" data-placeholder="Firmware v4.7 y posteriores" markdown="1">

- [Firmware v4.6 y anteriores](wireguard_client_v4.6.md)

</div>

---

WireGuard® es una VPN extremadamente simple, pero a la vez rápida y moderna, que utiliza criptografía de vanguardia. Su objetivo es ser más rápida, simple, ligera y útil que IPsec, evitando al mismo tiempo su gran complejidad. También pretende ofrecer un rendimiento considerablemente superior al de OpenVPN.

Para configurar un cliente WireGuard en un router GL.iNet, vea este video o siga los pasos que se indican a continuación.

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. v4.7 / v4.8: **VPN** -> **WireGuard Client**

Los routers GL.iNet ofrecen compatibilidad integrada con WireGuard para los siguientes proveedores VPN. Si tiene una suscripción activa, seleccione su proveedor de VPN a continuación para ver las instrucciones.

* [Configurar AzireVPN](#set-up-azirevpn)
* [Configurar Hide.me](#set-up-hideme)
* [Configurar IPVanish](#set-up-ipvanish)
* [Configurar Mullvad](#set-up-mullvad)
* [Configurar NordVPN](#set-up-nordvpn)
* [Configurar PIA (Private Internet Access)](#set-up-pia-private-internet-access)
* [Configurar PureVPN](#set-up-purevpn)
* [Configurar Surfshark](#set-up-surfshark)
* [Configurar Windscribe](#set-up-windscribe)
* [Configurar X-VPN](#set-up-x-vpn)

Si está suscrito a otro proveedor de servicios WireGuard, descargue un archivo de configuración desde su sitio web y luego súbalo al router para la conexión VPN.

* [Configurar el cliente WireGuard manualmente (para otros proveedores)](#set-up-wireguard-client-manually-for-other-providers)

## Configurar AzireVPN {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} es un servicio VPN orientado a la privacidad que ofrece túneles seguros, modernos y robustos como WireGuard.

Vea este video para configurar AzireVPN en routers GL.iNet mediante el panel de administración web o la app móvil.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

O siga los pasos a continuación para configurar AzireVPN mediante el panel de administración web.

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **AzireVPN**.

1. Introduzca **Username** y **Password**, luego haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![azirevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![azirevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![azirevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

3. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![azirevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. Renueve la suscripción.

    Si hace clic en **Go Renew**, será redirigido al sitio web oficial para renovar su suscripción.

    ![azirevpn go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![azirevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![azirevpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de AzireVPN.

    ![azirevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Configurar Hide.me {#set-up-hideme}

[Sitio web oficial](https://hide.me/en/){target="_blank"}

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **Hide.me**.

1. Introduzca **Username** y **Password**, luego haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![hideme login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![hideme start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![hideme connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

3. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![hideme update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![hide.me delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![hideme edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de Hide.me.

    ![hide.me logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## Configurar IPVanish {#set-up-ipvanish}

[Sitio web oficial](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **IPVanish**.

1. Introduzca **Username** y **Password**, luego haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![ipvanish login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. Seleccione servidores.

    Seleccione el o los servidores a los que desea conectarse y haga clic en **Apply**.

    ![ipvanish select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![ipvanish start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![ipvanish connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

4. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![ipvanish update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![ipvanish delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![ipvanish edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de IPVanish.

    ![ipvanish logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Configurar Mullvad {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"} es un servicio VPN que ayuda a mantener privadas su actividad en línea, identidad y ubicación.

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **Mullvad**.

1. Introduzca su **Account** (número de 16 dígitos) de Mullvad, luego haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![mullvad login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. Seleccione servidores.

    Seleccione el o los servidores a los que desea conectarse y haga clic en **Apply**.

    ![mullvad select server](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![mullvad start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![mullvad connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

4. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![mullvad update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. Renueve la suscripción.

    Si hace clic en **Go Renew**, será redirigido al sitio web oficial para renovar su suscripción.

    ![mullvad go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![mullvad delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![mullvad edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de Mullvad.

    ![mullvad logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## Configurar NordVPN {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&aff_id=12016&url_id=902){target="_blank"} es un servicio VPN en línea que combina velocidad y seguridad.

1. Haga clic [aquí](https://my.nordaccount.com/){target="_blank"} para iniciar sesión con su cuenta web de NordVPN.

    ![nordvpn](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}

    Después de iniciar sesión en el panel de Nord, haga clic en **NordVPN** en el menú izquierdo, busque la sección **Access Token** y luego haga clic en **Get Access token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    En la página siguiente, haga clic en **Generate new token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    En la ventana emergente, seleccione la fecha de caducidad del token y luego haga clic en **Generate token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    A continuación se mostrará el token de acceso. Cópielo para usarlo más adelante.

    **Nota**: El token de acceso solo se muestra una vez. Asegúrese de copiarlo y usarlo ahora. Después de cerrar esta ventana, el token dejará de ser visible. Si no lo guarda, tendrá que generar uno nuevo.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **NordVPN**.

    Introduzca **Token** y, a continuación, haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![nordvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. Seleccione servidores.

    Seleccione el o los servidores a los que desea conectarse y haga clic en **Apply**.

    ![nordvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![nordvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![nordvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

5. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![nordvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![nordvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede actualizar su token de NordVPN.

    ![nordvpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de NordVPN.

    ![nordvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## Configurar PIA (Private Internet Access) {#set-up-pia-private-internet-access}

[Sitio web oficial](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **PIA**.

1. Introduzca **Username** y **Password**, luego haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![pia login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. Seleccione servidores.

    Seleccione el o los servidores a los que desea conectarse y haga clic en **Apply**.

    ![pia select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![pia start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![pia connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

4. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![pia update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![pia delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![pia edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de PIA.

    ![pia logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## Configurar PureVPN {#set-up-purevpn}

[Sitio web oficial](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[Prueba gratuita de 15 días de PureVPN](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. Haga clic [aquí](https://www.purevpn.com/){target="_blank"} para iniciar sesión en su panel de PureVPN.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}

    Después de iniciar sesión, haga clic en **Subscriptions** en el menú izquierdo, desplácese hasta la parte inferior para encontrar sus **credenciales**. Copie el nombre de usuario y la contraseña para usarlos más adelante.

    ![purevpn credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **PureVPN**.

    Introduzca el **Username** y **Password** copiados, luego haga clic en **Save and Continue**.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    Se generarán todos los archivos de configuración disponibles.

    ![purevpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![purevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![purevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

4. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![purevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![purevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![purevpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de PureVPN.

    ![purevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Configurar Surfshark {#set-up-surfshark}

[Sitio web oficial](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **Surfshark**.

1. Introduzca **Username** y **Password**, luego haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![surfshark login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. Seleccione servidores.

    Seleccione el o los servidores a los que desea conectarse y haga clic en **Apply**.

    ![surfshark select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![surfshark start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![surfshark connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

4. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![surfshark update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. Actualice la clave pública.

    Si no puede conectarse al servidor VPN, haga clic en **Refresh** para actualizar la clave pública.

    ![surfshark refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![surfshark delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![surfshark edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de Surfshark.

    ![surfshark logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Configurar Windscribe {#set-up-windscribe}

[Sitio web oficial](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **Windscribe**.

1. Introduzca **Username** y **Password**, luego haga clic en **Save and Continue**. Se generarán archivos de configuración para cada servidor.

    ![windscribe login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. Seleccione servidores.

    Seleccione el o los servidores a los que desea conectarse y haga clic en **Apply**.

    ![windscribe select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    A continuación, obtendrá una lista de archivos de configuración correspondientes al servidor seleccionado.

    ![windscribe config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![windscribe start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![windscribe connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

4. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión provocados por mantenimiento o cierre de servidores.

    ![windscribe update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. Actualice la clave pública.

    Si no puede conectarse al servidor VPN, haga clic en **Refresh** para actualizar la clave pública.

    ![windscribe refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. Eliminar configuraciones

    Haga clic en el engranaje de la derecha y seleccione **Delete Configurations**. Seleccione algunos o todos los archivos de configuración y haga clic en **Delete**.

    ![windscribe delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. Modificar las credenciales

    Haga clic en el engranaje de la derecha y seleccione **Modify Authentication Information**. Aquí puede modificar sus credenciales de acceso.

    ![windscribe edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. Cerrar sesión

    Haga clic en el engranaje de la derecha y seleccione **Logout**. Así cerrará la sesión de Windscribe.

    ![windscribe logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## Configurar X-VPN {#set-up-x-vpn}

[Sitio web oficial](https://xvpn.io/){target="_blank"}

**Note**: X-VPN está integrado en los routers GL.iNet a partir del firmware v4.11.

1. Primero, obtenga el token de X-VPN en el sitio web oficial.

    Haga clic [aquí](https://xvpn.io/login){target="_blank"} para iniciar sesión en su cuenta web de X-VPN.

    ![xvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    Después de iniciar sesión, haga clic en **Settings** en el menú izquierdo. Busque **Login Token** y haga clic en **Generate**.

    ![xvpn settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    La página generará un token válido durante 15 minutos. Copie el token para usarlo más tarde.

    ![xvpn generate token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. A continuación, haga clic en **X-VPN**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    Introduzca el token y haga clic en **Save and Continue**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. Seleccione los servidores a los que desea conectarse y haga clic en **Apply**.

    ![xvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    A continuación, verá una lista de archivos de configuración correspondientes a los servidores seleccionados.

    ![xvpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. Inicie una conexión.

    Haga clic en los tres puntos junto al servidor deseado y seleccione **Start** para establecer la conexión.

    ![xvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    ![xvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    También puede consultar los detalles de la conexión VPN, crear y administrar túneles VPN y políticas en el **VPN Dashboard**.

5. Actualice los servidores.

    Puede hacer clic en **Update Servers** para obtener la lista más reciente de servidores disponibles y evitar fallos de conexión causados por mantenimiento o cierre de servidores.

    ![xvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. Renovar.

    Si hace clic en **Go Renew**, se le redirigirá al sitio web oficial para renovar la suscripción.

    ![xvpn renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. Elimine configuraciones.

    Haga clic en el icono de engranaje de la derecha y seleccione **Delete Configurations** para eliminar archivos de configuración específicos o todos ellos con un solo clic.

    ![xvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. Modifique la información de autenticación.

    Haga clic en el icono de engranaje de la derecha y seleccione **Modify Authentication Information** para editar el token de inicio de sesión si es necesario.

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. Cierre sesión.

    Haga clic en el icono de engranaje de la derecha y seleccione **Logout** para cerrar sesión si es necesario. Se eliminarán la credencial de la cuenta, la clave pública asociada, la clave privada y los archivos de configuración guardados en el router. Proceda con precaución.

    ![xvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## Configurar el cliente WireGuard manualmente (para otros proveedores) {#set-up-wireguard-client-manually-for-other-providers}

Si utiliza otro proveedor de servicios WireGuard, puede descargar los archivos de configuración de WireGuard y seguir los pasos a continuación para configurar el cliente WireGuard. Si no sabe cómo descargar los archivos de configuración, consulte [esta guía](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md) o contacte con el soporte del proveedor.

En el panel de administración web, vaya a **VPN** -> **VPN Client Profile** y seleccione la pestaña **WireGuard** en la esquina superior derecha. v4.7 / v4.8: **VPN** -> **WireGuard Client**

1. Haga clic en **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. Se creará un grupo en la barra lateral izquierda.

    ![add a new group](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. Establezca un nombre descriptivo para el grupo, por ejemplo, azirevpn. Luego suba un archivo de configuración (formatos compatibles: zip, tar, gz, conf, txt) o añada manualmente los detalles de configuración en formato de texto.

    ![set the new group name](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **Subir un archivo de configuración**.

        Haga clic en el área de carga para subir su archivo de configuración de WireGuard y, a continuación, haga clic en **Apply**.

        ![upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![after upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **Añadir configuración manualmente**.

        Haga clic en **Manually Add Configuration** en la parte inferior del área de carga.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        Establezca un nombre descriptivo y pegue la configuración en el cuadro de texto. Luego haga clic en **Apply**.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Text Mode)</small>

        Si desea verificar cada elemento, puede cambiar al modo Item y revisar los detalles de configuración. Luego haga clic en **Apply**.

        ![add wireguard by item mode](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Item Mode)</small>

4. Haga clic en el icono de tres puntos de la derecha para iniciar la conexión.

    ![start the profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    Una vez conectado, aparecerá un punto verde junto al archivo de configuración.

    También puede consultar los detalles de la conexión VPN en el **VPN Dashboard**.

## Configurar el cliente WireGuard mediante la app móvil {#set-up-wireguard-client-via-mobile-app}

También puede configurar un cliente WireGuard mediante la [app móvil](https://www.gl-inet.com/app/#download-app-glinet).

La app móvil integra algunos proveedores de servicios WireGuard, como AzireVPN, Mullvad VPN, OVPN, StrongVPN y PIA VPN. Puede configurar fácilmente un cliente WireGuard introduciendo las credenciales de inicio de sesión del servicio WireGuard al que esté suscrito.

Instale la app y siga las instrucciones en pantalla para realizar la configuración según sea necesario.

## Configurar el servidor WireGuard en un router GL.iNet {#set-up-wireguard-server-on-glinet-router}

¿No desea suscribirse a servicios VPN de terceros? Puede adquirir dos routers GL.iNet: configure uno como servidor WireGuard y el otro como cliente WireGuard.

Esto es especialmente adecuado para escenarios en los que el ISP de su red doméstica proporciona una IP pública y desea conectarse a su red doméstica mediante VPN cuando está fuera de casa, para garantizar la seguridad y el acceso a los recursos de la red interna. Así evitará el coste y la molestia de suscribirse continuamente a servicios VPN comerciales.

Para la configuración del servidor WireGuard, consulte [aquí](wireguard_server.md).

---

WireGuard® es una marca registrada de Jason A.Donenfeld.

---

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
