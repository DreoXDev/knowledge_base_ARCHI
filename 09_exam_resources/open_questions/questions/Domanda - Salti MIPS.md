# Domanda — Salti MIPS

## Testo della domanda

> **Si illustrino le differenze tra salto condizionato e non condizionato.**
>
> **Si descrivano le differenze tra salto assoluto e relativo.**
>
> **Si descrivano le differenze tra le istruzioni MIPS `j` e `jr`.**
>
> **Si indichi lo spazio di indirizzamento raggiungibile con il campo immediato di `beq` e con il campo indirizzo di `j`.**

## Risposta concisa

Un salto condizionato cambia il PC soltanto se una condizione è vera; un salto non condizionato lo cambia sempre. Un salto relativo codifica uno spiazzamento rispetto al PC, utile per branch locali; uno assoluto fornisce direttamente, o quasi direttamente, la destinazione.

In MIPS, `beq` confronta due registri e, se uguali, usa l'immediato firmato di 16 bit, esteso e moltiplicato per 4, rispetto a `PC+4`: l'intervallo è circa \(\pm 2^{17}\) byte. `j` usa 26 bit: l'indirizzo è formato con i 4 bit alti di `PC+4`, il campo di 26 bit e due zeri finali, quindi raggiunge \(2^{28}\) byte nella stessa regione da 256 MiB. `j` usa la destinazione codificata nell'istruzione, mentre `jr rs` carica il PC dal valore contenuto nel registro `rs`, utile per ritorni e puntatori a funzione.

## Fonti

- `raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf`
- `06_exam_training/open_questions/istruzioni_mips_open_questions.md`

## Appendice

**Stato:** verificata.
