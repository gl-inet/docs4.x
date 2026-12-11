# Guide d’utilisation du PAS100 (GL-PAS100) {#pas100-gl-pas100-user-guide}

## Présentation du produit {#product-overview}

Le PAS100 (GL-PAS100) est un dongle d’accès privé qui permet d’accéder à distance à votre réseau domestique ou professionnel et d’utiliser sa connexion Internet. Il se connecte en Ethernet ou en Wi-Fi sans remplacer votre routeur. L’écran tactile intégré permet de configurer l’appareil et de générer un code d’accès sans portail web. En déplacement, utilisez l’application GoodPAS ou un routeur de voyage GL.iNet compatible pour établir une connexion chiffrée au PAS100. Vous pouvez alors accéder aux fichiers, pages web internes, appareils NAS et autres ressources habituellement accessibles uniquement depuis votre réseau domestique ou professionnel.

![Connectique et écran du GL-PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## Contenu de l’emballage {#package-contents}

L’emballage contient les éléments suivants.

- 1 x PAS100 (GL-PAS100)
- 1 x manuel utilisateur
- 1 x carte de remerciement
- 1 x câble Ethernet
- 1 x câble d’alimentation
- 1 x adaptateur secteur
- 1 x convertisseur (selon le pays de livraison)

## Écran tactile {#touchscreen}

| Affichage | Description |
| :-------------------------------- | :------------------ |
| ![Démarrage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **Démarrage** |
| ![Configuration du code de verrouillage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **Configurer un code de verrouillage**<br>Pour protéger votre confidentialité, configurez un code de verrouillage sur votre PAS100. |
| ![Connexion réseau](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **Connexion réseau**<br>Configurez l’accès à Internet via Ethernet ou Wi-Fi. |
| ![Écran d’accueil](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **Écran d’accueil**<br>**Account** : générez un code d’association pour lier le PAS100 à votre compte et le gérer à distance via l’application GoodPAS.<br>**Device** : générez un code d’accès à distance et gérez les clients connectés.<br>**Settings** : gérez le code de verrouillage, les mises à jour du firmware et les paramètres réseau. |
| ![Paramètres de base](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **Paramètres de base**<br>**Passcode** : activez ou désactivez le verrouillage de l’écran tactile, ou modifiez son code.<br>**Update** : mettez à jour le firmware de l’appareil.<br>**Network** : configurez les connexions Internet et le basculement. |
| ![Paramètres réseau](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **Paramètres réseau**<br>**Ethernet** : configurez la connexion filaire.<br>**Wi-Fi** : connectez-vous à un réseau Wi-Fi.<br>**Failover** : lorsque cette option est activée, la connexion bascule automatiquement vers le Wi-Fi si la liaison Ethernet est coupée. |

## Se connecter au PAS100 {#how-to-connect-to-pas100}

### 1. Mettre l’appareil sous tension {#1-power-on}

Assemblez les deux parties de l’adaptateur secteur. Raccordez-le au PAS100, puis branchez-le sur une prise électrique. Le PAS100 démarre automatiquement.

### 2. Connecter l’appareil à Internet {#2-connect-to-the-internet}

Configurez une connexion Internet pour le PAS100 via Ethernet ou Wi-Fi.

- Ethernet

    À l’aide d’un câble Ethernet, reliez le port Ethernet du PAS100 à un routeur, à un commutateur réseau ou à une prise murale Ethernet donnant accès à Internet.

- Wi-Fi

    Appuyez sur l’icône Wi-Fi de l’écran tactile pour rechercher les réseaux disponibles. Sélectionnez le réseau souhaité, saisissez son mot de passe, puis appuyez sur **Apply**.

Lorsque le PAS100 est connecté au réseau, l’écran tactile affiche « IP Obtained ».

### 3. Configurer un code de verrouillage {#3-set-a-screen-lock-passcode}

Pour sécuriser votre PAS100, suivez les instructions à l’écran pour définir un code de verrouillage. Accédez à **Settings** -> **Passcode** pour activer, désactiver ou modifier le code.

### 4. Configurer l’accès à distance {#4-set-up-remote-access}

Le PAS100 fonctionne uniquement comme nœud principal dans un réseau GoodPAS et établit des connexions sécurisées avec un ou plusieurs nœuds clients. Les nœuds clients connectés peuvent accéder aux appareils et services du réseau local auquel est relié le PAS100. Ils accèdent également à Internet via ce réseau et utilisent son adresse IP publique.

Un routeur de voyage GL.iNet compatible ou un appareil qui exécute l’application GoodPAS peut servir de nœud client. Suivez l’une des procédures ci-dessous pour configurer l’accès à distance.

#### Avec l’application GoodPAS {#using-the-goodpas-app}

Cet exemple utilise le PAS100 et un ordinateur portable qui exécute l’application GoodPAS pour configurer un réseau GoodPAS.

1. Installez l’application GoodPAS.

    L’application GoodPAS est disponible sur Windows, macOS, Android et iOS. Scannez le code QR sur l’écran tactile ou ouvrez la [page de téléchargement de l’application GoodPAS](https://www.gl-inet.com/pages/app-pas){target="_blank"} pour télécharger et installer l’application sur vos téléphones ou ordinateurs.

    ![Téléchargement de l’application](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Connectez votre ordinateur portable à un réseau qui dispose d’un accès à Internet via Wi-Fi ou Ethernet.

3. Générez un code d’accès.

    Appuyez sur l’icône **Device** de l’écran tactile du PAS100 pour générer un code d’accès, comme illustré ci-dessous.

    ![Génération du code d’accès](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Remarque** : le code d’accès est valable **30** minutes. S’il expire, générez un nouveau code pour vous connecter.

4. Saisissez le code d’accès.

    Ouvrez l’application GoodPAS sur votre ordinateur portable et saisissez le code d’accès. L’application se connecte automatiquement au PAS100.

    Si vous utilisez l’application mobile GoodPAS, vous pouvez aussi scanner le code QR pour vous connecter sans saisir le code d’accès.

    ![Saisie du code d’accès](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    Une fois la connexion établie, l’écran d’accueil de l’application GoodPAS affiche l’adresse IP de sortie et l’état de la connexion.

    ![Page d’accueil](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### Avec un routeur de voyage GL.iNet {#using-a-glinet-travel-router}

Cet exemple utilise le **PAS100** et **Beryl AX (GL-MT3000)** pour configurer un réseau GoodPAS.

**Remarque** : le routeur de voyage doit prendre en charge GoodPAS et utiliser le firmware v4.11.1 ou une version ultérieure.

1. Appuyez sur l’icône **Device** de l’écran tactile du PAS100 pour générer un code d’accès, comme illustré ci-dessous.

    ![Génération du code d’accès](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **Remarque** : le code d’accès est valable **30** minutes. S’il expire, générez un nouveau code pour vous connecter.

2. Connectez-vous au panneau d’administration web de Beryl AX, puis ouvrez la page **INTERNET**. Connectez-le à Internet par l’un des moyens pris en charge : Ethernet, répéteur, partage de connexion ou réseau cellulaire.

    Dans l’exemple ci-dessous, Beryl AX utilise le partage de connexion d’un iPhone 17 situé à Shenzhen et connecté au réseau de China Unicom dans la province du Guangdong.

    ![Réseau du routeur de voyage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. Dans le panneau d’administration web de Beryl AX, accédez à **CLOUD SERVICES** -> **GoodPAS**. Cliquez sur **Get Started**.

    ![Configuration de GoodPAS sur le routeur de voyage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    Saisissez le code d’accès obtenu à l’étape 1.

    ![Saisie du code d’accès sur le routeur de voyage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    Attendez la fin de la vérification. Beryl AX se connecte alors au PAS100. Vous pouvez désormais accéder à Internet via le réseau auquel le PAS100 est connecté.

    ![Connexion du routeur de voyage établie](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    Sur la page GoodPAS du routeur de voyage, vous pouvez consulter l’état de la connexion, tester le débit de la liaison et configurer le mode d’accès. Pour en savoir plus, consultez le [guide GoodPAS](../../interface_guide/goodpas_4.11.md).

## Gestion avec l’application GoodPAS {#goodpas-app-management}

L’application GoodPAS est développée par GL.iNet pour l’accès à distance et la gestion des appareils PAS. Dans l’application, associez le PAS100 à votre compte pour consulter ses informations et gérer ses clients à distance.

### Se connecter et associer un appareil {#sign-in-and-bind-a-device}

1. Dans l’application GoodPAS, ouvrez la page **Sign in** et connectez-vous à votre compte GL.iNet. Si vous n’avez pas encore de compte, créez-en un.

    ![Page de connexion](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. Appuyez sur l’icône **Account** de l’écran tactile du PAS100 pour générer un code d’association, comme illustré ci-dessous.

    ![Génération du code d’association](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **Remarque** : le code d’association est valable **1** minute. S’il expire, générez-en un nouveau.

3. Dans l’application GoodPAS, ouvrez la page **My Devices** et saisissez le code d’association pour lier le PAS100 à votre compte. Vous pouvez également consulter le compte associé sur l’écran tactile du PAS100.

    ![Saisie du code d’association](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    Si vous disposez de plusieurs PAS100, appuyez sur le bouton **+** en bas à droite, puis saisissez le code d’association de chaque appareil pour l’ajouter à votre compte.

    ![Association d’autres appareils](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    Une fois le PAS100 associé à votre compte, sélectionnez l’appareil pour ouvrir sa page de gestion. Vous pouvez y consulter ses informations de base et l’état de connexion de ses clients, ainsi qu’ajouter de nouveaux clients.

### Gérer les clients {#manage-clients}

La liste des clients indique l’état de connexion de chaque client ainsi que sa durée de connexion ou l’heure de sa dernière connexion. Dans cette section, vous pouvez ajouter, renommer ou supprimer des clients à distance.

**Remarque** : un point vert indique que le client est connecté et un point gris indique qu’il est déconnecté.

![Liste des clients](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

Dans la liste des clients, cliquez sur l’icône de crayon pour renommer un client ou sur l’icône de corbeille pour le supprimer.

Pour connecter un nouveau client à votre PAS100 à distance, cliquez sur **Add Client** en haut de la page de gestion et saisissez le nom de votre choix pour le client.

![Choix du nom du client](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

Un code d’accès est généré automatiquement. Cliquez sur **Copy** pour le copier, sur **QR Code** pour afficher son code QR ou sur **Share** pour le partager.

![Code d’accès généré](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

Saisissez le code d’accès sur le nouvel appareil client pour le connecter au PAS100. Une fois connecté, l’appareil apparaît dans la liste des clients, comme illustré ci-dessous.

![Nouveau client connecté](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### Consulter les informations sur l’appareil {#view-device-information}

Développez la section **Basic info** pour afficher le nom du PAS100, son identifiant, son adresse MAC et la version de son firmware.

![Informations de base](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

Cliquez sur l’icône de crayon à côté du nom de l’appareil pour lui attribuer un autre nom.

![Modification du nom de l’appareil](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### Dissocier l’appareil {#unbind-the-device}

Pour dissocier le PAS100 de votre compte, cliquez sur **Unbind** au bas de la page. Les informations d’association au compte sont également effacées du PAS100.

![Dissociation du PAS100](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## FAQ {#faq}

1. **Q : Qu’est-ce que GoodPAS et quel est son rapport avec le PAS100 ?**

    **R** : GoodPAS est un système d’accès privé (PAS) qui associe matériel et logiciel. Il utilise des tunnels chiffrés pour permettre l’accès aux appareils et services de votre réseau domestique ou professionnel depuis un réseau externe.

    Le PAS100 est un appareil autonome qui permet de déployer un serveur GoodPAS. Certains routeurs GL.iNet intègrent aussi GoodPAS, selon le modèle et la version du firmware.

2. **Q : À quels appareils et services puis-je accéder à distance avec le PAS100 ?**

    **R** : vous pouvez accéder à distance aux appareils et services joignables sur le réseau domestique ou professionnel auquel le PAS100 est connecté, par exemple des appareils NAS, des caméras IP, des imprimantes et des systèmes internes. Les ressources accessibles dépendent de la configuration de votre réseau et des autorisations d’accès.

3. **Q : Le PAS100 peut-il être connecté simultanément en Ethernet et en Wi-Fi ? Puis-je choisir manuellement la connexion à utiliser ?**

    **R** : le PAS100 peut être connecté en Ethernet et en Wi-Fi simultanément, mais il utilise une seule connexion à la fois pour accéder à Internet. Ethernet est prioritaire et la sélection manuelle est indisponible. Si le basculement est activé, le PAS100 passe automatiquement au Wi-Fi lorsque la liaison Ethernet est coupée.

4. **Q : Mon routeur peut-il se connecter au PAS100 en tant que nœud client ?**

    **R** : oui. Les routeurs de voyage GL.iNet qui prennent en charge GoodPAS et utilisent le firmware v4.11.1 ou une version ultérieure peuvent se connecter au PAS100 comme nœuds clients. Les routeurs domestiques ne peuvent pas servir de nœuds clients.

## Déclaration de conformité {#declaration-of-conformity}

Par la présente, GL TECHNOLOGIES (HONG KONG) LIMITED déclare que l’équipement radioélectrique du type [Dongle d’accès privé, GL-PAS100] est conforme aux exigences essentielles et aux autres dispositions pertinentes de la directive 2014/53/UE. Le texte complet de la déclaration UE de conformité est disponible à l’adresse internet suivante: [https://www.gl-inet.com/products/certificate](https://www.gl-inet.com/products/certificate){target="_blank"}.

