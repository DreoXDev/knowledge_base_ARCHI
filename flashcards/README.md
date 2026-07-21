# Flashcards Desktop decks

These JSON files are generated from the consolidated ARCHI KB flashcards.
Do not edit generated deck JSON manually; update the KB source TSV and rerun the generator.

## App schema

The generated files follow the Flashcards Desktop import format:

- root `schemaVersion: 1`
- root `deck` object
- required deck fields: `id`, `name`, `cards`
- open cards: `id`, `type: open`, `question`, `answer`
- closed cards: `id`, `type: closed`, `question`, `options`, `correctOptionIds`, optional `explanation`
- stable lowercase kebab-case ids

Each JSON file contains:

```json
{"schemaVersion":1,"deck":{"id":"archi-datapath","name":"Architettura - Datapath","cards":[]}}
```

## Regenerate

```powershell
python scripts/generate_flashcard_decks.py
```

## Import

Import one JSON file from `flashcards/decks/`, or use `flashcards/all_questions.json` for the full deck.
Traceability metadata is also available in `flashcards/source-map.json`.

## Generated Decks

| File | Cards |
|---|---:|
| `decks/alu.json` | 19 |
| `decks/asm.json` | 71 |
| `decks/assembly_catena.json` | 6 |
| `decks/cache.json` | 60 |
| `decks/cache_memoria.json` | 6 |
| `decks/circuiti.json` | 56 |
| `decks/datapath.json` | 110 |
| `decks/eccezioni.json` | 3 |
| `decks/io.json` | 162 |
| `decks/io_dma_interrupt.json` | 5 |
| `decks/isa.json` | 31 |
| `decks/isa_mips.json` | 8 |
| `decks/memoria.json` | 8 |
| `decks/numeri_codifica.json` | 8 |
| `decks/pipelining.json` | 3 |
| `decks/sequenziali.json` | 37 |
| `all_questions.json` | 593 |
