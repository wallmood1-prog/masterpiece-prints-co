from modello_prezzi import *
from strategie import STRAT, ordine
B = STRAT["B Equilibrata"]
def it(k): return (B[k], P[k][1], P[k][2])
INPS_MIN_MESE = 4460/12   # minimale INPS commercianti ~4.460 €/anno (valore 2025 indicativo, da confermare)
SHOPIFY_MESE = 36.0       # ipotesi: sostituire con importo in fattura Shopify
out=[]; w=out.append

# ---------- PROMOZIONI ----------
PROMO = [
 ("Poster 30x40 singolo, prezzo pieno", [it("Poster 30x40")], 0.0),
 ("Primo acquisto -10%: poster 30x40", [it("Poster 30x40")], 0.10),
 ("Primo acquisto -10%: tela 40x50", [it("Tela 40x50")], 0.10),
 ("Primo acquisto -10%: cornice 30x40", [it("Cornice 30x40 nero")], 0.10),
 ("Bundle 2 poster 30x40 -15%", [it("Poster 30x40")]*2, 0.15),
 ("Bundle 3 poster 30x40 -20%", [it("Poster 30x40")]*3, 0.20),
 ("Bundle 2 poster 40x50 -15%", [it("Poster 40x50")]*2, 0.15),
 ("Trittico 3 poster 40x50 -20%", [it("Poster 40x50")]*3, 0.20),
 ("Poster 30x40 + tela 40x50 (-10% sul totale)", [it("Poster 30x40"), it("Tela 40x50")], 0.10),
 ("Promo temporanea -20%: tela 40x50", [it("Tela 40x50")], 0.20),
 ("Promo temporanea -20%: cornice 40x50", [it("Cornice 40x50 nero")], 0.20),
 ("Promo temporanea -20%: poster 30x40", [it("Poster 30x40")], 0.20),
]
w("## Promozioni — guadagno netto per ORDINE (strategia B, spedizione 4,90 € / gratis da 49 €; spedizione Gelato prudente = somma per articolo)\n")
w("| Promozione | Il cliente paga | " + " | ".join(FISCO) + " |"); w("|---|---:|" + "---:|"*len(FISCO))
for nome, righe, s in PROMO:
    r = {fn: ordine(righe, f, s) for fn, f in FISCO.items()}
    paga = list(r.values())[0]["incasso"]
    w(f"| {nome} | {paga:.2f} | " + " | ".join(f"{x['netto']:.2f}" for x in r.values()) + " |")

# upgrade digitale -> poster: chi compra il digitale riceve 7,90 € di credito sul poster entro 30 giorni
w("\n**Upgrade digitale → poster (credito 7,90 € sul poster 30×40):**\n")
w("| Scenario | " + " | ".join(FISCO) + " |"); w("|---|" + "---:|"*len(FISCO))
for fn,f in FISCO.items(): pass
row = []
for fn,f in FISCO.items():
    d = conto(B["Digitale"],0,0,0,f)["netto"]
    p = conto(B["Poster 30x40"]-7.90, 8.45, 6.16, SHIP_CLIENTE, f)["netto"]
    row.append(f"{d+p:.2f} (digitale {d:.2f} + poster {p:.2f})")
w("| Digitale 7,90 + poster 30×40 a 22,00 + sped. | " + " | ".join(row) + " |")

# soglia spedizione gratuita
w("\n## Soglia spedizione gratuita — netto per ordine, regime F2 Forfettario 15%\n")
w("| Ordine | Soglia 49 € | Soglia 59 € | Soglia 69 € |"); w("|---|---:|---:|---:|")
f2 = FISCO["F2 Forfettario 15%"]
for nome, righe, s in [("1 poster 30x40",[it("Poster 30x40")],0),("1 poster 40x50",[it("Poster 40x50")],0),
                       ("2 poster 30x40 -15%",[it("Poster 30x40")]*2,0.15),("2 poster 30x40 pieno",[it("Poster 30x40")]*2,0),
                       ("1 poster 40x50 + 1 poster 30x40",[it("Poster 40x50"),it("Poster 30x40")],0)]:
    w(f"| {nome} | " + " | ".join(f"{ordine(righe,f2,s,soglia)['netto']:.2f}" for soglia in (49,59,69)) + " |")

# ---------- SIMULAZIONI ----------
# Mix ordini IPOTETICO per 100 ordini (da sostituire con dati reali dopo il lancio)
MIX = [ # (quota, descrizione, righe, sconto)
 (0.12, "Solo digitale", [it("Digitale")], 0.0),
 (0.18, "Poster 30x40 singolo", [it("Poster 30x40")], 0.0),
 (0.12, "Poster 40x50 singolo", [it("Poster 40x50")], 0.0),
 (0.18, "Bundle 2 poster 30x40 -15%", [it("Poster 30x40")]*2, 0.15),
 (0.05, "Bundle 3 poster 30x40 -20%", [it("Poster 30x40")]*3, 0.20),
 (0.20, "Tela 40x50", [it("Tela 40x50")], 0.0),
 (0.09, "Cornice 30x40 nero", [it("Cornice 30x40 nero")], 0.0),
 (0.06, "Cornice 40x50 nero", [it("Cornice 40x50 nero")], 0.0),
]
QUOTA_PRIMO_ACQ = 0.30  # 30% degli ordini singoli usa il -10% primo acquisto
assert abs(sum(m[0] for m in MIX)-1)<1e-9

def simula(n_ordini, fn, f):
    tot = dict(ordini=n_ordini, pezzi={}, incasso=0, iva=0, prod=0, ship=0, fee=0)
    for q, nome, righe, s in MIX:
        n = n_ordini*q
        cat = P[[k for k in P if B[k]==righe[0][0] and P[k][1]==righe[0][1]][0]][0]
        tot["pezzi"][cat] = tot["pezzi"].get(cat,0) + n*len(righe)
        for sconto, peso in ((s,1.0),) if s>0 else ((0.10,QUOTA_PRIMO_ACQ),(0.0,1-QUOTA_PRIMO_ACQ)):
            merce = sum(p for p,_,_ in righe)*(1-sconto); shipg=sum(x for *_,x in righe)
            shipc = SHIP_CLIENTE if (merce<SOGLIA_FREE and shipg>0) else 0
            inc = merce+shipc; m = n*peso
            molt = (1+IVA) if f["tipo"]=="forf" else 1
            tot["incasso"] += m*inc
            tot["iva"] += m*(inc - inc/(1+IVA)) if f["tipo"]=="ord" else 0
            tot["prod"] += m*sum(c for _,c,_ in righe)*molt
            tot["ship"] += m*shipg*molt
            tot["fee"] += m*(FEE_PCT*inc+FEE_FIX)
    fissi = SHOPIFY_MESE
    ante = tot["incasso"]-tot["iva"]-tot["prod"]-tot["ship"]-tot["fee"]-fissi
    if f["tipo"]=="forf":
        reddito = tot["incasso"]*f["coeff"]
        inps = max(INPS_MIN_MESE, reddito*f["inps"])
        imposte = inps + max(reddito-inps,0)*f["t"]
    else:
        imposte = max(ante,0)*f["t"]
    tot.update(fissi=fissi, ante=ante, imposte=imposte, netto=ante-imposte)
    return tot

w("\n## Simulazioni mensili (strategia B, mix ordini IPOTETICO)\n")
w("Mix: 12% solo digitale · 18% poster 30×40 · 12% poster 40×50 · 18% bundle 2 poster −15% · 5% bundle 3 poster −20% · 20% tela 40×50 · 9% cornice 30×40 · 6% cornice 40×50. Il 30% degli ordini singoli usa il −10% del primo acquisto. Costo fisso: Shopify 36 €/mese (ipotesi). Forfettario: INPS minimo circa 372 €/mese anche a zero vendite.\n")
for fn,f in FISCO.items():
    w(f"\n### {fn}\n")
    w("| Voce | 50 ordini | 100 ordini | 300 ordini | 500 ordini |"); w("|---|---:|---:|---:|---:|")
    S=[simula(n,fn,f) for n in (50,100,300,500)]
    cats = ["Digitale","Poster","Tela","Cornice"]
    for c in cats: w(f"| Pezzi {c} | " + " | ".join(f"{s['pezzi'].get(c,0):.0f}" for s in S) + " |")
    for lab,k in [("Fatturato (incassato, IVA incl.)","incasso"),("IVA da versare","iva"),("Produzione Gelato","prod"),("Spedizioni Gelato","ship"),("Commissioni pagamento","fee"),("Costi fissi (Shopify)","fissi"),("**Utile prima delle imposte**","ante"),("Imposte e contributi stimati","imposte"),("**Utile netto finale**","netto")]:
        w(f"| {lab} | " + " | ".join(f"{s[k]:,.0f} €".replace(",",".") for s in S) + " |")
    w(f"| Netto medio per ordine | " + " | ".join(f"{s['netto']/s['ordini']:.2f} €" for s in S) + " |")
    w(f"| Valore medio ordine (AOV) | " + " | ".join(f"{s['incasso']/s['ordini']:.2f} €" for s in S) + " |")
open("promo_simulazioni.md","w").write("\n".join(out)); print("\n".join(out))
