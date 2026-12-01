# UC04 – Gestione Iniziative Collettive e Adesione Comunitaria

## Metadati

| Campo | Valore |
| :--- | :--- |
| **Identificativo** | `UC_DEC_4` |
| **Nome del caso d'uso** | Gestione Iniziative Collettive e Adesione Comunitaria |
| **Versione** | 1.00.000 |
| **Autore** | Bernardino Celetta |
| **Data** | 12/11/2026 |
| **User Priority** | Alta |
| **Frequenza stimata** | 1-2/settimana |
| **Extension Point** | NA |
| **Generalization Of** | NA |

## Descrizione

Lo UC descrive il processo tramite il quale un Residente visualizza una proposta di iniziativa collettiva, ne valuta la spiegazione e i benefici, e decide se confermare la propria adesione oppure rifiutarla specificandone la motivazione.

## Attori

- **Attore principale:** Residente — Il Residente è interessato a partecipare alle dinamiche del quartiere per ottenere risparmi economici e contribuire alla sostenibilità comunitaria.
- **Attori secondari:** NA

## Precondizioni (Entry Condition)

Il Residente ha effettuato correttamente l'accesso alla piattaforma ed è presente almeno una proposta di iniziativa collettiva attiva per la sua comunità.

## Postcondizioni (Exit Condition)

- **On Success:** La scelta del Residente è stata registrata correttamente nel database e i contatori di partecipazione della comunità sono stati aggiornati.
- **On Failure:** La scelta del Residente non viene salvata nel sistema a causa di un errore, l'operazione viene annullata e viene mostrato un messaggio di avviso.

## Flusso di Eventi Principale / Main Scenario

1. **Residente:** Accede alla sezione "Proposte di Quartiere" e seleziona un'iniziativa collettiva attiva.
2. **Sistema:** Recupera i dati e mostra la pagina di dettaglio con la spiegazione dei benefici e i pulsanti di interazione, quali "Conferma Adesione" e "Rifiuta".
3. **Residente:** Valuta i dettagli della proposta e clicca sul pulsante "Conferma Adesione".
4. **Sistema:** Verifica lo stato dell'iniziativa, registra l'adesione associandola al profilo del Residente, aggiorna il tracciamento aggregato della comunità e mostra a schermo un chiaro messaggio visivo che conferma l'avvenuta adesione.

## Flussi di Eventi Alternativi

### I Scenario / Flusso di eventi Alternativo: Rifiuto con motivazione

- **3.1 Residente:** Al passo 3, decide di non partecipare e clicca sul pulsante "Rifiuta".
- **3.2 Sistema:** Mostra un modulo popup contenente un campo di testo obbligatorio per inserire la motivazione del rifiuto.
- **3.3 Residente:** Inserisce la motivazione e conferma l'invio.
- **3.4 Sistema:** Registra il rifiuto e la relativa motivazione nel database, mostrandogli un messaggio di avvenuta operazione.

### II Scenario / Flusso di eventi Alternativo: Abbandono della pagina

- **4.1 Residente:** Dopo aver letto la spiegazione della proposta, decide di non prendere una decisione immediata e chiude la pagina o torna alla dashboard.
- **4.2 Sistema:** Interrompe il flusso senza registrare alcuna preferenza per il Residente.

## Flussi di Eventi di Errore / Eccezioni

### III Scenario / Flusso di eventi di ERRORE: Errore di salvataggio preferenza

- **6.1 Sistema:** Non riesce a salvare l'adesione o il rifiuto nel database a causa di un errore di connessione interno, mostra un messaggio di errore invitando il Residente a riprovare più tardi e non aggiorna i contatori della comunità.

## Note / Special Requirements

- L'aggiornamento dei contatori comunitari deve garantire l'anonimato del Residente verso gli altri utenti (Privacy by Design - `RNF_LE_2`).
- Il sistema deve fornire un feedback esplicito (`RNF_US_3`) per far capire chiaramente all'utente se la sua adesione è andata a buon fine.
