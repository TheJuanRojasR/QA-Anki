<div align="center">

<h1>QA-Anki</h1>

<p><strong>256 QA concepts · 512 cards per edition · English & Spanish</strong></p>

<p>
  <a href="https://thejuanrojasr.github.io/QA-Anki/"><img alt="Open preview" src="https://img.shields.io/badge/Open-Preview-6f42c1?style=for-the-badge"></a>
</p>

<p>
  <img alt="Anki 2.1+" src="https://img.shields.io/badge/Anki-2.1%2B-blue">
  <img alt="Code: MIT" src="https://img.shields.io/badge/code-MIT-green">
  <img alt="Content: CC BY-SA 4.0" src="https://img.shields.io/badge/content-CC%20BY--SA%204.0-lightgrey">
</p>

</div>

**QA-Anki** contains two independent Anki decks for learning software testing
concepts. Each deck has **256 concepts** and **512 cards**: one card for
conceptual understanding and one for practical application.

The **English** edition is fully in English. The **Spanish** edition explains
the concepts in Spanish, keeps the English technical terms, and includes **256
audio files** for pronunciation.

Read this in Spanish: [README.es.md](README.es.md).

## A note from the author

> **Why do I do this?** I believe knowledge is better when it is shared. I
> feel there is nothing more satisfying in life than being able to help
> others.
>
> If you would like to support me with a donation, you can send me a private
> message.

## Contents

- [Preview](#preview)
- [Quick start](#quick-start)
- [What you get](#what-you-get)
- [What is inside each card](#what-is-inside-each-card)
- [Install](#install)
- [Study tips](#study-tips)
- [Build from source](#build-from-source)
- [Repository layout](#repository-layout)
- [Content and sources](#content-and-sources)
- [License](#license)
- [Contributing](#contributing)
- [FAQ](#faq)
- [Disclaimer](#disclaimer)
- [Credits](#credits)

## Preview

| English | Español |
|---|---|
| <a href="https://thejuanrojasr.github.io/QA-Anki/preview-en.html"><img src="docs/screenshots/preview-en.png" alt="English card preview" width="100%"></a> | <a href="https://thejuanrojasr.github.io/QA-Anki/preview-es.html"><img src="docs/screenshots/preview-es.png" alt="Spanish card preview" width="100%"></a> |

Open the interactive previews:

- [Preview home](https://thejuanrojasr.github.io/QA-Anki/)
- [English preview](https://thejuanrojasr.github.io/QA-Anki/preview-en.html)
- [Spanish preview](https://thejuanrojasr.github.io/QA-Anki/preview-es.html)

These are self-contained browser previews, not the Anki templates.

**Download:**

[![Download English](https://img.shields.io/badge/Download-English-2ea44f?style=for-the-badge)](https://github.com/TheJuanRojasR/QA-Anki/releases/latest/download/qa_en.apkg)
[![Download Spanish](https://img.shields.io/badge/Download-Spanish-d97706?style=for-the-badge)](https://github.com/TheJuanRojasR/QA-Anki/releases/latest/download/qa_spa.apkg)

## Quick start

1. Download the edition you want with the buttons above or from
   [Releases](https://github.com/TheJuanRojasR/QA-Anki/releases).
2. Import the `.apkg` file into Anki.
3. Confirm the **256 notes / 512 cards** count.
4. Start with the P1 concepts. Ten new cards per day (five concepts) is a
   practical starting point.

## What you get

| | English | Spanish |
|---|---|---|
| Anki deck | `QA EN` | `QA Español` |
| Note type | `QA — English (Concept & Application)` | `QA — Concept & Application` |
| Package | `qa_en.apkg` | `qa_spa.apkg` |
| Concepts | 256 | 256 |
| Cards | 512 | 512 |
| Fields | 18 | 16 |
| Audio | — | 256 MP3 |
| Language | English | Spanish with English technical terms |

Both editions keep their own note type, model ID, deck ID and note GUIDs.
**Do not merge the two note types.** They can live in the same Anki collection
without conflicts.

## What is inside each card

| Card A — Conceptual understanding | Card B — Practical application |
|---|---|
| **Front:** term and question | **Front:** scenario and question |
| **Back:** core concept, practical example, technical definition and key takeaway | **Back:** term, why the scenario is correct, technical definition and key takeaway |

The Spanish edition uses the labels `A — Comprensión conceptual` and
`B — Aplicación práctica`, and adds `Technical English` and `Simple English` to
the backs. The English edition uses English labels throughout.

## Install

1. Download `qa_en.apkg` or `qa_spa.apkg` from
   [Releases](https://github.com/TheJuanRojasR/QA-Anki/releases).
2. **Anki Desktop:** choose **File → Import** and select the file.
   **AnkiMobile / AnkiDroid:** open the `.apkg` file with Anki.
3. Confirm the note type and the **256 notes / 512 cards** count.
4. Sibling burying is optional. Disable it if you want to study cards A and B
   of the same concept on the same day; keep it enabled for spaced practice.
5. The Spanish audio is already inside the package. No separate download is
   needed.

## Study tips

- Start with the P1 concepts. The source markdown includes the full priority
  distribution.
- Review the A card first, then let Anki schedule the B card.
- Filter by priority with `tag:priority::P1`, `tag:priority::P2` or
  `tag:priority::P3`.
- Filter by module with `tag:module::test-design-and-coverage` or another module
  tag from the deck.
- Filter by edition with `tag:qa-en` or `tag:qa-spa`.
- In the Spanish edition, audio appears on the A front and on both backs. It
  never appears on the B front, because that would reveal the term.
- Recall the answer before revealing it. Do not memorize every sentence on the
  back.

## Build from source

Requires Python 3.9+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python build.py qa_en            # -> decks/qa_en/qa_en.apkg
python build.py qa_spa           # -> decks/qa_spa/qa_spa.apkg
```

The English build uses the Anki-ready `decks/qa_en/notes.tsv`. The Spanish
build uses the source markdown and auto-detects
`decks/qa_spa/assets/qa-NNN.mp3` to fill the `Audio` field.

The generated `.apkg` files are intentionally **not committed**. Build them and
attach them to the GitHub Release.

## Repository layout

```text
decks/qa_en/       English source: notes.tsv, templates, CSS, markdown
decks/qa_spa/      Spanish source: markdown, templates, CSS, 256 audio files
build/             build modules shared by both decks
docs/              browser previews
release/           local .apkg files for the GitHub Release (gitignored)
build.py           CLI: python build.py qa_en | qa_spa
requirements.txt   genanki
LICENSE            MIT (code)
LICENSE-CONTENT    CC BY-SA 4.0 (content, audio, previews)
THIRD_PARTY_NOTICES.md
CONTRIBUTING.md
CHANGELOG.md
```

## Content and sources

- 256 concepts per edition: 196 original concepts plus 60 extended concepts in
  the Spanish edition; the English edition is adapted from it.
- The definitions are paraphrased study material, not verbatim official ISTQB
  glossary quotes.
- The source markdown cites ISTQB CTFL v4.0.1, the ISTQB Glossary and other
  references such as the Scrum Guide, MDN, OWASP, Git, Docker and the
  automation-tool documentation. The complete list is in the edition source
  files.
- The English edition has no audio by design; its `Audio` field is ready for
  future files.

## License

| Scope | License | File |
|---|---|---|
| Code (Python, Anki templates, CSS) | MIT | [`LICENSE`](LICENSE) |
| Content (Markdown/TSV, audio, previews, translations) | CC BY-SA 4.0 | [`LICENSE-CONTENT`](LICENSE-CONTENT) |

Contributions are accepted under the same licenses. Third-party credits are in
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). In short:

- Report errata with the edition, `ConceptID`, card type, current text,
  proposed text and a source.
- Keep the B fronts answer-free.
- Do not paste verbatim ISTQB definitions.
- Build and test both card types before opening a pull request.

There is also an [errata issue template](.github/ISSUE_TEMPLATE/errata.md).

## FAQ

- **Do I need both editions?** No. Install only the one you need; they are
  independent.
- **Does the English edition include audio?** No, by design. The `Audio` field
  is ready if audio is added later.
- **Does the Spanish edition include audio?** Yes. All 256 MP3 files are inside
  `qa_spa.apkg`.
- **Can I edit the cards or add concepts?** Yes. Fork the repository, edit the
  source, rebuild and open a pull request.
- **Does it work on mobile?** Yes. Open the `.apkg` with AnkiMobile or
  AnkiDroid.
- **Is this official ISTQB material?** No. It is unofficial study material;
  verify terminology against the official syllabus and glossary.
- **Why are there two note types?** The editions have different languages and
  field schemas. Keeping them separate avoids field conflicts and answer
  leakage.

## Disclaimer

> This is unofficial study material. It is not affiliated with, endorsed by, or
> sponsored by ISTQB. ISTQB® is a registered trademark of the International
> Software Testing Qualifications Board. Always verify terminology against the
> official syllabus and glossary.

## Credits

- Audio generated with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
  (Apache 2.0), voice `af_heart`.
- Anki packages generated with
  [genanki](https://github.com/kerrickstaley/genanki) (MIT).
- Reference sources listed in the deck markdown and in
  [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
