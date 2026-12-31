# Actualización {#upgrade}

En el lado izquierdo del panel de administración web, vaya a **SYSTEM** -> **Upgrade** para actualizar el firmware del router.

En algunos modelos celulares, también puede actualizar la versión del módulo. Consulte [Actualización del módem](#modem-upgrade).

!!! Warning

    Mantenga el router encendido durante la actualización. **NO** apague el router. El dispositivo se reiniciará automáticamente después de la actualización, lo que puede tardar unos minutos.

## Actualización del firmware {#firmware-upgrade}

### Actualización en línea {#online-upgrade}

La actualización en línea busca automáticamente el firmware oficial más reciente a través de Internet y completa la descarga y la instalación directamente en el router, lo que permite actualizar el firmware oficial con un solo clic siempre que el router esté conectado a Internet.

Puede consultar la versión actual del firmware en **Firmware Online Upgrade**.

![upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_upgrade.png){class="glboxshadow"}

- **Accept Preview Plan**

    Si activa esta opción, podrá probar nuevas funciones antes de la versión final y enviarnos sus comentarios. Tenga en cuenta que estas actualizaciones pueden ser inestables.

**Nota**: Si al intentar realizar una actualización en línea aparece **Download Failed**, vaya a **SYSTEM** -> **Time Zone** y corrija el error de zona horaria sincronizando con el navegador.

![online download failed](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/online_download_failed.jpg){class="glboxshadow" width="360"}

![time zone](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/time_zone.png){class="glboxshadow"}

### Actualización local {#local-upgrade}

La actualización local permite cargar manualmente un archivo de firmware para instalarlo, de modo que puede actualizar, volver a una versión anterior o instalar firmware beta de versiones específicas para probar nuevas funciones.

Primero descargue el archivo de firmware desde nuestro [centro de descargas](https://dl.gl-inet.com){target="_blank"} y, a continuación, vaya a **Firmware Local Upgrade**.

![local upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade.png){class="glboxshadow"}

Seleccione el archivo o arrástrelo y suéltelo en el área de carga. El sistema verificará el firmware.

![local upgrade uploaded](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/local_upgrade_uploaded.png){class="glboxshadow"}

- **Keep Settings:** Si esta opción está habilitada, se conservarán los ajustes actuales. **NO** marque esta opción cuando vuelva a una versión anterior del firmware.

    **Nota**: Si instaló paquetes adicionales antes de actualizar, asegúrese de que el router esté conectado a Internet después de la actualización. A continuación, abra **APPLICATIONS** -> **Plug-ins** para iniciar su descarga y reinstalación automáticas.

Haga clic en **Install** para actualizar.

## Actualización del módem {#modem-upgrade}

Los routers celulares GL.iNet permiten actualizar el firmware del módem celular desde el panel de administración web.

Puede intentar actualizar el módulo celular cuando la red celular falle o presente inestabilidad. Recomendamos ponerse en contacto con el soporte técnico para solucionar problemas antes de actualizar el módem.

### Actualización en línea {#online-upgrade_1}

Aquí puede consultar la versión actual del módem celular. Si el router está conectado a Internet, comprobará automáticamente en el servidor del fabricante si existe una versión más reciente del módem celular, lo que simplifica el proceso de actualización.

![modem online upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_online_upgrade.png){class="glboxshadow"}

### Actualización local {#local-upgrade_1}

Suba manualmente un archivo de firmware del módem desde su ordenador para actualizar el módem celular si es necesario.

![modem local upgrade](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/modem_local_upgrade.png){class="glboxshadow"}

## Actualización en línea de DPI {#dpi-online-upgrade}

**Nota**: Esta función se incorporó en el firmware v4.11.

La actualización en línea de DPI comprueba y actualiza el motor DPI y su base de datos de firmas para garantizar una identificación precisa del tráfico en Data Statistics, Content Filter y otras funciones relacionadas con DPI.

Cuando hay una nueva versión de la base de datos de DPI, se muestra en esta página. Haga clic en **Upgrade** para actualizar a la versión más reciente.

![actualización de DPI disponible](https://static.gl-inet.com/docs/router/en/4/interface_guide/upgrade/dpi_upgrade111.png){class="glboxshadow"}

---

¿Todavía tiene preguntas? Visite nuestro [foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
