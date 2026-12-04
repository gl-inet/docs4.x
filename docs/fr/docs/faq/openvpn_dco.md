# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) est une fonction d’accélération d’OpenVPN. Lorsqu’un appareil l’utilise, les paquets de données sont chiffrés et déchiffrés directement dans le noyau. Le débit du VPN augmente ainsi sensiblement et l’utilisation du processeur diminue.

Cet article explique ce qu’est OpenVPN DCO, comment il fonctionne sur les routeurs GL.iNet et comment vérifier si un appareil le prend en charge.

## 1. Qu’est-ce qu’OpenVPN DCO ? {#1-what-is-openvpn-dco}

Une connexion OpenVPN comporte deux canaux.

* **Canal de contrôle** – négociation TLS, authentification, négociation des clés et gestion des sessions.

* **Canal de données** – chiffrement, déchiffrement et acheminement de chaque paquet qui traverse le tunnel.

Dans le fonctionnement classique, le processus `openvpn` traite les deux canaux dans l’espace utilisateur. Chaque paquet est copié du noyau vers le processus OpenVPN pour être chiffré ou déchiffré, puis recopié dans le noyau pour être acheminé. Cette double copie et le traitement dans un seul thread limitent généralement le débit d’OpenVPN à quelques centaines de Mbit/s, même sur du matériel performant.

OpenVPN DCO (Data Channel Offload, également appelé `ovpn-dco`) transfère le **canal de données** dans le noyau à l’aide d’un module dédié. Le processus `openvpn` conserve uniquement le **canal de contrôle** dans l’espace utilisateur et assure les fonctions du plan de contrôle.

* Le noyau chiffre, déchiffre et achemine les paquets directement. Les paquets n’ont plus besoin de transiter par le processus en espace utilisateur.

* Le traitement peut être réparti sur plusieurs cœurs du processeur. Le débit n’est donc plus limité par un seul processus.

* Les certificats, l’authentification et la confidentialité persistante (Perfect Forward Secrecy) fonctionnent comme auparavant. Le canal de données doit utiliser un algorithme de chiffrement AEAD pris en charge.

Le tableau suivant résume les différences.

| Critère | OpenVPN sans DCO | OpenVPN avec DCO |
| --- | --- | --- |
| Canal de données | Espace utilisateur (processus `openvpn`) | Espace noyau (module DCO) |
| Canal de contrôle | Espace utilisateur | Espace utilisateur (inchangé) |
| Copie des paquets | Du noyau vers l’espace utilisateur, puis retour au noyau | Copie réduite au minimum, traitement dans le noyau |
| Utilisation de plusieurs cœurs | Un seul thread sur un seul cœur | Traitement parallèle réparti sur plusieurs cœurs |
| Chiffrement du canal de données | Algorithmes AEAD et algorithmes compatibles sans AEAD | Algorithmes AEAD uniquement, par exemple AES-GCM ou CHACHA20-POLY1305 |
| Débit typique | Quelques centaines de Mbit/s | Jusqu’à plusieurs Gbit/s selon le matériel |

OpenVPN DCO nécessite **OpenVPN 2.6.0 ou une version ultérieure** et un module DCO compatible avec le noyau. Si la configuration contient une option incompatible avec DCO, comme la compression, OpenVPN peut désactiver DCO et traiter le canal de données dans l’espace utilisateur.

## 2. OpenVPN DCO sur les routeurs GL.iNet {#2-openvpn-dco-on-glinet-routers}

### 2.1 Avantages {#21-benefits}

Sur les routeurs GL.iNet, OpenVPN DCO est intégré au firmware et ne nécessite aucun paquet supplémentaire. Lorsque le firmware installé inclut DCO et que le tunnel négocié avec le pair est compatible, le routeur traite le canal de données dans le noyau.

* **Débit OpenVPN nettement supérieur.** Selon le modèle, le débit peut atteindre plusieurs centaines de Mbit/s et jusqu’à 1,5 Gbit/s. OpenVPN peut ainsi être utilisé sur des connexions Internet à 1 Gbit/s.

* **Charge du processeur et latence réduites.** Le chiffrement ne monopolise plus le processeur. Le routeur reste réactif et les autres fonctions, comme le Wi-Fi, le blocage des publicités et les statistiques de trafic, ne sont pas affectées.

* **Meilleure stabilité des sessions longues.** Le traitement dans le noyau évite les engorgements du processus en espace utilisateur lorsque le trafic est important. Cela est particulièrement utile pour les liaisons site à site et les tunnels actifs en permanence.

DCO s’applique aussi bien lorsque le routeur GL.iNet est utilisé comme **client OpenVPN** pour se connecter à un service VPN ou à un serveur distant que lorsqu’il est utilisé comme **serveur OpenVPN** pour accepter les connexions de clients distants.

Le débit OpenVPN dépend aussi de l’appareil distant. Si celui-ci ne prend pas en charge DCO, il traite les paquets dans l’espace utilisateur et limite le débit du tunnel.

### 2.2 Modèles pris en charge {#22-supported-models}

OpenVPN DCO est disponible sur les routeurs GL.iNet compatibles avec **le firmware v4.8 ou une version ultérieure**. Ces modèles sont livrés avec **OpenVPN 2.6.0 ou une version ultérieure**, la version minimale requise pour DCO.

??? "Modèles pris en charge"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **Remarque** : les modèles marqués d’un ※ prennent en charge OpenVPN DCO à partir du firmware bêta v4.8.2.

??? "Modèles non pris en charge"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

### 2.3 Activer OpenVPN DCO {#23-how-to-enable-it}

Sur les routeurs GL.iNet compatibles, OpenVPN DCO est intégré au firmware et s’utilise automatiquement.

Si votre routeur GL.iNet remplit toutes les conditions ci-dessous, il utilise automatiquement DCO à chaque établissement d’un tunnel OpenVPN. L’utilisation de DCO à l’autre extrémité dépend de la configuration du pair. Consultez la section [3.2 Vérifier la compatibilité](#32-compatibility-check).

1. Utilisez un modèle pris en charge. Consultez la section [2.2 Modèles pris en charge](#22-supported-models).
2. Installez le firmware v4.8 ou une version ultérieure.
3. Configurez le [client OpenVPN](../interface_guide/openvpn_client.md) ou le [serveur OpenVPN](../interface_guide/openvpn_server.md) sur le routeur GL.iNet.
4. Utilisez le mode **Tun** avec un profil client TUN correspondant. Conservez l’algorithme de chiffrement par défaut **AES-256-GCM** ou utilisez un autre algorithme AEAD pris en charge, tel que CHACHA20-POLY1305. Vérifiez que le profil ne contient pas d’options incompatibles avec DCO, comme `compress` ou `disable-dco`.

## 3. OpenVPN DCO sur d’autres appareils {#3-openvpn-dco-on-other-devices}

### 3.1 Cas d’utilisation courant {#31-typical-scenario}

Vous pouvez utiliser le routeur GL.iNet comme **serveur OpenVPN** à domicile, au bureau ou sur un routeur de voyage disposant d’une adresse IP publique. Importez ensuite le fichier de configuration client exporté sur un autre appareil qui prend également en charge OpenVPN DCO, par exemple sur l’un des appareils suivants.

* Un autre routeur GL.iNet utilisé comme client d’un tunnel site à site ou d’accès à distance.

* Un PC Linux, un mini-PC ou un serveur x86 exécutant OpenVPN 2.6.0 ou une version ultérieure avec le module DCO pour le noyau.

* Un autre routeur, un NAS ou un autre appareil dont le firmware inclut OpenVPN 2.6.0 ou une version ultérieure avec DCO activé.

### 3.2 Vérifier la compatibilité {#32-compatibility-check}

Assurez-vous que le pair remplit toutes les conditions suivantes.

??? "Condition 1 : OpenVPN 2.6.0 ou version ultérieure et prise en charge de DCO par le noyau"

    Exécutez la commande suivante sur l’appareil.

    ```
    openvpn --version
    ```

    La version doit être **2.6.0 ou ultérieure**, la compilation d’OpenVPN doit inclure la prise en charge de DCO et un module DCO compatible avec le noyau en cours d’exécution doit être disponible. Le numéro de version seul ne suffit pas.

    Dans OpenVPN 2.6, la mention `[DCO]` dans la sortie de la commande indique que la compilation d’OpenVPN prend en charge DCO. Vous devez vérifier séparément que le module est disponible et que le tunnel utilise DCO.

    Sous Linux, démarrez le tunnel et consultez le journal de démarrage d’OpenVPN. Un message tel que `DCO device tun0 opened` confirme qu’OpenVPN a ouvert une interface DCO. Le nom de l’interface peut varier. Si le journal affiche "Kernel support for ovpn-dco missing, disabling data channel offload", la prise en charge requise est absente du noyau et DCO est désactivé.

??? "Condition 2 : l’algorithme de chiffrement est AES-GCM ou CHACHA20-POLY1305"

    DCO accepte uniquement les algorithmes AEAD. Vérifiez le réglage `data-ciphers` ou `cipher` dans les options envoyées par le serveur ou dans le profil client.

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    Sur un routeur GL.iNet, la valeur par défaut du réglage **Encryption Algorithm** est **AES-256-GCM**. Pour OpenVPN 2.6, vérifiez les réglages `data-ciphers` des deux extrémités et assurez-vous que le tunnel négocie un algorithme AEAD pris en charge.

    Si le tunnel utilise un ancien algorithme tel qu’AES-256-CBC, DCO n’est pas utilisé.

??? "Condition 3 : la configuration ne contient aucune option incompatible avec DCO"

    Sur le serveur, réglez **Device Mode** sur **Tun** et utilisez un profil client TUN correspondant. Vérifiez ensuite la configuration locale aux deux extrémités ainsi que les options envoyées par le serveur pour repérer les réglages qui désactivent DCO.

    * `disable-dco`

    * `compress`

    * Toute autre option incompatible avec DCO

    Si une telle option est présente, OpenVPN désactive automatiquement DCO.

**Liste de vérification rapide**

| Point à vérifier | Condition à remplir |
| --- | --- |
| `openvpn --version` | 2.6.0 ou version ultérieure |
| Prise en charge de DCO | La compilation d’OpenVPN prend en charge DCO et un module compatible avec le noyau est disponible. Le journal de démarrage confirme l’utilisation de DCO. |
| Chiffrement du canal de données | AES-GCM ou CHACHA20-POLY1305 |
| Options envoyées par le serveur et profil client | Aucune option incompatible avec DCO, comme `disable-dco` ou `compress` |

### 3.3 Étapes de configuration {#33-setup-steps}

Les étapes sont les mêmes quel que soit l’appareil utilisé comme client.

1. Sur le routeur GL.iNet, accédez à **VPN** -> **OpenVPN Server**. Cliquez sur **Generate Configuration** pour la configuration initiale. Vérifiez que **Device Mode** est réglé sur **TUN** et **Encryption Algorithm** sur **AES-256-GCM**, puis cliquez sur **Export Client Configuration**.
2. Démarrez le serveur OpenVPN.
3. Importez le fichier `.ovpn` sur l’autre appareil et renseignez les identifiants, le cas échéant.
4. Démarrez le tunnel. Chaque appareil vérifie de son côté les conditions de la section [3.2 Vérifier la compatibilité](#32-compatibility-check). Si elles sont remplies, il transfère le traitement du canal de données dans le noyau.

Points à retenir

* **Chaque extrémité vérifie sa propre configuration.** Le client et le serveur OpenVPN doivent chacun prendre en charge DCO et disposer de paramètres de tunnel compatibles.
* **Chaque extrémité utilise DCO indépendamment.** Un appareil utilise DCO si sa configuration et les paramètres négociés pour le tunnel sont compatibles. Si le pair ne prend pas en charge DCO, le tunnel s’établit normalement. Le pair traite les paquets dans l’espace utilisateur, ce qui limite le débit global, tandis que votre appareil continue d’utiliser DCO.
* **Les services VPN publics n’utilisent souvent pas DCO.** De nombreux fournisseurs commerciaux ne l’ont pas activé sur leurs serveurs. Votre routeur peut toujours traiter son canal de données dans le noyau, mais le débit du tunnel reste limité par le traitement en espace utilisateur sur le serveur du fournisseur. Pour utiliser DCO aux deux extrémités, une solution fiable consiste à héberger votre propre serveur, par exemple sur un routeur GL.iNet.

---

Articles associés

* [Client OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [Serveur OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN Data Channel Offload (README officiel)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: Unleashing Superior VPN Performance](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
