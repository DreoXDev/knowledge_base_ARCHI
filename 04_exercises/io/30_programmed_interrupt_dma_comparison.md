# Esercizio - Confronto Programmed I/O, Interrupt I/O, DMA

Fonte: `Lezione7-IO-Interrupt-2025.pdf`, A.A. 2025-2026.

## Programmed I/O

- periferica passiva;
- CPU controlla e trasferisce;
- CPU bloccata in busy waiting;
- risposta veloce al ready bit.

## Interrupt I/O

- interrupt = evento asincrono;
- periferica invia interrupt request;
- CPU risponde con interrupt acknowledge;
- CPU salva contesto ed esegue procedura di risposta;
- evita busy waiting;
- CPU deve comunque gestire il trasferimento.

## DMA

- usato per trasferire velocemente grandi quantita di dati;
- periferica autonoma nell'accesso alla memoria;
- CPU non interviene nel trasferimento;
- servono due registri aggiuntivi:
  - indirizzo memoria;
  - quantita dati;
- alla fine la periferica invia interrupt di completamento.
