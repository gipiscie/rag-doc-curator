## Executive Summary

Questo documento definisce la soluzione tecnico-funzionale per la fatturazione dei servizi a valore aggiunto (VAS) in Net@Suite, includendo casi periodici, one-shot e rateizzati. Ãˆ rivolto principalmente a progettisti, sviluppatori e referenti GDP coinvolti in analisi, implementazione e validazione. Il contesto operativo integra processi CRM e Billing, con gestione di forniture VAS correlate o indipendenti da GAS/EE e con requisiti tracciati per prioritÃ . La soluzione introduce parametri, regole di selezione, calcolo, emissione e reportistica dedicati, mantenendo coerenza con i flussi applicativi esistenti. L'adozione richiede prerequisiti di piattaforma, linea prodotto VAS e corretta parametrizzazione di gruppi, formule e variabili contrattuali. Le principali limitazioni riguardano l'assenza di automatismi non esplicitamente previsti, la dipendenza dal perimetro Net@Suite e la necessitÃ  di validare con SME elementi non completamente specificati.
# AGGIORNAMENTI DELLA VERSIONE

| **Versione** | **Data** | **Motivo** | **Modifiche** |
|---|---|---|---|
| **1** | 14/11/2016 | Gestione forniture VAS Fase 1 | n.a. |
| **2** | 20/06/2017 | VAS Fase 2 | Aggiunte Sez. 5.10, 5.11, 5.12, 5.13 |
| **3** | 20/09/2017 | Completamento parametrizzazione VAS Fase 2 | Aggiunta Sez. 5.11.1.4; Modificata Sez. 5.11.1.2 |
| **4** | 22/09/2017 | Revisione formale | Modificate Sez. 5.10.1, 5.11.1, 5.12.1 |
| **5** | 09/08/2018 | Introduzione dettagli di parametrizzazione per vendita VAS con quantitA  maggiore di uno | Modificata Sez. 5.4.1 |
| **6** | 06/09/2018 | Modifica utilizzo asse CBL_FTEL su parametro BIL_SEZIONALI | Modificata Sez. 5.12.1.1 |
| **7** | 11/10/2019 | Introdotta la possibilitA  di lanciare il report VAS sulla base dati in prova | Modificata Sez. 5.10 |

## Scopo

Questo documento descrive la soluzione tecnico-funzionale da implementare sui sistemi Net@SIU per la gestione della fatturazione dei servizi a valore aggiunto (VAS), con riferimento ai requisiti approvati e tracciati.

## Contesto

La soluzione riguarda il prodotto Net@Suite e la sua integrazione con i processi di CRM (Customer Relationship Management) e Billing per gestire forniture VAS periodiche e one-shot, correlate o meno a forniture GAS/EE. Il documento costituisce input per progettazione e sviluppo dopo validazione con GDP (acronimo non espanso nel testo sorgente).

## Prerequisiti

- DisponibilitA  di Net@Suite e Net@CRM SMART per i processi VAS.
- Esistenza della linea prodotto VAS e delle relative forniture attive nei casi d'uso descritti.
- DisponibilitA  delle parametrizzazioni richieste (gruppi VAS, regole/formule, variabili contrattuali) dove previste nelle singole funzionalitA .

## Limitazioni

- La fatturazione VAS resta integrata nel perimetro Net@Suite.
- Non sono previsti automatismi di selezione/ribaltamento parametri oltre quelli esplicitamente indicati.
- Dove il testo non espande una sigla o non dettaglia una regola operativa, il significato resta da validare con SME.

# SCOPO

Obiettivo del presente documento A  fornire al progettista/sviluppatore la descrizione tecnico-funzionale di dettaglio della soluzione da implementare sui sistemi Net@SIU per la realizzazione della nuova richiesta.

Il documento Analisi Funzionale viene redatto dopo l'approvazione dell'attivitA . A tal riguardo la soluzione deve essere descritta con esplicito riferimento ai requisiti codificati ed indicati nel documento di Analisi e Specifica dei Requisiti

Il documento Analisi Funzionale viene condiviso anche con il GDP e approvato dallo stesso, quindi, una volta validato nel contenuto, sarA  d'input per le attivitA  di progettazione e sviluppo.

A fronte di requisiti che necessitano di funzionalitA  afferenti a piA1 prodotti, si redigono documenti di analisi funzionale distinti per prodotto (Es. modifica che impatta su Net@SIU e su Net@Intelligence)

A fronte di requisiti che necessitano di funzionalitA  afferenti allo stesso prodotto, ma coinvolgono piA1 aree di sviluppo, potrebbe verificarsi l'eventualitA  di redigere piA1 documenti di analisi funzionale ognuno per l'area di pertinenza. Questa eventualitA  sarA  valutata caso per caso. (es. Crm e Billing per il Net@SIU)

# GLOSSARIO

 **Sigla** **Descrizione**

# RIFERIMENTI

Allegati documenti di Requisiti Funzionali e Allegato Tecnico della soluzione proposta.

# DESCRIZIONE GENERALE

Viene adeguato il prodotto Net@Suite per permette la fatturazione di servizi a valore aggiunto (VAS). Quando si parla di forniture VAS si intende forniture che fatturano materiale consumabile, come lampadine, biciclette, batterie etc o servizi come abbonamenti, manutenzioni periodiche etc.

I VAS vengono fatturati su una fornitura a parte, con un PDR fittizio, collegati alle forniture GAS o ELETTRICO (EE).

Ogni servizio VAS corrisponde ad una nuova fornitura. Non si associano nel tempo opzioni diverse ad una unica fornitura.

Lo stesso servizio VAS puA2 essere acquistato piA1 volte nel tempo, ma questo corrisponde alla creazione di diverse forniture.

I VAS sono periodici, cioA  fatturati ogni tot tempo (abbonamenti etc.), oppure one-shot (come acquisto lampadine). Gli acquisti one-shot possono essere anche rateizzati. Una fornitura che fattura un VAS one-shot, viene chiusa automaticamente al termine del pagamento.

Le forniture VAS one-shot rateizzate possono essere chiuse anticipatamente, con il pagamento di tutte le rate rimanenti. Le forniture VAS periodiche possono essere chiuse dal cliente quanto non desidera piA1 usufruire dei servizi.

Una fornitura VAS in genere A  fatturata insieme alla fornitura GAS/ELETTRICO collegata, e per questo si usano gruppi VAS consistenti (stessi assi) con i gruppi gas/elettrico. La fatturazione VAS A  decisa dal cliente, e non avviene automaticamente.

## Pre-requisiti della soluzione.

Net@Suite e Net@CRM SMART per i processi introdotti per le forniture VAS.

## Vincoli della soluzione.

La fatturazione dei VAS sarA  integrata all'interno di Net@Suite.

## Matrice Di Sintesi Dei Requisiti

 **[CODICE]{.mark}** **[TITOLO]{.mark}** **[PROCESSO IMPATTATO]{.mark}** **[CLASSE DI PRIORITA']{.mark}** **CODICE_REQ_CORRELATO**
 RQ1 Attivazione VAS Processi MUST 

 RQ2 Controlli su variazioni contrattuali causa VAS Processi MUST 

 RQ3 Gestione cardinalitA  VAS Contratti MUST 

 RQ4.1 Cadenza di fatturazione VAS Fatturazione MUST 

 RQ4.2 Aggregazione fatturazione VAS e fatturazione GAS / EE Contratti MUST 

 RQ4.3 Periodo di fatturazione VAS Fatturazione MUST 

 RQ4.4 Fatturazione rateizzata Fatturazione MUST 

 RQ4.5 Fatturazione periodica Fatturazione MUST 

 RQ4.6 Scontistica incrociata Contratti / Tariffario / Fatturazione SHOULD 

 RQ4.7 Requisiti avanzati di applicabilitA  scontistica incrociata Contratti / Tariffario / Fatturazione MAY 

 RQ4.8 Conguagli Tariffari Fatturazione MAY 

 RQ4.9 Annullamento/rettifica documenti Annullamento MAY 

 RQ5.1 Uscita VAS Processi / Tariffario MUST 

 RQ5.2 Completamento fatturazione rateizzata Fatturazione MUST 

 RQ5.3 Uscita GAS / EE Processi / Tariffario MUST 

 RQ5.4 Penali per uscita anticipata Tariffario / Fatturazione SHOULD 

 RQ5.5 Trasferimento del credito Credito MAY 

 RQ6 Fatturazione one-shot VAS Fatturazione MUST 

 RQ7 Stampa Bollette STABO MUST 

 RQ8 Gestione del credito Credito MUST 

 RQ9 Reportistica Report SHOULD 

 RQ10 Integrazione Integrazione MAY 

 RQ11.1 Caricamento massivo VAS Processi MUST 

 RQ11.2 Attivazione scontistica incrociata da caricamento massivo VAS Processi MUST 

## Sintesi delle FunzionalitA  Impattate/Da Realizzare

 **[Codice FunzionalitA ]{.mark}** **[Descrizione dell'Intervento]{.mark}**
 BIL_01 Parametri di fatturazione

 BIL_02 Emissione da calendario di fatturazione

 BIL_03 Emissione da sportello

 BIL_04 Calcolo e selezione furniture

 BIL_05 Post-fatturazione

 BIL_06 Annullamento/Rettirica

 STB_01 Stampa bollette

 BIL_07 Conguagli Tariffari

 CRD_01 Gestione Credito

 BIL_08 Nuovo report "Dettaglio VAS"

 BIL_09 Fatturazione condizionale penale

 BIL_10 Impostazione sezionale di numerazione

 BIL_11 Supporto a processi CRM per applicazione sconto incrociato

# SOLUZIONE.

Di seguito vengono dettagliati gli interventi sul prodotto per soddisfare i requisiti del cliente.

## BIL_01 - Parametri di fatturazione

Attualmente la popup dei parametri di fatturazione gestisce molti campi non significativi per la fatturazione dei VAS. Si prevede di gestire i soli attributi necessari per la fatturazione delle forniture VAS con un'apposita nuova popup.

Non si prevede l'aggiunta di una nuova tabella di parametrizzazione, ma i nuovi attributi vengono memorizzati nella stessa tabella su cui vengono memorizzati ad oggi i parametri di fatturazione "classici".

### Descrizione di dettaglio della funzionalitA

Viene rilasciata una nuova popup di inserimento parametri di fatturazione per gruppi VAS.

Figura 1 -- Gestione parametro fatturazione VAS

Tale popup viene aperta solo se richiamata da un gruppo con tipo gruppo VAS.

Viene rilasciato l'inserimento del seguente nuovo tipo gruppo VAS.

CBL_TIPI_GRUPPI

 **TIPG_TIPO_GRUPPO_COD** **TIPG_DESCRIZIONE** **TIPG_STORICO_ID**
 VAS FATTURAZIONE VAS VAS

L'associazione di una fornitura VAS ad un gruppo di tipo VAS avverrA  con le attuali logiche di prodotto; non si prevede al momento la necessitA  di implementare nuovi assi di parametrizzazione gruppi.

La popup dei parametri di fatturazione specifica per i gruppi di tipo VAS deve consentire la scelta dei relativi schemi di parametri di fatturazione. Per garantire che la popup dei parametri di fatturazione VAS selezioni i soli schemi VAS, si prevede l'aggiunta dell'attributo del tipo gruppo sulla tabella degli schemi. L'attributo del tipo gruppo non sarA  visualizzato in form ma verrA  valorizzato in automatico con il valore "VAS" (per tutti gli altri schemi non VAS l'attributo sul tipo gruppo sarA  NULL).

Di seguito si riporta un esempio della nuova form di parametrizzazione degli schemi di parametri di fatturazione per gruppi di tipo VAS.

Figura 2 -- Gestione schema parametro fatturazione VAS

Il nuovo attributo "forniture VAS da selezionare" ci permette di non dover definire tanti gruppi quanti sono i gruppi di fatturazione.

A possibile definire gruppi VAS a seconda delle tipologie di VAS che si fatturano (analogamente ai prodotti VAS che vengono gestiti). Con questa parametrizzazione A  possibile definire parametri di fatturazione differenti per tipologia di VAS e quindi fatturare periodi differenti in una stessa emissione.

Es.

- prodotto Bicicletta Ya Gruppo VAS bicicletta

- prodotto Led Ya Gruppo VAS led

- prodotto Abbonamento Sky Ya Gruppo VAS sky

In alternativa si puA2 definire un unico gruppo VAS su cui associare tutte le forniture VAS indipendentemente dalla loro tipologia. Parametrizzazione piA1 vincolante in quanto fatturerA2 lo stesso periodo per tutte le tipologie di VAS.

### Pre-requisiti della funzionalitA .

Esistenza della linea prodotto VAS.

### Vincoli della funzionalitA .

Nel caso in cui si volesse parametrizzare un solo gruppo di tipo VAS, non si riuscirebbe a distinguere VAS consumabili da VAS periodici e quindi tutti i VAS verrebbero fatturati con gli stessi parametri di fatturazione, e quindi lo stesso periodo.

Occorre quindi parametrizzare gruppi differenti per riuscire ad inserire parametri di fatturazione diversi a seconda delle tipologie di VAS che si vuole fatturare.

## BIL_02 - Emissione da Calendario

Tramite emissione da calendario sarA  possibile fatturare forniture associate a:

- Gruppo di fatturazione calendarizzato

- Gruppo VAS calendarizzato

Per fatturare forniture VAS sarA  necessario associare all'emissione i/il gruppi/o di tipo VAS e valorizzare il nuovo attributo "forniture VAS da selezionare" sui parametri di fatturazione in modo opportuno.

### Descrizione di dettaglio della funzionalitA

A possibile associare ad una emissione gruppi VAS insieme a gruppi di fatturazione (F), a patto che tutti i gruppi appartengano allo stesso calendario di fatturazione.

I controlli effettuati in fase di assegnazione emissione ai gruppi sono i seguenti:

- raggruppamento (TIGR_RAGGRUPPAMENTO) deve essere uguale

- non si puA2 selezionare lo stesso gruppo piA1 volte

- i gruppi selezionati devono appartenere allo stesso calendario

SarA  possibile generare le seguenti emissioni:

- Solo gruppi F (as-is) Ya non si vedono i parametri di fatturazione VAS in quanto sul tipo gruppo F o altro, si apre la popup relativa ai parametri di fatturazione "classici". Si fatturano le sole forniture associate al gruppo F (le forniture VAS non avranno mai un gruppo F).

- Gruppi F e Gruppi VAS Ya sui gruppi di tipo VAS si aprirA  la nuova popup con i parametri di fatturazione significativi ed il nuovo attributo "Forniture VAS da selezionare".

 - T = Tutte le forniture associate al gruppo VAS verranno selezionate sull'emissione

 - C = Solo forniture correlate a forniture selezionate; non verranno selezionate tutte le forniture associate al gruppo VAS, ma solo quelle correlate a forniture GAS/EE selezionate tramite gruppo di fatturazione sull'emissione.

 - N = solo forniture non correlate ad altre forniture; non verranno selezionate tutte le forniture associate al gruppo VAS, ma solo quelle non correlate ad alcuna fornitura GAS/EE, indipendentemente dalla presenza della fornitura GAS/EE nel gruppo associato all'emissione.

- Solo gruppi VAS Ya in questa casistica il nuovo attributo dei parametri di fatturazione "Forniture VAS da selezionare", potrA  assumere i seguenti valori (C viene disabilitato):

 - T = Tutte le forniture associate al gruppo VAS verranno selezionate sull'emissione

 - N = solo forniture non correlate ad altre forniture; non verranno selezionate tutte le forniture associate al gruppo VAS, ma solo quelle non correlate ad alcuna fornitura GAS/EE, indipendentemente dalla presenza della fornitura GAS/EE nel gruppo associato all'emissione.

Nel caso in cui un'emissione abbia associato piA1 gruppi, i parametri di fatturazione si possono impostare sia a livello di gruppo che a livello di emissione. Nel caso in cui si dovessero inserire i parametri di fatturazione a livello di emissione viene aperta una popup che chiede se ribaltare i parametri su tutti i gruppi. Bisogna evitare di ribaltare i parametri di fatturazione su gruppi di tipo VAS, in quanto questi dovranno obbligatoriamente essere inseriti cliccando sulla "lentina" del gruppo VAS. Non si prevedono automatismi che ribaltano in automatico i parametri di fatturazione VAS sui gruppi VAS. Non sarA  quindi possibile evolvere di stato l'emissione se non ho inserito i parametri di fatturazione anche per i gruppi VAS.

SarA  possibile:

- Fatturare le forniture GAS/EE associate a gruppi calendarizzati

- Fatturare le forniture GAS/EE associate a gruppi calendarizzati e contestualmente le forniture VAS ad esse correlate; purchA(c) si sia associato all'emissione anche il gruppo VAS.

- Fatturare tutte le forniture VAS aventi determinate caratteristiche (associate ad un certo gruppo di tipo VAS)

- Fatturare tutte le forniture VAS "stand alone" (cioA  non associate a forniture GAS/EE) ed aventi determinate caratteristiche (cioA  associate ad un certo gruppo di tipo VAS).

Tramite la parametrizzazione dei raggruppamenti fornitura, si potrA  decidere se raggruppare le forniture VAS insieme alle forniture GAS/EE, oppure mantenerle separate in fase di fatturazione.

### Pre-requisiti della funzionalitA .

Esistenza della linea prodotto VAS, di forniture VAS attive e di gruppi di fatturazione di tipo VAS.

### Vincoli della funzionalitA .

Per gestire parametri di fatturazione differenti per tipologie di VAS, occorre parametrizzare gruppi differenti (es. Gruppo VAS abbonamento sky, Gruppo VAS bicicletta etc.).

Per fatturare assieme sulla stessa emissione gruppi VAS e gruppi di fatturazione occorre che entrambi i gruppi siano associati allo stesso calendario di fatturazione.

Nel caso in cui si vogliano definire calendari differenti di fatturazione VAS, non sarA  possibile fatturare sulla stessa emissione gruppi misti.

Non si gestiscono automatismi di ribaltamento dei parametri di fatturazione dell'emissione sui gruppi di tipo VAS.

## BIL_03 - Emissione da sportello

La form dell'emissione da sportello deve consentire di selezionare anche le forniture aventi linea prodotto VAS.

### Descrizione di dettaglio della funzionalitA

Da emissione da sportello deve essere possibile:

1. Fatturare una o piA1 forniture VAS

 a. Il bottone dei parametri di fatturazione aprirA  la popup dei parametri di fatturazione VAS

2. Fatturare una o piA1 forniture GAS/EE (as-is)

 a. Il bottone dei parametri di fatturazione aprirA  la popup dei parametri di fatturazione "classici"

3. Fatturare una o piA1 forniture GAS/EE insieme ad una o piA1 forniture VAS

 a. Il bottone dei parametri di fatturazione dell'emissione (di fianco al soggetto) aprirA  la popup dei parametri di fatturazione "classici"

 b. Il bottone dei parametri di fatturazione visibile sulla griglia delle forniture, aprirA , a seconda del gruppo a cui A  associata la fornitura, la popup

Le forniture, come da normale funzionamento dell'emissione da sportello, dovranno avere lo stesso raggruppamento.

Nel caso in cui si seleziona una fornitura GAS/EE con relazionata una o piA1 forniture VAS, sarA  visualizzato un messaggio del tipo "**Attenzione sono presenti VAS attivi; selezionare le forniture VAS associate per fatturarle insieme**"; non sarA  obbligatorio selezionarle, il messaggio sarA  un semplice warning.

Non si prevede nessun automatismo di selezione automatica delle forniture VAS sull'emissione da sportello, ma sarA  in carico all'operatore decidere se selezionarle.

I parametri di fatturazione VAS avranno il nuovo attributo "Forniture VAS da selezionare" disabilitato in quanto non significativo per l'emissione da sportello.

Alla pressione del bottone "assegna emissione", sulla form dell'emissione dovranno essere visualizzati i gruppi associati alle forniture selezionate. Nel caso di fornitura GAS/EE verrA  visualizzato come ad oggi il gruppo di fatturazione, nel caso di fornitura VAS sarA  visualizzato il gruppo VAS associato.

Nel caso in cui si dovessero selezionare forniture VAS e forniture GAS/EE, sarA  necessario inserire entrambi i parametri di fatturazione, che sono accessibili tramite bottone sulla griglia delle forniture. In questo caso i parametri di fatturazione sull'emissione (bottone di fianco al soggetto) se valorizzati non vengono ribaltati in automatico sui gruppi associati alle forniture VAS.

Di seguito schermata con il nuovo bottone relativo ai parametri di fatturazione "VAS".

Figura 3 -- Emissione da sportello

### Pre-requisiti della funzionalitA .

Esistenza della linea prodotto VAS e di forniture VAS attive.

### Vincoli della funzionalitA .

Le forniture selezionate devono avere lo stesso raggruppamento documento.

Il nuovo attributo sui parametri di fatturazione VAS "forniture VAS da selezionare" sarA  disabilitato in quanto non significativo sull'emissione da sportello.

## BIL_04 - Calcolo e Selezione

La selezione dovrA  essere modificata per gestire il nuovo attributo sui parametri di fatturazione VAS ("Forniture da selezionare").

Il calcolo deve poter fatturare le forniture VAS periodiche gestendole come normali quote fisse e forniture VAS one-shot con le logiche di dettaglio descritte nel paragrafo successivo.

### Descrizione di dettaglio della funzionalitA

Il calcolo fattura solo le forniture VAS selezionate, e non semplicemente tutte quelle associate a forniture GAS/ELETTRICO selezionate. La logica di scelta di quali forniture VAS fatturare A  completamente inclusa nel codice di selezione.

Con la funzionalitA  in oggetto viene rilasciato il seguente nuovo elemento fatturabile, da associare al o ai nuovi tipi voce che verranno parametrizzati per la fatturazione delle voci VAS.

CBL_ELEMENTI

 **ELM_ELEMENTO_COD** **ELM_DESCRIZIONE** **ELM_AGGIORNA_ELEMENTI_FATT**
 VAS ELEMENTO VAS S

I VAS periodici sono fatturati come quote fisse, senza modificare il motore di calcolo. Ad esempio un abbonamento puA2 avere un importo mensile, ed essere fatturato ogni due mesi in base alla calendarizzazione.

Il calcolo viene modificato per fatturare i VAS one-shot, rateizzati e non rateizzati.

Se il VAS A  periodico, A  fatturato come una normale quota fissa.

**[Formula calcolo quantitA ]{.underline}**

Per permettere al calcolo di determinare il numero di rate da fatturare, occorre parametrizzare sulla regola di fatturazione, come visibile in [Figura 4](#_Ref521601332), le seguenti formule di quantitA :

1. **QTA_VCON**, formula che utilizza una funzione avente codice interno **ENGI_qta_vcon**; l'unitA  di misura associata alla formula deve essere una unitA  di misura, parametrizzata appositamente per la fatturazione VAS, avente simbolo di fatturazione **VAS_BENE**; devono essere abilitati i flag "Qta. fatt." e "Strutt. Soglie".

2. **QTA_NRVAS**, formula che utilizza una funzione avente codice interno **ENGI_qta_nrvas**; l'unitA  di misura associata alla formula deve essere una unitA  di misura, parametrizzata appositamente per la fatturazione VAS, avente simbolo di fatturazione **VAS_RATA**; deve essere abilitato il flag "Qta. fatt.".

[]{#_Ref521601332 .anchor}Figura 4 -- Formule di quantitA  su regola di calcolo

Il numero rate totali A  derivato dalla variabile contrattuale **N_RATE_VAS**, mentre la quantitA  da fatturare di un determinato VAS A  derivato dalla variabile contrattuale **QTA_VAS**.

Memorizzare il numero di rate come variabile contrattuale permette di:

- Definire un valore comune per tutte le forniture create per un determinato tipo di VAS (cioA  per un prodotto), parametrizzando un valore di default per la variabile contrattuale (il valore di default viene impostato a livello di prodotto)

- Definire valori distinti per singola fornitura

Se il VAS A  one-shot, e non A  rateizzato, la variabile contrattuale N_RATE_VAS contiene il valore 1.

Se il VAS A  periodico, non one-shot, la variabile contrattuale non esiste, oppure contiene il valore 0.

Se il VAS A  one-shot ma non ha una variabile contrattuale associata il calcolo assumere il valore 1.

Se il VAS A  **one-shot rateizzato**, si calcola il numero rate da fatturate sull' emissione, dato da **mesi periodo fatturazione / mesi cadenza**. Ad esempio 6 mesi / 2 (bimestre) = 3 rate.

La **Cadenza** viene calcolata dal numero fatturazioni previste determinato dal calendario.

Il **Periodo di fatturazione VAS** A  il periodo globale che deriva dalla data inizio fatturazione dell'elemento fatturabile e dalla data limite fatturazione sui parametri della emissione.

Le rate fatturate fino a quel momento sono memorizzate dentro un progressivo consumo (**PRG_NRVA** con l'unitA  di misura con simbolo **VAS_RATA)**, per cui **rate rimanenti = rate totali - rate da progressivo.**

Il numero di rate da fatturare A  dato dal minimo tra **quelle calcolate** e quelle **rimanenti** ed A  arrotondato alla unitA . Ad esempio dato un periodo di 2 mesi e cadenza di 3 mesi, si ottengono 0.6 rate , arrotondate a 1 rata.

Se questo valore A  maggiore delle rate rimanenti, si assumono le rate rimanenti. Se la fornitura VAS A  cessata da fatturate, in buffer D, si assumono le rate rimanenti.

**[Formula importo unitario]{.underline}**

Per calcolare il prezzo di una singola rata occorre parametrizzare la formula di prezzo **PRZ_RAVAS** con codice interno **ENGI_cprz_ravas**.

Il numero rate totali A  derivato dalla variabile contrattuale **N_RATE_VAS**.

Il valore della rata A  dato da **prezzo unitario / numero rate totali**. Tale valore viene poi moltiplicato per il numero di VAS da fatturare, cioA  il valore della variabile contrattuale **QTA_VAS.**

La formula non esegue nessun arrotondamento. Un arrotondamento A  necessario, e deve essere inserito nelle formule di modulazione dei prezzi unitari.

Figura 5 -- Gestione prezzo e formula -- Formula di prezzo

**[Formule calcolo progressivo]{.underline}**

Si crea un nuovo tipo Progressivo con unita di misura avente simbolo di fatturazione **VAS_RATA,** con la nuova formula **PRG_NRVA** e codice interno **ENGI_prgc_nrva**.

Nel contesto di aggiornamento A  sommato il numero rate fatturate nel db, al numero rate fatturate nei vari periodi della bolletta corrente.

Il progressivo A  aggiornato solo per versione, non per data.

Figura 6 -- Tipo Progressivo -- Numero Rate VAS

Si crea un nuovo tipo progressivo con unita **EURO,** con la nuova formula **PRG_VAIMP** e codice interno **ENGI_prgc_vaimp**.

Nel contesto di aggiornamento A  sommato l'importo presente a DB all'importo fatturato in tutti i periodi della bolletta corrente.

Figura 7 -- Tipo Progressivo -- Importo VAS

Di seguito si riporta un esempio di valorizzazione dei progressivi.

Es. Totale 130,78 da pagare in 12 rate da 10,898333333333333 (10,90 arrotondato a due cifre)

 **DOCUMENTO** **PERIODO** **TIPO PROGRESSIVO** **PROGRESSIVO**
 D1 01/01/2016 -- 28/02/2016 RATA 1

 01/01/2016 -- 28/02/2016 IMPORTO 10,90

 D2 01/03/2016 -- 30/04/2016 RATA 2

 01/03/2016 -- 30/04/2016 IMPORTO 21,8

 D3 01/05/2016 -- 31/08/2016 RATA 4

 01/05/2016 -- 31/08/2016 IMPORTO 43,6

 D4 Chiusura RATA 12

 Chiusura IMPORTO 87,18 (10,90 \* 8 = 87,2 errato Ya 130,78 -- 43,6 = 87,18 giusto)

La fornitura VAS non ha elementi di misura, e le richieste consumo non sono create.

Non sono fatturate [partite, acconti etc.]{.underline}

Se la bolletta fattura l'ultima rata, e la fornitura A  in buffer D, il calcolo comunica alla post-fatturazione di chiudere la fornitura ponendo SOTE_FLAG_ANN = VAS_CFAT (come la S) Se la fornitura A  attiva, SOTE_FLAG_ANN viene valorizzato con VAS_ULTRAT, per comunicare di cessare e poi chiudere la fornitura.

Per i VAS one-shot, il prezzo unitario A  il prezzo TOTALE del bene. Il prezzo unitario di una rata A  calcolato come **prezzo rata = prezzo unitario da pre_prezzi / numero totale rate.**

Si usano 2 PROGRESSIVI sulla VOCE VAS, con due tipi progressivi differenti, per memorizzare il numero di rate fatturate nelle bollette precedenti, e l'importo totale fatturato. L'importo totale fatturato serve per poter fatturare l'importo di quadratura quando A  fatturata l'ultima rata. Gli arrotondamenti eseguiti sugli importi unitari (importo della rata) potrebbero infatti portare a fatturare un totale diverso da quello previsto, ad esempio 99,51 Euro invece che 100 Euro, ma il fatturato complessivo deve essere esattamente quello previsto.

La voce deve avere una voce correlata con causale **VAS** perchA(c) sarA  usata per fatturare l'eventuale imponibile di quadratura. Per far funzionare correttamente la stampa bollette la voce di quadratura

### Parametrizzazione

- Deve essere creata una unitA  di misura (ad es. VAS_RATA) con simbolo di fatturazione VAS_RATA.

- Deve essere creata una unitA  di misura (ad es. VAS_BENE) con simbolo di fatturazione VAS_BENE.

- Deve essere creato un tipo voce con elemento VAS

- La voce vas deve avere questo specifico tipo voce

- La voce deve avere uno specifico tipo servizio per VAS

- Si crea un tipo prezzo del tipo EURO/ADIM per la fatturazione di quantitA  adimensionali come le rate

- Si associa alla Voce

- Se necessario si crea un tipo classe e un tipo componente

- Si crea la componente da fatturare sulla voce

- Se necessario si crea una struttura soglie monosglia da associare alla regola e alla quota di componente

- Si crea una regola che fattura a consuntivo in bolletta di acconto, e usa la struttura monosoglia.

- Alla regola si associa la formula di calcolo quantitA  **QTA_VCON**, come fatturabile e di struttura, e con unita di misura VAS_BENE. La regola si associa alla voce, e alla regola si associa la quota componente che fattura il VAS

- Alla regola si associa anche la formula di calcolo quantitA  **QTA_NRVAS**, come fatturabile, e con unita di misura VAS_RATA. La regola si associa alla voce, e alla regola si associa la quota componente che fattura il VAS

- La voce deve avere due tipi progressivo, con le formule **PRG_NRVA** e **PRG_VAIMP**. I tipi progressivo devono essere

 - PRG_NRVA deve avere unita di misura VAS_RATA.

 - PRG_VAIMP deve avere unita di misura EURO.

- Se il VAS A  one-shot, la fornitura deve avere variabile contrattuale **N_RATE_VAS** e avere un valore maggiore o uguale a 1. Se la voce non A  rateizzata, si deve mettere il valore 1, e non si puA2 evitare di inserirlo

- Deve essere creata una voce per fatturare la quadratura del VAS. La voce di quadratura deve essere correlata alla voce che fattura VAS, con la causale di correlazione **VAS**

- Il prezzo della componente VAS deve avere la formula di calcolo prezzo unitario **PRZ_RAVAS**. Il prezzo unitario deve corrispondere al costo totale del bene.

- Il costo del bene inserito nel prezzo unitario puA2 essere o meno comprensivo di iva. L'aliquota corretta deve essere associata alla fornitura, oppure alla regola associata alla voce VAS

- Se sulla voce si inserisce una cadenza annuale, questa spezza al primo gennaio, e la spezzatura potrebbe dare risultati indesiderati, perchA(c) le rate fatturate sono calcolate su ogni singolo periodo, e non sul periodo globale, eseguendo un arrotondamento. Per evitare questo, si consiglia di inserire una cadenza infinito.

### Pre-requisiti della funzionalitA .

Esistenza della nuova linea prodotto VAS e di forniture VAS attive.

### Vincoli della funzionalitA .

Il tariffario/prezziario deve essere opportunamente parametrizzato per consentire la fatturazione delle forniture VAS.

## BIL_05 - Post-fatturazione

La post-fatturazione deve poter chiudere le forniture VAS one-shot che fatturano l'ultima rata.

### Descrizione di dettaglio della funzionalitA

La post-fatturazione richiama una procedura CRM passando tutte le forniture, associate al lotto in elaborazione, che hanno l'attributo SOTE_FLAG_ANN = "VAS_ULTRAT".

La procedura CRM si occupa di:

- Evolvere di stato l'elenco delle forniture in CFAT

- Chiudere i PDR fittizi

- Chiudere Opzioni, Elementi e tutto quello che normalmente il CRM fa in un normale processo di cessazione di una fornitura

### Pre-requisiti della funzionalitA .

Presenza di forniture VAS da chiudere per fatturazione dell'ultima rata.

### Vincoli della funzionalitA .

Si potrebbe verificare una diminuzione delle performance in post-fatturazione, nel caso in cui sull'emissione ci sia un alto numero di forniture VAS da chiudere (fatturazione dell'ultimo periodo di una tipologia di gruppo VAS, dove tutte le forniture associate a tale gruppo verranno tutte chiuse).

Se la chiusura di una fornitura VAS va in errore, si manda in errore l'intero lotto di post-fatturazione. Ad oggi non esiste in post-fatturazione un meccanismo di esclusione di un singolo documento dal lotto; in caso di errore va in errore tutto il lotto e lo stato dell'emissione andrA  in post-fatturazione terminata con errori.

## BIL_06 - Annullamento/Rettifica

L'annullamento (buffer A) di un documento comporta lo storno di tutti i dettagli contenuti nel documento, la riapertura degli elementi fatturabili e dei loro progressivi associati e quindi la successiva rifatturazione dei periodi stornati.

La rettifica (buffer T) di un documento comporta lo storno di tutti i dettagli relativi a voce marcate come rettificabili. Dal momento che la rettifica di una lettura non dovrebbe determinare lo storno dell'opzioni VAS, si prevede di parametrizzare le voci VAS come "non rettificabili" (attributo sul tipo voce).

La possibilitA  di incorrere in rettifiche di forniture VAS si ha solo se tali forniture sono fatturate insieme a forniture GAS/EE (documento multifornitura). Forniture VAS stand-alone o comunque fatturate separatamente non possono dare origine a rettifiche, in quanto a tali forniture non si applica il concetto di lettura e quindi il processo di rettifica non puA2 essere scatenato.

Di seguito si riporta il flag da settare sul tipo voce.

Figura 8 -- Gestione Tipologia voce fatturabile

### Descrizione di dettaglio della funzionalitA

Non si prevede di modificare la logica di annullamento (buffer A) per le forniture VAS. Un annullamento comporterA  quindi lo storno anche delle opzioni VAS.

Per garantire una maggiore robustezza della soluzione, si prevede di aggiungere una nuova proprietA  "rettifica abilitata SI/NO" alla linea prodotto. Con questo nuovo attributo A  possibile scartare a priori la fornitura dalla determinazione degli storni.

Di seguito il nuovo attributo aggiunto sulla linea prodotto. Il default sarA  settato a SI.

Figura 9 -- Gestione linee prodotto

La rettifica dovrA  essere adeguata per gestire il nuovo attributo "rettifica abilitata SI/NO".

### Pre-requisiti della funzionalitA .

Presenza di forniture VAS fatturate insieme a forniture GAS/EE.

### Vincoli della funzionalitA .

Non si prevedono meccanismi di esclusione delle forniture VAS dall'annullamento (buffer A). Le forniture VAS saranno annullate come tutte le altre forniture.

## STB_01 - Stampa bollette

Si chiede di modificare il tracciato di stampa bollette di prodotto di MAN_1_4_1 al fine di stampare anche documenti che includono forniture della nuova linea prodotto VAS.

### Descrizione di dettaglio della funzionalitA

Si prevede di modificare il tracciato di stampa di prodotto relativo alla linea MAN_1_4_1 al fine di poter stampare anche i documenti che fatturano le forniture VAS.

L'attivazione di tale evolutiva sarA  opzionale e guidata dal nuovo parametro 'STB_VAS', in modo tale che i clienti che non desiderano utilizzare la fatturazione VAS non debbano necessariamente recepire le modiche al tracciato che tale evolutiva comporta.

Per l'attivazione della stampa anche di documenti che fatturano le forniture VAS saranno in particolare previste le seguenti tipologie di modifiche al tracciato di prodotto:

1. Saranno modificati alcuni tipi record, esistenti, a livello di documento per tenere conto della nuova linea prodotto VAS.

2. Saranno aggiunti nuovi tipi record a livello di documento per esporre i dati di sintesi relativi a tutte le forniture VAS fatturate nel documento in stampa.

3. SarA  aggiunta una specifica sezione 'VAS' a livello di fornitura, cosA come avviene per il GAS e per l'EE, per esporre i dati relativi alla fatturazione della singola fornitura VAS

Nel caso in cui l'introduzione della gestione dedicata per le forniture VAS sia attivata il nuovo tracciato non sarA  piA1 dunque solo 'DUAL FUEL' ma diventerA  'GEV' ( Gas, EE, VAS).

La logica e la struttura dei nuovi campi e dei nuovi tipi record terrA  conto delle seguenti assunzioni:

- Le forniture VAS non sono sottoposte alle delibere normative, in particolare alla Bolletta 2.0, quindi la struttura del loro tracciato non tiene conto di tutte le particolaritA  da esse derivanti (p.e. la gestione dei ricalcoli)

- Le forniture VAS potranno essere fatturate sia in bollette (TDOF=B) che in fatture (TDOF=F), e conseguentemente anche in note di credito (TDOF=N). Le fatture e le note di credito potranno avere o non avere il riferimento ad una fornitura. Il programma di stampa gestirA  anche la stampa di fatture (TDOF=F) e note di credito (TDOF=N) relative a servizi VAS e a tali documenti saranno, in generale, applicate le stesse logiche giA  utilizzate per la stampa delle fatture (TDOF=F) e delle note di credito pre-esistenti.

- Le forniture VAS potranno essere fatturate:

 - da sole (monofornitura VAS)

 - solo con altre forniture VAS (multi fornitura VAS)

 - con una o piA1 altre forniture GAS e/o EE ( GEV multi servizio).

- Le forniture VAS potranno, ma non obbligatoriamente, essere collegate a forniture GAS o EE esistenti; quindi potrA  essere creata una fornitura VAS senza collegarla a nessun altra fornitura GAS o EE.

- Le forniture VAS potranno essere aggiunte ai raggruppamenti forniture esistenti con la conseguenza che uno stesso documento potrA  fatturare forniture di 3 diverse linee prodotto: GAS, EE, VAS;

- Si prevede la possibilitA  di annullare documenti/sottotestate relative alle forniture VAS, la stampa di tali documenti di annullamento seguirA  la stessa logica usata per tutti gli altri documenti di annullamento.

- Non si prevede la possibilitA  di associare motivazioni di annullamento a documenti che fatturano solo forniture VAS.

- Non si prevede la possibilitA  di far entrare in rettifica le forniture VAS, nA(c) nel caso in cui siano fatturate insieme ad altre forniture GAS ed EE nA(c) quando sono fatturate in documenti solo VAS, quindi nel tracciato VAS non saranno presenti campi e logiche relative alla rettifica.

- Non si prevede la possibilitA  di gestire i ricalcoli per le forniture VAS.

- Non si prevede la possibilitA  di conguagliare i prezzi delle forniture VAS; quindi per l'esposizione di tali forniture non saranno previste nA(c) logiche in tal senso nA(c) campi, sezioni e sottosezioni del tracciato relative ai conguagli tariffari come avviene invece per il GAS e l'EE.

- Non si prevede la possibilitA  di fatturate le forniture VAS in documenti sottoposti a Split Payment quindi non saranno previsti per le forniture VAS campi e tipi record analoghi a quelli presenti per il GAS e per l'EE.

- Per le sottotestate relative alle forniture VAS non saranno previsti nA(c) i campi nA(c) i tipi record relativi all'esposizione dell'azzeramento (righe di azzeramento e partite relative all'azzeramento di documento precedenti) in un sottogruppo dedicato contrariamente a quanto accade per il l GAS e per l'EE.

- Anche per le forniture VAS, cosA come avviene per il GAS e l'EE, il sottogruppo delle Altre Partite (VAS-AP) sarA  utilizzato anche come 'bidone', ossia anche per l'esposizione di tutti i dettagli per cui non risulta una parametrizzazione layout.

- Non sarA  previsto nel tracciato VAS uno specifico sottogruppo per l'esposizione delle imposte perchA(c) tutte le voci fatturare per le forniture VAS saranno relative al nuovo elemento tariffario 'VAS'.

- La vita di una fornitura VAS A  strettamente collegata al singolo acquisto; non A  possibile associare la stessa opzione piA1 volte alla stessa fornitura.

- Le forniture VAS saranno fatturate solo a lettura, non si prevede la possibilitA  di fatturare in acconto e conseguentemente la possibilitA  di conguagliare acconti.

**[Modifica a tipi record esistenti a livello di documento]{.underline}**

Saranno modificati i seguenti tipi record, giA  esistenti a livello di documento, al fine di aggiungere nuovi campi necessari per esporre dati di sintesi relativi a tutte le forniture VAS fatturate nel documento in stampa oppure per modificare la logica di campi esistenti:

- TTT-TD-001

- TTT-DD-002

- TTT-RF-nnn

- TTT-FC-nnn

- TTT-FA-nnn

- TTT-SA-001

- TTT-PC-001

- TTT-DA

- TTT-MB

- TTT-RT-nnn

- TTT-DE-nnn

Nel tipo record TTT-TD-001 sarA  modificato il valore fisso attualmente esposto nel campo 'Tipologia layout' che seguirA  la seguente logica di valorizzazione:

- SarA  esposto '1- DUAL FUEL' nel caso in cui il parametro 'STB_VAS' A  assente o vale 'N'

- SarA  esposto '2', con il significato di 'GEV' = Gas+ EE+VAS, nel caso in cui il parametro 'STB_VAS' vale 'S'.

+:-------------:+:-------------:+----------------------------------------------+:-------------:+-------------------------------------------------------------------------+------------------------------------------------------------------------:+-------------------------------------------------------------------------+--------------------------------------------------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descr.** | **Note** |
+---------------+---------------+----------------------------------------------+---------------+-------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------------------+
| GRUPPO TTT: info globali al documento |
+---------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| [TTT]{.mark} | [Gruppo sempre presente]{.mark} |
| +---------------+----------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | [TD]{.mark} | [**TD**: **T**ipologia **D**ocumento]{.mark} | Sottogruppo sempre presente |
| | | +---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Riga sempre presente |
| | | | +-------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------------------+
| | | | | Tipologia layout | 1 | | [Vale]{.mark} |
| | | | | | | | |
| | | | | | | | [- '1' = 'Dual Fuel se il parametro 'STB_VAS' non A  presente o vale 'N']{.mark} |
| | | | | | | | |
| | | | | | | | [- '2' = 'GEV' 'Gas+EE+VAS' se il parametro 'STB_VAS' vale 'S']{.mark} |
| | | | +-------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------------------+
| | | | | Tipologia documento (\*) | 2 | Nel formato 09 | 01 = Fattura Normale |
| | | | | | | | |
| | | | | | | | 02 = Nota di credito (annullamento) Normale |
| | | | | | | | |
| | | | | | | | 03 = Rettifica Normale |
| | | | | | | | |
| | | | | | | | 04 = Fattura lavori quietanzata Normale |
| | | | | | | | |
| | | | | | | | 05 = Fattura lavori non quietanzata |
| | | | | | | | |
| | | | | | | | 06 = Partite Normale |
| | | | | | | | |
| | | | | | | | 07 = Note di credito |
| | | | +-------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------------------+
| | | | | **Lunghezza riga** | **3** | | |
| | | +---------------+-------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------------------------------------------------------------------+---------------------------------------------------------------------------------+
| | | | Es.: | **TTTTD001[2]{.mark}01LDDXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX** |
+---------------+---------------+----------------------------------------------+---------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Nel tipo record TTT-DD-002 saranno aggiunti due nuovi campi, la cui visualizzazione sarA  vincolata alla valorizzazione del parametro 'STB_VAS' a 'S'.:

- Numero forniture VAS fatturate Ya per esporre il numero delle forniture VAS presenti nel documento corrente

- Numero forniture VAS contrattuali Ya per esporre il numero delle forniture VAS che, alla data di emissione del documento in stampa, risultano appartenere allo stesso raggruppamento di quelle del documento in stampa

+:----:+-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| 002 | Riga sempre presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F |
| +-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | Numero forniture Gas fatturate | 5 | Nel formato 99999 | Numero di forniture Gas presenti nel documento corrente (doppia fatturazione considerata come una fornitura). |
| +-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | Numero forniture EE fatturate | 5 | Nel formato 99999 | Numero di forniture EE presenti nel documento corrente (doppia fatturazione considerata come una fornitura). |
| +-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | Numero forniture Gas contrattuali | 5 | Nel formato 99999 | Numero di forniture a sistema (alla data di emissione) che hanno lo stesso valore nel campo CONF_GRUPPI_FORNITURE.GRFO_RAGGRUPPAMENTO_DOC e stessa linea prodotto (GM) delle forniture Gas nel documento corrente, comprese le forniture del documento. |
| +-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | Numero forniture EE contrattuali | 5 | Nel formato 99999 | Numero di forniture a sistema (alla data di emissione) che hanno lo stesso valore nel campo CONF_GRUPPI_FORNITURE.GRFO_RAGGRUPPAMENTO_DOC e stessa linea prodotto (ENELE) delle forniture EE nel documento corrente, comprese le forniture del documento. |
| +-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | Numero forniture VAS fatturate | 5 | | Numero di forniture VAS presenti nel documento corrente (non prevista la fatturazione doppia). |
| | | | | |
| | | | | [Campo presente solo se [il parametro 'STB_VAS' vale 'S']{.mark}]{.underline} |
| +-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | Numero forniture VAS contrattuali | 5 | | Numero di forniture a sistema (alla data di emissione) che hanno lo stesso valore nel campo CONF_GRUPPI_FORNITURE.GRFO_RAGGRUPPAMENTO_DOC e stessa linea prodotto (VAS) delle forniture VAS nel documento corrente, comprese le forniture del documento. |
| | | | | |
| | | | | [Campo presente solo se [il parametro 'STB_VAS' vale 'S']{.mark}]{.underline} |
| +-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | **Lunghezza riga** | **20/30 (\*)** | | **[(\*) La lunghezza della riga A  30 se il parametro 'STB_VAS' vale 'S'.]{.mark}** |
| | | | | |
| | | | | **[La lunghezza della riga A  20 se il parametro 'STB_VAS' vale 'N']{.mark}** |
+------+-----------------------------------+--------------------------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Es.: | **[TTTDD002999999999999999999999999999999]{.mark}** |
+------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Il tipo record TTT-RF-nnn sarA  modificato al fine di non valorizzare per le forniture VAS nA(c) il codice del PDR nA(c) il totale consumo perchA(c) queste due informazioni non sono significative per la fatturazione VAS.

+:------------:+:-----------:+----------------------------------------------+:---------------------:+------------------------------------+-----------------------------------:+------------------------------------+----------------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+--------------+-------------+----------------------------------------------+-----------------------+------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| [TTT]{.mark} | [RF]{.mark} | [**RF**: **R**iepilogo **F**orniture]{.mark} | Sottogruppo sempre presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F |
| | | +-----------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Riga sempre presente |
| | | | | |
| | | | ... | |
| | | | | |
| | | | 998 | |
| | | | +------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| | | | | Numero fornitura | 16 | Nel formato 9999999999999999 | CONF_FORNITURE.FORN_FORNITURA_COD |
| | | | +------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| | | | | Codice PDR | 35 | | Codice pubblico. |
| | | | | | | | |
| | | | | | | | [non valorizzato per le forniture VAS]{.mark} |
| | | | +------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| | | | | Tipo servizio | 50 | | BASE_TIPI_SERVIZIO.TSE_DESCRIZIONE_BREVE |
| | | | +------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| | | | | Totale consumo | 20 | Nel formato 999.999.999,999999\-- | [non valorizzato per le forniture VAS]{.mark} |
| | | | +------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| | | | | Descr. (breve) Tipo Fornitura | 50 | BASE_TIPI_FORNITURA.TFOR_DESCRIZIONE_BREVE |
| | | | +------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| | | | | **Lunghezza riga** | **171** | | |
| | | +-----------------------+------------------------------------+------------------------------------+------------------------------------+-----------------------------------------------+
| | | | Es.: | **TTTRF0019999999999999999XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYY 999.999.999,999999-** |
| | | | | |
| | | | | **YYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYY** |
+--------------+-------------+----------------------------------------------+-----------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+

La logica di valorizzazione del tipo record TTT-FC-nnn sarA  modificato al fine di non esporre le forniture VAS che sono forniture tecniche. (vedi tracciato modificato)

La logica di valorizzazione del tipo record TTT-FA-nnn sarA  modificato al fine di non esporre le forniture VAS che sono forniture tecniche. (vedi tracciato modificato)

La logica di valorizzazione del tipo record TTT-SA-001 sarA  modificata al fine di non tenere conto dei documenti che fatturano solo il VAS. (vedi tracciato modificato)

La logica di valorizzazione del tipo record TTT-PC-001 sarA  modificata al fine di non tenere conto delle forniture VAS e il tipo record non sarA  presente nei documenti che fatturano solo il VAS. (vedi tracciato modificato)

+:------------:+:-----------:+---------------------------------------------------+:-------------------:+---------------------------------+--------------------:+--------------------:+---------------------+---------------------+--------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+--------------+-------------+---------------------------------------------------+---------------------+---------------------------------+---------------------+-------------------------------------------+-------------------------------------------+
| [TTT]{.mark} | [PC]{.mark} | [**PC**: Dati **P**eriodo **C**ommerciale]{.mark} | Sottogruppo [NON]{.mark} sempre presente , presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F |
| | | +---------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Riga sempre presente |
| | | | +---------------------------------+-------------------------------------------+-------------------------------------------+---------------------+
| | | | | Flag inizio periodo commerciale | 1 | PuA2 valere 'S' o 'N' | |
| | | | +---------------------------------+-------------------------------------------+-------------------------------------------+---------------------+
| | | | | Flag fine periodo commerciale | 1 | PuA2 valere 'S' o 'N' | |
| | | | +---------------------------------+-------------------------------------------+-------------------------------------------+---------------------+
| | | | | **Lunghezza riga** | **2** | | |
| | | +---------------------+---------------------------------+-------------------------------------------+-------------------------------------------+---------------------+
| | | | Es.: | **TTTPC001NN** |
+--------------+-------------+---------------------------------------------------+---------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+

La logica di valorizzazione dei tipi record TTT-DA, TTT-MB sarA  adeguata per non tenere conto delle forniture VAS.

In fondo (per non impattare gli stampatori) al tipo record TTT-RT-nnn sarA  aggiunto il campo "Totale VAS" che esporrA  la somma dei campi 'Imponibile' e 'IVA' del sottogruppo 'SV'

+:-------:+:-----------:+-------------------------------------------+:-------------:+--------------------------------------+-------------------------------------:+--------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+-------------+-------------------------------------------+---------------+--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| TTT | Gruppo sempre presente |
| +-------------+-------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | [RT]{.mark} | [**RT**: **R**iepilogo **T**otale]{.mark} | Sottogruppo sempre presente |
| | | +---------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Riga sempre presente |
| | | | +--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Totale gas | 19 | Nel formato 999.999.999.999,99- | Somma dei campi 'Imponibile' e 'IVA' del sottogruppo 'SG' |
| | | | +--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Totale elettricitA  | 19 | Nel formato 999.999.999.999,99- | Somma dei campi 'Imponibile' e 'IVA' del sottogruppo 'SE' |
| | | | +--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Totale fattura | 19 | Nel formato 999.999.999.999,99- | |
| | | | +--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Totale arrotondamenti | 19 | Nel formato 999.999.999.999,99- | PuA2 valere spazio |
| | | | +--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Totale azzeramenti | 19 | Nel formato 999.999.999.999,99- | Somma degli imponibili di tutte le righe con causale di fatturazione uguale ad 'AZZERAMENTO'. |
| | | | | | | | |
| | | | | | | | PuA2 valere spazio. |
| | | | | | | | |
| | | | | | | | **Nota**: non gestito (stampato come vuoto) per i documenti associati ad un conto cliente ovvero il dato sarA  esposto solo se il campo 'Cont_cliente_cod ' del tipo record TTT-ED-001 NON A  valorizzato e se presenti quote con causale di fatturazione uguale ad 'AZZERAMENTO'. |
| | | | +--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Totale VAS | 19 | Nel formato 999.999.999.999,99- | Somma dei campi 'Imponibile' e 'IVA' del sottogruppo 'SV' . |
| | | | | | | | |
| | | | | | | | [[Campo presente solo se il parametro 'STB_VAS' vale 'S']{.underline}]{.mark} |
| | | | +--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | **Lunghezza riga** | **95/114** | | **[(\*) La lunghezza della riga A  114 se il parametro 'STB_VAS' vale 'S'.]{.mark}** |
| | | | | | | | |
| | | | | | **[(\*)]{.mark}** | | **[La lunghezza della riga A  95 se il parametro 'STB_VAS' vale 'N']{.mark}** |
| | | +---------------+--------------------------------------+--------------------------------------+--------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | Es.: | **TTTRT001999.999.999.999,99-999.999.999.999,99-999.999.999.999,999-99.999.999.999,99-999.999.999.999,99-[999.999.999.999,99-]{.mark}** |
+---------+-------------+-------------------------------------------+---------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

La logica di valorizzazione del tipo record TTT-DE-nnn sarA  modificata al fine di non tenere conto delle forniture VAS, per le quali non esiste il deposito; quindi il tipo record non sarA  presente nei documenti che fatturano solo il VAS.

+:------------:+:-----------:+-------------------------------------------------------+:------------------------:+------------------------------------------------------+-------------------------:+------------------------------+--------------------------------------------------------------------------------------------------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+--------------+-------------+-------------------------------------------------------+--------------------------+------------------------------------------------------+--------------------------+------------------------------+---------------------------------------------------------------------------------------------------------------------------------+
| [TTT]{.mark} | [DE]{.mark} | [**DE**: Informazioni **De**positi Cauzionali]{.mark} | Sottogruppo [NON]{.mark} sempre presente, presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F |
| | | +--------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Riga sempre presente |
| | | | | |
| | | | ... | |
| | | | | |
| | | | nnn | |
| | | | +------------------------------------------------------+--------------------------+------------------------------+---------------------------------------------------------------------------------------------------------------------------------+
| | | | | Numero fornitura | 16 | Nel formato 9999999999999999 | FORN.FORN_FORNITURA_COD |
| | | | +------------------------------------------------------+--------------------------+------------------------------+---------------------------------------------------------------------------------------------------------------------------------+
| | | | | Flag presenza addebito/accredito deposito cauzionale | 1 | | Verifica per ogni fornitura nel documento della presenza di dettagli relativi ad addebiti/accrediti per il deposito cauzionale. |
| | | | | | | | |
| | | | | | | | Valori ammessi: |
| | | | | | | | |
| | | | | | | | '0' = Nessun addebito/accredito |
| | | | | | | | |
| | | | | | | | '1' = addebito (segno positivo); |
| | | | | | | | |
| | | | | | | | '2' = accredito (segno negativo). |
| | | | +------------------------------------------------------+--------------------------+------------------------------+---------------------------------------------------------------------------------------------------------------------------------+
| | | | | **Lunghezza riga** | **17** | | |
| | | +--------------------------+------------------------------------------------------+--------------------------+------------------------------+---------------------------------------------------------------------------------------------------------------------------------+
| | | | Es.: | **TTTDE0019999999999999999X** |
+--------------+-------------+-------------------------------------------------------+--------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

**[Nuovi tipi record a livello di documento]{.underline}**

Saranno aggiunti, nella coda del tracciato, i seguenti tipi record a livello di documento per esporre i dati di sintesi relativi a tutte le forniture VAS fatturate nel documento stesso:

- TTT-SV-nnn

- TTT-VV-nnn

la loro visualizzazione sarA  vincolata dalla valorizzazione del parametro 'STB_VAS' a 'S'

Nel tipo record TTT-SV-nnn sarA  esposta la sintesi degli importi di tutte le forniture VAS fatturate nel documento. Tale tipo record, che avrA  una struttura e una logica simile ai corrispondenti tipi record TTT-SG del GAS e TTT-SE dell'EE, prevederA  la seguente struttura:

+:-------:+:-------:+:---------------------------------------------:+:-----------------------------------:+:-----------------------------------:+:-----------------------------------:+:-----------------------------------:+:---------------------------------------------------------------------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+---------+-----------------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| TTT | SV | **SV**: **S**intesi importi forniture **V**AS | Sottogruppo NON sempre presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F. previsto solo se il parametro 'STB_VAS' vale 'S' (tracciato GEV) |
| | | +-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Almeno una riga sempre presente |
| | | | | |
| | | | .. | |
| | | | | |
| | | | nnn | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Tipo riga | 1 | F = altre partite |
| | | | | | | |
| | | | | | | I = totale IVA |
| | | | | | | |
| | | | | | | K = totale fornitura (F+I) |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| | | | | Flag Totale/Dettaglio | 1 | | Vale 'T' se totale per tipo riga, 'D' se riga dettaglio |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| | | | | Importo | 19 | Nel formato 999.999.999.999,99- | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| | | | | Codice Aliquota IVA | 16 | | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| | | | | Percentuale Aliquota IVA | 6 | Nel formato 99,99% allineato a SX. | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| | | | | Importo con arrotondamento Iva | 19 | Nel formato 999.999.999.999,99- | Importo comprensivo dell' arrotondamento IVA reperito da riepiloghi IVA delle forniture elettriche. |
| | | | | | | | |
| | | | | | | | Deve essere valorizzato per i Tipo Riga |
| | | | | | | | |
| | | | | | | | I, K |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| | | | | **Lunghezza riga** | **62** | | |
| | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------+
| | | | Es.: | **TTTSV001XY999.999.999.999,99-XXXXXXXXXXXXXXXX99,99%** |
+---------+---------+-----------------------------------------------+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Nel tipo record TTT-VV-nnn sarA  esposta la sintesi degli importi IVA di tutte le forniture VAS fatturate nel documento; i dati esposti saranno raggruppati per codice aliquota IVA. Tale tipo record, che avrA  una struttura e una logica simile ai corrispondenti tipi record TTT-GV del GAS e TTT-EV dell'EE, prevederA  la seguente struttura:

+:-------:+:-------:+-----------------------------------------------------------------------------+:-----------------------------------:+-------------------------------------+------------------------------------:+-------------------------------------+------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+---------+-----------------------------------------------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| TTT | VV | **VV**: quadro Sintetico I**V**A (Sintesi IVA forniture **V**AS - dettagli) | Sottogruppo NON sempre presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F. previsto solo se il parametro 'STB_VAS' vale 'S' (tracciato GEV) |
| | | +-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Almeno una riga sempre presente |
| | | | | |
| | | | .. | |
| | | | | |
| | | | nnn | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | Codice Aliquota IVA | 16 | | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | Descrizione Aliquota IVA | 50 | | Descrizione breve aliquota |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | Percentuale Aliquota IVA | 6 | Nel formato 99,99% allineato a SX. | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | Imponibile | 19 | Nel formato 999.999.999.999,99- | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | Importo | 19 | Nel formato 999.999.999.999,99- | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | **Lunghezza riga** | **110** | | |
| | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | Es.: | **TTTVV001XXXXXXXXXXXXXXXXYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYY99,99%999.999.999.999,99-999.999.999.999,99-** |
+---------+---------+-----------------------------------------------------------------------------+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+

+:-------:+:-------:+--------------------------------------------------------------------------+:-----------------------------------:+-------------------------------------+------------------------------------:+-------------------------------------+------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+---------+--------------------------------------------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| TTT | VV | **VV**: quadro Sintetico I**V**A (Sintesi IVA forniture **V**AS -totale) | Sottogruppo NON sempre presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F. previsto solo se il parametro 'STB_VAS' vale 'S' (tracciato GEV) |
| | | +-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 999 | Riga sempre presente |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | A disposizione | 16 | | SPAZI |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | A disposizione | 50 | | SPAZI |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | A disposizione | 6 | | SPAZI |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | Imponibile | 19 | Nel formato 999.999.999.999,99- | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | Importo | 19 | Nel formato 999.999.999.999,99- | |
| | | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | | **Lunghezza riga** | **110** | | |
| | | +-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+-------------------------------------+
| | | | Es.: | **TTTVV999 99,99%999.999.999.999,99-999.999.999.999,99-** |
+---------+---------+--------------------------------------------------------------------------+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+

La riga '999' del tipo record TTT-VV esporrA , analogamente a quanto accade per il GAS e l'EE, il totale imponibile e il totale IVA esposto in tutte le righe precedenti.

[Nuova sezione per le forniture VAS]{.underline}

Per esporre i dati relativi alla fatturazione di una fornitura VAS sarA  predisposta una nuova sezione con nuovi tipi record a livello di fornitura, nella sostanza un nuovo tipo tracciato VAS specifico per queste forniture.

Nel caso in cui nel documento in stampa siano fatturate piA1 forniture VAS, saranno presenti nel tracciato tante sezioni VAS quante sono le forniture VAS fatturate, tenendo conto del fatto che per le forniture VAS non A  prevista la fatturazione doppia.

La sezione dedicata ai dati della fatturazione di ogni singola fornitura VAS sarA  delimitata dai tipi record:

VAS-AA Ya che designerA  l'inizio della sezione specifica

> VAS-ZZ Ya che designerA  la fine della sezione specifica

Per esporre i dati relativi alla fornitura VAS fatturata sarA  previsto il tipo record VAS-IF-001 che avrA  al seguente struttura:

+:-------:+:-------:+----------------------------------------+:---------------------:+----------------------------+---------------------------:+------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+---------+----------------------------------------+-----------------------+----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| VAS | IF | **IF**: **I**nformazioni **F**ornitura | Sottogruppo sempre presente solo per Tipo Documento Fisico B. Assente per Tipo Documento Fisico F |
| | | +-----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Riga sempre presente |
| | | | +----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Numero fornitura | 16 | Nel formato 9999999999999999 | CONF_FORNITURE.FORN_FORNITURA_COD |
| | | | +----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Data inizio fornitura | 10 | Nel formato GG/MM/AAAA | FORN_DATA_INIZIO_FORNITURA dalla tabella "CONF_FORNITURE", se questo campo risulta nullo viene preso il campo FORN_DATA_ATTIVAZIONE_COMM sempre dalla tabella "CONF_FORNITURE" |
| | | | +----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Data contratto | 10 | | CSC_DATA_INI_CONTRATTO dalla tabella CONF_SCADENZE_CONTRATTO. |
| | | | +----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Numero fornitura collegata | 16 | Nel formato 9999999999999999 | CONF_FORNITURE.FORN_FORNITURA_COD |
| | | | | | | | |
| | | | | | | | Fornitura collegata a quella corrente nella tabella |
| | | | | | | | |
| | | | | | | | CONF_FORNITURE_REL_FORN |
| | | | +----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | ModalitA  di fatturazione | 5 | | Vale TIFA_MODALITA_FATTURAZIONE |
| | | | +----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | **Lunghezza riga** | **57** | | |
| | | +-----------------------+----------------------------+----------------------------+------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | Es.: | **VASIF0019999999999999999GG/MM/AAAAGG/MM/AAAAGG/MM/AAAA9999999999999999999.999.999,999999-XXXXX** |
+---------+---------+----------------------------------------+-----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Per esporre eventuali messaggi da mostrare in bolletta per la singola fornitura VAS saranno previsti i tipi record VAS-N3-001 e VAS-N3-001 che avranno una logica e una struttura del tutto simili ai corrispondenti tipi record presenti nella sezione GAS e nella sezioni EE:

+---------+---------+-----------------------------------------------------------------------------+---------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------------+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+---------+-----------------------------------------------------------------------------+---------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------------+
| VAS | **N3** | **N3**: **N**ote **3**: comunicazioni varie (associate al prodotto-offerta) | Sottogruppo NON sempre presente |
| | | +---------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Almeno una riga sempre presente |
| | | | | |
| | | | .. | |
| | | | | |
| | | | nnn | |
| | | | +----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------------+
| | | | | Riga di testo | 255 | | Si intende lunghezza massima = 255 crt |
| | | | | | | | |
| | | | | | | | Prevista estrazione messaggi da Codice Prodotto-Offerta. (Tag: CODPROPOP) |
| | | | | | | | |
| | | | | | | | Coordinate messaggi: |
| | | | | | | | |
| | | | | | | | - 1A  coordinata Ya 'VAS' |
| | | | | | | | |
| | | | | | | | - 2A  coordinata Ya 'N3' |
| | | | +----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------------+
| | | | | Lunghezza riga | 255 | | |
| | | +---------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------------+
| | | | Es.: | VASN3001XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX |
+---------+---------+-----------------------------------------------------------------------------+---------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

+---------+---------+-----------------------------------------------------------------------------+---------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+---------+-----------------------------------------------------------------------------+---------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+
| VAS | **N4** | **N4**: **N**ote **4**: comunicazioni varie (associate al codice fornitura) | Sottogruppo NON sempre presente |
| | | +---------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Almeno una riga sempre presente |
| | | | | |
| | | | .. | |
| | | | | |
| | | | nnn | |
| | | | +----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+
| | | | | Riga di testo | 255 | | Si intende lunghezza massima = 255 crt |
| | | | | | | | |
| | | | | | | | Prevista estrazione messaggi da Codice Fornitura (Tag CODFORN). |
| | | | | | | | |
| | | | | | | | Coordinate messaggi: |
| | | | | | | | |
| | | | | | | | - 1A  coordinata Ya 'VAS' |
| | | | | | | | |
| | | | | | | | - 2A  coordinata Ya 'N4' |
| | | | +----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+
| | | | | Lunghezza riga | 255 | | |
| | | +---------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+----------------------------------------------------------------------+
| | | | Es.: | VASN4001XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX |
+---------+---------+-----------------------------------------------------------------------------+---------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Per esporre i dati economici relativi alla fatturazione VAS saranno previsti i seguenti tipi record, che saranno gestiti dallo stesso motore di layout utilizzato per le forniture GAS ed EE e saranno sottoposti alla stesso tipo di parametrizzazione layout:

- **VAS-AP**: che esporrA , oltre i dettagli documenti parametrizzati per essere esposti in tale sottogruppo, anche tutti dettagli per cui non risulta presente una parametrizzazione layout. SarA  prevista una sezione specifica per l'esposizione degli azzeramenti da gestire tramite parametrizzazione del layout

- **VAS-TF**: che esporrA  il totale imponibile, comprensivo delle altre partite

- **VAS-IV** che esporrA  la somma di tutte le imposte IVA legate alla fornitura corrente; esclusa l'IVA di arrotondamento.

- **VAS-TT**: che esporrA  il totale fra l'imponibile esposto in 'TF' e l'IVA esposta in 'IV'

- **VAS-SI**: che esporrA  la sintesi degli importi della fornitura VAS; tale tipo record avrA  una struttura e una logica del tutto simile ai corrispondenti tipi record GAS-SI e ELE-SI ma prevederA  un numero ridotto di tipi riga

- **VAS-QI**: che esporrA  la sintesi degli importi IVA della fornitura VAS inclusi quelli relativi allo Split Payment; i dati esposti saranno raggruppati per codice aliquota IVA. Tale tipo record avrA  una struttura e una logica simile ai corrispondenti tipi record GAS-QI e ELE-QI

La struttura dei suddetti tipi record sarA  simile a quelli previsti per le forniture GAS ed EE; per i dettagli vedere il documento del tracciato.

SarA  previsto infine un tipo record VAS-RA per esporre i dati relativi alla situazione di fatturazione delle forniture VAS one-shot con pagamento rateizzato.

Il tipo record esporrA  su una riga il riepilogo circa:

- Il numero delle rate fatturate dal documento in stampa;

- Il numero delle rate e l'importo totale giA  fatturato nei documenti precedenti piA1 quello in stampa

- il numero delle rate ancora da fatturare, successivamente al documento corrente.

+:-------:+:-------:+------------------------------------+:-------------:+-------------------------------------+----------------:+---------------------------------+--------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------:+
| **Gr.** | **SGr** | **Descrizione** | **Riga** | **Campo** | **Len** | **Descrizione** | **Note** |
+---------+---------+------------------------------------+---------------+-------------------------------------+-----------------+------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| VAS | RA | **RA**: **RA**te per pagamento VAS | Sottogruppo **NON** sempre presente, presente solo per VAS one-shot rateizzati |
| | | | |
| | | | prevista solo se il parametro 'STB_VAS' vale 'S' (tracciato GEV) |
| | | +---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | 001 | Riga sempre presente |
| | | | +-------------------------------------+-----------------+---------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Numero rate fatturate nel documento | 4 | Nel formato 9999 | Numero delle rate fatturate nel documento in stampa ricavato dalla quantitA  fatturata, . |
| | | | +-------------------------------------+-----------------+---------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Numero rate fatturate | 4 | Nel formato 9999 | Numero delle rate giA  fatturate, incluse quelle del documento corrente. Valore ricavato dai progressivi di fatturazione associati al VAS rateizzato. |
| | | | +-------------------------------------+-----------------+---------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Importo rate fatturate | 20 | Nel formato 999.999.999.999,99- | Totale importo rate fatturate, incluse quelle del documento corrente. Valore ricavato dai progressivi di fatturazione associati al VAS rateizzato |
| | | | +-------------------------------------+-----------------+---------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Numero rate da fatturare | 4 | Nel formato 9999 | Numero delle rate ancora da fatturare. Valore ottenuto come differenza fra il numero totale delle rate e il numero delle rate giA  fatturate, comprese quelle del documento corrente. |
| | | | +-------------------------------------+-----------------+---------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| | | | | Importo da fatturare | 20 | Nel formato 999.999.999.999,99- | Totale importo ancora da fatturare. Valore ottenuto come differenza fra l'importo totale e l'importo giA  fatturato, compreso quello del documento corrente. |
| | | | +-------------------------------------+-----------------+---------------------------------+--------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| | | | | **Lunghezza riga** | **52** | | |
| | | +---------------+-------------------------------------+-----------------+------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------+
| | | | Es.: | **GASRA001999999999999.999.999.999,99**-**9999999.999.999.999,99**- |
+---------+---------+------------------------------------+---------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

### Pre-requisiti della funzionalitA .

Presenza di forniture VAS fatturate nel documento in stampa.

### Vincoli della funzionalitA .

Si faccia riferimento ai vincoli e alle assunzioni esplicitate all'inizio del paragrafo 5.7.1

## BIL_07 - Conguagli Tariffari

Le fatturazioni VAS sarA  esclusa dalla gestione dei conguagli tariffari.

### Descrizione di dettaglio della funzionalitA

SarA  modificata l'attuale logica di elaborazione dei conguagli tariffari per escludere le forniture associate alla linea prodotto VAS.

Le logiche attuali dei conguagli non prevedono l'aggiornamento dei consumi progressivi (imponibile per le fatturazioni VAS); questo comporterebbe, nel caso si volessero gestire i conguagli tariffari anche per le fornitura VAS, un errato ricalcolo degli importi per le fatturazioni finali con imponibile di quadratura.

La modifica di un eventuale prezzo comporterA  comunque la generazione di un evento; l'elaborazione di questo evento non produrrA  nessun tipo di documento di conguaglio (T) se tale prezzo A  legato a documenti associati a forniture con linea prodotto VAS.

### Pre-requisiti della funzionalitA .

Esistenza della nuova linea prodotto VAS e di forniture VAS attive.

## CRD_01 - GESTIONE DEL CREDITO

Per quanto riguarda il processo di sollecito il prodotto giA  consente, per i clienti che hanno attiva la gestione della delibera ARG/gas 99/11, la gestione del processo di sollecito a valle della costituzione in mora A  fatta a livello di singola fornitura (anche in caso di bollette GAS+EE). In questo caso verrebbero generati gli ordini anche per le forniture VAS e si dovrebbero scartare i lotti di istanziazione dei processi relativi a questa linea prodotto.

### Descrizione di dettaglio della funzionalitA

Si aggiunge una configurazione che permetterA  di inibire la creazione degli ordini per linea prodotto in maniera tale che le linee prodotto VAS, se configurate correttamente, non genereranno ordini e quindi non ci si troverA  nella situazione di avere lotti di istanziazione dei processi relativi a questa linea prodotto da scartare.

### Pre-requisiti della funzionalitA .

La funzionalitA  da realizzare deve avere attiva la gestione della delibera ARG/gas 99/11.

### Impatti previsti sulla parametrizzazione.

Si introduce il nuovo parametro di impianto CRD_VAS_ATTIVO che permette di scegliere, qualora attivo, di escludere le forniture di tipo VAS.

### Vincoli della funzionalitA .

Nel caso di fatturazioni VAS con un prezzo errato, si dovrA  procedere con l'annullamento dei documenti prodotti per poi rifatturare con il nuovo prezzo.

## BIL_08 -- Report "Dettaglio VAS"

### Descrizione di dettaglio della funzionalitA

E' disponibile un report "Dettaglio VAS", che consente di estrarre le informazioni relative alla fatturazione delle forniture VAS.

Il report puA2 essere lanciato da una apposita form e renderA  disponibili i seguenti filtri di lancio:

- Schema dati: obbligatorio, A  possibile scegliere di lanciare il report sulla base dati definitiva ("Definitivo") o su quella in prova ("Fatturazione");

- Tipo servizio; opzionale, A  possibile scegliere solo tipi servizio associati alla linea prodotto VAS;

- Gruppo VAS; opzionale; A  possibile scegliere solo i gruppi di tipo "V" (VAS).

- Range di date emissione; obbligatorio, a meno che non sia valorizzato il filtro sull'emissione;

- Emissioni; obbligatorio, a meno che non sia valorizzato il filtro sulla data emissione; consente di selezionare una o piA1 emissioni su cui lanciare il report;

- Forniture da selezionare: solo forniture correlate / non correlate a forniture utility / tutte (valore di default: tutte);

- Caso singola fornitura: opzionale; consente di specificare il codice di una singola fornitura su cui lanciare il report.

- Caso singolo soggetto: opzionale; consente di specificare un singolo soggetto su cui lanciare il report.

Il report "Dettaglio VAS" estrae i dati delle bollette o fatture[^1] emesse per le forniture VAS (esegue quindi un filtro automatico sulla linea prodotto VAS), applicando i filtri sopra descritti.

Viene prodotto un file CSV contenente le seguenti colonne:

1. NumeroDocumento: Sezionale/Anno/Numero della bolletta estratta.

2. DataEmissione: Data Emissione bolletta.

3. TotaleDocumento: Totale Documento.

4. Per ogni fornitura VAS fatturata nel documento.

 1. FornituraVAS: codice fornitura VAS.

 2. FornituraUtility: codice fornitura GAS / EE correlata alla fornitura VAS (se esistente).

 3. TotaleVAS: importo sottotestata fornitura VAS.

 4. Per ogni voce fatturabile fatturata nella sottotestata VAS:

 1. Voce: Codice voce fatturabile.

 2. Classe: Codice classe di fornitura utilizzata nella fatturazione della voce.

 3. Prezzo: prezzo unitario applicato; se si tratta di un VAS rateizzato, il prezzo indicato A  quello della singola rata, non quello complessivo del bene.

 4. QuantitA : quantitA  fatturata.

 5. Imponibile: imponibile della voce.

 6. Iva: Aliquota IVA applicata.

 7. Rata: Numero rata che si sta fatturando, se si tratta di un VAS rateizzato; se nel documento si sta fatturando piA1 di una rata, viene esposto il numero dell'ultima rata fatturata. Il dato viene letto dal progressivo avente unitA  di misura ADIMENSIONALE associato alla voce fatturabile; si estrae la versione del progressivo associato al documento che si sta stampando. La colonna non A  valorizzata se non si tratta di un VAS rateizzato.

 8. RateResidue: numero di rate ancora da fatturare. Il dato viene calcolato sottraendo al valore della variabile contrattuale N_RATE_VAS (che indica il numero totale di rate previste) il valore memorizzato nel progressivo avente unitA  di misura ADIMENSIONALE (che indica il numero di rate fatturate finora). La colonna non A  valorizzata se non si tratta di un VAS rateizzato.

 9. ImportoResiduo: importo ancora da fatturare. Il dato viene calcolato sottraendo al prezzo parametrizzato sulla componente associata alla voce (cioA  il prezzo complessivo del bene) il valore memorizzato nel progressivo avente unitA  di misura EURO associato alla voce fatturabile. La colonna non A  valorizzata se non si tratta di un VAS rateizzato.

Nel caso di documenti che fatturano piA1 di una fornitura VAS e/o di forniture VAS che fatturano piA1 di una voce, il CSV conterrA  piA1 righe per lo stesso documento. In ognuna di tali righe le colonne NumeroDocumento, DataEmissione e TotaleDocumento saranno valorizzate allo stesso modo.

Nel caso di forniture VAS che fatturano una voce di penale, tale voce sarA  inclusa nel report; nella relativa riga non saranno valorizzate le colonne relative alla rateizzazione (Rata, Rate Residue, Importo Residuo).

### Pre-requisiti della funzionalitA .

Tutti gli sviluppi in ambito VAS Fase 1.

### Vincoli della funzionalitA .

Non si ravvisano particolari vincoli.

## BIL_09 -- Billing -- Fatturazione -- Calcolo Bollette in prova -- Fatturazione condizionale penale

### Descrizione di dettaglio della funzionalitA

Si vuole gestire l'applicazione di penali nel caso in cui l'opzione VAS venga chiusa:

- prima della fatturazione dell'ultima rata, nel caso di fatturazione rateizzata;

- prima di aver fatturato fino ad una "data fine vincolo" parametrizzata a livello contrattuale, nel caso di fatturazione periodica.

### Nuova causale di associazione voci

Si prevede di definire una voce fatturabile per la penale, ed associare tale voce all'opzione fatturabile a cui sarA  associata anche la "normale" voce VAS.

In questo modo in fase di attivazione della fornitura VAS verranno creati gli elementi fatturabili anche per la voce di penale, il che consentirA  al motore di fatturazione di fatturare la penale, secondo le logiche descritte di seguito.

Si definisce una nuova causale di correlazione voci, PENALE_VAS: tale causale definisce il rapporto tra la voce VAS "normale" e la penale, nel momento in cui si censisce la prima come voce correlata della seconda.

### Nuova formula di applicabilitA

Si prevede di implementare una nuova formula di applicabilitA , che dovrA  essere parametrizzata sulla regola di fatturazione associata alla voce di penale (vedi [Figura 10](#_Ref485657068)).

[]{#_Ref485657068 .anchor}Figura 10 - Parametrizzazione della regola di applicabilitA 

PiA1 precisamente, sono state sviluppate due nuove formule di applicabilitA , da utilizzare rispettivamente per VAS one-shot con fatturazione rateizzata e per VAS periodici:

- **APPV_PENVAS (da applicare a VAS periodici)**: tale formula verifica innanzitutto se sull'elemento fatturabile associato alla voce A  valorizzata la data fine fatturazione.

> In caso negativo non si A  nel caso di recesso, quindi la formula di applicabilitA  restituirA  l'informazione di non fatturare la voce di penale.
>
> In caso positivo si confronta il valore della variabile contrattuale DATA_FINE_VINC, che indica la fine vincolo, con la data fine fatturazione dell'elemento fatturabile associato alla voce: se la data fine vincolo A  successiva alla data fine fatturazione, la formula di applicabilitA  restituirA  l'informazione che A  necessario fatturare la voce di penale.
>
> Ad esempio, si supponga di voler impostare un vincolo di un anno sull'acquisto di un VAS. Si ipotizzi che il VAS venga acquistato in data 01/02/2016. Allora:

- La variabile DATA_FINE_VINC sarA  impostata a 31/01/2017

- In caso di recesso:

 - In data 30/01/2017 o precedente: scatta l'applicazione della penale;

 - In data 31/01/2017: non scatta l'applicazione della penale;

 - In data 01/02/2017 o successivo: non scatta l'applicazione della penale.

- **APPV_PENVASR (da applicare a VAS one-shot con fatturazione rateizzata)**: la formula verifica, attraverso un attributo interno del calcolo, se la fornitura A  stata chiusa prima di fatturare l\'ultima rata. AffinchA(c) l\'esecuzione della formula sia corretta, occorre che la voce VAS "normale" sia calcolata prima: occorre, quindi, impostare la voce VAS "normale" come voce correlata della voce di penale, con causale PENALE_VAS.

### Importo delle penale

Si prevede di fatturare come penale un importo fisso, definito dal prezzo parametrizzato sulla componente associata alla voce di penale.

A tale scopo A  necessario impostare sulla regola di fatturazione la formula di calcolo quantitA  CALC_QTA_UNO, che ritorna il valore 1.

Non si prevede la possibilitA  di fatturare un importo variabile, ad esempio dipendente dai giorni di anticipo con cui A  avvenuto il recesso rispetto alla data di fine vincolo.

### Riepilogo Parametrizzazione

Per le voci di penale per servizi VAS a fatturazione periodica

+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Deve essere creato un tipo voce con elemento VAS |
| |
| La voce penale VAS deve avere questo specifico tipo voce. |
| |
| La voce penale deve avere uno specifico tipo servizio per VAS. |
+=======================================================================================================================================================================================================================================+
| Si crea un tipo prezzo del tipo EURO/ADIM; si associa alla Voce. |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Se necessario si crea un tipo classe e un tipo componente. |
| |
| Si crea la componente da fatturare sulla voce. |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Si crea una regola che fattura a consuntivo in bolletta di acconto |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Alla regola si associa la formula di applicabilitA  **APPV_PENVAS** |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| La fornitura deve avere variabile contrattuale DATA_FINE_VINC valorizzata |
| |
| NB: le spezzature della variabile contrattuale sulla formula vengono gestite dalla CR implementativa, tramite script |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Alla regola si associa la formula di calcolo quantita **CALC_QTA_UNO**, come fatturabile, e con unita di misura adimensionale. La regola si associa alla voce, e alla regola si associa la quota componente che fattura la penale VAS |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Per le voci di penale per servizi VAS one-shot rateizzati:

+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Deve essere creato un tipo voce con elemento VAS |
| |
| La voce penale VAS deve avere questo specifico tipo voce. |
| |
| La voce penale deve avere uno specifico tipo servizio per VAS. |
+=======================================================================================================================================================================================================================================+
| Si crea un tipo prezzo del tipo EURO/ADIM. Si associa alla Voce. |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Se necessario si crea un tipo classe e un tipo componente. |
| |
| Si crea la componente da fatturare sulla voce. |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Si crea una regola che fattura a consuntivo in bolletta di acconto |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Alla regola si associa la formula di applicabilitA  **APPV_PENVASR** |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Se il VAS A  one-shot, la fornitura deve avere variabile contrattuale N_RATE_VAS. |
| |
| NB: le spezzature della variabile contrattuale sulla formula vengono gestite dalla CR implementativa, tramite script |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Alla regola si associa la formula di calcolo quantita **CALC_QTA_UNO**, come fatturabile, e con unita di misura adimensionale. La regola si associa alla voce, e alla regola si associa la quota componente che fattura la penale VAS |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Si associa la voce VAS principale come voce correlata della voce di penale, con causale **PENALE_VAS** |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

### Pre-requisiti della funzionalitA .

Tutti gli sviluppi in ambito VAS Fase 1.

### Vincoli della funzionalitA .

Non si ravvisano particolari vincoli.

## BIL_10 -- Billing -- Fatturazione -- Calcolo Bollette in prova -- Impostazione sezionale di numerazione

### Descrizione di dettaglio della funzionalitA

Si prevede di rendere disponibile un nuovo parametro BIL_VAS_SEZ_ERED, con asse di parametrizzazione sottoscrizione Billing, che indica se le forniture VAS devono "ereditare" il sezionale dalle forniture "utility" con cui vengono fatturate.

Se il nuovo parametro A  impostato ad "N" il sezionale per la fornitura VAS viene determinato con le attuali logiche, cioA  leggendo il valore del parametro BIL_SEZIONALI.

CiA2 implica che, nel caso in cui:

- La fornitura VAS deve essere fatturata insieme alla fornitura GM/EE correlata e

- in base alla parametrizzazione di BIL_SEZIONALI alla fornitura VAS deve essere applicato un sezionale diverso da quello applicato alla fornitura GM/EE correlata

> il motore di fatturazione segnala un errore.

Se invece il nuovo parametro viene impostato a "S", alla fornitura VAS si associa lo stesso sezionale associato alla fornitura GM/EE correlata.

Come giA  detto il nuovo parametro BIL_VAS_SEZ_ERED entra in gioco solo se la fornitura VAS viene effettivamente fatturata insieme ad altre forniture. Ad esempio, se era previsto che la fornitura VAS venisse fatturata insieme ad una fornitura EE, ma per la fornitura EE si verifica un errore di fatturazione, la VAS viene fatturata da sola, quindi si utilizza il sezionale definito dalla parametrizzazione "tradizionale", cioA  dal parametro BIL_SEZIONALI.

Si prevede inoltre di aggiungere un nuovo asse al parametro BIL_SEZIONALI, FAT_VAS (S, N), che permette di specificare un sezionale diverso in base alla presenza o meno di forniture VAS nel documento.

### Riepilogo Parametrizzazione

Per la determinazione del sezionale di numerazione

+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| E' possibile impostare un valore pari a 'S' per il parametro BIL_VAS_SEZ_ERED (default N), stabilendo che le forniture VAS ereditano il sezionale dalle relative GM/EE, se fatturate (con successo) nello stesso raggruppamento |
+===========================================================================================================================================================================================================================================================================================================================================================================================================+
| E' possibile specificare, attraverso il quinto asse della gerarchia su cui si basa il parametro BIL_SEZIONALI (FAT_VAS, valori S/N), un valore di sezionale specifico che il calcolo applica nel caso in cui il documento fatturi almeno una fornitura VAS. |
| |
| In relazione al quarto asse (CBL_FTEL) si noti che i possibili valori sono quelli della tabella CBL_FATTURA_ELETTRONICA, cioA  "PA" e "NO"; ai fini della determinazione del valore del parametro le forniture per le quali non sono presenti dati relativi alla fattura elettronica, cioA  intestate a soggetti che non hanno record in ANA_SOGGETTI_REL_FTEL, sono trattate come se il valore fosse 'NO'. |
+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

## BIL_11 -- Billing -- Fatturazione -- Postfatturazione -- Supporto a processi CRM per applicazione sconto incrociato

### Descrizione di dettaglio della funzionalitA

Si prevede la possibilitA  di parametrizzare l'applicazione di uno sconto alla fornitura GAS / EE correlata alla fornitura VAS; tale sconto A  riconosciuto ai clienti che richiedono determinati VAS.

### Associazione tra opzione VAS e opzione di sconto

SarA  possibile parametrizzare, per l'opzione VAS, una opzione di sconto correlata, utilizzando il tab "Opzioni correlate" visibile in [Figura 11](#_Ref485658775).

[]{#_Ref485658775 .anchor}Figura 11 - Parametrizzazione opzione di sconto correlata ad opzione VAS

A tale scopo saranno censite due causali di correlazione:

- SCONTO_VAS: indica che l'attivazione di una fornitura VAS che fattura l'opzione che si sta parametrizzando (nell'esempio in figura l'opzione VAS_ABB_SKY) deve causare l'attivazione, sulla fornitura GAS/EE correlata, dell'opzione di sconto, e che tale opzione di sconto deve restare valida anche nel caso in cui in futuro la fornitura VAS venga cessata.

- SCONTO_VAS_COND: indica che l'attivazione di una fornitura VAS che fattura l'opzione che si sta parametrizzando (nell'esempio in figura l'opzione VAS_ABB_SKY) deve causare l'attivazione, sulla fornitura GAS/EE correlata, dell'opzione di sconto, ma che tale opzione di sconto deve essere chiusa nel caso in cui in futuro la fornitura VAS venga cessata.

Il processo di attivazione VAS leggerA  la parametrizzazione sopra descritta per determinare se A  previsto il riconoscimento di uno sconto sulla fornitura GAS / EE a seguito dell'attivazione di una opzione VAS. In caso affermativo provvederA  ad associare l'opzione di sconto alla fornitura GAS / EE correlata. L'opzione di sconto da applicare alla fornitura GAS/EE dovrA  quindi essere parametrizzata a livello di prodotto / offerta (GAS/EE).

### Determinazione data inizio applicazione sconto

Lo sconto dovrA  essere attivato in una data che, in base ad una apposita parametrizzazione, potrA  coincidere con la data attivazione VAS o con il primo giorno non ancora fatturato a lettura sulla fornitura GAS/EE.

Al fine di consentire al processo di attivazione di impostare correttamente la data inizio fatturazione dell'opzione di sconto verrA  reso disponibile un metodo che restituisce la data fino a cui si arrivati a fatturare a lettura la fornitura GAS/EE, correlata alla fornitura VAS che si sta attivando, su cui si vuole attivare lo sconto.

### Pre-requisiti della funzionalitA .

Tutti gli sviluppi in ambito VAS Fase 1.

### Vincoli della funzionalitA .

Non si ravvisano particolari vincoli.

# IMPATTI PREVISTI SULLA MIGRAZIONE

Nessuno in quanto le forniture VAS non sono oggetto di migrazione.

# TABELLA COPERTURA DEI REQUISITI

La matrice sotto riportata ha l'obiettivo di riprodurre uno schema di corrispondenza tra i requisiti espressi e gli sviluppi progettati. va indicato in quale paragrafo del documento si soddisfa il requisito espresso nella matrice.

+---------------------+------------------------------------------------------------+-------------------------+
| **[CODICE]{.mark}** | **[Descrizione Requisito]{.mark}** | **Elenco FunzionalitA ** |
| | | |
| **[Req]{.mark}** | | |
+=====================+============================================================+=========================+
| RQ4.1 | Cadenza di fatturazione VAS | BIL_011 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.2 | Aggregazione fatturazione VAS e fatturazione GAS/EE | Parametrizzazione |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.3 | Periodo di fatturazione VAS | Parametrizzazione |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.4 | Fatturazione rateizzata | BIL_02, BIL_03, BIL_04 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.5 | Fatturazione periodica | Parametrizzazione |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.6 | Scontistica incrociata | BIL_11 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.7 | Requisiti avanzati di applicabilitA  scontistica incrociata | TBD |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.8 | Conguagli Tariffari | BIL_07 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ4.9 | Annullamento/Rettifica documenti | BIL_06 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ5 | Cessazione | BIL_04, BIL_05 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ5.4 | Penali per uscita anticipate | BIL_09 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ6 | Fatturazione one-shot VAS | BIL_03 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ7 | Stampa bollette | STB_01 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ8 | Gestione Credito | CRD_01 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQ9 | Reportistica | BIL_08 |
+---------------------+------------------------------------------------------------+-------------------------+
| RQNEW1 | Sezionali per forniture VAS | BIL_10 |
+---------------------+------------------------------------------------------------+-------------------------+
| VAS_012 | Report fatturazione VAS anche per bollette in prova | BIL_08 |
+---------------------+------------------------------------------------------------+-------------------------+

# TABELLA ELENCO PERSONALIZZAZIONI

Nessuna personalizzazione per la fatturazione VAS.

[^1]: I documenti di tipo "fattura" potranno essere estratti solo se non sarA  stato selezionato il filtro "Emissioni"; in tal caso, infatti, potranno essere estratti solo documenti di tipo "bolletta".

## Ambiguitï¿½ Semantiche

```json
{
  "ambiguities": [
    {
      "location": "Sezione SCOPO",
      "issue": "La sigla GDP ï¿½ presente ma non espansa nel documento sorgente.",
      "suggestion": "Validare con SME la forma estesa ufficiale e inserirla nel glossario."
    },
    {
      "location": "Descrizione generale",
      "issue": "La sigla PDR non ï¿½ definita esplicitamente nel testo.",
      "suggestion": "Confermare l'espansione ufficiale in ambito cliente e uniformare il documento."
    },
    {
      "location": "Parametrizzazione sezionali",
      "issue": "Il significato funzionale di CBL_FTEL ï¿½ deducibile solo parzialmente dal contesto.",
      "suggestion": "Integrare la definizione tecnica ufficiale nella sezione di riferimento o nel glossario."
    },
    {
      "location": "Matrice requisiti",
      "issue": "La sigla STABO compare senza descrizione estesa.",
      "suggestion": "Aggiungere l'espansione della sigla nel glossario e allineare i riferimenti nel testo."
    },
    {
      "location": "Sezione BIL_09",
      "issue": "ï¿½ presente un riferimento a una change request implementativa non identificata.",
      "suggestion": "Indicare ID o documento di riferimento della change request."
    },
    {
      "location": "Tabella copertura requisiti (RQ4.7)",
      "issue": "Il valore TBD indica un elemento non definito.",
      "suggestion": "Completare la mappatura funzionale prima della validazione finale."
    },
    {
      "location": "Sezione BIL_10",
      "issue": "Uso non uniforme delle sigle GM/EE e GAS/EE.",
      "suggestion": "Confermare se GM coincide con GAS o rappresenta un dominio distinto e uniformare la nomenclatura."
    }
  ]
}
```
## FAQ

### 1) Qual è la differenza operativa tra emissione da calendario (BIL_02) ed emissione da sportello (BIL_03)?
L'emissione da calendario (BIL_02) avvia processi massivi pianificati secondo finestre temporali e regole di ciclo, mentre l'emissione da sportello (BIL_03) è un'emissione puntuale richiesta da operatore su singola posizione o perimetro ristretto. In pratica, BIL_02 è orientata alla produzione periodica su volumi elevati, BIL_03 alla gestione di esigenze immediate o correttive.

### 2) Dove si configurano i parametri che influenzano il calcolo della bolletta (BIL_01 e BIL_04)?
I parametri si configurano nelle componenti di parametrizzazione di billing previste dalla soluzione, includendo causali, formule di applicabilità, criteri di selezione e impostazioni di calcolo. Le impostazioni definite in BIL_01 governano il comportamento del motore di calcolo usato in BIL_04, quindi una parametrizzazione incompleta o incoerente produce risultati di calcolo non allineati.

### 3) In quali casi si usa l'annullamento/rettifica (BIL_06) invece della post-fatturazione (BIL_05)?
Si usa BIL_06 quando è necessario invalidare o correggere formalmente documenti già emessi per errore sostanziale (dati, importi, applicazione regole), con tracciatura dell'intervento. BIL_05 è invece destinata a lavorazioni successive all'emissione ordinaria, come assestamenti e operazioni di completamento del ciclo, senza necessariamente annullare il documento originario.

### 4) Come viene gestita la fatturazione condizionale con penale prevista in BIL_09?
La funzionalità BIL_09 introduce una causale dedicata di associazione voci, una formula specifica di applicabilità e regole esplicite per il calcolo dell'importo penale. La penale viene applicata solo quando le condizioni configurate risultano vere nel periodo di competenza, così da evitare addebiti non dovuti su contratti che non soddisfano i criteri.

### 5) A cosa serve l'impostazione sezionale di numerazione descritta in BIL_10?
BIL_10 consente di separare la numerazione dei documenti per sezionale, mantenendo progressivi distinti in base al dominio gestionale configurato (ad esempio per ambito commodity o canale). Questo supporta esigenze amministrative e fiscali di segregazione dei flussi documentali e rende più semplice la riconciliazione contabile.

### 6) In che modo STB_01 impatta la stampa delle bollette già calcolate?
STB_01 governa la produzione di stampa a partire dai dati consolidati di fatturazione, definendo layout, contenuti e criteri di esposizione delle voci. Se la parametrizzazione di stampa non è coerente con le regole di calcolo, il documento può risultare formalmente stampabile ma non rappresentare correttamente il dettaglio economico atteso.

### 7) Quando utilizzare il report "Dettaglio VAS" (BIL_08)?
Il report BIL_08 si usa per analizzare il contributo delle opzioni VAS al risultato di fatturazione, con evidenza delle voci applicate e dei relativi criteri. È particolarmente utile in fase di verifica operativa, controllo anomalie e supporto alle richieste di chiarimento provenienti da customer care o funzioni amministrative.

### 8) Quale prerequisito è più critico prima di avviare i processi di calcolo/emissione?
Il prerequisito più critico è la coerenza end-to-end della parametrizzazione (causali, formule, associazioni, anagrafiche e regole di selezione) insieme alla disponibilità di dati contrattuali validi sul perimetro da processare. In assenza di questa coerenza, i processi possono completarsi tecnicamente ma produrre bollette non corrette o non stampabili.
```
