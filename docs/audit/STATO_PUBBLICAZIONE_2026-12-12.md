# Stato pubblicazione sito — laGALLERIA — 12/12/2026 (sessione 2)

Solo analisi, nessuna modifica. [V] = verificato · [D] = dichiarato dall'utente · [?] = da verificare

## Stato
Lo store è **online in produzione** su `https://lagalleriastore.com`: SSL attivo, www e http reindirizzano correttamente, nessuna password [V]. Non esiste un ambiente di staging separato. Il "deploy" di Shopify avviene pubblicando prodotti e tema, e il tema "New Theme" è già quello live [V].
**Nessuna vendita possibile:** 0 prodotti attivi su 53 (46 bozza, 7 archiviati), 0 ordini [V].

## Bloccanti trovati in questa sessione
1. **Spedizioni incoerenti con la policy pubblicata.** La policy dice 4,90 € in Italia e spedizione gratis da 49 €. Il checkout applica tariffe a peso: 9,90 € fino a 90 g, 10,90 € fino a 560 g, 21,90 € fino a 1,1 kg, 23,90 € fino a 3,2 kg, poi 34,90 € e 49,90 €. Non esiste alcuna regola di spedizione gratuita. Esempi: poster 30×40 (24 g) → 9,90 €; tela 50×40 (608 g) → 21,90 € [V].
2. Policy mancanti: Termini di servizio (404) e Informativa sui contatti (404, ma la privacy policy la linka). Nessuna Partita IVA o ragione sociale visibile [V].
3. Sconto automatico "Gelato quantity price breaks" attivo dall'08/12: va verificato che sia voluto, perché riduce il margine [V/?].
4. GA4 e pixel Meta/Pinterest assenti nel tema (non posso leggere i Customer Events) [V/?].

## Già completato (non va rifatto)
Dominio, SSL, piano, mercati IT/UE/US, lingua IT, tema custom live, dati strutturati, verifica Google Search Console (meta tag), Gelato e Digital Products installati, 10 prodotti G2 pronti, policy di rimborso, spedizioni e privacy, form contatti nativo, checkout Shopify nativo [V]. Profili social e Buffer collegati [D].

## Riferimenti a Gallerivm
- Shopify (tema, prodotti, policy, pagine): **0** [V].
- Repository GitHub, ramo `main`: **ancora interamente Gallerivm**, 14 file sorgente e circa 45 occorrenze. È il vecchio sito Lovable [V].
- I rami `claude/gracious-bell-*` e `claude/sweet-hawking-*` contengono un kit per un canale YouTube di divulgazione scientifica, estraneo a laGALLERIA [V].

## Completamento stimato: ~55% (operatività di vendita: 0%)
| Area | Peso | % | Nota |
|---|---|---|---|
| Infrastruttura (dominio, SSL, app, mercati) | 15 | 95 | |
| Tema / design | 15 | 80 | segnaposto, "N° 50", copertina |
| Catalogo pronto alla vendita | 25 | 35 | 10 prodotti G2, 0 attivi |
| Checkout / spedizioni / pagamenti | 15 | 40 | spedizioni errate, nessun ordine di prova |
| Legale e pagine | 10 | 50 | mancano Termini, Note legali, Chi siamo, FAQ |
| Tracciamento / SEO | 10 | 30 | Search Console sì; GA4, pixel e collezioni no |
| Social / distribuzione | 10 | 60 | collegati [D], nessun contenuto verificato |
