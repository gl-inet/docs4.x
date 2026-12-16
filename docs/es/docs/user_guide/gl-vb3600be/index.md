# Guía del usuario de Velica 7 Mesh Node (GL-VB3600BE) {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Descripción general del producto {#product-overview}

Velica 7 Mesh Node (GL-VB3600BE) es un nodo Wi-Fi 7 de doble banda que complementa al Velica 7 Mesh Hub (GL-VB7200BE) o a cualquier router GL.iNet compatible con la función Mesh. Se vende por separado y permite ampliar la cobertura Wi-Fi de una red existente a otras habitaciones o plantas. Cada nodo ofrece velocidades Wi-Fi combinadas de hasta 3.6 Gbps y cuenta con dos puertos Ethernet 2.5GbE para el enlace troncal por cable o la conexión de clientes. Admite enlaces troncales por cable o inalámbricos y, al unirse a la red Mesh, sincroniza el nombre y la contraseña de la red Wi-Fi con los del router principal.

![Interfaz del GL-VB3600BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Cómo configurar Velica 7 Node {#how-to-set-up-velica-7-node}

> **¿Utiliza el kit Velica 7 Mesh System?** El Hub y los dos nodos incluidos vienen emparejados de fábrica. Para la configuración inicial, siga las instrucciones de [Configuración del sistema Mesh](../gl-vb7200be/index.md#set-up-the-mesh-system).

Siga estos pasos para añadir un nodo adquirido por separado a la red de su router principal. El router principal puede ser el Velica 7 Mesh Hub o cualquier router GL.iNet compatible con la función Mesh.

### Antes de empezar {#before-you-begin}

1. Asegúrese de que el router principal esté encendido, de que haya completado la configuración inicial y de que esté conectado a Internet.
2. Coloque el nodo cerca del router principal para emparejarlos.
3. Encienda el nodo con el adaptador de corriente USB-C de **5V/3A** incluido.
4. Espere a que el LED de estado del nodo **parpadee lentamente en azul**. Esto indica que el nodo está listo para emparejarse.

### Iniciar el emparejamiento {#start-pairing}

Elija uno de los siguientes métodos para emparejar el nodo con el router principal.

??? note "Método 1. Usar los botones Mesh"

    Este método solo se aplica si el router principal es el Velica 7 Mesh Hub (GL-VB7200BE).

    1. Pulse una vez el botón **Mesh** del Hub GL-VB7200BE para iniciar el emparejamiento. El Hub permanecerá en modo de emparejamiento durante 2 minutos.
    2. Antes de que transcurran los 2 minutos, pulse una vez el botón **Mesh** del nodo GL-VB3600BE para iniciar el emparejamiento.
    3. Mantenga ambos dispositivos encendidos y cerca el uno del otro. Espere a que el nodo se una a la red Mesh y sincronice la configuración Wi-Fi del Hub.
    4. Consulte la pantalla táctil del Hub o abra la página **MESH** del panel de administración web para comprobar que el nodo esté en línea.

??? note "Método 2. Buscar desde el router principal"

    1. Conecte un dispositivo, como un ordenador de sobremesa, un portátil o un teléfono inteligente, a la red del router principal.
    2. En el dispositivo conectado, abra un navegador web e introduzca la dirección de administración del router principal. La dirección predeterminada es [http://192.168.8.1](http://192.168.8.1). Si la ha cambiado, utilice la nueva dirección. Inicie sesión con la contraseña de administrador.
    3. Una vez iniciada la sesión, vaya a la página **MESH**. Seleccione el modo **Main Router** y haga clic en **Start Scanning**.

        ![Búsqueda Wi-Fi, paso 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Seleccione su nodo GL-VB3600BE y haga clic en **Add**.

        ![Búsqueda Wi-Fi, paso 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Espere a que el nodo se una a la red y sincronice su configuración. Una vez añadido a la red del router principal, el nodo aparecerá en línea en la topología de la red Mesh, como se muestra a continuación.

        ![Topología de la red Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Opcional) Si necesita añadir más nodos GL-VB3600BE, haga clic en el botón **Add** y seleccione **Wi-Fi Scan** para iniciar la búsqueda.

        ![Añadir un nodo](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Método 3. Enlace troncal por cable"

    En el panel de administración web del router principal, vaya a **MESH** y seleccione **Main Router** si ese modo aún no está activo. Conecte uno de los puertos LAN del router principal a cualquiera de los dos puertos Ethernet del nodo con un cable Cat6/Cat6A o de categoría superior. Espere a que se sincronice la configuración y compruebe la topología de la red Mesh en el panel de administración web del router principal.

    Puede utilizar el puerto restante para conectar un cliente por cable.

> **¿No aparece el nodo?** Compruebe que esté cerca del router principal y que el LED parpadee lentamente en azul. A continuación, repita la búsqueda.

> Si el LED permanece encendido en azul o parpadea rápidamente en azul, espere a que finalice el arranque, el emparejamiento o la actualización del firmware.

> Si el nodo estaba emparejado con otro router, mantenga pulsado el botón **Reset** de la parte inferior del nodo durante **10 segundos** con el nodo encendido. Esta acción borra todos los datos, incluida la información de emparejamiento. Espere a que el LED parpadee lentamente en azul y vuelva a intentar añadir el nodo.

### Colocar el nodo {#place-the-node}

Una vez completado el emparejamiento, traslade el nodo a la zona donde necesite más cobertura. Si utiliza un enlace troncal inalámbrico, mantenga el nodo dentro del alcance Wi-Fi de la red Mesh existente y acérquelo al router principal si la conexión es débil. Si utiliza un enlace troncal por cable, vuelva a conectar el cable Ethernet a una toma conectada a la LAN del router principal. Vuelva a conectar el nodo a la corriente y compruebe que vuelva a estar en línea.

Tras unirse a la red, el nodo utiliza el mismo nombre y la misma contraseña de Wi-Fi que el router principal. Conecte sus dispositivos a la red existente para utilizar la red Mesh en toda la casa.

## Gestionar el nodo {#manage-your-node}

Desde un dispositivo conectado a la red Mesh, inicie sesión en el panel de administración web del router principal. Abra la página **MESH** para comprobar si el nodo está en línea y consultar el tipo de enlace troncal y la calidad de la conexión.

![Gestión del nodo, vista 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Haga clic en un nodo Mesh de la topología para consultar sus datos y realizar las acciones de gestión disponibles.

![Gestión del nodo, vista 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
