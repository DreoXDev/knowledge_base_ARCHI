# Method card - Registri salvati dal chiamante e dalla procedura

Fonte: `Lezione6-ProcStack-2025.pdf`, slide 3 e 9-11.

## `$t`: caller-saved

La procedura chiamata puo' modificare `$t0-$t9`.

Se il chiamante vuole ritrovare il valore dopo la chiamata, deve salvarlo prima.

## `$s`: callee-saved

Il chiamante puo' aspettarsi che `$s0-$s7` siano invariati dopo la chiamata.

Se la procedura chiamata li usa, deve salvarli e ripristinarli.

## `$ra`

Se una procedura chiama un'altra procedura, deve salvare `$ra`.

## `$a0-$a3`

Il chiamante deve salvarli se vuole conservarli, perche' la procedura chiamata puo' usarli.

## Regola rapida

| Registro | Chi deve salvarlo se serve? |
|---|---|
| `$t0-$t9` | chiamante |
| `$a0-$a3` | chiamante |
| `$s0-$s7` | procedura chiamata |
| `$ra` | procedura chiamata se non foglia |

