# Method card - Conversioni binario, esadecimale, ottale

Fonte: `2 - SistemiNumerici.pdf`, slide 30-35. Affidabilita: alta.

## Binario -> esadecimale

Raggruppa i bit in gruppi da 4 partendo da destra. Se serve, aggiungi zeri a sinistra.

$$
0111\ 1111\ 0001\ 1010_2 = 7F1A_{16}
$$

## Esadecimale -> binario

Sostituisci ogni cifra hex con 4 bit.

$$
AB2_{16}=1010\ 1011\ 0010_2
$$

## Binario -> ottale

Raggruppa i bit in gruppi da 3 partendo da destra.

$$
101011_2 = 101\ 011_2 = 53_8
$$

## Ottale -> binario

Sostituisci ogni cifra ottale con 3 bit.

$$
516_8 = 101\ 001\ 110_2
$$

## Ottale -> esadecimale

Passa dal binario:

$$
742_8 = 111\ 100\ 010_2 = 0001\ 1110\ 0010_2 = 1E2_{16}
$$

## Errori tipici

- Raggruppare da sinistra invece che dai bit meno significativi.
- Dimenticare zeri di padding a sinistra.
- Usare gruppi da 4 per l'ottale o gruppi da 3 per l'esadecimale.

