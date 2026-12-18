#!/usr/bin/env python3
"""Controlla interno e copertina di un tascabile KDP in A5 prima del caricamento.

    python3 scripts/controlla_kdp.py <interno.pdf> [<copertina.pdf>] [--carta bianca|crema]

Misura, non corregge. Usa pdfinfo, pdffonts e pdfimages (poppler).

Interno: pagina 148 x 210 mm (o 151,2 x 216,4 con pagine al vivo), da 24 pagine in su e pari,
tutti i font incorporati, immagini ad almeno 300 dpi alla dimensione di stampa, nessuna immagine
a colori, margine interno sufficiente per il numero di pagine (va guardato: lo script ricorda la soglia).
Copertina: larghezza = 2 x 3,2 + 2 x 148 + dorso, altezza 216,4 mm, con il dorso calcolato dalle
pagine dell'interno e dalla carta.

Misure dalla guida KDP (dicembre 2026). Se KDP le cambia, si cambiano qui e in
impaginatore/copertina_kdp.py.
"""
import argparse
import re
import subprocess
import sys

PT = 25.4 / 72
SPESSORE = {"bianca": 0.0572, "crema": 0.0635}
AL_VIVO = 3.2
GUTTER = [(150, 9.6), (300, 12.7), (500, 15.9), (700, 19.1), (828, 22.3)]
TOLLERANZA = 0.5  # mm


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def info(pdf):
    out = run("pdfinfo", pdf)
    pagine = int(re.search(r"Pages:\s+(\d+)", out).group(1))
    w, h = map(float, re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", out).groups())
    return pagine, w * PT, h * PT


def font_non_incorporati(pdf):
    righe = run("pdffonts", pdf).splitlines()[2:]
    return [r.split()[0] for r in righe if r.split() and len(r.split()) >= 5 and r.split()[-5] == "no"]


def immagini(pdf):
    """righe di pdfimages -list: (pagina, colore, x-ppi, y-ppi)"""
    out = []
    for r in run("pdfimages", "-list", pdf).splitlines()[2:]:
        c = r.split()
        if len(c) >= 14 and c[2] in ("image", "smask"):
            if c[2] == "smask":
                continue
            out.append((int(c[0]), c[5], int(c[12]), int(c[13])))
    return out


def vicino(a, b):
    return abs(a - b) <= TOLLERANZA


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("interno")
    ap.add_argument("copertina", nargs="?")
    ap.add_argument("--carta", choices=sorted(SPESSORE), default="bianca")
    a = ap.parse_args()
    errori, avvisi = [], []

    pagine, w, h = info(a.interno)
    print(f"interno: {pagine} pagine, {w:.1f} x {h:.1f} mm")
    if vicino(w, 148) and vicino(h, 210):
        pass
    elif vicino(w, 148 + AL_VIVO) and vicino(h, 210 + 2 * AL_VIVO):
        avvisi.append("interno con pagine al vivo: su KDP va scelto «Bleed» al caricamento")
    else:
        errori.append(f"formato dell'interno {w:.1f} x {h:.1f} mm: per l'A5 serve 148 x 210 (o 151,2 x 216,4 al vivo)")
    if pagine < 24:
        errori.append(f"{pagine} pagine: KDP stampa tascabili da 24 in su")
    if pagine % 2:
        avvisi.append(f"{pagine} pagine, numero dispari: KDP aggiunge una pagina bianca in fondo")
    soglia = next(m for n, m in GUTTER if pagine <= n)
    avvisi.append(f"margine interno minimo per {pagine} pagine: {soglia} mm (kdp-a5.css usa 16 mm)")

    mancanti = font_non_incorporati(a.interno)
    if mancanti:
        errori.append("font non incorporati: " + ", ".join(sorted(set(mancanti))))
    for pag, colore, xppi, yppi in immagini(a.interno):
        if min(xppi, yppi) < 300:
            avvisi.append(f"pagina {pag}: immagine a {min(xppi, yppi)} dpi (sotto i 300 si vede sgranata)")
        if colore not in ("gray", "icc", "index"):
            if colore == "rgb" or colore == "cmyk":
                avvisi.append(f"pagina {pag}: immagine {colore}: KDP la stampa in grigio, ma controlla il contrasto")

    if a.copertina:
        dorso = pagine * SPESSORE[a.carta]
        cw_attesa = 2 * AL_VIVO + 2 * 148 + dorso
        ch_attesa = 2 * AL_VIVO + 210
        cp, cw, ch = info(a.copertina)
        print(f"copertina: {cw:.1f} x {ch:.1f} mm; attesa {cw_attesa:.1f} x {ch_attesa:.1f} mm "
              f"(dorso {dorso:.2f} mm, carta {a.carta})")
        if cp != 1:
            errori.append(f"la copertina ha {cp} pagine: deve essere una sola")
        if not (vicino(cw, cw_attesa) and vicino(ch, ch_attesa)):
            errori.append("la copertina non corrisponde al dorso dell'interno: rifalla con copertina_kdp.py "
                          "dopo l'ultima modifica all'interno")
        for pag, colore, xppi, yppi in immagini(a.copertina):
            if min(xppi, yppi) < 300:
                avvisi.append(f"copertina: immagine a {min(xppi, yppi)} dpi")
        if pagine < 80:
            avvisi.append("sotto le 80 pagine KDP non stampa testo sul dorso")

    for x in avvisi:
        print("  avviso:", x)
    for x in errori:
        print("  ERRORE:", x)
    print("esito:", "da correggere" if errori else "nessun errore misurabile (il resto si guarda: margini, tagli, rimandi)")
    sys.exit(1 if errori else 0)


if __name__ == "__main__":
    main()
