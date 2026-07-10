# Ingestion report - ALU

## Fonte

- File: `01_sources/official_lectures/06_alu.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Argomenti principali: ALU, circuiti combinatori, full-adder, ripple carry, sottrazione in CA2, NOR, SLT, BEQ, overflow, segnali di controllo ALU

## Concetti estratti

- ALU come Arithmetic Logic Unit.
- ALU come insieme di circuiti combinatori.
- Operazioni logiche: AND, OR, NOR.
- Operazioni aritmetiche: ADD, SUB.
- Full-adder a 1 bit.
- `CarryIn`, `CarryOut`, `Sum`.
- ALU a 1 bit con multiplexer di selezione.
- Sottrazione in CA2 tramite `a + (b' + 1)`.
- Uso di `Binvert`, `CarryIn`, `Bnegate`.
- Implementazione di NOR tramite De Morgan.
- ALU a 32 bit come catena di ALU a 1 bit.
- Ripple carry.
- SLT tramite sottrazione e segnale `Less`.
- BEQ/BNE tramite sottrazione e segnale `Zero`.
- Overflow e sua influenza su confronti signed.

## Figure e circuiti importanti

- Blocchi base: AND, OR, inverter, mux.
- ALU a 1 bit per AND/OR.
- Full-adder.
- ALU a 1 bit con AND/OR/ADD.
- ALU a 32 bit ripple carry.
- ALU con SLT e overflow.
- ALU per branch e segnale Zero.
- Rappresentazione simbolica della ALU.

## Tabelle e formule importanti

- `CarryOut = a*b + a*CarryIn + b*CarryIn`
- `Sum = a XOR b XOR CarryIn`
- `a - b = a + (b' + 1)`
- `NOR(a,b) = NOT(a OR b) = a' * b'`
- `Zero = NOT(Result0 OR Result1 OR ... OR Result31)`

## Operazioni MIPS collegate

- `and`
- `or`
- `add`
- `sub`
- `nor`
- `slt`
- `beq`
- `bne`

## Regole operative salvate nella KB

- Addizione: `Binvert = 0`, `CarryIn = 0`.
- Sottrazione: `Binvert = 1`, `CarryIn = 1`.
- `Bnegate` puo' unificare inversione di B e CarryIn per sottrazione.
- ALU a 32 bit = 32 ALU a 1 bit collegate in ripple carry.
- Per SLT si sottrae e si usa il confronto sul segno, con attenzione all'overflow.
- Per BEQ si sottrae e si controlla `Zero`.
- Non e' stata inventata una codifica definitiva di `Operation`.

## Possibili domande chiuse

Sono state aggiunte domande su:

- definizione di ALU;
- full-adder;
- `CarryOut`;
- sottrazione in CA2;
- ripple carry;
- NOR e De Morgan;
- SLT;
- BEQ;
- segnale `Zero`.

## Possibili domande aperte

Sono state aggiunte tracce su:

- cos'e' la ALU;
- costruzione ALU a 1 bit;
- full-adder;
- sottrazione nella ALU;
- ripple carry;
- NOR nella ALU;
- SLT;
- BEQ.

## Ambiguita / punti da verificare

- Nella slide 2 compare `Aritmethic Logic Unit`; nelle note e' corretto in `Arithmetic Logic Unit`.
- Nelle slide SLT compare `Set on Less Then`; nelle note e' corretto in `Set on Less Than`.
- Il PDF usa `R-in`/`R-out`; nella KB sono normalizzati come `CarryIn`/`CarryOut`.
- Le slide 7-10 contengono testo OCR dal libro: la KB conserva solo tabella e formule operative.
- La figura `SLT + overflow` va verificata manualmente se serve riprodurre il circuito completo.
- La figura finale del segnale `Zero` va verificata manualmente se serve lo schema esatto.
- La codifica binaria dei segnali `Operation` non e' fissata oltre l'esempio concettuale.

## Collegamenti con lezioni precedenti e successive

- Reti combinatorie: porte logiche, mux, bus.
- Numeri con segno: complemento a 2 e overflow.
- ISA/ASM: istruzioni `add`, `sub`, `slt`, `beq`, `bne`.
- Collegamento futuro con datapath e unita' di controllo.

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Creata nota introduzione ALU.
- [x] Creata nota blocchi base ALU.
- [x] Creata nota ALU 1 bit logica.
- [x] Creata nota full-adder.
- [x] Creata nota ALU 1 bit con AND/OR/ADD.
- [x] Creata nota sottrazione CA2 nella ALU.
- [x] Creata nota NOR/De Morgan nella ALU.
- [x] Creata nota ALU 32 bit ripple carry.
- [x] Creata nota SLT.
- [x] Creata nota BEQ/Zero.
- [x] Creata nota overflow.
- [x] Creata nota controllo ALU.
- [x] Create schede esercizi.
- [x] Create method card.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.

