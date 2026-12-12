import modello_prezzi as m
from modello_prezzi import *
from strategie import STRAT, ordine
B = STRAT["B Equilibrata"]
def it(k): return (B[k], P[k][1], P[k][2])
SOGLIA = 59.0
out=[]; w=out.append
w("## Piano consigliato — soglia spedizione gratuita 59 €, primo acquisto −10% solo da 59 €, 3+ poster −10%\n")
w("| Ordine tipo | Il cliente paga | F1 Forf. 5% | F2 Forf. 15% | F3 SRL |"); w("|---|---:|---:|---:|---:|")
CASI = [
 ("Digitale", [it("Digitale")], 0),
 ("1 poster 30×40 (+4,90 sped.)", [it("Poster 30x40")], 0),
 ("1 poster 40×50 (+4,90 sped.)", [it("Poster 40x50")], 0),
 ("2 poster 30×40 → sped. gratis", [it("Poster 30x40")]*2, 0),
 ("2 poster 30×40 primo acquisto −10%", [it("Poster 30x40")]*2, 0.10),
 ("3 poster 30×40 −10%", [it("Poster 30x40")]*3, 0.10),
 ("Poster 40×50 + poster 30×40", [it("Poster 40x50"), it("Poster 30x40")], 0),
 ("Tela 40×50", [it("Tela 40x50")], 0),
 ("Tela 40×50 primo acquisto −10%", [it("Tela 40x50")], 0.10),
 ("Cornice 30×40", [it("Cornice 30x40 nero")], 0),
 ("Cornice 40×50", [it("Cornice 40x50 nero")], 0),
 ("Poster 30×40 + tela 40×50", [it("Poster 30x40"), it("Tela 40x50")], 0),
]
for nome, righe, s in CASI:
    r = [ordine(righe, f, s, SOGLIA) for f in FISCO.values()]
    w(f"| {nome} | {r[0]['incasso']:.2f} | " + " | ".join(f"{x['netto']:.2f}" for x in r) + " |")

# simulazione con piano consigliato
MIX = [(0.12,[it("Digitale")],0),(0.16,[it("Poster 30x40")],0),(0.10,[it("Poster 40x50")],0),
       (0.14,[it("Poster 30x40")]*2,0),(0.06,[it("Poster 30x40")]*2,0.10),(0.05,[it("Poster 30x40")]*3,0.10),
       (0.14,[it("Tela 40x50")],0),(0.06,[it("Tela 40x50")],0.10),(0.09,[it("Cornice 30x40 nero")],0),(0.08,[it("Cornice 40x50 nero")],0)]
assert abs(sum(x[0] for x in MIX)-1)<1e-9
INPS_MIN, SHOP = 4460/12, 36.0
def sim(n,f):
    inc=iva=prod=ship=fee=0; pezzi={"Digitale":0,"Poster":0,"Tela":0,"Cornice":0}
    for q,righe,s in MIX:
        k=n*q; merce=sum(p for p,_,_ in righe)*(1-s); sg=sum(x for *_,x in righe)
        sc=SHIP_CLIENTE if (merce<SOGLIA and sg>0) else 0; i=merce+sc
        mol=(1+IVA) if f["tipo"]=="forf" else 1
        inc+=k*i; iva+=k*(i-i/(1+IVA)) if f["tipo"]=="ord" else 0
        prod+=k*sum(c for _,c,_ in righe)*mol; ship+=k*sg*mol; fee+=k*(FEE_PCT*i+FEE_FIX)
        for p,c,_ in righe:
            cat=[P[x][0] for x in P if B[x]==p and P[x][1]==c][0]; pezzi[cat]+=k
    ante=inc-iva-prod-ship-fee-SHOP
    if f["tipo"]=="forf":
        red=inc*f["coeff"]; inps=max(INPS_MIN,red*f["inps"]); tax=inps+max(red-inps,0)*f["t"]
    else: tax=max(ante,0)*f["t"]
    return dict(pezzi=pezzi,inc=inc,iva=iva,prod=prod,ship=ship,fee=fee,ante=ante,tax=tax,net=ante-tax,n=n)
w("\n## Simulazioni mensili — piano consigliato (mix ordini IPOTETICO)\n")
for fn,f in FISCO.items():
    S=[sim(n,f) for n in (50,100,300,500)]
    w(f"\n### {fn}\n"); w("| Voce | 50 ordini | 100 ordini | 300 ordini | 500 ordini |"); w("|---|---:|---:|---:|---:|")
    for c in ["Digitale","Poster","Tela","Cornice"]: w(f"| Pezzi {c} | "+" | ".join(f"{s['pezzi'][c]:.0f}" for s in S)+" |")
    fmt=lambda v:f"{v:,.0f} €".replace(",",".")
    for lab,k in [("Fatturato incassato","inc"),("IVA da versare","iva"),("Produzione Gelato","prod"),("Spedizioni Gelato","ship"),("Commissioni","fee"),("**Utile prima delle imposte** (dopo Shopify 36 €)","ante"),("Imposte e contributi","tax"),("**Utile netto**","net")]:
        w(f"| {lab} | "+" | ".join(fmt(s[k]) for s in S)+" |")
    w("| Netto per ordine | "+" | ".join(f"{s['net']/s['n']:.2f} €" for s in S)+" |")
    w("| AOV | "+" | ".join(f"{s['inc']/s['n']:.2f} €" for s in S)+" |")
    w("| Ricavi annui | "+" | ".join(fmt(s['inc']*12) + (" ⚠️ oltre limite forfettario" if f['tipo']=='forf' and s['inc']*12>85000 else "") for s in S)+" |")
open("piano_finale.md","w").write("\n".join(out)); print("\n".join(out))
