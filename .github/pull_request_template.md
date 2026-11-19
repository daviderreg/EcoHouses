## Caso d'uso, WP e Issue collegata
- **Codice WBS / UC:** UC0X – [Nome Use Case] (WP 4.X)
- **Issue collegata:** Closes #

## Artefatti e modelli usati come specifica
- `docs/rad/uc/UC0X_....md`
- `docs/modelli/class.puml` (commit: `<hash>`)
- `docs/modelli/seq_....puml`
- Test frame coperti: `TF01–TFNN` (`docs/test/cp_uc0X.md`)

## Agenti AI e modalità di sviluppo
- **Strumento usato:** [ ] Claude Code  [ ] GitHub Copilot  [ ] Sviluppo manuale
- **Piano approvato da:** [Nome sviluppatore assegnato]
- **Test generati in contesto separato dalla specifica:** [ ] Sì  [ ] No
- **Tentativi falliti prima della CI verde (max 3 prima di passaggio manuale):** 0

## Modifiche ai modelli o alle dipendenze
- [ ] Nessuna modifica ai modelli in `docs/` (se presenti, elencarle qui sotto e includerle in questa PR):
  - ...
- [ ] Nessuna nuova dipendenza aggiunta a `pyproject.toml` o `package.json` (se presenti, indicare approvazione PM):
  - ...

## Checklist Pre-Review & Dichiarazione di Responsabilità (DoD)
- [ ] I comandi locali (`ruff`, `pytest`, `eslint`, `tsc`, `vitest`) passano senza errori.
- [ ] Nessun test preesistente è stato modificato o disabilitato senza motivazione.
- [ ] I file modificati rientrano integralmente nell'ambito del piano approvato.
- [ ] **Ho letto integralmente il codice di questa PR, ne rispondo personalmente e sono in grado di spiegarlo all'esame.**
