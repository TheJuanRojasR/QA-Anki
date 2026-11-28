# Contributing

Issues and pull requests are welcome in English or Spanish.

## Report an error

Open an issue with:

- Edition (English / Spanish)
- ConceptID (`QA-001` … `QA-256`)
- Card type (Conceptual understanding / Practical application)
- Current text
- Proposed text
- Source or reasoning

## Content rules

- Keep the educational content as study paraphrases. Do not paste verbatim
  ISTQB glossary definitions or other copyrighted text.
- Keep the A/B split: A explains the concept; B asks the learner to identify
  the term from a scenario.
- The B front must not contain the term, the audio field, or another field
  that reveals the answer.
- Keep the existing field names, field order and note type IDs.
- Do not merge the English and Spanish note types.
- Preserve the inline `<code>` HTML and the optional highlight chips in the
  English `notes.tsv`. Do not escape that trusted HTML a second time.
- Keep the visual design unless the change is explicitly about the design.

## Build and test

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python build.py qa_en
python build.py qa_spa
```

Import the generated `.apkg` into Anki and check both card types and both
sides before opening a pull request. Do not commit `.apkg` files.

## Audio

- Spanish files: `decks/qa_spa/assets/qa-NNN.mp3`.
- If English audio is added, use `decks/qa_en/assets/qa_en_NNN.mp3` and keep
  the English config and source in sync.
- Keep the voice and pronunciation consistent with the existing set.

## License

By contributing, you agree that code contributions are licensed under MIT and
content contributions under CC BY-SA 4.0.
