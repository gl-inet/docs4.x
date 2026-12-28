# Guide d'utilisation du Slate 7 (GL-BE3600) {#slate-7-gl-be3600-user-guide}

## Aperçu du produit {#product-overview}

Le Slate 7 (GL-BE3600) est le premier routeur de voyage portable Wi-Fi 7 double bande de GL.iNet, conçu avec des technologies Wi-Fi 7 haut de gamme, dont Multi-Link Operation et le 4K QAM. Il offre des débits théoriques double bande de 688Mbps (2.4GHz) et 2882Mbps (5GHz), pour une expérience fluide de streaming 8K et de jeux mobiles. Son écran tactile permet de vérifier l'état du réseau d'un seul coup d'œil et d'effectuer facilement les opérations de base.

Équipé de 2 ports Ethernet 2.5G (1 WAN + 1 LAN) et de 1 port USB 3.0, ce routeur répond aux besoins de connexions filaires à haut débit et d'extension de stockage flexible. Il prend également en charge l'alimentation Type-C PD (5V/3A, 9V/3A, 12V/2.5A) et adopte un format compact et léger facile à transporter. Préinstallé avec AdGuard Home et compatible avec plus de 30 services VPN, il offre une protection renforcée à votre réseau. Alliant mobilité et performances de niveau professionnel, le Slate 7 constitue un excellent choix pour le travail à distance et le partage de réseau en déplacement.

![gl-be3600 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/hardware_info/be3600_interface.jpg){class="glboxshadow"}

## Contenu du colis {#package-contents}

- 1 x Slate 7 (GL-BE3600)
- 1 x Manuel d'utilisation
- 1 x Carte de remerciement
- 1 x Câble Ethernet
- 1 x Câble d'alimentation
- 1 x Adaptateur secteur US
- 3 x Adaptateurs (prises EU, UK et AU)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/first_time_setup/be3600_unboxing.jpg){class="glboxshadow"}

Découvrez la vidéo de déballage du Slate 7 ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/bEuwGm0hQ5k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Écran tactile {#touchscreen}

| Affichage à l'écran                    | Description         |
| :------------------------------------- | :------------------ |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/booting.png){width="400"} | Démarrage |
| ![network](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/network.png){width="400"} | Types et état des connexions réseau<br>**Vert** : actif / connecté<br>**Jaune** : connexion en cours / anormal <br>**Blanc** : connexion inactive |
| ![wifi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/wifi-details.png){width="400"} | Détails du Wi-Fi, y compris le SSID, le mot de passe, le code QR et le bouton marche/arrêt |
| ![vpn](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/vpn_client.png){width="400"} | État du VPN. Une configuration initiale dans le panneau d'administration web est requise |
| ![adguard home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/adguard_home.png){width="400"} | AdGuard Home |
| ![tor](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/tor.png){width="400"} | Tor |
| ![traffic statistics](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/traffic_statistics.png){width="400"} | Statistiques du trafic<br>Il s'agit de la vitesse moyenne de l'ensemble du trafic transitant par le routeur, calculée toutes les 3 secondes |
| ![system usage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/overview.png){width="400"} | Utilisation du système |
| ![time zone](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/time.png){width="400"} | Fuseau horaire |
| ![system menu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/system_settings.png){width="400"} | Menu système<br>Balayez de haut en bas pour accéder au menu système |
| ![unlock](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-unlock.png){width="400"} | Touchez l'écran pour le réveiller, puis faites glisser de gauche à droite pour le déverrouiller |
| ![reboot](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-reboot.png){width="400"} | Après avoir appuyé sur « Reboot », faites glisser de gauche à droite pour confirmer |

## Configuration initiale du Slate 7 {#how-to-set-up-slate-7}

Regardez cette vidéo de configuration ou suivez les étapes ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/YMHQK8wSQGM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>(Dans cette vidéo, nous montrons la configuration du Slate 7 en mode Repeater. Si vous devez configurer le Slate 7 avec une autre méthode de connexion Internet, reportez-vous aux étapes ci-dessous.)</small>

### 1. Mise sous tension {#1-power-on}

Assemblez les deux parties de l'adaptateur secteur. Branchez-le à votre routeur, puis à une prise électrique. Il démarrera automatiquement.

### 2. Connecter un appareil {#2-connect-device}

Connectez un appareil (par exemple un ordinateur, un ordinateur portable ou un smartphone) au routeur via le Wi-Fi ou Ethernet.

- Ethernet

    Connectez votre appareil au port LAN du routeur à l'aide d'un câble Ethernet.

- Wi-Fi

    Sur votre appareil, repérez le nom du réseau Wi-Fi du routeur dans la liste des réseaux disponibles, puis saisissez le mot de passe pour rejoindre le réseau. Le nom du réseau et le mot de passe par défaut sont indiqués sur l'étiquette du routeur.

### 3. Se connecter au panneau d'administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web, saisissez `192.168.8.1` dans la barre d'adresse, puis connectez-vous. Choisissez une langue et définissez votre mot de passe administrateur, puis cliquez sur **Apply**.

### 4. Configuration de la connexion Internet {#4-internet-setup}

**Remarque :** Les instructions suivantes s'appliquent aux utilisateurs qui configurent le routeur via le panneau d'administration web GL.iNet. Si vous préférez utiliser l'application GL.iNet, [téléchargez l'application](https://www.gl-inet.com/app/){target="_blank"} et suivez les instructions à l'écran.

Configurez votre Slate 7 à l'aide de l'une des méthodes de connexion Internet prises en charge : Ethernet, Repeater, Tethering et Cellular. Si vous souhaitez utiliser la fonction [Multi-WAN](../../interface_guide/multi-wan.md), veuillez configurer plus d'une connexion Internet.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_ethernet.jpg){class="glboxshadow"}
    
    Connectez le port WAN du Slate 7 à un appareil amont (par exemple un modem) à l'aide d'un câble Ethernet.
    
    Une fois la connexion Internet établie avec succès, un point vert apparaît dans la section Ethernet de la page INTERNET. Consultez [Se connecter à Internet via un câble Ethernet](../../interface_guide/internet_ethernet.md) pour plus de détails.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_repeater.jpg){class="glboxshadow"}

    1. Sur l'écran INTERNET du panneau d'administration web, repérez la section Repeater et cliquez sur **Connect**.
    2. Sélectionnez un réseau Wi-Fi dans la liste des réseaux disponibles.
    3. Saisissez le mot de passe, puis cliquez sur **Apply**.
    
    Une fois la connexion Internet établie avec succès, un point vert apparaît dans la section Repeater de la page INTERNET. Consultez [Se connecter à Internet via un réseau Wi-Fi existant](../../interface_guide/internet_repeater.md) pour plus de détails.

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_tethering.jpg){class="glboxshadow"}

    1. Connectez votre appareil mobile (par exemple un smartphone ou un dongle USB) au port USB du routeur à l'aide d'un câble USB.
    2. Sur votre appareil mobile, ouvrez les paramètres et activez le partage de connexion USB.
    3. Sur l'écran INTERNET du panneau d'administration web, cliquez sur **Connect** dans la section Tethering.
    
    Une fois la connexion Internet établie avec succès, un point vert apparaît dans la section Tethering de la page INTERNET. Consultez [Se connecter à Internet via le partage de connexion USB](../../interface_guide/internet_tethering.md) pour plus de détails.

    **Remarque** : Si la connexion échoue, vérifiez que l’adaptateur USB PD prend en charge 9V/3A ou 12V/2.5A. Si la puissance est insuffisante, le port USB risque de ne pas alimenter correctement l’appareil connecté. Répétez ensuite les étapes ci-dessus ou connectez-vous au panneau d’administration web pour vérifier l’état de la connexion Tethering.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_cellular.jpg){class="glboxshadow"}

    Branchez un modem USB cellulaire sur le port USB du Slate 7. Cette méthode est utile pour partager la connexion Internet d'un modem USB avec tous les appareils connectés.

    Une fois la connexion Internet établie avec succès, un point vert apparaît dans la section Cellular de la page INTERNET. Consultez [Se connecter à Internet via le réseau cellulaire](../../interface_guide/internet_cellular.md) pour plus de détails.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Slate 7.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## Wireless {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless permet de configurer le Wi-Fi MLO ainsi que les réseaux Main Network, Guest Network et IoT Network. Lors de la création d’un réseau Wi-Fi MLO, sélectionnez les bandes 2.4 GHz et 5 GHz. Pour les réseaux Main Network, Guest Network et IoT Network, vous pouvez configurer chaque bande séparément. Consultez [Wireless](../../interface_guide/wireless.md) pour plus de détails.

## Mesh {#mesh}

Dans la partie gauche du panneau d’administration web, allez dans **MESH**.

Mesh est une fonctionnalité basée sur la norme Wi-Fi EasyMesh™ qui étend la couverture Wi-Fi à tout le domicile et permet une itinérance transparente. Si vous disposez de plusieurs routeurs GL.iNet, configurez-en un comme routeur principal et les autres comme nœuds mesh pour bénéficier d’une itinérance Wi-Fi transparente dans votre domicile. Consultez [Mesh](../../interface_guide/mesh.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche des informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et de téléversement, le trafic total, et permet de bloquer le client ou d'effectuer d'autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

## Services cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account permet de connecter et de gérer vos appareils et services Cloud. Vous pouvez accéder facilement à GoodCloud et à la glinet App afin de gérer votre réseau de façon sécurisée et pratique, où que vous soyez et à tout moment. Consultez [GL.iNet Account](../../interface_guide/glinet_account.md) pour plus de détails.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un moyen simple et pratique d'accéder à distance aux routeurs GL.iNet et de les gérer. Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

=== "GoodPAS"

    GoodPAS est une fonctionnalité réseau conçue pour faciliter l’accès à distance et la gestion des appareils. Elle utilise le protocole AmneziaWG avec obfuscation du trafic pour réduire les risques de détection et d’interception des connexions VPN. GoodPAS permet d’établir des connexions sécurisées entre un Main Node et un ou plusieurs Client Nodes. Slate 7 peut agir comme Client Node et se connecter à un Main Node. Si vous configurez un Main Node sur votre réseau domestique, les appareils connectés à Slate 7 peuvent accéder à distance à ce réseau et y acheminer leur trafic Internet. Consultez [GoodPAS](../../interface_guide/goodpas.md) pour plus de détails.

## VPN {#vpn}

Dans la partie gauche du panneau d’administration web, allez dans **VPN**.

Un VPN (réseau privé virtuel) crée un tunnel de trafic sécurisé et chiffré entre votre appareil et le serveur VPN. Il renforce la confidentialité et la sécurité du client VPN et permet d’accéder à un réseau distant du côté du serveur VPN.

Cliquez sur les onglets suivants pour découvrir les fonctions VPN des routeurs GL.iNet.

=== "VPN Dashboard"

    Le VPN Dashboard affiche les détails de la connexion VPN, notamment les règles de routage, le serveur connecté, les statistiques de trafic, l’IP virtuelle du client et le journal de connexion. Il permet aussi de configurer des paramètres avancés comme le Kill Switch VPN, le masquage IP et la MTU. Pour plus d’informations, consultez [VPN Dashboard](../../interface_guide/vpn_dashboard.md).

=== "VPN Client Profile"

    La page VPN Client Profile simplifie la gestion des connexions du client VPN. Vous pouvez vous connecter à certains services VPN intégrés et télécharger facilement leurs profils de connexion, ou importer manuellement des fichiers de configuration exportés depuis le site d’un autre fournisseur VPN. Pour plus d’informations, consultez [VPN Client Profile](../../interface_guide/vpn_client_profile.md).

    - Pour configurer le routeur comme client OpenVPN, consultez [OpenVPN Client](../../interface_guide/openvpn_client.md).
    - Pour configurer le routeur comme client WireGuard, consultez [WireGuard Client](../../interface_guide/wireguard_client.md).

=== "OpenVPN Server"

    OpenVPN est un protocole VPN open source qui utilise des techniques de réseau privé virtuel pour établir des connexions sécurisées de site à site ou de point à point. Vous pouvez configurer le routeur comme serveur OpenVPN. Consultez [OpenVPN Server](../../interface_guide/openvpn_server.md) pour plus de détails.

=== "WireGuard Server"

    WireGuard® est un VPN simple, rapide et moderne qui utilise des techniques cryptographiques de pointe. Il vise à être plus rapide, plus simple, plus léger et plus utile qu’IPSec, sans sa complexité. Vous pouvez configurer le routeur comme serveur WireGuard. Consultez [WireGuard Server](../../interface_guide/wireguard_server.md) pour plus de détails.

## Réseau {#network}

Dans la partie gauche du panneau d’administration web, allez dans **NETWORK**.

=== "Multi-WAN"

    Multi-WAN est une fonctionnalité réseau qui vous permet de configurer votre routeur avec plusieurs connexions Internet (par exemple Cellular, Repeater et Ethernet) en même temps. Si votre connexion Internet actuelle échoue, le routeur bascule automatiquement vers une autre connexion Internet. Cela garantit un accès à Internet fluide et ininterrompu. Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "Subnet"

    Cette page permet de configurer et de gérer de manière centralisée **Main Network**, **Guest Network**, **IoT Network** et les **VLAN Networks** personnalisés. Vous pouvez créer et gérer plusieurs sous-réseaux afin d’isoler différents types d’appareils ou de trafic. Consultez [Subnet](../../interface_guide/subnet.md) pour plus de détails.

=== "Ethernet Port"

    La page Ethernet Port permet de consulter l’état de connexion de chaque port, de gérer le rôle des ports Ethernet (WAN/LAN) et d’afficher des détails comme l’adresse MAC et la vitesse négociée. Vous pouvez également affecter des ports physiques aux sous-réseaux que vous avez créés. Consultez [Port Ethernet](../../interface_guide/ethernet_port_v4.10.md) pour plus de détails.

<br>

=== "DNS"

    La page DNS vous permet de définir des serveurs DNS personnalisés, d’activer la protection contre les attaques de rebinding DNS, de remplacer les paramètres DNS de tous les clients et d’autoriser les DNS personnalisés à remplacer les DNS VPN. Vous pouvez utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou spécifier manuellement des serveurs DNS personnalisés. Consultez [DNS](../../interface_guide/dns.md) pour plus de détails.

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet, conçue pour remplacer IPv4. Elle offre un espace d'adressage beaucoup plus vaste, permettant un nombre pratiquement illimité d'adresses IP uniques, ce qui est essentiel pour accueillir le nombre croissant d'appareils connectés à Internet. Consultez [IPV6](../../interface_guide/ipv6.md) pour plus de détails.

=== "IGMP Snooping"

    IGMP snooping est une technique d'optimisation réseau utilisée dans les commutateurs Ethernet pour gérer et contrôler le trafic multicast. Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

<br>

=== "Network Mode"

    La page Network Mode permet de configurer le rôle opérationnel du routeur pour répondre à différents besoins de déploiement réseau. Vous pouvez choisir parmi plusieurs modes, de la couverture Wi-Fi domestique aux réseaux multi-liens d'entreprise ; chaque mode active ou désactive des fonctions précises du routeur afin d'optimiser les performances. Consultez [Network Mode](../../interface_guide/network_mode.md) pour plus de détails.

=== "Drop-in Gateway"

    Drop-in Gateway étend les fonctionnalités de votre routeur principal, notamment AdGuard Home, le DNS chiffré et le client VPN. Consultez [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) pour plus de détails.

=== "Network Acceleration"

    L'accélération réseau peut réduire la charge du CPU et accélérer le transfert des paquets de trafic. Consultez [Network Acceleration](../../interface_guide/network_acceleration.md) pour plus de détails.

## Contrôle du trafic {#flow-control}

Dans la partie gauche du panneau d’administration web, allez dans **FLOW CONTROL**.

=== "DPI Engine"

    DPI (Deep Packet Inspection) est une fonction essentielle de la gestion intelligente des réseaux. Elle dépasse les limites des routeurs traditionnels, qui identifient uniquement les adresses source ou de destination, en analysant en profondeur le contenu des paquets. La comparaison avec une bibliothèque de signatures identifie avec précision les applications et sites Web consultés afin d’affiner la classification et le contrôle du trafic.
    
    Intégrée à [Netify](https://www.netify.ai/){target="_blank"}, la fonction DPI de GL.iNet utilise un module embarqué léger pour un déploiement efficace. Grâce à la base de signatures Netify mise à jour en ligne, elle assure une gestion fiable et un contrôle du réseau plus précis et efficace. Consultez [DPI Engine](../../interface_guide/dpi_engine.md) pour plus de détails.

=== "Data Statistics"

    Data Statistics propose un tableau de bord intelligent qui classe et représente l’utilisation du réseau par application. Il permet de surveiller le trafic en temps réel et l’historique afin de mieux comprendre et contrôler le réseau. Consultez [Data Statistics](../../interface_guide/data_statistics.md) pour plus de détails.

=== "Content Filter"

    Content Filter assure une sécurité en ligne intelligente grâce à la classification DPI et bloque automatiquement les sites Web dangereux ou malveillants afin de préserver la sécurité du réseau. Consultez [Content Filter](../../interface_guide/content_filter.md) pour plus de détails.

<br>

=== "QoS"

    QoS (Quality of Service) optimise l’attribution de la bande passante en donnant la priorité aux activités importantes, par exemple les appels vidéo et les jeux, en cas de congestion. Cela réduit la latence et améliore les performances globales du réseau. Cette fonction s’applique au trafic des clients locaux et des tunnels VPN Client, mais pas au trafic reçu lorsque le routeur fonctionne comme VPN Server. Consultez [QoS](../../interface_guide/qos.md) pour plus de détails.

=== "SQM"

    SQM (Smart Queue Management) gère intelligemment le trafic réseau du routeur afin de réduire la latence et le « bufferbloat », pour des jeux et des appels vocaux plus fluides. Consultez [SQM](../../interface_guide/sqm.md) pour plus de détails.

=== "Parental Control"

    Parental Control vous permet de gérer les activités en ligne de vos enfants grâce à des horaires flexibles et à des restrictions de contenu. Vous pouvez bloquer les applications et sites web inappropriés en un clic ou saisir manuellement des domaines selon vos besoins. Consultez [contrôle parental](../../interface_guide/parental_control_v4.9.md) pour plus de détails.

## Sécurité {#security}

Dans la partie gauche du panneau d’administration web, allez dans **SECURITY**.

=== "Port Forwarding"

    La redirection de port permet aux serveurs distants et aux appareils sur Internet d'accéder aux appareils situés sur un réseau privé. Consultez [Port Forwarding](../../interface_guide/port_forwarding.md) pour plus de détails.

=== "ACL"

    ACL, ou Access Control List, permet de créer des règles de gestion du trafic réseau selon les protocoles de connexion, les adresses des appareils et les ports. Ces règles autorisent ou bloquent l’accès au réseau. Si plusieurs règles ACL sont en conflit, le système applique celle dont la priorité est la plus élevée. Consultez [ACL](../../interface_guide/acl.md) pour plus de détails.

=== "Admin Access"

    Admin Access permet de configurer différents paramètres de sécurité afin de protéger le réseau et le routeur contre les accès non autorisés. Cette page comprend les options suivantes :

    * Local Access Control : gérez et limitez l'accès à l'interface du routeur depuis les appareils connectés à votre réseau local.
    * Remote Access Control : configurez et limitez l'accès à l'interface du routeur depuis des emplacements distants sur Internet, pour renforcer la sécurité face aux menaces externes.
    * Open Ports on Router : contrôlez quels ports sont ouverts sur le routeur afin de réduire les vulnérabilités potentielles et les accès non autorisés.

    Consultez [Admin Access](../../interface_guide/admin_access.md) pour plus de détails.

=== "NAT Mode"

    La page NAT Mode vous permet d'activer ou de désactiver les fonctions Full Cone NAT et SIP ALG. Consultez [NAT Mode](../../interface_guide/nat_settings.md) pour plus de détails.

## Applications {#applications}

Dans la partie gauche du panneau d’administration web, allez dans **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in est un composant logiciel qui ajoute des fonctionnalités spécifiques à un programme existant, afin de permettre sa personnalisation et l'extension de ses capacités. Consultez [Plug-ins](../../interface_guide/plugins.md) pour plus de détails.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) détecte et met automatiquement à jour en temps réel l'adresse IP associée à un domaine. Il associe un nom de domaine à l'adresse IP publique dynamique de votre routeur, ce qui vous permet d'accéder à votre réseau à distance sans adresse IP statique. Consultez [Dynamic DNS](../../interface_guide/ddns.md) pour plus de détails.

=== "Network Storage"

    Le stockage réseau désigne une solution centralisée de stockage de données qui permet à plusieurs utilisateurs et appareils d'accéder à des fichiers et de les partager sur un réseau. Consultez [Stockage réseau](../../interface_guide/network_storage.md) pour plus de détails.

<br>

=== "AdGuard Home"

    AdGuard Home est une solution de blocage des publicités et des trackers à l'échelle du réseau, qui agit comme un serveur DNS afin de filtrer les contenus indésirables sur tous les appareils connectés à un réseau domestique. Consultez [AdGuard Home](../../interface_guide/adguardhome.md) pour plus de détails.

=== "Tailscale"

    Tailscale est un service VPN qui vous permet d'accéder à vos appareils et à vos applications où que vous soyez. Consultez [Tailscale](../../interface_guide/tailscale.md) pour plus de détails.

=== "ZeroTier"

    ZeroTier est une solution réseau définie par logiciel qui permet de créer des réseaux virtuels sécurisés sur Internet, en connectant les appareils comme s'ils se trouvaient sur le même réseau local. Consultez [ZeroTier](../../interface_guide/zerotier.md) pour plus de détails.

=== "Tor"

    Tor, abréviation de The Onion Router, est un réseau axé sur la confidentialité qui permet des communications anonymes sur Internet. Il fait transiter le trafic Internet par une série de serveurs gérés par des bénévoles (nœuds) afin de masquer l'emplacement et l'utilisation de l'utilisateur, ce qui rend le suivi des activités en ligne difficile. Consultez [Tor](../../interface_guide/tor.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Overview"

    La page Overview fournit un aperçu complet de l'état actuel de votre routeur et de ses indicateurs de performance. Sur cette page, vous pouvez afficher :

    * CPU Average Load : surveillez la charge moyenne du CPU de votre routeur afin d'évaluer les performances et d'identifier les éventuels goulots d'étranglement.
    * Memory Usage : vérifiez la quantité de mémoire utilisée par votre routeur pour faciliter la gestion des ressources.
    * LED Control : activez ou désactivez les LED du routeur afin de personnaliser les indicateurs visuels de l'appareil.
    * Flash Usage : consultez l'utilisation du stockage flash du routeur afin de vous assurer qu'il reste suffisamment d'espace pour le firmware et les données de configuration.
    * Device Info : accédez aux informations détaillées du système du routeur, notamment la durée de fonctionnement, le nom d'hôte, le modèle, l'architecture, la version d'OpenWrt, la version du noyau, l'ID de l'appareil, la MAC de l'appareil et son numéro de série.
    * External Storage : vérifiez l'état des périphériques de stockage externes connectés au routeur, comme des clés USB ou des cartes TF.
    
    Ces fonctions fournissent des informations et des contrôles essentiels pour gérer et surveiller efficacement le fonctionnement de votre routeur. Consultez [Overview](../../interface_guide/system_overview.md) pour plus de détails.

=== "Admin Password"

    La page Admin Password permet de gérer le mot de passe de l’interface d’administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres. Consultez [Admin Password](../../interface_guide/admin_password.md) pour plus de détails.

=== "Upgrade"

    La page Upgrade sert à mettre à jour le firmware de votre routeur vers la version la plus récente, afin d'améliorer les performances, la sécurité et les fonctionnalités. Cette page propose deux options de mise à niveau :

    * Firmware Online Upgrade : recherche automatiquement la dernière version du firmware sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Firmware Local Upgrade : téléverse manuellement un fichier de firmware depuis votre ordinateur pour mettre à jour le routeur, ce qui vous permet de contrôler la version installée et le moment de la mise à jour.

    Ces options vous permettent de maintenir votre routeur à jour avec les dernières améliorations et correctifs. Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

<br>

=== "Scheduled Tasks"

    La page Scheduled Tasks vous permet d'automatiser différentes fonctions du routeur selon un calendrier prédéfini, pour plus de praticité et d'efficacité. Les principales fonctions de cette page comprennent :

    * LED Display Schedule : définissez un calendrier pour allumer ou éteindre automatiquement les LED du routeur, afin de réduire la pollution lumineuse à certaines heures.
    * Schedule Reboot : configurez le redémarrage automatique du routeur à des intervalles définis afin de maintenir des performances et une stabilité optimales.
    * Wi-Fi Status Schedule : définissez un calendrier pour contrôler la bande Wi-Fi 5GHz / 2.4GHz / MLO, afin de mieux gérer la disponibilité du réseau et la consommation électrique.
    
    Ces options de planification vous offrent davantage de contrôle sur le fonctionnement de votre routeur afin qu'il réponde à vos besoins et à vos préférences. Consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) pour plus de détails.

=== "Display Management"

    La page Display Management propose un ensemble complet de fonctions pour gérer l'écran tactile et les paramètres associés.
    
    - Function Management : gérez les fonctions affichées sur l'écran tactile afin d'adapter l'affichage à vos besoins.
    - Lock Screen : personnalisez les paramètres de l'écran verrouillé. Vous pouvez définir le fond d'écran et le réveil de l'écran.
    - Brightness : réglez la luminosité de l'écran tactile. Utilisez le curseur ou saisissez un niveau précis (de 1 à 10) en fonction des conditions d'éclairage.
    - Auto Lock : définissez le délai avant le verrouillage automatique de l'écran lorsqu'il n'y a aucune activité. La plage va de 1 à 30 minutes.
    - Screen Always On : activez ou désactivez cette option pour décider si l'écran tactile reste allumé en continu ou s'éteint après une période d'inactivité.
    - Enable Screen Passcode : ajoutez une couche de sécurité supplémentaire en activant un code d'accès pour l'écran tactile.

    Consultez [Display Management](../../interface_guide/display_management.md) pour plus de détails.

=== "Time Zone"

    La page Time Zone vous permet de définir le fuseau horaire correct pour votre routeur, afin que toutes les tâches planifiées, les journaux et les événements système soient horodatés avec précision selon votre heure locale. Ce paramètre est essentiel pour tenir des enregistrements précis et garantir l'exécution correcte des configurations basées sur l'heure. Consultez [Time Zone](../../interface_guide/time_zone.md) pour plus de détails.

<br>

=== "Toggle Button Settings"

    La page Toggle Button Settings vous permet de configurer le bouton bascule physique de votre routeur, afin d'y attribuer des fonctions spécifiques pour un accès et un contrôle rapides. Cette fonctionnalité offre des raccourcis pratiques pour les tâches et réglages courants, améliore l'expérience utilisateur et simplifie la gestion du routeur. Consultez [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) pour plus de détails.

=== "Reset Firmware"

    La page Reset Firmware vous permet de rétablir les paramètres par défaut de la version actuelle du firmware de votre routeur, en effaçant toutes les configurations personnalisées. Ce processus restaure les paramètres par défaut de la version du firmware actuellement installée. Cela peut être utile pour résoudre des problèmes persistants ou repartir d'une configuration propre avec les paramètres par défaut du firmware actuel. Consultez [Reset Firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Log"

    La page Log donne accès à différents journaux qui enregistrent les activités et événements du routeur, ce qui facilite le dépannage et le suivi des performances. Cette page comprend :

    * System Log : des journaux détaillés des événements et activités au niveau système.
    * Kernel Log : des journaux liés aux opérations et événements du noyau.
    * Crash Log : des enregistrements des plantages et erreurs du système, utiles pour diagnostiquer les problèmes critiques.
    * Cloud Log : des journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Nginx Log : des journaux du serveur web Nginx, s'il est utilisé par le routeur, détaillant le trafic web et le fonctionnement du serveur.
    
    En outre, la page comporte un bouton Export Log qui vous permet d'exporter tous les journaux collectés pour analyse par le support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle. Consultez [Log](../../interface_guide/log.md) pour plus de détails.

=== "Advanced Settings"

    La page Advanced Settings donne accès à des options de configuration avancées via l'interface OpenWrt LuCI, permettant aux utilisateurs expérimentés d'ajuster finement les paramètres et fonctionnalités du routeur au-delà des options de l'interface de base. Cela inclut des configurations réseau détaillées, des paramètres de pare-feu et d'autres personnalisations système avancées. Consultez [Advanced Settings](../../interface_guide/advanced_settings.md) pour plus de détails.

## Déclaration UE de conformité {#declaration-of-conformity}

Par la présente, GL TECHNOLOGIES (HONG KONG) LIMITED déclare que le type d'équipement radio [Routeur de voyage Wi-Fi 7 bi-bande, GL-BE3600] est conforme aux exigences essentielles et aux autres dispositions pertinentes de la Directive 2014/53/UE. Le texte intégral de la déclaration de conformité UE est disponible à l'adresse suivante: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
