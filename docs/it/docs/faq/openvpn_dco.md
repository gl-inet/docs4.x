# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) è una funzione di accelerazione di OpenVPN. Quando è in uso, la cifratura e la decifratura dei pacchetti avvengono nel kernel anziché nel processo OpenVPN in spazio utente. Questo aumenta notevolmente la velocità di trasferimento della VPN e riduce l’utilizzo della CPU del dispositivo.

Questa pagina spiega che cos’è OpenVPN DCO, come funziona sui router GL.iNet e come verificare se un dispositivo lo supporta.

## 1. Che cos’è OpenVPN DCO {#1-what-is-openvpn-dco}

Una connessione OpenVPN si compone di due parti.

* **Canale di controllo** – handshake TLS, autenticazione, negoziazione delle chiavi e gestione della sessione.

* **Canale dati** – cifratura, decifratura e inoltro di ogni pacchetto che attraversa il tunnel.

Tradizionalmente, entrambe le parti vengono eseguite nel processo `openvpn` in spazio utente. Ogni pacchetto viene copiato dal kernel al processo OpenVPN per essere cifrato o decifrato, quindi viene ricopiato nel kernel e inoltrato. La doppia copia e l’elaborazione in un unico thread sono il motivo principale per cui la velocità di OpenVPN è generalmente limitata a qualche centinaio di Mbps, anche su hardware veloce.

OpenVPN DCO (Data Channel Offload, scritto anche `ovpn-dco`) sposta il **canale dati** nel kernel tramite un modulo dedicato. Il processo `openvpn` in spazio utente mantiene solo il **canale di controllo** e funge da applicazione del piano di controllo.

* I pacchetti vengono cifrati, decifrati e inoltrati direttamente nello spazio kernel, senza passare per il processo in spazio utente.

* L’elaborazione può essere distribuita fra più core della CPU, superando il limite imposto da un singolo processo.

* I certificati, l’autenticazione e la segretezza perfetta in avanti (Perfect Forward Secrecy) continuano a funzionare come prima. Il canale dati deve usare un algoritmo di cifratura AEAD supportato.

La tabella riassume le differenze.

| | OpenVPN senza DCO | OpenVPN con DCO |
| --- | --- | --- |
| Canale dati | Spazio utente (processo `openvpn`) | Spazio kernel (modulo DCO del kernel) |
| Canale di controllo | Spazio utente | Spazio utente (invariato) |
| Copie dei pacchetti | Dal kernel allo spazio utente e ritorno | Minime, all’interno del kernel |
| Utilizzo di più core | Un solo thread, limitato a un core della CPU | Elaborazione parallela su più core della CPU |
| Cifratura del canale dati | Algoritmi AEAD e algoritmi compatibili non AEAD | Solo AEAD, come AES-GCM o CHACHA20-POLY1305 |
| Velocità di trasferimento tipica | Centinaia di Mbps | Fino a diversi Gbps, a seconda dell’hardware |

OpenVPN DCO richiede **OpenVPN 2.6.0 o successivo** e un modulo DCO compatibile con il kernel. Se la configurazione contiene un’opzione incompatibile con DCO, come la compressione, OpenVPN può disattivare DCO e utilizzare il canale dati tradizionale in spazio utente.

## 2. OpenVPN DCO sui router GL.iNet {#2-openvpn-dco-on-glinet-routers}

### 2.1 Vantaggi {#21-benefits}

Sui router GL.iNet, OpenVPN DCO è integrato nel firmware e non richiede l’installazione di pacchetti aggiuntivi. Se il firmware include la funzione e il tunnel negoziato con l’altro dispositivo è compatibile con DCO, il router gestisce il canale dati nel kernel.

* **Velocità di trasferimento OpenVPN molto più elevata.** A seconda del modello, OpenVPN può raggiungere diverse centinaia di Mbps e fino a 1.5 Gbps, risultando adatto alle connessioni a banda larga da un gigabit.

* **Carico minore sulla CPU e latenza più bassa.** La cifratura non occupa più tutta la CPU, quindi il router resta reattivo e le altre funzioni (Wi-Fi, blocco degli annunci e statistiche sul traffico) continuano a funzionare normalmente.

* **Maggiore stabilità nelle sessioni prolungate.** L’elaborazione in spazio kernel evita i colli di bottiglia del processo in spazio utente quando il traffico è intenso. Questo è utile per i collegamenti da sito a sito e per i tunnel sempre attivi.

DCO si applica sia quando il router GL.iNet funge da **client OpenVPN** (si connette a un servizio VPN o a un server remoto), sia quando funge da **server OpenVPN** (accetta connessioni da client remoti).

La velocità di OpenVPN dipende anche dal dispositivo all’altro capo del tunnel. Se questo dispositivo non supporta DCO, elabora i pacchetti in spazio utente e limita la velocità del tunnel.

### 2.2 Modelli supportati {#22-supported-models}

OpenVPN DCO è disponibile sui router GL.iNet aggiornabili al **firmware v4.8 o successivo**. Questi modelli includono già **OpenVPN 2.6.0 o successivo**, la versione minima richiesta per DCO.

??? "Modelli supportati"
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

    **Nota**: I modelli contrassegnati con ※ supportano OpenVPN DCO a partire dal firmware beta v4.8.2.

??? "Modelli non supportati"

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

### 2.3 Come attivarlo {#23-how-to-enable-it}

Sui router GL.iNet supportati, OpenVPN DCO è integrato nel firmware e viene utilizzato automaticamente.

Se il router GL.iNet soddisfa tutti i requisiti qui sotto, usa DCO automaticamente ogni volta che viene stabilito un tunnel OpenVPN. L’altro dispositivo verifica indipendentemente se può usare DCO. Consulta [3.2 Verifica della compatibilità](#32-compatibility-check).

1. Usa un modello supportato. Consulta [2.2 Modelli supportati](#22-supported-models).
2. Aggiorna il firmware alla versione v4.8 o a una versione successiva.
3. Configura il [client OpenVPN](../interface_guide/openvpn_client.md) o il [server OpenVPN](../interface_guide/openvpn_server.md) sul router GL.iNet.
4. Usa la modalità **Tun** con un profilo client TUN corrispondente. Mantieni l’algoritmo di cifratura predefinito **AES-256-GCM** o usa un altro algoritmo AEAD supportato, come CHACHA20-POLY1305. Controlla se il profilo contiene opzioni incompatibili con DCO, come `compress` o `disable-dco`.

## 3. OpenVPN DCO su altri dispositivi {#3-openvpn-dco-on-other-devices}

### 3.1 Scenario tipico {#31-typical-scenario}

Un caso tipico consiste nell’usare il router GL.iNet come **server OpenVPN** (a casa, in ufficio o su un router da viaggio con un IP pubblico), quindi importare il file di configurazione del client esportato in un altro dispositivo che supporta OpenVPN DCO, ad esempio:

* un altro router GL.iNet, usato come client del tunnel da sito a sito o di accesso remoto

* un PC Linux, un mini PC o un server x86 su cui è in esecuzione OpenVPN 2.6.0 o successivo con il modulo DCO del kernel

* un altro router, un NAS o un dispositivo il cui firmware include OpenVPN 2.6.0 o successivo con DCO attivato

### 3.2 Verifica della compatibilità {#32-compatibility-check}

Assicurati che il dispositivo all’altro capo del tunnel soddisfi tutte le condizioni seguenti.

??? "Condizione 1. OpenVPN 2.6.0 o successivo con un modulo DCO compatibile con il kernel"

    Esegui questo comando sul dispositivo.

    ```
    openvpn --version
    ```

    Devono essere soddisfatti tre requisiti. La versione deve essere **2.6.0 o successiva**, la build di OpenVPN deve supportare DCO e deve essere disponibile un modulo DCO compatibile con il kernel in esecuzione.

    In OpenVPN 2.6, l’indicatore `[DCO]` nell’output del comando indica che la build di OpenVPN supporta DCO. La disponibilità del modulo del kernel e l’uso di DCO nel tunnel vanno verificati separatamente.

    Su Linux, avvia il tunnel e controlla il registro di avvio di OpenVPN. Un messaggio come `DCO device tun0 opened` conferma che OpenVPN ha aperto un’interfaccia DCO. Il nome dell’interfaccia può variare. Se nel registro compare il messaggio "Kernel support for ovpn-dco missing, disabling data channel offload", manca il supporto necessario nel kernel e DCO è disattivato.

??? "Condizione 2. L’algoritmo di cifratura è AES-GCM o CHACHA20-POLY1305"

    DCO supporta solo gli algoritmi di cifratura AEAD. Controlla l’impostazione `data-ciphers` o `cipher` nelle opzioni inviate dal server o nel profilo client.

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    Sui router GL.iNet, l’impostazione predefinita di **Encryption Algorithm** è **AES-256-GCM**. In OpenVPN 2.6, controlla le impostazioni `data-ciphers` ai due estremi del tunnel e verifica che venga negoziato un algoritmo AEAD supportato.

    Se il tunnel è configurato con un algoritmo precedente, come AES-256-CBC, DCO non viene usato.

??? "Condizione 3. La configurazione non contiene opzioni incompatibili con DCO"

    Imposta **Device Mode** su **Tun** sul server e usa un profilo client TUN corrispondente. Controlla quindi la configurazione locale di ciascun dispositivo e le opzioni inviate dal server per individuare le impostazioni che disattivano DCO.

    * `disable-dco`

    * `compress`

    * Qualsiasi altra opzione incompatibile con DCO

    Se una di queste opzioni è presente, OpenVPN disattiva DCO automaticamente.

**Riepilogo delle verifiche**

| Verifica | Requisito |
| --- | --- |
| `openvpn --version` | 2.6.0 o successivo |
| Supporto DCO | La build di OpenVPN supporta DCO, è disponibile un modulo del kernel compatibile e i registri di avvio confermano l’uso di DCO |
| Cifratura del canale dati | AES-GCM o CHACHA20-POLY1305 |
| Opzioni inviate dal server e profilo client | Nessuna opzione `disable-dco`, `compress` o altrimenti incompatibile con DCO |

### 3.3 Procedura di configurazione {#33-setup-steps}

I passaggi sono gli stessi per qualsiasi dispositivo usato come client.

1. Sul router GL.iNet, vai su **VPN** -> **OpenVPN Server**. Fai clic su **Generate Configuration** per la configurazione iniziale. Verifica che **Device Mode** sia impostato su **TUN** e **Encryption Algorithm** su **AES-256-GCM**, poi fai clic su **Export Client Configuration**.
2. Avvia il server OpenVPN.
3. Importa il file `.ovpn` nell’altro dispositivo insieme alle eventuali credenziali.
4. Avvia il tunnel. Ciascun dispositivo verifica autonomamente le condizioni descritte in [3.2 Verifica della compatibilità](#32-compatibility-check). Se le soddisfa, trasferisce il canale dati al kernel.

* **Ciascun dispositivo verifica la propria configurazione.** Il client e il server OpenVPN devono entrambi supportare DCO in locale e usare impostazioni del tunnel compatibili.
* **Ciascun dispositivo trasferisce il canale dati al kernel in modo indipendente.** Un dispositivo usa DCO quando la propria configurazione e le impostazioni negoziate per il tunnel sono compatibili. Se l’altro dispositivo non supporta DCO, il tunnel si stabilisce comunque e il tuo dispositivo continua a usare DCO. L’altro dispositivo elabora i pacchetti in spazio utente e limita la velocità complessiva.
* **Molti servizi VPN pubblici non utilizzano DCO.** Molti fornitori commerciali non lo hanno attivato sui propri server. Il router può comunque usare DCO, ma l’elaborazione in spazio utente sul server del fornitore limita la velocità del tunnel. Per usare DCO da entrambe le parti, una scelta affidabile è ospitare il proprio server, per esempio su un router GL.iNet.

---

Articoli correlati

* [Client OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [Server OpenVPN](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN data channel offload (README ufficiale)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: Unleashing Superior VPN Performance](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

Hai ancora domande? Visita il nostro [forum della community](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
