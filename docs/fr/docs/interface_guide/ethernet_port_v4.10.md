# Port Ethernet {#ethernet-port}

**Remarque** : Cette page s’applique au firmware v4.10 et aux versions ultérieures. Si votre appareil utilise une autre version du micrologiciel, utilisez le sélecteur ci-dessous pour afficher le guide correspondant.

<div class="gl-link-select" data-label="Version du firmware" data-placeholder="Firmware v4.10 et versions ultérieures" markdown="1">

- [Micrologiciel v4.9 et versions antérieures](ethernet_port.md)

</div>

---

Dans la partie gauche du panneau d’administration Web, accédez à **NETWORK** -> **Ethernet Port**.

Cette page affiche toutes les interfaces du routeur. Vous pouvez consulter l’état de connexion de chaque interface, gérer le rôle des ports Ethernet (WAN ou LAN) et afficher des informations telles que l’adresse MAC et le débit négocié. Vous pouvez également attribuer des interfaces physiques aux sous-réseaux que vous avez créés.

L’exemple suivant utilise Slate 7 (GL-BE3600). Les ports disponibles peuvent varier selon le modèle.

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up** : lorsque l’icône du port est surlignée en bleu, la liaison physique est active.

- **Link Down** : lorsque l’icône du port est grise, la liaison physique est inactive.

- **Speed** : débit de transmission négocié du port Ethernet.

- **MAC** : adresse MAC du port.

- **VLAN Mode** : le mode de fonctionnement des ports LAN peut être défini sur Standard Mode ou Multiple VLANs Mode.

- **Native Network** : sous-réseau non balisé par défaut attribué au port LAN.

- **Allowed VLANs** : VLAN balisés autorisés à transiter par ce port en mode Multiple VLANs Mode.

- **Settings** : cliquez pour accéder à la page de configuration de chaque port.

## WAN {#wan}

Cette section affiche le mode du port (WAN ou LAN), l’adresse MAC et le débit négocié.

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode** : mode de fonctionnement actuel du port WAN physique. Vous pouvez le définir sur LAN si nécessaire.

- **MAC Mode** : défini par défaut sur Factory Mode. Vous pouvez sélectionner Clone Mode ou Random Mode.

- **MAC Address** : adresse MAC de l’interface WAN.

- **Negotiated Network Port Rate** : débit de liaison négocié de l’interface WAN, affiché uniquement lorsqu’une liaison valide est détectée.

## LAN {#lan}

Cette section vous permet de consulter le débit de liaison négocié du port LAN et de configurer son mode VLAN ainsi que ses affectations réseau.

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode** : indique le rôle du port LAN physique. La valeur par défaut est **LAN**.

    Sur les modèles pris en charge, un port LAN désigné peut être configuré comme port WAN secondaire. Consultez [Double WAN Ethernet](#dual-ethernet-wan) pour plus de détails.

- **Negotiated Network Port Rate** : débit de liaison négocié de l’interface LAN, affiché uniquement lorsqu’une liaison valide est détectée.

- **Mode** : vous pouvez choisir entre deux modes VLAN (**Standard Mode** et **Multiple VLANs Mode**) selon vos besoins. Consultez les détails ci-dessous.

    ??? "Standard Mode"

        Le mode Standard Mode permet à un port de transporter du trafic non balisé pour un seul VLAN. Il sert généralement à connecter des appareils terminaux, tels que des ordinateurs, des imprimantes et des caméras IP.

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network** : indique le réseau auquel est affecté le trafic non balisé reçu sur ce port. Le trafic appartenant au VLAN sélectionné est envoyé par ce port sans balise VLAN. Vous pouvez sélectionner un réseau pour ce port dans la liste déroulante : l’un des réseaux par défaut (`main (1)`, `guest (9)` ou `iot (10)`) ou un sous-réseau que vous avez créé.

            Par exemple, si vous sélectionnez `guest (9)` comme Native Network pour ce port LAN et que vous y connectez un ordinateur, le trafic non balisé reçu de l’ordinateur sera affecté à `VLAN 9`. L’ordinateur rejoindra le réseau invité et sera soumis aux règles de contrôle d’accès de ce réseau.

    ??? "Multiple VLANs Mode"

        Le mode Multiple VLANs Mode permet à un port de transporter du trafic balisé pour plusieurs VLAN et, éventuellement, du trafic non balisé pour un réseau natif. Il sert généralement à connecter des commutateurs ou des points d’accès compatibles VLAN.

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network** : indique le réseau par défaut pour le trafic non balisé sur ce port. Vous pouvez sélectionner un réseau dans la liste déroulante ou choisir **Drop Untagged Packets** pour supprimer tout le trafic entrant sans balise VLAN.

        - **Allowed Tagged Networks** : indique les VLAN autorisés à transiter par ce port en mode balisé. Vous pouvez sélectionner des réseaux VLAN dans la liste ; seul le trafic correspondant sera transféré.

            Par exemple, définissez Native Network sur `main (1)` et sélectionnez `guest (9)` et `iot (10)` sous Allowed Tagged Networks. Le port transportera le trafic non balisé du réseau principal et le trafic balisé des réseaux invité et IoT sur un seul câble Ethernet.

## Dual-Ethernet WAN {#dual-ethernet-wan}

La fonction Double WAN Ethernet permet de convertir un port Ethernet LAN par défaut en port WAN secondaire afin d’utiliser deux accès Internet Ethernet. Elle fournit une connexion de secours fiable et prend en charge l’agrégation de bande passante, lorsqu’elle est compatible, pour les usages exigeants. Elle permet également de se connecter simultanément à deux réseaux indépendants (par exemple professionnel et personnel), pour plus de flexibilité sans matériel supplémentaire.

??? "Modèles pris en charge"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **Remarque** : GL-E5800 (Mudi 7) possède un port Ethernet (LAN par défaut, convertible en WAN) et un **port USB-C compatible OTG**. Pour ajouter un deuxième port Ethernet pour la fonction Double WAN Ethernet, connectez au port USB-C un adaptateur USB-C vers Ethernet vendu séparément.

??? "Modèles non pris en charge"
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

Pour convertir un port LAN en port WAN, procédez comme suit. Slate 7 (GL-BE3600) est utilisé dans cet exemple.

1. Sur la page **Ethernet Port**, cliquez sur **Settings** pour le port LAN que vous souhaitez configurer.

    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    Définissez ensuite le rôle du port sur **WAN**, puis cliquez sur **Apply**.

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Vous pouvez revenir à la page Ethernet Port pour vérifier que le rôle du port est désormais WAN.

    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. Le port sélectionné fonctionne désormais comme port WAN. Vous pouvez poursuivre la configuration de Multi-WAN [ici](multi-wan.md).

## VLAN {#vlan}

### Qu’est-ce qu’un VLAN ? {#what-is-vlan}

Un VLAN (Virtual Local Area Network) est une technologie qui divise un réseau physique en plusieurs réseaux logiques. Il permet de séparer le trafic de différents groupes d’appareils et de gérer leurs autorisations d’accès au réseau de manière indépendante.

Les appareils connectés au même commutateur peuvent être affectés à différents VLAN. Les appareils d’un même VLAN peuvent normalement communiquer directement, tandis que les différents VLAN sont isolés au niveau de la couche 2. La communication entre VLAN nécessite un routage de couche 3 et doit être autorisée par les règles de pare-feu ou de contrôle d’accès applicables.

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### Cas d’utilisation des VLAN {#vlan-use-cases}

Les VLAN sont recommandés dans les scénarios suivants :

- **Séparer les réseaux de bureau et invité** : affectez les appareils du bureau et ceux des invités à différents VLAN. Autorisez les invités à accéder à Internet tout en utilisant des règles de contrôle d’accès pour limiter leur accès aux ressources internes, telles que les ordinateurs du bureau et les appareils NAS.

- **Gérer les appareils IoT séparément** : placez les caméras, les appareils domotiques et les autres appareils IoT sur un réseau distinct avec leurs propres autorisations d’accès.

- **Transporter plusieurs réseaux sur un seul câble Ethernet** : connectez un commutateur ou un AP compatible VLAN pour transporter les réseaux de bureau, invité et autres sur un seul câble, afin de réduire le câblage.

### Identifiant VLAN et balise VLAN {#vlan-id-vs-vlan-tag}

Les appareils réseau utilisent les **identifiants VLAN** pour distinguer les VLAN et les **balises VLAN** pour transporter les informations VLAN dans les trames Ethernet.

- Un **identifiant VLAN** est un identifiant numérique de VLAN, compris entre **1** et **4094**, par exemple `VLAN 8` ou `VLAN 20`.

- Une **balise VLAN** est un champ inséré dans une trame Ethernet qui contient l’identifiant VLAN. Elle permet aux appareils réseau de déterminer à quel VLAN appartient le trafic.

Le trafic peut être **non balisé** ou **balisé**, selon qu’il contient ou non une balise VLAN :

- **Trafic non balisé** : trafic sans balise VLAN. Les appareils terminaux, tels que les ordinateurs et les imprimantes, envoient généralement du trafic non balisé. Le port qui le reçoit l’affecte à un VLAN selon sa configuration. Par exemple, si le paramètre Native Network d’un port est défini sur un réseau dont l’identifiant VLAN est 20, le trafic entrant non balisé est affecté à `VLAN 20`.

- **Trafic balisé** : trafic contenant une balise VLAN. Il est couramment utilisé sur les liaisons entre routeurs, commutateurs ou AP pour transporter plusieurs VLAN sur un seul câble Ethernet. L’identifiant VLAN de chaque balise permet de distinguer le trafic, et les appareils connectés doivent être configurés pour gérer les VLAN correspondants.

---

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
