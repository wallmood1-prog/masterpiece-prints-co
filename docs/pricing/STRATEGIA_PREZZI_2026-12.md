# laGALLERIA — Costi reali, margini netti e strategia prezzi (dicembre 2026)

Legenda: **[V]** verificato · **[S]** stima o ipotesi dichiarata · **[?]** da verificare
Modello riproducibile: `modello_prezzi.py`, `strategie.py`, `promo_simulazioni.py`, `piano_finale.py`. Le tabelle complete sono in `tabelle_strategie.md`, `promo_simulazioni.md` e `piano_finale.md`.

## 1. Fonti dei costi
| Dato | Fonte | Stato |
|---|---|---|
| Costo di produzione per SKU | Campo "costo unitario" sincronizzato dall'app Gelato su Shopify (8–9/12/2026) | [V] |
| Spedizione Gelato verso l'Italia | Profili di spedizione creati dall'app Gelato, zona UE che include l'IT | [V] come dato; [?] se coincide con quanto Gelato addebita davvero. Da confermare con la prima fattura |
| Fascia di spedizione (small, medium, large) per formato | Non esposta | [?] Il modello usa l'ipotesi prudente: tela 40×50 = "medium" (18,43 €). Se fosse "small" (7,62 €) il margine sale di circa 11 € |
| Commissioni di pagamento | Shopify Payments, piano Basic: 1,9% + 0,25 € (blog ufficiale Shopify Italia) | [V] fonte pubblica; da confermare nel pannello Pagamenti |
| Spedizione di più articoli nello stesso ordine | Non nota | [S] prudente: somma della spedizione di ogni articolo |
| Gelato+ | Circa 19,99–23,99 $/mese, "fino al 10%" di sconto sui prodotti, nessuno sconto sulla spedizione (fonti Gelato e terze parti, a volte discordanti) | [?] |
| Costi per paese di produzione / mercati UE | Non disponibili senza accesso al pannello Gelato | [?] |
| Regime fiscale | **Non comunicato** | → 3 scenari |

## 2. Scenari fiscali (nessun regime presunto)
| Scenario | Regole del modello |
|---|---|
| **F1 Forfettario 5%** (startup, primi 5 anni se ci sono i requisiti) | Nessuna IVA in fattura; IVA sugli acquisti Gelato indetraibile (costi × 1,22); reddito = ricavi × 40% (coefficiente ATECO 47.91.10); INPS commercianti circa 24% del reddito con minimo di circa 4.460 €/anno [S, valori 2025 da confermare]; imposta sostitutiva 5% |
| **F2 Forfettario 15%** | Come F1, con imposta al 15% |
| **F3 Ordinario SRL** | IVA 22% da versare (IVA sugli acquisti detraibile); IRES 24% + IRAP 3,9% approssimate sull'utile (la base IRAP reale è diversa) |

⚠️ **Il forfettario ha un tetto di 85.000 € di ricavi l'anno.** Con circa 115 ordini/mese e uno scontrino medio di 61,60 € lo si supera. Gli scenari a 300 e 500 ordini sono possibili solo in regime ordinario. Una ditta individuale in regime ordinario (IRPEF progressiva + INPS) avrebbe in genere un carico più alto della SRL a parità di utile: non è modellata.

## 3. Risultato chiave: i prezzi attuali NON raggiungono gli obiettivi
| Prodotto | Prezzo attuale | Netto attuale F1 / F2 / F3 | Obiettivo |
|---|---:|---|---:|
| Digitale | 4,90 | 4,01 / 3,86 / 2,65 | 4,90 |
| Poster 30×40 | 23,90 | 6,98 / 6,10 / 5,91 | 12 |
| Poster 40×50 | 33,90 | 4,13 / 2,95 / 4,86 | 12 |
| Tela 40×50 | 62,90 | 1,85 / −0,06 / 5,04 | 20–25 |
| Cornice 30×40 | 71,90 | 13,39 / 11,21 / 12,43 | 20–25 |
| Cornice 40×50 | 87,90 | −1,26 / −3,94 / 4,78 | 20–25 |
| Cornice 60×80 legno | 132,90 | −11,23 / −15,27 / 1,74 | 20–25 |

## 4. Tre strategie di prezzo (per formato)
Il dettaglio completo per scenario (costo, spedizione, IVA, commissioni, utile ante imposte, imposte, netto) è in `tabelle_strategie.md`.

| Prodotto | A Competitiva | B Equilibrata | C Premium |
|---|---:|---:|---:|
| Digitale | 6,90 | 7,90 | 9,90 |
| Poster 30×40 | 27,90 | 29,90 | 34,90 |
| Poster 40×50 | 37,90 | 39,90 | 46,90 |
| Poster 50×50 / 60×40 | 39,90 | 42,90 | 49,90 |
| Poster 60×80 | 49,90 | 54,90 | 59,90 |
| Tela 40×50 | 79,90 | 89,90 | 99,90 |
| Tela 40×60 / 50×50 | 82,90 | 92,90 | 104,90 |
| Tela 60×75 | 99,90 | 109,90 | 124,90 |
| Cornice 30×40 nero / legno | 79,90 / 82,90 | 84,90 / 87,90 | 94,90 / 97,90 |
| Cornice 40×50 nero / legno | 109,90 / 114,90 | 119,90 / 124,90 | 134,90 / 139,90 |
| Cornice 50×50 legno | 119,90 | 129,90 | 149,90 |
| Cornice 60×80 nero / legno | 154,90 / 159,90 | 169,90 / 174,90 | 189,90 / 199,90 |

- **A:** non raggiunge l'obiettivo su quasi nessun prodotto fisico → **scartata**.
- **B:** obiettivo raggiunto su tele e cornici in tutti gli scenari (cornice 60×80 legno al limite in F2). Sul poster singolo no (8–12 €).
- **C:** raggiunge quasi tutti gli obiettivi, ma il poster 30×40 a 34,90 € è circa il 40% sopra il riferimento di mercato indicativo (Desenio circa 24,99 €, fonte non ufficiale).

## 5. Raccomandazione sull'obiettivo poster
Un netto di 12 € **per poster singolo** richiede 30×40 a 29,90–34,90 € e 40×50 a 44,90–46,90 €. È fuori mercato per un brand senza recensioni. Propongo di misurare il poster **sull'ordine e non sul singolo pezzo**: 2 poster 30×40 (59,80 €, spedizione gratuita) rendono 13,27–16,12 € per ordine.

## 6. Piano consigliato (B + regole di carrello)
| Ordine tipo | Paga | Netto F1 | Netto F2 | Netto F3 |
|---|---:|---:|---:|---:|
| Digitale | 7,90 | 6,62 | 6,38 | 4,38 |
| 1 poster 30×40 + 4,90 sped. | 34,80 | 12,19 | 11,14 | 9,38 |
| 1 poster 40×50 + 4,90 sped. | 44,80 | 9,35 | 7,99 | 8,33 |
| 2 poster 30×40, spedizione gratuita | 59,80 | 16,12 | 14,30 | 13,27 |
| 3 poster 30×40 −10% | 80,73 | 16,50 | 14,04 | 14,82 |
| Tela 40×50 | 89,90 | 25,34 | 22,61 | 20,63 |
| Cornice 30×40 | 84,90 | 24,70 | 22,12 | 19,93 |
| Cornice 40×50 | 119,90 | 26,57 | 22,92 | 23,25 |
| Poster 30×40 + tela 40×50 | 119,80 | 33,52 | 29,88 | 27,36 |

**Regole:**
- Spedizione 4,90 €, **gratuita da 59 €** (non 49 €): due poster 30×40 superano la soglia a prezzo pieno, quindi non serve uno sconto bundle.
- −10% sul primo acquisto **solo da 59 €** in su (iscrizione alla newsletter).
- −10% da 3 poster in su.
- Credito di 7,90 € per passare dal digitale al poster (netto combinato 9,20–11,94 €).

**Promozioni da evitare** (numeri in `promo_simulazioni.md`):
- Bundle poster 40×50 con −15/−20%: netto vicino a 0 o negativo.
- −20% sitewide su cornici medie: netto 2,80–9,41 €.

## 7. Simulazioni mensili (piano consigliato, mix ordini IPOTETICO)
Mix: 12% digitale · 26% poster singolo · 25% due o tre poster · 20% tela · 17% cornice. Scontrino medio 61,60 €. Tabelle complete in `piano_finale.md`.

| Ordini/mese | Fatturato | Utile ante imposte F1 | Netto F1 | Netto F2 | Utile ante imposte F3 | Netto F3 |
|---:|---:|---:|---:|---:|---:|---:|
| 50 | 3.080 € | 1.137 € | 723 € | 637 € | 913 € | 658 € |
| 100 | 6.160 € | 2.311 € | 1.626 € | 1.439 € | 1.862 € | 1.343 € |
| 300 | 18.480 € | — (oltre il tetto) | — | — | 5.658 € | 4.080 € |
| 500 | 30.801 € | — (oltre il tetto) | — | — | 9.455 € | 6.817 € |

## 8. Da fare per trasformare le stime in dati certi
1. **Regime fiscale** e conferma dei valori INPS 2026 dal commercialista.
2. **Ordine di prova** (poster 30×40, tela 40×50, cornice 30×40): leggere sulla fattura Gelato produzione, spedizione e IVA applicata.
3. Nel pannello Gelato: prezzo per paese di produzione, fascia di spedizione per formato, costo del secondo articolo nello stesso pacco.
4. Con circa 15 o più ordini/mese valutare Gelato+: con il 10% di sconto sui prodotti si ripaga [S].
5. Poster 40×50: chiedere a Gelato una carta più economica. Oggi costa più del doppio del 30×40 (17,03 € contro 8,45 €) ed è il formato meno redditizio.
