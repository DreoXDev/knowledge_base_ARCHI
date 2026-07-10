# Ingestion report - Esercitazione 1 Codifica Numeri e Testo

## Fonte

- File: `Esercitazione1-CodificaNumeriTesto.pdf`
- Copia KB: `01_sources/official_exercises/Esercitazione1-CodificaNumeriTesto.pdf`
- Tipo fonte: esercitazione ufficiale / materiale didattico pratico
- Priorita: alta, con risultati numerici verificati
- Pagine: 57

## File creati/aggiornati

- `01_sources/official_exercises/Esercitazione1-CodificaNumeriTesto.pdf`
- `03_notes/01_sistemi_numerici/conversioni_basi.md`
- `03_notes/01_sistemi_numerici/prefissi_binari_memoria.md`
- `03_notes/02_numeri_con_segno/modulo_segno.md`
- `03_notes/02_numeri_con_segno/complemento_a_2.md`
- `03_notes/02_numeri_con_segno/confronto_ms_ca2.md`
- `03_notes/02_numeri_con_segno/eccesso_128.md`
- `03_notes/02_numeri_con_segno/overflow.md`
- `03_notes/03_numeri_reali/virgola_fissa.md`
- `03_notes/03_numeri_reali/ieee754_singola_precisione.md`
- `03_notes/04_codifica_testo/ascii.md`
- `04_exercises/01_codifica_numeri_testo/esercitazione_01_svolta.md`
- `10_rag/method_cards/conversioni_basi.md`
- `10_rag/method_cards/complemento_a_2.md`
- `10_rag/method_cards/overflow_ca2.md`
- `10_rag/method_cards/eccesso_128.md`
- `10_rag/method_cards/virgola_fissa.md`
- `10_rag/method_cards/ieee754_32bit.md`
- `10_rag/method_cards/ascii.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `00_index/INDEX.md`

## Argomenti rafforzati

- Conversioni tra basi e somme in esadecimale.
- Modulo e segno su 8 bit.
- Complemento a 2: codifica, decodifica, estensione del segno, sottrazioni.
- Confronto tra interpretazione MS e CA2.
- Overflow in operazioni con segno.
- Eccesso 128 e collegamento con esponente in eccesso.
- Prefissi binari per capacita di memoria.
- ASCII come codifica di stringhe.
- Virgola fissa e approssimazione.
- IEEE 754 single precision.

## Typo e ambiguita rilevati

### Esercizio 8

L'input binario lungo in CA2 non risulta leggibile nell'estrazione testuale. La soluzione mostra il calcolo `-2^9 + 2^3 + 2^2 = -500`; il valore finale e' quindi registrato come verificato rispetto al calcolo, ma l'input originale resta da controllare visivamente se necessario.

### Esercizio 10

I dettagli grafici della somma e dei riporti non risultano leggibili nell'estrazione testuale. Il risultato aritmetico `53 - 35 = 18` e la procedura CA2 sono verificati.

### Esercizio 14

Nel testo viene chiesto `122_8 = ?_5`, ma nella soluzione finale compare probabilmente `123_8`. Verifica:

```text
122_8 = 1*64 + 2*8 + 2 = 82_10
82_10 = 312_5
```

Quindi la conversione corretta e' `122_8 = 312_5`.

### Esercizio 20

Il testo parla di 8 bit per parte intera e 8 bit per parte decimale. La soluzione cita anche il segno, ma il risultato finale non mostra un bit di segno separato. La KB mantiene la convenzione del PDF: 8 bit per parte intera e 8 per parte frazionaria.

### Esercizio 22

La normalizzazione viene riscritta in modo pulito come trasformazione nella forma `1.xxxxx * 2^e`.

## Checklist

- [x] PDF copiato in `01_sources/official_exercises/`.
- [x] Report creato.
- [x] Esercizi riscritti in forma pulita.
- [x] Method card operative create.
- [x] Note pratiche aggiornate/create.
- [x] RAG index aggiornato.
- [x] Pattern map aggiornata.
- [x] Ambiguita e typo segnalati.

