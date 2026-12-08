# GoodPAS {#goodpas}

**Remarque** : cette page s’applique au firmware **v4.11.1** et aux versions ultérieures. Si votre appareil utilise une autre version, sélectionnez le guide correspondant ci-dessous.

<div class="gl-link-select" data-label="Version du firmware" data-placeholder="Firmware v4.11.1 et versions ultérieures" markdown="1">

- [Firmware v4.11.0 et versions antérieures](goodpas.md)

</div>

---

Dans la partie gauche du panneau d’administration web, accédez à **CLOUD SERVICES** -> **GoodPAS**.

GoodPAS est une solution d’accès privé à distance de GL.iNet qui associe matériel et logiciel. Sur les routeurs GL.iNet, GoodPAS utilise le protocole AmneziaWG, qui intègre un mécanisme de masquage du trafic pour assurer des connexions stables et sécurisées à distance.

GoodPAS établit des connexions sécurisées entre un nœud principal et un ou plusieurs nœuds clients. Le nœud principal donne accès à son réseau local et sert de point de sortie vers Internet pour les nœuds clients. Leur trafic Internet transite par le réseau du nœud principal et utilise son adresse IP publique.

Les routeurs domestiques et les dongles GoodPAS fonctionnent uniquement comme nœuds principaux. Les routeurs de voyage et les appareils qui exécutent l’application GoodPAS fonctionnent uniquement comme nœuds clients.

Pour associer les nœuds clients au nœud principal, utilisez un code d’accès temporaire fourni par celui-ci. Vous pouvez ainsi accéder à votre réseau domestique en voyage ou en télétravail sans créer de compte ni vous y connecter.

**Remarque** :

1. Pour connecter un appareil qui exécute l’application GoodPAS (nœud client) à un routeur (nœud principal), ce dernier doit utiliser le firmware v4.11.1 ou une version ultérieure.

2. Évitez d’utiliser GoodPAS en même temps que les fonctions suivantes, car des conflits de routage peuvent survenir : OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, Tailscale et Tor.

3. Lorsque GoodPAS est activé, la fonction Network Mode est indisponible.

4. Une fois activé, GoodPAS a la priorité de routage la plus élevée et ne peut pas être mis en cascade avec VPN Client.

    Par exemple, si les routeurs A et B établissent un réseau GoodPAS et que le routeur B sert de nœud de sortie, le trafic GoodPAS accède à Internet via l’adresse IP publique WAN du routeur B, même si VPN Client y est activé. Ce trafic ne transite pas par le tunnel VPN Client du routeur B.

## Configuration rapide {#quick-setup}

Cet exemple utilise **Flint 2 (GL-MT6000)** et **Beryl AX (GL-MT3000)** pour configurer un réseau GoodPAS.

Flint 2 sert de routeur domestique (nœud principal). Beryl AX sert de routeur de voyage (nœud client) et achemine le trafic via Flint 2 pour accéder à Internet.

![Topologie](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Connectez Flint 2 à Internet.

    Connectez-vous au panneau d’administration web de Flint 2, puis ouvrez la page **INTERNET**. Connectez-le à Internet par l’un des moyens pris en charge : Ethernet, répéteur, partage de connexion ou réseau cellulaire.

    Dans l’exemple ci-dessous, Flint 2 est relié au modem du fournisseur d’accès à Internet (Hong Kong Broadband Network Ltd) par un câble Ethernet.

    ![Connexion Internet du routeur domestique](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. Générez un code d’accès.

    Dans le panneau d’administration web de Flint 2, accédez à **CLOUD SERVICES** -> **GoodPAS**. Cliquez sur **Get Started**.

    ![Nœud principal](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    Sous **Client Invitations**, cliquez sur **Generate Access Code**.

    ![Bouton de génération du code d’accès](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    Le code généré permet de connecter à ce nœud principal un routeur de voyage GL.iNet ou un appareil qui exécute l’application GoodPAS.

    Si vous utilisez l’application GoodPAS sur un appareil mobile, vous pouvez aussi scanner le code QR pour vous connecter.

    **Remarque** : le code d’accès est valable **30** minutes. Une fois qu’il a expiré, générez un nouveau code. Vous pouvez avoir jusqu’à 5 codes d’accès en attente à la fois. Si cette limite est atteinte, supprimez un code inutilisé avant d’en générer un autre.

    ![Code d’accès et code QR](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Connectez Beryl AX à Internet.

    Connectez-vous au panneau d’administration web de Beryl AX, puis ouvrez la page **INTERNET**. Connectez-le à Internet par l’un des moyens pris en charge : Ethernet, répéteur, partage de connexion ou réseau cellulaire.

    Dans l’exemple ci-dessous, Beryl AX utilise le partage de connexion d’un iPhone 17 situé à Shenzhen et connecté au réseau de China Unicom dans la province du Guangdong.

    ![Réseau du routeur de voyage](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. Saisissez le code d’accès.

    Dans le panneau d’administration web de Beryl AX, accédez à **CLOUD SERVICES** -> **GoodPAS**. Cliquez sur **Get Started**.

    ![Nœud client](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    Saisissez le code d’accès obtenu à l’étape 2.

    ![Saisie du code d’accès](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    Attendez la fin de la vérification.

    ![Vérification en cours](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    Beryl AX se connecte alors à Flint 2. Vous pouvez désormais naviguer sur Internet de manière sécurisée via votre réseau domestique.

5. Gérez la connexion GoodPAS.

    Sur le routeur de voyage, vous pouvez consulter l’état de la connexion, tester le débit de la liaison et synchroniser les paramètres Wi-Fi.

    ![Connexion établie sur le routeur de voyage](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    Sur le routeur domestique, vous pouvez aussi consulter la liste des appareils connectés et leur durée de connexion, déconnecter des appareils et gérer les codes d’accès expirés.

    ![Client connecté sur le routeur domestique](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## Tester la connectivité {#test-connectivity}

1. Connectez un ordinateur portable ou un smartphone au Wi-Fi de Beryl AX.

2. Ouvrez un navigateur et accédez à [ipcheck.ing](https://ipcheck.ing/){target="_blank"} ou à un autre site qui affiche votre adresse IP publique.

    Le site affiche l’adresse IP publique de Flint 2, ce qui confirme que Beryl AX accède à Internet via Flint 2.

    ![Adresse IP publique de Flint 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Coupez la connexion GoodPAS sur Beryl AX, puis actualisez la page pour relancer la recherche de l’adresse IP.

    Le site affiche alors l’adresse IP publique de Beryl AX, ce qui confirme que Beryl AX accède à Internet via son réseau local.

    ![Adresse IP publique de Beryl AX](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## Tester le débit de la liaison {#link-speed-test}

Utilisez **Link Speed Test** pour mesurer le débit de la liaison GoodPAS entre le nœud principal et le nœud client.

**Remarque** : ce test mesure uniquement le débit de la liaison GoodPAS. Il ne mesure pas le débit de votre accès à Internet.

![Commande de test du débit](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

Cliquez sur **Run Speedtest** et attendez les résultats illustrés ci-dessous.

![Résultats du test de débit](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency** : latence de la connexion, en millisecondes (ms).

- **Link Speed** : débit de la liaison, en mégabits par seconde (Mbps).

- **Last Time** : date et heure du dernier test.

## Synchroniser les paramètres Wi-Fi {#sync-wireless-settings}

**Sync Wireless Settings** permet au routeur de voyage (nœud client) de récupérer les noms (SSID) et les mots de passe des réseaux Wi-Fi du routeur domestique (nœud principal). Les appareils qui disposent déjà de ces identifiants peuvent se connecter sans que vous ayez à saisir un nouveau nom de réseau ou mot de passe.

**Remarque** : cette fonction est réservée aux routeurs configurés comme nœuds clients.

Dans cette section, cliquez sur **Get Now** pour récupérer la liste des réseaux Wi-Fi disponibles sur le réseau domestique.

![Récupération des réseaux Wi-Fi](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

Sélectionnez un ou plusieurs réseaux à synchroniser. Par exemple, sélectionnez uniquement le réseau 5 GHz du routeur domestique pour appliquer son nom Wi-Fi et son mot de passe au réseau 5 GHz du routeur de voyage. Cliquez sur **Sync**.

![Sélection des réseaux à synchroniser](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

Le réseau Wi-Fi synchronisé s’affiche alors dans cette section.

![Réseau Wi-Fi synchronisé](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

Vous pouvez également ouvrir la page **WIRELESS** du routeur de voyage pour vérifier les paramètres Wi-Fi mis à jour. Les réseaux que vous n’avez pas sélectionnés conservent leurs paramètres.

![Paramètres Wi-Fi mis à jour](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. La synchronisation modifie uniquement les réseaux Wi-Fi sélectionnés sur le routeur de voyage. Les appareils connectés à un réseau concerné peuvent se déconnecter et devoir se reconnecter avec les identifiants synchronisés.

    2. La déconnexion ou la réinitialisation de GoodPAS sur le routeur de voyage ne rétablit pas automatiquement les paramètres Wi-Fi précédents. Pour les rétablir, ouvrez la page **WIRELESS** et modifiez-les manuellement.

## Mode d’accès {#access-mode}

Sur le routeur de voyage, développez **Access Mode** pour activer ou désactiver **Visible on LAN** selon vos besoins.

![Option Visible on LAN](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **Enabled** : vos appareils peuvent communiquer directement avec les appareils locaux. Tout le trafic Internet continue à transiter par le tunnel sécurisé. L’accès au réseau local du nœud principal peut toutefois être indisponible.

- **Disabled** : vos appareils sont masqués pour les autres appareils du réseau local où se trouve le nœud client. Les services locaux tels que CarPlay, le partage d’écran et les fonctions domotiques peuvent ne pas fonctionner. Vous pouvez accéder au réseau local du nœud principal et tout le trafic Internet transite par le tunnel sécurisé.

## FAQ {#faq}

1. **Q : Quel est le format du code d’accès dynamique et combien de temps reste-t-il valable ?**

    R : il est composé de 8 lettres majuscules et reste valable **30** minutes.

2. **Q : Puis-je utiliser le même code d’accès sur plusieurs appareils ?**

    R : chaque code d’accès permet de connecter un seul appareil. Pour en connecter un autre, générez un nouveau code.

3. **Q : Que se passe-t-il si je supprime un nœud client de la liste des clients GoodPAS sur le nœud principal ?**

    R : le nœud client se déconnecte de GoodPAS et utilise son réseau local pour accéder à Internet. Pour le reconnecter, générez un nouveau code d’accès sur le nœud principal et saisissez-le sur le nœud client.

4. **Q : Dans quelles circonstances le routeur de voyage passe-t-il en attente ?**

    R : le routeur de voyage passe en attente lorsque le nœud principal perd son accès à Internet.

5. **Q : À quoi sert le bouton Reset en haut à droite de la page GoodPAS du routeur de voyage ?**

    R : ce bouton efface toute la configuration GoodPAS du routeur de voyage et coupe la liaison sécurisée. Le routeur de voyage revient à la page **GoodPAS**. Cette action est irréversible.

    ![Réinitialisation du nœud client](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **Q : Que devient le routeur de voyage si je réinitialise GoodPAS sur le routeur domestique ?**

    R : la réinitialisation de GoodPAS sur le routeur domestique supprime les clients connectés. Ils accèdent alors à Internet via leur réseau local. Le routeur domestique revient à la page **GoodPAS**.

    ![Réinitialisation du nœud principal](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **Q : Pourquoi les appareils qui exécutent l’application GoodPAS ne peuvent-ils pas se connecter à mon routeur domestique ?**

    R : vérifiez que le routeur domestique utilise le firmware v4.11.1 ou une version ultérieure et que le code d’accès est encore valable et n’a pas déjà été utilisé. Si le code a déjà été utilisé ou s’il a expiré, générez-en un nouveau.

---

Vous avez d’autres questions ? Consultez le [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
