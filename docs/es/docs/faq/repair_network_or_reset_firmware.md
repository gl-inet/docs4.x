# ¿Cómo reparar la red o restablecer a fábrica? {#how-to-repair-network-or-factory-reset}

Todos los routers GL.iNet están equipados con un mecanismo físico de restablecimiento, ya sea un botón de reset o un orificio para pin. Pulsar el botón o insertar el pin produce el mismo efecto: restaurar la conectividad de red o restablecer el router a los valores de fábrica.

En los modelos con orificio para pin, use un pin, un clip enderezado o una herramienta similar para realizar la acción.

Asegúrese de que el router haya arrancado completamente antes de realizar el restablecimiento. **NO** pulse el botón de reset inmediatamente después de encenderlo, ya que esto puede activar el modo failsafe de U-Boot.

## Reparación de la red {#network-repair}

Esta operación reinicia la interfaz de Internet (WAN) y restablece su configuración predeterminada. Por ejemplo, si la conexión WAN es Ethernet, el protocolo de conexión volverá a ser DHCP y se borrarán la IP estática, las credenciales de PPPoE, los DNS personalizados y los valores de MTU, si se habían configurado. Se conservan la configuración de Wi-Fi, la dirección IP de la LAN y la configuración de VPN.

Mantenga pulsado el botón Reset durante **4 segundos** y suéltelo.

**Nota**:

1. **Acerca de WAN**: Se interrumpirá la conexión a Internet. Se desconectarán todos los túneles VPN que utilicen la conexión WAN, tanto si el router actúa como cliente VPN como si actúa como servidor VPN. Es posible que los clientes remotos deban volver a conectarse cuando se restablezca la conexión WAN. Si la interfaz WAN obtiene una nueva dirección IP, deberá actualizar la configuración de los clientes VPN remotos que usen una IP fija. Los clientes que usen DDNS pueden tardar unos minutos en volver a conectarse.

2. **Acerca de LAN y VLAN**: Se eliminarán las subredes VLAN personalizadas creadas en el panel de administración web, incluidos sus puentes, ajustes de DHCP, asignaciones DHCP estáticas y reglas de firewall asociadas. Todos los puertos LAN físicos volverán a Main LAN (VLAN 1, sin etiquetar) y se borrarán sus asignaciones VLAN personalizadas. Se conserva la dirección IP de Main LAN, pero se vuelve a activar DHCP con la configuración predeterminada del rango de direcciones y del tiempo de concesión.

3. Se conserva la configuración de Wi-Fi. Si el Wi-Fi estaba desactivado, volverá a activarse.

4. Esta operación también permite volver rápidamente del modo AP/Extender/WDS/Bridge al modo Router.

## Restablecimiento de fábrica {#factory-reset}

El restablecimiento de fábrica borra toda la configuración del usuario, las credenciales (incluida la contraseña de administración) y los registros. El dispositivo vuelve a su estado de fábrica.

**En los modelos sin pantalla táctil**, puede restablecer el firmware con el botón Reset o desde el panel de administración web.

Vea este vídeo o siga los pasos siguientes.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Método 1: Usar el mecanismo físico de restablecimiento (botón u orificio)**

    Mantenga pulsado el botón de reset durante **10 segundos** y luego suéltelo. Si el router tiene un orificio para pin, mantenga presionado el mecanismo con un pin durante **10 segundos** y luego retire el pin. El router se restablecerá a los valores de fábrica y se borrarán todos los datos del usuario.

    **Nota:** Si el restablecimiento de fábrica no funciona, puede que tenga que seguir el [tutorial de Uboot](debrick.md) para recuperar su router.

- **Método 2: Restablecer el firmware desde el panel de administración web**

    Inicie sesión en el panel de administración web del router y vaya a **SYSTEM** -> **Reset Firmware**. Haga clic en el botón para restablecer el firmware.

    **Nota:** Se perderán todos sus ajustes y datos actuales. El proceso tardará unos 2 minutos. NO apague el router durante este proceso.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**Para los modelos con pantalla táctil**, el firmware se puede restablecer de tres formas: mediante la pantalla táctil, el botón de reset o el panel de administración web.

En el siguiente vídeo se muestran estos métodos usando el Mudi 7 (GL-E5800). Los mismos pasos se aplican a todos los modelos con pantalla táctil.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen>
</iframe>
<small></small>

---

¿Todavía tiene preguntas? Visite nuestro [foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
