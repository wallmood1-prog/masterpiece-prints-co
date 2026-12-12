"""Modello prezzi e margini laGALLERIA. Riproducibile: modifica i PARAMETRI e rilancia.
Fonti: costi Gelato = unitCost sincronizzati su Shopify (8-9/12/2026);
spedizione Gelato IT = profili di spedizione creati dall'app Gelato (zona UE incl. IT);
commissioni = Shopify Payments piano Basic 1,9% + 0,25 EUR (blog ufficiale Shopify Italia)."""
import math

# ---------------- PARAMETRI ----------------
IVA = 0.22
FEE_PCT, FEE_FIX = 0.019, 0.25
FISCO = {
    # Forfettario: imposte+INPS su ricavi*coeff. Coeff. 40% (ATECO 47.91.10, commercio via internet).
    # INPS commercianti ~24% (valore 2025 approssimato, da confermare). Costi non deducibili; IVA sugli acquisti indetraibile.
    "F1 Forfettario 5% (startup)": dict(tipo="forf", t=0.05, coeff=0.40, inps=0.24),
    "F2 Forfettario 15%":          dict(tipo="forf", t=0.15, coeff=0.40, inps=0.24),
    # Ordinario SRL: IRES 24% + IRAP 3,9% approssimata sull'utile (la base IRAP reale è diversa).
    "F3 Ordinario SRL (~27,9%)":   dict(tipo="ord", t=0.279),
}
SHIP_CLIENTE, SOGLIA_FREE = 4.90, 49.0

# prodotto: (categoria, costo Gelato, spedizione Gelato IT, target netto, prezzo attuale)
P = {
 "Digitale":                 ("Digitale", 0.00, 0.00, 4.90, 4.90),
 "Poster 30x40":             ("Poster", 8.45, 6.16, 12.0, 23.90),
 "Poster 40x50":             ("Poster", 17.03, 7.04, 12.0, 33.90),
 "Poster 50x50/60x40":       ("Poster", 18.13, 7.04, 12.0, 35.90),
 "Poster 60x80":             ("Poster", 22.49, 7.04, 12.0, 40.90),
 "Tela 40x50":               ("Tela", 24.69, 18.43, 20.0, 62.90),
 "Tela 40x60/50x50":         ("Tela", 25.69, 18.43, 20.0, 63.90),
 "Tela 60x75":               ("Tela", 34.35, 22.19, 20.0, 74.90),
 "Cornice 30x40 nero":       ("Cornice", 32.46, 7.62, 20.0, 71.90),
 "Cornice 30x40 legno":      ("Cornice", 34.15, 7.62, 20.0, 73.90),
 "Cornice 40x50 nero":       ("Cornice", 45.07, 18.43, 20.0, 87.90),
 "Cornice 40x50 legno":      ("Cornice", 47.80, 18.43, 20.0, 90.90),
 "Cornice 50x50 legno":      ("Cornice", 53.89, 18.43, 20.0, 98.90),
 "Cornice 60x80 nero":       ("Cornice", 76.40, 22.19, 20.0, 126.90),
 "Cornice 60x80 legno":      ("Cornice", 81.56, 22.19, 20.0, 132.90),
}

def conto(prezzo, costo, ship_g, ship_c, f, sconto=0.0):
    """Conto economico di un ordine a 1 articolo. prezzo e ship_c sono IVA inclusa (lato cliente)."""
    incasso = prezzo*(1-sconto) + ship_c
    fee = FEE_PCT*incasso + FEE_FIX if incasso > 0 else 0
    if f["tipo"] == "ord":
        iva = incasso - incasso/(1+IVA)
        costi = costo + ship_g                   # IVA acquisti detraibile
        ante = incasso - iva - costi - fee
        tasse = max(ante, 0)*f["t"]
    else:
        iva = 0.0                                # forfettario: niente IVA in fattura
        costi = (costo + ship_g)*(1+IVA)         # IVA su acquisti indetraibile (anche in reverse charge)
        ante = incasso - costi - fee
        reddito = incasso*f["coeff"]
        tasse = reddito*f["inps"] + reddito*(1-f["inps"])*f["t"]
    return dict(incasso=incasso, iva=iva, costi=costi, fee=fee, ante=ante, tasse=tasse, netto=ante-tasse)

def prezzo_minimo(costo, ship_g, target, f):
    """Prezzo minimo (finale .90) per raggiungere il netto target, con regola spedizione 4,90 € / gratis da 49 €."""
    p = 0.90
    while p < 1000:
        sc = SHIP_CLIENTE if (0 < p < SOGLIA_FREE and ship_g > 0) else 0.0
        if conto(p, costo, ship_g, sc, f)["netto"] >= target: return p
        p = round(p + 1.0, 2)
    return None

def psicologico(x):  # arrotonda al prezzo .90 superiore
    return math.floor(x) + 0.90 if x - math.floor(x) <= 0.90 else math.floor(x) + 1.90

if __name__ == "__main__":
    for nome, f in FISCO.items():
        print(f"\n=== {nome} — prezzo minimo per il target netto ===")
        for k, (cat, c, s, t, att) in P.items():
            pm = prezzo_minimo(c, s, t, f)
            sc = SHIP_CLIENTE if (att < SOGLIA_FREE and s > 0) else 0
            r = conto(att, c, s, sc, f)
            print(f"{k:22s} target {t:5.2f} | min {pm:7.2f} | attuale {att:6.2f} -> netto {r['netto']:6.2f}")
