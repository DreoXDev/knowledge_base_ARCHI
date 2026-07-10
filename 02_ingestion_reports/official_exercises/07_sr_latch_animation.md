# Ingestion report - SR-Latch animation

## Fonte

- File: `SR-Latch.ppsx`
- Copia KB: `01_sources/official_exercises/SR-Latch.ppsx`
- Tipo fonte: presentazione/animazione ufficiale o materiale didattico di supporto
- Affidabilita: alta per casi finali e dinamica concettuale
- Argomenti principali: S-R latch, NOR latch, retroazione, stabilita, configurazione proibita

## Slide/casi presenti

- Slide 1: tabella generale con `S`, `R`, `Old_Q`, `Q`, `Q'`.
- Slide 2: `S=0, R=1, Old_Q=1`, reset.
- Slide 3: `S=0, R=1, Old_Q=0`, reset.
- Slide 4: `S=1, R=0, Old_Q=1`, set.
- Slide 5: `S=1, R=0, Old_Q=0`, set.
- Slide 6: `S=1, R=1, Old_Q=1`, configurazione non valida.
- Slide 7: `S=1, R=1, Old_Q=0`, configurazione non valida.

## Concetti estratti

- `Old_Q` e' il valore precedente di `Q`.
- `S=0,R=0` mantiene lo stato precedente.
- `S=0,R=1` produce reset: `Q=0,Q'=1`.
- `S=1,R=0` produce set: `Q=1,Q'=0`.
- `S=1,R=1` produce `Q=0,Q'=0`, configurazione non valida.
- La stabilita va distinta dalla validita: un valore puo' auto-mantenersi ma essere errato perche' viola la complementarieta.

## Tabella SR latch consolidata

| S | R | Old_Q | Q | Q' | Caso |
|---:|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | 1 | hold |
| 0 | 0 | 1 | 1 | 0 | hold |
| 0 | 1 | 0 | 0 | 1 | reset |
| 0 | 1 | 1 | 0 | 1 | reset |
| 1 | 0 | 0 | 1 | 0 | set |
| 1 | 0 | 1 | 1 | 0 | set |
| 1 | 1 | 0 | 0 | 0 | proibito |
| 1 | 1 | 1 | 0 | 0 | proibito |

## Dinamica di stabilizzazione

Il latch usa retroazione: le uscite delle NOR vengono reinserite come ingressi. Uno stato e' stabile se, reinserendo le uscite, le porte NOR producono ancora gli stessi valori.

## Configurazione proibita

`S=1,R=1` non e' un reset valido. Produce:

```text
Q = 0
Q' = 0
```

e quindi viola:

```text
Q' = NOT(Q)
```

## File KB creati/aggiornati

- `03_notes/circuiti/23_sr_latch.md`
- `03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione.md`
- `03_notes/circuiti/24_latch_clock_d_latch.md`
- `04_exercises/circuiti/09_sr_latch_table.md`
- `04_exercises/circuiti/26_sr_latch_casi_animati.md`
- `05_method_cards/circuiti/sr_latch.md`
- `05_method_cards/circuiti/sr_latch_stability.md`
- `06_exam_training/closed_questions/sequenziali_filtri.md`
- `06_exam_training/open_questions/sequenziali_open_questions.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`

## Note da verificare

Il file e' una presentazione `.ppsx` con animazioni. Il testo delle slide e' stato estratto, ma le animazioni non sono state esportate fedelmente in immagini statiche. La KB salva quindi i casi finali e la dinamica concettuale, con TODO di verifica manuale dei passaggi intermedi.
