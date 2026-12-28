# Guide d'utilisation de Puli AX (GL-XE3000) {#puli-ax-gl-xe3000-user-guide}

## Aperçu du produit {#product-overview}

Puli AX (GL-XE3000) est un routeur cellulaire 5G Wi-Fi 6 offrant un accès rapide à Internet. Sa puissante batterie intégrée de 6400mAh/7.4V/47.4Wh permet de profiter plus longtemps de la connexion. Il offre des débits Wi-Fi allant jusqu’à 574Mbps (2.4GHz) et 2402Mbps (5GHz). Il est équipé d’une connexion cellulaire 5G NR. Lorsque le basculement Multi-WAN est configuré, il peut maintenir la connectivité même en cas de défaillance Ethernet.

![xe3000_interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/hardware_info/xe3000_interface.jpg){class="glboxshadow"}

## Contenu du colis {#package-contents}

- 1 x Puli AX (GL-XE3000)
- 1 x Manuel d'utilisation
- 1 x Carte de remerciement
- 1 x Câble Ethernet
- 1 x Kit de fixation murale
- 1 x Adaptateur secteur
- 4 x Convertisseurs

![xe3000_unboxing](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/first_time_setup/xe3000_unboxing.jpg){class="glboxshadow"}

## Indicateurs LED {#led-indicators}

Les états des LED lors de différents événements sont décrits ci-dessous. Pour consulter tous les états de chaque LED, reportez-vous à [État des indicateurs LED du GL-XE3000](../../faq/led.md#gl-xe3000){target="_blank"}.

| État de l’appareil | Alimentation | Internet | 2.4GHz | 5GHz | Cellular |
| --- | --- | --- | --- | --- | --- |
| Connecté à Internet (Cellular actif) | Vert allumé | Vert allumé | Vert allumé | Vert allumé | Vert allumé |
| Connecté à Internet (Cellular inactif) | Vert allumé | Vert allumé | Vert allumé | Vert allumé | Éteint |
| Pas de connexion Internet | Vert allumé | Éteint | Vert allumé | Vert allumé | Éteint |
| Mise à jour du firmware | Vert allumé | Clignote toutes les 0,5 s | Clignote toutes les 0,5 s | Clignote toutes les 0,5 s | Vert allumé |
| Réinitialisation réseau (maintenez reset enfoncé pendant 5 s) | Clignote toutes les 1 s | Vert allumé | Vert allumé | Vert allumé | Vert allumé |
| Restauration des paramètres d’usine (maintenez reset enfoncé pendant 10 s) | Clignote toutes les 0,25 s | Vert allumé | Vert allumé | Vert allumé | Vert allumé |

**Conseil :** lorsqu'il est connecté à Internet, un voyant LED 2,4 GHz ou 5 GHz clignotant signifie que des appareils Wi-Fi sont connectés et transmettent activement des données.

## Comment configurer Puli AX {#how-to-set-up-puli-ax}

Regardez cette vidéo de configuration ou suivez les étapes ci-dessous. 

<iframe width="560" height="315" src="https://www.youtube.com/embed/N-p9NaXZmIM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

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

    Sur votre appareil, repérez le nom du réseau Wi-Fi de votre routeur dans la liste des réseaux disponibles et saisissez le mot de passe. Vous trouverez le nom de réseau et le mot de passe par défaut imprimés sur l'étiquette du routeur.

### 3. Se connecter au panneau d'administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web, saisissez `192.168.8.1` dans la barre d'adresse et connectez-vous. Choisissez votre langue et définissez votre mot de passe administrateur, puis cliquez sur **Apply**. 

Lors de la confirmation des paramètres Wi‑Fi, veuillez noter que si vous modifiez les informations Wi‑Fi, vous devrez reconnecter votre appareil au Wi‑Fi du routeur avec les nouveaux identifiants.

### 4. Configuration de la connexion Internet {#4-internet-setup}

**Remarque :** Les instructions suivantes s'appliquent aux utilisateurs qui configurent le routeur via le panneau d'administration web GL.iNet. Si vous préférez utiliser l'application GL.iNet, [téléchargez l'application](https://www.gl-inet.com/app/){target="_blank"} et suivez les instructions à l'écran.

Configurez votre Puli AX en utilisant l'une des méthodes de connexion Internet prises en charge : Cellular, Ethernet, Repeater et Tethering. Si vous souhaitez utiliser la fonction [Multi-WAN](../../interface_guide/multi-wan.md), veuillez configurer plus d'une connexion Internet.

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_cellular.png){class="glboxshadow"}

    Si vous avez déjà inséré la carte SIM dans le routeur, la connexion Internet devrait être établie automatiquement. Le nom de votre opérateur et un point vert devraient apparaître dans la section Cellular. 
    
    Sinon, éteignez le routeur, réinsérez la carte SIM, puis rallumez-le. Consultez [Connexion à Internet via un réseau cellulaire](../../interface_guide/internet_cellular.md#setup-for-dual-sim-models) pour plus de détails.

    Découvrez comment utiliser la carte physique eSIM sur un routeur GL.iNet [ici](../../tutorials/how_to_use_esim_physical_card_with_glinet_routers.md)

    Si vous rencontrez des problèmes, consultez le [Guide de dépannage du réseau cellulaire](../../faq/cellular_network_troubleshooting_guide.md). 

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_ethernet.png){class="glboxshadow"}
    
    Branchez un câble Ethernet entre le port WAN de votre routeur et un équipement amont tel qu'un modem.

    Une fois la connexion à Internet établie avec succès, un point vert apparaîtra dans la section Ethernet de la page INTERNET. Consultez [Connexion à Internet via un câble Ethernet](../../interface_guide/internet_ethernet.md) pour plus de détails.

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_repeater.png){class="glboxshadow"}

    1. Sur la page INTERNET du panneau d'administration web, repérez la section Repeater et cliquez sur **Connect**.
    2. Sélectionnez un réseau Wi-Fi parmi les réseaux disponibles. 
    3. Saisissez le mot de passe, puis cliquez sur **Apply**.
    
    Une fois la connexion à Internet établie avec succès, un point vert apparaîtra dans la section Repeater de la page INTERNET. Consultez [Connexion à Internet via un réseau Wi‑Fi existant](../../interface_guide/internet_repeater.md) pour plus de détails.

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-xe3000/internet/xe3000_tethering.png){class="glboxshadow"}

    1. Connectez votre appareil mobile (par ex. un smartphone ou un dongle USB) au port USB du routeur à l'aide d'un câble USB. 
    2. Sur votre appareil mobile, accédez à Settings et activez USB Tethering. 
    3. Sur la page INTERNET du panneau d'administration web, cliquez sur **Connect** dans la section Tethering.  
    
    Une fois la connexion à Internet établie avec succès, un point vert apparaîtra dans la section Tethering de la page INTERNET. Consultez [Connexion à Internet via le partage de connexion USB](../../interface_guide/internet_tethering.md) pour plus de détails.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Puli AX.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## Sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless vous permet de configurer les réseaux Wi-Fi 5 GHz et 2.4 GHz, notamment l'activation du Wi-Fi, le réglage de la puissance TX, le nom du Wi-Fi (SSID), l'activation du BSSID aléatoire, le mode de sécurité Wi-Fi et le mot de passe, la visibilité du SSID, ainsi que le mode Wi-Fi, la bande passante et le canal. Consultez [Wireless](../../interface_guide/wireless_v4.8.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche des informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et d'envoi, le trafic total, et permet également de bloquer le client ou d'effectuer d'autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

## Services cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GoodCloud"

    Le service GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un moyen simple et pratique d'accéder à distance aux routeurs GL.iNet et de les gérer.  Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

=== "AstroWarp"

    AstroWarp est une plateforme réseau conçue pour faciliter la mise en réseau et la gestion des appareils à distance. Conçue spécifiquement pour l'intégration avec les routeurs GL.iNet, AstroWarp prend en charge la gestion complète des appareils sur l'ensemble du réseau, avec un contrôle des équipements en amont comme en aval. Axée sur l'administration à l'échelle du réseau et avec une future prise en charge du contrôle au niveau matériel, AstroWarp constitue une solution plus robuste et plus fiable pour gérer les appareils et maintenir des réseaux sûrs et stables. Consultez [AstroWarp](../../interface_guide/astrowarp.md) pour plus de détails.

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

    Le DNS dynamique (DDNS) détecte et met à jour automatiquement en temps réel l'adresse IP associée à un domaine. Il associe un nom de domaine à l'adresse IP publique dynamique de votre routeur, ce qui vous permet d'accéder à votre réseau à distance sans adresse IP statique.  Consultez [DNS dynamique](../../interface_guide/ddns.md) pour plus de détails.

=== "Stockage réseau"

    Le stockage réseau désigne une solution centralisée de stockage de données qui permet à plusieurs utilisateurs et appareils d'accéder à des fichiers et de les partager via un réseau.  Consultez [Stockage réseau](../../interface_guide/network_storage.md) pour plus de détails.

=== "AdGuard Home"

    AdGuard Home est une solution de blocage des publicités et des traceurs à l'échelle du réseau qui agit comme un serveur DNS pour filtrer les contenus indésirables sur tous les appareils connectés au réseau domestique.  Consultez [AdGuard Home](../../interface_guide/adguardhome.md) pour plus de détails.

<br>

=== "Contrôle parental"

    Le contrôle parental est un ensemble de paramètres conçu pour vous aider à gérer et à contrôler les appareils de vos enfants. Il permet notamment de limiter leur temps d'écran et de restreindre l'accès à certains contenus. Consultez [contrôle parental](../../interface_guide/parental_control.md) pour plus de détails.

=== "ZeroTier"

    ZeroTier est une solution réseau définie par logiciel qui permet de créer des réseaux virtuels sécurisés sur Internet, reliant les appareils comme s'ils se trouvaient sur le même réseau local.  Consultez [ZeroTier](../../interface_guide/zerotier.md) pour plus de détails.

=== "Tailscale"

    Tailscale est un service VPN qui vous permet d'accéder à vos appareils et applications partout.  Consultez [Tailscale](../../interface_guide/tailscale.md) pour plus de détails.

=== "eSIM Management"

    eSIM Management permet de vérifier l’état de la carte eSIM physique et de gérer les profils eSIM. Cette fonction comprend deux parties : Current eSIM Status et eSIM Profile List. Consultez [eSIM Management](../../interface_guide/esim_management.md) pour plus de détails.

    <iframe width="560" height="315" src="https://www.youtube.com/embed/hyHh8pAxgVw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Paramètres réseau {#network-settings}

Dans la partie gauche du panneau d’administration web, allez dans **NETWORK SETTINGS**.

=== "Redirection de ports"

    La redirection de port permet à des serveurs et appareils distants sur Internet d'accéder à des appareils situés sur un réseau privé. Pour configurer la redirection de port, consultez [Port Forwards](../../interface_guide/port_forwarding.md). 

=== "Multi-WAN"

    Multi-WAN est une fonctionnalité réseau qui permet de configurer le routeur avec plusieurs connexions Internet simultanées (par ex. cellular, repeater et ethernet). Si votre connexion Internet actuelle tombe en panne, le routeur bascule automatiquement vers une autre connexion. Cela garantit un accès Internet fluide et ininterrompu.  Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "LAN"

    Le LAN, ou réseau local, est un réseau qui connecte des ordinateurs et des appareils dans une zone géographique limitée, comme une maison ou un bureau. Il permet des transferts de données rapides et le partage de ressources, afin que les appareils puissent communiquer efficacement entre eux.  Consultez [Tutoriel LAN](../../interface_guide/lan.md) pour plus de détails.

<br>

=== "Réseau invité"

    Cette page permet de définir un sous-réseau dans les plages d'adresses IPv4 privées 192.168.0.0/16, 172.16.0.0/12 ou 10.0.0.0/8, de spécifier les adresses IP de passerelle et de masque réseau, et de configurer des paramètres de sécurité tels que l'isolation AP pour le réseau invité. Consultez [Réseau invité](../../interface_guide/guest_network.md) pour plus de détails.

=== "DNS"

    La page DNS vous permet de définir des serveurs DNS personnalisés, d’activer la protection contre les attaques de rebinding DNS, de remplacer les paramètres DNS de tous les clients et d’autoriser les DNS personnalisés à remplacer les DNS VPN. Vous pouvez utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou spécifier manuellement des serveurs DNS personnalisés. Consultez [DNS](../../interface_guide/dns.md) pour plus de détails.

=== "Port Ethernet"

    La page Ethernet Port permet de configurer les ports WAN et LAN, de définir l'interface WAN/LAN sur Ethernet, de spécifier le mode MAC et l'adresse MAC de l'interface WAN, et d'afficher la vitesse négociée du port réseau. Consultez [Port Ethernet](../../interface_guide/ethernet_port.md) pour plus de détails.

<br>

=== "Mode réseau"

    Le mode réseau désigne les paramètres de configuration qui déterminent comment un appareil se connecte à un réseau et communique avec d'autres appareils.  Consultez [Mode réseau](../../interface_guide/network_mode.md) pour plus de détails.

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet conçue pour remplacer IPv4. Elle offre un espace d'adressage bien plus vaste, permettant un nombre quasiment illimité d'adresses IP uniques, ce qui est essentiel pour prendre en charge le nombre croissant d'appareils connectés à Internet.  Consultez [IPv6](../../interface_guide/ipv6.md) pour plus de détails.

=== "Passerelle Drop-in"

    Drop-in Gateway étend les fonctionnalités de votre routeur principal avec des fonctions qu'il ne possède pas forcément, notamment AdGuard Home, le DNS chiffré et le VPN. Consultez [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) pour plus de détails.

=== "IGMP Snooping"

    L'IGMP snooping est une technique d'optimisation réseau utilisée sur les commutateurs Ethernet pour gérer et contrôler le trafic multicast.  Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

=== "Accélération réseau"

    L'accélération matérielle désigne l'utilisation de composants matériels spécialisés pour exécuter certaines tâches plus efficacement que des CPU généralistes.  Consultez [Network Acceleration](../../interface_guide/network_acceleration.md) pour plus de détails.

=== "Paramètres NAT"

    La page NAT Settings permet d'activer ou de désactiver les fonctionnalités Full Cone NAT et SIP ALG (Application Layer Gateway). Consultez [Paramètres NAT](../../interface_guide/nat_settings.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Aperçu"

    La page Overview fournit une vue d'ensemble complète de l'état actuel du routeur et de ses performances. Sur cette page, vous pouvez voir :

    * Charge moyenne du CPU : surveillez la charge moyenne du CPU du routeur afin d'évaluer les performances et d'identifier d'éventuels goulots d'étranglement.
    * Utilisation de la mémoire : vérifiez la quantité de mémoire utilisée sur le routeur afin de mieux gérer les ressources.
    * Contrôle des LED : activez ou désactivez les voyants LED du routeur pour personnaliser ses indicateurs visuels.
    * Utilisation du stockage flash : consultez l'utilisation de la mémoire flash du routeur afin de vérifier qu'il reste suffisamment d'espace pour le firmware et les données de configuration.
    * Informations sur l'appareil : accédez à des informations détaillées sur le système du routeur, notamment la durée de fonctionnement, le nom d'hôte, le modèle, l'architecture, la version d'OpenWrt, la version du noyau, l'ID de l'appareil, l'adresse MAC et le numéro de série.
    * Stockage externe : vérifiez l'état des périphériques de stockage externes connectés au routeur, comme les clés USB ou les cartes TF.
    
    Ces fonctionnalités offrent des informations et des contrôles essentiels pour vous aider à gérer et surveiller efficacement le fonctionnement du routeur. Consultez [Overview](../../interface_guide/system_overview.md) pour plus de détails.

=== "Mise à niveau"

    La page Upgrade sert à mettre à jour le firmware du routeur vers la dernière version, afin d'améliorer les performances, la sécurité et d'ajouter de nouvelles fonctionnalités. Cette page propose quatre options de mise à jour :

    * Firmware Online Upgrade : recherche automatiquement la dernière version du firmware sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Firmware Local Upgrade : permet de téléverser manuellement un fichier firmware depuis votre ordinateur pour mettre à jour le routeur, ce qui vous laisse le contrôle sur la version et le moment de la mise à jour.
    * Module Online Upgrade : recherche automatiquement la dernière version du module 4G/5G sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Module Local Upgrade : permet de téléverser manuellement un fichier module depuis votre ordinateur pour mettre à jour le module 4G/5G.

    Ces options vous permettent de maintenir le routeur à jour avec les dernières améliorations et correctifs. Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

=== "Tâches planifiées"

    La page Scheduled Tasks permet d'automatiser différentes fonctions du routeur selon un planning prédéfini, afin d'améliorer le confort d'utilisation et l'efficacité. Les principales fonctionnalités de cette page incluent :

    * Planification de l'affichage LED : définissez un calendrier pour allumer ou éteindre automatiquement les voyants LED du routeur, afin de réduire la pollution lumineuse à certains moments.
    * Redémarrage planifié : configurez le routeur pour redémarrer automatiquement à des intervalles définis, afin de préserver des performances et une stabilité optimales.
    * Planification de l'état du Wi-Fi 5 GHz : définissez un calendrier pour contrôler la bande Wi-Fi 5 GHz, afin de mieux gérer la disponibilité du réseau et la consommation d'énergie.
    * Planification de l'état du Wi-Fi 2.4 GHz : définissez un calendrier pour contrôler la bande Wi-Fi 2.4 GHz, afin de mieux gérer la disponibilité du réseau et la consommation d'énergie.
    
    Ces options de planification vous offrent un meilleur contrôle sur le fonctionnement du routeur, afin qu'il réponde à vos besoins et préférences spécifiques. Consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) pour plus de détails.

=== "Fuseau horaire"

    La page Time Zone permet de définir le fuseau horaire correct pour le routeur, afin que toutes les tâches planifiées, tous les journaux et tous les événements système soient horodatés avec précision selon votre heure locale. Ce paramètre est essentiel pour conserver des enregistrements exacts et pour assurer l'exécution correcte des configurations basées sur le temps. Consultez [Time Zone](../../interface_guide/time_zone.md) pour plus de détails.

<br>

=== "Journal"

    La page Log donne accès à différents journaux qui enregistrent les activités et événements du routeur, ce qui facilite le dépannage et la surveillance des performances. Cette page comprend :

    * Journal système : journaux détaillés des événements et activités au niveau système.
    * Journal du noyau : journaux liés aux opérations et événements du noyau.
    * Journal des plantages : enregistrements des plantages et erreurs système, utiles pour diagnostiquer les problèmes critiques.
    * Journal cloud : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Journal Nginx : journaux du serveur web Nginx, s'il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.
    
    En outre, cette page propose un bouton Export Log, qui permet d'exporter tous les journaux collectés pour analyse par le support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle. Consultez [Log](../../interface_guide/log.md) pour plus de détails.

=== "Sécurité"

    La page Security permet de configurer divers paramètres de sécurité pour protéger votre réseau et votre routeur contre les accès non autorisés. Cette page inclut notamment :

    * Mot de passe administrateur : définissez ou modifiez le mot de passe de l'interface d'administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres.
    * Contrôle d'accès local : gérez et limitez l'accès à l'interface du routeur depuis les appareils connectés à votre réseau local.
    * Contrôle d'accès à distance : configurez et limitez l'accès à l'interface du routeur depuis des emplacements distants via Internet, afin de renforcer la sécurité contre les menaces externes.
    * Ports ouverts sur le routeur : contrôlez quels ports sont ouverts sur le routeur, afin de limiter les vulnérabilités potentielles et les accès non autorisés.

    Ces paramètres vous aident à maintenir un environnement réseau sécurisé et à protéger à la fois le routeur et les appareils connectés. Consultez [Sécurité](../../interface_guide/security.md) pour plus de détails.

=== "Réinitialiser le firmware"

    La page Reset Firmware permet de réinitialiser la version actuelle du firmware du routeur à ses paramètres par défaut, en effaçant toutes les configurations personnalisées. Ce processus restaure les paramètres par défaut de la version actuellement installée du firmware. Cela peut être utile pour résoudre des problèmes persistants ou repartir d'une configuration propre avec les paramètres par défaut du firmware actuel. Consultez [Reset Firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Paramètres avancés"

    La page Advanced Settings donne accès à des options de configuration avancées via l'interface OpenWrt LuCI, ce qui permet aux utilisateurs expérimentés d'ajuster finement les paramètres et fonctionnalités du routeur au-delà des options de base de l'interface. Cela inclut des configurations réseau détaillées, des paramètres de pare-feu et d'autres personnalisations système avancées. Consultez [Advanced Settings](../../interface_guide/advanced_settings.md) pour plus de détails.
