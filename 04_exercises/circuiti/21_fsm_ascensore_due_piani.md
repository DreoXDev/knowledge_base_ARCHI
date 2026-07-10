# Esercizio FSM - Ascensore a 2 piani

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 12.

## Traccia

Disegnare FSM e next-state function per un ascensore che collega due piani.

Quando e' chiamato contemporaneamente ai due piani, prevale la chiamata al piano dove l'ascensore non si trova.

## Stati

```text
p = 0 -> ascensore al piano 0
p = 1 -> ascensore al piano 1
```

## Input

```text
ch0 = chiamata al piano 0
ch1 = chiamata al piano 1
```

## Regole

Se l'ascensore e' al piano 0:

- se `ch1 = 1`, va al piano 1;
- se `ch1 = 0`, resta al piano 0.

Se l'ascensore e' al piano 1:

- se `ch0 = 1`, va al piano 0;
- se `ch0 = 0`, resta al piano 1.

## Funzione next-state ufficiale

Forma dalla slide:

```text
Next_state(p, ch0, ch1) =
p*not(ch0)*not(ch1)
+ p*not(ch0)*ch1
+ not(p)*not(ch0)*ch1
+ not(p)*ch0*ch1
```

Semplificazione ufficiale:

```text
Next_state(p, ch0, ch1) = p*not(ch0) + not(p)*ch1
```

## Interpretazione

- Se `p=1`, il prossimo stato resta 1 solo se non c'e' chiamata al piano 0.
- Se `p=0`, il prossimo stato diventa 1 se c'e' chiamata al piano 1.
