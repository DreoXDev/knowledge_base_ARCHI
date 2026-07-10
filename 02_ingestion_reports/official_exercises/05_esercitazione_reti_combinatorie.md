# Ingestion report - Esercitazione reti combinatorie

## Fonte

- File: `Esercitazione5_RetiCombinatorie.pdf`
- Copia KB: `01_sources/official_exercises/Esercitazione5_RetiCombinatorie.pdf`
- Tipo fonte: esercitazione ufficiale / materiale docente
- Affidabilita: alta, con verifica manuale delle formule con negazioni
- Area: reti combinatorie, tabelle di verita, somma di prodotti, display a 7 segmenti, NAND universale

## Esercizi presenti

- Esercizi 1-2: riconoscere la funzione logica implementata da un circuito.
- Esercizi 3-4: calcolare la sequenza di output dato un circuito e una tabella di input.
- Esercizi 5-6: ricavare la somma di prodotti da una tabella di verita.
- Esercizio 7: progettare un circuito per display a 7 segmenti.
- Esercizio 8: rappresentare NOT, AND e OR usando solo NAND.
- Quiz finali: multiplexer, decoder, ROM, ALU e componenti della ALU.

## Pattern di esercizio estratti

- funzione logica da circuito;
- sequenza di output da circuito;
- tabella di verita -> somma di prodotti;
- circuito da funzione booleana;
- display a 7 segmenti;
- universalita NAND.

## Formule / risultati importanti

```text
C and (not(not(A) or B))
not(not(not(A) or B) and (C or D))
M = [0,0,0,1,0,1,1,1]
D = not(A) not(B) C + not(A) B not(C) + A not(B) not(C)
NOT(x) = NAND(x,x)
AND(x,y) = NAND(NAND(x,y), NAND(x,y))
OR(x,y) = NAND(NAND(x,x), NAND(y,y))
```

Display a 7 segmenti:

```text
a = d = g = not(input)
b = c = e = f = input
h = 0
```

## Errori noti del libro segnalati

- Pagina B-10: errore nella formula multiplexer.
- Pagina B-11: errore nell'uso di De Morgan.
- Pagina B-12: `D = ...` deve essere somma di prodotti.

## Note da verificare

- Le negazioni nelle formule del PDF sono state trascritte in forma testuale `not(...)`.
- L'esercizio 4 e' stato registrato sia come somma di prodotti ufficiale sia come funzione "almeno due ingressi a 1".
- L'esercizio 6 non e' stato semplificato, perche' l'obiettivo e' la somma canonica di prodotti.

## File della KB creati/aggiornati

- `03_notes/circuiti/03_porte_logiche.md`
- `03_notes/circuiti/07_logiche_due_livelli_pla.md`
- `03_notes/circuiti/29_algebra_booleana_nand.md`
- `03_notes/circuiti/30_errori_noti_libro_reti_combinatorie.md`
- `04_exercises/circuiti/13_riconoscere_funzione_da_circuito.md`
- `04_exercises/circuiti/14_sequenza_output_da_circuito.md`
- `04_exercises/circuiti/15_tabella_verita_somma_prodotti.md`
- `04_exercises/circuiti/16_display_7_segmenti.md`
- `04_exercises/circuiti/17_universalita_nand.md`
- `05_method_cards/circuiti/read_logic_circuit.md`
- `05_method_cards/circuiti/truth_table_to_sop.md`
- `05_method_cards/circuiti/output_sequence_from_circuit.md`
- `05_method_cards/circuiti/display_7_segmenti.md`
- `05_method_cards/circuiti/somma_prodotti.md`
- `05_method_cards/circuiti/porte_logiche.md`
- `06_exam_training/closed_questions/circuiti_filtri.md`
- `06_exam_training/open_questions/circuiti_open_questions.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
