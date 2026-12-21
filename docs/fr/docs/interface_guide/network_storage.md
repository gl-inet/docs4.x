# Stockage réseau {#network-storage}

## Introduction {#introduction}

Le stockage réseau permet de partager les fichiers présents sur un lecteur USB ou une carte microSD que vous connectez au routeur. Les appareils du réseau peuvent accéder aux dossiers partagés au moyen d’un protocole de partage de fichiers pris en charge, selon les autorisations d’accès configurées.

Selon le modèle, les routeurs GL.iNet disposent d’un emplacement pour carte microSD (TF), d’un port USB pour les clés USB et les disques durs externes portables, ou des deux. Vous pouvez partager des fichiers via Samba, WebDAV ou DLNA, selon les services pris en charge par votre modèle. Les systèmes de fichiers pris en charge comprennent NTFS, FAT32 et ext4.

!!! Note 

    1. Les disques durs USB peuvent nécessiter davantage de courant que le port USB du routeur ne peut en fournir. Utilisez une alimentation externe si le disque l’exige.

    2. Certains modèles disposent d’un port USB, mais ne prennent pas en charge le stockage réseau en raison de leur mémoire flash interne limitée.

    3. Le panneau d’administration web permet de configurer les dossiers partagés, mais ne propose pas de gestion des fichiers. Pour gérer les fichiers sur votre périphérique de stockage, utilisez un client compatible comme décrit ci-dessous ou l’[application mobile](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}.

## Modèles pris en charge {#supported-models}

Le tableau suivant répertorie les modèles qui prennent en charge le stockage réseau et les services disponibles sur chacun d’eux.

Le stockage réseau n’est pas pris en charge sur les modèles disposant de 32 MB ou moins de mémoire flash interne.

| Modèle de routeur                       | Samba | WebDAV | DLNA | Port USB | Carte MicroSD |
| :------------------------------------- | :---: | :----: | :---: | :------: | :-----------: |
| GL-MT6000 (Fortify)                    | √     | √     | √     | √        | -            |
| GL-MG1300 (Mango 2)                    | √     | -     | -     | √        | -            |
| GL-BE14000 (Flint 4)                   | √     | √     | √     | √        | -            |
| GL-BE10000 (Slate 7 Pro)               | √     | √     | √     | √        | -            |
| GL-E5800 (Mudi 7)                      | √     | √     | √     | √        | -            |
| GL-MT3600BE (Beryl 7)                  | √     | √     | √     | √        | -            |
| GL-MT5000 (Brume 3)                    | √     | √     | √     | √        | -            |
| GL-BE9300 (Flint 3)                    | √     | √     | √     | √        | -            |
| GL-BE6500 (Flint 3e)                   | √     | √     | √     | √        | -            |
| GL-BE3600 (Slate 7)                    | √     | √     | √     | √        | -            |
| GL-X2000 (Spitz Plus)                  | √     | √     | √     | √        | -            |
| GL-MT6000 (Flint 2)                    | √     | √     | √     | √        | -            |
| GL-XE3000 (Puli AX)                    | √     | √     | √     | √        | √            |
| GL-X3000 (Spitz AX)                    | √     | √     | √     | √        | √            |
| GL-MT3000 (Beryl AX)                   | √     | √     | √     | √        | -            |
| GL-MT2500/GL-MT2500A (Brume 2)         | √     | √     | √     | √        | -            |
| GL-AXT1800 (Slate AX)                  | √     | √     | √     | √        | √            |
| GL-AX1800 (Flint)                      | √     | √     | √     | √        | -            |
| GL-A1300 (Slate Plus)                  | √     | √     | √     | √        | -            |
| GL-S1300 (Convexa-S)                   | √     | √     | √     | √        | -            |
| GL-SFT1200 (Opal)<br>**FW 4.8+**     | √     | -     | -     | √        | -            |
| GL-E750V2 (Mudi V2)<br>**FW 4.8+**   | √     | -     | -     | √        | √            |
| GL-AR750S-EXT (Slate)<br>**FW 4.7+** | √     | -     | -     | √        | √            |

## Connecter un périphérique de stockage {#connect-storage-device}

Pour insérer une carte microSD (TF), éteignez le routeur, insérez la carte, puis rallumez le routeur.

Branchez un lecteur USB sur le port USB du routeur. Si le lecteur nécessite une alimentation externe, branchez-la également.

Connectez-vous au panneau d'administration web du routeur et allez dans **APPLICATIONS** -> **Network Storage**.

![network storage](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

Une fois le périphérique de stockage détecté par le routeur, la page affiche ses détails, comme ci-dessous.

![network storage, disk found](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Configurer Samba {#set-up-samba}

1. Activez **Enable Samba**, puis cliquez sur **Apply**.

    ![samba 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN** : activez cette option pour autoriser les appareils du réseau situé côté WAN du routeur à accéder au service Samba.


2. Cliquez sur **Quick Setup Share** pour configurer un dossier partagé.

    ![samba 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. Ajoutez un utilisateur, puis cliquez sur **Next**. Cette étape est ignorée si un compte utilisateur pour le partage de fichiers existe déjà.

    ![samba 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. Cliquez sur l’icône triangulaire pour développer la liste des dossiers. Sélectionnez un dossier à partager, puis cliquez sur **Next**. Pour partager tous les dossiers d’une entrée de stockage, sélectionnez son nom (par exemple, `disk1_part1`).

    ![samba 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. Configurez le dossier partagé.

    Le nouvel utilisateur est ajouté par défaut à **Read-Only User**. Pour lui permettre de modifier ou de supprimer des fichiers, retirez-le de **Read-Only User** et ajoutez-le à **Read-Write User**. Cliquez sur **Apply** pour enregistrer les paramètres.

    Pour des raisons de sécurité, laissez **Anonymous Access** désactivé.

    ![samba 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. Copiez le lien d’accès au dossier.

    La page affiche des liens d’accès pour Windows et les systèmes de type Unix, notamment macOS, Linux, Android et iOS.
    
    Utilisez le lien approprié pour accéder au dossier partagé. Pour les instructions, consultez [Client Samba](#samba-client).

    ![samba 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **Remarque :** Si **Allow Access Samba from WAN** est activé et que vous accédez au dossier partagé depuis le réseau situé côté WAN du routeur, remplacez l’adresse IP LAN du lien d’accès (192.168.8.1 par défaut) par l’adresse IP WAN du routeur, affichée sur la page **INTERNET** du panneau d’administration web.

---

## Configurer WebDAV {#set-up-webdav}

1. Activez **Enable WebDAV**, puis cliquez sur **Apply**.

    ![webdav 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN** : activez cette option pour autoriser les appareils du réseau situé côté WAN du routeur à accéder au service WebDAV.

    * **WebDAV Protocol** : **HTTP** ne chiffre pas le trafic. **HTTPS** chiffre le trafic et utilise un certificat auto-signé.

    * **WebDAV Port** : conservez le port par défaut, sauf s’il entre en conflit avec un autre service. Si vous le modifiez, utilisez un port dans la plage recommandée de 1024–65535.


2. Cliquez sur **Quick Setup Share** pour configurer un dossier partagé.

    ![Configuration rapide du partage WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. Ajoutez un utilisateur, puis cliquez sur **Next**. Cette étape est ignorée si un compte utilisateur pour le partage de fichiers existe déjà.

    ![webdav 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. Cliquez sur l’icône triangulaire pour développer la liste des dossiers. Sélectionnez un dossier à partager, puis cliquez sur **Next**. Pour partager tous les dossiers d’une entrée de stockage, sélectionnez son nom (par exemple, `disk1_part1`).

    ![webdav 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. Configurez le dossier partagé.

    Le nouvel utilisateur est ajouté par défaut à **Read-Only User**. Pour lui permettre de modifier ou de supprimer des fichiers, retirez-le de **Read-Only User** et ajoutez-le à **Read-Write User**. Cliquez sur **Apply** pour enregistrer les paramètres.

    Pour des raisons de sécurité, laissez **Anonymous Access** désactivé.

    ![webdav 5](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. Copiez le lien d’accès au dossier.

    La page affiche des liens d’accès pour Windows et les systèmes de type Unix, notamment macOS, Linux, Android et iOS.
    
    Utilisez le lien approprié pour accéder au dossier partagé. Pour les instructions, consultez [Client WebDAV](#webdav-client).

    ![webdav 6](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **Remarque :** Si **Allow Access WebDAV from WAN** est activé et que vous accédez au dossier partagé depuis le réseau situé côté WAN du routeur, remplacez l’adresse IP LAN du lien d’accès (192.168.8.1 par défaut) par l’adresse IP WAN du routeur, affichée sur la page **INTERNET** du panneau d’administration web.

---

## Configurer DLNA {#set-up-dlna}

1. Activez **Enable DLNA**, puis cliquez sur **Apply**.

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. Modifiez **Share Path** si nécessaire.

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. Connectez un téléviseur compatible DLNA au réseau du routeur, puis utilisez son lecteur multimédia pour rechercher le serveur DLNA.

---

## Client Samba {#samba-client}

=== "Windows"

    L’exemple suivant utilise Windows 11. Les étapes sont similaires sous Windows 10, bien que les options de menu puissent différer.

    Ouvrez l'Explorateur de fichiers, puis faites un clic droit sur **This PC** (dans le volet de gauche). Dans le menu contextuel qui s'affiche, sélectionnez **Show more options** -> **Add a network location**

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    Cliquez sur **Choose a custom network location**, puis sur **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Saisissez le lien d’accès Windows affiché dans les paramètres Samba, puis cliquez sur **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    Saisissez un nom pour cet emplacement réseau, puis cliquez sur **Next**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    Cliquez sur **Finish**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    Si vous y êtes invité, saisissez votre nom d’utilisateur et votre mot de passe de partage de fichiers, puis cliquez sur **OK**.

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Utilisez le Finder pour accéder au dossier partagé via SMB.

    Ouvrez le Finder et sélectionnez **Go** -> **Connect to Server** dans la barre des menus. Collez le lien d’accès pour les systèmes de type Unix affiché dans les paramètres Samba.

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    Lorsque vous y êtes invité, saisissez le nom d’utilisateur et le mot de passe créés lors de la configuration du dossier partagé.
    
    Si **Anonymous Access** est activé, sélectionnez plutôt **Guest**.

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    Cliquez sur **Continue**. Le serveur connecté apparaît dans la barre latérale du Finder.

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    De nombreuses applications Android prennent en charge le partage de fichiers SMB. L’exemple suivant utilise [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    Sur l’écran d’accueil, touchez **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    Touchez **New Location**.
    
    ![Nouvel emplacement dans Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    Touchez **SMB**.

    ![Sélection du service SMB dans Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    Saisissez **Host**, **Username** et **Password**. Si vous utilisez l’accès anonyme, cochez la case **Anonymous**.

    ![Paramètres de connexion SMB dans Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    L’application iOS [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} prend en charge le partage de fichiers SMB. Vous pouvez également utiliser d’autres applications, comme [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Les exemples suivants montrent comment accéder au dossier partagé avec chaque application.

    - Guide pour se connecter à un serveur Samba avec l'application [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"}.

        Ouvrez l’application **Files**. Si vous l’avez supprimée, réinstallez-la depuis l’App Store.

        ![search files on iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        Touchez l’onglet **Browse** en bas de l’écran, puis le bouton **More** (trois points) en haut à droite.
        
        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        Touchez **Connect to Server**. Saisissez le lien d’accès pour les systèmes de type Unix obtenu dans [Configurer Samba](#set-up-samba), puis touchez **Connect**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        Sélectionnez **Registered User** et saisissez votre nom d’utilisateur et votre mot de passe de partage de fichiers dans les champs **Name** et **Password**. Si **Anonymous Access** est activé, sélectionnez plutôt **Guest**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        Touchez **Next** pour vous connecter au serveur et afficher les dossiers partagés disponibles.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        Le serveur connecté apparaît sous **Shared** dans l’onglet **Browse**.

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - Guide pour se connecter à un serveur Samba avec l'application [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

        Touchez le bouton plus en bas à droite.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        Touchez **Add Connection**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        Touchez **Windows SMB**.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        Saisissez un nom pour la connexion dans **Title**, le lien d’accès dans **URL**, et votre nom d’utilisateur et votre mot de passe de partage de fichiers dans **Login** et **Password**. Si **Anonymous Access** est activé, laissez **Login** et **Password** vides.

        Touchez **Done** pour enregistrer la connexion.

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## Client WebDAV {#webdav-client}

=== "Windows"

    De nombreux logiciels prennent en charge WebDAV, par exemple [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}, [WinSCP](https://winscp.net/eng/index.php){target="_blank"}.
    
    L’exemple suivant utilise RaiDrive.

    Cliquez sur le bouton **Add** en haut.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    Dans la zone **Storage**, cliquez sur **NAS** -> **WebDAV**.

    Dans la zone **Address**, cochez ou décochez la case à côté de **Address** pour choisir HTTPS ou HTTP, puis saisissez l’adresse. Utilisez le protocole configuré dans les paramètres WebDAV du routeur.

    Dans la zone **Account**, saisissez votre nom d’utilisateur et votre mot de passe de partage de fichiers. Si **Anonymous Access** est activé sur le routeur, sélectionnez plutôt **Anonymous**.

    Cliquez sur **Connect**. Le dossier partagé apparaît dans l’Explorateur de fichiers sous la lettre de lecteur sélectionnée.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    De nombreuses applications prennent en charge WebDAV, par exemple [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}.

    L’exemple suivant utilise FE File Explorer.

    Cliquez sur le bouton **Add** en haut.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    Sélectionnez **WebDAV**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    Saisissez les paramètres de connexion. Si **Anonymous Access** est activé sur le routeur, laissez **User Name** et **Password** vides. Cliquez sur **Save & Connect**.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    Lors d’une connexion HTTPS, un avertissement de certificat peut apparaître, car le routeur utilise un certificat auto-signé. Vérifiez que l’adresse du serveur correspond à celle de votre routeur avant d’accepter le certificat.

=== "Android"

    De nombreuses applications Android prennent en charge WebDAV. Voici un exemple avec [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}.

    **Remarque :** Cx File Explorer ne prend pas en charge l’accès anonyme pour les connexions WebDAV.

    Sur l’écran d’accueil, touchez **NETWORK**.

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    Touchez **New Location**.
    
    ![Nouvel emplacement dans Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    Touchez **WebDAV**.

    ![Sélection du service WebDAV dans Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    Saisissez **Host**, **Port**, **Username** et **Password**.

    ![Paramètres de connexion WebDAV dans Cx File Explorer](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    De nombreuses applications iOS prennent en charge WebDAV. Voici un exemple avec [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}.

    Touchez le bouton plus en bas à droite.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    Touchez **Add Connection**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    Touchez **WebDAV Server**.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    Saisissez un nom pour la connexion dans **Title**, le lien d’accès dans **URL**, et votre nom d’utilisateur et votre mot de passe de partage de fichiers dans **Login** et **Password**.

    Touchez **Done** pour enregistrer la connexion.

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## Utiliser l'application mobile {#using-mobile-app}

Le panneau d’administration web permet de configurer les dossiers partagés, mais ne propose pas de gestion des fichiers. Vous pouvez utiliser l’[application mobile](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"} pour gérer les fichiers lorsque vous êtes connecté au routeur via le réseau local.

- Lorsque vous vous connectez au routeur via l’application sur le **réseau local**, vous pouvez afficher le périphérique de stockage et sa capacité, et lire et écrire des fichiers.

- Lorsque vous vous connectez au routeur via l’application par le **cloud**, vous pouvez afficher le périphérique de stockage et sa capacité, mais pas lire ni écrire de fichiers.

---

Articles connexes :

- [macOS ne peut pas écrire sur un partage Samba](../faq/macos_cannot_write_samba.md)
- [Utiliser WinSCP pour accéder à vos fichiers partagés](../tutorials/winscp_share_file.md)

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
