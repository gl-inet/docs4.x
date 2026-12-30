# Puerto Ethernet {#ethernet-port}

**Nota**: El contenido de esta página se aplica al firmware v4.10 y posteriores. Si su dispositivo ejecuta otra versión de firmware, use el selector siguiente para abrir la guía correspondiente.

<div class="gl-link-select" data-label="Versión de firmware" data-placeholder="Firmware v4.10 y posteriores" markdown="1">

- [Firmware v4.9 y anteriores](ethernet_port.md)

</div>

---

En el menú lateral izquierdo del panel de administración web, vaya a **NETWORK** -> **Ethernet Port**.

Esta página muestra todas las interfaces del router. Puede consultar el estado de conexión de cada interfaz, administrar la función de los puertos Ethernet (WAN o LAN) y ver detalles como la dirección MAC y la velocidad negociada. Además, puede asignar interfaces físicas a cualquiera de las subredes que haya creado.

El siguiente ejemplo utiliza Slate 7 (GL-BE3600). Los puertos disponibles pueden variar según el modelo.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**: Cuando el icono del puerto aparece resaltado en azul, el enlace físico está activo.

- **Link Down**: Cuando el icono del puerto aparece en gris, el enlace físico está inactivo.

- **Speed**: Velocidad de transmisión negociada del puerto Ethernet.

- **MAC**: Dirección MAC del puerto.

- **VLAN Mode**: El modo de funcionamiento de los puertos LAN se puede establecer en Standard Mode o Multiple VLANs Mode.

- **Native Network**: Subred sin etiquetar asignada de forma predeterminada al puerto LAN.

- **Allowed VLANs**: Especifica las VLAN etiquetadas que pueden pasar por este puerto en Multiple VLANs Mode.

- **Settings**: Haga clic para acceder a la página de configuración de cada puerto.

## WAN {#wan}

Esta sección muestra el modo del puerto (WAN o LAN), la dirección MAC y la velocidad negociada.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**: Modo de funcionamiento actual del puerto WAN físico. Puede establecerlo en LAN cuando sea necesario.

- **MAC Mode**: El valor predeterminado es Factory Mode. Puede cambiarlo a Clone Mode o Random Mode.

- **MAC Address**: Dirección MAC de la interfaz WAN.

- **Negotiated Network Port Rate**: Velocidad de enlace negociada de la interfaz WAN. Solo se muestra cuando se detecta un enlace válido.

## LAN {#lan}

Esta sección permite consultar la velocidad de enlace negociada del puerto LAN y configurar su modo VLAN y sus asignaciones de red.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**: Especifica la función del puerto LAN físico. El valor predeterminado es **LAN**.

    En los modelos compatibles, un puerto LAN designado puede configurarse como puerto WAN secundario. Consulte [WAN Ethernet doble](#dual-ethernet-wan) para obtener más información.

- **Negotiated Network Port Rate**: Velocidad de enlace negociada de la interfaz LAN. Solo se muestra cuando se detecta un enlace válido.

- **Mode**: Puede elegir entre dos modos VLAN (**Standard Mode** y **Multiple VLANs Mode**) según sus necesidades. Consulte los detalles a continuación.

    ??? "Standard Mode"

        Standard Mode permite que un puerto transporte tráfico sin etiquetar para una sola VLAN y suele utilizarse para conectar dispositivos finales, como ordenadores, impresoras y cámaras IP.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**: Especifica la red a la que se asigna el tráfico sin etiquetar recibido en este puerto. El tráfico de la VLAN seleccionada se envía a través de este puerto sin etiquetas VLAN. Puede seleccionar una red para este puerto en la lista desplegable: una de las redes predeterminadas (`main (1)`, `guest (9)` o `iot (10)`) o una subred que haya creado.

            Por ejemplo, si selecciona `guest (9)` en Native Network para este puerto LAN y conecta un ordenador a él, el tráfico sin etiquetar recibido del ordenador se asignará a `VLAN 9`. El ordenador se unirá a la red de invitados y seguirá las reglas de control de acceso de esa red.

    ??? "Multiple VLANs Mode"

        Multiple VLANs Mode permite que un puerto transporte tráfico etiquetado para varias VLAN y, de forma opcional, tráfico sin etiquetar para una red nativa. Suele utilizarse para conectar switches o puntos de acceso compatibles con VLAN.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**: Especifica la red predeterminada para el tráfico sin etiquetar en este puerto. Puede seleccionar una red en la lista desplegable o elegir **Drop Untagged Packets** para descartar todo el tráfico entrante que no tenga etiquetas VLAN.

        - **Allowed Tagged Networks**: Especifica las VLAN que pueden pasar por este puerto en modo etiquetado. Puede seleccionar redes VLAN de la lista; solo se reenviará el tráfico coincidente.

            Por ejemplo, establezca Native Network en `main (1)` y seleccione `guest (9)` e `iot (10)` en Allowed Tagged Networks. El puerto transportará tráfico sin etiquetar para la red principal y tráfico etiquetado para las redes de invitados e IoT a través de un solo cable Ethernet.

## Dual-Ethernet WAN {#dual-ethernet-wan}

La función WAN Ethernet doble permite convertir un puerto Ethernet LAN predeterminado en un puerto WAN secundario para disponer de dos conexiones a Internet por Ethernet. Proporciona una conexión de respaldo fiable y admite la agregación de ancho de banda, cuando sea compatible, para tareas que requieren mucho ancho de banda. También permite conectarse simultáneamente a dos redes independientes, por ejemplo, una de trabajo y otra personal, lo que aporta mayor flexibilidad sin hardware adicional.

??? "Modelos compatibles"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **Nota**: GL-E5800 (Mudi 7) dispone de un puerto Ethernet (LAN de forma predeterminada, que puede convertirse en WAN) y un **puerto USB-C compatible con OTG**. Para añadir un segundo puerto Ethernet para WAN Ethernet doble, conecte al puerto USB-C un adaptador USB-C a Ethernet que se vende por separado.

??? "Modelos no compatibles"

    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

Siga estos pasos para convertir un puerto LAN en un puerto WAN. En este ejemplo se utiliza Slate 7 (GL-BE3600).

1. En la página **Ethernet Port**, haga clic en **Settings** para el puerto LAN que desee configurar.

    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    A continuación, cambie la función del puerto a **WAN** y haga clic en **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Vuelva a la página Ethernet Port para comprobar que la función del puerto ha cambiado a WAN.

    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. El puerto seleccionado funcionará ahora como puerto WAN. A continuación, puede configurar Multi-WAN [aquí](multi-wan.md).

## VLAN {#vlan}

### ¿Qué es una VLAN? {#what-is-vlan}

VLAN (Virtual Local Area Network, red de área local virtual) es una tecnología que divide una red física en varias redes lógicas. Ayuda a separar el tráfico de distintos grupos de dispositivos y permite administrar sus permisos de acceso a la red de forma independiente.

Los dispositivos conectados al mismo switch pueden asignarse a VLAN diferentes. Los dispositivos de una misma VLAN normalmente pueden comunicarse directamente, mientras que las VLAN diferentes están aisladas en la capa 2. La comunicación entre VLAN requiere enrutamiento de capa 3 y debe estar permitida por las reglas de firewall o de control de acceso aplicables.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### Casos de uso de VLAN {#vlan-use-cases}

Se recomienda utilizar VLAN en los siguientes casos:

- **Separar las redes de oficina y de invitados**: Asigne los dispositivos de oficina y de invitados a VLAN diferentes. Permita que los invitados accedan a Internet y utilice reglas de control de acceso para restringir su acceso a los recursos internos, como los ordenadores de oficina y los dispositivos NAS.

- **Administrar los dispositivos IoT por separado**: Coloque las cámaras, los dispositivos domésticos inteligentes y otros dispositivos IoT en una red independiente con sus propios permisos de acceso.

- **Transportar varias redes a través de un cable Ethernet**: Conecte un switch o AP compatible con VLAN para transportar las redes de oficina, de invitados y otras redes por un solo cable y reducir así el cableado.

### ID de VLAN y etiqueta VLAN {#vlan-id-vs-vlan-tag}

Los dispositivos de red utilizan **ID de VLAN** para distinguir las VLAN y **etiquetas VLAN** para transportar información de VLAN en las tramas Ethernet.

- El **ID de VLAN** es un identificador numérico de una VLAN, comprendido entre **1** y **4094**, como `VLAN 8` o `VLAN 20`.

- La **etiqueta VLAN** es un campo insertado en una trama Ethernet que contiene el ID de VLAN y permite a los dispositivos de red determinar a qué VLAN pertenece el tráfico.

El tráfico puede ser **sin etiquetar** o **etiquetado**, según si contiene una etiqueta VLAN:

- **Tráfico sin etiquetar**: Tráfico sin etiqueta VLAN. Los dispositivos finales, como ordenadores e impresoras, suelen enviar tráfico sin etiquetar. El puerto receptor lo asigna a una VLAN según su configuración. Por ejemplo, establecer Native Network de un puerto en una red con ID de VLAN 20 asigna el tráfico entrante sin etiquetar a `VLAN 20`.

- **Tráfico etiquetado**: Tráfico que contiene una etiqueta VLAN. Suele utilizarse en enlaces entre routers, switches o AP para transportar varias VLAN a través de un solo cable Ethernet. El ID de VLAN de cada etiqueta distingue el tráfico, y los dispositivos conectados deben configurarse para procesar las VLAN correspondientes.

---

¿Aún tiene preguntas? Visite nuestro [foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [póngase en contacto con nosotros](https://www.gl-inet.com/contacts/){target="_blank"}.
