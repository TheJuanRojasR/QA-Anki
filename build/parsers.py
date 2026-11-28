"""Markdown parsers for deck data sources.

The particles deck uses section-based, two-column markdown tables. The verbs
deck uses headed sections with bullet fields; the levelled source adds
``## NIVEL`` grouping and bold labels. The daily and QA decks use the
vocabulary capture format (see ``parse_capture_md``). The Spanish QA deck is
built from the full flashcards document, where each concept has comprehension
and application card subsections (see ``parse_qa_flashcards_md``). The English
English QA deck is built from its Anki-ready TSV export (see
``parse_qa_en_tsv``). Each deck keeps its own parser because the source
labels and note fields are different, while the builder selects the parser by
name from the deck config.
"""

import hashlib
import re
import unicodedata

# icon for each particle, keyed by lowercase particle name.
PARTICLES_EMOJI = {
    "up": "⬆️",
    "out": "🚪",
    "off": "🔌",
    "on": "💡",
    "down": "⬇️",
    "back": "🔙",
    "in": "📥",
    "over": "🌉",
    "away": "🏃",
    "through": "🚇",
    "about": "🔄",
    "around": "🌀",
    "along": "🤝",
    "together": "🧩",
    "apart": "💔",
    "forward": "➡️",
    "across": "↔️",
    "by": "⏰",
    "past": "⏩",
    "under": "⏬",
    "aside": "📦",
    "forth": "📢",
    "ahead": "🟢",
    "behind": "⬅️",
    "within": "⏳",
}

# frequency emoji -> tag suffix.
FREQ_BY_EMOJI = {
    "🔴": "alta",
    "🟡": "media",
    "🟢": "baja",
}

# Matches a section header: '## 1. UP 🔴 Alta'.
_SECTION_RE = re.compile(r"^##\s+(\d+)\.\s+([A-Za-z]+)\s*(.*)$")

# Exact match on the left-hand table cell -> note field name.
_FIELD_MAP = {
    "Partícula": "particle",
    "Imagen": "image",
    "Idea central": "idea_central",
    "Usos principales": "usos",
    "Ejemplo": "ejemplo_en",
    "Traducción": "ejemplo_es",
    "Verbos comunes": "verbos",
    "Contraste": "contraste",
    "Advertencia": "advertencia",
    "Mnemotecnia": "mnemotecnia",
}

# Values that normalize to an empty field.
_EMPTY_VALUES = {"null", "", "no aplica"}


VERB_FIELDS = (
    "Verbo",
    "Audio del verbo",
    "Traducción",
    "Sinónimos",
    "Notes",
    "Tipo",
    "Pasado simple",
    "Participio pasado",
    "Oración de ejemplo",
    "Traducción de la oración",
    "Audio de la oración",
    "Imagen",
)

_VERB_SECTION_RE = re.compile(r"^###\s+\d+\.\s+(.+?)\s*$")
_VERB_FIELD_MAP = {field: field for field in VERB_FIELDS}
_VERB_EMPTY_VALUES = {"", "null", "—", "no aplica"}

# Levelled verbs format: '## NIVEL A1 (114 verbos)', '## add', '- **Verbo:** add'.
_VERB_LEVEL_RE = re.compile(r"^##\s+NIVEL\s+(\w+)")
_VERB_LEVELS_SECTION_RE = re.compile(r"^##\s+(?!NIVEL\b)(.+?)\s*$")
_VERB_LEVELS_FIELD_RE = re.compile(r"^-\s*\*\*(.+?):\*\*\s*(.*)$")


def _new_particle_row(particle, freq):
    """Return an empty note dict for a particle section."""
    return {
        "particle": particle,
        "icon": "",
        "image": "",
        "idea_central": "",
        "usos": "",
        "ejemplo_en": "",
        "ejemplo_es": "",
        "verbos": "",
        "mnemotecnia": "",
        "contraste": "",
        "advertencia": "",
        "freq": freq,
    }


def _table_cells(line):
    """Return the trimmed cell values of a markdown table row.

    ``| Partícula | UP |`` -> ``['Partícula', 'UP']``
    """
    inner = line.strip().strip("|")
    return [cell.strip() for cell in inner.split("|")]


def _is_header_or_separator(cells):
    """True for the 'Campo | Contenido' header row or the '---|...' rule."""
    if not cells:
        return True
    if cells[0] == "Campo":
        return True
    return all(re.fullmatch(r"-+", cell) for cell in cells)


def _assign_field(row, key, value):
    """Map a table key/value onto the note dict, applying normalizations."""
    target = _FIELD_MAP.get(key)
    if target is None:
        return

    value = value.strip()

    if target == "particle":
        # The header-derived particle wins; only fall back to the table value
        # if the header did not provide one.
        row[target] = row[target] or value
    elif target in ("image", "contraste", "advertencia"):
        row[target] = "" if value.lower() in _EMPTY_VALUES else value
    elif target in ("ejemplo_en", "ejemplo_es"):
        row[target] = value.strip('"').strip("'")
    else:
        row[target] = value


def parse_particles_md(md_path):
    """Parse a particles markdown file into a list of note dicts.

    The file is split on ``## <n>. <PARTICLE> ...`` headers. Each section is
    parsed into a dict whose keys are the deck fields (in addition to ``freq``
    used for tags). Returns a list of dicts.
    """
    with open(md_path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()

    rows = []
    current = None

    for raw_line in lines:
        stripped = raw_line.strip()

        header_match = _SECTION_RE.match(stripped)
        if header_match:
            if current is not None:
                rows.append(current)
            particle = header_match.group(2).upper()
            tail = header_match.group(3)
            freq = next(
                (value for emoji, value in FREQ_BY_EMOJI.items() if emoji in tail),
                "",
            )
            current = _new_particle_row(particle, freq)
            continue

        if current is None:
            continue  # preamble before the first section

        if not stripped.startswith("|"):
            continue  # not a table row

        cells = _table_cells(stripped)
        if _is_header_or_separator(cells):
            continue
        if len(cells) < 2:
            continue

        _assign_field(current, cells[0], cells[1])

    if current is not None:
        rows.append(current)

    for row in rows:
        row["icon"] = PARTICLES_EMOJI.get(row["particle"].lower(), "")

    return rows


def _new_verb_row(verb):
    """Return an empty note dict for a verb section."""
    return {field: "" for field in VERB_FIELDS} | {"Verbo": verb}


def _assign_verb_field(row, key, value):
    """Map an exact markdown field label onto a verb note field."""
    target = _VERB_FIELD_MAP.get(key.strip())
    if target is None:
        return

    value = value.strip().replace("**", "")
    if value.casefold() in _VERB_EMPTY_VALUES:
        value = ""

    # The section heading supplies the verb when present, matching the
    # particles parser's header-first behavior.
    if target == "Verbo":
        row[target] = row[target] or value
    else:
        row[target] = value


def parse_verbs_md(md_path):
    """Parse the planned verbs markdown format into note dictionaries.

    The format is one section per verb, headed by ``### <n>. <verb>`` and
    containing bullet fields such as ``- Traducción: work``. All twelve labels
    are the exact note-field names from ``INSTRUCCIONES.md``; unknown labels are
    ignored so explanatory markdown can remain in the source file.
    """
    with open(md_path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()

    rows = []
    current = None

    for raw_line in lines:
        stripped = raw_line.strip()
        header_match = _VERB_SECTION_RE.match(stripped)
        if header_match:
            if current is not None:
                rows.append(current)
            current = _new_verb_row(header_match.group(1))
            continue

        if current is None or not stripped.startswith("-"):
            continue

        for field in stripped[1:].strip().split("|"):
            key, separator, value = field.partition(":")
            if separator:
                _assign_verb_field(current, key, value)

    if current is not None:
        rows.append(current)

    return rows


def _new_verb_levels_row(verb, level):
    """Return an empty note dict for a levelled verb section."""
    return {field: "" for field in VERB_FIELDS} | {"Verbo": verb, "nivel": level}


def _assign_verb_levels_field(row, key, value):
    """Map a bold bullet field label onto a levelled verb note field."""
    target = _VERB_FIELD_MAP.get(key.strip())
    if target is None:
        return

    value = value.strip()
    if value.casefold() in _VERB_EMPTY_VALUES:
        value = ""

    # The section heading supplies the verb, matching parse_verbs_md.
    if target == "Verbo":
        row[target] = row[target] or value
    else:
        row[target] = value


def parse_verbs_levels_md(md_path):
    """Parse the levelled verbs markdown format into note dictionaries.

    The file groups entries under ``## NIVEL <level>`` headings and gives each
    verb its own ``## <verb>`` heading followed by bold bullet fields such as
    ``- **Traducción:** work``. All twelve labels are the exact note-field names
    from ``VERB_FIELDS``; unknown labels are ignored so explanatory markdown can
    remain in the source file. Each row also carries the ``nivel`` key used for
    tags and a stable ``guid``.
    """
    with open(md_path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()

    rows = []
    current = None
    level = ""

    for raw_line in lines:
        stripped = raw_line.strip()

        level_match = _VERB_LEVEL_RE.match(stripped)
        if level_match:
            level = level_match.group(1)
            continue

        header_match = _VERB_LEVELS_SECTION_RE.match(stripped)
        if header_match:
            if current is not None:
                rows.append(current)
            current = _new_verb_levels_row(header_match.group(1), level)
            continue

        if current is None:
            continue

        field_match = _VERB_LEVELS_FIELD_RE.match(stripped)
        if field_match:
            _assign_verb_levels_field(
                current, field_match.group(1), field_match.group(2)
            )

    if current is not None:
        rows.append(current)

    for row in rows:
        raw = f"verbo|{row['nivel']}|{row['Verbo']}"
        row["guid"] = hashlib.sha1(raw.encode("utf-8")).hexdigest()

    return rows


CAPTURE_FIELDS = (
    "Término",
    "Frase con hueco",
    "Frase completa",
    "Significado",
    "Pronunciación",
    "Notas",
    "Fuente",
    "Fecha",
)

# Matches a capture header: '### 1. piece of cake' or '### piece of cake'.
_CAPTURE_SECTION_RE = re.compile(r"^###\s+(?:\d+\.\s+)?(.+?)\s*$")
_CAPTURE_FIELD_MAP = {field: field for field in CAPTURE_FIELDS}
_CAPTURE_EMPTY_VALUES = {"", '""', "null", "—", "no aplica"}


def _new_capture_row(term):
    """Return an empty note dict for a capture section."""
    return {field: "" for field in CAPTURE_FIELDS} | {"Término": term}


def _assign_capture_field(row, key, value):
    """Map an exact markdown field label onto a capture note field."""
    target = _CAPTURE_FIELD_MAP.get(key.strip())
    if target is None:
        return

    value = value.strip()
    if value.casefold() in _CAPTURE_EMPTY_VALUES:
        value = ""

    # The heading supplies the term, but an explicit non-empty bullet wins.
    if target == "Término":
        if value:
            row[target] = value
    else:
        row[target] = value


def _capture_guid(row):
    """Return the stable Anki note guid for a capture row.

    The guid is derived from the term, the date and the first 60 characters of
    the full sentence, so rebuilding the deck keeps the same note identity (and
    therefore the scheduling) when unrelated entries change.
    """
    raw = f"{row['Término']}|{row['Fecha']}|{row['Frase completa'][:60]}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def parse_capture_md(md_path):
    """Parse a vocabulary capture markdown file into note dictionaries.

    The format is one section per captured term, headed by ``### <n>. <term>``
    (the number is optional) and containing bullet fields such as
    ``- Significado: pan comido``. The eight labels in ``CAPTURE_FIELDS`` are
    the exact note-field names; unknown labels are ignored so explanatory
    markdown can remain in the source file. Each row also carries a ``guid``
    key that gives the note a stable identity in Anki across rebuilds.
    """
    with open(md_path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()

    rows = []
    current = None

    for raw_line in lines:
        stripped = raw_line.strip()
        header_match = _CAPTURE_SECTION_RE.match(stripped)
        if header_match:
            if current is not None:
                rows.append(current)
            current = _new_capture_row(header_match.group(1))
            continue

        if current is None or not stripped.startswith("-"):
            continue

        key, separator, value = stripped[1:].partition(":")
        if separator:
            _assign_capture_field(current, key, value)

    if current is not None:
        rows.append(current)

    for row in rows:
        row["guid"] = _capture_guid(row)

    return rows


CONNECTOR_FIELDS = (
    "Nivel",
    "Categoria",
    "Oracion_Cloze",
    "Traduccion_Espanol",
    "Contexto_AntiAmbiguedad",
    "Explicacion_Detallada",
    "Contraste_Rivales",
)

_CONNECTOR_FIELD_MAP = {field: field for field in CONNECTOR_FIELDS}
_SLUG_CLEAN_RE = re.compile(r"[^a-z0-9]+")


def _new_connector_row(title):
    """Return an empty note dict for a connector card section."""
    return {field: "" for field in CONNECTOR_FIELDS} | {"title": title}


def _assign_connector_field(row, key, value):
    """Map an exact markdown field label onto a connector note field."""
    target = _CONNECTOR_FIELD_MAP.get(key.strip())
    if target is None:
        return

    value = value.strip()
    if value.casefold() in _CAPTURE_EMPTY_VALUES:
        value = ""
    row[target] = value


def _tag_slug(value):
    """Slugify a category label for use as an Anki tag value.

    The first segment (before ``:``, ``(`` or ``·``) is lowercased, stripped of
    accents and reduced to ``[a-z0-9]`` words joined by hyphens.
    """
    segment = re.split(r"[:·(]", value, maxsplit=1)[0]
    decomposed = unicodedata.normalize("NFKD", segment.casefold())
    ascii_only = decomposed.encode("ascii", "ignore").decode("ascii")
    return _SLUG_CLEAN_RE.sub("-", ascii_only).strip("-")


def _connector_guid(row):
    """Return the stable Anki note guid for a connector row."""
    raw = f"conector|{row['title']}|{row['Oracion_Cloze'][:60]}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def parse_connectors_md(md_path):
    """Parse the connectors markdown format into note dictionaries.

    One section per card, headed by ``### <n>. <title>`` and containing bullet
    fields such as ``- Oracion_Cloze: {{c1::Despite}} the rain, ...``. The seven
    labels in ``CONNECTOR_FIELDS`` are the exact note-field names; unknown
    labels are ignored so explanatory markdown can remain in the source. Each
    row also carries the derived ``Conector``/``Familia``/``Pista`` fields, the
    ``nivel_tag``/``cat_tag`` keys used for Anki tags, and a stable ``guid``.
    """
    with open(md_path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()

    rows = []
    current = None

    for raw_line in lines:
        stripped = raw_line.strip()
        header_match = _CAPTURE_SECTION_RE.match(stripped)
        if header_match:
            if current is not None:
                rows.append(current)
            current = _new_connector_row(header_match.group(1))
            continue

        if current is None or not stripped.startswith("-"):
            continue

        key, separator, value = stripped[1:].partition(":")
        if separator:
            _assign_connector_field(current, key, value)

    if current is not None:
        rows.append(current)

    for row in rows:
        row["guid"] = _connector_guid(row)
        row["Conector"] = row["title"]
        familia, _, pista = row["Categoria"].partition(":")
        row["Familia"] = familia.strip()
        row["Pista"] = pista.strip()
        if row["Nivel"]:
            row["nivel_tag"] = "nivel::" + row["Nivel"]
        slug = _tag_slug(row["Categoria"])
        if slug:
            row["cat_tag"] = "cat::" + slug

    return rows


QA_FLASHCARD_FIELDS = (
    "ConceptID",
    "Module",
    "Subcategory",
    "Category",
    "Term",
    "Translation",
    "ConceptQuestion",
    "DefinitionES",
    "Example",
    "ApplicationQuestion",
    "Scenario",
    "Explanation",
    "TechnicalEnglish",
    "SimpleEnglish",
    "Audio",
    "Priority",
)

# QA flashcards document: '### 001. Flaky Test', '#### QA-001-A · ...'.
_QA_CONCEPT_RE = re.compile(r"^###\s+(\d{3})\.\s+(.+?)\s*$")
_QA_CARD_RE = re.compile(r"^####\s+QA-(\d{3})-([AB])\s*·")
_QA_META_RE = re.compile(r"^\*\*([^*\n]+):\*\*\s*(.*?)\s*$")
_QA_BLOCK_RE = re.compile(r"^\*\*([^*\n:]+?)\*\*\s*$")
_QA_PRIORITY_RE = re.compile(r"\*\*Prioridad:\*\*\s*(P\d)")
_QA_MODULE_RE = re.compile(r"\*\*Módulo:\*\*\s*(.+?)\s*$")

# Concept, Technical English and Simple English are shared by cards A and B
# and must stay identical inside one concept.
_QA_SHARED_BLOCKS = ("CONCEPTO", "TECHNICAL ENGLISH", "SIMPLE ENGLISH")


def _escape_qa_text(value):
    """Escape plain text for an Anki field (the source carries no HTML)."""
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _parse_qa_card(lines):
    """Parse one card subsection into its meta labels and free-text blocks."""
    meta = {}
    blocks = {}
    current = None
    buffer = []

    def flush():
        if current is not None:
            blocks[current] = "\n".join(buffer).strip()

    for line in lines:
        if line.strip() == "---":
            flush()
            current = None
            buffer = []
            continue

        meta_match = _QA_META_RE.match(line)
        if meta_match:
            flush()
            current = None
            buffer = []
            meta[meta_match.group(1).strip()] = meta_match.group(2).strip()
            continue

        block_match = _QA_BLOCK_RE.match(line)
        if block_match:
            flush()
            current = block_match.group(1).strip()
            buffer = []
            continue

        if current is not None:
            buffer.append(line)

    flush()
    return meta, blocks


def _qa_value(mapping, key, concept_id, where):
    """Return a required non-empty value or raise a diagnostic error."""
    value = mapping.get(key, "").strip()
    if not value:
        raise ValueError(f"{concept_id}: missing {key!r} in {where}")
    return value


def _qa_row(digits, title, section):
    """Build one QA flashcard note row from a concept section."""
    concept_id = f"QA-{digits}"
    card_starts = [i for i, line in enumerate(section) if _QA_CARD_RE.match(line)]
    card_matches = [_QA_CARD_RE.match(section[i]) for i in card_starts]
    if (
        len(card_starts) != 2
        or [match.group(2) for match in card_matches] != ["A", "B"]
        or any(match.group(1) != digits for match in card_matches)
    ):
        raise ValueError(f"{concept_id}: expected card subsections A and B")

    header = "\n".join(section[: card_starts[0]])
    card_a = section[card_starts[0] : card_starts[1]]
    card_b = section[card_starts[1] :]

    priority_match = _QA_PRIORITY_RE.search(header)
    module_match = _QA_MODULE_RE.search(header)
    if not priority_match or not module_match:
        raise ValueError(f"{concept_id}: missing Prioridad or Módulo header")

    meta_a, blocks_a = _parse_qa_card(card_a)
    meta_b, blocks_b = _parse_qa_card(card_b)

    term = _qa_value(meta_a, "Término", concept_id, "card A")
    title_value = _qa_value(meta_a, "Título", concept_id, "card A")
    if term != title_value or term != title:
        raise ValueError(
            f"{concept_id}: inconsistent term ({term!r} / {title_value!r} / {title!r})"
        )

    translation = _qa_value(meta_a, "Traducción", concept_id, "card A")
    full_name = meta_a.get("Nombre completo", "").strip()
    if full_name:
        translation = f"{translation} ({full_name})"

    for key in ("Término", "Traducción", "Nombre completo"):
        if meta_b.get(key, "").strip() != meta_a.get(key, "").strip():
            raise ValueError(f"{concept_id}: {key!r} differs between cards A and B")
    for key in _QA_SHARED_BLOCKS:
        if _qa_value(blocks_b, key, concept_id, "card B") != _qa_value(
            blocks_a, key, concept_id, "card A"
        ):
            raise ValueError(f"{concept_id}: {key!r} block differs between cards A and B")

    row = {
        "ConceptID": concept_id,
        "Module": _escape_qa_text(_qa_value(meta_a, "Encabezado", concept_id, "card A")),
        "Subcategory": "",
        "Category": _escape_qa_text(_qa_value(meta_a, "Categoría", concept_id, "card A")),
        "Term": _escape_qa_text(term),
        "Translation": _escape_qa_text(translation),
        "ConceptQuestion": _escape_qa_text(
            _qa_value(meta_a, "Pregunta", concept_id, "card A")
        ),
        "DefinitionES": _escape_qa_text(
            _qa_value(blocks_a, "CONCEPTO", concept_id, "card A")
        ),
        "Example": _escape_qa_text(
            _qa_value(blocks_a, "EJEMPLO PRÁCTICO", concept_id, "card A")
        ),
        "ApplicationQuestion": _escape_qa_text(
            _qa_value(meta_b, "Pregunta", concept_id, "card B")
        ),
        "Scenario": _escape_qa_text(
            _qa_value(blocks_b, "ESCENARIO PRÁCTICO", concept_id, "card B")
        ),
        "Explanation": _escape_qa_text(
            _qa_value(blocks_b, "¿POR QUÉ ES CORRECTO?", concept_id, "card B")
        ),
        "TechnicalEnglish": _escape_qa_text(
            _qa_value(blocks_a, "TECHNICAL ENGLISH", concept_id, "card A")
        ),
        "SimpleEnglish": _escape_qa_text(
            _qa_value(blocks_a, "SIMPLE ENGLISH", concept_id, "card A")
        ),
        "Audio": "",
        "Priority": priority_match.group(1),
        "guid": hashlib.sha1(f"qa-es|{concept_id}".encode("utf-8")).hexdigest(),
        "priority_tag": "priority::" + priority_match.group(1),
    }
    module_slug = _tag_slug(row["Module"])
    if module_slug:
        row["module_tag"] = "module::" + module_slug
    return row


def parse_qa_flashcards_md(md_path):
    """Parse the QA flashcards source into note dictionaries.

    The document holds one ``### <number>. <Term>`` section per concept. Each
    section contains a comprehension card (``#### QA-<id>-A``) and an
    application card (``#### QA-<id>-B``); one note row is returned per concept
    because the deck config defines both as card types of the same note type.
    """
    with open(md_path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()

    rows = []
    index = 0
    while index < len(lines):
        concept_match = _QA_CONCEPT_RE.match(lines[index])
        if not concept_match:
            index += 1
            continue

        end = index + 1
        while end < len(lines):
            if _QA_CONCEPT_RE.match(lines[end]) or lines[end].startswith("## "):
                break
            end += 1

        rows.append(
            _qa_row(
                concept_match.group(1),
                concept_match.group(2).strip(),
                lines[index:end],
            )
        )
        index = end

    return rows


QA_EN_FIELDS = (
    "ConceptID",
    "Module",
    "ApplicationModule",
    "Subcategory",
    "Category",
    "Term",
    "ConceptQuestion",
    "CoreConcept",
    "Example",
    "ExampleHighlights",
    "ApplicationQuestion",
    "Scenario",
    "ScenarioHighlights",
    "Explanation",
    "TechnicalDefinition",
    "KeyTakeaway",
    "Audio",
    "Priority",
)

_QA_EN_REQUIRED = (
    "ConceptID",
    "Module",
    "ApplicationModule",
    "Category",
    "Term",
    "ConceptQuestion",
    "CoreConcept",
    "Example",
    "ApplicationQuestion",
    "Scenario",
    "Explanation",
    "TechnicalDefinition",
    "KeyTakeaway",
    "Priority",
)


def parse_qa_en_tsv(tsv_path):
    """Parse the English QA TSV export into note dictionaries.

    The file is an Anki-ready tab-separated export with ``#`` directives and a
    ``#columns`` header. Values already contain the intended HTML (inline
    ``<code>`` and optional highlight chips), so they are passed through
    unchanged. Each row also carries a stable ``guid`` and Anki tags.
    """
    header = None
    rows = []
    with open(tsv_path, encoding="utf-8", newline="") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.rstrip("\r\n")
            if line.startswith("#columns:"):
                header = line.split(":", 1)[1].split("\t")
                continue
            if not line or line.startswith("#"):
                continue
            if header is None:
                raise ValueError(
                    f"{tsv_path}:{line_number}: data row before #columns header"
                )
            values = line.split("\t")
            if len(values) != len(header):
                raise ValueError(
                    f"{tsv_path}:{line_number}: {len(values)} columns, "
                    f"expected {len(header)}"
                )
            rows.append(dict(zip(header, values)))

    if header is None:
        raise ValueError(f"{tsv_path}: missing #columns header")
    if tuple(header) != QA_EN_FIELDS:
        raise ValueError(f"{tsv_path}: unexpected columns: {header!r}")

    seen = set()
    for index, row in enumerate(rows, start=1):
        concept_id = row.get("ConceptID", "")
        if concept_id in seen:
            raise ValueError(f"{tsv_path}: duplicate ConceptID {concept_id!r}")
        seen.add(concept_id)
        for field in _QA_EN_REQUIRED:
            if not row.get(field, "").strip():
                raise ValueError(
                    f"{tsv_path}: row {index} ({concept_id}): missing {field}"
                )
        row["guid"] = hashlib.sha1(
            f"qa-en|{concept_id}".encode("utf-8")
        ).hexdigest()
        row["priority_tag"] = "priority::" + row["Priority"]
        module_slug = _tag_slug(row["Module"])
        if module_slug:
            row["module_tag"] = "module::" + module_slug

    return rows


PARSERS = {
    "particles_md": parse_particles_md,
    "verbs_md": parse_verbs_md,
    "verbs_levels_md": parse_verbs_levels_md,
    "capture_md": parse_capture_md,
    "connectors_md": parse_connectors_md,
    "qa_flashcards_md": parse_qa_flashcards_md,
    "qa_en_tsv": parse_qa_en_tsv,
}


def parse(parser_name, md_path):
    """Parse a data source using a parser registered under ``parser_name``."""
    try:
        parser = PARSERS[parser_name]
    except KeyError as error:
        available = ", ".join(sorted(PARSERS))
        raise ValueError(
            f"Unknown parser {parser_name!r}; available parsers: {available}"
        ) from error
    return parser(md_path)
