#!/usr/bin/env python3
"""Write the public disclosure page of one edition (decision 0041).

The block "Offengelegt" of an edition links to this page. The editions live in
a private repository, so the page carries what a reader needs to check the
block: the commits of the edition with who did the work, the gates with their
verdict, the sentences Lars confirmed, and, where he said yes, his own note and
the proposals Claude Code made.

Usage:
  python3 skills/offenlegung/seite.py <edition folder> [--en] [--notiz <file>]
                                      [--durchsicht] [--nach <dir>]

  --notiz <file>   Lars's own note behind the edition, shown word for word.
                   Front matter and a section "## Verlauf" are left out.
  --durchsicht     also show durchsicht.md of the edition, word for word.
  --nach <dir>     where the page goes (default: offenlegung/ in this repository).

Both --notiz and --durchsicht publish text from the private repository. Use
them only for an edition where Lars said yes to that, and read the text first.
The page never shows Lars's words at a gate, only the verdict.
"""
import pathlib
import re
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
BASE = "https://github.com/bitzgmbh/newsletter-build/blob/main/"

W = {
    "de": dict(
        titel="Offengelegt: {t}",
        kopf="Ausgabe vom {d} des Newsletters bitz. Diese Seite zeigt, woraus der Block \"Offengelegt\" am Ende der Ausgabe entstanden ist. Die Ausgaben liegen in einem privaten Repository, weil Entwürfe und Daten daneben liegen. Ein Skript schreibt diese Seite aus den Spuren dort, Stand {s}.",
        block="Der Block der Ausgabe",
        commits="Die Commits",
        commits_text="Jeder Commit sagt, wer die Arbeit gemacht hat: `Assisted-by` steht für Claude Code, `Human-authored` für mich, beide zusammen für gemischte Arbeit. An dieser Ausgabe sind es {n} Commits: {a} von Claude Code, {h} von mir, {b} gemischt{o}.",
        ohne=", {x} ohne Angabe",
        spalten="| Datum | Commit | Wer |\n|---|---|---|",
        wer=dict(a="Claude Code", h="Lars", b="Lars und Claude Code", o="ohne Angabe"),
        modell="Modell: {m}.",
        gates="Die Prüfpunkte",
        gates_text="Nach jeder Stufe, die Claude Code macht, halte ich an und entscheide. Hier steht mein Urteil pro Stufe, ohne meine Worte dazu.",
        gspalten="| Datum | Stufe | Urteil |\n|---|---|---|",
        notiz="Meine Notiz vom {d}, im Wortlaut",
        notiz_text="So sah der Text aus, bevor Claude Code daran gearbeitet hat. Nichts daran ist geändert, auch die Tippfehler nicht.",
        durchsicht="Die Vorschläge von Claude Code",
        durchsicht_text="Claude Code hat den Text auf Klarheit, Argumentation und Zusammenhang gelesen. Das ist die Liste der Vorschläge, im Wortlaut. Ich habe entschieden, welche in den Text kommen.",
        fuss="Wie ich den Einsatz von KI im ganzen System festhalte, steht in [disclosure.md](../disclosure.md).",
        sprache="",
    ),
    "en": dict(
        titel="Offengelegt (disclosed): {t}",
        kopf="Edition of {d} of the newsletter bitz. This page shows what the block \"Offengelegt\" at the end of the edition was built from. The editions live in a private repository, because drafts and data sit next to them. A script writes this page from the traces there, as of {s}.",
        block="The block of the edition",
        commits="The commits",
        commits_text="Every commit says who did the work: `Assisted-by` stands for Claude Code, `Human-authored` for me, both together for mixed work. This edition has {n} commits: {a} by Claude Code, {h} by me, {b} mixed{o}.",
        ohne=", {x} without a trailer",
        spalten="| Date | Commit | Who |\n|---|---|---|",
        wer=dict(a="Claude Code", h="Lars", b="Lars and Claude Code", o="no trailer"),
        modell="Model: {m}.",
        gates="The gates",
        gates_text="After every stage that Claude Code does, I stop and decide. This is my verdict per stage, without my words on it.",
        gspalten="| Date | Stage | Verdict |\n|---|---|---|",
        notiz="My note of {d}, word for word",
        notiz_text="This is the text before Claude Code worked on it. Nothing in it is changed, typing errors included.",
        durchsicht="The proposals by Claude Code",
        durchsicht_text="Claude Code read the text for clarity, argument and coherence. This is the list of proposals, word for word. I decided which ones went into the text.",
        fuss="How I record the use of AI across the whole system is in [disclosure.md](../disclosure.md).",
        sprache="The commit subjects, the names of the stages, my note and the proposals are in German, the language I work in.",
    ),
}
MONATE = {
    "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split(),
    "en": "January February March April May June July August September October November December".split(),
}
URTEIL = re.compile(r"^- (\d{4}-\d{2}-\d{2}) \d{2}:\d{2} Stufe (\S+ [^:]+): "
                    r"(ja, mit Änderungen|ja|geändert|blockiert|offen)\b")


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *args], check=True,
                          capture_output=True, text=True).stdout


def datum(iso, lang):
    j, m, t = (int(x) for x in iso.split("-"))
    return f"{t}. {MONATE[lang][m - 1]} {j}" if lang == "de" else f"{t} {MONATE[lang][m - 1]} {j}"


def meta(folder, datei, key):
    for line in (folder / datei).read_text(encoding="utf-8").split("\n")[1:]:
        if line.strip() == "---":
            break
        m = re.match(rf'{key}:\s*"?(.*?)"?\s*$', line)
        if m:
            return m.group(1)
    return ""


def block(folder, datei):
    text = (folder / datei).read_text(encoding="utf-8")
    m = re.search(r"<!-- offenlegung:start -->\n(.*?)\n<!-- offenlegung:end -->", text, re.S)
    if not m:
        sys.exit(f"Kein Block Offengelegt in {datei}. Zuerst offenlegung.R --schreiben.")
    # Without the closing link: on this page it would point to the page itself.
    return re.sub(r" \[[^\]]+\]\(https://github\.com/bitzgmbh/newsletter-build/[^)]+\)\.$", "", m.group(1).strip())


def woertlich(path, ohne_verlauf=False):
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        text = text.split("\n---\n", 1)[1]
    if ohne_verlauf:
        text = re.split(r"\n## Verlauf\b", text)[0]
    # The page has its own heading levels; push the ones of the file two down.
    text = re.sub(r"(?m)^(#{1,4}) ", lambda m: "#" * min(len(m.group(1)) + 2, 6) + " ", text)
    return text.strip()


def main(argv):
    if not argv or argv[0].startswith("--"):
        sys.exit(__doc__)
    folder = pathlib.Path(argv[0]).resolve()
    lang = "en" if "--en" in argv else "de"
    w = W[lang]
    nach = pathlib.Path(argv[argv.index("--nach") + 1]) if "--nach" in argv else REPO / "offenlegung"
    notiz = pathlib.Path(argv[argv.index("--notiz") + 1]) if "--notiz" in argv else None
    datei = "index-en.qmd" if lang == "en" else "index.qmd"

    rows, zahl, modelle = [], dict(a=0, h=0, b=0, o=0), set()
    log = git(folder, "log", "--no-merges", "--reverse", "--date=short",
              "--format=%ad%x1f%s%x1f%(trailers:key=Assisted-by,valueonly,separator=%x2C)"
              "%x1f%(trailers:key=Human-authored,valueonly,separator=%x2C)%x1e", "--", ".")
    eintraege = [e.strip("\n") for e in log.split("\x1e") if e.strip()]
    for line in eintraege:
        tag, betreff, assisted, human = (x.strip() for x in line.split("\x1f"))
        k = "b" if assisted and human else "a" if assisted else "h" if human else "o"
        zahl[k] += 1
        modelle.update(x.strip().removeprefix("Claude ") for x in assisted.split(",") if x.strip())
        rows.append(f"| {tag} | {betreff.replace('|', '/')} | {w['wer'][k]} |")
    stand = eintraege[-1].split("\x1f")[0]

    gates = []
    pp = folder / "pruefpunkte.md"
    if pp.exists():
        for line in pp.read_text(encoding="utf-8").split("\n"):
            m = URTEIL.match(line)
            if m:
                gates.append(f"| {m.group(1)} | {m.group(2)} | {m.group(3)} |")

    out = [f"# {w['titel'].format(t=meta(folder, datei, 'title'))}", "",
           w["kopf"].format(d=datum(meta(folder, datei, "date"), lang), s=datum(stand, lang)), ""]
    if w["sprache"]:
        out += [w["sprache"], ""]
    out += [f"## {w['block']}", "", block(folder, datei), "",
            f"## {w['commits']}", "",
            w["commits_text"].format(n=len(rows), a=zahl["a"], h=zahl["h"], b=zahl["b"],
                                     o=w["ohne"].format(x=zahl["o"]) if zahl["o"] else "")
            + (" " + w["modell"].format(m=", ".join(sorted(modelle))) if modelle else ""), "",
            w["spalten"], *rows, ""]
    if gates:
        out += [f"## {w['gates']}", "", w["gates_text"], "", w["gspalten"], *gates, ""]
    if notiz:
        tag = meta(notiz.parent, notiz.name, "datum") or stand
        out += [f"## {w['notiz'].format(d=datum(tag, lang))}", "", w["notiz_text"], "",
                woertlich(notiz, ohne_verlauf=True), ""]
    if "--durchsicht" in argv and (folder / "durchsicht.md").exists():
        out += [f"## {w['durchsicht']}", "", w["durchsicht_text"], "",
                woertlich(folder / "durchsicht.md"), ""]
    out += ["---", "", w["fuss"], ""]

    nach.mkdir(parents=True, exist_ok=True)
    ziel = nach / (folder.name + ("-en" if lang == "en" else "") + ".md")
    ziel.write_text("\n".join(out), encoding="utf-8")
    print(f"geschrieben: {ziel}")
    print(f"Link für den Block: {BASE}offenlegung/{ziel.name}")


if __name__ == "__main__":
    main(sys.argv[1:])
