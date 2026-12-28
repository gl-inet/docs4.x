# Guide d'utilisation du Slate AX (GL-AXT1800) {#slate-ax-gl-axt1800-user-guide}

## Aperçu du produit {#product-overview}

Slate AX (GL-AXT1800) est le premier routeur de voyage Wi‑Fi 6 conçu par GL.iNet. Il est équipé d'un processeur quad-core IPQ6000 à 1.2GHz et fonctionne sous OpenWrt 23.05. Grâce à la technologie Wi‑Fi 6 la plus récente, vous profitez d'une plus grande capacité pour les appareils connectés et de vitesses sans fil plus rapides, en déplacement comme à la maison.

![gl-axt1800 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-axt1800/hardware_info/gl-axt1800_interface.jpg){class="glboxshadow"}

## Contenu du colis {#package-contents}

- 1 x Slate AX (GL-AXT1800)
- 1 x Manuel d'utilisation
- 1 x Câble Ethernet
- 1 x Carte de remerciement
- 1 x Adaptateur secteur
- 1 x Convertisseur (selon votre pays de livraison)

![gl-axt1800 unboxing](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-axt1800/first_time_setup/axt1800_unboxing.png){class="glboxshadow"}

## Configuration initiale du Slate AX {#how-to-set-up-slate-ax}

Regardez cette vidéo de configuration ou suivez les étapes ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/f7DYULL6ZSI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Mise sous tension {#1-power-on}

Assemblez l'adaptateur secteur en deux parties. Connectez-le au routeur, puis branchez-le sur une prise électrique. Le routeur démarre automatiquement.

### 2. Connecter un appareil {#2-connect-device}

Connectez un appareil (par exemple un ordinateur, un ordinateur portable ou un smartphone) au routeur via le Wi‑Fi ou Ethernet.

- Ethernet

    Connectez votre appareil au port LAN du routeur à l'aide d'un câble Ethernet.

- Wi-Fi

    Sur votre appareil, accédez à Paramètres -> WLAN, repérez le nom du réseau Wi‑Fi du routeur dans la liste des réseaux disponibles, puis saisissez le mot de passe. Le nom de réseau et le mot de passe par défaut sont imprimés sur l'étiquette située sous le routeur.

### 3. Se connecter au panneau d'administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web, saisissez `192.168.8.1` dans la barre d'adresse, puis connectez-vous. Choisissez votre langue, définissez votre mot de passe administrateur, puis cliquez sur **Apply**.

Lors de la confirmation des informations Wi‑Fi, notez que si vous modifiez les paramètres Wi‑Fi, vous devrez reconnecter votre appareil au Wi‑Fi du routeur à l'aide des identifiants mis à jour.

### 4. Configuration Internet {#4-internet-setup}

**Note:** Les instructions ci-dessous s'appliquent aux utilisateurs qui configurent le routeur via le panneau d'administration web GL.iNet. Si vous préférez utiliser l'application GL.iNet, [téléchargez l'application](https://www.gl-inet.com/app/){target="_blank"} et suivez les instructions à l'écran.

Configurez votre Slate AX à l'aide de l'une des méthodes de connexion Internet prises en charge : Ethernet, Repeater, Tethering et Cellular. Si vous souhaitez utiliser la fonctionnalité [Multi-WAN](../../interface_guide/multi-wan.md), configurez plus d'une connexion Internet.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-axt1800/internet/axt1800_ethernet.png){class="glboxshadow"}

    Connectez un câble Ethernet entre le port WAN du routeur et un équipement en amont, par exemple un modem.
    
    Une fois la connexion Internet établie, un point vert s'affiche dans la section Ethernet de la page INTERNET. Consultez [Se connecter à Internet via un câble Ethernet](../../interface_guide/internet_ethernet.md) pour plus de détails.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-axt1800/internet/axt1800_repeater.png){class="glboxshadow"}

    1. Sur la page INTERNET du panneau d'administration web, repérez la section Repeater, puis cliquez sur **Connect**.
    2. Sélectionnez un réseau Wi‑Fi dans la liste des réseaux disponibles.
    3. Saisissez le mot de passe, puis cliquez sur **Apply**.
    
    Une fois la connexion Internet établie, un point vert s'affiche dans la section Repeater de la page INTERNET. Consultez [Se connecter à Internet via un réseau Wi‑Fi existant](../../interface_guide/internet_repeater.md) pour plus de détails.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-axt1800/internet/axt1800_tethering.png){class="glboxshadow"}

    1. Connectez votre appareil mobile (par exemple un smartphone ou un dongle USB) au port USB du routeur à l'aide d'un câble USB.
    2. Sur votre appareil mobile, accédez aux réglages et activez **USB Tethering**.
    3. Sur la page INTERNET du panneau d'administration web, cliquez sur **Connect** dans la section Tethering.
    
    Une fois la connexion Internet établie, un point vert s'affiche dans la section Tethering de la page INTERNET. Consultez [Se connecter à Internet via le partage de connexion USB](../../interface_guide/internet_tethering.md) pour plus de détails.
    
=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-axt1800/internet/axt1800_cellular.png){class="glboxshadow"}

    Branchez un modem USB cellulaire sur le port USB du routeur. Cette méthode est utile pour partager la connexion Internet d'un modem USB avec tous les appareils connectés.

    Une fois la connexion Internet établie, un point vert s'affiche dans la section Cellular de la page INTERNET. Consultez [Se connecter à Internet via le réseau cellulaire](../../interface_guide/internet_cellular.md) pour plus de détails.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Slate AX.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## Sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless vous permet de configurer les paramètres des réseaux Wi‑Fi 5GHz et 2.4GHz, notamment l'activation du Wi‑Fi, le réglage de la puissance TX, la définition du nom du réseau Wi‑Fi (SSID), l'activation d'un BSSID aléatoire, le choix du mode de sécurité Wi‑Fi et du mot de passe, la configuration de la visibilité du SSID, ainsi que le mode Wi‑Fi, la bande passante et le canal. Consultez [Wireless](../../interface_guide/wireless_v4.8.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche les informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et d'envoi, le trafic total, et permet de bloquer le client ou d'effectuer d'autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

## Services cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GoodCloud"

    Le service GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un moyen simple et pratique d'accéder à distance aux routeurs GL.iNet et de les gérer. Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

=== "AstroWarp"

    AstroWarp est une plateforme réseau avancée conçue pour offrir une mise en réseau à distance fluide et une gestion à distance des appareils. Spécialement conçue pour l'intégration avec les routeurs GL.iNet, AstroWarp prend en charge une gestion complète des appareils à l'échelle de réseaux entiers, permettant le contrôle des équipements en amont comme en aval. En mettant l'accent sur la gestion réseau globale et sur une future prise en charge du contrôle au niveau matériel, AstroWarp offre une solution plus robuste et plus fiable pour gérer les appareils et maintenir des réseaux sûrs et stables. Consultez [AstroWarp](../../interface_guide/astrowarp.md) pour plus de détails.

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

    Un plug-in est un composant logiciel qui ajoute des fonctions spécifiques à un programme existant afin d'en personnaliser et d'en étendre les capacités. Consultez [Plug-ins](../../interface_guide/plugins.md) pour plus de détails.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) détecte et met à jour automatiquement en temps réel l'adresse IP associée à un domaine. Il associe un nom de domaine à l'adresse IP publique dynamique de votre routeur, ce qui vous permet d'accéder à votre réseau à distance sans adresse IP statique. Consultez [Dynamic DNS](../../interface_guide/ddns.md) pour plus de détails.

=== "Network Storage"

    Le stockage réseau désigne une solution de stockage de données centralisée qui permet à plusieurs utilisateurs et appareils d'accéder aux fichiers et de les partager via un réseau. Consultez [Network Storage](../../interface_guide/network_storage.md) pour plus de détails.

<br>

=== "AdGuard Home"

    AdGuard Home est une solution de blocage à l'échelle du réseau pour les publicités et les traqueurs. Elle agit comme un serveur DNS afin de filtrer les contenus indésirables sur tous les appareils connectés au réseau domestique. Consultez [AdGuard Home](../../interface_guide/adguardhome.md) pour plus de détails.

=== "Parental Control"

    Parental Control est conçu pour vous aider à gérer et contrôler les appareils de vos enfants. Il comprend notamment la limitation du temps d'écran et la restriction de l'accès à certains contenus. Consultez [Parental Control](../../interface_guide/parental_control.md) pour plus de détails.

=== "ZeroTier"

    ZeroTier est une solution de réseau défini par logiciel qui permet de créer des réseaux virtuels sécurisés sur Internet, en connectant les appareils comme s'ils se trouvaient sur le même réseau local. Consultez [ZeroTier](../../interface_guide/zerotier.md) pour plus de détails.

=== "Tailscale"

    Tailscale est un service VPN qui vous permet d'accéder à vos appareils et à vos applications où que vous soyez. Consultez [Tailscale](../../interface_guide/tailscale.md) pour plus de détails.

## Réseau {#network}

Dans la partie gauche du panneau d’administration web, allez dans **NETWORK**.

=== "Port Forwarding"

    Port forwarding permet à des serveurs et appareils distants sur Internet d'accéder aux appareils d'un réseau privé. Consultez [Port Forwarding](../../interface_guide/port_forwarding.md) pour plus de détails.

=== "Multi-WAN"

    Multi-WAN est une fonctionnalité réseau qui permet d'utiliser plusieurs connexions Internet sur votre routeur en même temps (par exemple Cellular, Repeater et Ethernet). Si votre connexion Internet actuelle tombe en panne, le routeur bascule automatiquement vers une autre connexion. Cela garantit un accès Internet fluide et ininterrompu. Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "LAN"

    Le LAN, ou Local Area Network, est un réseau qui relie des ordinateurs et des appareils dans une zone géographique limitée, comme un domicile ou un bureau. Il permet un transfert de données à haut débit et le partage de ressources, afin que les appareils puissent communiquer efficacement entre eux. Consultez [LAN](../../interface_guide/lan.md) pour plus de détails.

=== "Guest Network"

    Cette page vous permet de définir un sous-réseau dans les plages d'adresses privées IPv4 192.168.0.0/16, 172.16.0.0/12 ou 10.0.0.0/8, de spécifier les adresses IP de la passerelle et du masque de sous-réseau, et de configurer des paramètres de sécurité comme l'isolation AP pour le réseau invité. Consultez [Guest Network](../../interface_guide/guest_network.md) pour plus de détails.

<br>

=== "DNS"

    La page DNS vous permet de définir des serveurs DNS personnalisés, d’activer la protection contre les attaques de rebinding DNS, de remplacer les paramètres DNS de tous les clients et d’autoriser les DNS personnalisés à remplacer les DNS VPN. Vous pouvez utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou spécifier manuellement des serveurs DNS personnalisés. Consultez [DNS](../../interface_guide/dns.md) pour plus de détails.

=== "Port Management"

    La page Port Management vous permet de configurer les ports WAN et LAN, d'attribuer l'interface WAN/LAN à Ethernet, de définir le mode MAC et l'adresse MAC de l'interface WAN, et d'afficher la vitesse négociée du port réseau. Consultez [Port Management](../../interface_guide/ethernet_port.md) pour plus de détails.

=== "Network Mode"

    Le mode réseau désigne les paramètres de configuration qui déterminent la manière dont un appareil se connecte à un réseau et communique avec les autres appareils. Consultez [Network Mode](../../interface_guide/network_mode.md) pour plus de détails.

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet conçue pour remplacer IPv4. Elle offre un espace d'adressage bien plus vaste, permettant un nombre pratiquement illimité d'adresses IP uniques, ce qui est essentiel pour répondre à l'augmentation du nombre d'appareils connectés à Internet. Consultez [IPV6](../../interface_guide/ipv6.md) pour plus de détails.

<br>

=== "Drop-in gateway"

    Drop-in gateway étend les fonctionnalités de votre routeur principal, notamment avec AdGuard Home, le DNS chiffré et le client VPN. Consultez [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) pour plus de détails.

=== "IGMP Snooping"

    IGMP snooping est une technique d'optimisation réseau utilisée dans les commutateurs Ethernet pour gérer et contrôler le trafic multicast. Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

=== "NAT Settings"

    La page NAT Settings vous permet d'activer ou de désactiver les fonctions Full Cone NAT et SIP ALG (Application Layer Gateway). Consultez [NAT Settings](../../interface_guide/nat_settings.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Overview"

    La page Overview fournit une vue d'ensemble complète de l'état actuel de votre routeur et de ses indicateurs de performance. Sur cette page, vous pouvez consulter :

    * CPU Average Load : surveillez la charge moyenne du CPU du routeur pour évaluer les performances et identifier d'éventuels goulots d'étranglement.
    * Memory Usage : vérifiez la quantité de mémoire utilisée afin de mieux gérer les ressources.
    * LED Control : activez ou désactivez les voyants LED du routeur pour personnaliser les indicateurs visuels de l'appareil.
    * Flash Usage : consultez l'utilisation du stockage flash du routeur afin de vous assurer qu'il reste suffisamment d'espace pour le firmware et les données de configuration.
    * Device Info : accédez à des informations détaillées sur le système de votre routeur, notamment l'uptime, le nom d'hôte, le modèle, l'architecture, la version OpenWrt, la version du noyau, l'ID de l'appareil, l'adresse MAC de l'appareil et son S/N.
    * External Storage : vérifiez l'état des périphériques de stockage externes connectés au routeur, tels que des clés USB ou des cartes TF.
    
    Ces fonctions fournissent des informations et des contrôles essentiels pour vous aider à gérer et surveiller efficacement le fonctionnement de votre routeur. Consultez [Overview](../../interface_guide/system_overview.md) pour plus de détails.

=== "Upgrade"

    La page Upgrade permet de mettre à jour le firmware de votre routeur vers la dernière version afin d'améliorer les performances, la sécurité et les fonctionnalités. Cette page propose deux options de mise à niveau :

    * Firmware Online Upgrade : recherche automatiquement la dernière version du firmware sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Firmware Local Upgrade : permet de téléverser manuellement un fichier de firmware depuis votre ordinateur pour mettre à jour le routeur, ce qui vous donne le contrôle sur la version installée et le moment de l'opération.

    Ces options vous permettent de maintenir votre routeur à jour avec les dernières améliorations et corrections. Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

=== "Scheduled Tasks"

    La page Scheduled Tasks vous permet d'automatiser diverses fonctions du routeur selon un calendrier prédéfini, pour plus de confort et d'efficacité. Les principales fonctions de cette page sont les suivantes :

    * LED Display Schedule : définissez un calendrier pour allumer ou éteindre automatiquement les voyants LED du routeur afin de réduire la pollution lumineuse à certaines heures.
    * Schedule Reboot : configurez le redémarrage automatique du routeur à intervalles définis afin de maintenir des performances et une stabilité optimales.
    * Wi-Fi Status Schedule : définissez un calendrier pour contrôler les bandes Wi‑Fi 5GHz / 2.4GHz, afin de mieux gérer la disponibilité du réseau et la consommation d'énergie.
    
    Ces options de planification vous offrent un meilleur contrôle sur le fonctionnement du routeur afin qu'il réponde à vos besoins et préférences spécifiques. Consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) pour plus de détails.

<br>

=== "Time Zone"

    La page Time Zone vous permet de définir le fuseau horaire correct pour votre routeur, afin que toutes les tâches planifiées, tous les journaux et tous les événements système soient horodatés avec précision selon votre heure locale. Ce réglage est essentiel pour conserver des enregistrements précis et pour garantir le bon fonctionnement des configurations basées sur l'heure. Consultez [Time Zone](../../interface_guide/time_zone.md) pour plus de détails.

=== "Toggle Button Settings"

    La page Toggle Button Settings vous permet de configurer le bouton physique à bascule de votre routeur afin de lui attribuer des fonctions spécifiques pour un accès et un contrôle rapides. Cette fonction offre des raccourcis pratiques pour les tâches et réglages courants, améliorant ainsi l'expérience utilisateur et simplifiant la gestion du routeur. Consultez [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) pour plus de détails.

=== "Log"

    La page Log donne accès à différents journaux qui enregistrent les activités et événements du routeur, ce qui facilite le dépannage et le suivi des performances. Cette page comprend :

    * System Log : journaux détaillés des événements et activités au niveau système.
    * Kernel Log : journaux liés au fonctionnement et aux événements du noyau.
    * Crash Log : enregistrements des plantages et erreurs système, utiles pour diagnostiquer les problèmes critiques.
    * Cloud Log : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Nginx Log : journaux du serveur web Nginx, s'il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.
    
    En outre, cette page propose un bouton Export Log, qui vous permet d'exporter tous les journaux collectés pour une analyse par le support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle. Consultez [Log](../../interface_guide/log.md) pour plus de détails.

<br>

=== "Security"

    La page Security vous permet de configurer divers paramètres de sécurité afin de protéger votre réseau et votre routeur contre les accès non autorisés. Cette page comprend notamment les options suivantes :

    * Admin Password : définissez ou modifiez le mot de passe de l'interface d'administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres.
    * Local Access Control : gérez et restreignez l'accès à l'interface du routeur depuis les appareils connectés à votre réseau local.
    * Remote Access Control : configurez et restreignez l'accès à l'interface du routeur depuis des emplacements distants via Internet, pour une meilleure protection contre les menaces externes.
    * Open Ports on Router : contrôlez les ports ouverts sur le routeur afin de limiter les vulnérabilités potentielles et les accès non autorisés.

    Ces paramètres vous aident à maintenir un environnement réseau sécurisé, en protégeant à la fois votre routeur et les appareils connectés. Consultez [Security](../../interface_guide/security.md) pour plus de détails.

=== "Reset Firmware"

    La page Reset Firmware vous permet de réinitialiser la version actuelle du firmware de votre routeur à ses paramètres par défaut, en effaçant toutes les configurations personnalisées. Cette opération restaure les paramètres par défaut de la version du firmware actuellement installée. Cela peut être utile pour résoudre des problèmes persistants ou repartir d'une configuration propre du firmware actuel. Consultez [Reset Firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Advanced Settings"

    La page Advanced Settings donne accès aux options de configuration avancée via l'interface OpenWrt LuCI, permettant aux utilisateurs expérimentés d'ajuster avec précision les paramètres et fonctionnalités du routeur au-delà des options de l'interface de base. Cela inclut des configurations réseau détaillées, des réglages de pare-feu et d'autres personnalisations système avancées. Consultez [Advanced Settings](../../interface_guide/advanced_settings.md) pour plus de détails.

## Déclaration UE de conformité {#declaration-of-conformity}

Par la présente, GL TECHNOLOGIES (HONG KONG) LIMITED déclare que l'équipement radio de type [AX1800 Wireless Router, GL-AXT1800] est conforme aux exigences essentielles et aux autres dispositions pertinentes de la Directive 2014/53/UE. Le texte complet de la déclaration UE de conformité est disponible à l'adresse internet suivante: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
