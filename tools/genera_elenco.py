#!/usr/bin/env python3
"""Genera MDPR08.1.A - Elenco Informazioni documentate a partire dai file del repository.

Per ogni documento legge codice e titolo dal nome del file e l'ultima riga
compilata della tabella «Revisioni» (Rev., Data, Redatto, Approvato).
Uso: python tools/genera_elenco.py   (dalla radice del repository)
Gira anche in automatico nella pipeline prima della pubblicazione del sito.
"""
import csv
import html
import re
from datetime import date
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
OUT = DOCS / "7.5_INFORMAZIONI DOCUMENTATE" / "MDPR08.1.A - Elenco Informazioni documentate.md"
ESTERNI = Path(__file__).resolve().parent / "esterni.csv"
SKIP_DIRS = {"stylesheets", "logokit vectorlab", "media"}
EXT_OK = {".md", ".pptx", ".xlsx", ".xlsm", ".drawio", ".pdf"}
TIPI = [("SOA", "Dichiarazione di applicabilità"), ("REG", "Regolamento"), ("ALPO", "Allegato"),
        ("ALPR", "Allegato"), ("MDPO", "Modulo"), ("MDPR", "Modulo"), ("PO", "Politica"), ("PR", "Procedura")]
CODE_RE = re.compile(r"^((?:SOA|REG\d+|ALP[OR][\d.]+[A-Z](?:\.\d+)?|MDP[OR][\d.]+[A-Z]?|PO\d+|PR\d+(?:\.\d+)*))\s*[-–]?\s*(.*)$")


def tipo(code):
    for pref, nome in TIPI:
        if code.startswith(pref):
            return nome
    return "Altro"


def cella_esterno(r, k):
    """Cella della tabella dei documenti esterni. La cella «Dove si conserva» diventa
    un link cliccabile se la colonna «link» di esterni.csv ha un URL https://."""
    testo = html.escape((r.get(k) or "").strip())
    url = (r.get("link") or "").strip()
    if k != "dove" or not url:
        return testo
    if not url.startswith("https://"):
        print(f"AVVISO: link ignorato per «{r.get('riferimento')}» (serve un URL https://): {url}")
        return testo
    return f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener">{testo}</a>'


def clean(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).replace("*", "")
    return re.sub(r"\s+", " ", s).strip()


def ultima_revisione(text):
    """Restituisce (rev, data, redatto, approvato) dell'ultima riga compilata della tabella revisioni."""
    head = text[:15000]
    rows = []
    # tabelle markdown
    for line in head.splitlines():
        if line.strip().startswith("|"):
            cells = [clean(c) for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    # tabelle html
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", head, flags=re.S):
        rows.append([clean(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, flags=re.S)])
    best = None
    for cells in rows:
        cells = [c for c in cells if c != ""]
        if len(cells) >= 3 and re.fullmatch(r"\d{1,2}(\.\d+)?", cells[0]) and re.fullmatch(r"\d{2}/\d{2}/\d{4}", cells[1]):
            redatto = cells[-2] if len(cells) >= 5 else ""
            approvato = cells[-1] if len(cells) >= 5 else ""
            if approvato.lower() in ("interno", "pubblico", "riservato"):
                redatto, approvato = cells[-3], cells[-2]
            best = (cells[0], cells[1], redatto, approvato)
    return best


def main():
    voci = {}
    senza_codice = []  # file pubblicati senza codice: non entrano nell'elenco, vanno segnalati
    for f in sorted(DOCS.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in EXT_OK or f.name == "index.md":
            continue
        if any(p in SKIP_DIRS for p in f.relative_to(DOCS).parts) or f.name.startswith("STATO-"):
            continue
        stem = f.stem
        m = CODE_RE.match(stem)
        if not m:
            senza_codice.append(f.relative_to(DOCS).as_posix())
            continue
        code, title = m.group(1).rstrip("."), m.group(2)
        title = re.sub(r"-?Rev \d+\.\d+$", "", title).strip(" -")
        cartella = f.relative_to(DOCS).parent.as_posix()
        registrazione = cartella.startswith("B_REGISTRAZIONI")
        key = (cartella, stem)
        v = voci.setdefault(key, {"code": code, "title": title, "cartella": cartella, "formati": set(),
                                   "rev": None, "registrazione": registrazione, "md": None})
        v["formati"].add(f.suffix.lower().lstrip("."))
        if f.suffix.lower() == ".md":
            v["md"] = f
            # L'elenco stesso è incluso (7.5.3: tutte le informazioni documentate), ma viene
            # rigenerato a ogni esecuzione e non ha una tabella «Revisioni»: resta «n.d.».
            if f != OUT:
                v["rev"] = ultima_revisione(f.read_text(encoding="utf-8", errors="replace"))

    def riga(v):
        rev, data, redatto, approvato = v["rev"] or ("n.d.", "", "", "")
        link = ""
        if v["md"] is not None:
            rel = Path("../../") / v["md"].relative_to(DOCS)
            link = "<a href=\"" + html.escape(rel.with_suffix("").as_posix() + "/") + "\">" + html.escape(v["code"]) + "</a>"
        else:
            link = html.escape(v["code"])
        return (f"<tr><td>{tipo(v['code'])}</td><td>{link}</td><td>{html.escape(v['title'])}</td>"
                f"<td>{html.escape(rev)}</td><td>{html.escape(data)}</td><td>{html.escape(redatto)}</td>"
                f"<td>{html.escape(approvato)}</td><td>{html.escape(', '.join(sorted(v['formati'])))}</td>"
                f"<td>{html.escape(v['cartella'])}</td></tr>")

    ordine = lambda v: (v["cartella"], v["code"])
    docs = sorted((v for v in voci.values() if not v["registrazione"]), key=ordine)
    regs = sorted((v for v in voci.values() if v["registrazione"]), key=ordine)
    head = ("<table>\n<tr><th>Tipo</th><th>Codice</th><th>Titolo</th><th>Rev.</th><th>Data rev.</th>"
            "<th>Redatto</th><th>Approvato</th><th>Formato</th><th>Cartella</th></tr>\n")
    out = [
        "# MDPR08.1.A - Elenco Informazioni documentate",
        "",
        "Elenco generato automaticamente dal repository del Sistema di Gestione Integrato "
        f"(script `tools/genera_elenco.py`, PR08.1 §2.9). Ultima generazione: {date.today():%d/%m/%Y}.",
        "",
        "Per ogni documento sono riportati i dati dell'ultima riga della tabella «Revisioni». "
        "«Da approvare» indica una revisione non ancora approvata dalla Direzione; «n.d.» indica un documento senza tabella «Revisioni» (allegato o modulo). "
        "Lo storico completo di ogni documento è nella cronologia del repository.",
        "",
        f"## Documenti del Sistema di Gestione ({len(docs)})",
        "",
        head + "\n".join(riga(v) for v in docs) + "\n</table>",
        "",
        f"## Registrazioni ({len(regs)})",
        "",
        head + "\n".join(riga(v) for v in regs) + "\n</table>",
        "",
    ]
    # Documenti di origine esterna (PR08.1 §2.9): non sono file del repository,
    # si elencano a mano in tools/esterni.csv e si aggiungono di volta in volta.
    esterni = []
    if ESTERNI.exists():
        with ESTERNI.open(encoding="utf-8", newline="") as fh:
            esterni = [r for r in csv.DictReader(fh) if (r.get("riferimento") or "").strip()]
    out += [
        f"## Documenti di origine esterna ({len(esterni)})",
        "",
        "Documenti prodotti da altri che incidono sul SGI (PR08.1 §2.9). L'elenco si aggiorna "
        "nel file `tools/esterni.csv` quando arriva un documento nuovo (per esempio un contratto).",
        "",
        "<table>\n<tr><th>Riferimento</th><th>Titolo</th><th>Origine</th><th>Versione</th><th>Dove si conserva</th><th>Note</th></tr>\n"
        + "\n".join("<tr>" + "".join(f"<td>{cella_esterno(r, k)}</td>" for k in
                                       ("riferimento", "titolo", "origine", "versione", "dove", "note")) + "</tr>"
                    for r in esterni)
        + "\n</table>",
        "",
    ]
    # I documenti ritirati o uniti sono registrati solo in tools/ritirati.csv (PR08.1 §2.7):
    # non si elencano nel sito (decisione del 30/11/2026).
    OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"Generato {OUT.relative_to(DOCS.parent)}: {len(docs)} documenti, {len(regs)} registrazioni, {len(esterni)} esterni")
    for s in senza_codice:
        print(f"ATTENZIONE: file senza codice, non incluso nell'elenco: {s}")


if __name__ == "__main__":
    main()
