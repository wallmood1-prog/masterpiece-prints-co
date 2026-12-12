# Registro modifiche operative — laGALLERIA

| Data | Intervento | Motivo | Risultato | Verifica |
|---|---|---|---|---|
| 2026-12-12 | Audit completo in sola lettura: Shopify (prodotti, varianti, costi, temi, policy, app, mercati), storefront pubblico, repository GitHub | Ricostruire lo stato reale prima di modificare | Report in `docs/audit/AUDIT_2026-12-12.md` | ✅ Dati letti direttamente da Shopify Admin e dallo storefront |
| 2026-12-12 | Keyword research su Semrush, database Italia (60 keyword, 590 unità API) | Sostituire le stime con dati reali | `docs/audit/keyword-research-it-2026-12.csv` | ✅ |
| 2026-12-12 | Analisi del catalogo con Tier S/A/B/C su 53 opere | Prioritizzare migrazione e lancio | §7 del Master | ⚠️ Domanda e SEO dai dati; altri punteggi sono giudizi esperti |
| 2026-12-12 | Creazione del Master Business Operating System | Continuità tra le sessioni | `docs/MASTER_BUSINESS_OS.md` | ✅ |
| — | **Nessuna modifica** a store, prodotti, prezzi, tema o social | Il mandato richiede l'approvazione | — | ✅ |
| 2026-12-12 | Sessione 2: verifica stato di pubblicazione (dominio, SSL, profili di spedizione, sconti, canali, riferimenti a Gallerivm) | Richiesta di report prima del go-live | `docs/audit/STATO_PUBBLICAZIONE_2026-12-12.md` | ✅ In sola lettura, nessuna modifica allo store |
| 2026-12-12 | Sessione 3: modello prezzi e margini netti (3 scenari fiscali, strategie A/B/C, promozioni, simulazioni) | Richiesta di strategia prezzi sostenibile | `docs/pricing/STRATEGIA_PREZZI_2026-12.md` + script riproducibili | ⚠️ Costi Gelato verificati su Shopify; spedizioni e fisco da confermare. Nessuna modifica ai prezzi |
| 2026-12-12 | Sessione 3b: verifica del vincolo Partita IVA e calcolo del punto di pareggio fiscale | L'utente non ha Partita IVA | Master §11–12 aggiornati | ⚠️ Aspetti fiscali da validare con il commercialista |
| 2026-12-12 | Sessione 4: **prezzi strategia B applicati** a 66 varianti di 10 prodotti (tutti in bozza) | Approvazione dell'utente: "procediamo con la strategia B" | Digitale 7,90 · Poster 29,90–54,90 · Tela 89,90–109,90 · Cornice 84,90–174,90. Backup prezzi precedenti: `docs/backup/prezzi_backup_2026-12-12.csv` | ✅ Riletti da Shopify: 66/66 prezzi corrispondono, 0 errori |
| 2026-12-12 | Sessione 4: **spedizione Italia** nel Mercato "Italy": 4,90 € sotto 59 €, gratis da 59 € (prima: soglia 49 €) | Strategia B: soglia 59 € | Tariffa del mercato aggiornata | ✅ Riletta da Shopify: 0–58,99 € → 4,90 €; da 59 € → 0 € |
| 2026-12-12 | Sessione 4: "Profilo generale" zona Italia: tariffe a peso (9,90–49,90 €) sostituite con 4,90 € / gratis da 59 € | Allineamento | **Ininfluente sul checkout**: il negozio usa la spedizione gestita dai Mercati. Backup: `docs/backup/spedizioni_profilo_generale_backup_2026-12-12.json` | ✅ Correzione: il "bug spedizioni" segnalato nell'audit non esisteva al checkout |
| 2026-12-12 | Policy di spedizione 49 € → 59 € | Coerenza con la nuova soglia | **Non eseguita**: l'app non ha il permesso `write_legal_policies`. Da fare a mano in Impostazioni → Policy | ❌ Da fare (utente) |
