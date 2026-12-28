# Guide d'utilisation de Mango 2 (GL-MG1300) {#mango-2-gl-mg1300-user-guide}

## Aperçu du produit {#product-overview}

Mango 2 (GL-MG1300) est le premier mini-routeur de voyage Wi-Fi 5 double bande de GL.iNet, doté d'un design ultrafin et portable. Il offre des débits théoriques de 400 Mbit/s (2,4 GHz) et 866 Mbit/s (5 GHz), avec une configuration MIMO 2×2. OpenVPN et WireGuard sont préinstallés ; le routeur prend en charge plus de 30 services VPN permettant de chiffrer le trafic réseau lorsque le client VPN est activé, et permet la gestion à distance via GoodCloud, conciliant ainsi performances, praticité et sécurité.

![mg1300 illustration](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/mg1300_overview.jpg){class="glboxshadow"}

## Contenu du colis {#package-contents}

- 1 x Mango 2 (GL-MG1300)
- 1 x Manuel d'utilisation
- 1 x Câble d'alimentation USB-C vers USB-C
- 1 x Carte de remerciement

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/product_info/unboxing.png){class="glboxshadow"}

Regardez ci-dessous la vidéo de déballage de Mango 2.

<iframe width="560" height="315" src="https://www.youtube.com/embed/xwHgLdWPwPc" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Comment configurer Mango 2 {#how-to-set-up-mango-2}

Regardez cette vidéo de configuration ou suivez les étapes ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/-dct81JynMY" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. Mise sous tension {#1-power-on}

Branchez le câble d'alimentation USB Type-C sur le port d'alimentation du routeur. Connectez l'autre extrémité à un adaptateur secteur 5 V/2 A (non fourni), puis branchez-le sur une prise électrique.

### 2. Connecter un appareil {#2-connect-device}

Connectez un appareil (par exemple, un ordinateur, un ordinateur portable ou un smartphone) au routeur via Wi-Fi ou Ethernet.

- Ethernet

    Connectez votre appareil au port LAN du routeur à l'aide d'un câble Ethernet.

- Wi-Fi

    Sur votre appareil, accédez à Settings -> WLAN, recherchez le nom du réseau Wi-Fi du routeur dans la liste des réseaux disponibles et saisissez le mot de passe. Le nom et le mot de passe par défaut figurent sur l'étiquette sous le routeur.

### 3. Se connecter au panneau d'administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web, saisissez `192.168.8.1` dans la barre d'adresse et connectez-vous. Choisissez votre langue, définissez le mot de passe administrateur, puis cliquez sur **Apply**.

Si vous modifiez les informations Wi-Fi, reconnectez ensuite votre appareil au réseau Wi-Fi du routeur avec les nouveaux identifiants.

### 4. Configuration de la connexion Internet {#4-internet-setup}

**Remarque :** Les instructions suivantes concernent les utilisateurs qui configurent le routeur depuis le GL.iNet Web Admin Panel. Si vous préférez l'application GL.iNet, [téléchargez-la](https://www.gl-inet.com/app/){target="_blank"} et suivez les instructions à l'écran.

Configurez Mango 2 avec l'une des méthodes de connexion Internet prises en charge : Ethernet, Repeater, Tethering ou Cellular. Pour utiliser [Multi-WAN](../../interface_guide/multi-wan.md), configurez plusieurs connexions Internet.

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_ethernet.png){class="glboxshadow"}

    Connectez le port WAN du Mango 2 à un appareil en amont (par ex. un modem) à l'aide d'un câble Ethernet.

    Une fois la connexion à Internet établie avec succès, un point vert apparaîtra dans la section Ethernet de la page INTERNET.

    Veuillez consulter [Connexion à Internet via un câble Ethernet](../../interface_guide/internet_ethernet.md) pour des instructions détaillées.

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_repeater.png){class="glboxshadow"}

    1. Sur la page INTERNET du panneau d'administration web, repérez la section Repeater et cliquez sur **Connect**.
    2. Sélectionnez un réseau Wi-Fi parmi les réseaux disponibles.
    3. Saisissez le mot de passe, puis cliquez sur **Apply**.

    Une fois la connexion à Internet établie avec succès, un point vert apparaîtra dans la section Repeater de la page INTERNET.

    Veuillez consulter [Connexion à Internet via un réseau Wi‑Fi existant](../../interface_guide/internet_repeater.md) pour des instructions détaillées.

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_tethering.png){class="glboxshadow"}

    1. Connectez votre appareil mobile (par ex. un smartphone ou un dongle USB) au port USB du Mango 2 à l'aide d'un câble USB.
    2. Sur votre appareil mobile, accédez à Settings et activez **USB Tethering** ou **Personal Hotspot**. Sur un iPhone, appuyez sur **Trust This Device** si vous y êtes invité.
    3. Sur la page INTERNET du panneau d'administration web, cliquez sur **Connect** dans la section Tethering.

    Une fois la connexion à Internet établie avec succès, un point vert apparaîtra dans la section Tethering de la page INTERNET.

    Veuillez consulter [Connexion à Internet via le partage de connexion USB](../../interface_guide/internet_tethering.md) pour des instructions détaillées.

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-mg1300/internet/mg1300_cellular.png){class="glboxshadow"}

    Avec Mango 2, vous pouvez connecter directement un modem USB-C ou utiliser un adaptateur USB-C vers USB-A pour connecter un modem USB-A.

    Branchez un modem USB cellulaire sur le port USB du Mango 2. Cela permet de partager la connexion Internet d'un modem USB avec tous les appareils connectés.

    Une fois la connexion à Internet établie avec succès, un point vert apparaîtra dans la section Cellular de la page INTERNET.

    Veuillez consulter [Connexion à Internet via un réseau cellulaire](../../interface_guide/internet_cellular.md) pour des instructions détaillées.

---

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web de Mango 2.

## Internet {#internet}

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de votre routeur, elle permet également de configurer jusqu’à quatre méthodes d’accès à Internet : Ethernet, Repeater, Tethering et Cellular. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Consultez [Internet](../../interface_guide/internet.md) pour plus de détails.

## DNS {#dns}

Dans la partie gauche du panneau d’administration web, allez dans **DNS**.

Les paramètres DNS de votre routeur déterminent la traduction des noms de domaine en adresses IP. Cette page vous permet d’utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou d’en définir d’autres. Vous pouvez également configurer les options DNS et modifier les règles d’hôtes statiques. Consultez [DNS](../../interface_guide/dns_v4.11.md) pour plus de détails.

## Réseau sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless permet de configurer les réseaux Wi-Fi de Mango 2, notamment Main Network, Guest Network et IoT Network. Chaque réseau prend en charge les bandes 2.4 GHz et 5 GHz, que vous pouvez configurer séparément. Consultez [Réseau sans fil](../../interface_guide/wireless.md) pour plus de détails.

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche des informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et d'envoi, le trafic total, et permet également de bloquer le client ou d'effectuer d'autres actions. Consultez [Clients](../../interface_guide/clients.md) pour plus de détails.

## Services Cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account permet de connecter et de gérer vos appareils et services Cloud. Vous pouvez accéder facilement à GoodCloud et à la glinet App afin de gérer votre réseau de façon sécurisée et pratique, où que vous soyez et à tout moment. Consultez [GL.iNet Account](../../interface_guide/glinet_account.md) pour plus de détails.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} permet d'accéder à distance aux routeurs GL.iNet et de les gérer facilement. Consultez [GoodCloud](../../interface_guide/cloud.md) pour plus de détails.

=== "GoodPAS"

    GoodPAS est une fonctionnalité réseau conçue pour faciliter l’accès à distance et la gestion des appareils. Elle utilise le protocole AmneziaWG avec obfuscation du trafic pour réduire les risques de détection et d’interception des connexions VPN. GoodPAS permet d’établir des connexions sécurisées entre un Main Node et un ou plusieurs Client Nodes. Mango 2 peut agir comme Client Node et se connecter à un Main Node. Si vous configurez un Main Node sur votre réseau domestique, les appareils connectés à Mango 2 peuvent accéder à distance à ce réseau et y acheminer leur trafic Internet. Consultez [GoodPAS](../../interface_guide/goodpas_4.11.md) pour plus de détails.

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

    OpenVPN est un protocole VPN open source qui utilise des techniques de réseau privé virtuel pour établir des connexions sécurisées de site à site ou de point à point.

    Mango 2 et les autres routeurs GL.iNet prennent en charge OpenVPN et peuvent être configurés comme serveurs OpenVPN. Pour plus d’informations, consultez [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® est un VPN simple, rapide et moderne qui utilise des techniques cryptographiques de pointe. Il vise à être plus rapide, plus simple, plus léger et plus utile qu’IPSec, sans sa complexité.

    Mango 2 et les autres routeurs GL.iNet prennent en charge WireGuard et peuvent être configurés comme serveurs WireGuard. Pour plus d’informations, consultez [WireGuard Server](../../interface_guide/wireguard_server.md).

## Réseau {#network}

Dans la partie gauche du panneau d’administration web, allez dans **NETWORK**.

=== "Multi-WAN"

    Multi-WAN est une fonctionnalité réseau qui permet de configurer le routeur avec plusieurs connexions Internet simultanées (par ex. cellular, repeater et ethernet). Si votre connexion Internet actuelle tombe en panne, le routeur bascule automatiquement vers une autre connexion. Cela garantit un accès Internet fluide et ininterrompu. Consultez [Multi-WAN](../../interface_guide/multi-wan.md) pour plus de détails.

=== "LAN"

    Cette page permet de configurer et de gérer de manière centralisée **Main Network**, **Guest Network**, **IoT Network** et les **VLAN Networks** personnalisés. Vous pouvez créer et gérer plusieurs sous-réseaux afin d’isoler différents types d’appareils ou de trafic. Consultez [LAN](../../interface_guide/lan_4.11.md) pour plus de détails.

=== "Ethernet Port"

    La page Ethernet Port permet de consulter l’état de connexion de chaque port, de gérer le rôle des ports Ethernet (WAN/LAN) et d’afficher des détails comme l’adresse MAC et la vitesse négociée. Vous pouvez également affecter des ports physiques aux sous-réseaux que vous avez créés. Consultez [Port Ethernet](../../interface_guide/ethernet_port_v4.10.md) pour plus de détails.

<br>

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet conçue pour remplacer IPv4. Elle offre un espace d'adressage bien plus vaste, permettant un nombre quasiment illimité d'adresses IP uniques, ce qui est essentiel pour prendre en charge le nombre croissant d'appareils connectés à Internet. Consultez [IPv6](../../interface_guide/ipv6.md) pour plus de détails.

=== "IGMP Snooping"

    L'IGMP snooping est une technique d'optimisation réseau utilisée sur les commutateurs Ethernet pour gérer et contrôler le trafic multicast. Consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md) pour plus de détails.

=== "Network Mode"

    La page Network Mode permet de configurer le rôle opérationnel du routeur pour répondre à différents besoins de déploiement réseau. Vous pouvez choisir parmi plusieurs modes, de la couverture Wi-Fi domestique aux réseaux multi-liens d'entreprise ; chaque mode active ou désactive des fonctions précises du routeur afin d'optimiser les performances. Consultez [Network Mode](../../interface_guide/network_mode.md) pour plus de détails.

=== "Network Acceleration"

    L'accélération réseau peut réduire la charge du CPU et accélérer le transfert des paquets réseau. Consultez [Accélération réseau](../../interface_guide/network_acceleration.md) pour plus de détails.

## Contrôle des flux {#flow-control}

Dans la partie gauche du panneau d’administration web, allez dans **FLOW CONTROL**. Vous pouvez y activer Parental Control.

Cette fonction permet de définir les heures de blocage d’Internet sur les appareils couramment utilisés par votre enfant, par exemple ses smartphones et tablettes. Vous pouvez aussi bloquer les applications et sites web inappropriés afin de préserver la qualité de son sommeil et son environnement en ligne. Consultez [Parental Control](../../interface_guide/parental_control_v4.9.md) pour plus de détails.

## Sécurité {#security}

Dans la partie gauche du panneau d’administration web, allez dans **SECURITY**.

=== "Port Forwarding"

    La redirection de port permet à des serveurs et appareils distants sur Internet d'accéder à des appareils situés sur un réseau privé. Consultez [Redirection de ports](../../interface_guide/port_forwarding.md) pour plus de détails.

=== "Admin Access"

    Admin Access permet de configurer divers paramètres de sécurité destinés à protéger le réseau et le routeur contre les accès non autorisés. Consultez [Admin Access](../../interface_guide/admin_access.md) pour plus de détails.

=== "NAT Mode"

    La page NAT Mode permet d'activer ou de désactiver les fonctionnalités Full Cone NAT et SIP ALG (Application Layer Gateway). Consultez [NAT Mode](../../interface_guide/nat_settings.md) pour plus de détails.

## Applications {#applications}

Dans la partie gauche du panneau d’administration web, allez dans **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in est un composant logiciel qui ajoute des fonctionnalités spécifiques à un programme existant, permettant ainsi de le personnaliser et d'en étendre les capacités. Consultez [Plug-ins](../../interface_guide/plugins.md) pour plus de détails.

=== "DNS dynamique"

    Le DNS dynamique (DDNS) détecte et met à jour automatiquement en temps réel l'adresse IP associée à un domaine. Il associe un nom de domaine à l'adresse IP publique dynamique de votre routeur, ce qui vous permet d'accéder à votre réseau à distance sans adresse IP statique. Consultez [DNS dynamique](../../interface_guide/ddns.md) pour plus de détails.

=== "Stockage réseau"

    Le stockage réseau désigne une solution centralisée de stockage de données qui permet à plusieurs utilisateurs et appareils d'accéder à des fichiers et de les partager via un réseau. Consultez [Stockage réseau](../../interface_guide/network_storage.md) pour plus de détails.

=== "Tailscale"

    Tailscale est un service VPN qui vous permet d'accéder à vos appareils et applications partout. Consultez [Tailscale](../../interface_guide/tailscale.md) pour plus de détails.

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Aperçu"

    La page Overview fournit une vue d'ensemble complète de l'état actuel du routeur et de ses performances. Sur cette page, vous pouvez voir :

    * Charge moyenne du CPU : surveillez la charge moyenne du CPU du routeur afin d'évaluer les performances et d'identifier d'éventuels goulots d'étranglement.
    * Utilisation de la mémoire : vérifiez la quantité de mémoire utilisée sur le routeur afin de mieux gérer les ressources.
    * Contrôle des LED : activez ou désactivez les voyants LED du routeur pour personnaliser ses indicateurs visuels.
    * Flash : consultez l'utilisation de la mémoire flash du routeur afin de vérifier qu'il reste suffisamment d'espace pour le firmware et les données de configuration.
    * Informations sur l'appareil : accédez à des informations détaillées sur le système du routeur, notamment la durée de fonctionnement, le nom d'hôte, le modèle, l'architecture, la version d'OpenWrt, la version du noyau, l'ID de l'appareil, l'adresse MAC et le numéro de série.
    * Stockage externe : vérifiez l'état des périphériques de stockage externes connectés au routeur, comme les clés USB ou les cartes TF.

    Ces fonctionnalités offrent des informations et des contrôles essentiels pour vous aider à gérer et surveiller efficacement le fonctionnement du routeur. Consultez [Overview](../../interface_guide/system_overview.md) pour plus de détails.

=== "Admin Password"

    La page Admin Password permet de définir ou de modifier le mot de passe de l'interface d'administration du routeur. Le mot de passe administrateur doit respecter les exigences suivantes :

    * 10 caractères minimum et 63 caractères maximum.
    * Les lettres (sensibles à la casse), les chiffres et les symboles `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ `` sont autorisés.
    * Au moins deux types parmi les majuscules, les minuscules, les chiffres et les symboles sont requis.

    Consultez [Admin Password](../../interface_guide/admin_password.md) pour plus de détails.

=== "Mise à niveau"

    La page Upgrade sert à mettre à jour le firmware du routeur vers la dernière version, afin d'améliorer les performances, la sécurité et d'ajouter de nouvelles fonctionnalités. Cette page propose deux options de mise à jour :

    * Firmware Online Upgrade : recherche automatiquement la dernière version du firmware sur le serveur du fabricant. Vous pouvez l'installer si elle est disponible en ligne.
    * Firmware Local Upgrade : permet de téléverser manuellement un fichier firmware depuis votre ordinateur pour mettre à jour le routeur, ce qui vous laisse le contrôle sur la version et le moment de la mise à jour.

    Ces options vous permettent de maintenir le routeur à jour avec les dernières améliorations et correctifs. Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

<br>

=== "Tâches planifiées"

    La page Scheduled Tasks permet d'automatiser différentes fonctions du routeur selon un planning prédéfini, afin d'améliorer le confort d'utilisation et l'efficacité. Les principales fonctionnalités de cette page incluent :

    * Contrôle des LED : activez ou désactivez les voyants LED du routeur pour personnaliser ses indicateurs visuels.
    * Redémarrage planifié : configurez le routeur pour redémarrer automatiquement à des intervalles définis, afin de préserver des performances et une stabilité optimales.
    * Planification de l'état du Wi-Fi : définissez un calendrier pour contrôler les bandes Wi-Fi 5GHz / 2.4GHz, afin de mieux gérer la disponibilité du réseau et la consommation d'énergie.

    Ces options de planification vous offrent un meilleur contrôle sur le fonctionnement du routeur, afin qu'il réponde à vos besoins et préférences spécifiques. Consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md) pour plus de détails.

=== "Fuseau horaire"

    La page Time Zone permet de définir le fuseau horaire correct pour le routeur, afin que toutes les tâches planifiées, tous les journaux et tous les événements système soient horodatés avec précision selon votre heure locale. Ce paramètre est essentiel pour conserver des enregistrements exacts et pour assurer l'exécution correcte des configurations basées sur le temps. Consultez [Time Zone](../../interface_guide/time_zone.md) pour plus de détails.

=== "Paramètres du bouton à bascule"

    La page Paramètres du bouton à bascule vous permet de configurer le bouton physique du routeur et de lui attribuer des fonctions spécifiques pour un accès et un contrôle rapides. Cette fonctionnalité offre des raccourcis pratiques pour les tâches et réglages courants, améliorant l'expérience utilisateur et simplifiant la gestion du routeur. Consultez [Paramètres du bouton à bascule](../../interface_guide/toggle_button_settings.md) pour plus de détails.

---

=== "Réinitialiser le firmware"

    La page Reset Firmware permet de réinitialiser la version actuelle du firmware du routeur à ses paramètres par défaut, en effaçant toutes les configurations personnalisées. Ce processus restaure les paramètres par défaut de la version actuellement installée du firmware. Cela peut être utile pour résoudre des problèmes persistants ou repartir d'une configuration propre avec les paramètres par défaut du firmware actuel. Consultez [Reset Firmware](../../interface_guide/reset_firmware.md) pour plus de détails.

=== "Journal"

    La page Log donne accès à différents journaux qui enregistrent les activités et événements du routeur, ce qui facilite le dépannage et la surveillance des performances. Cette page comprend :

    * Journal système : journaux détaillés des événements et activités au niveau système.
    * Journal du noyau : journaux liés aux opérations et événements du noyau.
    * Journal des plantages : enregistrements des plantages et erreurs système, utiles pour diagnostiquer les problèmes critiques.
    * Journal cloud : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Journal Nginx : journaux du serveur web Nginx, s'il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.

    En outre, cette page propose un bouton Export Log, qui permet d'exporter tous les journaux collectés pour analyse par le support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle. Consultez [Log](../../interface_guide/log.md) pour plus de détails.

=== "Paramètres avancés"

    La page Advanced Settings donne accès à des options de configuration avancées via l'interface OpenWrt LuCI, ce qui permet aux utilisateurs expérimentés d'ajuster finement les paramètres et fonctionnalités du routeur au-delà des options de base de l'interface. Cela inclut des configurations réseau détaillées, des paramètres de pare-feu et d'autres personnalisations système avancées. Consultez [Advanced Settings](../../interface_guide/advanced_settings.md) pour plus de détails.

## Déclaration de conformité {#declaration-of-conformity}

Par la présente, GL TECHNOLOGIES (HONG KONG) LIMITED déclare que le type d’équipement radio [Mini routeur de voyage bi‑bande, GL‑MG1300] est conforme aux exigences essentielles et aux autres dispositions pertinentes de la directive 2014/53/UE. Le texte intégral de la déclaration de conformité UE est disponible à l’adresse Internet suivante: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.
