# UC02 – Diagnosi Energetica di Quartiere e Privacy (N >= 5)

## Metadati

| Campo | Valore |
| :--- | :--- |
| **Identificativo** | `UC_OUT_4` |
| **Nome del caso d'uso** | Diagnosi Energetica di Quartiere e Privacy (`N >= 5`) |
| **Versione** | 1.00.000 |
| **Autore** | Marco Calogero |
| **Data** | 12/11/2026 |
| **User Priority** | Alta |
| **Frequenza stimata** | 3/settimana |
| **Extension Point** | NA |
| **Generalization Of** | NA |

## Descrizione

Lo UC descrive la funzionalità che permette all'Amministratore di effettuare la diagnosi energetica dei carichi orari del quartiere, previa verifica automatica della soglia minima di privacy (`N >= 5` profili residenti attivi), configurare le soglie critiche per individuare colli di bottiglia sulla rete e pubblicare un avviso informativo nella bacheca dei Residenti.

## Attori

- **Attore principale:** Admin — L'Admin è interessato a diagnosticare anomalie e picchi nei consumi di quartiere nel rispetto dell'anonimato dei singoli utenti, aggiornare i parametri di tolleranza della rete e avvisare la comunità delle criticità riscontrate.
- **Attori secondari:** NA

## Precondizioni (Entry Condition)

L'Admin possiede un account amministrativo sulla piattaforma ed ha effettuato l'accesso con le proprie credenziali.

## Postcondizioni (Exit Condition)

- **On Success:** Il sistema verifica il rispetto del vincolo di privacy (`N >= 5`), elabora e mostra la diagnosi energetica di quartiere in forma aggregata e anonima, salva l'eventuale nuova soglia critica e rende visibile l'annuncio informativo nella Bacheca Avvisi dei Residenti.
- **On Failure:** L'elaborazione della diagnosi viene bloccata per mancato raggiungimento della soglia minima di privacy (`N < 5`) oppure la soglia critica/avviso non vengono salvati per un errore di sistema, e l'Admin visualizza un messaggio esplicativo.

## Flusso di Eventi Principale / Main Scenario

1. **Admin:** Accede alla sezione "Stato Quartiere e Picchi Energetici" e richiede l'avvio della diagnosi energetica di quartiere.
2. **Sistema:** Verifica che il numero di residenti con dati di consumo caricati per il periodo selezionato rispetti la soglia minima di tutela della privacy (`N >= 5`), aggrega e anonimizza i profili energetici e mostra la dashboard di diagnosi con i grafici dei carichi orari e i picchi rilevati.
3. **Admin:** Esamina la diagnosi, individua un'anomalia nei consumi serali, clicca su "Configura Soglie Critiche", imposta il nuovo limite massimo di tolleranza oraria e clicca su "Aggiorna Soglia".
4. **Sistema:** Salva il nuovo parametro nel database, ricalcola istantaneamente la diagnosi della rete evidenziando in rosso i colli di bottiglia e mostra un messaggio di conferma dell'aggiornamento.
5. **Admin:** Si sposta nella sezione "Gestione Bacheca", compila il form con il titolo e il testo dell'annuncio informativo sulla criticità diagnosticata e clicca su "Pubblica Avviso".
6. **Sistema:** Verifica la validità dei campi, salva l'annuncio nel database, lo rende immediatamente visibile nella Bacheca Avvisi di tutti i Residenti registrati e mostra all'Admin un messaggio di avvenuta pubblicazione.

## Flussi di Eventi Alternativi

### I Scenario / Flusso di eventi Alternativo: Nessuna anomalia rilevata

- **3.1 Admin:** Consulta i grafici della diagnosi energetica, verifica che i consumi rientrano nei limiti di tolleranza e termina la consultazione senza modificare le soglie né pubblicare avvisi.

### II Scenario / Flusso di eventi Alternativo: Aggiornamento soglia senza pubblicazione avviso

- **5.1 Admin:** Dopo aver aggiornato la soglia critica e visualizzato il ricalcolo della diagnosi di rete, decide di non pubblicare immediatamente un avviso in bacheca e termina l'operazione.

## Flussi di Eventi di Errore / Eccezioni

### I Scenario / Flusso di eventi di ERRORE: Soglia minima di privacy non raggiunta (`N < 5`)

- **2.1 Sistema:** Rileva che il numero di residenti che hanno caricato i dati di consumo nel quartiere è inferiore alla soglia minima di anonimizzazione (`N < 5`).
- **2.2 Sistema:** Blocca la generazione dei grafici per prevenire la de-anonimizzazione dei singoli utenti e mostra all'Admin il messaggio d'avviso: "Dati insufficienti: sono necessari almeno 5 profili attivi (`N >= 5`) per elaborare la diagnosi energetica nel rispetto della privacy".

### II Scenario / Flusso di eventi di ERRORE: Valore della soglia critica non valido

- **4.1 Sistema:** Rileva che il valore inserito per la soglia critica non è in un formato numerico valido e avvisa l'Admin.
- **4.2 Sistema:** Mantiene la soglia precedente e richiede all'Admin di inserire un valore valido.

### III Scenario / Flusso di eventi di ERRORE: Campi obbligatori dell'avviso mancanti

- **6.1 Sistema:** Rileva che il campo titolo o il testo dell'annuncio sono stati lasciati vuoti e segnala all'Admin l'impossibilità di pubblicare l'avviso.
- **6.2 Sistema:** Mantiene i dati parziali inseriti nel form e consente all'Admin di completare i campi mancanti.

### IV Scenario / Flusso di eventi di ERRORE: Errore di connessione al database

- **2.1 / 4.1 / 6.1 Sistema:** Non riesce a recuperare i dati aggregati o a salvare la nuova soglia/avviso a causa di un errore del database, annulla l'operazione in corso e mostra un messaggio di errore all'Admin.

## Note / Special Requirements

- **Nota (Passo 2 – Privacy by Design e k-anonymity):** Per garantire la Privacy by Design (`RNF_LE_2`) e il principio di *k-anonymity*, l'aggregazione e la visualizzazione della diagnosi energetica di quartiere sono vincolate alla presenza dei dati di almeno 5 residenti distinti (`N >= 5`). Sotto tale soglia nessun dato viene esposto all'Admin.
- **Special Requirements:**
  - Il controllo della soglia `N >= 5` e il ricalcolo della dashboard devono avvenire entro 3-5 secondi (`RNF_PR_2`).
  - L'accesso alle funzioni di diagnosi di quartiere, configurazione soglie e gestione bacheca è rigorosamente limitato al ruolo Admin (`RNF_AF_3`).
