# Cache - simulare hit e miss

Fonte: `Esercitazione10-Cache.pdf`.

## Metodo per direct-mapped

Per ogni accesso:

1. calcola indice;
2. calcola tag;
3. guarda la riga di cache con quell'indice;
4. se valid bit e' invalido -> miss;
5. se valid bit e' valido e tag coincide -> hit;
6. se valid bit e' valido ma tag diverso -> miss con sostituzione;
7. in caso di miss, aggiorna:
   - valid bit;
   - tag;
   - dato o blocco.

## Cache inizialmente vuota

Se la cache e' inizialmente vuota, il primo accesso a ogni riga e' un miss perche' il valid bit e' invalido.

## Sequenza hit/miss

E' utile mantenere una tabella:

| Accesso | Blocco memoria | Index | Tag | Hit/Miss | Azione |
|---:|---:|---:|---:|---|---|
| ... | ... | ... | ... | ... | ... |
