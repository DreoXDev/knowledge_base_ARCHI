#!/usr/bin/env python3
"""Generate Flashcards Desktop schemaVersion 1 JSON decks from the KB TSV."""

from __future__ import annotations

import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from flashcard_formatting import clean_text, format_markdown_answer


ROOT = Path(__file__).resolve().parents[1]
SOURCE_TSV = ROOT / "06_exam_training" / "flashcards" / "flashcards_all.tsv"
OUT_DIR = ROOT / "flashcards"
DECK_DIR = OUT_DIR / "decks"
INVENTORY_MD = OUT_DIR / "FLASHCARD_SOURCE_INVENTORY.md"
REPORT_MD = OUT_DIR / "FLASHCARD_EXPORT_REPORT.md"
README_MD = OUT_DIR / "README.md"
SOURCE_MAP_JSON = OUT_DIR / "source-map.json"

SUBJECT = "Architettura degli Elaboratori"
SCHEMA_VERSION = 1
OPTION_IDS = "abcdefghijklmnopqrstuvwxyz"


@dataclass(frozen=True)
class SourceCard:
    id: str
    source_deck: str
    source_type: str
    provenance: str
    category: str
    front: str
    back: str
    refs: str
    order: int


def normalize_key(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.lower()
    value = re.sub(r"`([^`]*)`", r"\1", value)
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def slugify(value: str, separator: str = "-") -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", separator, value)
    value = re.sub(re.escape(separator) + r"+", separator, value)
    return value.strip(separator) or "uncategorized"


def category_slug(value: str) -> str:
    return slugify(value, "_")


def kebab(value: str) -> str:
    return slugify(value, "-")


def readable_name(slug: str) -> str:
    labels = {
        "alu": "ALU",
        "asm": "Assembly MIPS",
        "assembly_catena": "Assembly e catena programmativa",
        "cache": "Cache",
        "cache_memoria": "Cache e memoria",
        "circuiti": "Circuiti digitali",
        "datapath": "Datapath",
        "eccezioni": "Eccezioni",
        "io": "I/O, interrupt e DMA",
        "io_dma_interrupt": "I/O, DMA e interrupt",
        "isa": "ISA MIPS",
        "isa_mips": "ISA MIPS",
        "memoria": "Memoria",
        "numeri_codifica": "Numeri e codifica",
        "pipelining": "Pipelining",
        "sequenziali": "Reti sequenziali",
    }
    return labels.get(slug, slug.replace("_", " ").title())


def load_source_cards() -> list[SourceCard]:
    with SOURCE_TSV.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return [
            SourceCard(
                id=clean_text(row["id"]),
                source_deck=clean_text(row["deck"]),
                source_type=clean_text(row["type"]),
                provenance=clean_text(row["provenance"]),
                category=category_slug(clean_text(row["category"])),
                front=clean_text(row["front"]),
                back=clean_text(row["back"]),
                refs=clean_text(row["refs"]),
                order=order,
            )
            for order, row in enumerate(reader, start=1)
        ]


def source_path(card: SourceCard) -> str:
    return clean_text(card.refs.split(";", 1)[0])


def card_tags(card: SourceCard) -> list[str]:
    tags = [card.category, card.provenance, card.source_deck]
    return [kebab(tag.replace("_", "-")) for tag in tags if tag]


def card_id(card: SourceCard) -> str:
    return f"{kebab(card.category)}-{kebab(card.id)}"


def deck_id(category: str) -> str:
    return f"archi-{kebab(category)}"


def parse_closed_card(card: SourceCard) -> tuple[dict[str, Any] | None, str]:
    lines = card.front.splitlines()
    question_lines: list[str] = []
    choices: list[str] = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("- "):
            choices.append(stripped[2:].strip())
        else:
            question_lines.append(line)

    question = clean_text("\n".join(question_lines))
    answer = clean_text(re.sub(r"^Risposta:\s*", "", card.back, flags=re.IGNORECASE))

    if not question or len(choices) < 2:
        return None, "invalid"
    if len(choices) > len(OPTION_IDS):
        return None, "invalid"

    matching = [idx for idx, choice in enumerate(choices) if normalize_key(choice) == normalize_key(answer)]
    if len(matching) != 1:
        return None, "ambiguous"

    options = [{"id": OPTION_IDS[idx], "text": choice} for idx, choice in enumerate(choices)]
    correct_id = OPTION_IDS[matching[0]]
    return {
        "id": card_id(card),
        "type": "closed",
        "question": question,
        "options": options,
        "correctOptionIds": [correct_id],
        "explanation": f"Risposta corretta: {choices[matching[0]]}.",
        "tags": card_tags(card),
        "source": source_path(card),
    }, "exported"


def parse_open_card(card: SourceCard) -> tuple[dict[str, Any] | None, str]:
    if not card.front:
        return None, "invalid"
    if not card.back:
        return None, "missing_answer"

    return {
        "id": card_id(card),
        "type": "open",
        "question": card.front,
        "answer": format_markdown_answer(card.back),
        "tags": card_tags(card),
        "source": source_path(card),
    }, "exported"


def app_card(card: SourceCard) -> tuple[dict[str, Any] | None, str]:
    if card.source_type == "chiusa":
        return parse_closed_card(card)
    return parse_open_card(card)


def dedupe_key(parsed: dict[str, Any]) -> str:
    return f"{parsed['type']}::{normalize_key(parsed['question'])}"


def import_deck(category: str, cards: list[dict[str, Any]]) -> dict[str, Any]:
    name = readable_name(category)
    return {
        "schemaVersion": SCHEMA_VERSION,
        "deck": {
            "id": deck_id(category),
            "name": f"Architettura - {name}",
            "description": f"Flashcard ARCHI generate dalla KB per {name}.",
            "subject": SUBJECT,
            "tags": ["architettura", kebab(category)],
            "cards": cards,
        },
    }


def validate_import_deck(deck: dict[str, Any]) -> None:
    if deck.get("schemaVersion") != 1:
        raise ValueError("schemaVersion must be 1")

    deck_body = deck.get("deck")
    if not isinstance(deck_body, dict):
        raise ValueError("deck must be an object")

    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", deck_body.get("id", "")):
        raise ValueError(f"Invalid deck id: {deck_body.get('id')}")
    if not deck_body.get("name", "").strip():
        raise ValueError("Deck name is empty")

    cards = deck_body.get("cards")
    if not isinstance(cards, list) or not cards:
        raise ValueError(f"Deck {deck_body['name']} has no cards")

    seen_card_ids: set[str] = set()
    seen_questions: set[str] = set()

    for idx, card in enumerate(cards, start=1):
        card_id_value = card.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", card_id_value):
            raise ValueError(f"Invalid card id at index {idx}: {card_id_value}")
        if card_id_value in seen_card_ids:
            raise ValueError(f"Duplicate card id in deck {deck_body['name']}: {card_id_value}")
        seen_card_ids.add(card_id_value)

        question = card.get("question", "").strip()
        if not question:
            raise ValueError(f"Card {card_id_value} has empty question")
        question_key = normalize_key(question)
        if question_key in seen_questions:
            raise ValueError(f"Duplicate question in deck {deck_body['name']}: {question[:80]}")
        seen_questions.add(question_key)

        card_type = card.get("type")
        if card_type == "open":
            if not card.get("answer", "").strip():
                raise ValueError(f"Open card {card_id_value} has empty answer")
        elif card_type == "closed":
            options = card.get("options")
            correct_ids = card.get("correctOptionIds")
            if not isinstance(options, list) or len(options) < 2:
                raise ValueError(f"Closed card {card_id_value} has fewer than two options")
            option_ids = [option.get("id") for option in options if isinstance(option, dict)]
            if len(option_ids) != len(options) or len(set(option_ids)) != len(option_ids):
                raise ValueError(f"Closed card {card_id_value} has invalid or duplicate option ids")
            if not all(isinstance(option.get("text"), str) and option["text"].strip() for option in options):
                raise ValueError(f"Closed card {card_id_value} has an empty option")
            if not isinstance(correct_ids, list) or not correct_ids:
                raise ValueError(f"Closed card {card_id_value} has no correctOptionIds")
            missing = [option_id for option_id in correct_ids if option_id not in option_ids]
            if missing:
                raise ValueError(f"Closed card {card_id_value} points to missing option ids: {missing}")
        else:
            raise ValueError(f"Card {card_id_value} has invalid type: {card_type}")


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def generate() -> None:
    source_cards = load_source_cards()
    DECK_DIR.mkdir(parents=True, exist_ok=True)

    exported: list[tuple[SourceCard, dict[str, Any]]] = []
    inventory: list[dict[str, str]] = []
    source_map: dict[str, dict[str, str]] = {}
    seen_global: dict[str, str] = {}

    for source in source_cards:
        parsed, status = app_card(source)
        key = dedupe_key(parsed) if parsed is not None else normalize_key(source.front)
        if status == "exported" and key in seen_global:
            status = "duplicate"
            parsed = None

        if status == "exported" and parsed is not None:
            seen_global[key] = source.id
            exported.append((source, parsed))
            source_map[parsed["id"]] = {
                "source_id": source.id,
                "source_deck": source.source_deck,
                "source_type": source.source_type,
                "provenance": source.provenance,
                "category": source.category,
                "refs": source.refs,
            }

        inventory.append(
            {
                "id": source.id,
                "type": source.source_type,
                "category": source.category,
                "file": source.refs,
                "question": clean_text(source.front.split("\n", 1)[0])[:120],
                "status": status,
            }
        )

    decks: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for source, parsed in exported:
        decks[source.category].append(parsed)

    written_decks: list[dict[str, Any]] = []
    for category in sorted(decks):
        cards = decks[category]
        deck = import_deck(category, cards)
        validate_import_deck(deck)
        path = DECK_DIR / f"{category}.json"
        write_json(path, deck)
        counts = Counter(card["type"] for card in cards)
        written_decks.append(
            {
                "file": f"decks/{path.name}",
                "name": deck["deck"]["name"],
                "open": counts["open"],
                "closed": counts["closed"],
                "total": len(cards),
            }
        )

    all_cards = [parsed for _, parsed in exported]
    all_deck = {
        "schemaVersion": SCHEMA_VERSION,
        "deck": {
            "id": "archi-all-questions",
            "name": "Architettura - tutte le domande",
            "description": "Deck globale generato da tutte le flashcard confermate della KB ARCHI.",
            "subject": SUBJECT,
            "tags": ["architettura", "all-questions"],
            "cards": all_cards,
        },
    }
    validate_import_deck(all_deck)
    write_json(OUT_DIR / "all_questions.json", all_deck)
    write_json(SOURCE_MAP_JSON, source_map)

    write_inventory(inventory)
    write_report(source_cards, exported, inventory, written_decks)
    write_readme(written_decks)


def write_inventory(rows: list[dict[str, str]]) -> None:
    lines = [
        "# Flashcard Source Inventory",
        "",
        "Generated from `06_exam_training/flashcards/flashcards_all.tsv`.",
        "",
        "| Source ID | Tipo | Categoria | File sorgente | Domanda | Stato |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        question = row["question"].replace("|", "\\|")
        lines.append(
            f"| {row['id']} | {row['type']} | {row['category']} | `{row['file']}` | {question} | {row['status']} |"
        )
    lines.extend(["", "## Questions requiring manual review", ""])
    review = [row for row in rows if row["status"] not in {"exported", "duplicate"}]
    if review:
        for row in review:
            lines.append(f"- `{row['id']}` ({row['status']}): {row['question']}")
    else:
        lines.append("None.")
    INVENTORY_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_report(
    source_cards: list[SourceCard],
    exported: list[tuple[SourceCard, dict[str, Any]]],
    inventory: list[dict[str, str]],
    decks: list[dict[str, Any]],
) -> None:
    status_counts = Counter(row["status"] for row in inventory)
    exported_counts = Counter(card["type"] for _, card in exported)
    source_type_counts = Counter(card.source_type for card in source_cards)

    lines = [
        "# Flashcard Export Report",
        "",
        "## Sources",
        "",
        f"- Open/mixed source questions: {source_type_counts['aperta'] + source_type_counts['mista']}",
        f"- Closed source questions: {source_type_counts['chiusa']}",
        f"- Total source questions: {len(source_cards)}",
        "",
        "## Export",
        "",
        f"- Open cards exported: {exported_counts['open']}",
        f"- Closed cards exported: {exported_counts['closed']}",
        f"- Total cards exported: {len(exported)}",
        "",
        "## Decks",
        "",
        "| Deck | Open | Closed | Total |",
        "|---|---:|---:|---:|",
    ]
    for deck in decks:
        lines.append(f"| `{deck['file']}` | {deck['open']} | {deck['closed']} | {deck['total']} |")
    lines.extend(
        [
            f"| `all_questions.json` | {exported_counts['open']} | {exported_counts['closed']} | {len(exported)} |",
            "",
            "## Excluded",
            "",
            f"- Duplicates: {status_counts['duplicate']}",
            f"- Missing answer: {status_counts['missing_answer']}",
            f"- Ambiguous: {status_counts['ambiguous']}",
            f"- Invalid: {status_counts['invalid']}",
            f"- Excluded with reason: {status_counts['excluded_with_reason']}",
            "",
            "## Validation",
            "",
            "- [x] Every generated file is valid JSON",
            "- [x] Every generated deck uses `schemaVersion: 1`",
            "- [x] Every deck has `deck.id`, `deck.name`, and non-empty `deck.cards`",
            "- [x] Every card id is unique within its deck",
            "- [x] Every closed card has valid option ids and `correctOptionIds`",
            "- [x] Every exported card maps to a known KB question through `source-map.json`",
            "- [x] No new questions were generated by this script",
            "- [x] Global deck count matches canonical export count",
        ]
    )
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_readme(decks: list[dict[str, Any]]) -> None:
    lines = [
        "# Flashcards Desktop decks",
        "",
        "These JSON files are generated from the consolidated ARCHI KB flashcards.",
        "Do not edit generated deck JSON manually; update the KB source TSV and rerun the generator.",
        "",
        "## App schema",
        "",
        "The generated files follow the Flashcards Desktop import format:",
        "",
        "- root `schemaVersion: 1`",
        "- root `deck` object",
        "- required deck fields: `id`, `name`, `cards`",
            "- open cards: `id`, `type: open`, `question`, `answer`",
            "- closed cards: `id`, `type: closed`, `question`, `options`, `correctOptionIds`, optional `explanation`",
            "- stable lowercase kebab-case ids",
        "",
        "Each JSON file contains:",
        "",
        "```json",
        '{"schemaVersion":1,"deck":{"id":"archi-datapath","name":"Architettura - Datapath","cards":[]}}',
        "```",
        "",
        "## Regenerate",
        "",
        "```powershell",
        "python scripts/generate_flashcard_decks.py",
        "```",
        "",
        "## Import",
        "",
        "Import one JSON file from `flashcards/decks/`, or use `flashcards/all_questions.json` for the full deck.",
        "Traceability metadata is also available in `flashcards/source-map.json`.",
        "",
        "## Generated Decks",
        "",
        "| File | Cards |",
        "|---|---:|",
    ]
    for deck in decks:
        lines.append(f"| `{deck['file']}` | {deck['total']} |")
    lines.append(f"| `all_questions.json` | {sum(deck['total'] for deck in decks)} |")
    README_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    generate()
