"""Formatting helpers shared by generated Flashcards Desktop decks."""

from __future__ import annotations

import re


def clean_text(value: str) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = re.sub(r"[ \t]+\n", "\n", value)
    value = re.sub(r"\n{3,}", "\n\n", value)
    return value.strip()


def has_final_punctuation(value: str) -> bool:
    stripped = value.rstrip()
    if stripped.endswith((".", ":", ";", "!", "?", "`")):
        return True
    if stripped.endswith((")", "]")) and len(stripped) > 1:
        return stripped[-2] in ".:;!?"
    return False


def punctuate(value: str) -> str:
    stripped = value.rstrip()
    if not stripped or has_final_punctuation(stripped):
        return value
    if stripped.endswith(("$$", "|")):
        return value
    return stripped + "."


def format_markdown_answer(value: str) -> str:
    """Normalize open-card answers for readability inside JSON strings."""

    text = clean_text(value)
    lines = text.splitlines()
    formatted: list[str] = []
    in_code = False
    in_math = False

    def append_blank() -> None:
        if formatted and formatted[-1] != "":
            formatted.append("")

    for raw_line in lines:
        line = raw_line.rstrip()
        stripped = line.strip()

        if stripped.startswith("```"):
            append_blank()
            formatted.append(stripped)
            in_code = not in_code
            continue

        if stripped == "$$":
            append_blank()
            formatted.append(stripped)
            in_math = not in_math
            continue

        if in_code or in_math:
            formatted.append(line)
            continue

        if not stripped:
            append_blank()
            continue

        if stripped in {"---", "***", "___"}:
            append_blank()
            continue

        if stripped.startswith("|"):
            if formatted and not formatted[-1].startswith("|"):
                append_blank()
            formatted.append(stripped)
            continue

        if re.fullmatch(r"\*\*[^*]+:\*\*", stripped):
            append_blank()
            formatted.append(stripped)
            append_blank()
            continue

        if re.fullmatch(r"\*\*[^*]+\*\*", stripped):
            append_blank()
            formatted.append(stripped[:-2] + ":**")
            append_blank()
            continue

        bullet = re.match(r"^(-\s+)(.+)$", stripped)
        if bullet:
            if formatted and formatted[-1] != "" and not formatted[-1].startswith(("- ", "  - ")):
                append_blank()
            body = bullet.group(2).strip()
            body = re.sub(r"^(\*\*[^*]+\*\*)$", r"\1:", body)
            if not body.endswith(":"):
                body = punctuate(body)
            formatted.append(f"- {body}")
            continue

        numbered = re.match(r"^(\d+)[.)]\s+(.+)$", stripped)
        if numbered:
            if formatted and formatted[-1] != "" and not formatted[-1].startswith(("1. ", "2. ", "3. ", "4. ", "5. ")):
                append_blank()
            body = punctuate(numbered.group(2).strip())
            formatted.append(f"{numbered.group(1)}. {body}")
            continue

        indented = re.match(r"^\s{2,}(.+)$", line)
        if indented:
            body = punctuate(indented.group(1).strip())
            formatted.append(f"  - {body}")
            continue

        if formatted and formatted[-1].startswith(("- ", "  - ")):
            append_blank()
        formatted.append(punctuate(stripped))

    return clean_text("\n".join(formatted))
