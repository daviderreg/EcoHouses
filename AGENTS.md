# C18 – EcoHouses

## Contesto
Piattaforma web *Evidence Decision Support* per comunità energetiche residenziali sostenibili: aggregazione anonima dei consumi di quartiere (Privacy-by-Design, soglia minima `N >= 5` abitazioni attive), diagnosi picchi critici, motore decisionale deterministico FIA (*Human-in-the-loop*), gestione iniziative collettive e monitoraggio esiti (*Outcome Feedback Loop*).
Modelli e specifiche in formato testuale: `docs/rad/uc/`, `docs/sdd/`, `docs/modelli/`, `docs/test/`.

## Stack e comandi
- **Backend:** Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2.x, Psycopg 3, Alembic, PostgreSQL 16, `pytest`, `pytest-cov`, `ruff`.
- **Frontend:** Node.js 20, React 18, TypeScript, Vite, `vitest`, `@vitest/coverage-v8`, `msw`, `eslint`.
- **Comandi di verifica (da eseguire prima di dichiarare finito un task):**
  - Backend linting: `cd backend && ruff check .`
  - Backend test & coverage: `cd backend && pytest --cov=app --cov-report=term-missing`
  - Frontend typecheck: `cd frontend && npx tsc --noEmit`
  - Frontend linting: `cd frontend && npm run lint`
  - Frontend test: `cd frontend && npx vitest run`
  - Frontend build: `cd frontend && npm run build`

## Struttura del repository
- `backend/app/models/` — Entità SQLAlchemy ed enumerazioni (da `docs/modelli/class.puml`).
- `backend/app/schemas/` — Schemi di validazione e contratti API Pydantic.
- `backend/app/repositories/` — Strato di accesso dati (*Repository Pattern*).
- `backend/app/services/` — Logica di dominio, regola privacy `N >= 5` e motore FIA (*Strategy Pattern*).
- `backend/app/routers/` — Endpoint REST FastAPI (non accedono mai direttamente al DB).
- `backend/tests/` — Suite di test `pytest` (unit e integration).
- `frontend/src/{components,pages,services,hooks,mocks}/` — UI React/TS, client API e mock MSW.
- `docs/{rad/uc,sdd,modelli,test}/` — Specifiche testuali `.md` e `.puml` (fonte di verità).

## Convenzioni
- Classi, attributi, endpoint ed eccezioni devono coincidere con `docs/modelli/class.puml` e `docs/modelli/seq_*.puml`.
- Branch: `ucNN-nome-breve` (es. `uc02-diagnosi-quartiere`).
- Commit: `"UC0N: descrizione sintetica"` (es. `"UC02: aggiunta soglia privacy N>=5"`).
- PR piccole e focalizzate: un solo caso d'uso o sotto-task per PR (target 200–400 righe).

## Regole
### Sempre
- Lavora esclusivamente nel branch del task (mai su `main`).
- Leggi solo gli artefatti indicati nella sezione *Specifica* dell'issue.
- Applica la regola di soppressione privacy (`N >= 5` abitazioni attive) a livello di `services/` prima di esporre qualsiasi dato di quartiere.
- Scrivi un test per ogni test frame (`tf01_...`) definito in `docs/test/cp_ucNN.md`.
- Compila il template della PR includendo i commit/modelli usati e `Closes #N`.

### Chiedi prima (fermati e commenta nell'issue/PR)
- Se due modelli in `docs/` sono in contrasto o un requisito è ambiguo: **fermati e segnala l'incoerenza** invece di inventare regole.
- Prima di introdurre nuove classi o metodi non presenti in `docs/modelli/class.puml`.
- Prima di modificare file condivisi in `backend/app/models/` o `backend/app/repositories/`.
- Prima di aggiungere nuove librerie in `backend/pyproject.toml` o `frontend/package.json`.

### Mai
- Accesso diretto ai `repositories/` o al DB da parte dei `routers/` o del `frontend/` (rispetta `docs/sdd/component.puml`).
- Modificare, indebolire o disabilitare (`@pytest.mark.skip`, `test.skip`) test esistenti per far passare la CI.
- Push diretto su `main` o modifica dei workflow in `.github/workflows/` e di `AGENTS.md`.
- Inserire credenziali, chiavi API, token o dati personali reali nel codice o nei test (usa variabili `.env` e dati fittizi).

## Quando un task è finito (Definition of Done)
- Il piano è stato approvato dallo sviluppatore assegnato prima della codifica.
- Tutti i comandi di verifica (linting, typecheck, test, build) passano senza errori.
- Ogni test frame della Category Partition del task ha un test corrispondente che passa.
- Nessun file è stato modificato fuori dall'ambito del piano approvato.
- Eventuali aggiornamenti concordati ai modelli in `docs/` sono inclusi nella stessa PR.

## Documenti di riferimento
- Casi d'uso (UC1–UC5): `docs/rad/uc/UC01_ProfiloCasa.md` ... `UC05_OutcomeLoop.md`
- Modelli UML testuali: `docs/modelli/class.puml`, `docs/modelli/seq_uc01_uc02.puml`, `docs/modelli/seq_uc03_uc05.puml`
- Architettura: `docs/sdd/component.puml`, `docs/sdd/deployment.puml`
- Test frame (Category Partition): `docs/test/cp_uc01.md` ... `cp_uc05.md`
