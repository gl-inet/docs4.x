# Guide d'utilisation du Slate 7 Pro (GL-BE10000) {#slate-7-pro-gl-be10000-user-guide}

## Aperçu du produit {#product-overview}

Le Slate 7 Pro (GL-BE10000) est un routeur de voyage portable tri-bande Wi‑Fi 7. Version améliorée du Slate 7 (GL-BE3600), il dispose d’un écran tactile plus grand sur le dessus et embarque 1 Go de RAM DDR4 ainsi que 512 Mo de stockage flash NAND pour des performances stables et une bonne compatibilité avec les plug-ins. Il offre des vitesses VPN élevées allant jusqu’à 1 100 Mbps avec WireGuard® et 1 000 Mbps avec OpenVPN-DCO. Avec 2 ports Ethernet 2,5G (1 WAN + 1 LAN), 1 port USB-C 3.0 et la prise en charge de l’alimentation PD, il garantit une connectivité solide et une utilisation pratique en déplacement.

![gl-be10000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/hardware/be10000_interface.png){class="glboxshadow"}

## Contenu du colis {#package-contents}

Le colis comprend :

- 1 x Slate 7 Pro (GL-BE10000)
- 1 x Manuel d’utilisation
- 1 x Carte de remerciement
- 1 x Câble Ethernet
- 1 x Câble d’alimentation
- 1 x Adaptateur secteur
- 4 x Convertisseurs (prises US, EU, UK et AU)

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/unboxing.png){class="glboxshadow"}

Regardez ci-dessous la vidéo de déballage de Slate 7 Pro.

<iframe width="560" height="315" src="https://www.youtube.com/embed/zNxb5gl2tfg" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Écran tactile {#touchscreen}

| Affichage à l’écran | Description |
| :------------------ | :---------- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/power_on.png){width="500"} | Démarrage |
| ![set admin password](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_admin.png){width="400"} | Définir le mot de passe administrateur |
| ![set Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_wifi.png){width="400"} | Configurer le Wi-Fi |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/home.png){width="400"} | Écran d’accueil<br>**Gauche** : heure système, vitesse du réseau et raccourcis vers Wi-Fi, Clients, VPN et d’autres fonctions.<br>**Droite** : quatre modes de connexion : Ethernet, Repeater, Tethering et Cellular |
| ![internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/internet.png){width="400"} | État du réseau<br>**Bleu** : actif / connecté à Internet<br>**Jaune** : connexion en cours / échec réseau<br>**Blanc** : connexion inactive |

## Comment configurer le Slate 7 Pro {#how-to-set-up-slate-7-pro}

### 1. Mise sous tension {#1-power-on}

Assemblez les deux parties de l’adaptateur secteur. Connectez-le au routeur et branchez-le à une prise. Le routeur démarre automatiquement.

### 2. Connecter un appareil {#2-connect-device}

Connectez un appareil (par exemple un ordinateur, un ordinateur portable ou un smartphone) au routeur via Wi-Fi ou Ethernet.

- Ethernet

    Connectez votre appareil au port LAN du routeur à l’aide d’un câble Ethernet.

- Wi-Fi

    Sur votre appareil, trouvez le nom du réseau Wi-Fi du routeur dans la liste des réseaux disponibles, puis saisissez le mot de passe pour rejoindre le réseau. Le nom de réseau (SSID) et le mot de passe par défaut sont indiqués sur l’étiquette du routeur.

### 3. Se connecter au panneau d’administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web, saisissez `192.168.8.1` dans la barre d’adresse et connectez-vous. Choisissez une langue et définissez votre mot de passe administrateur, puis cliquez sur **Apply**.

### 4. Configuration Internet {#4-internet-setup}

Configurez votre Slate 7 Pro avec l’une des méthodes de connexion Internet prises en charge : Ethernet, Repeater, Tethering et Cellular. Si vous souhaitez utiliser la fonction [Multi-WAN](../../interface_guide/multi-wan.md), configurez plusieurs connexions Internet.
=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_ethernet.jpg){class="glboxshadow"}
    
    1. Connectez le port WAN du Slate 7 Pro à un appareil en amont (par exemple un modem FAI, un commutateur réseau ou une prise Ethernet murale) à l’aide d’un câble Ethernet.
    2. Le Slate 7 Pro tentera automatiquement d’obtenir les paramètres réseau, tels que l’adresse IP, la passerelle et le serveur DNS, afin d’établir une connexion Ethernet.
    3. Une fois la connexion Internet établie, la section Ethernet de la page d’accueil de l’écran tactile devient bleue (active). Vous pouvez toucher Ethernet sur l’écran tactile ou vous connecter au panneau d’administration Web pour consulter les informations de connexion.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_repeater.jpg){class="glboxshadow"}

    1. Touchez **Repeater** sur l’écran tactile. Le routeur commence à rechercher les réseaux Wi‑Fi disponibles.
    2. Sélectionnez le réseau Wi‑Fi que vous souhaitez étendre avec le Slate 7 Pro.
    3. Saisissez le mot de passe, puis touchez **Apply**.
    4. Une fois la connexion Internet établie, la section Repeater de la page d’accueil de l’écran tactile devient bleue (active). Vous pouvez toucher Repeater sur l’écran tactile ou vous connecter au panneau d’administration Web pour consulter les informations de connexion.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_tethering.jpg){class="glboxshadow"}

    1. Connectez votre appareil mobile (par exemple un smartphone ou un dongle USB) au port USB du routeur à l’aide d’un câble USB.
    2. Sur votre appareil mobile, accédez aux réglages et activez **USB Tethering** ou **Personal Hotspot**. Si vous utilisez un iPhone, touchez **Trust This Device** si cela vous est demandé.
    3. Sur l’écran tactile de Slate 7 Pro, sélectionnez **Tethering**, puis touchez **Connect**. Le routeur se connecte alors à votre appareil.
    4. Une fois la connexion Internet établie, la section Tethering de la page d’accueil de l’écran tactile devient bleue (active). Vous pouvez toucher Tethering sur l’écran tactile ou vous connecter au panneau d’administration Web pour consulter les informations de connexion.

    **Remarque** : si la connexion échoue, assurez-vous d’utiliser un adaptateur USB PD prenant en charge 9V/3A ou 12V/2.5A, car une alimentation insuffisante peut empêcher le port USB d’alimenter correctement l’appareil connecté. Répétez ensuite les étapes ci-dessus ou connectez-vous au panneau d’administration Web pour vérifier l’état de la connexion Tethering.

=== "Cellular"

    ![cellular connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_cellular.jpg){class="glboxshadow"}

    1. Branchez un modem USB cellulaire sur le port USB du Slate 7 Pro. Cela permet de partager la connexion Internet du modem USB avec tous les appareils connectés.
    2. Une fois la connexion Internet établie, la section Cellular de la page d’accueil de l’écran tactile devient bleue (active). Vous pouvez toucher Cellular sur l’écran tactile ou vous connecter au panneau d’administration Web pour consulter les informations de connexion.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Slate 7 Pro.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## Réseau sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless permet de configurer les paramètres des réseaux Wi‑Fi 6 GHz, 5 GHz et 2,4 GHz, notamment l’activation du Wi‑Fi, le réglage de la puissance TX, le nom du réseau Wi‑Fi (SSID), l’activation d’un BSSID aléatoire, le choix du mode de sécurité Wi‑Fi et du mot de passe, la visibilité du SSID, ainsi que le mode Wi‑Fi, la bande passante et le canal.

En outre, le Slate 7 Pro prend en charge le Wi‑Fi MLO (Multi-Link Operation), qui combine plusieurs réseaux sans fil simultanément pour offrir une bande passante plus élevée et des connexions plus fiables. Consultez [Wireless](../../interface_guide/wireless.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche les informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et d’envoi, le trafic total, et permet également de bloquer le client ou d’effectuer d’autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

## Services Cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GoodCloud"

    Le service de gestion cloud GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un moyen simple et pratique d’accéder à distance aux routeurs GL.iNet et de les gérer. Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

=== "AstroWarp"

    AstroWarp est une fonctionnalité réseau avancée intégrée aux routeurs GL.iNet. Elle permet un accès à distance fluide à votre réseau domestique sans inscription ni connexion. En utilisant le protocole AmneziaWG avec obfuscation de trafic intégrée, elle maintient une connexion stable et sécurisée, ce qui en fait une solution idéale pour un accès à distance fiable, où que vous soyez. Les utilisateurs peuvent configurer un réseau AstroWarp directement depuis le panneau d’administration du routeur GL.iNet. Il suffit d’appairer vos routeurs à l’aide d’un code d’accès pour connecter en toute sécurité votre routeur de voyage à votre réseau domestique en quelques secondes. Consultez [AstroWarp](../../interface_guide/astrowarp.md) pour plus de détails.

## VPN {#vpn}

Dans la partie gauche du panneau d’administration web, allez dans **VPN**.

Un VPN (réseau privé virtuel) crée un tunnel sécurisé et chiffré entre votre appareil et le serveur VPN. Il ajoute une couche de confidentialité et de sécurité au client VPN et permet d’accéder à un réseau distant du côté du serveur VPN.

OpenVPN est un protocole VPN open source qui utilise les techniques de réseau privé virtuel pour établir des connexions sécurisées de site à site ou point à point.

WireGuard® est un VPN simple, rapide et moderne qui utilise des techniques de chiffrement de pointe. Il vise à être plus rapide, plus simple, plus léger et plus utile qu’IPSec, tout en évitant sa complexité.

Cliquez sur les onglets suivants pour découvrir les fonctionnalités VPN des routeurs GL.iNet.

=== "VPN Dashboard"

    Le VPN Dashboard affiche les détails de la connexion VPN, notamment les règles de routage, le serveur connecté, les statistiques de trafic, l’IP virtuelle du client et le journal de connexion. Il permet aussi de configurer des paramètres avancés tels que le Kill Switch VPN, le masquage IP et le MTU. Consultez [VPN Dashboard](../../interface_guide/vpn_dashboard.md) pour plus de détails.

=== "OpenVPN Client"

    La page OpenVPN Client permet de se connecter au service VPN intégré NordVPN et de télécharger facilement ses profils pour établir une connexion VPN. Vous pouvez également téléverser manuellement vos fichiers de configuration si vous êtes abonné à d’autres services VPN. Consultez [OpenVPN Client](../../interface_guide/openvpn_client.md) pour plus de détails.

=== "OpenVPN Server"

    La page OpenVPN Server permet de configurer le routeur comme serveur OpenVPN. Vous pouvez aussi y modifier directement les paramètres, tels que l’IP du tunnel, le protocole de transmission, le port d’écoute et la méthode d’authentification, avant d’exporter le fichier de configuration permettant au client de se connecter. Consultez [OpenVPN Server](../../interface_guide/openvpn_server.md) pour plus de détails.

=== "WireGuard Client"

    La page WireGuard Client permet de se connecter à certains services VPN intégrés et de télécharger facilement leurs profils pour établir une connexion VPN. Vous pouvez également téléverser manuellement vos fichiers de configuration si vous êtes abonné à d’autres services VPN. Consultez [WireGuard Client](../../interface_guide/wireguard_client.md) pour plus de détails.

=== "WireGuard Server"

    La page WireGuard Server permet de configurer le routeur comme serveur WireGuard. Vous pouvez aussi y modifier directement les paramètres, tels que Tunnel IP, Listen Port et PrivateKey&PublicKey, avant d’exporter le fichier de configuration permettant au client de se connecter. Consultez [WireGuard Server](../../interface_guide/wireguard_server.md) pour plus de détails.

## Réseau {#network}

Dans la partie gauche du panneau d’administration web, allez dans **NETWORK**.

=== "Multi-WAN"

    Multi-WAN est une fonctionnalité réseau qui vous permet de configurer votre routeur avec plusieurs connexions Internet (par exemple cellular, repeater et ethernet) en même temps. Si votre connexion Internet actuelle échoue, le routeur bascule automatiquement vers une autre connexion. Cela garantit un accès Internet fluide et ininterrompu. Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "LAN"

    Un LAN, ou réseau local, est un réseau qui relie des ordinateurs et des appareils dans une zone géographique limitée, telle qu’un domicile ou un bureau. Il permet un transfert de données à grande vitesse et le partage de ressources, afin que les appareils puissent communiquer efficacement entre eux. Consultez [LAN](../../interface_guide/lan.md) pour plus de détails.

=== "Guest Network"

    Cette fonction vous permet de définir un sous-réseau dans les plages d’adresses privées IPv4 192.168.0.0/16, 172.16.0.0/12 ou 10.0.0.0/8, de spécifier les adresses IP de la passerelle et du masque réseau, et de configurer des paramètres de sécurité comme l’isolation AP pour le réseau invité. Consultez [Guest Network](../../interface_guide/guest_network.md) pour plus de détails.

<br>

=== "DNS"

    La page DNS vous permet de définir des serveurs DNS personnalisés, d’activer la protection contre les attaques de rebinding DNS, de remplacer les paramètres DNS de tous les clients et d’autoriser les DNS personnalisés à remplacer les DNS VPN. Vous pouvez utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou spécifier manuellement des serveurs DNS personnalisés. Consultez [DNS](../../interface_guide/dns.md) pour plus de détails.

=== "Port Ethernet"

    La page Ethernet Port permet de gérer le rôle des ports (WAN/LAN), de définir le mode MAC et l’adresse MAC de l’interface WAN et d’afficher le débit négocié du port. Consultez [Port Ethernet](../../interface_guide/ethernet_port.md) pour plus de détails.

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet conçue pour remplacer IPv4. Elle offre un espace d’adressage bien plus vaste, permettant un nombre quasiment illimité d’adresses IP uniques, ce qui est essentiel pour prendre en charge le nombre croissant d’appareils connectés à Internet. Consultez [IPv6](../../interface_guide/ipv6.md) pour plus de détails.

<br>

=== "IGMP Snooping"

    L’IGMP snooping est une technique d’optimisation réseau utilisée sur les commutateurs Ethernet pour gérer et contrôler le trafic multicast. Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

=== "Mode réseau"

    Le mode réseau désigne les différents rôles et fonctions que le routeur peut adopter pour répondre aux besoins de déploiement. Les modes courants comprennent le mode routeur, le mode répéteur et le mode point d’accès. Consultez [Mode réseau](../../interface_guide/network_mode.md) pour plus de détails.

=== "Passerelle Drop-in"

    Drop-in Gateway permet d’étendre les fonctions d’un routeur principal existant sans le remplacer ni le reconfigurer. En configurant un routeur GL.iNet comme Drop-in Gateway, vous pouvez ajouter à l’infrastructure réseau existante des fonctions avancées telles qu’AdGuard Home, un VPN ou un DNS chiffré. Consultez [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) pour plus de détails.

=== "Accélération réseau"

    L’accélération réseau peut réduire la charge du CPU et accélérer le transfert des paquets réseau. Consultez [Accélération réseau](../../interface_guide/network_acceleration.md) pour plus de détails.

## Contrôle du flux {#flow-control}

Dans la partie gauche du panneau d’administration web, allez dans **FLOW CONTROL**.

=== "DPI Engine"

    Le DPI (Deep Packet Inspection) est une capacité essentielle de la gestion réseau intelligente. Il permet de dépasser les limites des routeurs traditionnels (qui n’identifient que les adresses source ou de destination), d’analyser en profondeur le contenu des paquets de données et d’identifier avec précision les applications et sites web consultés par l’utilisateur grâce à la comparaison avec une base de signatures, ce qui permet une classification et un contrôle affinés du trafic.
    
    Intégrée à [Netify](https://www.netify.ai/){target="_blank"}, la fonction DPI de GL.iNet utilise un plug-in embarqué léger pour un déploiement efficace. Grâce à la base de signatures Netify mise à jour en ligne, elle permet une gestion fiable et rend le contrôle du réseau plus précis et plus efficace. Consultez [DPI Engine](../../interface_guide/dpi_engine.md) pour plus de détails.

=== "Statistiques des données"

    Statistiques des données offre un tableau de bord intelligent de visibilité du trafic qui catégorise et visualise l’utilisation du réseau par application, afin de vous aider à suivre le trafic en temps réel et historique pour une meilleure visibilité et un meilleur contrôle du réseau. Consultez [Statistiques des données](../../interface_guide/data_statistics.md) pour plus de détails.

=== "Filtrage du contenu"

    Filtrage du contenu offre une protection intelligente en ligne basée sur la classification DPI, en bloquant automatiquement les sites nuisibles ou malveillants afin de garder votre réseau propre et sécurisé. Consultez [Filtrage du contenu](../../interface_guide/content_filter.md) pour plus de détails.

<br>

=== "Contrôle parental"

    Parental Control est conçu pour vous aider à gérer et contrôler les appareils de vos enfants. Il permet notamment de limiter leur temps d’écran et de restreindre l’accès à certains contenus. Consultez [Contrôle parental](../../interface_guide/parental_control.md) pour plus de détails.

=== "QoS"

    La QoS (Quality of Service) optimise l’allocation de bande passante en priorisant les activités critiques (par exemple les appels vidéo et les jeux) lors de la congestion du réseau, réduisant ainsi la latence et améliorant les performances globales du réseau. Notez que cela s’applique au trafic des clients locaux et au trafic du tunnel client VPN, mais pas au trafic reçu lorsque le routeur fonctionne comme serveur VPN. Consultez [QoS](../../interface_guide/qos.md) pour plus de détails.

=== "SQM"

    Le SQM (Smart Queue Management) gère intelligemment le trafic réseau de votre routeur afin de minimiser la latence et le « bufferbloat », pour des jeux en ligne et des appels vocaux plus fluides. Consultez [SQM](../../interface_guide/sqm.md) pour plus de détails.

## Sécurité {#security}

Dans la partie gauche du panneau d’administration web, allez dans **SECURITY**.

=== "Redirection de port"

    La redirection de port permet aux serveurs distants et aux appareils sur Internet d’accéder aux appareils d’un réseau privé. Consultez [Port Forwarding](../../interface_guide/port_forwarding.md) pour plus de détails.

=== "Admin Access"

    Admin Access permet de configurer différents paramètres de sécurité afin de protéger le réseau et le routeur contre les accès non autorisés. Cette page comprend les options suivantes :

    * Contrôle d’accès local : gérez et limitez l’accès à l’interface du routeur depuis les appareils connectés à votre réseau local.
    * Contrôle d’accès à distance : configurez et limitez l’accès à l’interface du routeur depuis des emplacements distants sur Internet, afin de renforcer la sécurité contre les menaces externes.
    * Open Ports on Router : contrôlez quels ports sont ouverts sur le routeur afin de limiter les vulnérabilités potentielles et les accès non autorisés.

    Consultez [Admin Access](../../interface_guide/admin_access.md) pour plus de détails.

=== "Mode NAT"

    La page NAT Mode vous permet d’activer ou de désactiver Full Cone NAT et la fonctionnalité SIP ALG (Application Layer Gateway). Consultez [NAT Mode](../../interface_guide/nat_settings.md) pour plus de détails.

## Applications {#applications}

Dans la partie gauche du panneau d’administration web, allez dans **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in est un composant logiciel qui ajoute des fonctions spécifiques à un programme existant, ce qui permet d’en personnaliser et d’en enrichir les capacités. Consultez [Plug-ins](../../interface_guide/plugins.md) pour plus de détails.

=== "DNS dynamique"

    Le DNS dynamique (DDNS) détecte automatiquement et met à jour en temps réel l’adresse IP associée à un domaine. Il associe un nom de domaine à l’adresse IP publique dynamique de votre routeur, ce qui vous permet d’accéder à votre réseau à distance sans adresse IP statique. Consultez [DNS dynamique](../../interface_guide/ddns.md) pour plus de détails.

=== "Stockage réseau"

    Le stockage réseau désigne une solution de stockage centralisée qui permet à plusieurs utilisateurs et appareils d’accéder à des fichiers et de les partager via un réseau. Consultez [Stockage réseau](../../interface_guide/network_storage.md) pour plus de détails.

<br>

=== "AdGuard Home"

    AdGuard Home est une solution de blocage des publicités et des traqueurs à l’échelle du réseau. Elle agit comme un serveur DNS pour filtrer les contenus indésirables sur tous les appareils connectés à un réseau domestique. Consultez [AdGuard Home](../../interface_guide/adguardhome.md) pour plus de détails.

=== "Tailscale"

    Tailscale est un service VPN qui vous permet d’accéder à vos appareils et à vos applications où que vous soyez. Consultez [Tailscale](../../interface_guide/tailscale.md) pour plus de détails.

=== "ZeroTier"

    ZeroTier est une solution de réseau défini par logiciel qui permet de créer des réseaux virtuels sécurisés sur Internet, en connectant les appareils comme s’ils se trouvaient sur le même réseau local. Consultez [ZeroTier](../../interface_guide/zerotier.md) pour plus de détails.

=== "Tor"

    Tor, abréviation de The Onion Router, est un réseau axé sur la confidentialité qui permet une communication anonyme sur Internet. Il achemine le trafic Internet à travers une série de serveurs bénévoles (nœuds) afin de masquer la localisation et l’utilisation de l’utilisateur, ce qui rend les activités en ligne difficiles à retracer. Consultez [Tor](../../interface_guide/tor.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Vue d’ensemble"

    La page Overview fournit un aperçu complet de l’état actuel et des performances de votre routeur. Sur cette page, vous pouvez consulter :

    * Charge moyenne du CPU : surveillez la charge moyenne du processeur de votre routeur pour évaluer les performances et identifier d’éventuels goulots d’étranglement.
    * Utilisation de la mémoire : vérifiez la quantité de mémoire utilisée afin de mieux gérer les ressources.
    * Utilisation de la mémoire flash : affichez l’occupation du stockage flash du routeur afin de vérifier qu’il reste suffisamment d’espace pour le firmware et les données de configuration.
    * Informations sur l’appareil : accédez aux informations détaillées du système, notamment la durée de fonctionnement, le nom d’hôte, le modèle, l’architecture, la version d’OpenWrt, la version du noyau, l’ID de l’appareil, la MAC de l’appareil et le S/N de l’appareil.
    * Stockage externe : vérifiez l’état des périphériques de stockage externes connectés au routeur, comme les clés USB ou les cartes TF.
    
    Ces fonctions fournissent des informations et des contrôles essentiels pour vous aider à gérer et surveiller efficacement le fonctionnement de votre routeur. Consultez [Vue d’ensemble](../../interface_guide/system_overview.md) pour plus de détails.

=== "Mot de passe administrateur"

    La page Admin Password permet de gérer le mot de passe de l’interface d’administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres. Consultez [Admin Password](../../interface_guide/admin_password.md) pour plus de détails.

=== "Mise à niveau"

    La page Upgrade permet de mettre à jour le firmware de votre routeur vers la dernière version afin d’améliorer les performances, la sécurité et les fonctionnalités. Cette page propose deux options de mise à niveau :

    * Firmware Online Upgrade : recherche automatiquement la dernière version du micrologiciel sur le serveur du fabricant. Vous pouvez l’installer si elle est disponible en ligne.
    * Firmware Local Upgrade : permet de téléverser manuellement un fichier firmware depuis votre ordinateur pour mettre à jour le routeur, ce qui vous donne plus de contrôle sur la version et le moment de la mise à niveau.

    Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

<br>

=== "Tâches planifiées"

    La page Scheduled Tasks vous permet d’automatiser diverses fonctions du routeur selon une planification prédéfinie, afin d’améliorer la commodité et l’efficacité. Les principales fonctions de cette page sont les suivantes :

    * Planification de l’écran LCD : définissez une plage horaire pour allumer ou éteindre automatiquement l’écran LCD du routeur, afin de réduire la pollution lumineuse à certains moments.
    * Redémarrage planifié : configurez le routeur pour qu’il redémarre automatiquement à des intervalles définis, afin de maintenir des performances et une stabilité optimales.
    * Planification de l’état du Wi‑Fi : définissez une plage horaire pour contrôler les bandes Wi‑Fi 6 GHz / 5 GHz / 2,4 GHz / MLO, afin de gérer la disponibilité du réseau et de réduire la consommation d’énergie.
    
    Ces options de planification vous offrent un contrôle accru sur le fonctionnement de votre routeur afin qu’il réponde mieux à vos besoins et à vos préférences. Consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) pour plus de détails.
    
=== "Gestion de l’affichage"

    La page Display Management vous offre un ensemble complet de fonctions pour gérer l’écran tactile et les paramètres associés.

    ‒ Fond d’écran : personnalisez le fond d’écran et le style de réveil de l’écran.
    ‒ Luminosité : ajustez la luminosité de l’écran tactile. Utilisez le curseur ou saisissez un pourcentage précis pour l’adapter à différentes conditions d’éclairage.
    ‒ Verrouillage automatique : définissez le délai avant le verrouillage automatique de l’écran en cas d’inactivité. La plage va de 1 minute à 30 minutes.
    ‒ Écran toujours activé : activez ou désactivez cette option pour décider si l’écran tactile reste allumé en continu ou s’éteint après une période d’inactivité.
    ‒ Activer le code d’accès de l’écran : définissez un code pour l’écran tactile afin d’ajouter une couche de sécurité supplémentaire.

    Consultez [Gestion de l’affichage](../../interface_guide/display_management.md) pour plus de détails.

=== "Fuseau horaire"

    La page Time Zone vous permet de définir le fuseau horaire correct pour votre routeur, afin que toutes les tâches planifiées, les journaux et les événements système soient horodatés avec précision selon votre heure locale. Ce paramètre est essentiel pour conserver des enregistrements exacts et pour le bon fonctionnement des configurations basées sur le temps. Consultez [Fuseau horaire](../../interface_guide/time_zone.md) pour plus de détails.

<br>

=== "Paramètres du bouton à bascule"

    La page Toggle Button Settings vous permet de configurer le bouton à bascule physique du routeur, afin de lui attribuer des fonctions spécifiques pour un accès et un contrôle rapides. Cette fonction offre des raccourcis pratiques vers des tâches et des paramètres fréquents, ce qui améliore l’expérience utilisateur et simplifie la gestion du routeur. Consultez [Paramètres du bouton à bascule](../../interface_guide/toggle_button_settings.md) pour plus de détails.

=== "Réinitialisation du firmware"

    La page Reset Firmware vous permet de réinitialiser la version actuelle du firmware de votre routeur à ses paramètres par défaut, en supprimant toutes les configurations personnalisées. Ce processus rétablit les paramètres par défaut de la version actuellement installée du firmware. Cela peut être utile pour résoudre des problèmes persistants ou repartir sur une base propre avec la configuration par défaut du firmware actuel. Consultez [Réinitialisation du firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Journal"

    La page Log donne accès à différents journaux qui enregistrent les activités et événements du routeur, ce qui facilite le dépannage et la surveillance des performances. Cette page comprend :

    * Journal système : journaux détaillés des événements et activités au niveau système.
    * Journal du noyau : journaux liés au fonctionnement et aux événements du noyau.
    * Journal des plantages : enregistrements des plantages système et des erreurs, utiles pour diagnostiquer les problèmes critiques.
    * Journal cloud : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Journal Nginx : journaux du serveur web Nginx, s’il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.
    
    En outre, la page propose un bouton Export Log qui vous permet d’exporter tous les journaux collectés pour une analyse par le support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle. Consultez [Journal](../../interface_guide/log.md) pour plus de détails.

=== "Paramètres avancés"

    La page Advanced Settings donne accès aux options de configuration avancées via l’interface OpenWrt LuCI, ce qui permet aux utilisateurs expérimentés d’ajuster finement les paramètres et les fonctionnalités de leur routeur au-delà des options de l’interface de base. Cela inclut des configurations réseau détaillées, des paramètres de pare-feu et d’autres personnalisations avancées du système. Consultez [Paramètres avancés](../../interface_guide/advanced_settings.md) pour plus de détails.

## Déclaration UE de conformité {#declaration-of-conformity}

Par la présente, GL TECHNOLOGIES (HONG KONG) LIMITED déclare que l'équipement radio de type [BE10000 Wi-Fi 7 Router, GL-BE10000] est conforme aux exigences essentielles et aux autres dispositions pertinentes de la directive 2014/53/UE. Le texte complet de la déclaration UE de conformité est disponible à l'adresse internet suivante: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
