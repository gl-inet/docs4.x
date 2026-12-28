# Guide utilisateur HaLowLink 2 {#halowlink-2-user-guide}

## Présentation du produit {#product-overview}

HaLowLink 2 est un routeur Wi-Fi HaLow longue portée conçu pour la connectivité IoT dans les maisons, exploitations agricoles, entrepôts et bâtiments isolés. Basé sur IEEE 802.11ah, le Wi-Fi HaLow fonctionne dans la bande inférieure à 1 GHz pour offrir une portée plus grande et une meilleure pénétration à travers les murs et autres obstacles que le Wi-Fi classique à plus haute fréquence. HaLowLink 2 associe le Wi-Fi HaLow au Wi-Fi 2.4 GHz et à la connectivité Ethernet WAN/LAN. Utilisez-le pour connecter des appareils compatibles HaLow ou associez deux unités pour étendre votre réseau à des appareils Wi-Fi classiques et filaires sur un site distant.

![Présentation du HaLowLink 2](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## Configurer HaLowLink 2 {#how-to-set-up-halowlink-2}

### 1. Installer l’antenne {#1-install-the-antenna}

1. Fixez l’antenne HaLow au connecteur d’antenne du routeur.
2. Placez le routeur dans son support et maintenez l’antenne à la verticale.
3. Allumez le routeur à l’aide d’un adaptateur secteur 5V/2A et attendez son démarrage.

![Installation de l’antenne](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. Connecter votre appareil {#2-connect-your-device}

Connectez votre appareil, par exemple un ordinateur ou un smartphone, au HaLowLink 2 que vous configurez à l’aide de l’une des méthodes ci-dessous.

- **Ethernet :** connectez votre appareil au port **LAN** du routeur à l’aide d’un câble Ethernet.
- **Wi-Fi :** sur votre appareil, ouvrez Settings -> WLAN et recherchez le nom du réseau Wi-Fi HaLowLink 2 (**SSID**) dans la liste des réseaux disponibles. Saisissez la **Wi-Fi Key** pour vous y connecter. Le nom et le mot de passe par défaut du réseau figurent sur l’étiquette située sous le HaLowLink 2.

!!! Tip

    Les téléphones et ordinateurs portables classiques se connectent au HaLowLink 2 via son Wi-Fi 2.4 GHz ou son port LAN. Pour vous connecter à son réseau Wi-Fi HaLow inférieur à 1 GHz, un appareil compatible HaLow est nécessaire.

### 3. Se connecter au panneau d’administration web {#3-log-in-to-web-admin-panel}

Ouvrez un navigateur web sur votre appareil connecté et saisissez [http://192.168.8.1](http://192.168.8.1) dans la barre d’adresse. Suivez les instructions à l’écran pour définir un mot de passe administrateur, configurer vos réseaux Wi-Fi et terminer la configuration initiale.

![Connexion web : mot de passe](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>(Définir le mot de passe administrateur)</small>

![Connexion web : réseaux Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>(Configurer les réseaux Wi-Fi)</small>

### 4. Configurer l’accès Internet du routeur {#4-router-internet-setup}

Connectez votre routeur HaLowLink 2 à Internet via Ethernet ou Repeater. Si vous souhaitez utiliser Multi-WAN pour le basculement ou la répartition de charge Internet, configurez à la fois les connexions Ethernet et Repeater.

=== "Ethernet"

    1. Connectez le port **WAN** du HaLowLink 2 à un modem ou à un routeur en amont à l’aide d’un câble Ethernet.
    2. Si la connexion est active, le voyant d’état du HaLowLink 2 devient vert fixe.
    3. Connectez-vous au panneau d’administration web du HaLowLink 2 et ouvrez **INTERNET** -> section **Ethernet**. Si la connexion est active, les détails Ethernet, comme l’adresse IP et la passerelle, s’affichent ici.

=== "Repeater"

    1. Connectez-vous au panneau d’administration web du HaLowLink 2 et ouvrez **INTERNET** -> section **Repeater**.
    2. Cliquez sur **Connect** et recherchez les réseaux Wi-Fi à proximité.
    3. Sélectionnez le Wi-Fi de votre routeur en amont dans la liste des réseaux disponibles, saisissez le bon mot de passe et connectez-vous.
    4. Si la connexion est active, le voyant d’état du HaLowLink 2 devient vert fixe. Les détails Repeater, comme l’adresse IP et la passerelle, s’affichent sur la page INTERNET.

### 5. Se connecter au HaLowLink 2 {#5-connect-to-halowlink-2}

Connectez votre caméra, capteur, ordinateur ou autre appareil au HaLowLink 2 via un **câble Ethernet**, le **Wi-Fi 2.4 GHz** ou le **Wi-Fi HaLow inférieur à 1 GHz**.

Vérifiez que les appareils connectés peuvent accéder au réseau. Si la liaison HaLow est faible ou instable, rapprochez les appareils et éloignez-les des obstacles volumineux et des armoires métalliques.

*La portée du Wi-Fi HaLow peut atteindre 1 km (0.6 miles), selon les obstacles, les interférences et l’environnement d’installation.*

## Étendre la couverture avec une seule unité {#using-a-single-unit-to-extend-coverage}

Si votre routeur principal actuel ne prend pas en charge le Wi-Fi inférieur à 1 GHz, sa portée peut être insuffisante pour atteindre des appareils IoT éloignés. Ajoutez un routeur HaLowLink 2 pour étendre la couverture sur de longues distances grâce à sa radio HaLow inférieure à 1 GHz, dont la portée peut atteindre 1 km (0.6 miles). Les caméras, capteurs et autres appareils intelligents distants restent ainsi connectés.

![Topologie avec une unité](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

Comme illustré ci-dessus, **HaLowLink 2** `192.168.20.0/24` se connecte au routeur principal en amont **GL-BE9300 Flint 3** `192.168.8.0/24` par câble Ethernet ou Wi-Fi. Pour la liaison Wi-Fi, configurez-le comme répéteur. Les appareils tels que les caméras et les capteurs peuvent ainsi rester connectés au Wi-Fi via la bande 2.4 GHz ou inférieure à 1 GHz, même à grande distance.

## Couvrir une plus grande distance avec deux unités {#using-two-units-for-further-distance}

Si vos caméras, capteurs et autres appareils IoT sont trop éloignés de votre bâtiment principal, vous pouvez déployer deux unités HaLowLink 2. L’unité principale se connecte à Internet par Ethernet. L’unité distante se relie à l’unité principale par une connexion Wi-Fi HaLow longue portée inférieure à 1 GHz, jusqu’à 1 km*, et fournit du Wi-Fi 2.4 GHz sur le site distant.

![Topologie avec deux unités](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*La portée du Wi-Fi HaLow peut atteindre 1 km (0.6 miles), selon les obstacles, les interférences et l’environnement d’installation.*

!!! note "Vérifier les conflits de sous-réseaux"

    Lorsque vous utilisez deux unités HaLowLink 2, assurez-vous que le routeur en amont, s’il existe, l’unité principale HaLowLink 2 et l’unité distante HaLowLink 2 utilisent des sous-réseaux LAN distincts. Si une unité signale un conflit, ouvrez **NETWORK** -> **Subnet** sur cette unité, cliquez sur **Edit** sous **Main Network** et modifiez **Router IP Address** pour utiliser un sous-réseau libre.

    Par exemple, remplacez l’adresse IP par défaut `192.168.8.1` par `192.168.20.1` uniquement si le sous-réseau `192.168.20.0/24` n’est pas déjà utilisé par un autre routeur dans cette installation. Appliquez la modification, reconnectez votre appareil et connectez-vous à la nouvelle adresse. Utilisez cette adresse pour les étapes de configuration suivantes.

## Accès local à une caméra {#local-camera-access}

Cette section décrit comment accéder à une caméra connectée au routeur HaLowLink 2 depuis un NVR ou un PC sur le LAN du routeur principal. Choisissez l’une des méthodes ci-dessous.

![Topologie d’accès à la caméra](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### Avant de commencer {#before-you-begin}

- Connectez-vous au routeur principal et au routeur HaLowLink 2.
- Notez l’adresse IP WAN attribuée au HaLowLink 2 par le routeur principal. Vous pourriez en avoir besoin plus tard dans la configuration.
- Notez l’adresse MAC et l’adresse IP actuelle de la caméra.
- Vérifiez les ports utilisés par la caméra. Le tableau ci-dessous répertorie les ports courants.

    | Port | Protocole | Usage |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | Flux vidéo RTSP |
    | 80 / 8080 | TCP | Contrôle HTTP / ONVIF |
    | 8000 | TCP | Flux propriétaire du fabricant (selon le modèle) |
    | 3702 | UDP | ONVIF WS-Discovery (multidiffusion `239.255.255.250`) |

### Méthode 1. Mode Access Point {#method-1-access-point-mode}

Dans cette configuration, le routeur HaLowLink 2 agit comme un point d’accès dont les fonctions NAT et DHCP sont désactivées. Le routeur principal assure le NAT et sert de serveur DHCP. Tous les appareils connectés au routeur principal ou au HaLowLink 2 reçoivent leur adresse du routeur principal et partagent le même sous-réseau.

**Remarque** : après le passage en mode Access Point, le panneau d’administration web du HaLowLink 2 n’est plus accessible via son adresse IP LAN d’origine. Connectez-vous au routeur en amont pour trouver l’adresse IP qu’il attribue au HaLowLink 2, puis utilisez cette adresse pour accéder au panneau d’administration web de ce dernier. Si vous n’avez pas accès au routeur en amont, maintenez le bouton Reset de votre HaLowLink 2 enfoncé pendant **4 secondes** pour revenir au mode Router par défaut.

Suivez les étapes ci-dessous pour configurer HaLowLink 2 comme point d’accès.

1. Connectez un port LAN du routeur principal au port WAN du HaLowLink 2 à l’aide d’un câble Ethernet. Laissez le port LAN du routeur HaLow déconnecté.

2. Connectez-vous au panneau d’administration web du HaLowLink 2 et ouvrez **NETWORK** -> **Network Mode**. Sélectionnez le mode **Access Point**, puis cliquez sur **Apply**.

3. Connectez-vous au routeur principal et créez une réservation DHCP pour la caméra distante. Attribuez-lui une adresse IP fixe dans le sous-réseau principal, par exemple `192.168.8.100`, afin d’éviter un changement d’adresse IP lors du redémarrage du routeur ou de la caméra.

4. Ajoutez la caméra au NVR, automatiquement par détection ou manuellement à l’aide de son adresse IP.

**Remarque :** cette méthode préserve la détection automatique ONVIF et mDNS, car tous les appareils restent dans le même domaine de diffusion.

### Méthode 2. Double NAT avec redirection de ports {#method-2-double-nat-with-port-forwarding}

Utilisez cette méthode si vous souhaitez conserver le sous-réseau distinct du HaLowLink 2, par exemple pour isoler le trafic de diffusion.

HaLowLink 2 et le routeur principal conservent leurs fonctions NAT et DHCP, ce qui crée un double NAT dans cette configuration réseau.

1. Connectez un port LAN du routeur principal au port WAN du HaLowLink 2 à l’aide d’un câble Ethernet. Laissez le port LAN du routeur HaLow déconnecté.

    Si vous préférez une liaison Wi-Fi entre le routeur principal et HaLowLink 2, configurez HaLowLink 2 comme répéteur.

2. Connectez-vous au panneau d’administration web du HaLowLink 2 et ouvrez **NETWORK** -> **Subnet**. Cliquez sur **Edit** sous **Main Network** et recherchez **Address Reservation**.

3. Créez une réservation DHCP pour la caméra et attribuez-lui une adresse IP fixe, par exemple `192.168.20.100`, afin d’éviter un changement d’adresse IP lors du redémarrage du routeur ou de la caméra.

4. Ouvrez **SECURITY** -> **Port Forwarding**. Créez des règles de redirection pour chaque port nécessaire au NVR.

    Par exemple, redirigez `HaLowLink 2's WAN IP:554` vers `Camera's IP:554`. Répétez l’opération pour les ports HTTP, ONVIF et de flux propriétaires du fabricant. N’exposez pas les ports de la caméra sur Internet.

5. Dans le NVR, ajoutez la caméra manuellement à l’aide de l’adresse redirigée, par exemple `rtsp://HaLowLink 2's WAN IP:554/...`.

### Vérifier la connexion {#verify-connection}

Si vous utilisez la méthode 1, exécutez `ping <camera-ip>` depuis le NVR ou le PC connecté au routeur principal.

Si vous utilisez la méthode 2, testez le port RTSP redirigé depuis le NVR ou le PC connecté au routeur principal, par exemple avec `nc -vz <halowlink2-wan-ip> 554`. Ouvrez l’URL RTSP redirigée dans VLC pour vérifier que le flux est lu.

## Internet {#internet}

Les sections suivantes décrivent chaque menu de la barre de navigation gauche du panneau d’administration web du HaLowLink 2.

Dans la partie gauche du panneau d’administration web, allez dans **INTERNET**.

Cette page affiche l’état de la connexion Internet de votre routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Elle permet également de configurer deux connexions Internet : Ethernet et Repeater. Le Setup Wizard vous guide dans la configuration de l’accès à Internet. Pour plus d’informations, consultez [Internet](../../interface_guide/internet.md).

## Sans fil {#wireless}

Dans la partie gauche du panneau d’administration web, allez dans **WIRELESS**.

La page Wireless permet de configurer différents réseaux Wi-Fi, notamment Main Network, HaLow Network (inférieur à 1 GHz), Guest Network et IoT Network. Les bandes Wi-Fi prises en charge varient selon le modèle. Pour plus d’informations, consultez [Wireless](../../interface_guide/wireless.md).

## Clients {#clients}

Dans la partie gauche du panneau d’administration web, allez dans **CLIENTS**.

La page Clients affiche des informations sur les appareils connectés. Pour chaque client, elle indique le nom, les adresses IP et MAC, les vitesses de téléchargement et d’envoi ainsi que le trafic total. Elle permet également de bloquer le client ou d’effectuer d’autres actions. Pour plus d’informations, consultez [Clients](../../interface_guide/clients.md).

## Services cloud {#cloud-services}

Dans la partie gauche du panneau d’administration web, allez dans **CLOUD SERVICES**.

=== "GL.iNet Account"

    GL.iNet Account permet de connecter et de gérer vos appareils et services cloud. Vous pouvez accéder facilement à GoodCloud et à la glinet App pour une utilisation sécurisée et améliorée. Vous gérez ainsi votre réseau plus facilement, où que vous soyez et à tout moment. Pour plus d’informations, consultez [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"} permet d’accéder à distance aux routeurs GL.iNet et de les gérer facilement. Pour plus d’informations, consultez [GoodCloud](../../interface_guide/cloud.md).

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

    HaLowLink 2 et les autres routeurs GL.iNet prennent en charge OpenVPN et peuvent être configurés comme serveurs OpenVPN. Pour plus d’informations, consultez [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® est un VPN simple, rapide et moderne qui utilise des techniques cryptographiques de pointe. Il vise à être plus rapide, plus simple, plus léger et plus utile qu’IPSec, sans sa complexité.

    HaLowLink 2 et les autres routeurs GL.iNet prennent en charge WireGuard et peuvent être configurés comme serveurs WireGuard. Pour plus d’informations, consultez [WireGuard Server](../../interface_guide/wireguard_server.md).

## Réseau {#network}

Dans la partie gauche du panneau d’administration web, allez dans **NETWORK**.

=== "Multi-WAN"

    Multi-WAN permet de configurer des connexions Internet Ethernet et Repeater. En mode Failover, si la connexion active échoue, le routeur bascule automatiquement vers l’autre connexion disponible. Pour plus d’informations, consultez [Multi-WAN](../../interface_guide/multi-wan.md).

=== "Subnet"

    La page Subnet centralise la configuration et la gestion des réseaux Main Network, Guest Network, IoT Network et des réseaux VLAN personnalisés. Vous pouvez créer et gérer plusieurs sous-réseaux afin d’isoler différents types d’appareils ou de trafic. Pour plus d’informations, consultez [Subnet](../../interface_guide/subnet.md).

=== "Ethernet Port"

    La page Ethernet Port affiche toutes les interfaces du routeur. Vous pouvez consulter l’état de connexion de chaque interface, gérer le rôle des ports Ethernet (WAN ou LAN) et afficher les détails des ports comme l’adresse MAC, la vitesse négociée et l’état actuel de la liaison. Vous pouvez également affecter des interfaces physiques aux sous-réseaux que vous avez créés. Pour plus d’informations, consultez [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "DNS"

    La page DNS permet de définir des serveurs DNS personnalisés, d’activer la protection contre les attaques de rebinding DNS, de remplacer les paramètres DNS de tous les clients et d’autoriser les DNS personnalisés à remplacer les DNS VPN. Vous pouvez utiliser les serveurs DNS obtenus automatiquement auprès des appareils en amont ou définir manuellement des serveurs personnalisés. Pour plus d’informations, consultez [DNS](../../interface_guide/dns.md).

<br>

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet conçue pour remplacer IPv4. Il offre un espace d’adressage beaucoup plus grand, permettant un nombre pratiquement illimité d’adresses IP uniques, ce qui est essentiel pour répondre à la croissance du nombre d’appareils connectés à Internet. Pour plus d’informations, consultez [IPV6](../../interface_guide/ipv6.md).

=== "IGMP Snooping"

    IGMP snooping est une technique d’optimisation réseau utilisée dans les commutateurs Ethernet pour gérer et contrôler le trafic de multidiffusion. Pour plus d’informations, consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Le mode réseau désigne les paramètres qui déterminent la manière dont un appareil se connecte à un réseau et communique avec d’autres appareils. Pour plus d’informations, consultez [Network Mode](../../interface_guide/network_mode.md).

=== "Network Acceleration"

    L’accélération réseau peut réduire la charge du processeur et accélérer le transfert des paquets de trafic. Pour plus d’informations, consultez [Network Acceleration](../../interface_guide/network_acceleration.md).

## Contrôle du trafic {#flow-control}

Dans la partie gauche du panneau d’administration web, allez dans **FLOW CONTROL**. Vous pouvez y activer Parental Control.

Cette fonction permet de définir les heures de blocage d’Internet sur les appareils couramment utilisés par votre enfant, par exemple ses smartphones et tablettes. Vous pouvez aussi bloquer les applications et sites web inappropriés afin de préserver la qualité de son sommeil et son environnement en ligne. Pour plus d’informations, consultez [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Sécurité {#security}

Dans la partie gauche du panneau d’administration web, allez dans **SECURITY**.

=== "Port Forwarding"

    La redirection de ports permet aux serveurs et appareils distants sur Internet d’accéder aux appareils d’un réseau privé. Pour plus d’informations, consultez [Port Forwarding](../../interface_guide/port_forwarding.md).

=== "Admin Access"

    Admin Access permet de configurer différents paramètres de sécurité pour protéger votre réseau et votre routeur contre les accès non autorisés. Cette page comprend les options suivantes :

    * Local Access Control : gérez et restreignez l’accès à l’interface du routeur depuis les appareils de votre réseau local.
    * Remote Access Control : configurez et restreignez l’accès à l’interface du routeur depuis des sites distants via Internet pour renforcer la sécurité contre les menaces externes.
    * Open Ports on Router : contrôlez les ports ouverts sur le routeur pour limiter les vulnérabilités potentielles et les accès non autorisés.

    Consultez [Admin Access](../../interface_guide/admin_access.md) pour plus de détails.

=== "NAT Mode"

    La page NAT Mode permet d’activer ou de désactiver Full Cone NAT et SIP ALG. Pour plus d’informations, consultez [NAT Mode](../../interface_guide/nat_settings.md).

## Applications {#applications}

Dans la partie gauche du panneau d’administration web, allez dans **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in est un composant logiciel qui ajoute des fonctions spécifiques à un programme existant, permettant de personnaliser et d’étendre ses capacités. Pour plus d’informations, consultez [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Dynamic DNS (DDNS) détecte et met à jour automatiquement l’adresse IP associée à un domaine en temps réel. Il associe un nom de domaine à l’adresse IP publique dynamique de votre routeur, ce qui permet d’accéder à distance à votre réseau sans adresse IP fixe. Pour plus d’informations, consultez [Dynamic DNS](../../interface_guide/ddns.md).

## Système {#system}

Dans la partie gauche du panneau d’administration web, allez dans **SYSTEM**.

=== "Overview"

    La page Overview fournit un aperçu complet de l’état actuel et des indicateurs de performance du routeur. Vous pouvez y consulter :

    * CPU Average Load : surveillez la charge moyenne du processeur du routeur pour évaluer ses performances et identifier les goulots d’étranglement potentiels.
    * Memory Usage : vérifiez l’utilisation de la mémoire du routeur pour faciliter la gestion des ressources.
    * LED Control : allumez ou éteignez les voyants du routeur pour personnaliser ses indicateurs visuels.
    * Flash Usage : consultez l’utilisation de la mémoire flash pour vérifier que l’espace est suffisant pour le firmware et les données de configuration.
    * Device Info : accédez aux informations détaillées du système, dont la durée de fonctionnement, le nom d’hôte, le modèle, l’architecture, la version d’OpenWrt, la version du noyau, l’ID de l’appareil, son adresse MAC et son numéro de série.
    * External Storage : vérifiez l’état des supports de stockage externes connectés au routeur, comme les clés USB ou les cartes TF.

    Ces fonctions fournissent les informations et les commandes essentielles pour gérer et surveiller efficacement le fonctionnement du routeur. Pour plus d’informations, consultez [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La page Admin Password permet de gérer le mot de passe de l’interface d’administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres. Pour plus d’informations, consultez [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La page Upgrade permet de mettre à jour le firmware du routeur vers la dernière version pour bénéficier d’améliorations de performance, de sécurité et de nouvelles fonctions. Elle propose deux options :

    * Firmware Online Upgrade : recherchez automatiquement la dernière version du firmware sur le serveur du fabricant. Vous pouvez l’installer si elle est disponible en ligne.
    * Firmware Local Upgrade : importez manuellement un fichier de firmware depuis votre ordinateur pour mettre à jour le routeur en choisissant la version et le moment de la mise à jour.

    Ces options vous permettent de maintenir votre routeur à jour avec les dernières améliorations et corrections. Pour plus d’informations, consultez [Upgrade](../../interface_guide/upgrade.md).

=== "Scheduled Tasks"

    La page Scheduled Tasks permet d’automatiser différentes fonctions du routeur selon un calendrier prédéfini pour simplifier son utilisation et améliorer son efficacité. Ses principales fonctions sont :

    * LED Display Schedule : programmez l’allumage et l’extinction automatiques des voyants du routeur pour réduire la pollution lumineuse à certaines heures.
    * Schedule Reboot : configurez le redémarrage automatique du routeur à intervalles définis pour préserver ses performances et sa stabilité.
    * Wi-Fi Status Schedule : définissez un calendrier de contrôle du Wi-Fi 2.4GHz pour mieux gérer sa disponibilité et sa consommation électrique.

    Ces options de planification vous donnent davantage de contrôle sur le fonctionnement du routeur pour l’adapter à vos besoins et préférences. Pour plus d’informations, consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

<br>

=== "Time Zone"

    La page Time Zone permet de définir le fuseau horaire correct du routeur pour que toutes les tâches planifiées, tous les journaux et tous les événements système soient horodatés selon votre heure locale. Ce réglage est essentiel à l’exactitude des enregistrements et à l’exécution correcte des configurations horaires. Pour plus d’informations, consultez [Time Zone](../../interface_guide/time_zone.md).

=== "Reset Firmware"

    La page Reset Firmware permet de rétablir les paramètres par défaut de la version actuelle du firmware du routeur en effaçant toutes les configurations personnalisées. Ce processus restaure la configuration par défaut de la version installée. Cela peut aider à résoudre des problèmes persistants ou à repartir de la configuration par défaut du firmware actuel. Pour plus d’informations, consultez [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La page Log donne accès aux journaux des activités et événements du routeur pour faciliter le dépannage et le suivi des performances. Elle comprend :

    * System Log : journaux détaillés des événements et activités au niveau du système.
    * Kernel Log : journaux des opérations et événements du noyau.
    * Crash Log : enregistrements des pannes et erreurs système, utiles pour diagnostiquer les problèmes critiques.
    * Cloud Log : journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Nginx Log : journaux du serveur web Nginx, s’il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.

    La page comporte aussi un bouton Export Log pour exporter tous les journaux collectés à des fins d’analyse par le support technique. Cette fonction est utile pour diagnostiquer les problèmes complexes et obtenir une assistance professionnelle. Pour plus d’informations, consultez [Log](../../interface_guide/log.md).

=== "Advanced Settings"

    La page Advanced Settings donne accès aux options de configuration avancées via l’interface OpenWrt LuCI. Les utilisateurs expérimentés peuvent ainsi ajuster les paramètres et fonctions du routeur au-delà des options de l’interface de base. Cela comprend les configurations réseau détaillées, les paramètres du pare-feu et d’autres personnalisations avancées du système. Pour plus d’informations, consultez [Advanced Settings](../../interface_guide/advanced_settings.md).
