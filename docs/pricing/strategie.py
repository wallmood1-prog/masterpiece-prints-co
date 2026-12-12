from modello_prezzi import *

STRAT = {  # prezzi IVA inclusa / prezzo al pubblico
 "A Competitiva": {"Digitale":6.90,"Poster 30x40":27.90,"Poster 40x50":37.90,"Poster 50x50/60x40":39.90,"Poster 60x80":49.90,
   "Tela 40x50":79.90,"Tela 40x60/50x50":82.90,"Tela 60x75":99.90,"Cornice 30x40 nero":79.90,"Cornice 30x40 legno":82.90,
   "Cornice 40x50 nero":109.90,"Cornice 40x50 legno":114.90,"Cornice 50x50 legno":119.90,"Cornice 60x80 nero":154.90,"Cornice 60x80 legno":159.90},
 "B Equilibrata": {"Digitale":7.90,"Poster 30x40":29.90,"Poster 40x50":39.90,"Poster 50x50/60x40":42.90,"Poster 60x80":54.90,
   "Tela 40x50":89.90,"Tela 40x60/50x50":92.90,"Tela 60x75":109.90,"Cornice 30x40 nero":84.90,"Cornice 30x40 legno":87.90,
   "Cornice 40x50 nero":119.90,"Cornice 40x50 legno":124.90,"Cornice 50x50 legno":129.90,"Cornice 60x80 nero":169.90,"Cornice 60x80 legno":174.90},
 "C Premium": {"Digitale":9.90,"Poster 30x40":34.90,"Poster 40x50":46.90,"Poster 50x50/60x40":49.90,"Poster 60x80":59.90,
   "Tela 40x50":99.90,"Tela 40x60/50x50":104.90,"Tela 60x75":124.90,"Cornice 30x40 nero":94.90,"Cornice 30x40 legno":97.90,
   "Cornice 40x50 nero":134.90,"Cornice 40x50 legno":139.90,"Cornice 50x50 legno":149.90,"Cornice 60x80 nero":189.90,"Cornice 60x80 legno":199.90},
}

def sc(prezzo, ship_g): return SHIP_CLIENTE if (prezzo < SOGLIA_FREE and ship_g > 0) else 0.0

def ordine(righe, f, sconto=0.0, soglia=SOGLIA_FREE):
    """righe: lista di (prezzo, costo, ship_g). Spedizione Gelato prudente = somma per articolo."""
    merce = sum(p for p,_,_ in righe)*(1-sconto)
    shipg = sum(s for *_,s in righe)
    shipc = SHIP_CLIENTE if (merce < soglia and shipg > 0) else 0.0
    costo = sum(c for _,c,_ in righe)
    # riusa conto() con prezzo già scontato
    return conto(merce, costo, shipg, shipc, f)

def main():
  out = []
  w = out.append
  for fn, f in FISCO.items():
    w(f"\n### {fn}\n")
    w("| Prodotto | Costo Gelato | Sped. Gelato | Prezzo A | Netto A | Prezzo B | IVA B | Commiss. B | Utile ante B | Imposte B | **Netto B** | Prezzo C | Netto C | Target |")
    w("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for k,(cat,c,s,t,att) in P.items():
        r = {n: conto(STRAT[n][k], c, s, sc(STRAT[n][k], s), f) for n in STRAT}
        b = r["B Equilibrata"]
        ok = lambda x: "✅" if x >= t-0.005 else "❌"
        w(f"| {k} | {c:.2f} | {s:.2f} | {STRAT['A Competitiva'][k]:.2f} | {r['A Competitiva']['netto']:.2f} {ok(r['A Competitiva']['netto'])} | {STRAT['B Equilibrata'][k]:.2f} | {b['iva']:.2f} | {b['fee']:.2f} | {b['ante']:.2f} | {b['tasse']:.2f} | **{b['netto']:.2f}** {ok(b['netto'])} | {STRAT['C Premium'][k]:.2f} | {r['C Premium']['netto']:.2f} {ok(r['C Premium']['netto'])} | {t:.2f} |")
  open("tabelle_strategie.md","w").write("\n".join(out))
  print("\n".join(out))
  

if __name__ == '__main__':
  main()
