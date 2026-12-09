# Decisions


<!-- Generated from README.qmd with quarto render. Edit README.qmd, not README.md. -->

## Made

- [0001 Owner and visibility](0001-owner-and-visibility.md)
- [0002 Skills live in this repository](0002-skills-in-this-repo.md)
- [0003 The map is code](0003-map-as-code.md)
- [0004 Editions are Quarto documents](0004-editions-are-quarto.md)
- [0005 Drafts live in a separate, private repository](0005-drafts-in-a-private-repo.md)
- [0006 What the website is for, and who sends the newsletter](0006-website-purpose-and-sender.md)
- [0007 How an approved edition is published](0007-publishing.md)
- [0008 D3 is for charts in editions](0008-d3-for-charts.md)
- [0009 Audience and title](0009-audience-and-title.md)
- [0010 Das Repository läuft auf Deutsch](0010-sprache.md)
- [0011 Domain und Registrar](0011-domain-und-registrar.md)
- [0012 Startseite](0012-startseite.md)
- [0013 Name des privaten Repositorys](0013-name-des-privaten-repositorys.md)
- [0014 Agenten](0014-agenten.md)
- [0015 Der Entwurf: Gliederung vom Agenten, Text von mir, Prüfung durch den Skill](0015-entwurf.md)
- [0016 Prüfungen](0016-pruefungen.md)
- [0017 Der Offenlegungsblock einer Ausgabe](0017-offenlegungsblock.md)
- [0018 Drei Blickwinkel als Hinweis in der Prüfung](0018-drei-blickwinkel.md)
- [0019 Der Name ist bitz](0019-name-bitz.md)
- [0020 Zwei Rubriken: Zur Einsicht und Offengelegt](0020-rubriken.md)
- [0021 Absender und Marke](0021-absender-und-marke.md)
- [0022 Domains](0022-domains.md)
- [0023 Veröffentlichung ohne eigene Website](0023-veroeffentlichung-ohne-website.md)
- [0024 Buttondown und die Datenschutzerklärung](0024-buttondown-und-datenschutz.md)
- [0025 Namen der Repositories](0025-namen-der-repositories.md)
- [0026 Nur eine Frage im Abo Formular](0026-nur-eine-frage-im-abo-formular.md)
- [0027 Kein Tracking von Öffnungen und Klicks](0027-kein-tracking.md)
- [0028 Redaktion, eine App vor der Pipeline](0028-redaktion-app.md)
- [0029 Buttondown Entwurf über die API](0029-buttondown-entwurf-ueber-die-api.md)
- [0030 Englisch als eigene Mail](0030-englisch-als-eigene-mail.md)
- [0031 Länge: 500 bis 700 Wörter](0031-laenge-500-bis-700.md)
- [0032 Der Text kommt vom Agenten, ich sehe ihn durch](0032-text-vom-agenten.md)
- [0033 Die Prüfung durch den Skill gehört zu 5b](0033-pruefung-stimme-in-5b.md)
- [0034 Entscheiden in Claude Code, die App führt durch die Stufen](0034-entscheiden-in-claude-code.md)
- [0035 Versand am Donnerstag, erst im Wochenabstand, dann alle zwei Wochen](0035-versand-am-donnerstag.md)
- [0036 Die Sprache wird im Abo Formular abgefragt](0036-sprachfrage-im-formular.md)
- [0037 Die Ausgabe entsteht im Terminal, die App ist die Übersicht](0037-redaktion-im-terminal.md)
- [0038 Ideen: ein eigener Eingang, eine Schreibwerkstatt im Terminal, die App zeigt den Vorrat](0038-ideen.md)
- [0039 Die Marke kommt als Kopie ins private Repository, Grafiken und Website lesen sie](0039-marke-als-kopie.md)
- [0040 Offengelegt in Sätzen, mit bestätigten Sätzen und einem Link](0040-offengelegt-in-saetzen.md)
- [0041 Eine öffentliche Seite pro Ausgabe zur Offenlegung](0041-seite-pro-ausgabe.md)

## Open

The sheet I work through at the AI Retreat (16 to 18 October 2026). The table is the overview. Each open decision has its own section below, with room for my notes. When a decision is settled, it becomes a numbered file and its row and section leave this page.

| \# | Question | Current leaning |
|----|----|----|
| 2 | [Should my international network read bitz, or only find it?](#2-english-audience) | Open until a few editions are out |
| 5 | [Website design](#5-website-design) | Leaning towards a new layout |
| 9 | [Blog](#9-blog) | Deep dive |
| 10 | [Edition template](#10-edition-template) | Draft in `pipeline/template.md` |
| 14 | [Prompt capture](#14-prompt-capture) | None yet |
| 15 | [License for this repository](#15-license-for-this-repository) | None yet |
| 16 | [Timeline for editions](#16-timeline) | A calendar at stage 2, with dates counted back from each send date |

## 2 English audience

- Question: should my international network read bitz, or only find it?
- Options: read it; find it.
- Current leaning: open until a few editions are out.
- What would settle it: replies to the first editions show who actually reads.

### Notes

## 5 Website design

- Question: what does the website look like?
- Options: a completely new layout; the structure of the openwashdata.org website.
- Current leaning: a new layout.
- What would settle it:
  - What should a reader feel in the first five seconds, and how is that different from openwashdata.org?
  - Does “new” mean a new look on Quarto (a custom theme and page templates, which keeps decision 0004), or a new tool?
  - Which page do I design first: an edition, the start page, or a blog post?
  - Which elements does the newsletter share with the bitz brand, and which are its own (0021)?
  - How much time can design take before the first edition goes out?

### Notes

## 9 Blog

- Question: what is the blog post every four editions?
- Options: a round-up of all four editions; a deep dive on one.
- Current leaning: a deep dive on the edition that drew the most answers (see `pipeline/template.md`).
- What would settle it: feedback at the retreat.

### Notes

## 10 Edition template

- Question: which parts does every edition have, and how many words does each get?
- Options: the draft in `pipeline/template.md`.
- Current leaning: the draft.
- What would settle it: feedback at the retreat.

### Notes

## 14 Prompt capture

- Question: which tool records prompts for a reproducible pipeline?
- Options: re_gent; a curated prompts archive; other capture tools.
- Current leaning: none yet.
- What would settle it: a test on one edition.

### Notes

- 2026-10-17: both candidates are in use since the first pull request from the retreat. re_gent records every agent step in `.regent/` (not published), and the [regent-trailer](../skills/regent-trailer/) hook writes its session and step into each commit. The commit skill archives selected prompts word for word in `prompts/`, with a `Prompts:` trailer. Still open: whether the re_gent record gets a private server. Both feed the disclosure block of an edition (0017).

## 15 License for this repository

- Question: under which license is this repository published?
- Options: none yet.
- Current leaning: none yet.
- What would settle it: none yet.

### Notes

## 16 Timeline for editions

- Question: where in the pipeline does an edition get its send date, and who keeps the gates on time?
- Options: a calendar at stage 2 (Select) that I keep; a skill that counts back from the send date and reminds me in Element when a gate needs my yes; a separate planning stage before stage 1.
- Current leaning: a calendar at stage 2, with dates counted back from each send date. No separate stage.
- What would settle it: the first run of editions. Course sign-ups for rstatszh are due at the end of November 2026, so the welcome edition goes out on 3 November and the four editions of “Mehr als R” weekly from 10 November to 1 December, the course first; the trial editions become the live editions. The course page names no sign-up date; end of November is my own plan.

### Notes

- 2026-11-04: the dates changed with [0035](0035-versand-am-donnerstag.md): the welcome edition goes out on Thursday 5 November, the next edition on 12 November, then one every two weeks. The question itself, where an edition gets its date and who keeps the gates on time, stays open.
