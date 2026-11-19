# Convenzioni per i Modelli Testuali (`docs/`)

Gli agenti di programmazione (Claude Code e GitHub Copilot) leggono i file testuali senza ambiguità. Ogni artefatto di progettazione deve essere salvato qui in formato Markdown (`.md`) o PlantUML (`.puml`):

- `docs/rad/uc/`
  - `UC01_ProfiloCasa.md` (Lead: Cecilia De Chiara – TM1/TL)
  - `UC02_DiagnosiQuartiere.md` (Lead: Marco Calogero – TM2)
  - `UC03_MotoreFIA.md` (Lead: Alessandro Ruotolo – TM3)
  - `UC04_IniziativeCollettive.md` (Lead: Diego Luongo – TM4)
  - `UC05_OutcomeLoop.md` (Lead: Bernardino Celetta – TM5)
- `docs/modelli/`
  - `class.puml` (Class Diagram di Analisi/Object Design)
  - `seq_uc01_uc02.puml` (Sequence Diagram 1)
  - `seq_uc03_uc05.puml` (Sequence Diagram 2)
  - `activity_sistema_proposto.puml` (1 Activity Diagram)
  - `statechart_iniziativa.puml` (1 Statechart Diagram)
- `docs/sdd/`
  - `component.puml` (Dipendenze tra Router, Service, Repository, Model, Frontend)
  - `deployment.puml` (Stack FastAPI, PostgreSQL 16, React/Vite)
- `docs/test/`
  - `cp_uc01.md` ... `cp_uc05.md` (Tabelle Test Frame `TF01..TFNN` da Category Partition)
