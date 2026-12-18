# Micwyn word entries: write them here as you build a chapter

**Michael, 2026-12-14:** when a chapter adds a new Hebrew or Aramaic word to `DICTIONARY`, the same job writes that word's
full Micwyn entry. This avoids writing 3,000 of them twice over later.

Two entries, two jobs. Both are needed:
- **This site's `dict/` entry** (`library_data.py`, as before): why the chapters translate the word as they do.
- **The Micwyn entry** (a file here): what the word means, written like a dictionary article. Never mention how Mister
  Translation chose its wording, and never copy your `dict/` entry into it.

Greek words: write the `dict/` entry only, for now. There is no Greek method yet.

## Where to put it

One file per word: `tools/micwyn_entries/queue/<slug>.md` (the same slug as in `DICTIONARY`). Commit it in the chapter's PR.
You do **not** publish it, and you do not need any key: a session on Michael's Mac publishes what is here, adds the verse
list, and moves the file to `queue/done/`.

Before writing, check the word is not already done: look for its slug in this folder and in `queue/done/`, and ask
`curl -s "https://micwyn.com/api/ref-entry?kind=dict&slug=<slug>&lang=en"` (a 404 means not written). Check by Hebrew
consonants too, not only the slug: this dictionary has had one word under two spellings.

## The file

```markdown
---
slug: nefesh
english: nefesh                # the spelling an English reader would type; lower case
also: nephesh                  # other spellings, comma separated (or leave empty)
gloss: Life, a living being, the self; often translated “soul”.   # one plain line, under 120 characters
hebrew: נֶפֶשׁ                  # with vowels
strongs: 5315                  # Strong's number; add a letter if two words share it (5387a)
title: Nefesh (Hebrew word)
subtitle: One short line about the word
---
**Nefesh** (נֶפֶשׁ) is the Hebrew noun ... (one opening paragraph that stands on its own)«bdb»

## At a glance

| | |
|---|---|
| Hebrew | נֶפֶשׁ (*nefesh*) |
| English spellings | nefesh, nephesh |
| Part of speech | noun, feminine |
| Main meanings | ... |
| Greek rendering | ... |

## Meanings
## Origin
## (the uses, grouped under headings that fit the word)
## Later Jewish usage

## Sources
- bdb: Brown, Driver and Briggs, on Sefaria | https://www.sefaria.org/...
- jastrow: Jastrow, Dictionary ... | https://www.sefaria.org/...
```

## Rules (the same as for every entry)

- **Open every source and read it.** Nothing from memory; every claim carries a `«key»` that is listed under Sources.
  These answer a plain `curl`: Sefaria `https://www.sefaria.org/api/words/<hebrew>` (BDB, Klein, Jastrow),
  jewishencyclopedia.com, encyclopedia.com (Encyclopaedia Judaica).
- Never invent a quotation. If a source does not say it, leave it out.
- Quote verses in this site's wording, only from chapters already translated here. Write "Jehovah", never "the LORD".
  Follow English verse numbering. Cite a verse as `«mt:Genesis 2:7»` right after the quotation; do not list it under Sources.
- Do not write the "Every verse" list; it is generated at publishing.
- The fuller recipe, with worked examples: `claude-docs/micwyn_entries.md`.

## Check your file before you commit it

```bash
python3 tools/micwyn_entries/queue/build_queue.py tools/micwyn_entries/queue/<slug>.md /tmp
```

It publishes nothing. It stops with a message if a field, a source line or a citation is wrong.

## Do not write "How the versions read it"

Never add a section that quotes other Bibles (KJV, ASV, NIV, Douay, Geneva, NWT) and cite it `«mt:»`. The cite means "this is the
chapter page's wording", so the check fails and the Mac session has to delete the section. Two queue rounds had them. Quote this site's
wording only. Also: write `Psalms` (not `Psalm`) in a cite, and never quote a verse whose chapter page does not exist yet.
