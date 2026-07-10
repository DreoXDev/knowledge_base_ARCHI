# Big picture di un computer

Fonte: `Lezione1-ISA1-2025.pdf`, slide 5-6. Affidabilita: alta.

Un computer puo essere visto come un sistema composto da:

- processore;
- memoria;
- dispositivi di input;
- dispositivi di output;
- periferiche, come storage, tastiera, mouse, monitor e rete.

Nel processore troviamo datapath, unita di controllo e ALU.

```text
Input  --->  Processor  <-->  Memory
              |
              v
            Output
```

## Tre livelli da distinguere

- ISA: cosa fa la macchina, cioe quali istruzioni espone.
- Assembly: come si programma usando un formato simbolico.
- Hardware/datapath: come la macchina e' realizzata con circuiti.

## Collegamenti

- [[02_cpu_registri_memoria]]
- [[06_assembly_vs_machine_code]]

