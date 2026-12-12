# MASTER BUSINESS OPERATING SYSTEM — laGALLERIA

> Documento vivo. Va letto all'inizio di ogni sessione e aggiornato alla fine.
> Legenda: **[V]** = verificato direttamente · **[S]** = stima o ipotesi da validare · **[?]** = da verificare
> Ultimo aggiornamento: 2026-12-12 (sessione 1: audit iniziale)

---

## 1. Azienda e modello di business

| Voce | Stato |
|---|---|
| Brand operativo | **laGALLERIA** — dominio `lagalleriastore.com` [V] |
| Piattaforma | Shopify, piano Basic, valuta EUR, fuso Europe/Rome [V] |
| Modello | Print on demand tramite app **Gelato** (servizio di evasione `gelato` attivo) + file digitali tramite app **Digital Products** [V] |
| Prodotto | Poster, poster incorniciato (nero / legno naturale), tela su telaio, file digitale ad alta risoluzione [V] |
| Fonte immagini | File open access dei musei (es. National Gallery of Art, ID `NGA-50724`) [V su campione] |
| Mercati Shopify attivi | Italia, Unione Europea, Stati Uniti (Regno Unito in bozza) [V] |
| Lingue | Solo italiano [V] |
| Concept creativo | "Rivista d'arte": ogni settimana un "segreto" dietro un capolavoro → acquisto della stampa [V nel tema] |

### Attenzione: tre nomi per un solo progetto
| Asset | Nome usato | Stato |
|---|---|---|
| Store Shopify + dominio + tema | laGALLERIA | **Asset principale** [V] |
| Repository GitHub (sito Lovable/TanStack) | Gallerivm | Collegato a **un altro store Shopify** (ID CDN `1044/1637/9214`, diverso da quello di laGALLERIA, `1108/5584/8273`) [V] |
| Nome del repository | masterpiece-prints-co | Solo un nome tecnico [V] |

**Decisione proposta (da approvare):** laGALLERIA è l'unico brand. Il sito Gallerivm va congelato (vedi §4.2).

---

## 2. Accessi disponibili (nessuna credenziale salvata qui)

| Risorsa | Accesso | Note |
|---|---|---|
| Shopify Admin (laGALLERIA) | ✅ Lettura + scrittura via connettore | Prodotti, temi, pagine, policy |
| Temi Shopify | ✅ Lettura/modifica (pubblicazione tema bloccata da Shopify) | |
| Repository GitHub | ✅ | Sito Gallerivm |
| Semrush | ✅ | 960 unità API rimaste al 12/12/2026 |
| Gmail / Drive / Calendar | Connettori presenti, non usati | Servono solo se servono |
| Gelato (pannello) | ❌ Nessun accesso diretto | Verifica sync solo indiretta (SKU + costi) |
| Google Search Console / GA4 | ❌ Non collegati | **Da collegare** |
| Instagram / TikTok / Pinterest / YouTube / Facebook | ❌ Nessun accesso | Gli URL rispondono, ma un HTTP 200 non dimostra che il profilo esista |
| Meta Ads / Google Ads | ❌ | Non serve ora (vedi §8) |
| PC dell'utente | ❌ Nessuna macchina collegata | |

---

## 3. Stato del catalogo (verificato 12/12/2026)

| Metrica | Valore |
|---|---|
| Prodotti totali | 53 |
| **Attivi (in vendita)** | **0** |
| Bozza | 46 |
| Archiviati | 7 (tra cui **Notte stellata** e **Ofelia**) |
| Ordini di sempre | 0 |
| Clienti | 0 |
| Collezioni | 2 ("Home page" con 1 prodotto, "In questo numero" con 6) |

### Struttura prodotti: due generazioni diverse
| Generazione | Prodotti | Struttura | Pronti per Gelato? |
|---|---|---|---|
| **G2 (nuova)** | 10 | Opzioni Supporto / Formato / Cornice, SKU `LG-*`, costo unitario compilato, 4 immagini | ✅ Sembra di sì [S: SKU + costi indicano la sync con Gelato] |
| G1 fisica a variante unica | 25 (19 bozza + 6 archiviati) | 1 variante "Default Title", nessuno SKU, nessun costo | ❌ **Non evadibili**: un ordine finirebbe nell'evasione manuale |
| G1 solo digitale | 18 (17 bozza + 1 archiviato) | 1 variante a 4,90 € | ⚠️ Vendibili, ma non monetizzano la parte fisica |

I prodotti G2 sono: Ginevra de' Benci, San Giorgio e il drago, La grande onda di Kanagawa, La ronda di notte, Iris, I musici, Donna con bilancia (solo tela + digitale), Watson e lo squalo, Donna con parasole, Giuliano de' Medici.

### Formati: decisione tecnica
Il brief chiede tre formati fissi: 30×40, 50×70 e 50×100. **Sconsigliato.** Il formato 50×100 (1:2) taglierebbe quasi tutti i dipinti. La scelta già fatta nei prodotti G2 è migliore: formati diversi in base alle proporzioni dell'opera (40×30, 50×40, 60×40, 50×50, 80×60…). **Si mantiene.**

### Risoluzione file (lato lungo)
- La maggior parte dei file è tra 3.800 e 5.600 px: va bene fino a circa 60×80 cm a 150 dpi.
- File a 1.920 px (Al Moulin Rouge, La lattaia, Strada di Parigi, Cristo come Redentore sofferente): **massimo 30×40 cm**, oppure servono file sorgente migliori.

---

## 4. Stato del sito

### 4.1 Shopify — tema "New Theme" (live, base "Base")
- Concept editoriale di alto livello: copertina in stile rivista, "Dal segreto alla tua parete", newsletter "Un segreto ogni settimana". [V]
- Dati strutturati già presenti: `product | structured_data`, WebSite + SearchAction, Organization. Canonical, Open Graph e `lang` dinamico. [V]
- Il prezzo "da" sulle card esclude il digitale a 4,90 € (scelta corretta: evita di ancorare un prezzo basso). [V]
- Checkbox di consenso per il recesso sui file digitali (art. 59 lett. o del Codice del Consumo). [V]
- **Problemi:**
  - Il sito è **pubblico, ma con 0 prodotti**. Tutte le card mostrano "Opera in arrivo", `/products.json` è vuoto e la sitemap non contiene prodotti. Chi arriva dai social trova un negozio vuoto.
  - "N° 50 · Dicembre 2026" su un negozio nuovo fa pensare a 50 numeri già usciti: è un rischio di credibilità.
  - La copertina spinge "Donna con bilancia", che **non ha un poster**: offre solo la tela a 66,90 € e il file digitale.
  - Mancano le pagine Chi siamo, FAQ e Qualità/materiali, e una pagina che spieghi il concept.
  - Blog "News" con 0 articoli.
  - Il tema "Publisher" (non pubblicato) è un modello di default con t-shirt di esempio: è inutile e si può eliminare.

### 4.2 Sito Gallerivm (repository GitHub, Lovable/TanStack)
| Problema | Gravità |
|---|---|
| Chiama la **Admin API** di Shopify dal browser con `VITE_SHOPIFY_TOKEN` (`src/lib/shopify.ts`). Le variabili `VITE_` finiscono nel bundle pubblico: chiunque può leggere il token e modificare quello store | 🔴 Sicurezza |
| Checkout inesistente: il pulsante mostra un toast "Checkout in arrivo" | 🔴 |
| Schema `AggregateRating` 4.9 / 128 recensioni e recensioni inventate in pagina | 🔴 Legale (Direttiva Omnibus, Codice del Consumo) + penalizzazione Google |
| Immagini prodotto vuote (`artworkImage` restituisce `file`, che è `''`) | 🔴 |
| Newsletter e form contatti finti (mostrano solo un toast) | 🟠 |
| Taglie fittizie (moltiplicatori S/M/L) diverse dalle varianti reali | 🟠 |
| Canonical relativi, `BASE_URL` della sitemap vuoto, `<html lang="en">` | 🟠 SEO |
| FAQ incoerenti con le policy reali (reso in 30 giorni contro 14, soglia spedizione 100 € contro 49 €) | 🟠 |
| Workflow `npm-publish.yml` non pertinente (pubblicherebbe il sito come pacchetto npm) | 🟡 |
| Bot di "auto-update products" fermo dall'11/07/2026 | 🟡 |

**Raccomandazione:** congelare Gallerivm. **Revocare subito il token Admin** dello store collegato, a meno che il sito non sia mai stato pubblicato [?]. Tutto il valore commerciale sta già nello store laGALLERIA.

---

## 5. Prezzi e margini (calcolati sui costi unitari in Shopify)

Ipotesi: i prezzi includono l'IVA al 22% e il costo unitario è il costo Gelato **senza spedizione** [S]. I costi di spedizione Gelato e le commissioni di pagamento non sono nei dati: sono **da verificare**.

| Variante | Prezzo | Netto IVA | Costo | Margine lordo | % sul netto |
|---|---|---|---|---|---|
| Poster 30×40 | 23,90 | 19,59 | 8,45 | 11,14 | 57% |
| Poster 40×50 | 33,90 | 27,79 | 17,03 | 10,76 | 39% |
| Poster 50×50 / 60×40 | 35,90 | 29,43 | 18,13 | 11,30 | 38% |
| Poster 80×60 | 40,90 | 33,52 | 22,49 | 11,03 | 33% |
| Incorniciato 30×40 nero | 71,90 | 58,93 | 32,46 | 26,47 | 45% |
| Incorniciato 40×50 nero | 87,90 | 72,05 | 45,07 | 26,98 | 37% |
| Incorniciato 80×60 legno | 132,90 | 108,93 | 81,56 | 27,37 | 25% |
| **Tela 40×50** | 62,90 | 51,56 | 24,69 | **26,87** | **52%** |
| Tela 75×60 | 74,90 | 61,39 | 34,35 | 27,04 | 44% |
| Digitale | 4,90 | 4,02 | 0 | ~3,7 dopo commissioni [S] | — |

**Cosa emerge:**
1. Il **poster 40×50 rende meno del 30×40** in euro (10,76 contro 11,14), pur costando il doppio al cliente: la curva prezzi è rotta.
2. La **tela** è il prodotto migliore per margine (sia in euro sia in %) e vale da àncora.
3. Gli incorniciati grandi rendono lo stesso margine in euro dei piccoli, con capitale e rischio di danno molto più alti.
4. Spedizione gratis da 49 € e poster a 33,90 €: un poster singolo paga 4,90 € di spedizione, due poster la ottengono gratis. Il meccanismo va bene **se** il costo di spedizione Gelato per due poster resta sotto il margine [?].
5. Il digitale a 4,90 € è sottoprezzato per un brand premium e **cannibalizza** il poster nelle pagine prodotto.

---

## 6. SEO — dati reali Semrush (Italia, dicembre 2026)

File completo: `docs/audit/keyword-research-it-2026-12.csv`

**Le parole chiave che portano vendite sono di categoria, non i titoli delle opere:**
| Keyword | Volume/mese | KD | Pagina da creare |
|---|---|---|---|
| quadri famosi | 8.100 | 19 | Collezione "Quadri famosi" |
| quadri moderni soggiorno | 3.600 | 15 | Collezione per ambiente |
| quadri van gogh | 3.600 | 16 | Collezione per artista |
| poster da parete | 3.600 | 12 | Collezione "Poster" |
| quadri per camera da letto | 2.900 | 14 | Collezione per ambiente |
| quadri per soggiorno | 1.900 | 10 | Collezione per ambiente |
| quadri impressionisti | 1.900 | 12 | Collezione per movimento |
| quadro monet | 1.900 | 27 | Collezione per artista |
| quadri su tela | 1.600 | 22 | Collezione per supporto |
| stampe giapponesi | 1.600 | 15 | Collezione Hokusai / ukiyo-e |

**Cosa emerge:**
- La difficoltà (KD) è bassissima, tra 10 e 27: un sito nuovo può competere con collezioni ben fatte.
- **Problema di lessico:** lo store usa "Stampe d'arte" (90 ricerche/mese), ma gli italiani cercano **"quadri"** e **"poster"**. Il tipo prodotto, i titoli SEO e le H1 vanno riscritti con questi termini.
- I titoli delle opere con volumi alti (La zattera della Medusa e La Libertà che guida il popolo, 12.100 ciascuno) hanno **intento informativo** (scuola): portano traffico al blog, non vendite dirette. "Quadro notte stellata" fa 390, mentre "notte stellata van gogh" fa 18.100.
- È proprio questo il ponte con il concept "segreti": articoli sulle opere (intento informativo) → link interno → prodotto.

---

## 7. Analisi del catalogo (Tier)

Punteggi da 1 a 10: notorietà / domanda online / SEO / social / compatibilità con l'arredo / valore premium / probabilità di vendita. Domanda e SEO si basano sui volumi Semrush; gli altri sono **giudizi esperti [S]**.

| Opera | Artista | Stato | Pop | Dom | SEO | Soc | Arredo | Prem | Vend | Totale/100 | Tier |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Notte stellata | Van Gogh | ARCHIVIATO | 10 | 10 | 9 | 10 | 9 | 8 | 10 | 94 | **S** |
| Il bacio | Klimt | bozza G1 | 10 | 9 | 9 | 9 | 9 | 10 | 10 | 94 | **S** |
| La grande onda di Kanagawa | Hokusai | bozza G2 | 10 | 9 | 8 | 9 | 10 | 8 | 10 | 91 | **S** |
| Iris | Van Gogh | bozza G2 | 8 | 8 | 8 | 8 | 10 | 8 | 9 | 84 | **S** |
| Ragazza con l'orecchino di perla | Vermeer | bozza G1 | 10 | 7 | 6 | 9 | 8 | 9 | 9 | 83 | **S** |
| La Gioconda | Leonardo | bozza G1 | 10 | 7 | 7 | 9 | 6 | 8 | 8 | 79 | A |
| Donna con parasole | Monet | bozza G2 | 8 | 7 | 7 | 8 | 10 | 8 | 9 | 81 | **S** |
| L'Urlo | Munch | bozza G1 | 10 | 7 | 7 | 10 | 6 | 7 | 7 | 77 | A |
| La camera da letto | Van Gogh | bozza G1 | 8 | 7 | 7 | 7 | 9 | 7 | 8 | 76 | A |
| Strada di Parigi, giorno di pioggia | Caillebotte | bozza G1 | 7 | 4 | 4 | 7 | 9 | 9 | 8 | 69 | A (file a 1.920 px!) |
| La lattaia | Vermeer | bozza G1 | 8 | 6 | 6 | 7 | 8 | 8 | 7 | 71 | A (file a 1.920 px!) |
| La ronda di notte | Rembrandt | bozza G2 | 9 | 7 | 7 | 7 | 5 | 9 | 6 | 71 | A |
| Ritratto di signora | Klimt | bozza G1 | 6 | 5 | 5 | 7 | 8 | 9 | 7 | 67 | A |
| Ginevra de' Benci | Leonardo | bozza G2 | 7 | 5 | 6 | 8 | 7 | 9 | 7 | 70 | A |
| I musici | Caravaggio | bozza G2 | 7 | 5 | 6 | 7 | 6 | 8 | 6 | 64 | A |
| Ofelia | Millais | ARCHIVIATO | 8 | 7 | 6 | 9 | 7 | 8 | 7 | 74 | A |
| Al Moulin Rouge | Toulouse-Lautrec | bozza G1 | 7 | 4 | 4 | 7 | 8 | 7 | 7 | 63 | A (file a 1.920 px!) |
| Madame X | Sargent | bozza G1 | 7 | 5 | 5 | 8 | 8 | 9 | 7 | 70 | A |
| Las Meninas | Velázquez | bozza G1 | 9 | 6 | 6 | 7 | 5 | 8 | 5 | 66 | A |
| Il giardino delle delizie | Bosch | bozza G1 | 9 | 6 | 6 | 9 | 5 | 8 | 5 | 69 | A |
| San Giorgio e il drago | Raffaello | bozza G2 | 7 | 4 | 5 | 6 | 6 | 8 | 6 | 60 | B |
| Giuliano de' Medici | Botticelli | bozza G2 | 6 | 3 | 4 | 6 | 6 | 8 | 5 | 54 | B |
| La Libertà che guida il popolo | Delacroix | bozza G1 | 9 | 6 | 6 | 7 | 4 | 7 | 4 | 61 | B |
| L'isola dei morti | Böcklin | bozza G1 | 6 | 5 | 5 | 8 | 6 | 7 | 5 | 60 | B |
| Donna con bilancia | Vermeer | bozza G2 | 7 | 2 | 3 | 7 | 7 | 8 | 5 | 56 | B (oggi in copertina) |
| Gli ambasciatori | Holbein | ARCHIVIATO | 8 | 4 | 4 | 8 | 5 | 8 | 4 | 59 | B |
| La zattera della Medusa | Géricault | bozza G1 | 9 | 6 | 6 | 7 | 3 | 7 | 3 | 59 | B (contenuto, non arredo) |
| Saturno che divora i suoi figli | Goya | bozza G1 | 9 | 6 | 6 | 9 | 2 | 6 | 3 | 59 | C (contenuto/nicchia dark) |
| Madonna d'Alba | Raffaello | ARCHIVIATO | 6 | 3 | 3 | 5 | 6 | 8 | 5 | 51 | B |
| La Flagellazione | Piero della Francesca | bozza G1 | 7 | 3 | 3 | 6 | 5 | 8 | 4 | 51 | B |
| Cristo come Redentore sofferente | Mantegna | bozza G1 | 5 | 2 | 2 | 5 | 3 | 7 | 3 | 39 | C |
| Ritratto della madre | Whistler | bozza G1 | 7 | 3 | 3 | 6 | 6 | 7 | 4 | 51 | B |
| Le carezze | Khnopff | bozza G1 | 4 | 2 | 2 | 7 | 6 | 7 | 4 | 46 | B (formato 3:1, difficile) |
| Watson e lo squalo | Copley | bozza G2 | 5 | 1 | 2 | 8 | 4 | 6 | 3 | 41 | C |
| Giovanna d'Arco | Bastien-Lepage | bozza G1 | 5 | 2 | 2 | 6 | 5 | 7 | 4 | 44 | C |
| La fiera dei cavalli | Rosa Bonheur | bozza G1 | 5 | 2 | 2 | 5 | 6 | 7 | 4 | 44 | C |
| Sconosciuta | Kramskoj | bozza G1 | 5 | 2 | 2 | 7 | 6 | 7 | 4 | 47 | B |
| Ivan il Terribile e suo figlio | Repin | bozza G1 | 7 | 4 | 4 | 9 | 1 | 5 | 2 | 46 | C (solo contenuto) |
| Pollice verso | Gérôme | bozza G1 | 6 | 2 | 2 | 7 | 3 | 6 | 3 | 41 | C |
| I battellieri del Volga | Repin | bozza G1 | 6 | 2 | 2 | 6 | 3 | 6 | 2 | 39 | C |
| Pietro il Grande interroga lo zarevič | Ge | bozza G1 | 4 | 1 | 1 | 6 | 2 | 6 | 2 | 31 | C |
| Il matrimonio ineguale | Pukirev | bozza G1 | 4 | 1 | 1 | 7 | 2 | 6 | 2 | 33 | C |
| Trojka | Perov | bozza G1 | 3 | 1 | 1 | 6 | 2 | 5 | 2 | 29 | C |
| L'anatomista | von Max | bozza G1 | 3 | 1 | 1 | 7 | 1 | 5 | 1 | 27 | C |
| Le cattive madri | Segantini | bozza G1 | 4 | 1 | 1 | 6 | 2 | 6 | 2 | 31 | C |
| Il Natale dei rimasti | Morbelli | bozza G1 | 3 | 1 | 1 | 5 | 3 | 6 | 2 | 30 | C |
| Dappertutto è vita | Jarošenko | bozza G1 | 3 | 1 | 1 | 6 | 2 | 5 | 2 | 29 | C |
| L'appello | E. Thompson | bozza G1 | 3 | 1 | 1 | 5 | 2 | 5 | 1 | 26 | C |
| L'ultimo sguardo all'Inghilterra | Madox Brown | bozza G1 | 4 | 1 | 1 | 5 | 3 | 6 | 2 | 31 | C |
| Never Morning Wore to Evening… | Langley | bozza G1 | 2 | 1 | 1 | 5 | 2 | 5 | 1 | 24 | C |
| Il dottore | Fildes | ARCHIVIATO | 4 | 1 | 1 | 6 | 2 | 5 | 1 | 29 | C |
| A Hopeless Dawn | Bramley | ARCHIVIATO | 2 | 1 | 1 | 5 | 2 | 5 | 1 | 24 | C |
| L'esecuzione di Lady Jane Grey | Delaroche | ARCHIVIATO | 5 | 2 | 2 | 8 | 1 | 6 | 2 | 37 | C |

Regole: il totale su 100 è la media dei sette punteggi × 10, arrotondata. Tier: **S** ≥ 80 · **A** 62–79 · **B** 45–61 · **C** < 45. Limite: se Arredo ≤ 2 o Vendibilità ≤ 2, l'opera resta in **C** come prodotto fisico, qualunque sia il totale.

**Cosa emerge:** circa il 40% del catalogo è realismo narrativo e drammatico (scuola russa, vittoriana). Funziona molto bene come **contenuto social** ("il segreto dietro…"), ma quasi nessuno lo appende in soggiorno. **Regola:** popolarità e contenuto ≠ redditività. Le opere di Tier C restano come **file digitali o materiale editoriale**, non come prodotti fisici su cui investire.

**Opere mancanti con domanda verificata:** i Girasoli e la Terrazza del caffè di Van Gogh, le Ninfee di Monet, la Nascita di Venere di Botticelli, la Creazione di Adamo di Michelangelo, William Morris (pattern botanici), Hokusai (serie Fuji), Klimt (L'albero della vita). Andrebbero aggiunte prima di molte delle opere di Tier C.

---

## 8. Marketing e advertising

**Nessuna campagna a pagamento finché non sono vere queste condizioni:**
1. almeno 20 prodotti attivi ed evadibili;
2. un ordine di prova end-to-end completato (pagamento → Gelato → consegna);
3. pixel Meta e GA4 installati;
4. almeno 2–4 settimane di dati organici sul tasso di conversione.

Con margini di 11 € sul poster, il CAC massimo sostenibile su un singolo poster è circa 8–10 €: con un primo ordine da poster le ads non sono sostenibili. Diventano sensate con un AOV di almeno 60–70 € (tela, incorniciato, bundle) [S].

---

## 9. KPI (dashboard da avviare quando ci saranno dati)
- **Commerciali:** fatturato, ordini, AOV, conversion rate, margine di contribuzione per ordine (dopo Gelato, spedizione e commissioni).
- **SEO:** impression, click, CTR, posizione media (Search Console), pagine indicizzate.
- **Social:** reach, salvataggi, condivisioni, click al sito (UTM), vendite attribuite.
- **Clienti:** recensioni reali, resi, ristampe per danni, riacquisto.
- **Baseline al 12/12/2026:** tutto a zero (0 ordini, 0 clienti, 0 prodotti pubblicati).

---

## 10. Problemi aperti e prossime attività
Vedi la roadmap in `docs/audit/AUDIT_2026-12-12.md` e il registro modifiche in `docs/CHANGELOG_OPERATIVO.md`.

## 11. Decisioni prese
| Data | Decisione | Motivo | Stato |
|---|---|---|---|
| 2026-12-12 | Formati in base alle proporzioni dell'opera, non 30×40 / 50×70 / 50×100 fissi | Evitare tagli alla composizione | Proposta → da confermare |
| 2026-12-12 | laGALLERIA unico brand, Gallerivm congelato | Lo store reale è laGALLERIA; Gallerivm ha checkout e sicurezza rotti | Proposta → da confermare |
| 2026-12-12 | Nessuna spesa ads prima del go-live verificato | 0 ordini, conversione sconosciuta | Proposta |
| 2026-12-12 | **Go-live (vendite) bloccato finché non c'è la Partita IVA** | L'utente intende aprirla solo dopo 5.000 €. La soglia di 5.000 € vale per il lavoro autonomo occasionale, non per un e-commerce che vende in modo abituale | Bloccante → in attesa del commercialista |

## 12. Punto di pareggio fiscale (forfettario 5%, piano prezzi B)
- Costi fissi a zero vendite: circa 408 €/mese (INPS minimo circa 372 € + Shopify circa 36 €) [S]. Con la riduzione INPS del 35%: circa 278 €/mese.
- Pareggio: **circa 18 ordini/mese** (circa 12 con la riduzione INPS del 35%).
- Da verificare con il commercialista: obbligo di iscrizione INPS commercianti se l'utente ha già un lavoro dipendente; requisiti per l'aliquota al 5%; obblighi di apertura (Registro Imprese/REA, SCIA al Comune per il commercio elettronico).
