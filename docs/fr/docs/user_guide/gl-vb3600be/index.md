# Guide d’utilisation du Velica 7 Mesh Node (GL-VB3600BE) {#velica-7-mesh-node-gl-vb3600be-user-guide}

## Présentation du produit {#product-overview}

Le Velica 7 Mesh Node (GL-VB3600BE) est un nœud Wi-Fi 7 double bande qui complète le Velica 7 Mesh Hub (GL-VB7200BE) ou tout routeur GL.iNet compatible avec la fonction Mesh. Vendu séparément, il permet d’étendre la couverture Wi-Fi d’un réseau existant à d’autres pièces ou à un autre étage. Chaque nœud offre un débit Wi-Fi cumulé pouvant atteindre 3.6 Gbps et dispose de deux ports Ethernet 2.5GbE pour la liaison filaire avec le routeur ou le raccordement de clients. Il prend en charge les liaisons filaires et sans fil. Lorsqu’il rejoint le réseau Mesh, il synchronise le nom et le mot de passe du réseau Wi-Fi avec ceux du routeur principal.

![Interface du GL-VB3600BE](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/vb3600be_overview.jpg){class="glboxshadow"}

## Configuration du Velica 7 Node {#how-to-set-up-velica-7-node}

> **Vous utilisez le kit Velica 7 Mesh System ?** Le Hub et les deux nœuds fournis sont appairés en usine. Pour la configuration initiale, suivez les instructions de la section [Configuration du système Mesh](../gl-vb7200be/index.md#set-up-the-mesh-system).

Suivez ces étapes pour ajouter un nœud acheté séparément au réseau de votre routeur principal. Il peut s’agir du Velica 7 Mesh Hub ou de tout routeur GL.iNet compatible avec la fonction Mesh.

### Avant de commencer {#before-you-begin}

1. Vérifiez que le routeur principal est allumé, que sa configuration initiale est terminée et qu’il est connecté à Internet.
2. Placez le nœud à proximité du routeur principal pour l’appairage.
3. Allumez le nœud à l’aide de l’adaptateur secteur USB-C **5V/3A** fourni.
4. Attendez que le voyant d’état du nœud **clignote lentement en bleu**. Le nœud est alors prêt pour l’appairage.

### Lancer l’appairage {#start-pairing}

Choisissez l’une des méthodes suivantes pour appairer votre nœud au routeur principal.

??? note "Méthode 1. Utiliser les boutons Mesh"

    Cette méthode s’applique uniquement si votre routeur principal est le Velica 7 Mesh Hub (GL-VB7200BE).

    1. Appuyez une fois sur le bouton **Mesh** du Hub GL-VB7200BE pour lancer l’appairage. Le Hub reste en mode d’appairage pendant 2 minutes.
    2. Dans les 2 minutes qui suivent, appuyez une fois sur le bouton **Mesh** du nœud GL-VB3600BE pour lancer l’appairage.
    3. Laissez les deux appareils allumés et proches l’un de l’autre. Attendez que le nœud rejoigne le réseau Mesh et synchronise les paramètres Wi-Fi du Hub.
    4. Consultez l’écran tactile du Hub ou ouvrez la page **MESH** du panneau d’administration web pour vérifier que le nœud est en ligne.

??? note "Méthode 2. Rechercher le nœud depuis le routeur principal"

    1. Connectez un appareil (ordinateur de bureau, ordinateur portable ou smartphone, par exemple) au réseau du routeur principal.
    2. Sur cet appareil, ouvrez un navigateur web et saisissez l’adresse d’administration du routeur principal, par défaut [http://192.168.8.1](http://192.168.8.1). Si vous avez modifié cette adresse, utilisez la nouvelle. Connectez-vous avec le mot de passe administrateur.
    3. Une fois connecté, accédez à la page **MESH**. Sélectionnez le mode **Main Router** et cliquez sur **Start Scanning**.

        ![Recherche Wi-Fi, étape 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan1.png){class="glboxshadow"}

        Sélectionnez votre nœud GL-VB3600BE et cliquez sur **Add**.

        ![Recherche Wi-Fi, étape 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/wifi_scan2.png){class="glboxshadow"}

    4. Attendez que le nœud rejoigne le réseau et synchronise sa configuration. Une fois ajouté au réseau du routeur principal, il apparaît en ligne dans la topologie du réseau Mesh, comme illustré ci-dessous.

        ![Topologie du réseau Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/mesh_topology.png){class="glboxshadow"}

    5. (Facultatif) Pour ajouter d’autres nœuds GL-VB3600BE, cliquez sur le bouton **Add** et sélectionnez **Wi-Fi Scan** pour lancer la recherche.

        ![Ajout d’un nœud](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/add_node.png){class="glboxshadow"}

??? note "Méthode 3. Utiliser une liaison filaire"

    Dans le panneau d’administration web du routeur principal, accédez à **MESH** et sélectionnez **Main Router** si ce mode n’est pas déjà actif. Reliez l’un des ports LAN du routeur principal à l’un des deux ports Ethernet du nœud à l’aide d’un câble Cat6/Cat6A ou de catégorie supérieure. Attendez que la configuration se synchronise, puis vérifiez la topologie du réseau Mesh dans le panneau d’administration web du routeur principal.

    Vous pouvez raccorder un client par câble au port restant.

> **Le nœud est introuvable ?** Vérifiez qu’il se trouve près du routeur principal et que son voyant clignote lentement en bleu, puis relancez la recherche.

> Si le voyant reste bleu fixe ou clignote rapidement en bleu, attendez la fin du démarrage, de l’appairage ou de la mise à jour du firmware.

> Si le nœud était appairé à un autre routeur, laissez-le allumé et maintenez le bouton **Reset** situé sous le nœud enfoncé pendant **10 secondes**. Cette opération efface toutes les données, y compris les informations d’appairage. Attendez que le voyant clignote lentement en bleu, puis réessayez d’ajouter le nœud.

### Installer le nœud {#place-the-node}

Une fois l’appairage terminé, déplacez le nœud dans la zone où vous souhaitez améliorer la couverture. Si la liaison est sans fil, laissez le nœud à portée du Wi-Fi du réseau Mesh existant et rapprochez-le du routeur principal si le signal est faible. Si la liaison est filaire, rebranchez le câble Ethernet sur une prise reliée au réseau LAN du routeur principal. Rebranchez le nœud au secteur et vérifiez qu’il revient en ligne.

Une fois connecté, le nœud utilise le même nom de réseau Wi-Fi et le même mot de passe que le routeur principal. Connectez vos appareils au réseau existant pour utiliser le réseau Mesh dans toute la maison.

## Gérer le nœud {#manage-your-node}

Depuis un appareil connecté au réseau Mesh, connectez-vous au panneau d’administration web du routeur principal. Ouvrez la page **MESH** pour vérifier si le nœud est en ligne et consulter le type de liaison et la qualité de la connexion.

![Gestion du nœud, vue 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node1.png){class="glboxshadow"}

Cliquez sur un nœud Mesh dans la topologie pour en afficher les détails et effectuer les opérations de gestion disponibles.

![Gestion du nœud, vue 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb3600be/manage_node2.png){class="glboxshadow"}
