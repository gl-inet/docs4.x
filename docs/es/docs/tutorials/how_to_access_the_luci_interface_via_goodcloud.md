# Cómo acceder a la interfaz LuCI mediante GoodCloud {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} supera las limitaciones geográficas y ofrece una forma cómoda de administrar routers de forma remota. A través de GoodCloud, puede acceder a la interfaz LuCI del router en cualquier momento y desde cualquier lugar, realizar distintos ajustes en el router y administrar la red con facilidad.

## Preparación {#preparation}

- Equipo de hardware: un router GL.iNet configurado con acceso a Internet y funcionando con normalidad.
- Entorno de red: la red a la que está conectado el router es estable y puede acceder a Internet con normalidad.
- Vinculación del dispositivo: necesita [vincular su router GL.iNet a su cuenta de GoodCloud](../interface_guide/cloud.md#bind-devices-to-cloud). Si no tiene una cuenta de GoodCloud, puede [registrarse](https://www.goodcloud.xyz/){target="_blank"}.

**Nota**: Asegúrese de que LuCI esté instalado en el router antes de continuar. Si no lo está, vaya a **SYSTEM** -> **Advanced Settings** para instalarlo.

## Pasos de acceso {#access-steps}

### Para firmware v4.7 y posterior {#for-firmware-v47-and-later}

Desde la versión v4.7, los usuarios pueden acceder directamente a la página LuCI desde la plataforma GoodCloud sin pasar por el panel de administración web del router.

1. Inicie sesión en su cuenta de GoodCloud [aquí](https://www.goodcloud.xyz/){target="_blank"}.

2. En la barra lateral izquierda, seleccione **Devices** -> **Bound Devices**. Haga clic en el nombre del dispositivo al que desea acceder; verá el botón **Remote GUI** en la esquina superior derecha.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    Haga clic en **Remote GUI**, seleccione **HTTP** o **HTTPS** e introduzca el puerto correspondiente.

    - **HTTP**: Establezca el puerto en `8080` y haga clic en **Apply**.

        ![change port 1](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS** (firmware v4.8 y posterior): Establezca el puerto en `8443` y haga clic en **Apply**.

        ![change port 2](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. Será redirigido a la página de inicio de sesión de LuCI. Introduzca su contraseña de administrador para iniciar sesión.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. A continuación, habrá iniciado sesión en LuCI correctamente.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### Para firmware v4.6 y anterior {#for-firmware-v46-and-earlier}

1. Inicie sesión en su cuenta de GoodCloud [aquí](https://www.goodcloud.xyz/){target="_blank"}.

2. En la barra lateral izquierda, seleccione **Devices** -> **Bound Devices**. Haga clic en el nombre del dispositivo al que desea acceder; verá el botón **Remote Web Access** en la esquina superior derecha.

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    Haga clic en **Remote Web Access**. La ventana emergente muestra el puerto `80`. Haga clic en **Apply**.

    ![visit web apply](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. A continuación, será redirigido a la página de inicio de sesión del panel de administración de GL.iNet. Introduzca su contraseña de administrador para iniciar sesión.

    ![admin panel login](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. Después de iniciar sesión, en la barra lateral izquierda, seleccione **SYSTEM** -> **Advanced Settings**. Haga clic en el hipervínculo para ir a la interfaz LuCI.

    ![advanced settings](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    Será redirigido a la página de inicio de sesión de LuCI. Introduzca la misma contraseña de administrador para iniciar sesión.

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. A continuación, habrá iniciado sesión en LuCI correctamente.

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

¿Todavía tiene preguntas? Visite nuestro [Foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
