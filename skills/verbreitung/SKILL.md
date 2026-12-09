---
name: verbreitung
disable-model-invocation: true
description: >-
  Writes the posts that lead to an edition of bitz, one per channel
  (LinkedIn, Bluesky, Mastodon), each standing on its own, from the approved
  edition. In German. Use when Lars asks for the posts of an edition, says
  "Posts für die Ausgabe", or the runner reaches stage 11. The skill writes
  texts to paste; Lars posts them himself.
---

# verbreitung

The skill works from one role: Social Media Redakteur:in (`pipeline/concept.md`, Breite). One post per channel, and each post carries on its own: someone who never clicks still gets the point of the edition. Stage 11 of the pipeline, after the edition is on the website.

## Files to read first

- The edition: `index.qmd` in the edition folder, or the file Lars names. The post takes its words from the edition, nothing else.
- `skills/stimme/stimme.md` and `skills/stimme/regeln.md`: Lars's voice and the German rules. They apply to posts as to editions.
- `kanaele.md` in this folder: the limits, tone and link placement per channel.

## Input

- The edition folder in `bitzgmbh/newsletter`, `ausgaben/<JJJJ-MM-TT-kurzname>/`.
- The URL of the edition in the Buttondown archive once sent (0023: no own website yet). Before that, the placeholder `[URL]`.
- The series label from the front matter (`reihe`), if the edition has one.

If the edition has no text yet, stop. Posts come from the approved text, never from the outline.

## Rules for every post

1. It carries the one idea of the edition in Lars's words. Where a sentence of the edition carries the idea, quote it rather than paraphrase it.
2. It holds one concrete thing from the edition: the example, or the "Probier es selbst" step. Not both, and nothing the edition does not say.
3. It ends with the question to the reader from the edition, or a shortened form of it, before the link.
4. It works without the edition. Read the post alone: does it make the point? If not, rewrite it.
5. The link comes last, with the channel's parameter: `?ref=linkedin`, `?ref=bluesky`, `?ref=mastodon`. That is measuring point 3 in `concept.md`. No link shortener. On LinkedIn the link goes into the first comment, and the post ends with the question (`kanaele.md`).
6. The series label where the edition has one, as the first line: `Mehr als R (1/3)`.
7. The course is named only when the edition names it, and only as the edition does.
8. No call to subscribe in the post. The edition page has the form.
9. No emojis, no em dashes, no hashtags beyond at most two Lars already uses (see `kanaele.md`). Plain German in Swiss spelling, the Leser:innen form, du to the reader.
10. Within the channel's length in `kanaele.md`. On LinkedIn, the first 210 characters are what a reader sees before "mehr", so the hook goes first.

## Output

Write `verbreitung.qmd` into the edition folder and render it to `verbreitung.md` beside it (`quarto render verbreitung.qmd`, run in the edition folder; delete a leftover `verbreitung.knit.md`). The `.qmd` is the source, the `.md` is what GitHub and `stand.py` read and is never edited by hand. Both are committed. The file holds:

- A first line naming the source file and the date.
- One section per channel, in this order: LinkedIn, Bluesky, Mastodon. Each with:
  - the post, ready to paste (Lars copies it with `/clip` and posts by hand),
  - the character count, counted with `python3 -c "import sys; print(len(open(sys.argv[1]).read()))"` on the post alone, or by eye from the text,
  - the proposed day and time: LinkedIn the morning after the send, Bluesky and Mastodon on the day of the send. Lars decides.
  - the link with its parameter.

## Hand over, after Lars's yes

Once Lars has said yes to a post (the steps come from the linkedin-post skill of the openwashdata newsletter, taken over on 9 December 2026):

- Put the text on the clipboard with `pbcopy`, one line per paragraph and an empty line between paragraphs. When the link stands in the post, it is on the clipboard with it.
- Reveal the image in Finder (`open -R <edition folder>/verbreitung-linkedin.png`), so Lars can drag it into the post.
- Offer a to-do for the day he posts or schedules, unless he does it right away.

Lars may schedule a post in LinkedIn. A scheduled post cannot carry a first comment, so the link then stands as the last line of the post, with its parameter. The link to the archive page works from the moment the mail is sent, so the post is scheduled for a time after the send.

## The image for a post

A post can carry the chart of the edition. In the mail the chart leans on the text around it; in a feed it stands alone. So the image for a post is its own figure:

- It is built in a chunk of `verbreitung.qmd`, from the same data and colours as the chart in `index.qmd`. Read and run the data chunk of `index.qmd` from there (the edition of 12 November 2026 shows how) so the post cannot show other numbers than the edition. Never a screenshot, never the PNG from the mail.
- It has a title that says the point without the edition, with the numbers from the data, and a subtitle that says what is counted. The source line of the chart stays.
- White background, the font and colours of the brand through `marke.R`, no transparent PNG.
- The chunk saves one file with a fixed name per channel next to the `.qmd`, for LinkedIn `verbreitung-linkedin.png`, 2400 by 1500 pixels (8 by 5 inches at 300 dpi), and shows it with `knitr::include_graphics()`. The file is committed in the private repository with the `.qmd` and the `.md`; nothing for a post lives outside the edition folder.
- Look at the rendered image before showing it to Lars: title readable at feed size, nothing cut off, labels unambiguous for someone who has not read the edition.

An edition without a chart gets no image unless Lars asks for one.

## When Lars writes the post himself

His text goes in unchanged, with one line above it that says so, and replaces the draft of the skill. The rules for every post above bind the skill's drafts, not his own words. Say what you notice (a number that changed since the edition, a missing link) and leave the text alone.

Then stop. Stage 11 has a gate: the runner pings Lars with the first line of each post, and he says yes or changes a post.

## What this skill does not do

- Post anything. Lars posts.
- Invent a claim, a number or an example that is not in the edition.
- Change the edition.
- Link to a platform copy of the edition, or to anything but the edition itself: its Buttondown archive page for now (0023), its page on the own domain later.
- Write a post for a channel not in `kanaele.md`.
