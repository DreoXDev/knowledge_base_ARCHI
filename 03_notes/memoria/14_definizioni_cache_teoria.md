# Definizioni fondamentali sulle cache

Fonte: `GerarchieDiMemorieCache_1.pdf`, A.A. 2025-2026.

## Blocco / linea

Il blocco o linea e' la piu' piccola quantita di informazione che puo' essere presente o assente in un livello della gerarchia di memoria.

## Hit

Un hit si verifica quando l'informazione richiesta dal processore si trova nel livello di memoria considerato.

## Miss

Un miss si verifica quando l'informazione richiesta non e' presente nel livello considerato.

In questo caso bisogna accedere al livello sottostante.

## Hit rate

Frazione degli accessi alla memoria in cui l'informazione richiesta viene trovata nel livello di memoria.

```text
hit_rate = hit / accessi_totali
```

## Miss rate

Frazione degli accessi alla memoria in cui l'informazione richiesta non viene trovata nel livello di memoria.

```text
miss_rate = miss / accessi_totali
miss_rate = 1 - hit_rate
```

## Tempo di hit

Tempo di accesso al livello della memoria.

Include anche il tempo necessario a capire se l'accesso e' hit o miss.

## Tempo di miss

Tempo necessario a:

1. sostituire un blocco del livello superiore;
2. caricare un nuovo blocco dal livello inferiore;
3. trasferire i dati al processore.
