# Guide d’utilisation du Velica 7 Mesh Hub (GL-VB7200BE) {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## Présentation du produit {#product-overview}

Le Velica 7 Mesh Hub (GL-VB7200BE) est un routeur Wi-Fi 7 double bande qui sert de routeur principal au système Velica 7 Mesh System. Il offre un débit Wi-Fi cumulé pouvant atteindre 7.2 Gbps et dispose de cinq ports Ethernet 2.5GbE, d’un port USB 3.0 et d’un écran tactile de 1.47 pouce pour consulter l’état du réseau et gérer les paramètres de base du réseau Mesh. Utilisez-le seul ou appairez-le à des nœuds Velica 7 Mesh Node pour étendre la couverture Wi-Fi, avec une liaison filaire ou sans fil selon la configuration de votre logement.

![Interface du GL-VB7200BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## Écran tactile {#touchscreen}

Faites défiler les images horizontalement ou balayez l’écran vers la gauche ou la droite pour découvrir les différentes vues de l’écran tactile.

<div class="gl-touchscreen-gallery" role="region" aria-label="Écrans de l’interface tactile" tabindex="0" markdown="1">

<figure markdown="1">

![Démarrage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>Démarrage</figcaption>
</figure>

<figure markdown="1">

![Langue](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>Sélectionnez votre langue</figcaption>
</figure>

<figure markdown="1">

![Connexion](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Connectez un appareil au Hub par Wi-Fi ou par câble Ethernet pour terminer la configuration initiale.</figcaption>
</figure>

<figure markdown="1">

![Internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>État des quatre connexions Internet</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>Nombre de nœuds connectés à ce Hub. Appuyez sur <strong>Scan Nodes</strong> pour rechercher les nœuds Mesh à proximité.</figcaption>
</figure>

<figure markdown="1">

![Test de débit](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>Lancez le test de débit pour vérifier les débits descendant et montant, le ping et la latence liée à la saturation des mémoires tampons (bufferbloat).</figcaption>
</figure>

<figure markdown="1">

![Qualité du réseau](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Activez Network Quality pour surveiller en temps réel la latence du réseau, le DNS et les pertes de paquets.</figcaption>
</figure>

<figure markdown="1">

![Autres paramètres](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Gérez d’autres paramètres, notamment ceux du Wi-Fi, des clients, du VPN et des ports.</figcaption>
</figure>

<figure markdown="1">

![Verrouillage de l’écran](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>Balayez l’écran du haut vers le bas pour régler la luminosité ou verrouiller l’écran.</figcaption>
</figure>

<figure markdown="1">

![Sortie de veille](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>Par défaut, l’écran de sortie de veille affiche le jour de la semaine, la date et l’heure. Vous pouvez le personnaliser dans le panneau d’administration web.</figcaption>
</figure>

<figure markdown="1">

![Réparation du réseau](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption>Maintenez le bouton <strong>Reset</strong> enfoncé pendant 4 secondes, puis relâchez-le pour réparer le réseau. N’éteignez pas le Hub pendant cette opération.</figcaption>
</figure>

<figure markdown="1">

![Réinitialisation d’usine](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption>Maintenez le bouton <strong>Reset</strong> enfoncé pendant 10 secondes, puis relâchez-le pour rétablir les paramètres d’usine du Hub. N’éteignez pas le Hub pendant la réinitialisation.</figcaption>
</figure>

</div>

## Configuration du Velica 7 Hub {#how-to-set-up-velica-7-hub}

Choisissez les instructions correspondant au produit acheté.

- **Velica 7 Mesh Hub seul.** Consultez la section [Configuration d’un Hub seul](#set-up-a-single-hub).
- **Velica 7 Mesh System.** Consultez la section [Configuration du système Mesh](#set-up-the-mesh-system) pour le kit comprenant un Hub GL-VB7200BE et deux nœuds GL-VB3600BE.

### Configuration d’un Hub seul {#set-up-a-single-hub}

1. Raccordez le Velica 7 Mesh Hub à votre accès Internet, puis allumez-le.

    Si vous utilisez un modem, débranchez son adaptateur secteur et attendez 1 à 2 minutes. Rebranchez-le, puis patientez environ 2 minutes le temps que le modem démarre.

    Reliez le port LAN du modem au port **WAN** par défaut du Hub à l’aide d’un câble Ethernet. Si votre accès Internet passe par une prise Ethernet murale, reliez-la directement au port WAN par défaut du Hub.

    Allumez ensuite le Hub à l’aide de l’adaptateur secteur 12V/3A fourni.

    ![Raccordement au modem et mise sous tension](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. Connectez un appareil (ordinateur de bureau, ordinateur portable ou smartphone, par exemple) au Hub à l’aide de l’une des méthodes suivantes. Vous pouvez également suivre les instructions affichées sur l’écran tactile du Hub pour connecter votre appareil.

    - **Ethernet.** Reliez votre appareil à un port LAN du Hub à l’aide d’un câble Ethernet.  
        ![Connexion Ethernet du client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Code QR Wi-Fi.** Scannez le code QR sur l’étiquette située sous le Hub et appuyez sur **Join** lorsque vous y êtes invité.  
        ![Connexion Wi-Fi par code QR](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Connexion Wi-Fi manuelle.** Repérez le réseau Wi-Fi par défaut dans la liste des réseaux Wi-Fi de votre appareil. Connectez-vous avec le mot de passe Wi-Fi imprimé sur l’étiquette située sous le Hub. Cette étiquette indique le nom exact du réseau de votre Hub.  
        ![Connexion Wi-Fi manuelle](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. Sur l’appareil connecté, ouvrez un navigateur web et saisissez [http://192.168.8.1](http://192.168.8.1){target="_blank"} dans la barre d’adresse pour accéder au panneau d’administration web.

    Sélectionnez la langue souhaitée en haut à droite et créez votre mot de passe administrateur.

    ![Mot de passe administrateur](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    Configurez ensuite vos réseaux Wi-Fi, puis terminez la configuration initiale.

    ![Configuration du Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    Vous pouvez aussi installer l’[application GL.iNet](https://www.gl-inet.com/app/){target="_blank"}, connecter votre téléphone au réseau Wi-Fi du Hub et vous connecter à votre compte. Ajoutez un nouvel appareil et suivez les instructions de configuration dans l’application.

4. Vérifiez la connexion Internet.

    Ouvrez un site web sur l’appareil connecté pour vérifier que vous avez accès à Internet. Vous pouvez aussi consulter l’état de la connexion sur l’écran tactile du Hub ou dans le panneau d’administration web.

    Si la connexion ne s’établit pas, vérifiez le modem et le câble Ethernet, puis examinez les paramètres de connexion sur la page INTERNET du panneau d’administration web. Pour en savoir plus, consultez [Configuration de la connexion Ethernet](../../interface_guide/internet_ethernet.md).

5. (Facultatif) Si vous préférez un autre type de connexion Internet, comme le mode répéteur, le partage de connexion ou le réseau mobile, consultez les instructions correspondantes ci-dessous.

    - [Configuration de la connexion en mode répéteur](../../interface_guide/internet_repeater.md)

    - [Configuration du partage de connexion](../../interface_guide/internet_tethering.md)

    - [Configuration de la connexion mobile](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Configuration du système Mesh {#set-up-the-mesh-system}

Le kit Velica 7 Mesh System comprend **un Hub GL-VB7200BE et deux nœuds GL-VB3600BE**. Les trois appareils sont appairés en usine, ce qui permet aux nœuds fournis de se connecter automatiquement au Hub.

1. Suivez d’abord les instructions de la section [Configuration d’un Hub seul](#set-up-a-single-hub) pour terminer la configuration initiale du Hub. Vérifiez que le Hub est en ligne avant d’allumer les nœuds.

2. Choisissez le type de liaison adapté à votre installation.

    - **Liaison sans fil** (recommandée). Aucun câble Ethernet n’est nécessaire. Placez chaque nœud à portée du Wi-Fi du Hub, dans une zone où vous souhaitez améliorer la couverture.

    - **Liaison filaire** (facultative). Reliez l’un des ports LAN du Hub à l’un des ports Ethernet d’un nœud à l’aide d’un câble Cat6/Cat6A ou de catégorie supérieure. Si vous utilisez une prise Ethernet murale, vérifiez qu’elle est reliée par câble au réseau LAN du Hub.

3. Allumez chaque nœud à l’aide de l’adaptateur secteur USB-C 5V/3A fourni.

    Les nœuds rejoignent automatiquement le réseau Mesh et synchronisent le nom et le mot de passe du réseau Wi-Fi avec ceux du Hub. Consultez l’écran tactile du Hub ou la page MESH de son panneau d’administration web pour vérifier que les deux nœuds sont en ligne.

4. Connectez vos appareils au système Mesh par Wi-Fi ou par câble Ethernet. Vous pouvez maintenant utiliser le réseau Mesh Wi-Fi 7 dans toute la maison.

## Connexion au panneau d’administration web {#log-in-to-web-admin-panel}

Connectez-vous au panneau d’administration web du Velica 7 pour gérer d’autres paramètres.

Connectez d’abord un appareil (ordinateur de bureau, ordinateur portable ou smartphone, par exemple) au réseau Mesh du Velica 7 par Wi-Fi ou par câble Ethernet.

Ouvrez ensuite un navigateur web et saisissez `192.168.8.1` dans la barre d’adresse pour accéder à la page de connexion. Saisissez votre mot de passe administrateur pour vous connecter au panneau d’administration web du Velica 7.

Les sections suivantes décrivent chaque menu de la barre de navigation de gauche du panneau d’administration web.

## Internet {#internet}

Dans le volet gauche du panneau d’administration web, accédez à **INTERNET**.

Cette page affiche l’état de la connexion Internet du routeur, l’état du Wi-Fi et le nombre d’appareils connectés. Selon le modèle de routeur, vous pouvez configurer jusqu’à quatre modes d’accès à Internet (Ethernet, répéteur, partage de connexion et réseau mobile). L’assistant Setup Wizard peut vous guider dans la configuration de l’accès à Internet. Pour en savoir plus, consultez [Internet](../../interface_guide/internet.md).

## DNS {#dns}

Dans le volet gauche du panneau d’administration web, accédez à **DNS**.

Le système de noms de domaine (DNS) traduit les noms de domaine en adresses IP pour permettre aux appareils d’accéder aux ressources Internet. Le routeur transmet les requêtes DNS des appareils connectés à un résolveur en amont, renvoie les résultats et peut les mettre en cache localement.

Sur cette page, vous pouvez utiliser les serveurs DNS attribués automatiquement par le réseau en amont ou spécifier des serveurs DNS personnalisés. Vous pouvez également configurer les options DNS et ajouter des entrées d’hôtes statiques. Pour en savoir plus, consultez [DNS](../../interface_guide/dns_v4.11.md).

## Sans fil {#wireless}

Dans le volet gauche du panneau d’administration web, accédez à **WIRELESS**.

Cette page permet de configurer le Wi-Fi MLO, le réseau principal, le réseau invité et le réseau IoT. Lors de la création d’un réseau Wi-Fi MLO, sélectionnez les deux bandes 2.4 GHz et 5 GHz. Pour les réseaux principal, invité et IoT, vous pouvez configurer chaque bande séparément. Pour en savoir plus, consultez [Wireless](../../interface_guide/wireless.md).

## Mesh {#mesh}

Dans le volet gauche du panneau d’administration web, accédez à **MESH**.

La fonction Mesh repose sur la norme Wi-Fi EasyMesh™ pour étendre la couverture Wi-Fi dans toute la maison et permettre une itinérance sans interruption. Les deux nœuds fournis dans le kit Velica 7 Mesh System sont appairés en usine au Hub et se connectent automatiquement lors de la [configuration du système Mesh](#set-up-the-mesh-system). Pour des informations générales sur la gestion des nœuds, consultez [Mesh](../../interface_guide/mesh.md#manage-nodes).

## Clients {#clients}

Dans le volet gauche du panneau d’administration web, accédez à **CLIENTS**.

Cette page fournit des informations sur les appareils connectés. Pour chaque client, elle affiche le nom, les adresses IP et MAC, les débits descendant et montant ainsi que le trafic total. Vous pouvez également bloquer le client ou effectuer d’autres opérations. Pour en savoir plus, consultez [Clients](../../interface_guide/clients.md).

## Services cloud {#cloud-services}

Dans le volet gauche du panneau d’administration web, accédez à **CLOUD SERVICES**.

=== "GL.iNet Account"

    Le compte GL.iNet permet de connecter et de gérer vos appareils et vos services cloud. Il simplifie et sécurise l’accès à GoodCloud et à l’application glinet pour que vous puissiez gérer facilement votre réseau où que vous soyez, à tout moment. Pour en savoir plus, consultez [GL.iNet Account](../../interface_guide/glinet_account.md).

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} permet d’accéder à distance aux routeurs GL.iNet et de les gérer facilement. Pour en savoir plus, consultez [GoodCloud](../../interface_guide/cloud.md).

=== "GoodPAS"

    GoodPAS est une fonction réseau avancée conçue pour offrir un accès à distance et une gestion des appareils fluides. Développé spécialement pour l’intégration aux routeurs GL.iNet, GoodPAS utilise le protocole AmneziaWG avec obfuscation intégrée du trafic afin d’assurer des connexions sécurisées et stables. GoodPAS vous permet d’accéder à distance à votre réseau domestique. Lorsque votre routeur domestique sert de nœud de sortie GoodPAS, le trafic Internet envoyé via GoodPAS utilise l’adresse IP publique WAN de ce routeur. Pour en savoir plus, consultez [GoodPAS](../../interface_guide/goodpas.md).

## VPN {#vpn}

Dans le volet gauche du panneau d’administration web, accédez à **VPN**.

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

    Velica 7 Mesh Hub et les autres routeurs GL.iNet prennent en charge OpenVPN et peuvent être configurés comme serveurs OpenVPN. Pour plus d’informations, consultez [OpenVPN Server](../../interface_guide/openvpn_server.md).

=== "WireGuard Server"

    WireGuard® est un VPN simple, rapide et moderne qui utilise des techniques cryptographiques de pointe. Il vise à être plus rapide, plus simple, plus léger et plus utile qu’IPSec, sans sa complexité.

    Velica 7 Mesh Hub et les autres routeurs GL.iNet prennent en charge WireGuard et peuvent être configurés comme serveurs WireGuard. Pour plus d’informations, consultez [WireGuard Server](../../interface_guide/wireguard_server.md).

## Réseau {#network}

Dans le volet gauche du panneau d’administration web, accédez à **NETWORK**.

=== "Multi-WAN"

    Multi-WAN permet de configurer plusieurs connexions Internet, notamment Ethernet, le mode répéteur, le partage de connexion USB et le réseau mobile. En mode de basculement, si la connexion active échoue, le routeur passe à une autre connexion disponible. En mode de répartition de charge, les liaisons peuvent être utilisées simultanément pour augmenter la bande passante et améliorer le débit global. Pour en savoir plus, consultez [Multi-WAN](../../interface_guide/multi-wan.md).

=== "LAN"

    Un réseau local (LAN) relie des appareils dans une zone géographique limitée, comme un logement ou un bureau. Il permet de transférer des données à haut débit et de partager des ressources pour faciliter les échanges entre appareils.

    Cette page centralise la configuration et la gestion du réseau principal, du réseau invité, du réseau IoT et des réseaux VLAN personnalisés. Vous pouvez créer et gérer plusieurs sous-réseaux pour isoler différents types d’appareils ou de trafic. Pour en savoir plus, consultez [LAN](../../interface_guide/lan_4.11.md).

=== "Ethernet Port"

    Cette page permet de consulter l’état de connexion de chaque interface, de gérer le rôle de chaque port Ethernet (WAN ou LAN) et d’afficher ses caractéristiques, notamment l’adresse MAC, la vitesse négociée et l’état actuel de la liaison. Vous pouvez également affecter les interfaces physiques à n’importe quel sous-réseau que vous avez créé. Pour en savoir plus, consultez [Ethernet Port](../../interface_guide/ethernet_port_v4.10.md).

=== "IPv6"

    IPv6, ou Internet Protocol version 6, est la version la plus récente du protocole Internet conçue pour remplacer IPv4. Il fournit un espace d’adressage beaucoup plus grand, permettant un nombre pratiquement illimité d’adresses IP uniques, ce qui est essentiel pour s’adapter au nombre croissant d’appareils connectés à Internet. Pour en savoir plus, consultez [IPv6](../../interface_guide/ipv6.md).

---

=== "IGMP Snooping"

    La surveillance IGMP est une technique d’optimisation du réseau utilisée dans les commutateurs Ethernet pour gérer et contrôler le trafic de multidiffusion. Pour en savoir plus, consultez [IGMP Snooping](../../interface_guide/igmp_snooping.md).

=== "Network Mode"

    Le mode réseau détermine les rôles et les fonctions du routeur selon les besoins de l’installation. Les modes courants comprennent les modes Router, Extender et Access Point. Pour en savoir plus, consultez [Network Mode](../../interface_guide/network_mode.md).

=== "Drop-in Gateway"

    Drop-in Gateway permet d’étendre les fonctions d’un routeur principal existant sans le remplacer ni le reconfigurer. En configurant un routeur GL.iNet comme Drop-in Gateway, vous pouvez ajouter à l’infrastructure réseau existante des fonctions avancées telles qu’AdGuard Home, un VPN ou un DNS chiffré.

    Consultez les liens ci-dessous pour configurer Drop-in Gateway.

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [Comment configurer Drop-in Gateway](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    L’accélération réseau peut réduire la charge du processeur et accélérer le transfert des paquets. Pour en savoir plus, consultez [Network Acceleration](../../interface_guide/network_acceleration.md).

## Contrôle de flux {#flow-control}

Dans le volet gauche du panneau d’administration web, accédez à **FLOW CONTROL**.

=== "Network Quality"

    Le tableau de bord Network Quality surveille la qualité de votre connexion Internet en temps réel. Il évalue la réactivité, la latence et les performances DNS tout en détectant les coupures de connexion et les pertes de paquets. Ces indicateurs vous aident à identifier les instabilités du réseau et les problèmes de connectivité que les seuls tests de bande passante peuvent ne pas révéler. Pour en savoir plus, consultez [Network Quality](../../interface_guide/network_quality.md).

=== "Data Statistics"

    Le tableau de bord Data Statistics analyse le trafic et présente l’utilisation du réseau par application sous forme de graphiques. Vous pouvez suivre le trafic en temps réel et consulter son historique pour mieux comprendre et contrôler l’utilisation du réseau. Pour en savoir plus, consultez [Data Statistics](../../interface_guide/data_statistics.md).

=== "Content Filter"

    Content Filter utilise une classification fondée sur l’inspection approfondie des paquets (DPI) pour bloquer automatiquement les sites web dangereux ou malveillants et protéger votre réseau. Pour en savoir plus, consultez [Content Filter](../../interface_guide/content_filter.md).

---

=== "QoS"

    La QoS (Qualité de Service) optimise l’allocation de bande passante en donnant la priorité aux activités critiques (par exemple, les appels vidéo, les jeux) pendant la congestion du réseau, réduisant ainsi la latence et améliorant les performances globales du réseau. Notez que cela s’applique au trafic client local et au trafic du tunnel client VPN, mais pas au trafic reçu lorsque le routeur fonctionne comme serveur VPN. Pour en savoir plus, consultez [QoS](../../interface_guide/qos.md).

=== "SQM"

    SQM (Smart Queue Management) gère intelligemment le trafic réseau de votre routeur pour minimiser la latence et le « bufferbloat », garantissant ainsi des jeux et des appels vocaux plus fluides. Pour en savoir plus, consultez [SQM](../../interface_guide/sqm.md).

=== "Parental Control"

    Parental Control vous permet de gérer les activités en ligne de vos enfants grâce à des horaires flexibles et à des restrictions de contenu. Vous pouvez bloquer les applications et sites web inappropriés en un clic ou saisir manuellement des domaines selon vos besoins. Pour plus d’informations, consultez [Parental Control](../../interface_guide/parental_control_v4.9.md).

## Sécurité {#security}

Dans le volet gauche du panneau d’administration web, accédez à **SECURITY**.

=== "Security Scan"

    Security Scan vérifie la sécurité du routeur. L’outil évalue les paramètres de sécurité, attribue une note, signale les risques et propose des améliorations. Vous pouvez ajuster la configuration selon les résultats de l’analyse pour renforcer la sécurité du routeur. Pour en savoir plus, consultez [Security Scan](../../interface_guide/security_scan.md).

=== "ACL"

    Une liste de contrôle d’accès (ACL) permet de définir des règles qui autorisent ou bloquent l’accès au réseau en fonction des protocoles de connexion, des adresses des appareils et des ports. En cas de conflit entre plusieurs règles ACL, le système applique la règle la plus prioritaire. Pour en savoir plus, consultez [ACL](../../interface_guide/acl.md).

=== "Port Forwarding"

    La redirection de port permet aux serveurs et appareils distants sur Internet d’accéder aux appareils sur un réseau privé. Pour en savoir plus, consultez [Port Forwarding](../../interface_guide/port_forwarding.md).

---

=== "UPnP"

    UPnP (Universal Plug and Play) permet aux appareils et applications LAN compatibles de demander automatiquement des mappages de ports sur les routeurs GL.iNet. Ces mappages redirigent le trafic WAN entrant vers des adresses IP et des ports LAN spécifiés, permettant aux clients externes de se connecter aux services locaux sans configurer manuellement de règles de redirection de ports. Pour en savoir plus, consultez [UPnP](../../interface_guide/upnp.md).

=== "Admin Access"

    Admin Access propose les options de sécurité suivantes pour protéger votre réseau et votre routeur contre les accès non autorisés.

    * Local Access Control. Gérez et limitez l’accès à l’interface du routeur depuis les appareils connectés à votre réseau local.
    * Remote Access Control. Configurez et limitez l’accès à l’interface du routeur à partir d’emplacements distants via Internet, améliorant ainsi la sécurité contre les menaces externes.
    * Open Ports on Router. Contrôlez les ports ouverts sur le routeur, limitant ainsi les vulnérabilités potentielles et les accès non autorisés.

    Consultez [Admin Access](../../interface_guide/admin_access.md) pour plus de détails.

=== "NAT Mode"

    La page NAT Mode permet d’activer ou de désactiver les fonctions Full Cone NAT et SIP ALG (passerelle de couche application). Pour en savoir plus, consultez [NAT Mode](../../interface_guide/nat_settings.md).

## Applications {#applications}

Dans le volet gauche du panneau d’administration web, accédez à **APPLICATIONS**.

=== "Plug-ins"

    Un plug-in est un composant logiciel qui ajoute des caractéristiques ou des fonctionnalités spécifiques à un programme informatique existant, permettant la personnalisation et l’amélioration de ses capacités. Pour en savoir plus, consultez [Plug-ins](../../interface_guide/plugins.md).

=== "Dynamic DNS"

    Le DNS dynamique (DDNS) associe un nom de domaine à l’adresse IP publique changeante du routeur. L’accès à distance nécessite une adresse IP publique et un protocole d’accès à distance activé. Pour en savoir plus, consultez [Dynamic DNS](../../interface_guide/ddns.md).

=== "Network Storage"

    Le stockage réseau centralise les données pour permettre à plusieurs utilisateurs et appareils d’accéder aux fichiers et de les partager sur le réseau. Pour en savoir plus, consultez [Network Storage](../../interface_guide/network_storage.md).

---

=== "AdGuard Home"

    AdGuard Home est une solution de blocage des publicités et des trackers à l’échelle du réseau qui agit comme un serveur DNS pour filtrer le contenu indésirable sur tous les appareils connectés à un réseau domestique. Pour en savoir plus, consultez [AdGuard Home](../../interface_guide/adguardhome.md).

=== "Tailscale"

    Tailscale est un service VPN qui vous permet d’accéder à vos appareils et applications partout. Pour en savoir plus, consultez [Tailscale](../../interface_guide/tailscale.md).

=== "ZeroTier"

    ZeroTier est une solution de mise en réseau définie par logiciel qui permet aux utilisateurs de créer des réseaux virtuels sécurisés sur Internet, en connectant des appareils comme s’ils se trouvaient sur le même réseau local. Pour en savoir plus, consultez [ZeroTier](../../interface_guide/zerotier.md).

=== "Tor"

    Tor (The Onion Router) permet au routeur d’acheminer automatiquement le trafic TCP des appareils connectés à destination d’Internet via le réseau Tor. Il n’est pas nécessaire de configurer un proxy sur chaque appareil. Les sites web publics consultés via Tor voient l’adresse IP du nœud de sortie Tor à la place de votre adresse IP publique. Pour en savoir plus, consultez [Tor](../../interface_guide/tor.md).

## Système {#system}

Dans le volet gauche du panneau d’administration web, accédez à **SYSTEM**.

=== "Overview"

    La page Overview présente les données suivantes sur l’état actuel du routeur et ses performances.

    * CPU Average Load. Surveillez la charge moyenne du CPU du routeur afin d’évaluer les performances et d’identifier d’éventuels goulots d’étranglement.
    * Memory Usage. Vérifiez la quantité de mémoire utilisée sur le routeur afin de mieux gérer les ressources.
    * Flash Usage. Consultez l’utilisation du stockage flash du routeur afin de vous assurer qu’il reste suffisamment d’espace pour le firmware et les données de configuration.
    * Device Info. Accédez à des informations détaillées sur le système du routeur, notamment la durée de fonctionnement, le nom d’hôte, le modèle, l’architecture, la version d’OpenWrt, la version du noyau, l’ID de l’appareil, l’adresse MAC et le numéro de série.
    * External Storage. Vérifiez l’état des périphériques de stockage externes connectés au routeur, comme les clés USB ou les cartes TF.

    Ces fonctionnalités offrent des informations et des contrôles essentiels pour vous aider à gérer et surveiller efficacement le fonctionnement du routeur. Pour en savoir plus, consultez [Overview](../../interface_guide/system_overview.md).

=== "Admin Password"

    La page Admin Password permet de gérer le mot de passe de l’interface d’administration du routeur afin que seuls les utilisateurs autorisés puissent modifier les paramètres. Pour en savoir plus, consultez [Admin Password](../../interface_guide/admin_password.md).

=== "Upgrade"

    La page Upgrade permet d’installer la dernière version du firmware du routeur pour améliorer les performances, renforcer la sécurité et bénéficier de nouvelles fonctions.

    * Firmware Online Upgrade vérifie automatiquement si une nouvelle version du firmware est disponible sur le serveur du fabricant. Si elle est disponible en ligne, vous pouvez l’installer.
    * Firmware Local Upgrade permet de téléverser manuellement un fichier firmware depuis votre ordinateur pour mettre à jour le routeur, ce qui vous laisse le contrôle sur la version et le moment de la mise à jour.
    * DPI Online Upgrade recherche et installe les mises à jour du moteur DPI et de sa base de signatures pour identifier précisément le trafic dans Data Statistics, Content Filter et les autres fonctions utilisant le DPI.

    Consultez [Upgrade](../../interface_guide/upgrade.md) pour plus de détails.

---

=== "Scheduled Tasks"

    La page Scheduled Tasks permet d’automatiser différentes fonctions du routeur selon un calendrier prédéfini pour gagner en efficacité. Elle propose notamment les fonctions suivantes.

    * LCD Display Schedule. Définissez une plage horaire pour allumer ou éteindre automatiquement l’écran LCD du routeur, afin de réduire la pollution lumineuse à certains moments.
    * Schedule Reboot. Configurez le routeur pour redémarrer automatiquement à des intervalles définis, afin de préserver des performances et une stabilité optimales.
    * Wi-Fi Status Schedule permet de programmer le fonctionnement du Wi-Fi (5GHz / 2.4GHz / MLO) pour gérer la disponibilité du réseau et réduire la consommation électrique.

    Ces options de planification vous offrent un meilleur contrôle sur le fonctionnement du routeur, afin qu’il réponde à vos besoins et préférences spécifiques. Pour en savoir plus, consultez [Scheduled Tasks](../../interface_guide/scheduled_tasks.md).

=== "Display Management"

    La page Display Management propose un ensemble de fonctions pour gérer l’écran tactile et ses paramètres.

    - Function Management. Gérez les fonctions affichées sur l’écran tactile afin d’adapter l’affichage à vos besoins.
    - Wallpaper. Personnalisez le fond d’écran et le mode de réveil de l’affichage.
    - Brightness permet de régler la luminosité de l’écran tactile. Utilisez le curseur ou saisissez un pourcentage précis selon l’éclairage ambiant.
    - Auto Lock permet de définir le délai d’inactivité avant le verrouillage automatique de l’écran. Ce délai est réglable de 1 à 30 minutes.
    - Screen Always On. Activez ou désactivez cette option pour décider si l’écran tactile reste allumé en continu ou s’éteint après une période d’inactivité.
    - Enable Screen Passcode permet de définir un code d’accès à l’écran tactile pour renforcer la sécurité.

    Consultez [Display Management](../../interface_guide/display_management.md) pour plus de détails.

=== "Time Zone"

    La page Time Zone permet de définir le fuseau horaire correct pour le routeur, afin que toutes les tâches planifiées, tous les journaux et tous les événements système soient horodatés avec précision selon votre heure locale. Ce paramètre est essentiel pour conserver des enregistrements exacts et pour assurer l’exécution correcte des configurations basées sur le temps.

    Consultez [Time Zone](../../interface_guide/time_zone.md) pour plus de détails.

---

=== "Reset Firmware"

    La page Reset Firmware permet de réinitialiser la version actuelle du firmware du routeur à ses paramètres par défaut, en effaçant toutes les configurations personnalisées. Ce processus restaure les paramètres par défaut de la version actuellement installée du firmware. Cela peut être utile pour résoudre des problèmes persistants ou repartir d’une configuration propre avec les paramètres par défaut du firmware actuel. Pour en savoir plus, consultez [Reset Firmware](../../interface_guide/reset_firmware.md).

=== "Log"

    La page Log donne accès aux journaux suivants, qui enregistrent les activités et les événements du routeur pour faciliter le dépannage et la surveillance des performances.

    * System Log contient les journaux détaillés des événements et activités au niveau système.
    * Kernel Log contient les journaux liés aux opérations et événements du noyau.
    * Crash Log contient les enregistrements des plantages et erreurs système, utiles pour diagnostiquer les problèmes critiques.
    * Cloud Log contient les journaux des interactions et activités liées aux services GoodCloud intégrés au routeur.
    * Nginx Log contient les journaux du serveur web Nginx, s’il est utilisé par le routeur, détaillant le trafic web et les opérations du serveur.

    En outre, cette page propose un bouton Export Log, qui permet d’exporter tous les journaux collectés pour analyse par le support technique. Cette fonction est précieuse pour diagnostiquer des problèmes complexes et obtenir une assistance professionnelle.

    Consultez [Log](../../interface_guide/log.md) pour plus de détails.

=== "Advanced Settings"

    La page Advanced Settings donne accès à des options de configuration avancées via l’interface OpenWrt LuCI, ce qui permet aux utilisateurs expérimentés d’ajuster finement les paramètres et fonctionnalités du routeur au-delà des options de base de l’interface. Cela inclut des configurations réseau détaillées, des paramètres de pare-feu et d’autres personnalisations système avancées. Pour en savoir plus, consultez [Advanced Settings](../../interface_guide/advanced_settings.md).
