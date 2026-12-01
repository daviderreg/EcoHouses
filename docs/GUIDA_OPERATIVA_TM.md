# Guida Operativa per i Team Members (TM) — C18 EcoHouses

Questa guida definisce passo per passo come lavora il team di sviluppo su **EcoHouses** utilizzando agenti AI in **modalità locale** (Claude Code, Gemini CLI, GitHub Copilot, Cursor o altri strumenti locali) in piena conformità con `AGENTS.md`, `ci.yml` e il Ruleset `protezione-main`.

---

## 1. Prerequisiti (Una tantum sul proprio PC)

1. **Accesso e licenze:**
   - Accetta l'invito come *Collaborator* sul repository GitHub `EcoHouses`.
   - Attiva il *GitHub Student Developer Pack* su `education.github.com` con la tua email `@studenti.unisa.it`.
2. **Strumenti da installare:**
   - **Git** (configura nome ed email con `git config --global user.name "Nome Cognome"` e `git config --global user.email "email@studenti.unisa.it"`).
   - **Python 3.12**, **Node.js 20** e **PostgreSQL 16** (locale o Docker).
   - **GitHub CLI (`gh`)** da `cli.github.com`, poi autenticati nel terminale con `gh auth login`.
3. **Clonazione e setup ambiente locale:**
   ```bash
   git clone https://github.com/daviderreg/EcoHouses.git
   cd EcoHouses
   ```
   - Backend: crea una virtual environment in `backend/`, copia `.env.example` in `.env` e installa le dipendenze con `pip install -e ".[dev]"`.
   - Frontend: entra in `frontend/` e lancia `npm install`.
4. **Allineamento dell'agente AI locale:**
   - **Claude Code** legge automaticamente `CLAUDE.md` -> `AGENTS.md`.
   - **Gemini CLI** legge automaticamente `GEMINI.md` -> `AGENTS.md`.
   - **GitHub Copilot** legge automaticamente `.github/copilot-instructions.md` -> `AGENTS.md`.
   - **Altri agenti (Cursor, Codex, chat browser):** includi nel primo messaggio `"Leggi AGENTS.md"`.

---

## 2. Ordine di Sviluppo: Modelli -> Layer Condivisi -> 5 Use Case in Parallelo

### Fase Preliminare 1 — Modelli Testuali in `docs/` (Tutti i TM)
Prima di scrivere codice applicativo, tutti i modelli di analisi, design e testing vengono caricati in formato testuale tramite Pull Request su `main` seguendo `docs/README_DOCS.md`:
- `docs/rad/uc/UC01..UC05.md` (casi d'uso con attori, precondizioni, flusso principale, eccezioni nominate e postcondizioni);
- `docs/modelli/` (`class.puml`, `seq_uc01_uc02.puml`, `seq_uc03_uc05.puml`, `activity_sistema_proposto.puml`, `statechart_iniziativa.puml`);
- `docs/sdd/` (`component.puml`, `deployment.puml`);
- `docs/test/cp_uc01.md` ... `cp_uc05.md` (tabelle Category Partition con test frame `TF01..TFNN`).

### Fase Preliminare 2 — Congelamento Layer Condivisi (Lead: Cecilia — TM1/TL)
L'architettura del backend segue dipendenze unidirezionali dal basso verso l'alto:
`models` -> `repositories` (Storage) -> `services` (Control) -> `routers` & `frontend` (View).

Prima di sviluppare gli Use Case in parallelo, **Cecilia (`@ceccis`)** apre una PR dedicata basata esattamente su `docs/modelli/class.puml` per congelare su `main`:
- tutte le entità SQLAlchemy in `backend/app/models/`;
- la prima migrazione iniziale unica in `backend/alembic/`;
- gli schemi base in `backend/app/schemas/` e i repository condivisi in `backend/app/repositories/`.

Tutti gli altri TM revisionano questa PR: appena entra su `main`, diventa il contratto stabile condiviso.

### Fase Operativa — Sviluppo Verticale Parallelo (Tutti i TM)
Dopo il merge dei layer condivisi, ciascun TM esegue `git checkout main && git pull origin main`, apre il proprio branch (`ucNN-nome-breve`) e lavora **solo** sul proprio verticale (`services/`, `routers/`, `frontend/` e `tests/`).

**Regola sui file condivisi durante lo sviluppo:** se scopri che manca un campo nel DB o un metodo in `repositories/`, **non** modificare `models/` o `repositories/` dentro la PR del tuo UC. Segnalalo a Cecilia (`@ceccis`), che aprirà una micro-PR dedicata aggiornando anche `docs/modelli/class.puml`. Dopo il merge su `main`, aggiorna il tuo branch con:
```bash
git fetch origin
git merge origin/main
```

---

## 3. Ciclo Operativo per Ogni Task (I 4 Prompt Standard)

Ogni task parte sempre da una **GitHub Issue** aperta con il modulo obbligatorio **Task per agente (Use Case / WP)** (compilando *Caso d'uso/WP*, *Specifica*, *Ambito* e *Test frame*). Prima di iniziare:
1. Sposta la card del WP su **Notion** in **In Progress** e incolla il link alla GitHub Issue.
2. Aggiorna il branch locale: `git checkout main && git pull origin main`.

*(Nota per chi usa agenti senza terminale: se il tuo strumento non può lanciare comandi `gh`, esegui tu i comandi dal terminale oppure copia-incolla il testo direttamente su GitHub).*

### Passo 1 — Verifica Modelli e Piano (Sessione 1, sola lettura)
Sostituisci `<N>` con il numero della GitHub Issue.

```text
Leggi AGENTS.md e l'issue #<N> usando `gh issue view <N>`.
Leggi ESCLUSIVAMENTE i file elencati nella sezione "Specifica" dell'issue.
1. Controlla se esistono incoerenze tra caso d'uso, sequence diagram, class diagram e test frame. Se trovi contrasti o ambiguità, fermati e segnalali senza inventare regole.
2. Altrimenti proponi un piano dettagliato: elenco dei file da creare o modificare (solo dentro l'Ambito), classi/metodi/endpoint e test frame da coprire.
NON modificare alcun file del repository.
Pubblica il piano come commento sull'issue con `gh issue comment <N>` e aggiungi la label `fase:piano`.
```

**Gate Umano 1:** leggi il piano pubblicato sull'issue. Procedi al Passo 2 **solo** se rispetta l'ambito e usa i nomi esatti di `docs/modelli/class.puml`.

### Passo 2 — Implementazione sul Branch (dopo approvazione del piano)
Sostituisci `<N>` e `<ucNN-nome>`. Mantieni ogni PR piccola e revisionabile (**target 200–400 righe**).

```text
Il piano sull'issue #<N> è approvato. Aggiungi la label `fase:implementazione` all'issue con `gh issue edit <N> --add-label "fase:implementazione"`.
Crea il branch `<ucNN-nome>` a partire da `main` e implementa esattamente il piano approvato rispettando tutte le regole di AGENTS.md.
Vincoli obbligatori:
- Tocca solo i file dell'ambito approvato.
- Usa messaggi di commit nel formato "UC0N: descrizione sintetica".
- Non aggiungere dipendenze in pyproject.toml o package.json senza fermarti a chiedere ai PM.
- Non modificare né saltare test esistenti.
Al termine esegui i controlli locali previsti da AGENTS.md:
- Backend: `cd backend && ruff check .` e `pytest --cov=app --cov-report=term-missing`
- Frontend: `cd frontend && npx tsc --noEmit && npm run lint && npx vitest run && npm run build`
Se lo stesso errore fallisce per 3 tentativi consecutivi, fermati e spiegami il blocco.
Quando tutto è verde, fai commit, push sul branch e apri una Pull Request in bozza (`gh pr create --draft`) usando .github/pull_request_template.md e includendo `Closes #<N>`.
```

### Passo 3 — Test Indipendenti dai Test Frame (NUOVA sessione pulita obbligatoria)
**Chiudi la sessione/chat precedente e aprine una vuota**, così l'agente tester non vede il codice appena implementato.

```text
Agisci seguendo rigorosamente `.github/agents/tester.md` e `AGENTS.md`.
Siamo sul branch `<ucNN-nome>` collegato alla PR dell'issue #<N> (leggila con `gh issue view <N>`).
Aggiungi la label `fase:test` alla PR con `gh pr edit --add-label "fase:test"`.
Leggi solo il caso d'uso, i test frame in `docs/test/cp_ucNN.md` e le firme di metodi/endpoint/schemi Pydantic. NON leggere il corpo implementato dei metodi applicativi.
Scrivi un test per ogni test frame (`test_tf01_...` / `tf01_...`) ricavando l'esito atteso esclusivamente dal caso d'uso, poi esegui `pytest` e/o `vitest`.
Fai commit e push dei soli file di test.
Se un test fallisce, NON modificare il codice applicativo e NON modificare il test: elenca i frame falliti in un commento sulla PR con `gh pr comment`.
```

**Cosa fare se uno o più test falliscono dopo il Passo 3:**
1. **Non modificare né saltare (`skip`) i test** per forzare il verde.
2. Apri una sessione di correzione sul tuo branch, leggi il commento con i frame falliti, correggi il **codice applicativo** (Service/Router/Component), rilancia `pytest`/`vitest` e fai push finché tutti i test frame passano.

### Passo 4 — Revisione di Conformità ai Modelli (NUOVA sessione pulita obbligatoria)
Apri una **terza sessione pulita** prima di rendere pronta la PR.

```text
Agisci seguendo rigorosamente `.github/agents/revisore.md`. Operi in sola lettura: NON modificare alcun file.
Leggi la diff della PR corrente con `gh pr diff` e il caso d'uso indicato nella PR.
Confronta la diff con `docs/modelli/class.puml`, i sequence diagram in `docs/modelli/`, `docs/sdd/component.puml`, `docs/test/cp_ucNN.md` e le regole di `AGENTS.md` (inclusa la privacy N>=5 e l'assenza di nuove dipendenze non approvate).
Pubblica un commento sulla PR con `gh pr comment` elencando per ogni discrepanza file, riga, modello e codice (oppure conferma esplicita di conformità).
```

### Passo 5 — Chiusura PR, `Ready for review` e CI Automatica
1. Se il Revisore segnala discrepanze, correggi il codice sul branch (oppure, se occorre aggiornare un modello in `docs/`, chiedi prima approvazione ai PM e includi la modifica al `.puml`/`.md` nella stessa PR).
2. Leggi personalmente tutta la diff su GitHub, completa tutti i campi del PR template (inclusa la spunta **`Ho letto integralmente il codice di questa PR e sono in grado di spiegarlo all'esame`**) e clicca **Ready for review**.
3. Sposta la card Notion in **In Review** e verifica che entrambi i job di **`ci.yml`** su GitHub siano verdi.

### Passo 6 — Peer Review Incrociata e Merge su `main`
Ogni PR deve essere approvata da **un altro TM diverso dall'autore** (più un PM se tocca file protetti da `CODEOWNERS`). Il Reviewer verifica:
1. Nessun file fuori piano, nessuna dipendenza non autorizzata, nessun test disabilitato (`skip`).
2. Ordine delle chiamate conforme ai Sequence Diagram e separazione `routers -> services -> repositories` (`component.puml`).
3. Regola Privacy-by-Design (`N >= 5`) applicata nel Service Layer dove prevista.
4. Copertura 1:1 dei test frame in `docs/test/cp_ucNN.md`.
5. Gestione eccezioni ed errori UI chiari e leggibili.
6. Codice comprensibile e difendibile dall'autore all'esame.

Con CI verde e **Approve** attivo, esegui **Merge pull request**, elimina il branch fuso e sposta la card Notion in **Done**.

---

## 4. Divieti Assoluti e Target di Qualità

- **Mai** fare push diretto su `main` (bloccato dal Ruleset `protezione-main`).
- **Mai** inserire chiavi API, password, file `.env` o dati reali nel repository.
- **Mai** modificare `AGENTS.md`, `.github/`, `docs/modelli/`, `docs/sdd/`, `pyproject.toml` o `package.json` senza approvazione dei PM.
- **Target finale di Code Coverage:** `>= 80%` sia su Backend (`pytest --cov=app`) sia su Frontend (`npx vitest run --coverage`) prima del *Feature Freeze*.
