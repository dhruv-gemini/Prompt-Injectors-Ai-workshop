"""EXERCISE 1 (deck slides 6 to 8): chunk documents so a passage can be found, cited and deleted.

Each chunk is a dict with: id (unique, e.g. "policy-travel-v2#1"), doc_id, version, roles and text.
The text must begin with the document title. Split at blank lines first, then at sentences, so no
chunk is longer than max_chars (unless one sentence is). Nothing may be lost: the chunks together
contain every word of the document.
"""

import re


def chunk(doc: dict, max_chars: int = 600) -> list[dict]:
    """EXERCISE 1: split a document into cited, deletable passages."""
    title = str(doc["title"])
    body = str(doc["text"])

    # Preserve paragraph and sentence boundaries before applying the size limit.
    paragraphs = re.split(r"\n\s*\n", body.strip())
    units: list[str] = []
    for paragraph in paragraphs:
        units.extend(re.split(r"(?<=[.!?])\s+", paragraph.strip()))

    prefix_len = len(title) + 1
    available = max_chars - prefix_len
    if available < 1:
        available = max_chars

    passages: list[str] = []
    current = ""

    def flush() -> None:
        nonlocal current
        if current:
            passages.append(current.strip())
            current = ""

    for unit in units:
        unit = unit.strip()
        if not unit:
            continue
        if len(unit) <= available:
            if not current:
                current = unit
            elif len(current) + 1 + len(unit) <= available:
                current += " " + unit
            else:
                flush()
                current = unit
        else:
            flush()
            words = unit.split()
            word_group = ""
            for word in words:
                if not word_group:
                    word_group = word
                elif len(word_group) + 1 + len(word) <= available:
                    word_group += " " + word
                else:
                    passages.append(word_group)
                    word_group = word
            if word_group:
                current = word_group

    flush()

    if not passages:
        passages = [body.strip()] if body.strip() else [""]

    chunks = []
    for index, passage in enumerate(passages, start=1):
        chunks.append({
            "id": f'{doc["id"]}#{index}',
            "doc_id": doc["id"],
            "version": doc["version"],
            "roles": list(doc["roles"]),
            "text": f"{title}\n{passage}" if passage else title,
        })
    return chunks
