# Domanda — Full adder

## Testo della domanda

> **Si descrivano gli ingressi e le uscite di full-adder.**

## Risposta concisa

Il **full adder** somma tre bit: gli addendi \(A\) e \(B\), più il riporto in ingresso \(C_{in}\). Produce il bit di somma \(S\) e il riporto in uscita \(C_{out}\).

\[
S=A\oplus B\oplus C_{in}
\qquad
C_{out}=AB+AC_{in}+BC_{in}
\]

In una ALU a più bit, il \(C_{out}\) di una cella alimenta normalmente il \(C_{in}\) della cella successiva.

## Fonti

- `raw_assets/Mega/2 - Raccolta domande/ARCHI-RA-1819_Zetaexe_DomandeRagionamento.pdf`
- `06_exam_training/open_questions/architettura_concetti_base.md`

## Appendice

**Stato:** verificata.
