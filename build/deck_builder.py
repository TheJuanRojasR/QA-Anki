"""Generic deck builder: turns a deck config plus parsed data rows into an
Anki ``.apkg`` package using ``genanki``.

The module is deck-agnostic: it reads the model definition (name, id, fields,
front/back templates, CSS), the deck definition (id, name), and the data rows
from a config file, then assembles the Model, Deck, Notes, media and writes
the package.
"""

import os
import re

import genanki

# By default the front/back templates are modelled as a single Anki card type
# named "Frente": the question HTML plus the answer HTML, one card per note.
# A deck may instead declare several named card types under
# ``note_type.templates``, which yields one card per template and note.
_TEMPLATE_NAME = "Frente"
_SOUND_RE = re.compile(r"\[sound:([^\]]+)\]")


def _read_template(template_base, filename):
    """Return the text of a template file stored next to the deck config."""
    with open(os.path.join(template_base, filename), encoding="utf-8") as handle:
        return handle.read()


def _named_templates(config, template_base):
    """Return the card types declared under ``note_type.templates``.

    Each entry carries a card-type ``name`` and its sources, either inline
    (``qfmt``/``afmt``) or as files next to the config (``front``/``back``).
    """
    templates = []
    for index, entry in enumerate(config["note_type"]["templates"], start=1):
        name = entry.get("name")
        if not name:
            raise ValueError(f"note_type.templates[{index}] has no name")

        sources = {}
        for inline_key, file_key in (("qfmt", "front"), ("afmt", "back")):
            inline = entry.get(inline_key)
            filename = entry.get(file_key)
            if inline is not None:
                sources[inline_key] = inline
            elif filename:
                if template_base is None:
                    raise ValueError(
                        "template_base is required when templates use files"
                    )
                sources[inline_key] = _read_template(template_base, filename)
            else:
                raise ValueError(
                    f"note_type.templates[{index}] needs {inline_key!r} "
                    f"or {file_key!r}"
                )
        templates.append({"name": name, **sources})
    return templates


def _legacy_template(config, template_base):
    """Return the single template from the legacy ``template_files`` form."""
    note_type = config["note_type"]
    template = config.get("template_override", note_type)
    template_files = config.get("template_files")
    if template_files:
        if template_base is None:
            raise ValueError("template_base is required when template_files is configured")
        template = dict(template)
        for key in ("front_template", "back_template", "css"):
            filename = template_files.get(key.removesuffix("_template"), "")
            if filename:
                template[key] = _read_template(template_base, filename)
    return template


def _shared_css(config, template_base, note_type):
    """Return the shared Styling CSS from ``template_files`` or the config."""
    template_files = config.get("template_files") or {}
    filename = template_files.get("css")
    if filename:
        if template_base is None:
            raise ValueError("template_base is required when template_files is configured")
        return _read_template(template_base, filename)
    return note_type.get("css", "")


def build_model(config, template_base=None):
    """Build the genanki.Model from the ``note_type`` section of the config.

    A deck may keep large templates in files named by ``template_files`` (the
    legacy single-card form) or declare several named card types under
    ``note_type.templates`` (multi-card form). The inline template form remains
    the default for backwards compatibility.
    """
    note_type = config["note_type"]
    if note_type.get("templates"):
        templates = _named_templates(config, template_base)
        css = _shared_css(config, template_base, note_type)
    else:
        template = _legacy_template(config, template_base)
        templates = [
            {
                "name": _TEMPLATE_NAME,
                "qfmt": template["front_template"],
                "afmt": template["back_template"],
            }
        ]
        css = template.get("css", note_type.get("css", ""))

    fields = [{"name": name} for name in note_type["fields"]]
    model_type = (
        genanki.Model.CLOZE
        if note_type.get("model_type") == "cloze"
        else genanki.Model.FRONT_BACK
    )
    sort_field_index = 0
    sort_field = note_type.get("sort_field")
    if sort_field:
        sort_field_index = note_type["fields"].index(sort_field)
    return genanki.Model(
        model_id=note_type["model_id"],
        name=note_type["name"],
        fields=fields,
        templates=templates,
        css=css,
        model_type=model_type,
        sort_field_index=sort_field_index,
    )


def build_deck(config, model):
    """Build the genanki.Deck and register the model on it."""
    deck = genanki.Deck(
        deck_id=config["deck"]["id"],
        name=config["deck"]["name"],
    )
    deck.add_model(model)
    return deck


# Image extensions tried for auto-derivation, in order of preference.
_IMAGE_EXTS = (".jpeg", ".jpg", ".png")


def resolve_image(row, media_dir):
    """Resolve the image filename for a row.

    If the row already carries an explicit ``image`` filename, it is used as-is
    (the source file is looked up inside ``media_dir``). Otherwise the filename
    is auto-derived from the particle name by looking for
    ``particle_<name>.<ext>`` inside ``media_dir``. The ``particle_`` prefix
    prevents name collisions with media from prior imports. Returns the filename
    (or ``""``).
    """
    image = row.get("image", "")
    if image:
        return image

    particle = str(row.get("particle", "")).lower()
    if not particle:
        return ""

    for ext in _IMAGE_EXTS:
        candidate = "particle_" + particle + ext
        if os.path.isfile(os.path.join(media_dir, candidate)):
            return candidate

    return ""




def build_note(model, row, tags):
    """Build a genanki.Note from a parsed row.

    ``row`` values are looked up by the model's field names, so extra keys
    (e.g. ``freq``) are ignored and the field order is guaranteed to match the
    model. A ``guid`` key, when present, is forwarded to genanki so the note
    keeps a stable identity across rebuilds.
    """
    fields = [row.get(field["name"], "") for field in model.fields]
    guid = row.get("guid")
    if guid:
        return genanki.Note(model=model, fields=fields, tags=tags, guid=guid)
    return genanki.Note(model=model, fields=fields, tags=tags)


def collect_media(config, rows):
    """Return absolute paths of media files referenced by notes.

    The ``image`` field holds just a filename (e.g. ``up.png``); it is looked
    up inside ``media_dir``. Configured media fields may contain Anki sound
    references such as ``[sound:example.mp3]``. Missing files are silently
    skipped.
    """
    media_dir = config["media_dir"]
    media_files = []
    seen = set()

    def add_media(filename):
        """Add one existing media filename once."""
        media_path = os.path.join(media_dir, filename)
        if not os.path.isfile(media_path):
            return
        absolute_path = os.path.abspath(media_path)
        if absolute_path not in seen:
            seen.add(absolute_path)
            media_files.append(absolute_path)

    for row in rows:
        # ``image_filename`` is kept separately because the ``image`` field
        # contains the complete HTML img tag consumed by the Anki template.
        image = row.get("image_filename", row.get("image", ""))
        if image:
            add_media(image)

        for field_name in config.get("media_fields", []):
            for filename in _SOUND_RE.findall(row.get(field_name, "")):
                add_media(filename)
    return media_files


def write_package(deck, media_files, output_path):
    """Attach media, then write the deck to ``output_path`` (creating dirs)."""
    package = genanki.Package(deck)
    package.media_files = media_files

    output_dir = os.path.dirname(os.path.abspath(output_path))
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    package.write_to_file(output_path)
    return output_path
