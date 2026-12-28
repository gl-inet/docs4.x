# Guide d'utilisation du Shadow (série GL-AR300M) {#shadow-gl-ar300m-series-user-guide}

## Aperçu du produit {#product-overview}

Shadow (série GL-AR300M) est un mini-routeur de poche conçu pour être portable et pratique en voyage, avec un débit de transmission sans fil allant jusqu'à 300Mbps. Shadow offre des fonctions de sécurité avancées, notamment la prise en charge d'OpenVPN, de WireGuard® et d'un serveur DNS. Il vous permet non seulement de transformer un réseau public en Wi‑Fi privé pour naviguer en toute sécurité, mais aussi d'importer des fichiers de configuration VPN provenant de plus de 30 fournisseurs de services VPN et de l'utiliser comme client VPN, afin de créer un trafic chiffré entre votre appareil et le serveur VPN.

![vue d’ensemble ar300m](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/product_info/overview.png){class="glboxshadow"}

## Configuration initiale du Shadow {#how-to-set-up-shadow}

Pour configurer le Shadow, utilisez l'une des quatre méthodes de connexion Internet prises en charge : Ethernet, Repeater, Tethering et Cellular. Suivez les étapes ci-dessous.

### 1. Mise sous tension {#1-power-on}

Branchez le câble d'alimentation Micro USB au port d'alimentation du routeur, puis connectez l'autre extrémité à un adaptateur secteur 5V/2A (non inclus) avant de le brancher sur une prise électrique.

### 2. Connecter un appareil {#2-connect-device}

Connectez un appareil (par exemple un ordinateur, un ordinateur portable ou un smartphone) au routeur via le Wi‑Fi ou Ethernet.

- Ethernet

    Connectez votre appareil au port LAN du routeur à l'aide d'un câble Ethernet.

- Wi-Fi

    Sur votre appareil, accédez à Paramètres -> WLAN, repérez le nom du réseau Wi‑Fi de votre routeur dans la liste des réseaux disponibles, puis saisissez le mot de passe. Le nom de réseau et le mot de passe par défaut sont imprimés sur l'étiquette située sous le routeur.

### 3. Se connecter au panneau d'administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web, saisissez `192.168.8.1` dans la barre d'adresse, puis connectez-vous. Choisissez votre langue, définissez votre mot de passe administrateur, puis cliquez sur **Apply**.

Veuillez noter que si vous modifiez les informations Wi‑Fi, vous devrez reconnecter votre appareil au Wi‑Fi du routeur à l'aide des identifiants mis à jour.

### 4. Configuration Internet {#4-internet-setup}

**Note:** Les instructions ci-dessous s'appliquent aux utilisateurs qui configurent le routeur via le panneau d'administration web GL.iNet. Si vous préférez utiliser l'application GL.iNet, [téléchargez l'application](https://www.gl-inet.com/app/){target="_blank"} et suivez les instructions à l'écran.

Configurez votre Shadow à l'aide de l'une des méthodes de connexion Internet prises en charge : Ethernet, Repeater, Tethering et Cellular. Si vous souhaitez utiliser la fonctionnalité [Multi-WAN](../../interface_guide/multi-wan.md), configurez plus d'une connexion Internet.

=== "Ethernet"

    ![ethernet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/ethernet.png){class="glboxshadow"}
    
    Connectez un câble Ethernet entre le port WAN du routeur et un équipement en amont, par exemple un modem.
    
    Une fois la connexion Internet établie, un point vert s'affiche dans la section Ethernet de la page INTERNET. Consultez [Se connecter à Internet via un câble Ethernet](../../interface_guide/internet_ethernet.md) pour plus de détails.

=== "Repeater"

    ![repeater](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/repeater.png){class="glboxshadow"}

    1. Sur la page INTERNET du panneau d'administration web, repérez la section Repeater, puis cliquez sur **Connect**.
    2. Sélectionnez un réseau Wi‑Fi dans la liste des réseaux disponibles.
    3. Saisissez le mot de passe, puis cliquez sur **Apply**.
    
    Une fois la connexion Internet établie, un point vert s'affiche dans la section Repeater de la page INTERNET. Consultez [Se connecter à Internet via un réseau Wi‑Fi existant](../../interface_guide/internet_repeater.md) pour plus de détails.

=== "Tethering"

    ![tethering](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/tethering.png){class="glboxshadow"}

    1. Connectez votre appareil mobile (par exemple un smartphone ou un dongle USB) au port USB du routeur à l'aide d'un câble USB.
    2. Sur votre appareil mobile, accédez aux réglages et activez **USB Tethering**.
    3. Sur la page INTERNET du panneau d'administration web, cliquez sur **Connect** dans la section Tethering.
    
    Une fois la connexion Internet établie, un point vert s'affiche dans la section Tethering de la page INTERNET. Consultez [Se connecter à Internet via le partage de connexion USB](../../interface_guide/internet_tethering.md) pour plus de détails.

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ar300m/internet_setup/usb_modem.png){class="glboxshadow"}

    Cette méthode est utile pour partager la connexion Internet d'un modem USB avec tous les appareils connectés.

    1. Insérez un modem USB compatible avec le réseau cellulaire dans le port USB du routeur.
    2. Sur la page INTERNET du panneau d'administration web, repérez la section Cellular, puis cliquez sur **Connect**.
    3. Une fois la connexion Internet établie, un point vert s'affiche dans la section Cellular de la page INTERNET.

    Consultez [Se connecter à Internet via un modem USB](../../interface_guide/internet_cellular.md) pour plus de détails.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Shadow.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## Sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless permet de configurer les paramètres des réseaux Wi-Fi 2.4 GHz, notamment l’activation du Wi-Fi, la puissance d’émission, le nom Wi-Fi (SSID), le mode de sécurité et le mot de passe Wi-Fi, la visibilité du SSID, le mode Wi-Fi, la bande passante et le canal. Consultez [Wireless](../../interface_guide/wireless_v4.8.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche les informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et d'envoi, le trafic total, et permet de bloquer le client ou d'effectuer d'autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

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

## Applications {#applications}

Dans la partie gauche du panneau d’administration web, allez dans **APPLICATIONS**.

=== "Plug-ins"

    Les plug-ins sont des fonctionnalités additionnelles qui étendent les capacités de votre routeur. Consultez [Plug-ins](../../interface_guide/plugins.md) pour plus de détails.

=== "Dynamic DNS"

    Dynamic DNS (DDNS) détecte et met à jour automatiquement en temps réel l'adresse IP associée à un domaine. Il associe un nom de domaine à l'adresse IP publique dynamique de votre routeur, ce qui vous permet d'accéder à votre réseau à distance sans adresse IP statique. Consultez [Dynamic DNS](../../interface_guide/ddns.md) pour plus de détails.

=== "GoodCloud"

    Le service de gestion cloud GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} offre un moyen simple et pratique d'accéder à distance aux routeurs GL.iNet et de les gérer. Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

## Réseau {#network}

=== "Firewall"

    La page Firewall apporte des améliorations de sécurité essentielles à votre réseau. Elle comprend notamment Port Forwarding, Open Ports et DMZ. Ces outils vous permettent de gérer et de personnaliser les flux de trafic de votre réseau tout en renforçant sa sécurité.

    * Port Forwarding : redirige un trafic spécifique provenant d'Internet vers des appareils précis de votre réseau afin de permettre l'accès à des services tels que des serveurs de jeu ou des serveurs web.
    * Open Ports : permet de surveiller et de contrôler les ports ouverts sur votre routeur afin de limiter les accès non autorisés et les menaces potentielles.
    * DMZ (Demilitarized Zone) : expose un appareil à Internet en lui redirigeant tout le trafic entrant.

    Consultez [Firewall](../../interface_guide/firewall.md) pour plus de détails.

=== "Multi-WAN"

    Multi-WAN est une fonctionnalité réseau qui permet d'utiliser plusieurs connexions Internet sur votre routeur en même temps (par exemple Cellular, Repeater et Ethernet). Si votre connexion Internet actuelle tombe en panne, le routeur bascule automatiquement vers une autre connexion. Cela garantit un accès Internet fluide et ininterrompu. Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "LAN"

    La page LAN vous permet de gérer et de configurer les paramètres du réseau local de votre routeur. Les principales fonctions disponibles sur cette page sont les suivantes :

    * Router IP Address : modifiez l'adresse IP du routeur pour l'adapter à votre configuration réseau.
    * Netmask : définissez le masque de sous-réseau de votre réseau, qui détermine la taille du réseau et la plage d'adresses IP.
    * DHCP : activez ou configurez le protocole Dynamic Host Configuration Protocol, qui attribue automatiquement des adresses IP aux appareils de votre réseau.
    * Address Reservation : réservez des adresses IP spécifiques pour certains appareils afin qu'ils reçoivent toujours la même adresse IP du serveur DHCP.

    Consultez [LAN](../../interface_guide/lan.md) pour plus de détails.

<br>

=== "DNS"

    La page DNS propose des options permettant de personnaliser les paramètres Domain Name System de votre routeur afin d'améliorer à la fois la sécurité et les performances. Les principales fonctions disponibles sur cette page sont les suivantes :

    * Encrypted DNS : configurez un DNS chiffré pour empêcher la surveillance ou la falsification de vos données de navigation et garantir la confidentialité.
    * Manual DNS : définissez manuellement les serveurs DNS de votre choix pour mieux contrôler les requêtes DNS et, potentiellement, accélérer leur résolution.
    * DNS Proxy : activez le proxy DNS afin d'acheminer les requêtes DNS de vos appareils via un serveur DNS spécifié, ce qui ajoute une couche de contrôle supplémentaire sur le trafic DNS.

    Ces paramètres vous permettent d'optimiser les performances et la sécurité DNS de votre réseau selon vos besoins. Consultez [DNS](../../interface_guide/dns.md) pour plus de détails.

=== "Network Mode"

    La page Network Mode vous permet de configurer votre routeur pour qu'il fonctionne selon différents modes, afin de répondre à divers besoins réseau. Les modes disponibles sont les suivants :

    * Router : fonctionne comme un routeur standard, en gérant le trafic entre votre réseau local et Internet et en fournissant des fonctions telles que NAT, le pare-feu et DHCP.
    * Access Point : fonctionne comme un point d'accès, en étendant votre réseau filaire existant grâce à une connectivité sans fil sans assurer de routage du trafic.
    * Extender : fonctionne comme un répéteur de portée, en renforçant le signal de votre réseau sans fil existant pour couvrir une zone plus large et éliminer les zones mortes.
    * WDS (Wireless Distribution System) : similaire à Extender ; choisissez WDS si votre routeur principal prend en charge le mode WDS.

    Consultez [Network Mode](../../interface_guide/network_mode.md) pour plus de détails.

=== "IPv6"

    La page IPv6 vous permet de configurer les paramètres IPv6 de votre réseau afin de prendre en charge le protocole Internet le plus récent. Sur cette page, vous pouvez activer IPv6 et sélectionner l'un des quatre modes proposés selon vos besoins réseau :

    * Native : obtient une adresse IPv6 directement auprès de votre FAI pour une connectivité IPv6 native simple et efficace.
    * Passthrough : laisse le trafic IPv6 traverser le routeur vers les appareils de votre réseau, ce qui assure un pont réseau sans que le routeur gère lui-même le routage IPv6.
    * NAT6 : utilise la traduction d'adresses réseau pour IPv6 (NAT6) afin de traduire les adresses IPv6 internes et externes, de manière similaire au fonctionnement du NAT pour IPv4.
    * Static IPv6 : permet de configurer manuellement une adresse IPv6 statique pour votre routeur afin de garantir une adresse fixe pour une connectivité stable et une gestion plus simple des services réseau.

    Ces modes offrent des options de configuration IPv6 flexibles adaptées à différents environnements réseau. Consultez [IPv6](../../interface_guide/ipv6.md) pour plus de détails.

<br>

=== "MAC Address"

    La page MAC Address vous permet d'afficher et de gérer les adresses Media Access Control (MAC) associées à votre routeur. Les principales fonctions disponibles sur cette page sont les suivantes :

    * Factory Default : affiche les adresses MAC par défaut du routeur pour les modes Ethernet et Repeater, afin de fournir une référence aux paramètres matériels d'origine.
    * Clone : clone l'adresse MAC d'un appareil client spécifique. Cette fonction est particulièrement utile lorsque l'accès au réseau est limité à certains appareils.
    * Manual : permet de définir manuellement une adresse MAC personnalisée pour votre routeur. Vous pouvez également utiliser le bouton Random pour générer une adresse MAC aléatoire, ce qui offre davantage de souplesse et de confidentialité.

    Ces fonctions vous permettent de gérer efficacement les adresses MAC de votre routeur afin d'assurer la compatibilité et la flexibilité dans différents environnements réseau. Consultez [MAC Address](../../interface_guide/mac_address.md) pour plus de détails.

=== "Drop-in Gateway"

    Drop-in Gateway étend les fonctionnalités de votre routeur principal avec des fonctions qu'il ne propose peut-être pas, notamment AdGuard Home, le DNS chiffré et le VPN. Consultez [Drop-in Gateway](../../interface_guide/drop-in_gateway.md) pour plus de détails.

=== "IGMP Snooping"

    La page IGMP Snooping vous permet de configurer des paramètres qui optimisent la gestion du trafic multicast au sein de votre réseau. IGMP Snooping écoute et extrait les informations des paquets du protocole IGMP, puis établit et maintient des tables de transfert multicast de couche 2. Cela garantit que les données des groupes multicast ne sont transmises qu'aux hôtes ayant rejoint le groupe, évitant ainsi que du trafic multicast non désiré n'atteigne les autres hôtes.

    Ces paramètres contribuent à optimiser les performances et l'efficacité du réseau, en particulier dans les environnements comportant un trafic multicast important, comme le streaming vidéo ou les jeux en ligne. Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Overview"

    La page Overview fournit une vue d'ensemble complète de l'état actuel de votre routeur et de ses indicateurs de performance. Sur cette page, vous pouvez consulter :

    * CPU Average Load : surveillez la charge moyenne du CPU du routeur pour évaluer les performances et identifier d'éventuels goulots d'étranglement.
    * Memory Usage : vérifiez la quantité de mémoire utilisée afin de mieux gérer les ressources.
    * Flash Usage : consultez l'utilisation du stockage flash du routeur afin de vous assurer qu'il reste suffisamment d'espace pour le firmware et les données de configuration.
    * LED Control : activez ou désactivez les voyants LED du routeur pour personnaliser les indicateurs visuels de l'appareil.
    * System Info : accédez à des informations détaillées sur le système de votre routeur, notamment la version du firmware, l'uptime et l'état du réseau.
    
    Ces fonctions fournissent des informations et des contrôles essentiels pour vous aider à gérer et surveiller efficacement le fonctionnement de votre routeur. Consultez [Overview](../../interface_guide/system_overview.md) pour plus de détails.

=== "Upgrade"

    La page Upgrade permet de mettre à jour le firmware de votre routeur vers la dernière version afin d'améliorer les performances, la sécurité et les fonctionnalités. Cette page propose deux options de mise à niveau :

    * Online Upgrade : recherche automatiquement la dernière version du firmware sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Local Upgrade : permet de téléverser manuellement un fichier de firmware depuis votre ordinateur pour mettre à jour le routeur, ce qui vous donne le contrôle sur la version installée et le moment de l'opération.

    Ces options vous permettent de maintenir votre routeur à jour avec les dernières améliorations et corrections. Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

=== "Scheduled Tasks"

    La page Scheduled Tasks vous permet d'automatiser diverses fonctions du routeur selon un calendrier prédéfini, pour plus de confort et d'efficacité. Les principales fonctions de cette page sont les suivantes :

    * LED Display Schedule : définissez un calendrier pour allumer ou éteindre automatiquement les voyants LED du routeur afin de réduire la pollution lumineuse à certaines heures.
    * Schedule Reboot : configurez le redémarrage automatique du routeur à intervalles définis afin de maintenir des performances et une stabilité optimales.
    * 2.4GHz Wi-Fi Status Schedule : définissez un calendrier pour contrôler la bande Wi‑Fi 2.4GHz, afin de mieux gérer la disponibilité du réseau et la consommation d'énergie.
    
    Ces options de planification vous offrent un meilleur contrôle sur le fonctionnement du routeur afin qu'il réponde à vos besoins et préférences spécifiques. Consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) pour plus de détails.

<br>

=== "Admin Password"

    La page Admin Password vous permet de définir ou de modifier le mot de passe de l'interface d'administration du routeur, afin que seuls les utilisateurs autorisés puissent accéder aux paramètres du routeur et les modifier. Ce mot de passe est essentiel pour préserver la sécurité et l'intégrité de votre réseau et pour empêcher les accès non autorisés ainsi que les changements de configuration indésirables. Consultez [Admin Password](../../interface_guide/admin_password.md) pour plus de détails.

=== "Time Zone"

    La page Time Zone vous permet de définir le fuseau horaire correct pour votre routeur, afin que toutes les tâches planifiées, tous les journaux et tous les événements système soient horodatés avec précision selon votre heure locale. Ce réglage est essentiel pour conserver des enregistrements précis et pour garantir le bon fonctionnement des configurations basées sur l'heure. Consultez [Time Zone](../../interface_guide/time_zone.md) pour plus de détails.

=== "Toggle Button Settings"

    La page Toggle Button Settings vous permet de configurer le bouton physique à bascule de votre routeur afin de lui attribuer des fonctions spécifiques pour un accès et un contrôle rapides. Cette fonction offre des raccourcis pratiques pour les tâches et réglages courants, améliorant ainsi l'expérience utilisateur et simplifiant la gestion du routeur. Consultez [Toggle Button Settings](../../interface_guide/toggle_button_settings.md) pour plus de détails.

<br>

=== "Log"

    La page Log donne accès à différents journaux qui enregistrent les activités et événements du routeur, ce qui facilite le dépannage et le suivi des performances. Cette page comprend :

    * System Log : journaux détaillés des événements et activités au niveau système.
    * Kernel Log : journaux liés au fonctionnement et aux événements du noyau.
    * Crash Log : enregistrements des plantages et erreurs système, utiles pour diagnostiquer les problèmes critiques.
    * Cloud Log : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Nginx Log : journaux du serveur web Nginx, s'il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.
    
    En outre, cette page propose un bouton Export Log, qui vous permet d'exporter tous les journaux collectés pour une analyse par le support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle. Consultez [Log](../../interface_guide/log.md) pour plus de détails.

=== "Reset Firmware"

    La page Reset Firmware vous permet de réinitialiser la version actuelle du firmware de votre routeur à ses paramètres par défaut, en effaçant toutes les configurations personnalisées. Cette opération restaure les paramètres par défaut de la version du firmware actuellement installée. Cela peut être utile pour résoudre des problèmes persistants ou repartir d'une configuration propre du firmware actuel. Consultez [Reset Firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Advanced Settings"

    La page Advanced Settings donne accès aux options de configuration avancée via l'interface OpenWrt LuCI, permettant aux utilisateurs expérimentés d'ajuster avec précision les paramètres et fonctionnalités du routeur au-delà des options de l'interface de base. Cela inclut des configurations réseau détaillées, des réglages de pare-feu et d'autres personnalisations système avancées. Consultez [Advanced Settings](../../interface_guide/advanced_settings.md) pour plus de détails.
