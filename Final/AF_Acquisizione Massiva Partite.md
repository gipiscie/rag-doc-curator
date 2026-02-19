---
metadata:
  document_id: AF_ACQ_MASSIVA_PARTITE_001
  title: Acquisizione Massiva Partite
  version: "2.0"
  last_updated: "2021-10-07"
  document_type: Analisi Funzionale
  system: Net@SIU
  module: Billing
  category: Gestione Partite
  status: Approvato
  language: it-IT
  authors:
    - team: Billing Development Team
  related_documents:
    - AF_Gestione_Partite_Varie.doc
    - MT_Parametri_BILLING.doc
    - AF_Emissioni_da_Sportello
    - AF_Gestione_Selezione_Esclusione_Forniture_per il Calcolo
    - AF_File Incassi Bancoposta
  tags:
    - acquisizione-massiva
    - partite-varie
    - fatturazione
    - billing
    - delibera-88-09
    - recupero-crediti
    - interessi-legali
  business_domain: Fatturazione e Billing
  technical_domain: Elaborazione Batch
---

# AGGIORNAMENTI DELLA VERSIONE

| **Versione** | **Data**   | **Motivo**                                                                          | **Modifiche**                                                       |
|--------------|------------|------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| **1.0**      | 21/11/2014 | Prima emissione del documento                                                      | n.a.                                                                |
| **2.0**      | 07/10/2021 | Aggiunte nuovi codici limitazioni previsti in fase di acquisizione massiva partite| Aggiornamento parametrizzazione e controlli sui codici limitazione |

# SCOPO

Obiettivo del presente documento è fornire la descrizione delle funzionalità di prodotto **Net@SIU** che permettono di eseguire delle **acquisizioni massive di Partite Varie**, a partire da file Excel.

Il documento copre tre tipologie di acquisizione:
1. **Acquisizione Massiva Partite standard**
2. **Acquisizione Massiva Partite Del. 88/09** (Delibera AEEG)
3. **Acquisizione Massiva Partite Del. 88/09 SIU32**

# EXECUTIVE SUMMARY

Questo documento descrive la funzionalità di caricamento batch di partite varie (importi aggiuntivi non legati ai consumi) nel sistema Net@SIU per il modulo Billing. È destinato a sviluppatori, analisti funzionali e operatori di fatturazione che gestiscono elaborazioni massive di partite tramite file Excel. Il documento si applica a tre scenari: acquisizioni standard, acquisizioni per bonus sociali (Delibera AEEG 88/09) e acquisizioni per sistemi SIU32. Copre il workflow completo dalla preelaborazione al passaggio in definitivo, incluse le regole di validazione, i tracciati Excel e la parametrizzazione di sistema. Il documento NON copre l'inserimento manuale puntuale di partite da interfaccia utente, la configurazione infrastrutturale del sistema, né la gestione ordinaria delle fatture di consumo.

# GLOSSARIO

## Acronimi e Sigle

| **Sigla**      | **Descrizione**                                                                                   |
|----------------|---------------------------------------------------------------------------------------------------|
| **ACQ_INT_REC_CRD** | Provenienza: Acquisizione Interessi e Recupero Crediti                                      |
| **ACEA**       | Azienda Comunale Energia e Ambiente (esempio di player di distribuzione)                         |
| **AEEG**       | Autorità per l'Energia Elettrica e il Gas (ora ARERA)                                            |
| **AF**         | Analisi Funzionale                                                                                |
| **ALIQ**       | Aliquota IVA                                                                                      |
| **ARC**        | Archivio (contesto parametro)                                                                     |
| **BAT**        | Tabella Batch/Strutture                                                                           |
| **BIL**        | Billing (modulo di fatturazione)                                                                  |
| **COMP**       | Componente Tariffaria                                                                             |
| **COR**        | Correlazione                                                                                      |
| **COTP**       | Componente Quota Parte                                                                            |
| **DDAP**       | Decodifica Acquisizione Partite                                                                   |
| **DECO**       | Dettaglio Componente                                                                              |
| **DETD**       | Dettaglio Documento                                                                               |
| **DOC**        | Documento                                                                                         |
| **DOCB**       | Documento Billing                                                                                 |
| **DOPA**       | Documento Partita                                                                                 |
| **ENI**        | Ente Nazionale Idrocarburi (esempio di player di distribuzione)                                  |
| **FE**         | Front End (interfaccia utente)                                                                    |
| **FORN**       | Fornitura                                                                                         |
| **FUNZ**       | Funzionalità                                                                                      |
| **GEN**        | Generale                                                                                          |
| **IVA**        | Imposta sul Valore Aggiunto                                                                       |
| **LOV**        | List Of Values (lista di valori preimpostati)                                                     |
| **MT**         | Manuale Tecnico                                                                                   |
| **OPT**        | Opzione Tariffaria                                                                                |
| **PCK**        | Package (pacchetto PL/SQL)                                                                        |
| **PDR**        | Punto Di Riconsegna (identificativo fornitura gas/energia)                                       |
| **PLAY**       | Player (operatore/distributore)                                                                   |
| **PRE**        | Prezziario                                                                                        |
| **PV**         | Partita Varia                                                                                     |
| **REG**        | Regola di Fatturazione                                                                            |
| **RID**        | Rapporto Interbancario Diretto (addebito automatico su conto corrente)                           |
| **SA**         | Sempre Accessibile (visibilità campo)                                                             |
| **SCA**        | Soglia                                                                                            |
| **SI**         | Sempre Invisibile (visibilità campo)                                                              |
| **SIU**        | Sistema Informativo Utilities                                                                     |
| **SIU32**      | Versione/variante del sistema SIU                                                                 |
| **SOG**        | Soggetto                                                                                          |
| **SSCA**       | Struttura a Soglie                                                                                |
| **TAR**        | Tariffazione                                                                                      |
| **TPRZ**       | Tipo Prezzo                                                                                       |
| **TSE**        | Tipo Servizio (elettricità, gas, acqua, ecc.)                                                    |
| **UMI**        | Unità di Misura                                                                                   |
| **VOF**        | Voce Fatturabile                                                                                  |
| **WKF**        | Workflow (flusso di lavoro)                                                                       |
| **XLS**        | Excel Spreadsheet (file Microsoft Excel)                                                          |

## Termini Tecnici

| **Termine**                      | **Descrizione**                                                                                                     |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------|
| **Acquisizione Massiva**         | Processo di caricamento batch di molteplici partite da file Excel                                                  |
| **Ad Esaurimento**               | Modalità di erosione partita: N=normale, S=erosione imponibile, E=erosione importi, ST/ET=erosione completa       |
| **Aliquota IVA**                 | Percentuale di imposta applicata alla partita                                                                      |
| **Anche se Zero**                | Flag che indica se fatturare la partita anche con importo pari a zero                                              |
| **Applicazione Aliquota**        | Flag S/N che determina se applicare l'aliquota IVA della partita                                                   |
| **Classe Fornitura**             | Categorizzazione della fornitura per applicazione tariffaria                                                       |
| **Codice Limitazione**           | Vincolo sulla modalità di fatturazione (N=nessuna, A=no acconto, G=generiche, P=preventivo, U=ultima, K/T/D)     |
| **Componente Tariffaria**        | Elemento costitutivo della tariffa (es. quota fissa, quota variabile)                                             |
| **Competenza**                   | Periodo temporale di riferimento per la fatturazione                                                               |
| **Conguaglio Tariffario**        | Rettifica di importi già fatturati per allineamento a nuove tariffe                                                |
| **Correlazione**                 | Collegamento tra voci fatturabili per aggregazione in fattura                                                      |
| **Decorrenza**                   | Data di inizio validità della partita                                                                              |
| **Delibera 88/09**               | Riferimento normativo AEEG per bonus sociali energia/gas                                                          |
| **Elaborazione**                 | Processo batch guidato da workflow per caricamento partite                                                         |
| **Emissione**                    | Processo di generazione fatture                                                                                    |
| **Erosione Imponibile**          | Riduzione progressiva della base imponibile della partita                                                          |
| **Erosione Importi**             | Riduzione progressiva dell'importo della partita                                                                   |
| **Fascia Oraria**                | Intervallo temporale per applicazione tariffe differenziate                                                        |
| **Fattura a sole Partite**       | Documento di fatturazione contenente solo partite varie (senza consumi)                                           |
| **Fattura Generica**             | Fattura non associata a periodo di competenza specifico                                                            |
| **Forza Aliquota IVA**           | Sovrascrittura forzata dell'aliquota IVA standard                                                                  |
| **Fornitura**                    | Contratto di erogazione servizio energia/gas/utilities                                                             |
| **Funzionalità**                 | Contesto funzionale che determina il comportamento della partita                                                   |
| **Gruppo Fatturazione**          | Raggruppamento logico di forniture per elaborazione batch                                                          |
| **Interessi Legali**             | Interessi di mora su pagamenti ritardati                                                                           |
| **Limitazioni**                  | Vincoli sulla tipologia di fatturazione ammessa per la partita                                                     |
| **Modalità Selezione**           | Criterio di selezione forniture per emissione fatture                                                              |
| **Opzione Tariffaria**           | Configurazione tariffaria applicabile alla fornitura                                                               |
| **Partita Varia**                | Importo aggiuntivo non legato ai consumi (es. contributi, penali, interessi)                                      |
| **Passaggio in Definitivo**      | Salvataggio permanente dei dati da tabelle temporanee a tabelle definitive                                        |
| **Piano Orario**                 | Schema di fasce orarie per tariffazione differenziata                                                              |
| **Player**                       | Operatore/distributore del servizio utilities                                                                      |
| **Postfatturazione**             | Completamento processo di emissione fattura                                                                        |
| **Preelaborazione**              | Fase di validazione e controllo dati prima del caricamento definitivo                                             |
| **Prezziario**                   | Listino tariffe e prezzi applicabili                                                                               |
| **Preventivo**                   | Fattura pro-forma non fiscale                                                                                      |
| **Provenienza**                  | Identificativo origine della partita (es. MANUALE, ACQUISIZ_MASSIVA, INTERESSI)                                  |
| **Quota Parte**                  | Frazione della componente tariffaria                                                                               |
| **Rate**                         | Frazionamento della partita in più competenze                                                                      |
| **Recupero Credito**             | Attività di riscossione crediti insoluti                                                                           |
| **Regola Fatturazione**          | Logica di applicazione tariffa e codici IVA                                                                        |
| **Scarto**                       | Record non caricato a causa di errori di validazione                                                               |
| **Schedulazione**                | Pianificazione esecuzione processo batch                                                                           |
| **Soglia**                       | Livello quantitativo per applicazione scaglioni tariffari                                                          |
| **Sportello**                    | Operazione manuale da interfaccia utente                                                                           |
| **Struttura a Soglie**           | Configurazione di scaglioni per tariffe progressive                                                                |
| **Tabella Appoggio**             | Tabella temporanea per preelaborazione dati                                                                        |
| **Tabella Transcodifica**        | Mapping tra valori esterni e codifiche interne                                                                     |
| **Tipo Decorrenza**              | Modalità di calcolo data inizio validità (D=data, F=fine competenza, I=inizio, M/N=quota fissa)                  |
| **Tipo Elaborazione**            | Categoria del processo di acquisizione (standard, Del.88/09, SIU32)                                               |
| **Tipo Intervallo Rate**         | Unità temporale per rateizzo (A=anno, M=mese, G=giorno, D=decade, E=settimana)                                   |
| **Tipo Servizio**                | Tipologia utilities erogata (elettricità, gas, acqua, teleriscaldamento, ecc.)                                    |
| **Tracciato**                    | Struttura del file di input con colonne definite                                                                   |
| **Unità di Misura**              | Grandezza per quantificazione (kWh, Smc, giorni, ecc.)                                                            |
| **Voce Fatturabile**             | Elemento di dettaglio fattura associato a componente tariffaria                                                    |
| **Workflow**                     | Macchina a stati che governa le transizioni del processo (Generato?Elaborato in prova?Effettivo)                 |

# RIFERIMENTI

I. [AF_Gestione_Partite_Varie.doc](#_Ref401849054) - Gestione puntuale partite varie tramite interfaccia utente

II. [MT_Parametri_BILLING.doc](#_Ref404341413) - Documentazione parametri di configurazione Billing

III. [AF_Emissioni_da_Sportello](#_Ref405458049) - Processamento emissioni manuali da interfaccia

IV. AF_Gestione_Selezione_Esclusione_Forniture_per il Calcolo - Criteri selezione forniture in calcolo

V. [AF_File Incassi Bancoposta](#_Ref405458931) - Estrazione file per gestione incassi

# Acquisizione Massiva Partite da file

Nella documentazione citata in §[3](#riferimenti).[I](#_Ref401849054), è stata descritta la funzionalità di gestione delle partite varie, con particolare riferimento all'inserimento puntuale a sistema di nuove partite, tramite l'interfaccia utente preposta.

Questo documento descrive invece la funzionalità di **'Acquisizione Massiva Partite Varie'**, che prevede la possibilità di poter caricare da un **File Excel** un elenco di partite; i dati verranno preelaborati in fase di caricamento, quindi mostrati in output all'utente che, se conferma, può decidere di inserirli a sistema.

## Processo Operativo

L'operatore dovrà quindi procedere nel seguente modo:

1. **Acquisire il file Excel** - Il sistema effettua una serie di controlli sui dati che man mano vengono caricati (fase di preelaborazione). I record caricati vengono memorizzati in una tabella d'appoggio

2. **Visualizzare i dati caricati** in una form riepilogativa - La maschera visualizza i dati, dividendo quelli caricati con successo dagli scarti

3. **Effettuare un passaggio in definitivo** dei dati precaricati, caricando le partite a sistema

## Funzionalità Implementate

A tal fine, verranno implementate le seguenti funzionalità:

### Gestione Elaborazione

Gestione di una **elaborazione** relativa al processo di Acquisizione Massiva Partite Varie. Tale elaborazione sarà guidata da un **workflow**, i cui stati guideranno l'utente allo svolgimento delle seguenti operazioni:

- **Inserimento/modifica/cancellazione elaborazione**
- **Caricamento file Excel e preelaborazione dati**
- **Lancio procedura inserimento partite a sistema**

### Ricerca Elaborazioni

Ricerca dei dati caricati per elaborazione. Per ogni riga dello schema caricato, sarà possibile verificare se la preelaborazione e/o l'inserimento a sistema siano andati a buon fine.

Di seguito vengono elencati i task relativi al processo di Acquisizione Massiva Partite Varie, desunti dai requisiti raccolti.

## Gestione Elaborazione

Il processo di acquisizione sarà pilotato da una **elaborazione**. Saranno quindi previste le pagine di inserimento/modifica elaborazione e quella di ricerca elaborazione.

### Inserimento/Modifica Elaborazione

La pagina di gestione elaborazione conterrà:

#### Area 1: Dati Elaborazione

Contiene i dati propri dell'elaborazione: codice, descrizione, box workflow, tipo elaborazione

#### Area 2: Dati di Elaborazione

Contiene tutti i dati caricati dal foglio Excel. Tale area conterrà:
- **Due tab** che separano i dati caricati con successo dagli scarti
- **Filtri** per fornitura, voce, range importo, range quantità

### Tipi di Elaborazione

Sarà possibile scegliere fra tre tipi di elaborazione:

1. **Acquisizione Massiva Partite** - Acquisizione standard di partite varie
2. **Acquisizione Massiva Partite Del. 88/09** - Acquisizione partite bonus sociale (Delibera AEEG 88/09)
3. **Acquisizione Massiva Partite Del. 88/09 SIU32** - Acquisizione partite bonus per sistema SIU32

### Specifiche Maschera Gestione

| **Campo** | **Visibilità** | **Note** | **Lov (C/PU)** | **Imp/Vis** | **Obblig.** |
|-----------|----------------|----------|----------------|-------------|-------------|
| | | | | **Crea/Modifica** | |
| **Struttura: gestione** | | | | | |
| Codice di Elaborazione | SA | Popolato da sistema al salvataggio | | Vis | SA |
| Descrizione e descrizione breve | SA | | | Imp/Vis | sì |
| Tipo Elaborazione | SA | Possibili valori:<br/>1. "Acquisizione Massiva Partite"<br/>2. "Acquisizione Massiva Partite Del 88/09"<br/>3. "Acquisizione Massiva Partite Del 88/09 SIU32" | | Imp/Vis | sì |
| Box di wkf | SA | Gli stati possibili sono:<br/>1. **Generato (G)**: stato in cui è possibile modificare i dati di elaborazione e caricare il file Excel<br/>2. **Elaborato in prova (P)**: stato in cui è possibile lanciare il processo di passaggio in definitivo dei dati<br/>3. **Elaborato in effettivo (E)**: stato di chiusura del processo | | Imp/Vis | SA |
| **Struttura: dettaglio** | | | | | |
| **Filtri ricerca** | | | | | |
| Fornitura | SA | | | Imp/Vis | |
| Voce Fatt | SA | | | Imp/Vis | |
| Importo Da | SA | | | Imp/Vis | |
| Importo A | SA | | | Imp/Vis | |
| Quantità Da | SA | | | Imp/Vis | |
| Quantita A | SA | | | Imp/Vis | |
| **TAB Dati** | | | | | |
| **Colonne in Griglia:** | | | | | |

#### Colonne Griglia Dettaglio

| **Campo** | **Visibilità** | **Note** | **Imp/Vis** |
|-----------|----------------|----------|-------------|
| **PDR** | | Codice Pubblico PDR, visibile solo se il tipo elaborazione è "Acquisizione Massiva Partite Del 88/09" oppure "Acquisizione Massiva Partite Del 88/09 SIU32" | |
| Fornitura | SA | Codice fornitura | Vis |
| Partita | SA | Descrizione PV | Vis |
| Provenienza | SI | Es. ACQUISIZ_MASSIVA, MANUALE, INTERESSI, INDENNIZZO, MORA ... | Vis |
| Voce Fatturabile | SA | Codice VOF | Vis |
| Componente | SA | Codice COMP | Vis |
| Quota Parte | SA | Codice quota parte | Vis |
| Struttura a Soglie | SA | Codice SSCA | Vis |
| Soglia | SI | Descrizione soglia | Vis |
| Prezzo | SA | Prezzo | Vis |
| Unità di Misura | SA | Codice unità di misura | Vis |
| Quantita | SA | quantità | Vis |
| Con Altre Voci | SA | Flag S/N | Vis |
| Ad Esaurimento | SI | Flag S/N | Vis |
| Anche se Zero | SA | Flag S/N | Vis |
| Correlazione | SA | Codice correlazione | Vis |
| Aliquota IVA | SA | Codice aliquota IVA | Vis |
| Forza Aliquota Iva | SA | Flag S/N | Vis |
| Codice Limitazione | SA | **N**: Nessuna<br/>**A**: No Acconto<br/>**G**: Fatture Generiche<br/>**P**: Preventivo<br/>**U**: Ultima Bolletta<br/>**K**: Nessuna tranne data disdetta minore data inizio competenza partita<br/>**T**: no acconto tranne data disdetta minore data inizio competenza partita<br/>**D**: Solo in fatturazione a sole partite con voce indicata | Vis |
| Tipo Decorrenza Dal | SA | Possibili valori:<br/>**D**: Partita Fatturata se la Data Decorrenza = competenza dal<br/>**F**: Partita Fatturata se la Data Fine Competenza <= alla data Lettura Fatturata<br/>**I**: Partita Fatturata se la Data Inizio Competenza <= alla data Lettura Fatturata<br/>**M**: Partita Fatturata se la Data Inizio Competenza <= alla data fattibilità Quota Fissa<br/>**N**: Partita Fatturata se la Data Fine Competenza <= alla data fattibilità Quota Fissa<br/>Se non valorizzata = competenza dal | Vis |
| Decorrenza Dal | SA | Data decorrenza | Vis |
| Competenza Dal | SA | Data inizio competenza | Vis |
| Competenza Al | SA | Data fine competenza | Vis |
| Num. Rate | SA | Numero rate per rateizzazione | Vis |
| Tipo Intervallo | SA | Tipo intervallo rate:<br/>**A**: Annuale<br/>**M**: Mensile<br/>**G**: Giornaliero<br/>**D**: A Decade<br/>**E**: Settimanale | Vis |
| Importo Costante | SA | Importo rata costante per rateizzazione | Vis |
| Differenza | SA | Gestione eventuale differenza rata:<br/>**P**: Prima rata<br/>**U**: Ultima rata | Vis |

### Tracciato File Excel - Acquisizione Massiva Standard

| **Colonna Excel** | **Campo DB** | **Controlli** |
|-------------------|--------------|---------------|
| FORNITURA | FORN_FORNITURA_COD | Obbligatoria, deve esistere  a sistema |
| DESCRIZIONE | DOPA_DESCRIZIONE | Obbligatoria |
| VOCE | VOF_VOCE_FATTURABILE_COD | Obbligatoria, deve essere censita a sistema |
| COMPONENTE | COMP_CODICE | Deve essere censita a sistema |
| QUOTAPARTE | COTP_QUOTA_PARTE | Deve essere censita a sistema |
| STRUTTURA_SOGLIE | SSCA_SSCA_COD | Se valorizzata, deve essere censita a sistema |
| SOGLIA | SCA_DESCRIZIONE | |
| PREZZO | DECO_PREZZO_APPLICATO, DECO_PREZZO_ORIGINE | Obbligatorio |
| UNITA_MISURA | UMI_CODICE_UNITA_MISURA | Se valorizzata, deve esistere a sistema |
| QUANTITA | DETD_QUANTITA_FATTURATA | Obbligatoria |
| ALTREVOCI | DOPA_ALTREVOCI | Deve essere S/N; Default N |
| ADESAURIMENTO | DOPA_ADESAURIMENTO | Deve essere S/N/E/ST/ET; Default N |
| ADESAURIMENTOCHIUSURE | DOPA_ADESAURIMENTO_CHIUSURE | Deve essere N/CC/CA/AC/AA/TC/TA; Default N |
| ANCHESEZERO | DOPA_ANCHESEZERO | Deve essere S/N; Default N |
| CORRELAZIONE | COR_CORRELAZIONE | Se valorizzata, deve esistere una correlazione specificata |
| ALIQUOTA_IVA | ALIQ_ALIQUOTA_IVA_COD | Se valorizzata, deve essere censita a sistema |
| FORZA_ALIQUOTA_IVA | DOPA_APPLICA_ALIQUOTA_PARTITA | Deve essere S/N; Default S |
| LIMITAZIONI | DOPA_LIMITAZIONI | Deve essere N/A/G/P/U/K/T/D; Default N |
| DECORRENZA_DAL | DOPA_DECORRENZADAL | Se valorizzata, deve essere una data valida |
| COMPETENZA_DAL | DOPA_COMPETENZADAL | Obbligatoria:<br/>• deve essere <= sysdate<br/>• deve essere <= competenza_al |
| COMPETENZA_AL | DOPA_COMPETENZAAL | Obbligatoria:<br/>• deve essere >= competenza_dal<br/>• se non valorizzata = competenza dal |
| NUMERO_RATE | DOPA_NUMERORATE | >0; default null |
| TIPO_INTERVALLO | DOPA_TIPOINTERVALLO | default null, altrimenti deve essere uguale a: A,M,G,D,E |
| IMPORTO_COSTANTE | DOPA_IMPORTORATA | default null<br/>stesso segno algebrico del totale (da calcolare in base a qta * prezzo) |
| DIFFERENZA | DOPA_RATADIFFERENZA | default null, altrimenti deve essere uguale a P, U |
| TIPO_DECORRENZADAL | DOPA_TIPODECORRENZADAL | Possibili valori: D/F/I/M/N; Se null, viene posta pari a D |
| PDR | FORN_FORNITURA_ID, SOG_SOGGETTO_ID, TSE_TIPO SERVIZIO_ID, DOPA_DESCRIZIONE, FORN_FORNITURA_ID | Utilizzato se non è popolato il campo "FORN_FORNITURA_COD"<br/>(NB: se sono null sia il codice forn che il cod pdr, il record sarà scartato) |
| CLASSE | | Deve essere censito a sistema sulla PRE_CLASSI_FORNITURA una classe avente il codice indicato |
| PIANO_ORARIO | | Se il piano orario è valorizzato anche la fascia oraria deve essere valorizzata. Se valorizzati entrambi, il piano orario e la fascia oraria devono essere stati caricati a sistema e associati fra loro |
| FASCIA_ORARIA | | |

### Tracciato File Excel - Del. 88/09

**Controlli specifici per acquisizione partite Delibera 88/09:**

| **Colonna Excel** | **da cui ricava:** | **Controlli** |
|-------------------|-------------------|---------------|
| **PDR** | FORN_FORNITURA_ID, SOG_SOGGETTO_ID, TSE_TIPO SERVIZIO_ID | • Deve esistere il PDR e la fornitura associata<br/>• Si prende la fornitura associata alla data inizio periodo della partita<br/>• Se il valore del parametro BIL_ABILITA_88 è pari a S, sarà verificato che la fornitura per cui creare la partita di bonus abbia una agevolazione associata |
| | PLAY_PLAYER_ID | Ricavato dalla Fornitura, con ruolo distribuzione |
| **IMPORTO UNITARIO** | DECO_PREZZO_APPLICATO, DECO_PREZZO_ORIGINE | Obbligatorio |
| **QUANTITA** | DETD_QUANTITA_FATTURATA | Obbligatoria<br/>uguale a (data fine periodo - data inizio periodo) + 1 |
| **IMPORTO TOTALE** | | Controlla che sia pari a Importo unitario * quantità |
| **DATA INIZIO PERIODO** | DETD_DATA_INIZIO_PERIODO | Obbligatoria<br/>= competenza inizio |
| **DATA FINE PERIODO** | DETD_DATA_FINE_PERIODO | Obbligatoria<br/>= competenza fine |
| **TIPOLOGIA** | DDAP_TIPOLOGIA | Sono valori alfanumerici liberi in quanto arrivano da altri sistemi di fatturazione (ad esempio aziende di distribuzione terze ACEA, ENI, ...) |
| **TIPO IMPORTO** | DDAP_TIPO_IMPORTO | A partire da questi valori, occorre andare sulla tabella di transcodifica **DOCB_DECOD_ACQU_PARTITE** e ricavare l'opzione più tutti gli altri valori |
| | FUNZ_FUNZIONALITA_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare la funzionalità, allora Imposta funzionalità = "ACQUISIZ_MASSIVA" |
| | OPT_OPZIONE_TARIFFARIA_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare l'opzione tariffaria, allora dalla funzionalità, tramite il parametro TAR_COD_OPZTAR, ricava l'opzione tariffaria |
| | VOF_VOCE_FATTURABILE_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare la voce, allora la ricava da OPT_OPZIONE_TARIFFARIA_ID<br/>deve essere collegata al TSE a partire dal PDR |
| | COMP_STORICO_ID, COMP_DATA_INI, COMP_VERSIONE | La ricava dalla voce e viene dato errore se una voce ha associato più di una componente |
| | REG_REGOLA_FATTURAZIONE_ID | Ricavabile dalla TAR_VOCI_REL_REGOLE |
| | COTP_STORICO_ID, COTP_QUOTA_PARTE, TPRZ_TIPO_PREZZO_ID, PRE_PREZZIARIO_ID | Ricavabili dalla voce tramite la TAR_VOCE_REL_COMPON; viene dato errore se una voce ha associato più quote parte |
| | SSCA_STRUTTURA_SOGLIE_ID | Ricavabile dalla voce tramite TAR_REGOLE_FATTURAZIONE<br/>Va a salvare sulla doc_dettaglio_componenti la struttura soglia ricavata sulla PRE_COMPON_REL_STRUTT_SOGL per id comp e quota parte (prende la quota, e quindi la sua PRE_COMPON_REL_STRUTT_SOGL, valida alla data di competenza della partita varia) |
| | SCA_SOGLIA_ID | Seleziono la prima soglia che trovo collegata con la SSCA_STRUTTURA_SOGLIE_ID |
| | UMI_UNITA_DI_MISURA_ID | Ricavabile dalla BAT_STRUTTURE_SOGLIE |
| | COR_CORRELAZIONE_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare la correlazione, allora è ricavabile da TAR_VOCE_REL_CORRELAZIONI (prendo la prima) |
| | ALIQ_ALIQUOTA_IVA_ID | Ricava l'aliquota iva dal codice iva tramite la BASE_CONF_COD_IVA (il codice iva, a sua volta, lo ricava dalla regola di fatturazione) |
| | DOPA_ALTREVOCI | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_ADESAURMENTO | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_ADESAURIMENTO_CHIUSURE | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_ANCHESEZERO | DEFAULT N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_APPLICA_ALIQUOTA_PARTITA | Default S (come nel pck) (se non la ricava dalla tabella di transcodifica) |
| | DOPA_LIMITAZIONI | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_TIPO_DECORRENZADAL | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare il tipo decorrenza, allora Imposta tipo_decorrenzadal = "D" (possibili valori: D/F/I/M/N) |
| | DOPA_DECORRENZADAL | Se DOPA_TIPO_DECORRENZADAL è diverso da D, allora non va valorizzata; altrimenti è obbligatoria e se null viene posta pari alla Sysdate |
| | DOPA_DESCRIZIONE | Obbligatorio, valorizzato con "Partita relativa alla fornitura " + Fornitura |

### Tracciato File Excel - Del. 88/09 SIU32

**Controlli specifici per acquisizione partite Delibera 88/09 SIU32:**

| **Colonna Excel** | **da cui ricava:** | **Controlli** |
|-------------------|-------------------|---------------|
| **PLAYER-UNITA' ORGANIZZATIVA** | **PLAY_PLAYER_ID** | **Non li consideriamo nell'acquisizione.** |
| **PDR** | FORN_FORNITURA_ID, SOG_SOGGETTO_ID, TSE_TIPO SERVIZIO_ID | • Deve esistere il PDR e la fornitura associata<br/>• Si prende la fornitura associata alla data inizio periodo della partita<br/>• Se il valore del parametro BIL_ABILITA_88 è pari a S, sarà verificato che la fornitura per cui creare la partita di bonus abbia una agevolazione associata |
| | PLAY_PLAYER_ID | Ricavato dalla Fornitura, con ruolo distribuzione |
| **CODICE FISCALE**<br/>**PARTITA IVA**<br/>**RAGIONE SOCIALE** | | Non li consideriamo nell'acquisizione. |
| **IMPORTO UNITARIO** | DECO_PREZZO_APPLICATO, DECO_PREZZO_ORIGINE | Obbligatorio |
| **QUANTITA** | DETD_QUANTITA_FATTURATA | Obbligatoria<br/>uguale a (data fine periodo - data inizio periodo) + 1 |
| **IMPORTO** | | Controllo che sia pari a Importo unitario * quantità |
| **DATA INIZIO PERIODO** | DETD_DATA_INIZIO_PERIODO | Obbligatoria<br/>= competenza inizio |
| **DATA FINE PERIODO** | DETD_DATA_FINE_PERIODO | Obbligatoria<br/>= competenza fine |
| **TIPOLOGIA** | DDAP_TIPOLOGIA<br/>DDAP_TIPOIMPORTO | Valore alfanumerico libero in quanto arriva da altri sistemi di fatturazione (ad esempio aziende di distribuzione terze ACEA, ENI, ...)<br/>A partire da questo valore, occorre andare sulla tabella di transcodifica **DOCB_DECOD_ACQU_PARTITE** e ricavare l'opzione più tutti gli altri valori.<br/>**NB: nel tracciato si ha solo la tipologia, sulla tabella di transcodifica si suppone di avere una riga con TIPOLOGIA = TIPO IMPORTO** |
| | FUNZ_FUNZIONALITA_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare la funzionalità, allora Imposta funzionalità = "ACQUISIZ_MASSIVA" |
| | OPT_OPZIONE_TARIFFARIA_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare l'opzione tariffaria, allora dalla funzionalità, tramite il parametro TAR_COD_OPZTAR, ricava l'opzione tariffaria |
| | VOF_VOCE_FATTURABILE_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare la voce, allora la prende da OPT_OPZIONE_TARIFFARIA_ID<br/>deve essere collegata al TSE a partire dal PDR |
| | COMP_STORICO_ID, COMP_DATA_INI, COMP_VERSIONE | La ricava dalla voce e viene dato errore se una voce ha associato più di una componente |
| | REG_REGOLA_FATTURAZIONE_ID | Ricavabile dalla TAR_VOCI_REL_REGOLE |
| | COTP_STORICO_ID, COTP_QUOTA_PARTE, TPRZ_TIPO_PREZZO_ID, PRE_PREZZIARIO_ID | Ricavabili dalla voce tramite la TAR_VOCE_REL_COMPON; viene dato errore se una voce ha associato più quote parte |
| | SSCA_STRUTTURA_SOGLIE_ID | Ricavabile dalla voce tramite TAR_REGOLE_FATTURAZIONE<br/>Va a salvare sulla doc_dettaglio_componenti la struttura soglia ricavata sulla PRE_COMPON_REL_STRUTT_SOGL per id comp e quota parte (prende la quota, e quindi la sua PRE_COMPON_REL_STRUTT_SOGL, valida alla data di competenza della partita varia) |
| | SCA_SOGLIA_ID | Seleziono la prima soglia che trovo collegata con la SSCA_STRUTTURA_SOGLIE_ID |
| | UMI_UNITA_DI_MISURA_ID | Ricavabile dalla BAT_STRUTTURE_SOGLIE |
| | COR_CORRELAZIONE_ID | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare la correlazione, allora è ricavabile da TAR_VOCE_REL_CORRELAZIONI (prende la prima) |
| | ALIQ_ALIQUOTA_IVA_ID | Ricava l'aliquota iva dal codice iva tramite la BASE_CONF_COD_IVA (il codice iva, a sua volta, lo ricava dalla regola di fatturazione) |
| | DOPA_ALTREVOCI | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_ADESAURMENTO | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_ADESAURIMENTO_CHIUSURE | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_ANCHESEZERO | DEFAULT N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_APPLICA_ALIQUOTA_PARTITA | Default S (come nel pck) (se non la ricava dalla tabella di transcodifica) |
| | DOPA_LIMITAZIONI | Default N (se non la ricava dalla tabella di transcodifica) |
| | DOPA_TIPO_DECORRENZADAL | Se dalla terna TIPOLOGIA/TIPOIMPORTO/PLAYERDIS non riesce a ricavare il tipo decorrenza, allora Imposta tipo_decorrenzadal = "D" (possibili valori: D/F/I/M/N) |
| **DESCRIZIONE** | DOPA_DESCRIZIONE | Se non valorizzato, pari a "Partita relativa alla fornitura " + Fornitura |
| **DATA DECORRENZA** | DOPA_DECORRENZADAL | Se DOPA_TIPO_DECORRENZADAL è diverso da D, allora non va valorizzata; altrimenti è obbligatoria e se null viene posta pari alla Sysdate |
| **DATA TERMINE**<br/>**MESE RINNOVO**<br/>**TIPO_RIGA** | | Da non acquisire |

### Gestione Classe Fornitura, Piano e Fascia Oraria

Lo sviluppo prevede inoltre che per il **Codice Classe di Fornitura** venga conservata la tripletta relativa alla classe di fornitura sulla tabella di dettaglio componenti; occorre conservare anche la relazione per il **Piano Orario** e la **Fascia Oraria** identificata dall'id della tabella di associazione fra piano orario e fascia oraria. 

In particolare, mentre la classe di fornitura non è mai valorizzata nella gestione di una partita, l'associazione piano/fascia è ricavata dall'opzione tariffaria associata alla voce.

#### Regole di Gestione

I tre campi sono **opzionali**, per cui nessun controllo verrà effettuato sulla loro valorizzazione o contenuto, in fase di acquisizione del tracciato.

Qualora non fossero valorizzati, l'acquisizione massiva continuerebbe a lavorare ricavando fascia/piano orario dall'opzione tariffaria associata alla voce.

Se la Classe non viene passata, sul tracciato continuerà ad essere NULL.

**Nota Importante:** Sarà cura dell'operatore indicare gli importi unitari congruenti alle altre informazioni presenti sul tracciato; il sistema non effettuerà nessun controllo di congruenza in quanto implementando una simile logica sarebbe impossibile eseguire conguagli tariffari/imposte tramite partite.

#### Controlli di Preelaborazione

L'elaborazione massiva dopo aver conservato i campi nella tabella d'appoggio, si occuperà anche di effettuare i seguenti controlli sui campi acquisiti:

1. **Classe Fornitura:** Se non esiste il codice classe di fornitura presente nel tracciato, il record verrà scartato in fase di pre-elaborazione con il seguente messaggio di scarto: *"Non è stato possibile ricavare la classe di fornitura a partire dal codice presente nel tracciato"*

2. **Piano/Fascia Oraria - Validazione Coppia:** Nel caso risulti popolato uno solo dei due campi piano/fascia oraria, il record verrà scartato in fase di pre-elaborazione con il seguente messaggio: *"La coppia piano orario/fascia oraria non è correttamente valorizzata i campi devono essere entrambi valorizzati o entrambi vuoti"*

3. **Piano/Fascia Oraria - Associazione:** Se il piano orario e la fascia oraria sono valorizzati nel file, ma non sono stati caricati a sistema e/o non sono associati fra loro, il record verrà scartato in fase di pre-elaborazione con il seguente messaggio di scarto: *"Non è stato possibile ricavare l'associazione fra il piano e la fascia presenti nel tracciato"*

Se il record non è stato scartato in fase di pre-elaborazione verranno conservate le informazioni necessarie al passaggio in effettivo dell'elaborazione aggiornando la tabella d'appoggio (nello specifico, occorre ricavare e conservare sulla tabella oltre ai codici già acquisiti anche la tripletta storica della classe di fornitura e la tripletta storica dell'associazione piano/fascia).

### Maschere di Transcodifica Partite di Bonus

Per quanto riguarda l'acquisizione massiva relativa ai seguenti tipi di elaborazione:

- Acquisizione Massiva Partite Del. 88/09
- Acquisizione Massiva Partite Del. 88/09 SIU32

la tabella **DOCB_DECOD_ACQU_PARTITE** funge da tabella di parametrizzazione.

A tale tabella si accede per **TIPOLOGIA** e **TIPOIMPORTO** presenti nel tracciato e per **PLAYER** di distribuzione associato al PDR.

Al fine di popolare tale tabella di transcodifica, sono previste le relative maschere di Gestione e Ricerca.

#### Maschera Gestione Decodifica

La pagina di gestione decodifica conterrà:

1. **Area dati elaborazione:** codice, descrizione, descrizione breve
2. **Area dati di accesso:** tipologia, tipo importo e player
3. **Area dati ricavati:** opzione tariffaria, voce fatturabile, correlazione, funzionalità, altre voci, ad esaurimento, ad esaurimento chiusure, anche se zero, applica aliquota, limitazioni, tipo decorrenza

##### Specifiche Campi Gestione Decodifica

| **Campo** | **Visibilità** | **Note** | **Lov (C/PU)** | **Imp/Vis** | **Obblig.** |
|-----------|----------------|----------|----------------|-------------|-------------|
| | | | | **Crea/Modifica** | |
| **Struttura: gestione** | | | | | |
| Codice | SA | | | Imp/Vis | SA |
| Descrizione e descrizione breve | SA | | | Imp/Vis | SA |
| **Struttura: Dati Principali** | | | | | |
| Tipologia | SA | | | Imp/Vis | SA |
| Tipo Importo | SA | | | Imp/Vis | SA |
| Player | SA | | | Imp/Vis | SA |
| **Struttura: altri dati** | | | | | |
| Opzione Tariffaria | SA | | | Imp/Vis | |
| Voce Fatturabile | SA | | | Imp/Vis | |
| Correlazione | SA | | | Imp/Vis | |
| Funzionalità | SA | | | Imp/Vis | |
| Altre Voci | SA | Possibili valori: S/N | | Imp/Vis | |
| Ad esaurimento | SA | Possibili valori:<br/>**N**=partita normale<br/>**S**=erosione imponibile<br/>**E**=erosione importi<br/>**ST**=erosione imponibile completa<br/>**ET**=erosione importi completa | | Imp/Vis | |
| Ad esaurimento chiusure | SA | Possibili valori:<br/>**N**=niente chiusure<br/>**CC**=chiusure per cadenza solo a consuntivo<br/>**CA**=chiusure per cadenza anche in acconto<br/>**AC**=chiusure per fine agevolazione solo a consuntivo<br/>**AA**=chiusure per fine agevolazione anche in acconto<br/>**TC**=chiusure per cadenza e fine agevolazione solo a consuntivo<br/>**TA**=chiusure per cadenza e fine agevolazione anche in acconto | | Imp/Vis | |
| Anche se zero | SA | Possibili valori: S/N | | Imp/Vis | |
| Applica aliquota | SA | Possibili valori: S/N | | Imp/Vis | |
| Limitazioni | SA | Possibili valori:<br/>**N**: nessuna<br/>**A**: No Acconto<br/>**G**: Fatture Generiche<br/>**P**: Preventivo<br/>**U**: Ultima Bolletta | | Imp/Vis | |
| Tipo decorrenza | SA | Possibili valori:<br/>**D**: Data Decorrenza<br/>**I**: DataInizioCompetenza Minore DataLetturaFatturata<br/>**F**: DataFineCompetenza Minore DataLetturaFatturata<br/>**M**: DataInizioCompetenza Minore DataFattQuotaFissa<br/>**N**: DataFineCompetenza Minore DataFattQuotaFissa | | Imp/Vis | |

#### Maschera Ricerca Decodifica

La pagina di ricerca Decodifiche è composta dalle seguenti Views:

##### View Filtri di Ricerca

| **Campo** | **Visibilità** | **Note** | **Lov (C/PU)** | **Imp/Vis** | **Obblig.** |
|-----------|----------------|----------|----------------|-------------|-------------|
| | | | | **Ricerca** | |
| **Struttura: filtri ricerca** | | | | | |
| Codice | SA | | | Imp | No |
| Descrizione | SA | | | Imp | No |
| **Ricerca per info principali** | | | | | |
| Tipologia | SA | | | Imp | No |
| Tipo Importo | SA | | | Imp | No |
| Player | SA | | | Imp | No |
| **Bottoni di form** | | | | | |
| Reset | | | | | |
| Schedula | | | | | |
| Cerca dettaglio | | | | | |
| Cerca | | | | | |
| **Bottoni di collegamenti esterni** | | | | | |
| Ricerca | | | | | |
| Nuovo | | | | | |

##### View Risultati Ricerca

| **Campo** | **Visibilità** | **Note** | **Lov** | **Imp/Vis** |
|-----------|----------------|----------|---------|-------------|
| **Struttura: risultati ricerca** | | | | |
| **Colonne in Griglia:** | | | | |
| Codice | SA | | | Vis |
| Lingua | SA | | | Vis |
| Descrizione | SI | | | Vis |
| Tipologia | SA | | | Vis |
| Tipo Importo | SA | | | Vis |
| Player | SA | | | Vis |
| Bottone di riga di dettaglio | SA | Clikkando si apre la form di gestione Decodifica in modalità visualizzazione/modifica | | |
| **Bottoni di form** | | | | |
| Stampa elenco | SA | | | |
| **Bottoni di collegamenti esterni** | | | | |
| Ricerca | | | | |
| Nuovo | | | | |

## Passaggio in definitivo dati precaricati

Dopo aver caricato il file xls nella tabella d'appoggio, si può procedere con il salvataggio dei dati precaricati con successo. Per far questo, occorre effettuare un cambio di stato nell'elaborazione di riferimento, portando il workflow dallo stato **"Generato"** allo stato **"Elaborato in Prova"**. 

Così facendo, non sarà più possibile caricare il file xls, e si abiliterà il bottone **"SALVA IN DEFINITIVO"**, che ci permette di lanciare il processo schedulato che si occupa del salvataggio definitivo delle partite.

### Gestione Duplicati

La tabella dei dati di elaborazione conterrà un campo che indica se il record sia stato effettivamente salvato sulle tabelle definitive o meno. Questo per evitare che l'utente, cliccando più volte il btn SALVA IN DEFINITIVO, crei più volte la stessa partita. 

Inoltre, se c'è stato qualche problema nel salvataggio in tabella sarà presente un altro campo che conterrà la descrizione dell'errore.

## PARAMETRIZZAZIONE

Per quanto riguarda l'acquisizione massiva relativa ai seguenti tipi di elaborazione:

- Acquisizione Massiva Partite Del. 88/09
- Acquisizione Massiva Partite Del. 88/09 SIU32

### Tabella di Parametrizzazione DOCB_DECOD_ACQU_PARTITE

La tabella **DOCB_DECOD_ACQU_PARTITE** funge da tabella di parametrizzazione.

A tale tabella si accede per **TIPOLOGIA** e **TIPOIMPORTO** presenti nel tracciato e per **PLAYER** di distribuzione associato al PDR.

In base a questa terna, viene effettuata una select sulla tabella per estrarre:

- `DDAP_OPT_TARIFFARIA_ID` - VARCHAR2(16)
- `DDAP_VOCE_FATTURABILE_ID` - VARCHAR2(16)
- `DDAP_ALTREVOCI` - VARCHAR2(5) default 'N'
- `DDAP_ADESAURIMENTO` - VARCHAR2(5) default 'N'
- `DDAP_ADESAURIMENTOCHIUSURE` - VARCHAR2(5) default 'N'
- `DDAP_ANCHESEZERO` - VARCHAR2(5) default 'N'
- `DDAP_APPLICA_ALIQUOTA_PARTITA` - VARCHAR2(5) default 'S'
- `DDAP_LIMITAZIONI` - VARCHAR2(5) default 'N'
- `DDAP_COR_CORRELAZIONE_ID` - VARCHAR2(16)
- `DDAP_FUNZ_FUNZIONALITA_ID` - VARCHAR2(16)
- `DDAP_TIPO_DECORRENZADAL` - VARCHAR2(5) default 'D'

#### Logica di Selezione

Se la select su tale tabella estrae più record, allora l'acquisizione va in scarto; altrimenti (se non vengono trovati record oppure ne viene trovato uno) vengono effettuati i controlli che si trovano negli schemi precedenti per la tipologia "Acquisizione Massiva Partite Del. 88/09" ed per la tipologia "Acquisizione Massiva Partite Del. 88/09 SIU32".

**Nota importante:** Per la tipologia "Acquisizione Massiva Partite Del. 88/09 SIU32", visto che nel tracciato .xls è presente solo la colonna "TIPOLOGIA", andranno inseriti i record di parametrizzazione con **"TIPOIMPORTO" = "TIPOLOGIA"**.

### Parametro BIL_ABILITA_88

Occorre gestire il parametro **BIL_ABILITA_88**. Il valore assunto da tale parametro indica se sono abilitati i controlli di ammissibilità sulle forniture che si stanno caricando a sistema. 

In particolare, se il valore di tale parametro è pari a **S**, sarà verificato che la fornitura per cui creare la partita di bonus abbia una agevolazione associata.

| Parametro | **BIL_ABILITA_88** | **Descrizione** |
|-----------|-------------------|-----------------|
| **Nome** | BIL_ABILITA_88 | ABILITA CONTROLLI SU FORNITURA PER LA CREAZIONE DI PARTITE BONUS DEL.88/09 |
| **Gerarchia** | ARC | Archivio documenti |
| **Dominio** | GEN_SN | Contiene i valori S/N |
| **Valori ed effetto** | **N** | Controlli non abilitati - Default |
| | **S** | Controlli abilitati |

Per maggiori dettagli sull'uso dei parametri del Billing, fare riferimento alla documentazione citata in §[3](#riferimenti).[II](#_Ref404341413).

---

# Acquisizione Partite File Incassi

Lo sviluppo descritto in questo capitolo consente le seguenti operazioni:

1. **Caricamento massivo partite interessi legali e spese di recupero credito**
2. **Fatturazione di queste partite**
3. **Chiusura massiva di queste fatture**

L'acquisizione delle partite, effettuata tramite la form accessibile dal menù **"Billing Emissione\Elaborazioni Massive"**, prevede la creazione di un'elaborazione associata al tipo di elaborazione: **"Caricamento Interessi Legali e spese di recupero Crediti"**.

## Descrizione della funzionalità di FE

### Stato Workflow "Generata"

L'operatore preme il pulsante **"carica file"** per acquisire il file incassi: il formato del file della funzionalità è quello visto in precedenza per "ACQUISIZIONE MASSIVA PARTITE", che sarà lo stesso utilizzato poi per il nuovo tipo elaborazione creato per acquisire il file contenente gli incassi capitale, interessi legali e spese di recupero.

Può visualizzare in griglia i record del file acquisito (come per l'acquisizione massiva partite).

**Provenienza:** Le partite provenienti dall'acquisizione con tipo di elaborazione **"Caricamento Interessi Legali e spese di recupero Crediti"** avranno tutte la stessa provenienza che sarà **ACQ_INT_REC_CRD**.

### Stato Workflow "Elaborato in prova"

Una volta visualizzati i dati nella griglia, ed eventualmente controllato gli errori di acquisizione del file, l'operatore potrà salvare le partite in definitivo tramite il bottone **"salva in definitivo"**.

La pressione del bottone "salva in definitivo" aprirà lo schedulatore per l'inserimento in definitivo delle partite.

Quando l'elaborazione si trova in questo stato l'operatore può acquisire in definitivo n volte le partite, se già non sono state acquisite (per permettere di acquisire eventuali partite andate in errore in un secondo momento).

Se il processo schedulato termina correttamente, generando quindi le partite in definitivo, è possibile passare allo stato dell'elaborazione in effettivo.

### Stato Workflow "Effettivo"

Viene abilitato il bottone **"Assegna Emissione"** che permetterà la creazione schedulata di un'emissione. In particolare, sarà disponibile una popup tramite la quale attribuire i parametri di fatturazione e le date di emissione per fatturare le forniture sulle quali sono state generate le partite.

Appena il task termina e quindi viene creata l'emissione, tramite la lentina presente in pagina accanto al campo "Emissione", sarà possibile aprire in popup l'emissione creata.

## Fatturazione Partite acquisite

Di seguito si riportano le operazioni da effettuare per fatturare le partite acquisite.

La popup di gestione emissione dovrà essere aperta con i seguenti campi già precompilati:

- **Nuova modalità di Selezione** creata appositamente per questa funzionalità
- **Flag attivo su "Fattura solo a Partite"**
- **Provenienza partite** già valorizzata con la Provenienza che l'utente ha inserito sulla form di elaborazione
- **Il workflow** dovrà essere in stato **"Parametri Fatturazione Validati"**

### Comportamento Calcolo

Il calcolo, in presenza di questa nuova modalità di selezione, si comporterà come per l'emissione bollette a sportello (non seleziona la fornitura in quanto già selezionata dalla form).

**NB:** L'emissione non deve generare gli azzeramenti perché altrimenti si genererebbero i riscontri automatici; prevedere il non azzeramento sulla nuova modalità di selezione.

Solo se l'emissione risulterà postfatturata, si abiliterà nella pagina di gestione dell'elaborazione un nuovo bottone che permetterà di schedulare l'Estrazione File Incassi Bancoposta.

### Spostamento forniture su gruppo di fatturazione

Per gestire l'emissione, si selezionano in modo automatico le forniture sulle quali sono state generate le partite, per processarle con la fatturazione come fatto per es. dall'emissione bolletta da sportello (vedi §[3](#riferimenti).[III](#_Ref405458049)).

## Gestione RID

In fase di calcolo non si gestiscono i RID sulle forniture associate all'emissione con questa modalità di selezione. Per la funzionalità di selezione si veda §[3](#riferimenti).[III](#_Ref405458049)

## Esclusione Partite attive non di Recupero Crediti

Si indicherà di fatturare solo le partite che hanno la provenienza utilizzata per il caricamento delle partite, tutte le altre verranno escluse dal calcolo.

## Estrazione File Incassi Bancoposta

Quando lo stato di workflow dell'elaborazione si troverà in stato **"Elaborazione in Effettivo"**, e solo se l'emissione risulterà postfatturata, si abiliterà un nuovo bottone che permetterà di schedulare l'Estrazione File Incassi Bancoposta (vedi §[3](#riferimenti).[V](#_Ref405458931)).

Verrà aggiunta una nuova tab sulla form che visualizzerà questo file prodotto, con la possibilità di salvare il file.

## Parametrizzazione

Necessario creare:

1. **Nuovo gruppo di fatturazione** accessibile da menù **"Billing Emissione/Gruppi"**
2. **Nuova modalità di selezione** accessibile da menù **"Billing Emissione/Anagrafiche/Modalità Selezione Fatture"**
3. **Nuova provenienza** (consigliabile) accessibile da menù **"Billing Emissione/Anagrafiche/Provenienze"**

---

# REPORT DELLE AMBIGUITÀ

Questa sezione documenta le ambiguità identificate nel documento originale che richiedono chiarimenti o decisioni.

## Ambiguità Terminologiche

| **ID** | **Elemento Ambiguo** | **Contesto** | **Tipo Ambiguità** | **Possibili Interpretazioni** | **Impatto** | **Risoluzione Suggerita** |
|--------|----------------------|--------------|-------------------|------------------------------|-------------|---------------------------|
| **AMB-001** | "Ad esaurimento chiusure" | Campo della tabella di transcodifica | Semantica | Valori "CC", "CA", "AC", "AA", "TC", "TA" - non è chiaro il significato di "cadenza" vs "fine agevolazione" | Configurazione errata partite bonus | Documentare in dettaglio le differenze tra i vari valori e fornire esempi d'uso |
| **AMB-002** | "Tipo Decorrenza Dal" valori M/N | Specifiche campo | Semantica | "DataInizioCompetenza Minore DataFattQuotaFissa" vs "DataFineCompetenza Minore DataFattQuotaFissa" - non è chiaro cosa si intenda per "DataFattQuotaFissa" | Fatturazione errata delle partite | Specificare l'origine e il significato del campo "DataFattQuotaFissa" |
| **AMB-003** | "Anche se Zero" | Comportamento fatturazione | Funzionale | Non è chiaro se con flag S vengono emesse fatture a zero o solo righe a zero all'interno di fatture esistenti | Generazione documenti non previsti | Esemplificare il comportamento con casi d'uso concreti |
| **AMB-004** | "Con Altre Voci" (DOPA_ALTREVOCI) | Logica di fatturazione | Funzionale | Non è esplicitato il comportamento quando il flag è S vs N | Raggruppamento partite in fattura | Documentare la logica di aggregazione/separazione delle partite in fattura |
| **AMB-005** | Codice Limitazione "K" | Descrizione limitazioni | Semantica | "Nessuna tranne data disdetta minore data inizio competenza partita" - la formulazione è ambigua | Esclusione errata partite dalla fatturazione | Riformulare con logica booleana chiara |
| **AMB-006** | "Differenza" rate (P/U) | Gestione rateizzazione | Funzionale | Non è chiaro se la differenza è aggiunta alla prima/ultima rata o se sostituisce l'importo costante | Calcolo errato importi rate | Specificare la formula esatta di calcolo delle rate |
| **AMB-007** | Elaborazione "n volte" in stato Prova | Logica di salvataggio | Funzionale | "l'operatore può acquisire in definitivo n volte" - ambiguo se si riferisce al riprocessamento degli stessi record o a nuovi caricamenti | Duplicazione partite o blocco operatività | Chiarire se si tratta di retry o multi-batch |
| **AMB-008** | Player di distribuzione | Acquisizione Del.88/09 SIU32 | Strutturale | La colonna "PLAYER-UNITA' ORGANIZZATIVA" viene ignorata ma il PLAY_PLAYER_ID viene ricavato dalla fornitura - possibile disallineamento | Player errato su partite bonus | Validare che il player della fornitura coincida con quello del file o gestire l'override |
| **AMB-009** | "Tripletta storica" | Persistenza dati storici | Tecnica | Riferimenti a "tripletta storica classe fornitura" e "tripletta piano/fascia" senza specificare i tre campi coinvolti | Errori in query di estrazione dati storici | Documentare esattamente i campi delle triplette (es: ID, DATA_INIZIO, VERSIONE) |
| **AMB-010** | Azzeramenti RID | Gestione riscontri | Funzionale | Si menziona di "non generare azzeramenti" per evitare riscontri automatici ma non è chiaro il caso d'uso | Gestione errata incassi automatici | Documentare il flusso completo RID/riscontri/azzeramenti |

## Ambiguità Tecniche

| **ID** | **Elemento Ambiguo** | **Contesto** | **Descrizione** | **Impatto** | **Risoluzione Suggerita** |
|--------|----------------------|--------------|-----------------|-------------|---------------------------|
| **TEC-001** | Tabella d'appoggio | Preelaborazione | Nome e struttura della tabella temporanea non specificati | Implementazione | Definire DDL della tabella di staging |
| **TEC-002** | Tracciato Excel preciso | Formato file input | Non sono specificate: riga di intestazione, separatori, encoding, gestione celle vuote | Parsing file | Fornire template Excel con esempio compilato |
| **TEC-003** | Schedulatore | Processi batch | Non è chiaro quale schedulatore viene utilizzato (DBMS_SCHEDULER, cron, altro) | Deploy e monitoring | Specificare tecnologia di schedulazione |
| **TEC-004** | Gestione transazionalità | Salvataggio definitivo | Non è specificato il comportamento in caso di errore parziale (rollback totale vs parziale) | Integrità dati | Definire strategia di commit (all-or-nothing vs parziale) |
| **TEC-005** | Performance grandi volumi | Acquisizione massiva | Non sono indicati limiti di righe per file o strategie di paginazione/chunking | Scalabilità | Definire limiti tecnici e strategie per volumi elevati |

## Ambiguità di Business Rule

| **ID** | **Elemento Ambiguo** | **Contesto** | **Descrizione** | **Impatto** | **Risoluzione Suggerita** |
|--------|----------------------|--------------|-----------------|-------------|---------------------------|
| **BUS-001** | Controllo congruenza prezzi | Acquisizione standard | Il documento afferma che "il sistema non effettuerà controlli di congruenza" per permettere conguagli, ma non è chiaro se ci sono limiti di ragionevolezza | Errori materiali non intercettati | Definire soglie di warning (es: >100% scostamento dal prezziario) |
| **BUS-002** | Agevolazione Del.88/09 | Parametro BIL_ABILITA_88=S | Non è specificato cosa accade se una fornitura non ha agevolazione: scarto totale o solo warning? | Blocco operatività vs errori silenti | Definire comportamento esatto e messaggistica |
| **BUS-003** | Gestione IVA forzata | Forza Aliquota IVA | Non è chiaro se l'aliquota forzata sovrascrive anche in caso di esenzioni/inversione contabile | Calcolo IVA errato | Documentare casi particolari (esenti, esclusi, reverse charge) |
| **BUS-004** | Competenza sovrapposta | Acquisizione multipla | Non è gestito il caso di partite con competenze sovrapposte sulla stessa fornitura/voce | Doppia fatturazione | Definire controllo unicità o politica di aggregazione |
| **BUS-005** | Fattura solo a partite | Emissione recupero crediti | Non è specificato se possono coesistere partite di recupero crediti con consumi normali sulla stessa fattura | Separazione documenti | Chiarire policy di segregazione documenti |

## Ambiguità di Riferimenti

| **ID** | **Elemento Ambiguo** | **Contesto** | **Descrizione** | **Impatto** | **Risoluzione Suggerita** |
|--------|----------------------|--------------|-----------------|-------------|---------------------------|
| **RIF-001** | Riferimenti anchor non risolti | Documenti citati | Anchor HTML come `[]{#_Ref401849054 .anchor}` non hanno titoli leggibili | Navigazione documentazione | Sostituire con riferimenti descrittivi |
| **RIF-002** | Riferimento "Figura 8" | Gestione Emissione | Il documento cita "Figura 8 -- Elaborazioni Massive -- Stato Generata" ma non è presente l'immagine | Comprensione UI | Allegare screenshot o mockup delle maschere |
| **RIF-003** | Riferimento "Figura 9" | Gestione Emissione | Il documento cita "Figura 9 -- Gestione Emissione" ma l'immagine non è presente | Comprensione UI | Allegare screenshot o mockup delle maschere |
| **RIF-004** | Parametro TAR_COD_OPZTAR | Logica di fallback | Citato ma non documentato nel documento corrente | Configurazione | Aggiungere sezione parametri o riferimento a MT_Parametri |

## Ambiguità di Workflow

| **ID** | **Elemento Ambiguo** | **Contesto** | **Descrizione** | **Impatto** | **Risoluzione Suggerita** |
|--------|----------------------|--------------|-----------------|-------------|---------------------------|
| **WKF-001** | Transizione workflow | Stati G?P?E | Non è chiaro se sono possibili ritorni indietro (es: da E a P per correzioni) | Gestione errori post-produzione | Definire diagramma stati completo con transizioni |
| **WKF-002** | Cancellazione elaborazione | Stato Generato | Non è specificato se è possibile cancellare un'elaborazione e in quali stati | Garbage collection | Definire policy di retention e cancellazione |
| **WKF-003** | Modifica elaborazione Effettiva | Stato E | Non è chiaro se dopo il passaggio in Effettivo l'elaborazione è in sola lettura | Storicizzazione e audit | Definire policy di immutabilità |

## Raccomandazioni per Fase Successiva

Per la **Stage 3 (Generazione Q&A)**, si raccomanda di:

1. **Prioritizzare** le ambiguità marcate con impatto Alto per generare domande di chiarimento
2. **Creare scenari d'uso** per ambiguità funzionali (AMB-003, AMB-004, AMB-006, AMB-007)
3. **Generare domande tecniche** per gli analisti/sviluppatori su ambiguità TEC-001 attraverso TEC-005
4. **Preparare checklist di validazione** per le business rule ambigue (BUS-001 attraverso BUS-005)
5. **Richiedere aggiornamento documentazione** per risolvere RIF-001 attraverso RIF-004

---

## FAQ

### Come si crea una nuova acquisizione massiva di partite in Net@SIU?

Per creare una nuova acquisizione massiva di partite in Net@SIU, accedere al menu Billing Emissione > Elaborazioni Massive e seguire questi passaggi:

1. **Creare una nuova elaborazione**: inserire descrizione e descrizione breve, selezionare il tipo di elaborazione tra "Acquisizione Massiva Partite" (standard), "Acquisizione Massiva Partite Del. 88/09" (bonus sociale Delibera AEEG 88/09), o "Acquisizione Massiva Partite Del. 88/09 SIU32" (bonus per sistema SIU32). L'elaborazione viene creata nello stato workflow "Generato (G)".

2. **Preparare il file Excel**: il file deve rispettare il tracciato specifico per il tipo di elaborazione scelto. Per acquisizione standard i campi obbligatori sono: FORNITURA, DESCRIZIONE, VOCE, PREZZO, QUANTITA, COMPETENZA_DAL, COMPETENZA_AL. Per acquisizioni Del. 88/09 sono obbligatori: PDR, IMPORTO UNITARIO, QUANTITA, IMPORTO TOTALE, DATA INIZIO PERIODO, DATA FINE PERIODO, TIPOLOGIA, TIPO IMPORTO.

3. **Caricare il file Excel**: utilizzare il bottone "carica file" per acquisire il file. Il sistema esegue automaticamente la preelaborazione caricando i dati in una tabella di appoggio e dividendo i record validi dagli scarti.

4. **Verificare i dati caricati**: controllare nella griglia i dati caricati con successo nel tab "Dati" e gli eventuali scarti con relativa motivazione dell'errore. È possibile filtrare per fornitura, voce, range importo e range quantità.

5. **Passare in definitivo**: cambiare lo stato workflow da "Generato" a "Elaborato in Prova (P)" e utilizzare il bottone "SALVA IN DEFINITIVO" per schedulare l'inserimento definitivo delle partite a sistema.

6. **Completare l'elaborazione**: una volta salvate le partite, è possibile portare l'elaborazione nello stato "Elaborato in Effettivo (E)" per chiudere il processo.

Il sistema genera automaticamente il codice elaborazione al salvataggio e applica tutti i controlli di validazione previsti per il tipo di elaborazione selezionato.

### Quali sono le principali differenze tra i tre tipi di acquisizione massiva partite?

I tre tipi di acquisizione massiva partite in Net@SIU differiscono per tracciato Excel, logica di validazione e destinazione d'uso:

**Acquisizione Massiva Partite Standard**: è la modalità più flessibile e completa. Richiede la valorizzazione manuale di tutti i campi nel tracciato Excel inclusi FORNITURA, DESCRIZIONE, VOCE, COMPONENTE, QUOTAPARTE, PREZZO, QUANTITA, COMPETENZA_DAL/AL. Supporta funzionalità avanzate come rateizzazione (NUMERO_RATE, TIPO_INTERVALLO, IMPORTO_COSTANTE, DIFFERENZA), classe fornitura, piano e fascia oraria. È indicata per partite varie generiche come contributi, penali, conguagli tariffari, indennizzi.

**Acquisizione Massiva Partite Del. 88/09**: è specializzata per il caricamento di partite bonus sociale secondo la Delibera AEEG 88/09. Il tracciato richiede PDR (anziché codice fornitura), IMPORTO UNITARIO, QUANTITA (calcolata come giorni del periodo), IMPORTO TOTALE, DATA INIZIO/FINE PERIODO, TIPOLOGIA e TIPO IMPORTO. La maggior parte dei campi (voce fatturabile, componente, quota parte, aliquota IVA, correlazione, funzionalità) vengono ricavati automaticamente dalla tabella di transcodifica DOCB_DECOD_ACQU_PARTITE tramite la terna TIPOLOGIA/TIPOIMPORTO/PLAYER di distribuzione. Se il parametro BIL_ABILITA_88 è impostato su S, il sistema verifica che la fornitura abbia un'agevolazione associata.

**Acquisizione Massiva Partite Del. 88/09 SIU32**: è una variante del tracciato Del. 88/09 ottimizzata per sistemi SIU32. Differisce per avere solo la colonna TIPOLOGIA (senza TIPO IMPORTO separato) e include campi aggiuntivi come DESCRIZIONE e DATA DECORRENZA che nella Del. 88/09 standard vengono generati automaticamente. Le colonne PLAYER-UNITA' ORGANIZZATIVA, CODICE FISCALE, PARTITA IVA, RAGIONE SOCIALE, DATA TERMINE, MESE RINNOVO e TIPO_RIGA presenti nel tracciato vengono ignorate dall'acquisizione. Per la parametrizzazione, sulla tabella DOCB_DECOD_ACQU_PARTITE occorre inserire record con TIPOIMPORTO uguale a TIPOLOGIA.

Tutte e tre le modalità condividono il workflow Generato ? Elaborato in prova ? Elaborato in effettivo e la stessa logica di gestione scarti e passaggio in definitivo.

### Perché il mio file Excel viene scartato durante la preelaborazione e come posso risolvere gli errori più comuni?

Gli scarti durante la preelaborazione dell'acquisizione massiva partite avvengono quando i dati del file Excel non superano i controlli di validazione. Gli errori più comuni e le relative soluzioni sono:

**Campi obbligatori mancanti**: verificare che siano valorizzati tutti i campi obbligatori per il tipo di elaborazione. Per acquisizione standard: FORNITURA, DESCRIZIONE, VOCE, PREZZO, QUANTITA, COMPETENZA_DAL, COMPETENZA_AL. Per Del. 88/09: PDR, IMPORTO UNITARIO, QUANTITA, IMPORTO TOTALE, DATA INIZIO PERIODO, DATA FINE PERIODO. Il sistema scarta i record con campi obbligatori vuoti.

**Codici inesistenti a sistema**: controllare che le codifiche inserite (FORNITURA, VOCE, COMPONENTE, QUOTAPARTE, ALIQUOTA_IVA, CORRELAZIONE, UNITA_MISURA, STRUTTURA_SOGLIE) esistano effettivamente nelle anagrafiche di Net@SIU. Per acquisizioni Del. 88/09, verificare che il PDR esista e abbia una fornitura associata valida alla data inizio periodo.

**Errori di formato date**: le date (COMPETENZA_DAL, COMPETENZA_AL, DECORRENZA_DAL) devono essere valide e rispettare i vincoli: COMPETENZA_DAL <= COMPETENZA_AL, COMPETENZA_DAL <= data sistema. Per Del. 88/09 la QUANTITA deve corrispondere a (DATA FINE PERIODO - DATA INIZIO PERIODO) + 1 giorni.

**Valori domini errati**: verificare che i campi codificati rispettino i valori ammessi: ALTREVOCI/ADESAURIMENTO/ANCHESEZERO/FORZA_ALIQUOTA_IVA (S/N), ADESAURIMENTO (N/S/E/ST/ET), ADESAURIMENTOCHIUSURE (N/CC/CA/AC/AA/TC/TA), LIMITAZIONI (N/A/G/P/U/K/T/D), TIPO_DECORRENZADAL (D/F/I/M/N), TIPO_INTERVALLO (A/M/G/D/E), DIFFERENZA (P/U).

**Errori coppia piano orario/fascia oraria**: messaggio "La coppia piano orario/fascia oraria non è correttamente valorizzata" indica che uno solo dei due campi è popolato. Entrambi devono essere valorizzati o entrambi vuoti. Messaggio "Non è stato possibile ricavare l'associazione fra il piano e la fascia presenti nel tracciato" indica che i codici non sono associati a sistema.

**Errori classe fornitura**: messaggio "Non è stato possibile ricavare la classe di fornitura a partire dal codice presente nel tracciato" indica che il codice CLASSE inserito non esiste sulla tabella PRE_CLASSI_FORNITURA.

**Errori transcodifica Del. 88/09**: per acquisizioni Del. 88/09 e SIU32, se la terna TIPOLOGIA/TIPOIMPORTO/PLAYER di distribuzione restituisce più di un record dalla tabella DOCB_DECOD_ACQU_PARTITE, il record viene scartato. Verificare la parametrizzazione della tabella di transcodifica.

Consultare il tab "Scarti" nella maschera di elaborazione per visualizzare il messaggio di errore specifico per ogni riga scartata e correggere il file Excel di conseguenza prima di ricaricarlo.

### Come funziona il workflow di un'elaborazione di acquisizione massiva e quali operazioni sono consentite in ogni stato?

Il workflow di un'elaborazione di acquisizione massiva partite in Net@SIU segue una macchina a stati con tre stati principali che regolano le operazioni consentite:

**Stato Generato (G)** - stato iniziale in cui l'elaborazione viene creata. Operazioni consentite: modificare descrizione e tipo elaborazione, caricare il file Excel tramite il bottone "carica file", visualizzare i dati preelaborati separati tra caricati con successo e scarti, applicare filtri di ricerca per fornitura/voce/importo/quantità, modificare i dati dell'elaborazione. Il caricamento del file popola la tabella di appoggio ed esegue tutti i controlli di validazione. La transizione allo stato successivo richiede che almeno alcuni record siano stati caricati con successo. Non è consentito salvare in definitivo le partite.

**Stato Elaborato in Prova (P)** - stato intermedio raggiunto dopo il caricamento e validazione del file. Operazioni consentite: visualizzare i dati caricati (sola lettura del file), lanciare il processo schedulato di passaggio in definitivo tramite il bottone "SALVA IN DEFINITIVO". L'operatore può eseguire il salvataggio in definitivo n volte per acquisire eventuali partite andate in errore in precedenti tentativi (il sistema previene duplicati tramite un campo che indica se il record è già stato salvato). Non è più possibile modificare i dati dell'elaborazione né caricare un nuovo file Excel. Il salvataggio trasferisce i dati dalla tabella di appoggio alle tabelle definitive delle partite. Se ci sono errori nel salvataggio, questi vengono registrati in un campo descrizione errore.

**Stato Elaborato in Effettivo (E)** - stato finale di chiusura del processo. Operazioni consentite: visualizzare i dati (sola lettura), per elaborazioni di tipo "Caricamento Interessi Legali e spese di recupero Crediti" viene abilitato il bottone "Assegna Emissione" per creare schedulatamente un'emissione di fatturazione e successivamente (solo se l'emissione è postfatturata) il bottone per l'estrazione del file Incassi Bancoposta. Non è consentito modificare alcun dato né riprocessare il caricamento.

Le transizioni sono unidirezionali (Generato ? Elaborato in Prova ? Elaborato in Effettivo) e ogni cambio stato abilita/disabilita specifici bottoni e campi della maschera per guidare l'operatore nel processo corretto.

### Come si configurano le partite con rateizzazione automatica nel file Excel?

Per configurare una partita con rateizzazione automatica, valorizzare i seguenti campi nel tracciato Excel dell'acquisizione massiva standard:

**NUMERO_RATE**: indicare il numero di rate in cui suddividere la partita (valore intero maggiore di zero). Ad esempio, 12 per rateizzare su 12 mesi. Questo campo è obbligatorio per attivare la rateizzazione.

**TIPO_INTERVALLO**: specificare l'unità temporale di intervallo tra le rate utilizzando i codici: A=Annuale per rate annuali, M=Mensile per rate mensili (il più comune), G=Giornaliero per rate giornaliere, D=A Decade per rate ogni 10 giorni, E=Settimanale per rate settimanali. Ad esempio, con NUMERO_RATE=12 e TIPO_INTERVALLO=M si creano 12 rate mensili.

**IMPORTO_COSTANTE**: inserire l'importo fisso di ogni singola rata. Questo valore deve avere lo stesso segno algebrico dell'importo totale della partita (calcolato come QUANTITA * PREZZO). Se l'importo costante moltiplicato per il numero rate non corrisponde esattamente all'importo totale, gestire la differenza con il campo successivo. Se lasciato vuoto, il sistema divide l'importo totale equamente tra le rate.

**DIFFERENZA**: indicare dove collocare l'eventuale differenza di arrotondamento: P=Prima rata (la differenza viene aggiunta alla prima rata), U=Ultima rata (la differenza viene aggiunta all'ultima rata). Questo campo è utile quando l'importo totale non è perfettamente divisibile per il numero di rate.

**Logica di funzionamento**: il sistema genera automaticamente tante partite quante indicate in NUMERO_RATE, ciascuna con competenza incrementata secondo TIPO_INTERVALLO a partire da COMPETENZA_DAL. Ad esempio, con COMPETENZA_DAL=01/01/2024, COMPETENZA_AL=31/12/2024, NUMERO_RATE=4, TIPO_INTERVALLO=M, IMPORTO_COSTANTE=100,00 vengono create 4 partite da 100€ con competenze rispettivamente gen-mar, apr-giu, lug-set, ott-dic 2024.

**Campi compatibili**: è possibile combinare la rateizzazione con tutti gli altri campi del tracciato come VOCE, COMPONENTE, LIMITAZIONI, ADESAURIMENTO, CORRELAZIONE. La rateizzazione viene applicata dopo i controlli di validazione, quindi ogni rata generata eredita tutte le caratteristiche della partita originale.

**Validazioni**: il sistema verifica che NUMERO_RATE sia >0, che TIPO_INTERVALLO sia valorizzato se NUMERO_RATE è presente, che IMPORTO_COSTANTE abbia segno coerente con l'importo totale, che DIFFERENZA sia P o U se valorizzato. Se i campi non rispettano i vincoli, il record viene scartato in preelaborazione.

### Cosa significa il codice limitazione e quale valore devo usare per la mia partita?

Il codice limitazione è un vincolo che determina in quali tipologie di fatturazione la partita può essere inclusa. La scelta dipende dal caso d'uso:

**N - Nessuna limitazione**: la partita può essere fatturata in qualsiasi tipo di documento (acconto, conguaglio, fatture generiche, preventivi, ultima bolletta, fatture a sole partite). Usare questo valore per partite standard senza vincoli particolari come contributi generici, penali, indennizzi che devono essere inclusi in tutte le emissioni.

**A - No Acconto**: la partita viene esclusa dalle fatture di acconto, sarà fatturata solo nei conguagli. Usare per partite che per natura contrattuale o normativa non possono essere anticipate, ad esempio contributi da calcolare solo a consuntivo o importi il cui ammontare definitivo è determinabile solo alla chiusura del periodo di fatturazione.

**G - Fatture Generiche**: la partita viene inclusa solo in fatture generiche, cioè documenti non associati a uno specifico periodo di competenza consumi. Usare per addebiti una tantum slegati dalla fatturazione periodica come spese amministrative straordinarie o oneri accessori occasionali.

**P - Preventivo**: la partita viene inclusa solo in fatture preventive (pro-forma non fiscali). Usare per simulazioni o preventivazioni richieste dal cliente prima dell'emissione effettiva del documento fiscale.

**U - Ultima Bolletta**: la partita viene fatturata esclusivamente nell'ultima bolletta della fornitura, tipicamente in caso di chiusura contratto. Usare per importi che devono essere addebitati solo alla cessazione del rapporto come penali di recesso o spese di chiusura pratica.

**K - Nessuna tranne data disdetta minore data inizio competenza partita**: la partita non ha limitazioni generali ma viene esclusa solo se la data disdetta della fornitura è anteriore alla data inizio competenza della partita. Usare per partite che non devono essere addebitate se la fornitura risulta disdetta prima del periodo di competenza.

**T - No acconto tranne data disdetta minore data inizio competenza partita**: combina le limitazioni A e K, quindi esclusa da acconti e anche da altre fatture se la fornitura è stata disdetta prima della competenza. Usare per partite a consuntivo che perdono validità in caso di disdetta anticipata.

**D - Solo in fatturazione a sole partite con voce indicata**: la partita viene inclusa esclusivamente in fatture composte solo da partite varie (senza consumi) e solo se la voce fatturabile è esplicitamente indicata nei criteri di selezione dell'emissione. Usare per partite che devono essere fatturate separatamente dai consumi in documenti dedicati, ad esempio nei processi di recupero crediti o emissioni straordinarie.

Il valore di default è N. Per acquisizioni Del. 88/09 che utilizzano la tabella di transcodifica DOCB_DECOD_ACQU_PARTITE, il codice limitazione viene ricavato automaticamente dalla configurazione se presente, altrimenti assume default N.

### Come si configura correttamente la tabella di transcodifica DOCB_DECOD_ACQU_PARTITE per acquisizioni Del. 88/09?

La tabella di transcodifica DOCB_DECOD_ACQU_PARTITE è fondamentale per le acquisizioni Del. 88/09 e Del. 88/09 SIU32 perché mappa i codici esterni (provenienti da sistemi di distribuzione terzi come ACEA, ENI) ai codici interni di Net@SIU. La configurazione si effettua tramite le maschere di Gestione e Ricerca Decodifica accessibili dal menu Billing.

**Chiave di accesso (terna identificativa)**: ogni record della tabella è identificato dalla combinazione di TIPOLOGIA (valore alfanumerico libero dal file Excel), TIPO IMPORTO (valore alfanumerico libero dal file Excel, per Del. 88/09 SIU32 deve essere uguale a TIPOLOGIA), PLAYER (player di distribuzione associato al PDR della fornitura). Questa terna deve essere univoca: se la select sulla tabella restituisce più record, l'acquisizione va in scarto.

**Campi obbligatori da configurare**: Codice (univoco), Descrizione, Descrizione Breve, Tipologia, Tipo Importo, Player. Questi campi identificano la decodifica e formano la chiave di ricerca.

**Campi opzionali ricavati**: Opzione Tariffaria (se non configurata, viene ricavata dalla funzionalità tramite parametro TAR_COD_OPZTAR), Voce Fatturabile (se non configurata, viene ricavata dall'opzione tariffaria e deve essere collegata al tipo servizio del PDR), Correlazione (se non configurata, viene presa la prima dalla TAR_VOCE_REL_CORRELAZIONI), Funzionalità (se non configurata, assume "ACQUISIZ_MASSIVA" come default).

**Flag di comportamento con valori di default**: Altre Voci (S/N, default N), Ad Esaurimento (N/S/E/ST/ET, default N per partita normale), Ad Esaurimento Chiusure (N/CC/CA/AC/AA/TC/TA, default N niente chiusure), Anche se Zero (S/N, default N), Applica Aliquota (S/N, default S), Limitazioni (N/A/G/P/U, default N nessuna), Tipo Decorrenza (D/F/I/M/N, default D per data decorrenza).

**Logica di ricavo automatico campi non configurati**: durante l'acquisizione, se la terna TIPOLOGIA/TIPOIMPORTO/PLAYER non restituisce valori configurati per alcuni campi, il sistema applica la seguente cascata: Componente tariffaria, versione e data iniziale vengono ricavati dalla voce (errore se una voce ha più componenti associate); Regola fatturazione dalla TAR_VOCI_REL_REGOLE; Quota parte storica, tipo prezzo e prezziario dalla TAR_VOCE_REL_COMPON (errore se più quote parte); Struttura soglie dalla voce tramite TAR_REGOLE_FATTURAZIONE salvando quella valida alla data competenza; Prima soglia collegata alla struttura soglie; Unità di misura dalla BAT_STRUTTURE_SOGLIE; Aliquota IVA dal codice IVA tramite BASE_CONF_COD_IVA (il codice IVA viene ricavato dalla regola di fatturazione).

**Best practice di configurazione**: configurare esplicitamente almeno opzione tariffaria e voce fatturabile per garantire il controllo completo del comportamento; verificare che la voce sia collegata al tipo servizio corretto; per Del. 88/09 SIU32 creare record con TIPOIMPORTO=TIPOLOGIA; testare la decodifica caricando un file di test prima della produzione; mantenere allineata la tabella quando cambiano i codici esterni dei distributori.

**Verifica parametro BIL_ABILITA_88**: se impostato su S, il sistema verifica che la fornitura associata al PDR abbia un'agevolazione configurata. Coordinare la configurazione della tabella con questo parametro per evitare scarti.

### Come funziona il processo di acquisizione e fatturazione per interessi legali e recupero crediti?

Il processo di acquisizione e fatturazione per interessi legali e recupero crediti è una specializzazione dell'acquisizione massiva che integra caricamento partite, fatturazione automatica ed estrazione file incassi in un workflow unificato:

**Fase 1 - Creazione elaborazione e caricamento file (stato Generato)**: creare una nuova elaborazione selezionando il tipo "Caricamento Interessi Legali e spese di recupero Crediti" dal menu Billing Emissione > Elaborazioni Massive. Utilizzare il bottone "carica file" per acquisire il file Excel con tracciato identico all'acquisizione massiva standard. Tutte le partite caricate riceveranno automaticamente la provenienza ACQ_INT_REC_CRD che le identifica come provenienti da questo processo. Verificare nella griglia i dati caricati e gli eventuali scarti.

**Fase 2 - Salvataggio in definitivo (stato Elaborato in Prova)**: passare l'elaborazione in stato Elaborato in Prova e utilizzare il bottone "salva in definitivo" per aprire lo schedulatore. Il processo schedulato inserisce le partite nelle tabelle definitive. È possibile eseguire il salvataggio n volte per acquisire partite andate in errore nei tentativi precedenti (il sistema previene duplicati). Se il salvataggio termina correttamente, passare l'elaborazione in stato Effettivo.

**Fase 3 - Creazione emissione (stato Elaborato in Effettivo)**: viene abilitato il bottone "Assegna Emissione" che apre una popup per configurare i parametri di fatturazione. La popup viene precompilata con: modalità di selezione dedicata per recupero crediti, flag "Fattura solo a Partite" attivo (le fatture conterranno solo partite senza consumi), provenienza partite valorizzata con ACQ_INT_REC_CRD, workflow emissione in stato "Parametri Fatturazione Validati". Il calcolo dell'emissione si comporta come l'emissione bollette a sportello selezionando automaticamente solo le forniture su cui sono state generate le partite del processo. Le forniture vengono spostate su un gruppo di fatturazione dedicato creato appositamente. L'emissione non genera azzeramenti per evitare la creazione di riscontri automatici. Vengono fatturate esclusivamente le partite con provenienza ACQ_INT_REC_CRD, tutte le altre partite attive vengono escluse dal calcolo.

**Fase 4 - Gestione RID**: in fase di calcolo non vengono gestiti i RID sulle forniture associate a questa modalità di selezione, evitando addebiti automatici inappropriati per importi di recupero crediti.

**Fase 5 - Estrazione file Incassi Bancoposta (opzionale)**: solo se l'emissione risulta postfatturata, si abilita un ulteriore bottone per schedulare l'estrazione del file Incassi Bancoposta. Il file prodotto viene visualizzato in una nuova tab della form con possibilità di salvarlo localmente.

**Parametrizzazione necessaria**: prima di utilizzare questo processo occorre creare tramite i menu dedicati un nuovo gruppo di fatturazione (Billing Emissione/Gruppi), una nuova modalità di selezione (Billing Emissione/Anagrafiche/Modalità Selezione Fatture), e preferibilmente una nuova provenienza se ACQ_INT_REC_CRD non è già configurata (Billing Emissione/Anagrafiche/Provenienze).

**Vantaggio del processo integrato**: eliminare la necessità di coordinare manualmente i passaggi tra acquisizione, selezione forniture, emissione ed estrazione file, riducendo errori operativi e tempi di processo per le attività di recupero crediti.

### Che impatto ha il parametro BIL_ABILITA_88 e quando devo impostarlo su S?

Il parametro BIL_ABILITA_88 controlla l'attivazione dei controlli di ammissibilità sulle forniture durante le acquisizioni Del. 88/09 e Del. 88/09 SIU32 relative ai bonus sociali energia/gas previsti dalla Delibera AEEG 88/09:

**Gerarchia e dominio**: il parametro appartiene alla gerarchia ARC (Archivio documenti) e ha dominio GEN_SN con valori S (Sì) o N (No). È accessibile e modificabile tramite la configurazione parametri del modulo Billing.

**Comportamento con valore N (default)**: i controlli di ammissibilità non sono abilitati. Il sistema accetta di creare partite bonus su qualsiasi PDR/fornitura presente nel file Excel, anche se la fornitura non ha un'agevolazione associata. Questa impostazione è utile in fase di test, per sistemi che gestiscono le agevolazioni esternamente, o quando si desidera maggiore flessibilità nell'acquisizione posticipando i controlli a fasi successive del processo.

**Comportamento con valore S**: i controlli di ammissibilità sono abilitati. Durante la preelaborazione del file Excel, per ogni riga il sistema verifica che la fornitura associata al PDR abbia una agevolazione configurata e valida. Se la fornitura non ha agevolazione, il record viene scartato e compare nel tab Scarti con apposito messaggio di errore. Questa impostazione garantisce che vengano caricate partite bonus solo su forniture effettivamente beneficiarie secondo le regole del bonus sociale.

**Quando impostare su S**: attivare il parametro in ambiente di produzione quando si vuole garantire la conformità normativa dei bonus sociali, assicurando che le partite Del. 88/09 siano associate solo a forniture con diritto alle agevolazioni. L'attivazione è raccomandata per aziende utilities che erogano il bonus sociale e devono rispettare i vincoli ARERA, per prevenire errori di attribuzione del bonus a clienti non aventi diritto, e quando le anagrafiche agevolazioni in Net@SIU sono complete e aggiornate.

**Quando mantenere su N**: mantenere il parametro disabilitato durante la fase iniziale di implementazione per verificare il corretto caricamento dei dati senza blocchi dovuti a anagrafiche incomplete, in ambienti di test dove si utilizzano dati di esempio senza agevolazioni complete, quando le verifiche di ammissibilità sono gestite da sistemi esterni prima della generazione del file Excel, o per acquisizioni straordinarie massive dove la validazione sarà effettuata manualmente a posteriori.

**Gestione combinata con tabella transcodifica**: il parametro opera indipendentemente dalla configurazione della tabella DOCB_DECOD_ACQU_PARTITE. Anche se la transcodifica è corretta, con BIL_ABILITA_88=S le forniture senza agevolazione vengono scartate. Coordinare l'attivazione del parametro con la completezza delle anagrafiche agevolazioni per evitare scarti inattesi.

**Impatto operativo**: l'attivazione del parametro può aumentare significativamente il numero di scarti in preelaborazione se le anagrafiche agevolazioni non sono allineate ai PDR del file. Verificare sempre la copertura delle agevolazioni prima di attivare il controllo in produzione.

### Cosa succede se carico più volte lo stesso file Excel o se clicco più volte il bottone "SALVA IN DEFINITIVO"?

Il sistema di acquisizione massiva partite implementa meccanismi di protezione contro duplicati e caricamenti multipli:

**Caricamento multiplo file Excel in stato Generato**: se si carica più volte un file Excel mentre l'elaborazione è ancora in stato Generato, ogni caricamento sovrascrive i dati precedenti nella tabella di appoggio. Il sistema non accumula i record di caricamenti successivi ma sostituisce completamente il contenuto. Questo comportamento permette di correggere errori nel file e ricaricarlo senza dover cancellare l'elaborazione. I record della preelaborazione precedente vengono eliminati e sostituiti con quelli del nuovo file. Per caricare più file distinti, creare elaborazioni separate.

**Blocco caricamento in stato Elaborato in Prova**: una volta che l'elaborazione passa in stato Elaborato in Prova, il bottone "carica file" viene disabilitato e non è più possibile caricare un nuovo file Excel né modificare i dati dell'elaborazione. Questo previene modifiche accidentali dopo che il file è stato validato e approvato per il passaggio in definitivo. Se occorre caricare dati aggiuntivi o correzioni, creare una nuova elaborazione separata.

**Protezione duplicati con click multipli "SALVA IN DEFINITIVO"**: il sistema previene la creazione di partite duplicate anche se l'operatore clicca più volte il bottone "salva in definitivo" nello stato Elaborato in Prova. Questo è gestito tramite un campo flag nella tabella dei dati di elaborazione che indica se il record è già stato salvato sulle tabelle definitive. Durante l'esecuzione del processo schedulato, il sistema processa solo i record con flag=non salvato, marca tutti i record salvati con successo, salta i record già salvati nei lanci precedenti.

**Gestione retry per errori parziali**: l'architettura supporta il salvataggio in definitivo n volte per gestire errori parziali. Se alcuni record vanno in errore durante il salvataggio (ad esempio per vincoli di integrità o lock su tabelle), questi rimangono con flag=non salvato e un campo descrizione errore valorizzato. L'operatore può correggere le cause degli errori (es. sbloccare forniture, sistemare anagrafiche) e rilanciare "salva in definitivo": il sistema riprocessa solo i record non ancora salvati, i record già salvati con successo vengono ignorati garantendo l'idempotenza dell'operazione.

**Tracking errori**: per ogni record, se il salvataggio in definitivo fallisce, il sistema memorizza la descrizione dettagliata dell'errore in un campo dedicato visibile nella griglia. Questo permette all'operatore di analizzare i problemi e intervenire in modo mirato prima di rilanciare il processo.

**Best practice operative**: dopo aver caricato il file in stato Generato, verificare attentamente i dati nel tab Dati e gli scarti prima di passare in stato Elaborato in Prova; lanciare "salva in definitivo" una volta e attendere il completamento dello schedulatore prima di rilanciare; se ci sono errori di salvataggio, analizzare le descrizioni errore, risolvere le cause, e rilanciare il processo; non tentare di aggirare la protezione duplicati creando nuove elaborazioni con lo stesso file già processato, i vincoli di unicità a livello database prevengono comunque duplicati.

### Come gestisco le partite con erosione (ad esaurimento) e quali sono le differenze tra i vari codici?

Le partite ad esaurimento sono partite varie che vengono progressivamente ridotte (erose) ogni volta che vengono fatturate, fino al loro completo esaurimento. Il campo ADESAURIMENTO nel tracciato Excel controlla questa modalità:

**N - Partita normale (default)**: la partita viene fatturata per l'importo completo ogni volta che ricade nei criteri dell'emissione. Non c'è erosione: l'importo rimane costante tra una fatturazione e l'altra. Usare per partite ricorrenti che devono essere addebitate per intero in ogni bolletta, come canoni fissi mensili, contributi periodici fissi o quote associative.

**S - Erosione imponibile**: ogni fatturazione erode progressivamente la base imponibile della partita. Se la partita ha imponibile 100€ e viene fatturata per 30€, la fatturazione successiva avrà imponibile residuo di 70€. L'IVA viene ricalcolata sulla base imponibile residua. Usare per partite che rappresentano imponibili da spalmare nel tempo come contributi di allacciamento pagabili in più rate o depositi cauzionali da restituire progressivamente.

**E - Erosione importi**: ogni fatturazione erode l'importo totale (imponibile + IVA) della partita. Se la partita ha importo totale 122€ (100€ + 22€ IVA) e viene fatturata per 61€, la fatturazione successiva avrà residuo di 61€. La distinzione tra imponibile e IVA viene mantenuta proporzionalmente. Usare per partite il cui importo totale è predeterminato e deve essere eroso globalmente come penali o indennizzi rateizzati.

**ST - Erosione imponibile completa**: come erosione imponibile (S) ma quando l'imponibile residuo raggiunge zero, la partita viene automaticamente chiusa e non comparirà più nelle fatturazioni successive anche se la data competenza è ancora valida. Usare per partite che devono cessare completamente una volta esaurito l'imponibile, ad esempio crediti da utilizzare entro una certa competenza ma che una volta esauriti non generano ulteriori addebiti.

**ET - Erosione importi completa**: come erosione importi (E) ma quando l'importo totale residuo raggiunge zero, la partita viene automaticamente chiusa e non comparirà più nelle fatturazioni successive. Usare per partite con importo totale prefissato che devono cessare automaticamente all'esaurimento come voucher o bonus da consumare entro una finestra temporale.

**Interazione con competenze**: l'erosione opera indipendentemente dalle date competenza. Una partita ad esaurimento con COMPETENZA_DAL=01/01/2024 e COMPETENZA_AL=31/12/2024 continua a erodersi nelle fatturazioni del 2024 fino ad esaurimento o fine competenza, a seconda che si usi modalità normale o completa.

**Combinazione con rateizzazione**: è possibile combinare ADESAURIMENTO con NUMERO_RATE. In questo caso il sistema crea n partite ad esaurimento, ciascuna con importo iniziale dato dalla ripartizione. Ogni partita si eroderà indipendentemente nelle sue fatturazioni. Usare con cautela per evitare complessità eccessive nella gestione.

**Monitoraggio erosione**: il sistema mantiene traccia dell'importo/imponibile residuo per ogni partita ad esaurimento. Consultare le anagrafiche partite per verificare lo stato di erosione e il residuo da fatturare. Per partite con erosione completa (ST/ET), verificare lo stato chiuso/aperto per sapere se sono ancora attive.

**Best practice**: preferire erosione imponibile (S/ST) quando la normativa fiscale richiede tracciabilità della base imponibile separata dall'IVA; usare erosione importi (E/ET) per semplificare la gestione quando è rilevante solo l'importo globale; documentare chiaramente nei sistemi di billing la modalità di erosione scelta per facilitare supporto e audit.

### Come interpreto e risolvo gli errori legati alla coppia Piano Orario / Fascia Oraria?

La gestione di Piano Orario e Fascia Oraria è una funzionalità opzionale avanzata per partite con tariffazione differenziata nel tempo. Gli errori si verificano quando la coppia non è valorizzata correttamente:

**Funzionamento coppia Piano/Fascia**: il piano orario definisce uno schema temporale (ad esempio F1/F2/F3 per fasce di punta/intermedia/fuori punta), la fascia oraria identifica uno specifico intervallo all'interno del piano (ad esempio F1=8-19 giorni lavorativi). In Net@SIU esiste una tabella di associazione che collega piani e fasce compatibili. Il sistema richiede l'ID di questa associazione per salvare correttamente i dati.

**Campo opzionale**: sia PIANO_ORARIO che FASCIA_ORARIA sono opzionali nel tracciato Excel. Se entrambi sono vuoti, l'acquisizione funziona normalmente ricavando piano e fascia dall'opzione tariffaria associata alla voce fatturabile. Questa è la modalità più comune: lasciare i campi vuoti per usare la configurazione standard della voce.

**Errore "coppia piano orario/fascia oraria non è correttamente valorizzata i campi devono essere entrambi valorizzati o entrambi vuoti"**: si verifica quando nel file Excel è compilato solo uno dei due campi. Ad esempio PIANO_ORARIO valorizzato ma FASCIA_ORARIA vuota, o viceversa. Risoluzione: compilare anche il campo mancante con un valore valido, oppure lasciare entrambi i campi vuoti per usare i valori di default dalla voce.

**Errore "Non è stato possibile ricavare l'associazione fra il piano e la fascia presenti nel tracciato"**: si verifica quando entrambi i campi sono valorizzati ma: il codice piano orario non esiste nelle anagrafiche Net@SIU, il codice fascia oraria non esiste nelle anagrafiche, piano e fascia esistono singolarmente ma non sono associati tra loro nella tabella di configurazione. Risoluzione: verificare che i codici inseriti esistano esattamente come configurati (attenzione a maiuscole/minuscole e spazi), consultare le anagrafiche Piano Orario e Fascia Oraria per verificare i codici corretti, verificare nella tabella di associazione piano/fascia che la coppia sia configurata, se la coppia non esiste, crearla tramite le apposite funzionalità di configurazione tariffe, oppure lasciare entrambi i campi vuoti per usare l'associazione default.

**Caso d'uso valorizzazione esplicita**: valorizzare esplicitamente PIANO_ORARIO e FASCIA_ORARIA solo quando si vuole forzare un'associazione diversa da quella configurata sulla voce. Questo è utile per: conguagli tariffari con fasce orarie diverse da quelle standard, partite di test con combinazioni specifiche, partite relative a periodi in cui erano vigenti piani orari diversi da quello attuale.

**Tabella di appoggio e tripletta storica**: se la coppia piano/fascia è validata con successo, il sistema salva nella tabella di appoggio sia i codici che la "tripletta storica" dell'associazione (ID, DATA_INIZIO, VERSIONE). Questo garantisce che anche se la configurazione cambia in futuro, la partita mantiene il riferimento corretto alla configurazione valida al momento dell'acquisizione.

**Errore "Non è stato possibile ricavare la classe di fornitura"**: simile agli errori piano/fascia, riguarda il campo CLASSE. Se valorizzato, il codice deve esistere sulla tabella PRE_CLASSI_FORNITURA. Risoluzione: verificare il codice classe, oppure lasciare il campo vuoto (rimarrà NULL).

**Best practice**: lasciare piano orario, fascia oraria e classe vuoti nel 90% dei casi per semplicità gestionale; valorizzarli esplicitamente solo quando strettamente necessario e dopo aver verificato la corretta configurazione delle anagrafiche; documentare nel file Excel o in commenti esterni quando e perché si forza una specifica coppia piano/fascia.

### Qual è la differenza tra acquisizione massiva standard e acquisizione tramite sportello/interfaccia utente?

L'acquisizione massiva standard e l'inserimento puntuale da interfaccia utente (sportello) sono due modalità complementari con caratteristiche distinte:

**Acquisizione Massiva Standard**: è un processo batch orientato al volume. Consente di caricare centinaia o migliaia di partite simultaneamente da un file Excel. È ideale per operazioni ricorrenti come caricamenti mensili di contributi standardizzati, conguagli tariffari massivi su molte forniture, recupero crediti con partite generate da sistemi esterni, migrazioni da altri sistemi gestionali, carichi iniziali in fase di implementazione. Vantaggi: elevata efficienza per volumi grandi, automazione riducendo errori di digitazione manuale, tracciabilità completa del file sorgente, preelaborazione con separazione dati validi/scarti prima del caricamento definitivo, possibilità di correggere il file e ricaricarlo prima del commit definitivo. Limiti: richiede preparazione del file Excel con tracciato preciso, errori di formato causano scarti che richiedono correzione file e ricaricamento, meno flessibile per casi particolari non previsti nei campi standard, richiede conoscenza tecnica della struttura dati Net@SIU.

**Inserimento Puntuale da Interfaccia Utente (Sportello)**: è una modalità interattiva orientata al singolo caso. L'operatore crea manualmente ogni partita compilando una maschera guidata con LOV (List Of Values) e controlli real-time. È ideale per gestione casi singoli non ricorrenti come partite urgenti su richiesta cliente, situazioni particolari con configurazioni complesse, correzioni puntuali di dati errati, partite con caratteristiche non standardizzabili. Vantaggi: interfaccia user-friendly con assistenza guidata, validazione immediata campo per campo con messaggi d'errore contestuali, flessibilità massima per casi edge, non richiede conoscenza tracciati né preparazione file, possibilità di consultare anagrafiche correlate durante l'inserimento. Limiti: lento e inefficiente per grandi volumi, soggetto a errori di digitazione manuale, difficile garantire uniformità tra operatori diversi, nessuna tracciabilità file sorgente.

**Provenienza e tracciabilità**: le partite create con acquisizione massiva ricevono provenienza ACQUISIZ_MASSIVA (o ACQ_INT_REC_CRD per recupero crediti), mentre quelle create da sportello ricevono provenienza MANUALE o SPORTELLO. Questo permette di identificare l'origine delle partite nei report e nelle estrazioni.

**Workflow diverso**: l'acquisizione massiva segue il workflow Generato?Elaborato in Prova?Elaborato in Effettivo con passaggi espliciti e possibilità di rollback, mentre l'inserimento a sportello è immediatamente definitivo senza stati intermedi.

**Validazioni**: entrambe le modalità applicano gli stessi controlli di business (esistenza fornitura, validità voce, coerenza date competenza, vincoli sui campi codificati) ma l'acquisizione massiva effettua tutte le validazioni in fase di preelaborazione mostrando tutti gli scarti insieme, mentre lo sportello valida campo per campo in tempo reale bloccando il salvataggio se ci sono errori.

**Rateizzazione e funzionalità avanzate**: l'acquisizione massiva supporta rateizzazione automatica tramite campi NUMERO_RATE/TIPO_INTERVALLO che generano automaticamente n partite, mentre a sportello occorre creare manualmente ogni rata. Analogamente per piano orario/fascia oraria e classe fornitura: nell'acquisizione massiva si valorizzano colonne apposite, a sportello si selezionano dai menù a tendina.

**Quando usare quale modalità**: usare acquisizione massiva per operazioni pianificate con volumi >10 partite, dati provenienti da file esterni o altri sistemi, necessità di preview/validazione prima del commit definitivo, situazioni dove la tracciabilità del file sorgente è importante per audit. Usare sportello per urgenze con 1-5 partite, casi particolari che richiedono valutazione manuale, correzioni puntuali dove preparare un file Excel sarebbe sproporzionato, formazione e apprendimento della struttura dati Net@SIU.

---

*Documento RAG-ready completo - Stage Final*
*FAQ generate per retrieval ottimizzato*
*Versione generata: 2026-02-17*
*Sistema: Net@SIU - Modulo Billing*
