# Guide d'utilisation de Spitz AX (GL-X3000) {#spitz-ax-gl-x3000-user-guide}

## Aperçu du produit {#product-overview}

Spitz AX (GL-X3000) est une passerelle cellulaire Wi‑Fi 6 double SIM conçue pour fournir des connexions rapides et fiables, en particulier dans les zones éloignées et lors des déplacements sur la route. Elle propose quatre méthodes d'accès à Internet : Cellular (cartes SIM), Ethernet, Repeater et Tethering. Elle prend en charge le Multi-WAN (conmutation par erreur et équilibrage de charge), les VPN (OpenVPN et WireGuard), le contrôle parental, AdGuard Home, la redirection de ports, Tailscale et bien plus encore.

![x3000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/hardware_info/gl-x3000_interface.jpg){class="glboxshadow"}

## Contenu du colis {#package-contents}

- 1 x Spitz AX (GL-X3000)
- 1 x Manuel d'utilisation
- 1 x Carte de remerciement
- 1 x Câble Ethernet
- 1 x Kit de fixation murale
- 1 x Adaptateur secteur
- 4 x Convertisseurs

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/first_time_setup/x3000_unboxing.jpg){class="glboxshadow"}

## Indicateurs LED {#led-indicators}

Les états des LED lors de différents événements sont décrits ci-dessous. Pour consulter tous les états de chaque LED, reportez-vous à [État des indicateurs LED du GL-X3000](../../faq/led.md#gl-x3000){target="_blank"}.

| Device Status                          | Power                  | Internet               | 2.4GHz                 | 5GHz                   | Cellular               | 
| -------------------------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- | ---------------------- |
| Internet connecté (Cellular actif)   | Vert allumé            | Vert allumé            | Vert allumé            | Vert allumé            | Vert allumé            |
| Internet connecté (Cellular inactif) | Vert allumé            | Vert allumé            | Vert allumé            | Vert allumé            | Éteint                 |
| Pas de connexion Internet            | Vert allumé            | Éteint                 | Vert allumé            | Vert allumé            | Éteint                 |
| Mise à jour du firmware              | Vert allumé            | Clignote toutes les 0,5 s | Clignote toutes les 0,5 s | Clignote toutes les 0,5 s | Vert allumé         | 
| Réinitialisation réseau (maintenez reset enfoncé pendant 5 s) | Clignote toutes les 1 s | Vert allumé | Vert allumé | Vert allumé | Vert allumé |
| Réinitialisation d'usine (appuyez sur reset pendant 10 s) | Clignote toutes les 0,25 s | Vert allumé | Vert allumé | Vert allumé | Vert allumé | 

**Conseil :** lorsqu'il est connecté à Internet, un voyant LED 2,4 GHz ou 5 GHz clignotant signifie que des appareils Wi‑Fi sont connectés et transmettent activement des données.

## Comment configurer Spitz AX {#how-to-set-up-spitz-ax}

Regardez cette vidéo de configuration ou suivez les étapes ci-dessous. 

<iframe width="560" height="315" src="https://www.youtube.com/embed/64C7dqHG2EI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

!!! note "Avant de commencer, suivez ces étapes (si vous utilisez la connexion cellulaire)"

    Au moins une carte nano SIM est nécessaire pour vous connecter à Internet via la méthode cellulaire. Une fois votre ou vos cartes nano SIM prêtes, suivez les étapes ci-dessous :
    
    1. Activez votre ou vos cartes SIM si votre opérateur l'exige.
    2. Éteignez votre routeur.
    3. Orientez chaque carte SIM avec les contacts métalliques vers le haut du routeur et le coin biseauté en haut à droite. Maintenez la carte à plat et faites-la glisser doucement dans l’emplacement jusqu’à ce qu’elle s’enclenche. (**Remarque :** une seule carte SIM peut être active à la fois. L’autre sert de secours.)

        Pour retirer la carte SIM, enfoncez-la à nouveau, puis relâchez-la. Elle ressort légèrement pour que vous puissiez la saisir et la retirer.

### 1. Mise sous tension {#1-power-on}

Assemblez les deux parties de l'adaptateur secteur. Branchez-le à votre routeur puis sur une prise électrique. Il démarre automatiquement.

### 2. Connecter un appareil {#2-connect-device}

Connectez un appareil (par exemple un ordinateur, un ordinateur portable ou un smartphone) au routeur via Wi‑Fi ou Ethernet.

- Ethernet

    Connectez votre appareil au port LAN du routeur à l'aide d'un câble Ethernet.

- Wi‑Fi

    Sur votre appareil, accédez à Paramètres -> WLAN, repérez le nom du réseau Wi‑Fi de votre routeur dans la liste des réseaux disponibles et saisissez le mot de passe. Le nom du réseau et le mot de passe par défaut sont imprimés sur l'étiquette du routeur.

### 3. Se connecter au panneau d'administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web, saisissez `192.168.8.1` dans la barre d'adresse et connectez-vous. Choisissez votre langue et définissez votre mot de passe administrateur, puis cliquez sur **Apply**. 

Lors de la confirmation des paramètres Wi‑Fi, veuillez noter que si vous modifiez les informations Wi‑Fi, vous devrez reconnecter votre appareil au Wi‑Fi du routeur avec les nouveaux identifiants.

### 4. Configuration de la connexion Internet {#4-internet-setup}

**Remarque :** les instructions suivantes s'appliquent aux utilisateurs qui configurent le routeur via le panneau d'administration web GL.iNet. Si vous préférez utiliser l'application GL.iNet, [téléchargez l'application](https://www.gl-inet.com/app/){target="_blank"} et suivez les instructions à l'écran.

Configurez votre Spitz AX en utilisant l'une des méthodes de connexion Internet prises en charge : Cellular, Ethernet, Repeater et Tethering. Si vous souhaitez utiliser la fonction [Multi-WAN](../../interface_guide/multi-wan.md), veuillez configurer plus d'une connexion Internet.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_cellular.jpg){class="glboxshadow"}

    Si vous avez déjà inséré la carte SIM dans votre routeur, la connexion Internet devrait s'établir automatiquement. (Vous devriez voir le nom de votre opérateur SIM et un point vert apparaître dans la section Cellular.)
    
    Sinon, cliquez sur l'option **Auto Setup** si elle apparaît. Consultez [Connexion à Internet via un réseau cellulaire](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models) pour plus de détails.

    Découvrez [ici](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md) comment utiliser la carte physique eSIM sur un routeur GL.iNet.

    Si vous rencontrez des problèmes, consultez le [guide de dépannage du réseau cellulaire](../../faq/cellular_network_troubleshooting_guide.md).

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_ethernet.jpg){class="glboxshadow"}
    
    Branchez un câble Ethernet entre le port WAN de votre routeur et un équipement amont tel qu'un modem.
    
    Une fois la connexion Internet établie, un point vert apparaît dans la section Ethernet de la page INTERNET. Consultez [Connexion à Internet via un câble Ethernet](../../interface_guide/internet_ethernet.md) pour plus de détails.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_repeater.jpg){class="glboxshadow"}

    1. Sur la page INTERNET du panneau d'administration web, repérez la section Repeater et cliquez sur **Connect**.
    2. Sélectionnez un réseau Wi‑Fi dans la liste des réseaux disponibles.
    3. Saisissez le mot de passe, puis cliquez sur **Apply**.
    
    Une fois la connexion Internet établie, un point vert apparaît dans la section Repeater de la page INTERNET. Consultez [Connexion à Internet via un réseau Wi‑Fi existant](../../interface_guide/internet_repeater.md) pour plus de détails.

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-x3000/internet/x3000_tethering.jpg){class="glboxshadow"}

    1. Connectez votre appareil mobile (par exemple un smartphone ou une clé USB) au port USB du routeur à l'aide d'un câble USB.
    2. Sur votre appareil mobile, accédez à Paramètres et activez le partage de connexion USB.
    3. Sur la page INTERNET du panneau d'administration web, cliquez sur **Connect** dans la section Tethering.
    
    Une fois la connexion Internet établie, un point vert apparaît dans la section Tethering de la page INTERNET. Consultez [Connexion à Internet via le partage de connexion USB](../../interface_guide/internet_tethering.md) pour plus de détails.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Spitz AX.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## Sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless vous permet de configurer les paramètres des réseaux Wi‑Fi 5GHz et 2.4GHz, notamment l'activation du Wi‑Fi, le réglage de la puissance TX, la définition du nom du réseau Wi‑Fi (SSID), l'activation d'un BSSID aléatoire, le choix du mode de sécurité Wi‑Fi et du mot de passe, la configuration de la visibilité du SSID, ainsi que le mode Wi‑Fi, la bande passante et le canal. Consultez [Wireless](../../interface_guide/wireless_v4.8.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche des informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et d'envoi, le trafic total, et permet de bloquer le client ou d'effectuer d'autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

## Services cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GoodCloud"

    Le service GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un moyen simple et pratique d'accéder à distance aux routeurs GL.iNet et de les gérer. Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

=== "AstroWarp"

    AstroWarp est une plateforme réseau avancée conçue pour offrir une mise en réseau à distance fluide et une gestion à distance des appareils. Conçue spécifiquement pour l'intégration avec les routeurs GL.iNet, AstroWarp prend en charge la gestion complète des appareils sur l'ensemble du réseau, avec un contrôle des équipements en amont comme en aval. Axée sur l'administration à l'échelle du réseau et avec une future prise en charge du contrôle au niveau matériel, AstroWarp constitue une solution plus robuste et plus fiable pour gérer les appareils et maintenir des réseaux sûrs et stables. Consultez [AstroWarp](../../interface_guide/astrowarp.md) pour plus de détails.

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

=== "Tor"

    Tor, abréviation de The Onion Router, est un réseau axé sur la confidentialité qui permet une communication anonyme sur Internet. Il achemine le trafic Internet via une série de serveurs exploités par des bénévoles (nœuds) afin de masquer la localisation et l’utilisation de l’utilisateur, ce qui rend les activités en ligne plus difficiles à tracer. Consultez [Comment configurer Tor](../../interface_guide/tor.md) pour plus de détails.

## Applications {#applications}

Dans la partie gauche du panneau d’administration web, allez dans **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in est un composant logiciel qui ajoute des fonctionnalités spécifiques à un programme existant, permettant de le personnaliser et d'en étendre les capacités. Consultez [Plug-ins](../../interface_guide/plugins.md) pour plus de détails.

=== "DNS dynamique"

    Le DNS dynamique (DDNS) détecte et met à jour automatiquement en temps réel l'adresse IP associée à un domaine. Il associe un nom de domaine à l'adresse IP publique dynamique de votre routeur, ce qui vous permet d'accéder à votre réseau à distance sans adresse IP statique. Consultez [DNS dynamique](../../interface_guide/ddns.md) pour plus de détails.

=== "Stockage réseau"

    Le stockage réseau désigne une solution centralisée de stockage des données qui permet à plusieurs utilisateurs et appareils d'accéder aux fichiers et de les partager sur un réseau. Consultez [Stockage réseau](../../interface_guide/network_storage.md) pour plus de détails.

=== "AdGuard Home"

    AdGuard Home est une solution de blocage des publicités et des traceurs à l'échelle du réseau qui agit comme un serveur DNS pour filtrer les contenus indésirables sur tous les appareils connectés au réseau domestique. Consultez [AdGuard Home](../../interface_guide/adguardhome.md) pour plus de détails.

<br>

=== "Contrôle parental"

    Le contrôle parental est un ensemble de paramètres conçu pour vous aider à gérer et à contrôler les appareils de vos enfants. Il permet notamment de limiter leur temps d'écran et de restreindre l'accès à certains contenus. Consultez [contrôle parental](../../interface_guide/parental_control.md) pour plus de détails.

=== "ZeroTier"

    ZeroTier est une solution de réseau défini par logiciel qui permet de créer des réseaux virtuels sécurisés sur Internet, reliant les appareils comme s'ils se trouvaient sur le même réseau local. Consultez [ZeroTier](../../interface_guide/zerotier.md) pour plus de détails.

=== "Tailscale"

    Tailscale est un service VPN qui vous permet d'accéder à vos appareils et à vos applications depuis n'importe où. Consultez [Tailscale](../../interface_guide/tailscale.md) pour plus de détails.

=== "eSIM Management"

    eSIM Management permet de vérifier l’état de la carte eSIM physique et de gérer les profils eSIM. Cette fonction comprend deux parties : Current eSIM Status et eSIM Profile List. Consultez [eSIM Management](../../interface_guide/esim_management.md) pour plus de détails.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Paramètres réseau {#network-settings}

Dans la partie gauche du panneau d’administration web, allez dans **NETWORK SETTINGS**.

=== "Redirection de ports"

    La redirection de ports permet à des serveurs et appareils distants sur Internet d'accéder aux appareils d'un réseau privé. Pour configurer la redirection de ports, consultez [Redirection de ports](../../interface_guide/port_forwarding.md).

=== "Multi-WAN"

    Multi-WAN est une fonctionnalité réseau qui vous permet de configurer simultanément plusieurs connexions Internet sur votre routeur (par exemple Cellular, Repeater et Ethernet). Si votre connexion Internet actuelle échoue, le routeur bascule automatiquement vers une autre connexion. Cela garantit un accès Internet fluide et ininterrompu. Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "LAN"

    Le LAN, ou réseau local, est un réseau qui relie des ordinateurs et des appareils dans une zone géographique limitée, comme une maison ou un bureau. Il permet des transferts de données à grande vitesse et le partage de ressources, afin que les appareils puissent communiquer efficacement entre eux. Consultez [Tutoriel LAN](../../interface_guide/lan.md) pour plus de détails.

=== "Réseau invité"

    Cette fonction vous permet de définir un sous-réseau dans les plages d'adresses privées IPv4 192.168.0.0/16, 172.16.0.0/12 ou 10.0.0.0/8, de spécifier les adresses IP de passerelle et de masque de sous-réseau, et de configurer des paramètres de sécurité comme l'isolation AP pour le réseau invité. Consultez [Réseau invité](../../interface_guide/guest_network.md) pour plus de détails.

<br>

=== "DNS"

    La page DNS vous permet de définir des serveurs DNS personnalisés, d’activer la protection contre les attaques de rebinding DNS, de remplacer les paramètres DNS de tous les clients et d’autoriser les DNS personnalisés à remplacer les DNS VPN. Vous pouvez utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou spécifier manuellement des serveurs DNS personnalisés. Consultez [DNS](../../interface_guide/dns.md) pour plus de détails.

=== "Port Ethernet"

    La page Port Ethernet vous permet de configurer les ports WAN et LAN, de définir l'interface WAN/LAN sur Ethernet, de spécifier le mode MAC et l'adresse MAC de l'interface WAN, et d'afficher le débit négocié du port réseau. Consultez [Port Ethernet](../../interface_guide/ethernet_port.md) pour plus de détails.

=== "Mode réseau"

    Le mode réseau désigne les paramètres de configuration qui déterminent comment un appareil se connecte à un réseau et communique avec les autres appareils. Consultez [Mode réseau](../../interface_guide/network_mode.md) pour plus de détails.

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet, conçue pour remplacer IPv4. Elle offre un espace d'adressage bien plus vaste, permettant un nombre quasiment illimité d'adresses IP uniques, indispensable pour répondre au nombre croissant d'appareils connectés à Internet. Consultez [IPv6](../../interface_guide/ipv6.md) pour plus de détails.

<br>

=== "Drop-in Gateway"

    Drop-in Gateway étend les fonctionnalités de votre routeur principal avec des fonctions qu'il peut ne pas posséder, notamment AdGuard Home, le DNS chiffré et le VPN. Consultez [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) pour plus de détails.

=== "IGMP Snooping"

    L'IGMP Snooping est une technique d'optimisation réseau utilisée dans les commutateurs Ethernet pour gérer et contrôler le trafic multicast. Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

=== "Accélération réseau"

    L'accélération matérielle désigne l'utilisation de composants matériels spécialisés pour exécuter certaines tâches plus efficacement que des processeurs généralistes. Consultez [Accélération réseau](../../interface_guide/network_acceleration.md) pour plus de détails.

=== "Paramètres NAT"

    La page Paramètres NAT vous permet d'activer ou de désactiver les fonctions Full Cone NAT et SIP ALG (Application Layer Gateway). Consultez [Paramètres NAT](../../interface_guide/nat_settings.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Aperçu"

    La page Aperçu fournit un instantané complet de l'état actuel de votre routeur et de ses indicateurs de performance. Sur cette page, vous pouvez consulter :

    * Charge CPU moyenne : surveillez la charge moyenne du processeur de votre routeur afin d'évaluer les performances et d'identifier d'éventuels goulets d'étranglement.
    * Utilisation de la mémoire : vérifiez quelle part de la mémoire du routeur est utilisée afin de mieux gérer les ressources.
    * Contrôle des LED : activez ou désactivez les voyants LED du routeur afin de personnaliser les indicateurs visuels de l'appareil.
    * Utilisation du stockage flash : visualisez l'occupation du stockage flash du routeur afin de vérifier qu'il reste suffisamment d'espace pour le firmware et les données de configuration.
    * Informations sur l'appareil : accédez aux informations détaillées du système du routeur, notamment la durée de fonctionnement, le nom d'hôte, le modèle, l'architecture, la version d'OpenWrt, la version du noyau, l'ID de l'appareil, l'adresse MAC de l'appareil et son numéro de série.
    * Stockage externe : vérifiez l'état des périphériques de stockage externes connectés au routeur, tels que des clés USB ou des cartes TF.
    
    Ces fonctionnalités fournissent des informations et des commandes essentielles pour vous aider à gérer et surveiller efficacement le fonctionnement de votre routeur. Consultez [Aperçu](../../interface_guide/system_overview.md) pour plus de détails.

=== "Mise à niveau"

    La page Mise à niveau permet de mettre à jour le firmware du routeur vers la version la plus récente, afin d'améliorer les performances, la sécurité et d'ajouter de nouvelles fonctionnalités. Cette page propose quatre options de mise à niveau :

    * Mise à niveau du firmware en ligne : recherche automatiquement la dernière version du firmware sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Mise à niveau locale du firmware : téléversez manuellement un fichier firmware depuis votre ordinateur pour mettre à jour le routeur, avec un contrôle total sur la version et le moment de la mise à jour.
    * Mise à niveau en ligne du module : recherche automatiquement la dernière version du module 4G/5G sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Mise à niveau locale du module : téléversez manuellement un fichier de module depuis votre ordinateur pour mettre à jour le module 4G/5G.

    Ces options vous permettent de maintenir votre routeur à jour avec les dernières améliorations et corrections. Consultez [Mise à niveau](../../interface_guide/upgrade.md) pour plus de détails.

=== "Tâches planifiées"

    La page Tâches planifiées vous permet d'automatiser différentes fonctions du routeur selon un planning prédéfini, pour plus de confort et d'efficacité. Les principales fonctions de cette page sont :

    * Planification de l'affichage des LED : définissez un planning pour allumer ou éteindre automatiquement les voyants LED du routeur afin de réduire la pollution lumineuse à certaines heures.
    * Redémarrage planifié : configurez le routeur pour redémarrer automatiquement à des intervalles définis afin de maintenir des performances et une stabilité optimales.
    * Planification de l'état du Wi‑Fi 5 GHz : définissez un planning pour contrôler la bande Wi‑Fi 5 GHz, afin de mieux gérer la disponibilité du réseau et la consommation d'énergie.
    * Planification de l'état du Wi‑Fi 2,4 GHz : définissez un planning pour contrôler la bande Wi‑Fi 2,4 GHz, afin de mieux gérer la disponibilité du réseau et la consommation d'énergie.
    
    Ces options de planification vous offrent un meilleur contrôle des opérations du routeur afin de répondre à vos besoins et à vos préférences. Consultez [Tâches planifiées](../../interface_guide/scheduled_tasks.md) pour plus de détails.

=== "Fuseau horaire"

    La page Fuseau horaire vous permet de définir le fuseau horaire correct pour votre routeur, afin que toutes les tâches planifiées, les journaux et les événements système soient horodatés avec précision selon votre heure locale. Ce réglage est essentiel pour conserver des enregistrements exacts et exécuter correctement les configurations basées sur le temps. Consultez [Fuseau horaire](../../interface_guide/time_zone.md) pour plus de détails.

<br>

=== "Journal"

    La page Journal donne accès à différents journaux qui enregistrent les activités et les événements du routeur, facilitant ainsi le dépannage et le suivi des performances. Cette page comprend :

    * Journal système : journaux détaillés des événements et activités au niveau du système.
    * Journal du noyau : journaux liés au fonctionnement et aux événements du noyau.
    * Journal des plantages : enregistrements des plantages et erreurs du système, utiles pour diagnostiquer les problèmes critiques.
    * Journal Cloud : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Journal Nginx : journaux du serveur web Nginx, s'il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.
    
    La page comporte également un bouton Export Log qui vous permet d'exporter tous les journaux collectés pour les transmettre au support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle. Consultez [Journal](../../interface_guide/log.md) pour plus de détails.

=== "Sécurité"

    La page Sécurité vous permet de configurer divers paramètres de sécurité afin de protéger votre réseau et votre routeur contre les accès non autorisés. Cette page comprend des options pour :

    * Mot de passe administrateur : définissez ou modifiez le mot de passe de l'interface d'administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres.
    * Contrôle d'accès local : gérez et limitez l'accès à l'interface du routeur depuis les appareils connectés à votre réseau local.
    * Contrôle d'accès à distance : configurez et limitez l'accès à l'interface du routeur depuis des emplacements distants via Internet, renforçant ainsi la sécurité face aux menaces externes.
    * Ports ouverts sur le routeur : contrôlez quels ports sont ouverts sur le routeur afin de limiter les vulnérabilités potentielles et les accès non autorisés.

    Ces paramètres vous aident à maintenir un environnement réseau sécurisé, en protégeant à la fois votre routeur et les appareils connectés. Consultez [Sécurité](../../interface_guide/security.md) pour plus de détails.

=== "Réinitialiser le firmware"

    La page Réinitialiser le firmware vous permet de rétablir les paramètres par défaut de la version actuelle du firmware du routeur, en effaçant toutes les configurations personnalisées. Ce processus remet le routeur aux paramètres par défaut de la version de firmware actuellement installée. Cela peut être utile pour résoudre des problèmes persistants ou repartir d'une configuration propre. Consultez [Réinitialiser le firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Paramètres avancés"

    La page Paramètres avancés donne accès à des options de configuration avancées via l'interface OpenWrt LuCI, permettant aux utilisateurs expérimentés d'affiner les paramètres et fonctionnalités du routeur au-delà des options de l'interface de base. Cela inclut des configurations réseau détaillées, des paramètres de pare-feu et d'autres personnalisations système avancées. Consultez [Paramètres avancés](../../interface_guide/advanced_settings.md) pour plus de détails.

## Déclaration UE de conformité {#declaration-of-conformity}

Par la présente, GL TECHNOLOGIES (HONG KONG) LIMITED déclare que l'équipement radio de type [Routeur Wi-Fi 6 5G NR, GL-X3000NR / Routeur Wi-Fi 6 4G LTE, GL-X3000C16] est conforme aux exigences essentielles et aux autres dispositions pertinentes de la directive 2014/53/UE. Le texte intégral de la déclaration UE de conformité est disponible à l'adresse internet suivante: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
