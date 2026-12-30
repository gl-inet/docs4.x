# Réseau IoT {#iot-network}

> La fonction IoT Network a été introduite dans le firmware v4.9.

Avec le firmware v4.10, le réseau IoT se trouve sur la page [Sous-réseau](subnet.md). À partir du firmware v4.11, il se trouve sur la page [LAN](lan_4.11.md).

---

Sur la gauche du panneau d'administration web, accédez à **NETWORK** -> **IoT Network**. 

Cette page vous permet de créer un réseau Wi‑Fi dédié aux appareils IoT. Isolé du réseau principal, il offre une meilleure compatibilité et une sécurité renforcée.

**Note**: Certains modèles (par exemple GL-MT5000, GL-MT2500/GL-MT2500A) ne disposent pas de fonctionnalité Wi‑Fi ; les paramètres **IoT Network** ne sont donc pas disponibles dans leur panneau d'administration web. Le GL-E5800 ne prend pas non plus en charge IoT Network.

Cette page comprend deux sections : les paramètres de base et les paramètres du serveur DHCP.

## Paramètres de base {#basic-settings}

Vous pouvez définir le sous-réseau dans les plages d'adresses privées IPv4 suivantes : `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8`

![iot network 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot1.png){class="glboxshadow"}

- **Gateway**

    La **passerelle par défaut** du réseau IoT est **192.168.10.1**. Si elle entre en conflit avec votre réseau local, remplacez-la par une autre adresse.

- **Netmask**
    
    La valeur par défaut est **255.255.255.0**. Vous pouvez également sélectionner **255.255.0.0** si vous avez besoin d'un sous-réseau plus large avec davantage d'adresses IP.

- **AP Isolation**

    Cette fonctionnalité est disponible depuis le firmware v4.5.

    Elle permet d'isoler les appareils clients dans un segment réseau distinct. Ces appareils ne pourront pas communiquer avec les autres appareils du même réseau.

    **Remarque :** AP Isolation s’applique uniquement aux clients Wi-Fi. Les appareils connectés par câble ne sont pas concernés.

- **Block WAN Subnets**

    Cette fonctionnalité est disponible depuis le firmware v4.8.

    Lorsqu'elle est activée, le réseau IoT ne peut pas accéder au réseau amont ni à son sous-réseau.

## Serveur DHCP {#dhcp-server}

Si **IoT Network** est activé, son serveur DHCP sera activé en conséquence.

Le serveur DHCP attribue automatiquement des adresses IP et d'autres paramètres de communication à chaque appareil client connecté au réseau IoT. Si le serveur DHCP est désactivé, vous devrez configurer manuellement les paramètres réseau des appareils clients. Cliquez [ici](../tutorials/manually_configure_static_ip.md) pour savoir comment configurer manuellement une adresse IP statique.

Vous pouvez modifier les adresses IP de début et de fin selon vos besoins, par exemple si votre réseau s'agrandit ou se réduit, en cas de conflit d'adresses IP, ou si la plage du masque de sous-réseau est modifiée.

![iot network 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot2.png){class="glboxshadow"}

Cliquez sur **Advanced** pour effectuer une configuration supplémentaire selon vos besoins.

![iot network 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot3.png){class="glboxshadow"}

![iot network 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/iot_network/iot4.png){class="glboxshadow"}

- **Lease Time** : durée pendant laquelle une adresse IP attribuée par DHCP reste valide pour un appareil.

- **Gateway** : appareil qui route le trafic entre le réseau IoT et les réseaux externes, tels qu'Internet.

- **DNS Server 1** : serveur principal qui traduit les noms de domaine en adresses IP.

- **DNS Server 2** : serveur secondaire utilisé pour la résolution des noms de domaine si le serveur DNS principal est indisponible.

- **LPR Server** : (Line Printer Remote Server) service qui gère les travaux d'impression et permet aux appareils du réseau d'envoyer des demandes d'impression à des imprimantes distantes. Plusieurs ports d'imprimante LPR peuvent être configurés.

---

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
