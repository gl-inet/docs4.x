# Guide de l’utilisateur de Flint 4 (GL-BE14000) {#flint-4-gl-be14000-user-guide}

## Présentation du produit {#product-overview}

Flint 4 (GL‑BE14000) redéfinit les possibilités d’un routeur domestique. Il propose le Wi‑Fi 7 tri-bande avec MLO, avec des débits maximaux de 688 Mbit/s (2,4 GHz) + 4 323 Mbit/s (5 GHz) + 8 646 Mbit/s (6 GHz). Pour les connexions filaires, il dispose d’une infrastructure entièrement multi-gigabit comprenant un port WAN/LAN 10G SFP+, un port WAN/LAN 10GE, un port WAN/LAN 2,5GE, trois ports LAN 2,5GE et quatre ports LAN 1GE. Il prend en charge les VPN hautes performances et atteint jusqu’à 1,5 Gbit/s avec WireGuard® comme avec OpenVPN DCO. Son écran tactile de 2,4 pouces permet de surveiller l’état du réseau en temps réel et de consulter directement les principales données réseau sur l’appareil.

![be14000 interfaces](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/hardware/be14000_interfaces.png){class="glboxshadow"}

## Contenu de l’emballage {#package-contents}

- 1 Flint 4 (GL-BE14000)
- 1 adaptateur secteur
- 1 câble Ethernet
- 1 manuel de l’utilisateur
- 1 carte de remerciement
- 1 convertisseur (selon le pays de livraison)

Regardez ci-dessous la vidéo de déballage de Flint 4.

<iframe width="560" height="315" src="https://www.youtube.com/embed/x48iKZaLaN0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Écran tactile {#touchscreen}

| Affichage à l’écran | Description |
| :------------------ | :---------- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/power_on.png){width="500"} | Démarrage |
| ![set admin password](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/set_admin.png){width="400"} | Définir le mot de passe administrateur |
| ![set Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/set-wifi.png){width="400"} | Configurer le Wi-Fi |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/home.png){width="400"} | Écran d’accueil<br>**Gauche** : heure système, vitesse du réseau et raccourcis vers Wi-Fi, Clients, DPI, VPN et d’autres fonctions.<br>**Droite** : quatre modes de connexion : Ethernet, Repeater, Tethering et Cellular |
| ![internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/touchscreen/internet.png){width="400"} | État du réseau<br>**Bleu** : actif / connecté à Internet<br>**Jaune** : connexion en cours / échec réseau<br>**Blanc** : connexion inactive |

## Configuration de Flint 4 {#how-to-set-up-flint-4}

Regardez cette vidéo de configuration ou suivez les étapes ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/N3zw02XGFSU" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Mise sous tension {#1-power-on}

Assemblez les deux parties de l’adaptateur secteur. Branchez-le au routeur, puis sur une prise électrique. Le routeur démarre automatiquement.

### 2. Connexion d’un appareil {#2-connect-device}

Connectez un appareil, par exemple un ordinateur, un ordinateur portable ou un smartphone, au routeur via Wi-Fi ou Ethernet.

- Ethernet

    Reliez votre appareil au port LAN du routeur à l’aide d’un câble Ethernet.

- Wi-Fi

    Sur votre appareil, recherchez le nom du réseau Wi-Fi de votre routeur dans la liste des réseaux disponibles, puis saisissez le mot de passe pour vous connecter. Le nom de réseau (SSID) et le mot de passe par défaut sont imprimés sur l’étiquette du routeur.

### 3. Connexion au panneau d’administration Web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur Web, saisissez `192.168.8.1` dans la barre d’adresse et connectez-vous. Définissez votre mot de passe administrateur et les paramètres Wi-Fi, puis cliquez sur **Apply**.

### 4. Configuration d’Internet {#4-internet-setup}

Configurez votre Flint 4 à l’aide de l’une des méthodes de connexion Internet prises en charge : Ethernet (SFP+), Ethernet (RJ45), Repeater, Tethering ou Cellular. Pour utiliser la fonction [Multi-WAN](../../interface_guide/multi-wan.md), configurez plusieurs connexions Internet.

=== "Ethernet (SFP+)"

    ![Ethernet SFP+](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_10g-sfp.png){class="glboxshadow"}

    Flint 4 dispose d’un port WAN/LAN 10G SFP+ conçu pour les liaisons montantes fibre, les liaisons haute vitesse vers un commutateur et l’extension de réseaux hautes performances. Ce port est configuré en WAN par défaut et peut être converti en LAN si nécessaire.

    L’exemple ci-dessous montre comment connecter le port 10G SFP+ de Flint 4 à la liaison montante fibre d’un FAI au moyen d’un émetteur-récepteur optique et d’un câble à fibre pour accéder à Internet. Pour découvrir d’autres solutions, consultez [Connexion du port 10G SFP+ de Flint 4](../../faq/connecting_10g_sfp_plus_port_on_flint4.md).

    1. Insérez un émetteur-récepteur 10G SFP+ compatible dans le port SFP+ de Flint 4, puis connectez-le à la liaison montante fibre de votre FAI.
    2. Flint 4 tente d’obtenir automatiquement les paramètres réseau (adresse IP, passerelle et DNS) via DHCP. Si votre FAI exige une connexion PPPoE ou une adresse IP statique, modifiez les paramètres de connexion WAN correspondants dans le panneau d’administration Web.
    3. Une fois que le Flint 4 est connecté à Internet, la section Ethernet de la page d’accueil de l’écran tactile devient bleue (active). Appuyez sur Ethernet sur l’écran tactile ou connectez-vous au panneau d’administration Web pour consulter les informations de connexion.

=== "Ethernet (RJ45)"

    ![Ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_ethernet.png){class="glboxshadow"}

    1. Reliez le port WAN de Flint 4 à un appareil en amont, par exemple le modem du FAI, un commutateur réseau ou une prise Ethernet murale, à l’aide d’un câble Ethernet.
    2. Flint 4 tente d’obtenir automatiquement les paramètres réseau (adresse IP, passerelle et DNS) via DHCP. Si votre FAI exige une connexion PPPoE ou une adresse IP statique, modifiez les paramètres de connexion WAN correspondants dans le panneau d’administration Web.
    3. Une fois que le Flint 4 est connecté à Internet, la section Ethernet de la page d’accueil de l’écran tactile devient bleue (active). Appuyez sur Ethernet sur l’écran tactile ou connectez-vous au panneau d’administration Web pour consulter les informations de connexion.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_repeater.png){class="glboxshadow"}

    1. Appuyez sur **Repeater** sur l’écran tactile. Le routeur recherche les réseaux Wi-Fi disponibles.
    2. Sélectionnez le réseau Wi-Fi que Flint 4 doit étendre.
    3. Saisissez le mot de passe, puis appuyez sur **Apply**.
    4. Une fois que le Flint 4 est connecté à Internet, la section Repeater de la page d’accueil de l’écran tactile devient bleue (active). Appuyez sur Repeater sur l’écran tactile ou connectez-vous au panneau d’administration Web pour consulter les informations de connexion.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_tethering.png){class="glboxshadow"}

    1. Connectez un appareil mobile, par exemple un smartphone, au port USB-A ou USB-C du Flint 4 à l’aide d’un câble de données USB.
    2. Sur votre appareil mobile, accédez aux paramètres et activez **USB Tethering** ou **Personal Hotspot**. Sur un iPhone, appuyez sur **Trust This Device** si vous y êtes invité.
    3. Sur l’écran tactile de Flint 4, sélectionnez **Tethering**, puis appuyez sur **Connect**. Le routeur se connecte alors à votre appareil.
    4. Une fois que le Flint 4 est connecté à Internet, la section Tethering de la page d’accueil de l’écran tactile devient bleue (active). Appuyez sur **Tethering** sur l’écran tactile ou connectez-vous au panneau d’administration Web pour consulter les informations de connexion.

    **Remarque** : si la connexion échoue, assurez-vous d’utiliser un adaptateur secteur 12V/4A, car une alimentation insuffisante peut empêcher le port USB d’alimenter correctement l’appareil connecté. Répétez ensuite les étapes ci-dessus ou connectez-vous au panneau d’administration Web pour vérifier l’état de la connexion Tethering.

=== "Cellular"

    ![cellular connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be14000/internet/be14000_cellular.png){class="glboxshadow"}

    1. Branchez un modem cellulaire ou une clé USB sur le port USB de Flint 4. Cela permet de partager la connexion Internet d’un modem USB avec tous les appareils connectés.
    2. Une fois que le Flint 4 est connecté à Internet, la section Cellular de la page d’accueil de l’écran tactile devient bleue (active). Appuyez sur Cellular sur l’écran tactile ou connectez-vous au panneau d’administration Web pour consulter les informations de connexion.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Flint 4.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## Sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless permet de configurer les différents réseaux Wi-Fi de Flint 4, notamment MLO Wi-Fi, Main Network, Guest Network et IoT Network. Consultez [Sans fil](../../interface_guide/wireless.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche des informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les débits de téléchargement et de téléversement ainsi que le trafic total. Elle permet également de bloquer le client ou d’effectuer d’autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

## Services cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GoodCloud"

    [GoodCloud](https://www.goodcloud.xyz){target="_blank"} de GL.iNet offre un moyen simple d’accéder à distance aux routeurs GL.iNet et de les gérer. Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

=== "AstroWarp"

    AstroWarp est une fonction réseau avancée intégrée aux routeurs GL.iNet. Elle permet d’accéder facilement à distance à votre réseau domestique sans inscription ni connexion. Grâce au protocole AmneziaWG avec obfuscation du trafic intégrée, elle assure une connexion stable et sécurisée, idéale pour un accès à distance fiable où que vous soyez. Vous pouvez configurer un réseau AstroWarp directement depuis le panneau d’administration du routeur GL.iNet. Il suffit d’associer les routeurs au moyen d’un code d’accès pour connecter en quelques secondes et en toute sécurité votre routeur de voyage à votre réseau domestique. Consultez [AstroWarp](../../interface_guide/astrowarp.md) pour plus de détails.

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

    Multi-WAN permet de configurer simultanément plusieurs connexions Internet sur le routeur, par exemple Cellular, Repeater et Ethernet. Si la connexion Internet actuelle échoue, le routeur bascule automatiquement vers une autre connexion afin de garantir un accès Internet fluide et ininterrompu. Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "Subnet"

    Cette page permet de configurer et de gérer de manière centralisée **Main Network**, **Guest Network**, **IoT Network** et les **VLAN Networks** personnalisés. Vous pouvez créer et gérer plusieurs sous-réseaux afin d’isoler différents types d’appareils ou de trafic. Consultez [Subnet](../../interface_guide/subnet.md) pour plus de détails.

=== "Ethernet Port"

    La page Ethernet Port permet de gérer le rôle des ports Ethernet (WAN/LAN) et la segmentation VLAN, et d’afficher des informations telles que l’adresse MAC et le débit négocié. Consultez [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md) pour plus de détails.

<br>

=== "DNS"

    La page DNS vous permet de définir des serveurs DNS personnalisés, d’activer la protection contre les attaques de rebinding DNS, de remplacer les paramètres DNS de tous les clients et d’autoriser les DNS personnalisés à remplacer les DNS VPN. Vous pouvez utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou spécifier manuellement des serveurs DNS personnalisés. Consultez [DNS](../../interface_guide/dns.md) pour plus de détails.

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet, conçue pour remplacer IPv4. Son espace d’adressage beaucoup plus vaste offre un nombre pratiquement illimité d’adresses IP uniques, indispensable face à l’augmentation du nombre d’appareils connectés à Internet. Consultez [IPV6](../../interface_guide/ipv6.md) pour plus de détails.

=== "IGMP Snooping"

    IGMP snooping est une technique d’optimisation réseau utilisée dans les commutateurs Ethernet pour gérer et contrôler le trafic multicast. Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

<br>

=== "Network Mode"

    Le mode réseau désigne les différents rôles et fonctions que le routeur peut adopter pour répondre aux besoins de déploiement. Les modes courants comprennent le mode routeur, le mode répéteur et le mode point d’accès. Consultez [Network Mode](../../interface_guide/network_mode.md) pour plus de détails.

=== "Drop-in Gateway"

    Drop-in Gateway permet d’étendre les fonctions d’un routeur principal existant sans le remplacer ni le reconfigurer. En configurant un routeur GL.iNet comme Drop-in Gateway, vous pouvez ajouter à l’infrastructure réseau existante des fonctions avancées telles qu’AdGuard Home, un VPN ou un DNS chiffré. Consultez [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) pour plus de détails.

=== "Network Acceleration"

    L’accélération réseau réduit la charge du processeur et accélère le transfert des paquets. Consultez [Network Acceleration](../../interface_guide/network_acceleration.md) pour plus de détails.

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

    Parental Control vous permet de gérer les activités en ligne de vos enfants grâce à des horaires flexibles et à des restrictions de contenu. Vous pouvez bloquer les applications et sites web inappropriés en un clic ou saisir manuellement des domaines selon vos besoins. Consultez [Parental Control](../../interface_guide/parental_control_v4.9.md) pour plus de détails.

## Sécurité {#security}

Dans la partie gauche du panneau d’administration web, allez dans **SECURITY**.

=== "Port Forwarding"

    La redirection de ports permet aux serveurs et appareils distants sur Internet d’accéder aux appareils d’un réseau privé. Consultez [Port Forwarding](../../interface_guide/port_forwarding.md) pour plus de détails.

=== "ACL"

    ACL, ou Access Control List, permet de créer des règles de gestion du trafic réseau selon les protocoles de connexion, les adresses des appareils et les ports. Ces règles autorisent ou bloquent l’accès au réseau. Si plusieurs règles ACL sont en conflit, le système applique celle dont la priorité est la plus élevée. Consultez [ACL](../../interface_guide/acl.md) pour plus de détails.

=== "Admin Access"

    Admin Access permet de configurer différents paramètres de sécurité afin de protéger le réseau et le routeur contre les accès non autorisés. Cette page comprend les options suivantes :

    * Local Access Control : gérez et limitez l’accès à l’interface du routeur depuis les appareils connectés au réseau local.
    * Remote Access Control : configurez et limitez l’accès à l’interface du routeur depuis Internet afin de renforcer la protection contre les menaces externes.
    * Open Ports on Router : contrôlez les ports ouverts sur le routeur afin de limiter les vulnérabilités et les accès non autorisés.

    Consultez [Admin Access](../../interface_guide/admin_access.md) pour plus de détails.

=== "NAT Mode"

    La page NAT Mode permet d’activer ou de désactiver les fonctions Full Cone NAT et SIP ALG (Application Layer Gateway). Consultez [NAT Mode](../../interface_guide/nat_settings.md) pour plus de détails.

## Applications {#applications}

Dans la partie gauche du panneau d’administration web, allez dans **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in est un composant logiciel qui ajoute des fonctions spécifiques à un programme existant afin de le personnaliser et d’étendre ses possibilités. Consultez [Plug-ins](../../interface_guide/plugins.md) pour plus de détails.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) détecte et met à jour automatiquement et en temps réel l’adresse IP associée à un domaine. Il associe un nom de domaine à l’adresse IP publique dynamique de votre routeur, ce qui vous permet d’accéder à votre réseau à distance sans adresse IP statique. Consultez [Dynamic DNS](../../interface_guide/ddns.md) pour plus de détails.

=== "Network Storage"

    Le stockage réseau est une solution de stockage centralisée qui permet à plusieurs utilisateurs et appareils d’accéder à des fichiers et de les partager sur un réseau. Consultez [Network Storage](../../interface_guide/network_storage.md) pour plus de détails.

<br>

=== "AdGuard Home"

    AdGuard Home est une solution de blocage des publicités et des traqueurs à l’échelle du réseau. Elle agit comme serveur DNS pour filtrer le contenu indésirable sur tous les appareils connectés au réseau domestique. Consultez [AdGuard Home](../../interface_guide/adguardhome.md) pour plus de détails.

=== "Bark"

    Intégré à Flint 4, le service Bark aide à protéger l’environnement numérique de votre enfant et offre une protection en ligne complète. Il nécessite généralement un abonnement payant. Cependant, dans le cadre de son partenariat avec Bark, GL.iNet offre gratuitement l’offre Bark Home sur certains modèles de routeurs, dont Flint 4, avec une surveillance avancée et des alertes sans frais supplémentaires. Consultez [Bark](../../interface_guide/bark.md) pour plus de détails.

=== "Tailscale"

    Tailscale est un service VPN qui permet d’accéder à vos appareils et applications où que vous soyez. Consultez [Tailscale](../../interface_guide/tailscale.md) pour plus de détails.

=== "ZeroTier"

    ZeroTier est une solution de réseau défini par logiciel qui permet de créer sur Internet des réseaux virtuels sécurisés et de connecter les appareils comme s’ils se trouvaient sur le même réseau local. Consultez [ZeroTier](../../interface_guide/zerotier.md) pour plus de détails.

=== "Tor"

    Tor, abréviation de The Onion Router, est un réseau axé sur la confidentialité qui permet de communiquer anonymement sur Internet. Il achemine le trafic Internet à travers une série de serveurs exploités par des bénévoles, appelés nœuds, afin de masquer la position et l’utilisation de l’utilisateur et de rendre les activités en ligne difficiles à retracer. Consultez [Tor](../../interface_guide/tor.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Overview"

    La page Overview présente un aperçu complet de l’état actuel et des performances du routeur. Elle permet de consulter les informations suivantes :

    * CPU Average Load : surveillez la charge moyenne du processeur du routeur afin d’évaluer les performances et de repérer les éventuels goulets d’étranglement.
    * Memory Usage : vérifiez la quantité de mémoire utilisée par le routeur afin de mieux gérer les ressources.
    * Flash Usage : consultez l’utilisation du stockage flash du routeur et vérifiez que l’espace disponible est suffisant pour le micrologiciel et les données de configuration.
    * Device Info : consultez les informations détaillées du système, notamment la durée de fonctionnement, le nom d’hôte, le modèle, l’architecture, la version d’OpenWrt, la version du noyau, l’identifiant de l’appareil, l’adresse MAC et le numéro de série.
    * External Storage : vérifiez l’état des périphériques de stockage externes connectés au routeur, tels que les clés USB ou les cartes TF.

    Ces fonctions fournissent des informations et des commandes essentielles pour gérer et surveiller efficacement le fonctionnement du routeur. Consultez [Overview](../../interface_guide/system_overview.md) pour plus de détails.

=== "Admin Password"

    La page Admin Password permet de gérer le mot de passe de l’interface d’administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres. Consultez [Admin Password](../../interface_guide/admin_password.md) pour plus de détails.

=== "Upgrade"

    La page Upgrade sert à mettre à jour le micrologiciel du routeur vers la dernière version afin de bénéficier de meilleures performances, d’une sécurité renforcée et de nouvelles fonctions. Elle propose deux méthodes :

    * Firmware Online Upgrade : recherchez automatiquement la dernière version du micrologiciel sur le serveur du fabricant et installez-la si elle est disponible en ligne.
    * Firmware Local Upgrade : téléversez manuellement un fichier de micrologiciel depuis votre ordinateur afin de choisir la version et le moment de la mise à niveau.

    Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

<br>

=== "Scheduled Tasks"

    La page Scheduled Tasks permet d’automatiser différentes fonctions du routeur selon un calendrier prédéfini. Elle comprend notamment les fonctions suivantes :

    * LCD Display Schedule : programmez l’activation ou la désactivation automatique de l’écran LCD du routeur afin de réduire la pollution lumineuse à certaines heures.
    * Schedule Reboot : configurez le redémarrage automatique du routeur à intervalles définis afin de maintenir des performances et une stabilité optimales.
    * Wi-Fi Status Schedule : programmez les bandes Wi-Fi 6 GHz, 5 GHz, 2,4 GHz et MLO afin de gérer la disponibilité du réseau et de réduire la consommation électrique.

    Ces options offrent un meilleur contrôle du fonctionnement du routeur et permettent de l’adapter à vos besoins et préférences. Consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) pour plus de détails.

=== "Display Management"

    La page Display Management propose un ensemble complet de fonctions pour gérer l’écran tactile et ses paramètres.

    ‒ Wallpaper : personnalisez le fond d’écran et le style d’affichage au réveil.
    ‒ Brightness : réglez la luminosité de l’écran tactile à l’aide du curseur ou saisissez un pourcentage adapté à l’éclairage ambiant.
    ‒ Auto Lock : définissez le délai de verrouillage automatique de l’écran en l’absence d’activité, de 1 à 30 minutes.
    ‒ Screen Always On : choisissez si l’écran tactile reste allumé en permanence ou s’éteint après une période d’inactivité.
    ‒ Enable Screen Passcode : définissez un code d’accès pour l’écran tactile afin d’ajouter une protection supplémentaire.

    Consultez [Display Management](../../interface_guide/display_management.md) pour plus de détails.

=== "Time Zone"

    La page Time Zone permet de définir le fuseau horaire correct du routeur afin que les tâches planifiées, les journaux et les événements système soient horodatés selon l’heure locale. Ce paramètre est essentiel à la précision des enregistrements et au bon fonctionnement des configurations temporelles. Consultez [Time Zone](../../interface_guide/time_zone.md) pour plus de détails.

<br>

=== "Reset Firmware"

    La page Reset Firmware permet de rétablir les paramètres par défaut de la version actuelle du micrologiciel et efface toutes les configurations personnalisées. Cette opération peut être utile pour résoudre des problèmes persistants ou repartir de la configuration par défaut du micrologiciel installé. Consultez [Reset Firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Log"

    La page Log donne accès à différents journaux qui enregistrent les activités et événements du routeur pour faciliter le dépannage et le suivi des performances. Elle comprend :

    * System Log : journaux détaillés des activités et événements du système.
    * Kernel Log : journaux relatifs aux opérations et événements du noyau.
    * Crash Log : enregistrements des pannes et erreurs système, utiles pour diagnostiquer les problèmes critiques.
    * Cloud Log : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Nginx Log : journaux du serveur Web Nginx utilisé par le routeur, avec des informations sur le trafic Web et le fonctionnement du serveur.

    La page comprend également un bouton Export Log qui permet d’exporter tous les journaux collectés pour les faire analyser par l’assistance technique. Cette fonction est particulièrement utile pour diagnostiquer les problèmes complexes et obtenir l’aide de professionnels. Consultez [Log](../../interface_guide/log.md) pour plus de détails.

=== "Advanced Settings"

    La page Advanced Settings donne accès aux options de configuration avancées depuis l’interface OpenWrt LuCI. Elle permet aux utilisateurs expérimentés d’affiner les paramètres et les fonctions du routeur au-delà des options de l’interface de base, notamment la configuration détaillée du réseau et du pare-feu ainsi que d’autres personnalisations avancées du système. Consultez [Advanced Settings](../../interface_guide/advanced_settings.md) pour plus de détails.

## Déclaration UE de conformité {#declaration-of-conformity}

Par la présente, GL TECHNOLOGIES (HONG KONG) LIMITED déclare que l'équipement radio de type [BE14000 Wi-Fi 7 Router, GL-BE14000] est conforme aux exigences essentielles et aux autres dispositions pertinentes de la directive 2014/53/UE. Le texte complet de la déclaration UE de conformité est disponible à l'adresse internet suivante: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.

Pour l’UE :<br>
Puissance de sortie maximale :<br>
CE: ≤20dBm EIRP (2.412GHz~2.472GHz); ≤23dBm EIRP (5.15GHz~5.35GHz); ≤30dBm EIRP (5.47GHz~5.725GHz); ≤13.98dBm (5.725GHz~5.85GHz); ≤23dBm EIRP (5.925GHz~6.425 GHz)
