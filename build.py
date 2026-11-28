#!/usr/bin/env python3
"""Anki deck generation CLI for the QA-Anki decks.

Usage:
    python build.py qa_en
    python build.py qa_spa

Each supported deck has its own ``decks/<deck>/config.json`` with the note
type, templates, deck, parser, data source and media directory.
"""

import json
import os
import sys

from build import deck_builder, parsers

ROOT = os.path.dirname(os.path.abspath(__file__))


def _resolve(path):
    """Resolve a possibly-relative path against the repository root."""
    return path if os.path.isabs(path) else os.path.join(ROOT, path)


def build(deck_name):
    """Build a named deck and return (note_count, output_path, media_count)."""
    config_path = os.path.join(ROOT, "decks", deck_name, "config.json")
    with open(config_path, encoding="utf-8") as handle:
        config = json.load(handle)

    data_source = _resolve(config["data_source"])
    media_dir = _resolve(config["media_dir"])
    output_path = _resolve(os.path.join("decks", deck_name, config["output"]))

    rows = parsers.parse(config.get("parser"), data_source)

    # Attach audio files named by a stable identifier when the source row left
    # the Audio field empty (e.g. QA-001 -> [sound:qa-001.mp3]).
    auto_audio = config.get("auto_audio")
    if auto_audio:
        id_field = auto_audio.get("id_field", "ConceptID")
        filename_pattern = auto_audio.get("filename", "{id}.mp3")
        for row in rows:
            if row.get("Audio"):
                continue
            identifier = str(row.get(id_field, "")).strip().lower()
            if not identifier:
                continue
            filename = filename_pattern.format(id=identifier)
            if os.path.isfile(os.path.join(media_dir, filename)):
                row["Audio"] = f"[sound:{filename}]"

    model = deck_builder.build_model(config, os.path.dirname(config_path))
    deck = deck_builder.build_deck(config, model)

    tag_config = config.get("tags", {})
    base_tag = tag_config.get("base")
    frequency_field = tag_config.get("frequency_field", "freq")
    tag_fields = tag_config.get("tag_fields") or []
    for row in rows:
        tags = [base_tag] if base_tag else []
        if frequency_field and row.get(frequency_field):
            tags.append("freq:" + row[frequency_field])
        for field_name in tag_fields:
            if row.get(field_name):
                tags.append(str(row[field_name]))
        deck.add_note(deck_builder.build_note(model, row, tags))

    media_config = {
        "media_dir": media_dir,
        "media_fields": config.get("media_fields", []),
    }
    media_files = deck_builder.collect_media(media_config, rows)

    deck_builder.write_package(deck, media_files, output_path)
    return len(rows), output_path, len(media_files)


def main(argv):
    args = argv[1:]
    if len(args) != 1:
        sys.exit("Usage: python build.py <qa_en|qa_spa>")
    note_count, output_path, media_count = build(args[0])
    print(f"Built {note_count} notes with {media_count} media file(s).")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main(sys.argv)
