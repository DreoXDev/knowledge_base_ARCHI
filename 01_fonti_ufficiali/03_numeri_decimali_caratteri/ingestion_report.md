# Ingestion report - Numeri decimali, virgola mobile e caratteri

## Fonte

- File: `4 - NumeriDecimaliECaratteri.pdf`
- Percorso: `raw_assets/Lezioni Corso/1 - Rappresentazione dell'informazione/4 - NumeriDecimaliECaratteri.pdf`
- Tipo fonte: PDF ufficiale lezioni
- Affidabilita: primaria
- Slide: 45
- Argomenti: virgola fissa, virgola mobile, IEEE 754, errore di approssimazione, ASCII, Unicode, UTF-8

## File creati/aggiornati

- `01_fonti_ufficiali/03_numeri_decimali_caratteri/outline_slide_by_slide.md`
- `01_fonti_ufficiali/03_numeri_decimali_caratteri/formule_e_regole.md`
- `01_fonti_ufficiali/03_numeri_decimali_caratteri/esempi_svolti.md`
- `02_teoria/rappresentazione_numeri_reali.md`
- `02_teoria/virgola_fissa.md`
- `02_teoria/virgola_mobile.md`
- `02_teoria/ieee_754.md`
- `02_teoria/codifica_caratteri.md`
- `03_method_cards/MC_virgola_fissa_conversioni.md`
- `03_method_cards/MC_virgola_mobile_ieee754_decode.md`
- `03_method_cards/MC_ieee754_encode_base.md`
- `03_method_cards/MC_ascii_unicode.md`
- `04_domande_chiuse/filtri/rappresentazione_reali_ieee754.md`
- `04_domande_chiuse/filtri/caratteri_ascii_unicode.md`
- `04_domande_chiuse/bibbia_archi_safe/numeri_reali_e_caratteri.md`
- `05_domande_aperte/numeri_reali_ieee754.md`
- `05_domande_aperte/codifica_caratteri.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `00_index/INDEX.md`

## Concetti fondamentali

- I numeri reali possono essere rappresentati in virgola fissa o in virgola mobile.
- In virgola fissa la posizione della virgola e' implicita e uguale per tutti i numeri.
- La virgola mobile rappresenta numeri molto grandi o molto piccoli usando segno, mantissa, base ed esponente.
- IEEE 754 single precision usa 1 bit di segno, 8 bit di esponente in eccesso 127 e 23 bit di mantissa.
- Nei numeri normalizzati binari il primo `1` della mantissa e' implicito: bit nascosto.
- La floating point introduce approssimazione perche usa un numero limitato di cifre significative.
- ASCII e Unicode sono standard per associare sequenze di bit a caratteri.
- UTF-8 e' una codifica Unicode a lunghezza variabile compatibile con ASCII sui primi 128 caratteri.

## Ambiguita e note di controllo

> Nota di controllo
> La slide 21 descrive l'esempio `-53.5` parlando di "8 bit per l'esponente con segno", mentre le slide 24-26 usano IEEE 754 con esponente in eccesso 127. Nelle note IEEE 754 viene usata la formula standard `X = (-1)^S * (1 + 0.M) * 2^(E - 127)`. L'esempio `-53.5` viene quindi trattato come esempio di normalizzazione e bit nascosto; l'esponente memorizzato IEEE corretto sarebbe `5 + 127 = 132 = 10000100`.

> Nota di controllo
> La slide 29 afferma che `16.777.217` viene approssimato a `16.777.218`. In IEEE 754 round-to-nearest-even il valore `2^24 + 1` e' esattamente a meta tra `2^24` e `2^24 + 2` e viene arrotondato a `16.777.216`. La KB mantiene il punto concettuale sicuro della slide: oltre `2^24`, non tutti gli interi consecutivi sono rappresentabili esattamente.

## Checklist finale

- [x] Creato ingestion report.
- [x] Creato outline slide-by-slide.
- [x] Create note teoriche su virgola fissa, virgola mobile, IEEE 754 e caratteri.
- [x] Create method card per conversioni fixed point.
- [x] Creata method card per decodifica IEEE 754.
- [x] Generate domande chiuse filtrabili.
- [x] Generate risposte aperte sintetiche e complete.
- [x] Aggiornati RAG index e pattern map.
- [x] Collegata questa ingestion alle ingestion precedenti.
- [x] Segnalate ambiguita nelle formule/esempi del PDF.
- [x] Usata la lezione ufficiale come fonte primaria.

