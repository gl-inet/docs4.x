# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) es una función de aceleración de OpenVPN. Cuando un dispositivo la utiliza, el cifrado y descifrado de paquetes se realizan en el kernel en lugar de en el proceso de OpenVPN del espacio de usuario. Esto aumenta considerablemente el rendimiento de la VPN y reduce el uso de la CPU en ese dispositivo.

En este artículo se explica qué es OpenVPN DCO, cómo funciona en los routers GL.iNet y cómo comprobar si un dispositivo lo admite.

## 1. Qué es OpenVPN DCO {#1-what-is-openvpn-dco}

Una conexión OpenVPN consta de dos partes:

* **Canal de control** – establecimiento de la conexión TLS, autenticación, negociación de claves y gestión de la sesión.

* **Canal de datos** – cifrado, descifrado y reenvío de cada paquete que atraviesa el túnel.

Tradicionalmente, ambas partes se ejecutan en el proceso `openvpn` del espacio de usuario. Cada paquete debe copiarse del kernel al proceso de OpenVPN para cifrarlo o descifrarlo. Después se copia de nuevo al kernel para reenviarlo. Esta doble copia y el procesamiento en un solo hilo son la razón principal por la que el rendimiento de OpenVPN suele limitarse a unos cientos de Mbps, incluso en equipos rápidos.

OpenVPN DCO (Data Channel Offload, también escrito `ovpn-dco`) traslada el **canal de datos** al kernel mediante un módulo específico. El proceso `openvpn` del espacio de usuario conserva solo el **canal de control** y actúa como aplicación del plano de control.

* Los paquetes se cifran, descifran y reenvían directamente en el espacio del kernel, sin pasar por el proceso del espacio de usuario.

* El trabajo puede repartirse entre varios núcleos de la CPU, por lo que el rendimiento deja de estar limitado a un único proceso.

* Los certificados, la autenticación y el secreto perfecto hacia adelante (Perfect Forward Secrecy) siguen funcionando igual. El canal de datos debe usar un algoritmo de cifrado AEAD compatible.

La tabla siguiente resume las diferencias.

|                      | OpenVPN sin DCO | OpenVPN con DCO |
| -------------------- | --------------- | --------------- |
| Canal de datos | Espacio de usuario (proceso `openvpn`) | Espacio del kernel (módulo DCO del kernel) |
| Canal de control | Espacio de usuario | Espacio de usuario (sin cambios) |
| Copias de paquetes | Del kernel al espacio de usuario y de vuelta al kernel | Mínimas, dentro del kernel |
| Uso de varios núcleos | Un solo hilo, limitado a un núcleo de la CPU | Procesamiento en paralelo, repartido entre varios núcleos de la CPU |
| Cifrado del canal de datos | Algoritmos AEAD y algoritmos compatibles que no son AEAD | Solo AEAD, como AES-GCM o CHACHA20-POLY1305 |
| Rendimiento típico | Cientos de Mbps | Hasta varios Gbps, según el hardware |

OpenVPN DCO requiere **OpenVPN 2.6.0 o posterior** y un módulo DCO compatible con el kernel. Si la configuración incluye una opción incompatible con DCO, como la compresión, OpenVPN puede desactivar DCO y utilizar el canal de datos tradicional del espacio de usuario.

## 2. OpenVPN DCO en routers GL.iNet {#2-openvpn-dco-on-glinet-routers}

### 2.1 Ventajas {#21-benefits}

OpenVPN DCO está integrado en el firmware de los routers GL.iNet y no requiere instalar paquetes adicionales. Si el firmware incluye esta función y el túnel negociado con el extremo remoto es compatible con DCO, el router procesa el canal de datos en el kernel.

* **Mayor rendimiento de OpenVPN.** Según el modelo, OpenVPN puede alcanzar varios cientos de Mbps y hasta 1.5 Gbps, lo que permite aprovechar conexiones de banda ancha de un gigabit.

* **Menor carga de la CPU y menor latencia.** El cifrado deja de ocupar toda la CPU, por lo que el router sigue respondiendo y las demás funciones (Wi-Fi, bloqueo de anuncios y estadísticas de tráfico) pueden funcionar con normalidad.

* **Mayor estabilidad en sesiones prolongadas.** El procesamiento en el espacio del kernel evita los cuellos de botella del proceso del espacio de usuario cuando hay mucho tráfico. Esto beneficia a los enlaces de sitio a sitio y a los túneles permanentes.

DCO se aplica tanto si el router GL.iNet funciona como **cliente OpenVPN** (se conecta a un servicio VPN o a un servidor remoto) como si funciona como **servidor OpenVPN** (acepta conexiones de clientes remotos).

La velocidad de OpenVPN también depende del dispositivo del extremo remoto. Si este no admite DCO, procesa los paquetes en el espacio de usuario y limita la velocidad del túnel.

### 2.2 Modelos compatibles {#22-supported-models}

OpenVPN DCO está disponible en los routers GL.iNet que se pueden actualizar al **firmware v4.8 o posterior**. Estos modelos ya incluyen **OpenVPN 2.6.0 o posterior**, la versión mínima necesaria para DCO.

??? "Modelos compatibles"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **Nota**: Los modelos marcados con ※ admiten OpenVPN DCO en el firmware beta v4.8.2 o posterior.

??? "Modelos no compatibles"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

### 2.3 Cómo activarlo {#23-how-to-enable-it}

En los routers GL.iNet compatibles, OpenVPN DCO está integrado en el firmware y se utiliza automáticamente.

Si el router GL.iNet cumple todos los requisitos siguientes, usará DCO automáticamente cada vez que se establezca un túnel OpenVPN. El dispositivo del otro extremo comprueba por separado si puede usar DCO. Consulte [3.2 Comprobación de compatibilidad](#32-compatibility-check).

1. Utilice un modelo compatible. Consulte [2.2 Modelos compatibles](#22-supported-models).
2. Actualice el firmware a v4.8 o posterior.
3. Configure el [cliente OpenVPN](../interface_guide/openvpn_client.md) o el [servidor OpenVPN](../interface_guide/openvpn_server.md) en el router GL.iNet.
4. Use el modo **Tun** con un perfil de cliente TUN compatible. Mantenga el algoritmo de cifrado predeterminado **AES-256-GCM** o elija otro algoritmo AEAD compatible, como CHACHA20-POLY1305. Compruebe si el perfil incluye opciones incompatibles con DCO, como `compress` o `disable-dco`.

## 3. OpenVPN DCO en otros dispositivos {#3-openvpn-dco-on-other-devices}

### 3.1 Caso de uso habitual {#31-typical-scenario}

Un caso habitual consiste en usar el router GL.iNet como **servidor OpenVPN** (en casa, en la oficina o en un router de viaje con IP pública) e importar el archivo de configuración del cliente en otro dispositivo compatible con OpenVPN DCO, por ejemplo:

* otro router GL.iNet que actúe como cliente del túnel de sitio a sitio o de acceso remoto

* un PC con Linux, un mini-PC o un servidor x86 que utilice OpenVPN 2.6.0 o posterior con el módulo DCO del kernel

* otro router, NAS o equipo cuyo firmware incluya OpenVPN 2.6.0 o posterior con DCO activado

### 3.2 Comprobación de compatibilidad {#32-compatibility-check}

Compruebe que el dispositivo del extremo remoto cumple todas las condiciones siguientes.

??? "Condición 1. OpenVPN 2.6.0 o posterior con un módulo DCO compatible con el kernel"

    Ejecute el comando siguiente en el dispositivo.

    ```
    openvpn --version
    ```

    Se deben cumplir tres requisitos. La versión debe ser **2.6.0 o posterior**, la compilación de OpenVPN debe admitir DCO y debe haber un módulo DCO compatible con el kernel en ejecución.

    En OpenVPN 2.6, el indicador `[DCO]` en el resultado del comando indica que la compilación de OpenVPN admite DCO. La disponibilidad del módulo del kernel y el uso de DCO en el túnel se comprueban por separado.

    En Linux, inicie el túnel y consulte el registro de inicio de OpenVPN. Un mensaje como `DCO device tun0 opened` confirma que OpenVPN ha abierto una interfaz DCO. El nombre de la interfaz puede variar. Si en el registro aparece el mensaje "Kernel support for ovpn-dco missing, disabling data channel offload", el kernel carece de la compatibilidad necesaria y DCO está desactivado.

??? "Condición 2. El algoritmo de cifrado es AES-GCM o CHACHA20-POLY1305"

    DCO solo admite algoritmos de cifrado AEAD. Compruebe el ajuste `data-ciphers` o `cipher` en las opciones que envía el servidor o en el perfil del cliente.

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    En los routers GL.iNet, el **Encryption Algorithm** predeterminado es **AES-256-GCM**. En OpenVPN 2.6, compruebe la configuración de `data-ciphers` en ambos extremos y verifique que el túnel negocie un algoritmo AEAD compatible.

    Si el túnel está configurado con un algoritmo antiguo, como AES-256-CBC, DCO no se utiliza.

??? "Condición 3. La configuración no incluye opciones incompatibles con DCO"

    En el servidor, configure **Device Mode** en **Tun** y utilice un perfil de cliente TUN compatible. Revise la configuración local de cada extremo y las opciones enviadas por el servidor para detectar ajustes que desactiven DCO.

    * `disable-dco`

    * `compress`

    * Cualquier otra opción incompatible con DCO

    Si hay alguna de estas opciones, OpenVPN desactiva DCO automáticamente.

**Lista rápida de comprobación**

| Comprobación | Requisito |
| ------------ | --------- |
| `openvpn --version` | 2.6.0 o posterior |
| Compatibilidad con DCO | La compilación de OpenVPN admite DCO, hay un módulo compatible con el kernel y los registros de inicio confirman el uso de DCO |
| Cifrado del canal de datos | AES-GCM o CHACHA20-POLY1305 |
| Opciones enviadas por el servidor y perfil del cliente | No contienen `disable-dco`, `compress` ni ninguna otra opción incompatible con DCO |

### 3.3 Pasos de configuración {#33-setup-steps}

Los pasos son los mismos para cualquier dispositivo que utilice como cliente.

1. En el router GL.iNet, vaya a **VPN** -> **OpenVPN Server**. Para la configuración inicial, haga clic en **Generate Configuration**. Compruebe que **Device Mode** esté en **TUN** y **Encryption Algorithm** en **AES-256-GCM**. A continuación, haga clic en **Export Client Configuration**.
2. Inicie el servidor OpenVPN.
3. Importe el archivo `.ovpn` en el otro dispositivo junto con las credenciales, si las hay.
4. Inicie el túnel. Cada dispositivo comprueba si cumple las condiciones de [3.2 Comprobación de compatibilidad](#32-compatibility-check). Si las cumple, traslada el canal de datos al kernel.

* **Cada extremo comprueba su propia configuración.** Tanto el cliente como el servidor OpenVPN necesitan compatibilidad local con DCO y una configuración de túnel compatible.
* **Cada extremo puede trasladar el procesamiento al kernel de forma independiente.** Un dispositivo usa DCO si lo permiten su propia configuración y los ajustes negociados para el túnel. Si el otro extremo no admite DCO, el túnel se establece normalmente y su dispositivo sigue utilizando DCO. El otro extremo procesa los paquetes en el espacio de usuario, lo que limita la velocidad total.
* **Muchos servicios VPN públicos no usan DCO.** Muchos proveedores comerciales aún no lo han activado en sus servidores. Su router puede seguir utilizando DCO, pero el procesamiento en el espacio de usuario del servidor del proveedor limita la velocidad del túnel. Para usar DCO en ambos extremos, una opción fiable es alojar su propio servidor, por ejemplo, en un router GL.iNet.

---

Artículos relacionados

* [Cliente OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [Servidor OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN data channel offload (README oficial)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: Unleashing Superior VPN Performance](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

¿Todavía tiene preguntas? Visite nuestro [foro de la comunidad](https://forum.gl-inet.com){target="_blank"} o [contáctenos](https://www.gl-inet.com/contacts/){target="_blank"}.
