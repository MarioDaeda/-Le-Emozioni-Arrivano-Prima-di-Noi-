#!/usr/bin/env python3
"""Prepara il copione dell'audiolibro dai capitoli in Markdown.

Uso:  python3 audiolibro/prepara_testo.py
Esce: audiolibro/copione.json      (letto dal notebook Colab)
      audiolibro/testo/NN_*.txt    (lo stesso testo, da rileggere a occhio)

Che cosa fa:
- toglie il Markdown (titoli, grassetti, citazioni, elenchi, tabelle);
- applica audiolibro/lessico.tsv (sigle, codici, nomi di file, formule);
- scrive in lettere numeri, orari, percentuali, decimali e intervalli;
- divide ogni capitolo in paragrafi e ogni paragrafo in blocchi di frasi
  di al massimo MAX_CHARS caratteri, senza spezzare una frase.
Alla fine controlla che nel copione non restino cifre o simboli non letti.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAP = ROOT / "capitoli"
OUT = ROOT / "audiolibro"
MAX_CHARS = 280

FILES = (["PREFAZIONE_METODOLOGICA.md"]
         + sorted(p.name for p in CAP.glob("CAPITOLO_0[1-9]_*.md"))
         + ["EPILOGO_E_TOOLKIT_OPERATIVO.md"])

# ---------------------------------------------------------------- numeri in lettere
_U = ["zero", "uno", "due", "tre", "quattro", "cinque", "sei", "sette", "otto", "nove",
      "dieci", "undici", "dodici", "tredici", "quattordici", "quindici", "sedici",
      "diciassette", "diciotto", "diciannove"]
_D = ["", "", "venti", "trenta", "quaranta", "cinquanta", "sessanta", "settanta",
      "ottanta", "novanta"]


def _sotto_cento(n):
    if n < 20:
        return _U[n]
    d, u = divmod(n, 10)
    base = _D[d]
    if u in (1, 8):          # ventuno, ventotto
        base = base[:-1]
    return base + ("" if u == 0 else ("tré" if u == 3 else _U[u]))


def _sotto_mille(n):
    c, r = divmod(n, 100)
    s = "" if c == 0 else ("cento" if c == 1 else _U[c] + "cento")
    if r == 0:
        return s or "zero"
    rr = _sotto_cento(r)
    if c and rr.startswith("o"):   # centotto, centottanta
        s = s[:-1]
    return s + rr


def numero(n):
    """Numero intero in lettere, ortografia italiana (ventitré, centottanta, duemila)."""
    if n < 0:
        return "meno " + numero(-n)
    if n < 1000:
        return _sotto_mille(n)
    if n < 1_000_000:
        m, r = divmod(n, 1000)
        s = "mille" if m == 1 else _sotto_mille(m) + "mila"
        return s + ("" if r == 0 else _sotto_mille(r))
    mi, r = divmod(n, 1_000_000)
    s = "un milione" if mi == 1 else numero(mi) + " milioni"
    return s + ("" if r == 0 else " " + numero(r))


def orario(h, m):
    hh = "mezzanotte" if h == 0 else ("l'una" if h == 1 else numero(h))
    if m == 0:
        return hh
    return f"{hh} e {numero(m)}"


def decimale(intera, frac):
    frac_s = " ".join(numero(int(c)) for c in frac) if frac.startswith("0") else numero(int(frac))
    return f"{numero(int(intera))} virgola {frac_s}"


def normalizza_numeri(t):
    t = t.replace("−", "-")
    # segno meno davanti a un numero (-14.250)
    t = re.sub(r"(?<![\w])-(\d{1,3}(?:\.\d{3})+|\d+)(?![\d,])",
               lambda m: "meno " + numero(int(m[1].replace(".", ""))), t)
    # orari 18:47, 07:22, 9:34
    t = re.sub(r"\b([01]?\d|2[0-3]):([0-5]\d)\b", lambda m: orario(int(m[1]), int(m[2])), t)
    # importi con i centesimi (12.740,22 euro)
    t = re.sub(r"(\d{1,3}(?:\.\d{3})+|\d+),(\d{2}) euro\b",
               lambda m: f"{numero(int(m[1].replace('.', '')))} euro e {numero(int(m[2]))}", t)
    # percentuali e decimali (5,85%  95,1%)
    t = re.sub(r"(\d{1,3}(?:\.\d{3})+|\d+),(\d+)",
               lambda m: decimale(m[1].replace(".", ""), m[2]), t)
    # migliaia con il punto (140.000)
    t = re.sub(r"\b\d{1,3}(?:\.\d{3})+\b", lambda m: numero(int(m[0].replace(".", ""))), t)
    # intervalli 3–4, 90–150, 0–30
    t = re.sub(r"\b(\d+)\s?[–-]\s?(\d+)\b",
               lambda m: f"da {numero(int(m[1]))} a {numero(int(m[2]))}", t)
    # l'8 -> l'otto, l'11 -> l'undici
    t = re.sub(r"\b(\d+)\b", lambda m: numero(int(m[1])), t)
    t = t.replace("%", " per cento")
    t = re.sub(r"\balle mezzanotte\b", "a mezzanotte", t)
    # «da uno virgola ...»: piccole pulizie
    t = re.sub(r"\buno (euro|ora|giorno|metri)\b", r"un \1", t)
    return t


# ---------------------------------------------------------------- lessico
def carica_lessico():
    voci = []
    for riga in (OUT / "lessico.tsv").read_text(encoding="utf-8").splitlines():
        if not riga.strip() or riga.startswith("#"):
            continue
        da, a = riga.split("\t", 1)
        if da.startswith("re:"):
            voci.append((re.compile(da[3:]), a))
        else:
            pre = r"(?<!\w)" if da[0].isalnum() else ""
            post = r"(?!\w)" if da[-1].isalnum() else ""
            voci.append((re.compile(pre + re.escape(da) + post), a.replace("\\", "\\\\")))
    return voci


LESSICO = carica_lessico()


def applica_lessico(t):
    for rx, a in LESSICO:
        t = rx.sub(a, t)
    return t


# ---------------------------------------------------------------- Markdown -> testo parlato
def pulisci_inline(t):
    t = t.replace("\\[", "[").replace("\\]", "]")
    t = re.sub(r"`([^`]*)`", r"\1", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", t)
    t = re.sub(r"(?<!\w)_([^_]+)_(?!\w)", r"\1", t)
    t = t.replace("*", "")
    t = applica_lessico(t)
    t = t.replace(" → ", ". ").replace("→", ", ")
    t = t.replace(" — ", ", ").replace("—", ", ").replace(" – ", ", ")
    t = t.replace(" · ", ", ").replace("×", "per").replace("=", "uguale")
    t = t.replace("&", "e").replace(" / ", " o ")
    t = normalizza_numeri(t)
    # parole tutte maiuscole di cartelli e schermate: in minuscolo (le sigle sono già nel lessico)
    t = re.sub(r"\b([A-ZÀÈÉÌÒÙ]{3,})\b", lambda m: m[1].lower(), t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"\s+([,.;:!?»)])", r"\1", t)
    t = re.sub(r",\s*,", ",", t)
    t = re.sub(r"\(\s*", "(", t)
    t = re.sub(r"^[,;:.\s]+", "", t)
    return t[:1].upper() + t[1:]


def chiudi(frase):
    frase = frase.rstrip()
    if frase and frase[-1] not in ".!?»:;)":
        frase += "."
    return frase


def tabella_in_frasi(righe):
    celle = [[c.strip() for c in r.strip().strip("|").split("|")] for r in righe]
    intest = [pulisci_inline(c) for c in celle[0]]
    out = []
    for r in celle[2:]:
        r = [pulisci_inline(c) for c in r]
        parti = [f"Capitolo {r[0].lower()}"] + [f"{h}: {v}" for h, v in zip(intest[1:], r[1:])]
        out.append(" ".join(chiudi(p) for p in parti))
    return out


def capitolo_in_paragrafi(md):
    """Restituisce una lista di (tipo, testo): tipo è 'titolo', 'sezione' o 'par'."""
    md = unicodedata.normalize("NFC", md.lstrip("﻿"))
    righe = md.splitlines()
    out, buf, tab = [], [], []

    def flush():
        if buf:
            testo = pulisci_inline(" ".join(buf))
            if testo:
                out.append(("par", chiudi(testo)))
            buf.clear()

    for r in righe:
        s = r.strip()
        if s.startswith("|"):
            flush()
            tab.append(s)
            continue
        if tab:
            out.extend(("par", f) for f in tabella_in_frasi(tab))
            tab = []
        if not s or set(s) <= set("-*_ "):
            flush()
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            liv, tit = len(m[1]), pulisci_inline(m[2].replace(" — ", ". "))
            tit = re.sub(r"^Capitolo (\w+), ", r"Capitolo \1. ", tit)
            tit = re.sub(r"^(\w+)\. ", r"\1. ", tit)
            tit = tit[:1].upper() + tit[1:]
            out.append(("titolo" if liv == 1 else "sezione", chiudi(tit)))
            continue
        s = re.sub(r"^>\s?", "", s)
        lst = re.match(r"^(?:[*-]|(\d+)\.)\s+(.*)$", s)
        if lst:
            flush()
            num = f"{numero(int(lst[1])).capitalize()}. " if lst[1] else ""
            testo = pulisci_inline(lst[2])
            if testo:
                out.append(("par", chiudi(num + testo)))
            continue
        # righe di schermate e cartelli (citazioni brevi una sotto l'altra): una frase per riga
        if r.lstrip().startswith(">") and len(s) < 160:
            flush()
            testo = pulisci_inline(s)
            if testo:
                out.append(("par", chiudi(testo)))
            continue
        buf.append(s)
    flush()
    if tab:
        out.extend(("par", f) for f in tabella_in_frasi(tab))
    return out


# ---------------------------------------------------------------- divisione in blocchi
_FRASE = re.compile(r"(?<=[.!?…])(?:»)?\s+(?=[«A-ZÀÈÉÌÒÙ\"(])")


def frasi(par):
    # non spezzare dopo abbreviazioni e iniziali
    pezzi, cur = [], ""
    for p in re.split(r"(?<=[.!?…»])\s+", par):
        cur = (cur + " " + p).strip() if cur else p
        if re.search(r"\b(?:ing|dott|sig|pag|cap|art|cfr|ecc|[A-Z])\.$", cur, re.I) and len(cur) < 400:
            continue
        pezzi.append(cur)
        cur = ""
    if cur:
        pezzi.append(cur)
    return pezzi


def blocchi(par, max_chars=MAX_CHARS):
    out, cur = [], ""
    for f in frasi(par):
        if len(f) > max_chars:                       # frase lunga: taglio su ; : o ,
            if cur:
                out.append(cur)
                cur = ""
            parti, acc = re.split(r"(?<=[;:,])\s+", f), ""
            for p in parti:
                if acc and len(acc) + 1 + len(p) > max_chars:
                    out.append(acc)
                    acc = p
                else:
                    acc = (acc + " " + p).strip()
            if acc:
                out.append(acc)
            continue
        if cur and len(cur) + 1 + len(f) > max_chars:
            out.append(cur)
            cur = f
        else:
            cur = (cur + " " + f).strip()
    if cur:
        out.append(cur)
    return out


def slug(nome):
    return re.sub(r"\.md$", "", nome).lower()


def main():
    copione = {"titolo": "Il tuo corpo ha ragione, tu no",
               "sottotitolo": "Perché in azienda reagiamo prima di pensare, e come fermarsi in tempo",
               "max_chars": MAX_CHARS, "capitoli": []}
    (OUT / "testo").mkdir(exist_ok=True)
    problemi = []
    for i, nome in enumerate(FILES):
        pars = capitolo_in_paragrafi((CAP / nome).read_text(encoding="utf-8"))
        if i == 0:   # frontespizio: titolo e sottotitolo del libro, poi la prefazione
            assert pars[0][1].startswith("Il tuo corpo ha ragione"), pars[0]
            pars = ([("titolo", "Il tuo corpo ha ragione, tu no."),
                     ("sezione", copione["sottotitolo"] + ".")]
                    + [("titolo" if t == "sezione" and k == 2 else t, x)
                       for k, (t, x) in enumerate(pars) if k >= 2])
        titolo = next(x for t, x in pars if t == "titolo").rstrip(".")
        if i == 0:
            titolo = next(x for t, x in pars[2:] if t == "titolo").rstrip(".")
        cap = {"id": f"{i:02d}", "file": nome, "titolo": titolo, "paragrafi": []}
        for tipo, testo in pars:
            cap["paragrafi"].append({"tipo": tipo, "blocchi": blocchi(testo)})
            for b in blocchi(testo):
                resto = re.findall(r"[0-9#@%€$£×=<>\[\]{}|\\/_`~^→Ø°]", b)
                if resto:
                    problemi.append((nome, "".join(sorted(set(resto))), b[:120]))
        copione["capitoli"].append(cap)
        with open(OUT / "testo" / f"{i:02d}_{slug(nome)}.txt", "w", encoding="utf-8") as fh:
            for p in cap["paragrafi"]:
                fh.write(("\n### " if p["tipo"] != "par" else "") + " ".join(p["blocchi"]) + "\n\n")
    (OUT / "copione.json").write_text(json.dumps(copione, ensure_ascii=False, indent=1), encoding="utf-8")

    nb = sum(len(p["blocchi"]) for c in copione["capitoli"] for p in c["paragrafi"])
    nc = sum(len(b) for c in copione["capitoli"] for p in c["paragrafi"] for b in p["blocchi"])
    nw = sum(len(b.split()) for c in copione["capitoli"] for p in c["paragrafi"] for b in p["blocchi"])
    print(f"capitoli={len(copione['capitoli'])} blocchi={nb} caratteri={nc} parole={nw} "
          f"durata stimata={nw / 150 / 60:.1f} h a 150 parole/min")
    for c in copione["capitoli"]:
        print(f"  {c['id']} {c['titolo'][:70]}")
    if problemi:
        print(f"\nATTENZIONE: {len(problemi)} blocchi con cifre o simboli non letti:")
        for p in problemi[:40]:
            print("  ", p)
        sys.exit(1)
    print("controllo: nessuna cifra o simbolo non letto")


if __name__ == "__main__":
    main()
