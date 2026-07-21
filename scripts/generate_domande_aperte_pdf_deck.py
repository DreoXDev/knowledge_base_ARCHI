#!/usr/bin/env python3
"""Build a Flashcards Desktop deck from the local Domande Aperte PDF export."""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path
from typing import Any

from flashcard_formatting import clean_text, format_markdown_answer


ROOT = Path(__file__).resolve().parents[1]
SOURCE_MD = Path(
    r"C:\Users\User\Desktop\Obisidian\Main\obsidian-vault\University\Courses\Architettura\Domande Aperte - ChatGPT.md"
)
PDF_SOURCE = "C:/Users/User/Desktop/Domande Aperte.pdf"
OUT = ROOT / "flashcards" / "decks" / "domande_aperte_pdf.json"
SUBJECT = "Architettura degli Elaboratori"


def kebab(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.lower()
    value = value.replace("−", "-")
    value = re.sub(r"`([^`]*)`", r"\1", value)
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return re.sub(r"-+", "-", value).strip("-") or "card"


def strip_heading_prefix(line: str) -> tuple[int, str] | None:
    match = re.match(r"^(#{2,4})\s+(.+?)\s*$", line)
    if not match:
        return None
    return len(match.group(1)), match.group(2).strip()


def infer_tags(text: str) -> list[str]:
    lower = text.lower()
    tags = ["pdf-domande-aperte"]
    mapping = [
        ("cache", "cache"),
        ("dma", "io"),
        ("interrupt", "io"),
        ("interruzion", "io"),
        ("i/o", "io"),
        ("mips", "mips"),
        ("datapath", "datapath"),
        ("pipeline", "pipeline"),
        ("branch", "pipeline"),
        ("registro", "registri"),
        ("register", "registri"),
        ("kernel", "kernel"),
        ("eccezion", "eccezioni"),
        ("overflow", "numeri-codifica"),
        ("complemento", "numeri-codifica"),
        ("virgola mobile", "numeri-codifica"),
        ("full-adder", "circuiti"),
        ("macchine", "circuiti"),
        ("reti combinatorie", "circuiti"),
        ("catena", "catena-programmativa"),
        ("compilatore", "catena-programmativa"),
        ("linker", "catena-programmativa"),
    ]
    for needle, tag in mapping:
        if needle in lower and tag not in tags:
            tags.append(tag)
    return tags


def open_card(id_: str, question: str, answer: str, tags: list[str]) -> dict[str, Any]:
    return {
        "id": id_,
        "type": "open",
        "question": question,
        "answer": format_markdown_answer(answer),
        "tags": tags,
        "source": PDF_SOURCE,
    }


def parse_cards(markdown: str) -> list[dict[str, Any]]:
    lines = markdown.splitlines()
    cards: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    index = 0

    def unique_id(question: str) -> str:
        nonlocal index
        index += 1
        base = f"domande-aperte-pdf-{kebab(question)[:55].strip('-')}"
        candidate = f"{base}-{index:03d}"
        while candidate in seen_ids:
            index += 1
            candidate = f"{base}-{index:03d}"
        seen_ids.add(candidate)
        return candidate

    i = 0
    while i < len(lines):
        parsed = strip_heading_prefix(lines[i])
        if not parsed:
            i += 1
            continue

        level, title = parsed
        if level == 4:
            start = i + 1
            end = start
            while end < len(lines):
                next_parsed = strip_heading_prefix(lines[end])
                if next_parsed and next_parsed[0] <= 4:
                    break
                end += 1
            answer = clean_text("\n".join(lines[start:end]))
            if answer:
                question = title if title.endswith("?") else f"Spiega: {title}"
                cards.append(open_card(unique_id(question), question, answer, infer_tags(title + "\n" + answer)))
            i = end
            continue

        if level == 2:
            block_start = i + 1
            block_end = block_start
            while block_end < len(lines):
                next_parsed = strip_heading_prefix(lines[block_end])
                if next_parsed and next_parsed[0] == 2:
                    break
                block_end += 1

            block = lines[block_start:block_end]
            question = title
            answer_lines = block
            for j, line in enumerate(block):
                block_parsed = strip_heading_prefix(line)
                if block_parsed and block_parsed[0] == 3:
                    possible_question = block_parsed[1]
                    if possible_question.endswith("?") or possible_question.lower().startswith(("si ", "perche", "perché", "in quale")):
                        question = possible_question
                        answer_lines = block[j + 1 :]
                        break

            answer = clean_text("\n".join(answer_lines))
            if answer:
                cards.append(open_card(unique_id(question), question, answer, infer_tags(title + "\n" + question + "\n" + answer)))
            i = block_end
            continue

        i += 1

    return cards


def validate(deck: dict[str, Any]) -> None:
    assert deck["schemaVersion"] == 1
    body = deck["deck"]
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", body["id"])
    assert body["name"].strip()
    assert body["cards"]
    ids: set[str] = set()
    for card in body["cards"]:
        assert card["id"] not in ids, card["id"]
        ids.add(card["id"])
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", card["id"])
        assert card["type"] == "open"
        assert card["question"].strip()
        assert card["answer"].strip()


def main() -> None:
    markdown = SOURCE_MD.read_text(encoding="utf-8")
    cards = parse_cards(markdown)
    deck = {
        "schemaVersion": 1,
        "deck": {
            "id": "archi-domande-aperte-pdf",
            "name": "Architettura - Domande Aperte PDF",
            "description": "Deck generato dalle domande aperte testuali del PDF Domande Aperte.",
            "subject": SUBJECT,
            "tags": ["architettura", "domande-aperte", "pdf"],
            "cards": cards,
        },
    }
    validate(deck)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(deck, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
