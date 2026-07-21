# Domanda — Complemento a due e overflow

## Testo della domanda

> **Si descriva la codifica dei numeri con segno in complemento a due e come si riconosce un overflow nella somma.**

## Risposta concisa

Con n bit, il complemento a due rappresenta l'intervallo da -2^(n-1) a 2^(n-1)-1. I numeri non negativi coincidono con il binario ordinario; il negativo di x si ottiene invertendo i bit di x e aggiungendo uno. Nell'addizione si ha overflow solo sommando due operandi con lo stesso segno e ottenendo un risultato di segno opposto; equivalentemente, il riporto in ingresso al bit di segno è diverso da quello in uscita.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf
- 04_open_questions/sistemi_numerici_open_questions.md

## Appendice

**Stato:** verificata.
