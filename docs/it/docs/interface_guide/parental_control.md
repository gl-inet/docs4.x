# Controllo genitori {#parental-control}

Questa pagina si applica al firmware v4.8 e versioni precedenti. Se il dispositivo usa una versione diversa, seleziona la guida corrispondente qui sotto.

<div class="gl-link-select" data-label="Versione del firmware" data-placeholder="Firmware v4.8 e versioni precedenti" markdown="1">

- [Firmware v4.9 e versioni successive](parental_control_v4.9.md)

</div>

---

Sul lato sinistro del pannello di amministrazione web, vai su **APPLICATIONS** -> **Parental Control**.

Il parental control è un modo per proteggere i bambini online bloccando siti web inappropriati e limitando il tempo di utilizzo dei dispositivi. Aiuta a impedire l'accesso a contenuti dannosi, a gestire il tempo davanti allo schermo e a garantire un uso responsabile di Internet da parte dei bambini.

**Nota**: alcuni modelli non supportano Parental Control a causa della memoria insufficiente, ad esempio Mango (GL-MT300N-V2) e Shadow (serie GL-AR300M).

Guarda questo video oppure segui i passaggi qui sotto per configurare Parental Control sui router GL.iNet.

<iframe width="560" height="315" src="https://www.youtube.com/embed/pOyDwQRc3io" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Versione locale {#local-version}

La versione locale è fornita da GL.iNet. Al momento è in beta e non ha costi aggiuntivi. In questa versione, se hai bisogno di filtrare le richieste per applicazione, devi inserire manualmente il dominio.

### Modelli supportati {#supported-models}

??? "Modelli supportati"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Modelli non supportati"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-X300B (Collie)

### Passaggi di configurazione {#setup-steps}

Accedi al pannello di amministrazione web del router e vai su **APPLICATIONS** -> **Parental Control**.

Assicurati che l'orario del router sia corretto. In caso contrario, vai su **SYSTEM** -> **Time Zone** per sincronizzarlo prima.

![router time](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/parental_control_time.png){class="glboxshadow"}

Abilita Parental Control e fai clic su **Apply**.

![parental control, enable](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/parental_control_enable.png){class="glboxshadow"}

- **Block WAN for Unmanaged Devices**: blocca l'accesso a Internet per tutti i dispositivi che non sono presenti nell'elenco di Parental Control.

Poi segui la procedura guidata per impostare Parental Control.

---

Di seguito trovi un caso d'uso di riferimento. Puoi adattare le impostazioni alle tue esigenze.

**Scenario**: i dispositivi del profilo possono accedere a Internet solo per studio dalle 8:00 alle 11:00 nei giorni feriali e per il gaming dalle 18:00 alle 20:00 nei fine settimana. In tutti gli altri orari, l'accesso a Internet è bloccato per impostazione predefinita.

Segui i passaggi qui sotto per configurare Parental Control.

1. Crea un profilo e assegnagli un nome personalizzato.

    ![create a profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_1_create_profile.png){class="glboxshadow"}

2. Seleziona i dispositivi che vuoi gestire. Devi prima collegarli al router. Se non sono ancora stati collegati al router, aggiungili manualmente inserendo i loro indirizzi MAC.

    ![select devices](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_2_select_device.png){class="glboxshadow"}

3. Imposta il limite di accesso.

    Esistono due ruleset predefiniti: **Block Internet Access** e **No Limit**.

    ![default rulesets](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_3_default_rulesets.png){class="glboxshadow"}

    Fai clic su **Add a New Ruleset** per creare altri due ruleset da usare in seguito: **Learning** e **Play**.

    ![add new ruleset](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_4_add_ruleset.png){class="glboxshadow"}

    Specifica il nome del ruleset, ad esempio Learning, il colore e inserisci i siti che vuoi bloccare, quindi fai clic su **Apply**.

    ![create a ruleset 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_5_add_ruleset_learning.png){class="glboxshadow"}

    **Nota**: i nomi di dominio inseriti nella blocklist devono includere anche i sottodomini. Ad esempio, se inserisci `example.com`, saranno inclusi anche eventuali sottodomini, come `subdomain.example.com`.

    Allo stesso modo, crea un altro ruleset. Specifica il nome del ruleset, ad esempio Play, il colore e inserisci i siti che vuoi bloccare, quindi fai clic su **Apply**.

    ![create a ruleset 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_6_add_ruleset_play.png){class="glboxshadow"}

    Dopo l'applicazione, ci saranno in totale quattro ruleset. Assicurati di selezionare **Block Internet Access** come **Default Ruleset**, quindi fai clic su **Finish**.

    ![four rulesets](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_7_four_rulesets.png){class="glboxshadow"}

4. Successivamente, imposta la pianificazione per il profilo. Fai clic su **Go to Set**.

    ![set schedule](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_8_set_schedule.png){class="glboxshadow"}

    Aggiungi il ruleset **Learning** alla pianificazione. Imposta **Execution Time** dalle 8:00 alle 11:00 nei giorni feriali, quindi fai clic su **Apply**.

    ![add schedule learning](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_9_schedule_learning.png){class="glboxshadow"}

5. Verrai quindi reindirizzato alla pagina di modifica del profilo appena creato.

    ![profile created](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_10_profile_created.png){class="glboxshadow"}

    Scorri verso il basso e vedrai che è stata creata una pianificazione. Fai clic sull'icona dell'ingranaggio in alto a destra e seleziona **Add Schedule**.

    ![profile add schedule](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_11_add_schedule.png){class="glboxshadow"}

6. Aggiungi un altro ruleset, **Play**, alla pianificazione. Imposta **Execution Time** dalle 18:00 alle 20:00 nei fine settimana, quindi fai clic su **Apply**.

    ![add schedule play](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_12_schedule_play.png){class="glboxshadow"}

    Il ruleset **Play** verrà quindi aggiunto alla pianificazione.

    ![schedules](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_13_schedules.png){class="glboxshadow"}

    **Nota**: la linea rossa tratteggiata indica l'ora corrente.

    Puoi anche modificare il tempo di esecuzione facendo clic su un determinato ruleset nella pianificazione.

    ![edit schedule](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_14_schedule_edit.jpg){class="glboxshadow"}

7. Fai clic su **Parental Control** in alto per tornare alla pagina Parental Control.

    ![parental control page](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_15_parental_control.png){class="glboxshadow"}

    Vedrai la configurazione finale. Il parental control è ora attivo in base alla pianificazione. Puoi modificare i profili e i ruleset esistenti oppure aggiungerne di nuovi secondo necessità.

    ![final configuration](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/guide/guide_16_final_config.png){class="glboxshadow"}

### Risoluzione dei problemi {#troubleshooting}

Se le impostazioni configurate non hanno effetto, verifica le seguenti possibili cause.

1. Problema di cache DNS.

    Browser e sistemi operativi mantengono una cache DNS, quindi le modifiche di configurazione potrebbero richiedere del tempo per avere effetto. Svuota la cache DNS per applicare subito le modifiche. Per i passaggi da seguire su ciascun dispositivo, consulta [Come svuotare la cache DNS](https://dnsfresh.com/flush-dns#devices){target="_blank"}.

2. La pianificazione del profilo non è ancora iniziata.

3. Il nome di dominio inserito potrebbe essere errato.

    Il dominio pubblico di un sito web è facile da trovare, ma i domini API usati dalle app spesso non sono pubblici. Per individuare il dominio corretto, usa uno strumento di cattura pacchetti come Wireshark oppure cerca le informazioni di dominio pertinenti.

    Ad esempio, per bloccare `www.google.com`, usare `google.com` è più efficace che usare `www.google.com`.

4. Il dispositivo di destinazione usa un indirizzo MAC casuale per ogni connessione di rete, impedendo l'applicazione delle regole di accesso. Disattiva l'indirizzo MAC casuale sul dispositivo di destinazione, quindi aggiungi di nuovo il dispositivo al tuo profilo.

## Versione Bark {#bark-version}

Questa guida si applica al firmware v4.8 e precedenti. Per le versioni successive, consulta [Bark](bark.md).

Il servizio [Bark](https://www.bark.us/){target="_blank"} può aiutarti a proteggere il mondo digitale dei tuoi figli e a offrire una protezione online completa. In genere richiede un abbonamento a pagamento. Tuttavia, grazie alla nostra partnership con Bark, GL.iNet offre gratuitamente il piano Bark Home **su modelli di router selezionati**, fornendo monitoraggio avanzato e avvisi senza costi aggiuntivi.

**Nota**:

1. Il servizio Bark è disponibile **solo negli Stati Uniti, in Australia e in Sudafrica**. Fai clic [qui](https://support.bark.us/hc/en-us/articles/360049965072-International-availability){target="_blank"} per i dettagli.

2. Le due versioni di Parental Control non possono essere abilitate contemporaneamente. Abilitandone una, l'altra verrà disattivata automaticamente.

### Modelli supportati {#supported-models_1}

??? "Modelli supportati"
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)

??? "Modelli non supportati"
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-X300B (Collie)

### Passaggi di configurazione {#setup-steps_1}

Accedi al pannello di amministrazione web del router e vai su **APPLICATIONS** -> **Parental Control**.

Seleziona la versione Bark.

![switch_versions](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/switch_versions.png){class="glboxshadow"}

Attiva l'interruttore per abilitare Bark, quindi fai clic su **Apply**.

![bark_enable](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_enable.png){class="glboxshadow"}

Successivamente, associa il dispositivo al tuo account Bark. Fai clic su **Device Pairing Link** oppure [qui](https://www.bark.us/app/signup/?ref=glinet&home=glinet) per associare questo router al tuo account Bark.

![bark_pairing_link](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_pairing.png){class="glboxshadow"}

Verrai reindirizzato al sito web di Bark. Segui le istruzioni sullo schermo per accedere, associare il dispositivo, creare un profilo e completare la configurazione iniziale.

![bark_welcome_page](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_welcome.png){class="glboxshadow"}
<small>(Accesso a Bark)</small>

![bark_set_up](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_setup.png){class="glboxshadow"}
<small>(Dispositivo associato)</small>

![bark_set_up](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_create_profile.png){class="glboxshadow"}
<small>(Creazione di un profilo)</small>

![bark_set_up](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_get_started.png){class="glboxshadow"}
<small>(Configurazione iniziale)</small>

Una volta che il dispositivo si connette ai servizi Bark Cloud ed è associato al tuo account, il pannello di amministrazione web del router verrà visualizzato come segue.

![bark_paired](https://static.gl-inet.com/docs/router/en/4/interface_guide/parental_control/bark_paired.png){class="glboxshadow"}

Fai clic su **Go to Bark** oppure [qui](https://www.bark.us/app/children/?ref=glinet&home=glinet){target="_blank"} per accedere alla dashboard di Bark e configurare le regole di parental control.

Poiché GL.iNet non è il fornitore di questo servizio, se riscontri problemi durante l'uso di Bark, contatta direttamente il [supporto tecnico di Bark](https://www.bark.us/contact-us/?ref=glinet&home=glinet){target="_blank"} per assistenza.

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
