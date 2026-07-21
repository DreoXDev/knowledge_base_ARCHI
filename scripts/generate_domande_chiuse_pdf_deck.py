#!/usr/bin/env python3
"""Build a Flashcards Desktop deck from the local Domande Chiuse PDF."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from flashcard_formatting import format_markdown_answer


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "flashcards" / "decks" / "domande_chiuse_pdf.json"

PDF_SOURCE = "C:/Users/User/Desktop/Domande Chiuse.pdf"
SUBJECT = "Architettura degli Elaboratori"


def option(id_: str, text: str) -> dict[str, str]:
    return {"id": id_, "text": text}


def open_card(id_: str, question: str, answer: str, page: int, tags: list[str]) -> dict[str, Any]:
    return {
        "id": id_,
        "type": "open",
        "question": question,
        "answer": format_markdown_answer(answer),
        "tags": ["pdf-domande-chiuse", *tags],
        "source": f"{PDF_SOURCE}#page={page}",
    }


def closed_card(
    id_: str,
    question: str,
    options: list[str],
    correct_index: int,
    page: int,
    tags: list[str],
    explanation: str | None = None,
) -> dict[str, Any]:
    option_ids = "abcdefghijklmnopqrstuvwxyz"
    card = {
        "id": id_,
        "type": "closed",
        "question": question,
        "options": [option(option_ids[i], text) for i, text in enumerate(options)],
        "correctOptionIds": [option_ids[correct_index]],
        "tags": ["pdf-domande-chiuse", *tags],
        "source": f"{PDF_SOURCE}#page={page}",
    }
    card["explanation"] = explanation or f"Risposta corretta: {options[correct_index]}."
    return card


CARDS: list[dict[str, Any]] = [
    closed_card(
        "domande-chiuse-pdf-ascii-001",
        "Il codice binario `1101101 1101111 1100100 1101111`, quale stringa in codifica ASCII rappresenta?",
        ["mono", "mini", "Nessuna delle altre risposte e corretta", "modo", "Non rispondo", "mare"],
        3,
        1,
        ["numeri-codifica", "ascii"],
        "Dividendo in byte ASCII si ottiene m-o-d-o.",
    ),
    open_card(
        "domande-chiuse-pdf-virgola-fissa-001",
        "In virgola fissa a 8 bit, intervallo [14.4, 40.0], numero 37.913: qual e l'errore di approssimazione?",
        "Passo di quantizzazione: Δ = (40.0 - 14.4)/(2^8 - 1) = 25.6/255 ≈ 0.10039. Livello piu vicino: (37.913 - 14.4)/0.10039 ≈ 234. Valore rappresentato: 14.4 + 234*0.10039 = 37.89126. Errore: 37.913 - 37.89126 ≈ 0.022.",
        2,
        ["numeri-codifica", "virgola-fissa"],
    ),
    open_card(
        "domande-chiuse-pdf-ca2-001",
        "Come va risolta una operazione binaria in complemento a 2 secondo il PDF?",
        "Sommare i valori in complemento a 2, anche usando la calcolatrice come supporto operativo.",
        3,
        ["numeri-codifica", "ca2"],
    ),
    open_card(
        "domande-chiuse-pdf-eccesso-001",
        "Come si converte una rappresentazione in eccesso 128?",
        "Convertire il binario in decimale e poi sottrarre 128.",
        4,
        ["numeri-codifica", "eccesso"],
    ),
    open_card(
        "domande-chiuse-pdf-intervalli-001",
        "Qual e la regola per le domande sugli intervalli di rappresentazione con segno?",
        "La forma attesa e asimmetrica: estremo negativo pari alla potenza negativa, estremo positivo pari alla potenza positiva meno 1; ad esempio -32..+31 oppure -16..+15.",
        4,
        ["numeri-codifica", "intervalli"],
    ),
    open_card(
        "domande-chiuse-pdf-tabella-verita-001",
        "Come si legge una tabella di verita per ricavare la risposta?",
        "Guardare solo le righe in cui l'uscita D vale 1; una lettera con trattino indica il valore 0.",
        4,
        ["circuiti", "tabella-verita"],
    ),
    closed_card(
        "domande-chiuse-pdf-circuito-001",
        "Dato il circuito logico in figura, quale affermazione e vera?",
        [
            "l'uscita dipende dal valore degli ingressi A e B",
            "non rispondo",
            "l'uscita dipende dal solo valore dell'ingresso A",
            "nessuna delle altre risposte e quella corretta",
            "l'uscita e sempre vera indipendentemente dall'ingresso",
        ],
        0,
        9,
        ["circuiti", "porte-logiche"],
    ),
    open_card(
        "domande-chiuse-pdf-latch-sr-001",
        "A quale circuito corrisponde il disegno con due porte NOR incrociate?",
        "Un latch SR creato con porte NOR.",
        6,
        ["circuiti", "latch"],
    ),
    closed_card(
        "domande-chiuse-pdf-memoria-due-bit-001",
        "Quale tra i circuiti mostrati permette a un utente di essere usato per la memorizzazione di due bit senza ulteriori modifiche?",
        [
            "il circuito in figura C",
            "il circuito in figura B",
            "il circuito in figura A",
            "nessuna delle altre risposte e quella corretta",
        ],
        3,
        7,
        ["circuiti", "memoria"],
    ),
    open_card(
        "domande-chiuse-pdf-frequenza-001",
        "Un segnale periodico ha frequenza di 33 MHz: qual e il suo periodo secondo gli appunti del PDF?",
        "T = 1/f. Nel PDF il risultato atteso e circa 33 ns.",
        9,
        ["circuiti", "frequenza"],
    ),
    open_card(
        "domande-chiuse-pdf-isa-conversione-001",
        "Come si converte una word binaria/esadecimale in istruzione assembly usando QtSpim?",
        "Creare un file `.asm`, inserire `.word 0x...`, caricarlo in QtSpim senza eseguirlo e leggere l'istruzione disassemblata. Esempio: `00110000110100110000000000001010 -> .word 0x30D3000A -> andi $19, $6, 10`, cioe `andi $s3, $a2, 10`.",
        10,
        ["isa", "qtspim"],
    ),
    open_card(
        "domande-chiuse-pdf-isa-assembly-hex-001",
        "Come si converte assembly in esadecimale/binario usando QtSpim?",
        "Si carica l'istruzione in QtSpim e si guarda l'esadecimale mostrato prima dell'istruzione. Esempio del PDF: `lw $s0, 96($sp) -> 8fb00060`.",
        10,
        ["isa", "qtspim"],
    ),
    open_card(
        "domande-chiuse-pdf-procedure-001",
        "Se due procedure A e B sono assemblate separatamente e linkate mettendo A prima di B, cosa rispondere quando X e `file oggetto`?",
        "Indefinito.",
        11,
        ["assembly", "linking"],
    ),
    open_card(
        "domande-chiuse-pdf-procedure-002",
        "Se nel file eseguibile c'e una chiamata da A alla procedura B (`jal B`), come si calcola l'indirizzo?",
        "Si somma a `0x00400000` la dimensione del testo di A.",
        11,
        ["assembly", "linking"],
    ),
    open_card(
        "domande-chiuse-pdf-procedure-003",
        "Nel contesto procedure A/B, cosa indica `indirizzo base`?",
        "L'indirizzo di partenza.",
        11,
        ["assembly", "linking"],
    ),
    open_card(
        "domande-chiuse-pdf-registro-senza-data-001",
        "Come si trova il valore di un registro quando non e data una `.data` iniziale?",
        "Copiare il programma in un file `.asm`, caricarlo in QtSpim, eseguirlo e controllare il registro richiesto.",
        12,
        ["assembly", "qtspim"],
    ),
    open_card(
        "domande-chiuse-pdf-registro-data-001",
        "Dato `arr: .word 20, 3, 1, 35, 15`, `la $s5, arr`, `lw $v0, 8($s5)`: che valore viene caricato in `$v0`?",
        "`$v0 = 1`, perche offset 8 byte corrisponde alla terza word dell'array.",
        13,
        ["assembly", "qtspim"],
    ),
    open_card(
        "domande-chiuse-pdf-indirizzo-valore-001",
        "Come si trova il valore contenuto in un indirizzo in un esercizio assembly del PDF?",
        "Convertire in decimale gli ultimi caratteri dell'indirizzo, dividere per 4 e prendere la word corrispondente in ordine.",
        13,
        ["assembly", "indirizzi"],
    ),
    open_card(
        "domande-chiuse-pdf-sw-address-001",
        "Con `$t1 = 0x10008008`, a quale indirizzo salva `sw $s4, 0x1C($t1)`?",
        "`0x10008008 + 0x1C = 0x10008024`.",
        14,
        ["assembly", "indirizzi"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-rf-001",
        "Nel datapath multiciclo, in quali istruzioni avviene una scrittura nel register file?",
        "`add`, `and`, `lw`, `or`, `slt`, `sub`.",
        15,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-alu-a-001",
        "Nel datapath multiciclo, in quali istruzioni la ALU usa il registro A come sorgente?",
        "Tutte le istruzioni tranne `j`.",
        15,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-alu-b-001",
        "Nel datapath multiciclo, in quali istruzioni la ALU usa il registro B come sorgente?",
        "`add`, `and`, `beq`, `or`, `slt`, `sub`.",
        15,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-b-001",
        "Nel datapath multiciclo, in quali istruzioni viene utilizzato il contenuto del registro B?",
        "`add`, `and`, `beq`, `or`, `slt`, `sub`, `sw`.",
        15,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-somme-001",
        "Nel datapath multiciclo, quali istruzioni fanno effettuare alla ALU tre somme durante fetch + execute?",
        "`add`, `lw`, `sw`.",
        15,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-somme-002",
        "Nel datapath multiciclo, quali istruzioni fanno effettuare alla ALU due o piu somme durante fetch + execute?",
        "Tutte le istruzioni.",
        15,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-somme-sub-001",
        "Nel datapath multiciclo, quali istruzioni fanno effettuare alla ALU due somme e una sottrazione?",
        "`sub`, `beq`.",
        16,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-somme-esatte-001",
        "Nel datapath multiciclo, quali istruzioni fanno effettuare alla ALU esattamente due somme e non tre?",
        "`and`, `beq`, `j`, `or`, `slt`, `sub`.",
        16,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-datapath-sottrazione-001",
        "Nel datapath multiciclo, quali istruzioni fanno effettuare alla ALU una sottrazione?",
        "`sub`, `beq`.",
        16,
        ["datapath"],
    ),
    open_card(
        "domande-chiuse-pdf-eccezione-epc-001",
        "Se si salva il PC in EPC all'inizio di ogni istruzione, in fetch, per evitare la sottrazione di 4, la soluzione funziona?",
        "Funziona, il PC viene salvato, ma non si risparmia nulla in termini di cicli di clock.",
        16,
        ["datapath", "eccezioni"],
    ),
    closed_card(
        "domande-chiuse-pdf-jal-001",
        "Per implementare `jal addr` nel datapath multiciclo, quale modifica e necessaria?",
        [
            "nessuna delle altre risposte e corretta",
            "E necessario modificare la ALU e aggiungere 2 stati alla FSM dell'unita di controllo",
            "non rispondo",
            "E necessario modificare solamente collegamenti e multiplexer, e non la FSM dell'unita di controllo",
            "E necessario modificare collegamenti e multiplexer, e aggiungere 1 stato alla FSM dell'unita di controllo",
            "E necessario solamente aggiungere 1 stato alla FSM dell'unita di controllo",
        ],
        4,
        17,
        ["datapath", "jal"],
    ),
    closed_card(
        "domande-chiuse-pdf-jr-001",
        "Per implementare `jr $s` nel datapath multiciclo, quale modifica e necessaria?",
        [
            "E necessario modificare il register file, e si deve aggiungere 1 stato alla FSM dell'unita di controllo",
            "E fattibile modificando collegamenti e multiplexer, e lasciando inalterata la FSM dell'unita di controllo",
            "E sempre necessario aggiungere 2 stati alla FSM dell'unita di controllo",
            "nessuna delle altre risposte e corretta",
            "E sempre necessario modificare collegamenti e multiplexer, e aggiungere 1 stato alla FSM dell'unita di controllo",
            "non rispondo",
        ],
        4,
        17,
        ["datapath", "jr"],
    ),
    open_card(
        "domande-chiuse-pdf-fsm-stato-2-001",
        "Nella FSM multiciclo, quali righe della funzione di transizione sono associate allo stato 2?",
        "Due righe: una con in input i bit Op per `lw` e lo stato 2, in output lo stato 3; una con in input i bit Op per `sw` e lo stato 2, in output lo stato 5.",
        18,
        ["datapath", "fsm"],
    ),
    open_card(
        "domande-chiuse-pdf-fsm-stato-7-001",
        "Nella FSM multiciclo, quali righe della funzione di transizione sono associate allo stato 7?",
        "Due righe: i bit Op sono irrilevanti; la prima ha Overflow = 1 e stato 7 in input, con output stato 11; la seconda ha Overflow irrilevante e stato 7 in input, con output stato 0.",
        18,
        ["datapath", "fsm"],
    ),
    open_card(
        "domande-chiuse-pdf-register-file-001",
        "Nel register file MIPS, come si decide quale dato iniziale viene sovrascritto?",
        "Si confrontano ReadRegister1/2 con WriteRegister; il registro corrispondente viene sovrascritto con il valore di WriteData.",
        19,
        ["datapath", "register-file"],
    ),
    open_card(
        "domande-chiuse-pdf-register-file-write-0-001",
        "Nel caso del register file con `write = 0`, cosa viene scritto?",
        "Non viene scritto nulla.",
        20,
        ["datapath", "register-file"],
    ),
    open_card(
        "domande-chiuse-pdf-cause-001",
        "Dato un valore del registro Cause, come si identifica l'eccezione verificata?",
        "Convertire in binario, prendere dal secondo al sesto bit contando da destra, convertirli in decimale e cercare il numero dell'eccezione nell'appendice A.",
        20,
        ["eccezioni", "cause"],
    ),
    open_card(
        "domande-chiuse-pdf-cause-zero-001",
        "Se il registro Cause vale `0x00000000`, cosa indica secondo il PDF?",
        "Nessun errore. Nota del PDF: l'eccezione 0 esiste, quindi bit tutti a 0 non significa automaticamente assenza di eccezione in ogni contesto.",
        21,
        ["eccezioni", "cause"],
    ),
    open_card(
        "domande-chiuse-pdf-exception-registers-001",
        "Quali registri generali deve preservare un gestore delle eccezioni MIPS?",
        "Tutti i registri generali utilizzati, compreso `$at`, ma esclusi `$k0` e `$k1`.",
        21,
        ["eccezioni"],
    ),
    open_card(
        "domande-chiuse-pdf-exception-handler-location-001",
        "Secondo le convenzioni software PC SPIM, dove puo essere collocato il gestore delle eccezioni?",
        "Solo a partire dalla locazione `0x80000180`.",
        21,
        ["eccezioni"],
    ),
    open_card(
        "domande-chiuse-pdf-io-codice-001",
        "Nel codice I/O del PDF, qual e il significato complessivo del ciclo?",
        "Il codice trasferisce 32 dati: controlla il bit ready della periferica, legge il dato dal registro dati, lo scrive in memoria a partire da `0x10001100`, decrementa il contatore e avanza l'indirizzo di destinazione di 4 byte.",
        22,
        ["io", "assembly"],
    ),
    open_card(
        "domande-chiuse-pdf-dma-001",
        "Quali affermazioni teoriche sul DMA sono riportate come risposte da imparare?",
        "Il DMA e piu efficiente del controllo di programma/interruzione perche la CPU e impegnata solo per predisporre l'inizio e gestire il termine; richiede un circuito dedicato; dopo l'avvio la CPU e libera di proseguire; usa piu registri periferica rispetto al controllo di programma.",
        23,
        ["io", "dma"],
    ),
    open_card(
        "domande-chiuse-pdf-io-memory-mapped-001",
        "Quali affermazioni teoriche sull'I/O memory mapped sono riportate come risposte da imparare?",
        "Il bit ready fisicamente e nei circuiti della periferica ma appare come bit di una locazione dello spazio di indirizzamento; la CPU fa I/O accedendo a registri dati e controllo come normali locazioni di memoria; il set di istruzioni non deve essere esteso con istruzioni specifiche per I/O.",
        23,
        ["io", "memory-mapped"],
    ),
    open_card(
        "domande-chiuse-pdf-cache-hit-rate-001",
        "Programma senza cache: 100 ms, RAM 50 ns; con cache da 1 ns e hit rate 0.99: qual e il tempo di esecuzione approssimato?",
        "N = 100 ms / 50 ns = 2*10^6 accessi. Tempo medio: 0.99*1 ns + 0.01*(1+50) ns = 1.5 ns. Tempo totale: 2*10^6 * 1.5 ns = 3 ms.",
        24,
        ["cache", "prestazioni"],
    ),
    closed_card(
        "domande-chiuse-pdf-write-buffer-001",
        "Quale affermazione sul Write Buffer e corretta secondo il PDF?",
        [
            "Il Write Buffer e esattamente 1kB di cache aggiuntiva ed e usato in caso di write-back",
            "Il Write Buffer e un gruppo di registri interni della CPU ed e usato in caso di write-back",
            "Il Write Buffer e un piccolo spazio di memorizzzione aggiuntivo ed e usato per migliorare le prestazioni della modalita write-trough",
            "Il Write Buffer e usato solo con write-back, e se mai dimensionato potrebbe bloccarsi",
            "Il Write Buffer e gestito sempre dall'algoritmo LRU ed e usato con write-trough",
        ],
        2,
        25,
        ["cache", "write-buffer"],
        "Il PDF conserva anche l'errore di scrittura `memorizzzione`/`write-trough` del testo originale.",
    ),
    open_card(
        "domande-chiuse-pdf-write-back-001",
        "Cache direct mapped con Z blocchi da N word, write-allocate e write-back: quanti write-back dopo aver scritto un vettore da X a Y?",
        "Byte del vettore: B = Y - X + 1. Dimensione blocco: L = N*W. Blocchi attraversati: M = ceil(B/L). I write-back avvengono solo su rimpiazzo di linee dirty: WB = max(0, M - Z).",
        25,
        ["cache", "write-back"],
    ),
    open_card(
        "domande-chiuse-pdf-cache-mapping-001",
        "Cache direct mapped: 16 blocchi, 4 word per blocco, indirizzo 64. In quale blocco cache cade?",
        "Dimensione blocco: 4*4 = 16 byte. Numero blocco memoria: 64/16 = 4. Blocco cache: 4 mod 16 = 4.",
        26,
        ["cache", "mapping"],
    ),
    open_card(
        "domande-chiuse-pdf-cpi-001",
        "Hit value 10 CPI, miss value 15 CPI, hit probability 0.8: qual e il CPI medio?",
        "(10*0.8) + (15*0.2) = 8 + 3 = 11 CPI.",
        27,
        ["cache", "cpi"],
    ),
    open_card(
        "domande-chiuse-pdf-cpi-002",
        "Frequenza 2.2 GHz, CPI medio da hit/miss pari a 11: qual e il rate risultante nel PDF?",
        "2.2*10^9 / 11 = 200000000.",
        27,
        ["cache", "cpi"],
    ),
    open_card(
        "domande-chiuse-pdf-loop-miss-001",
        "Nel tipo 1 dell'esercizio sui miss durante loop, qual e la procedura?",
        "Calcolare la dimensione del blocco, trasformare gli accessi in byte, calcolare il numero di blocco per indirizzo, applicare il modulo con il numero di blocchi cache, e segnare miss se la linea e vuota o contiene un altro blocco.",
        28,
        ["cache", "miss"],
    ),
    open_card(
        "domande-chiuse-pdf-loop-miss-002",
        "Nel tipo 2 dell'esercizio sui miss durante loop, qual e la procedura?",
        "Calcolare il numero di blocco dell'indirizzo, applicare il modulo con i blocchi cache, e segnare miss se l'indirizzo di cache e vuoto o non contiene il blocco richiesto.",
        29,
        ["cache", "miss"],
    ),
]


def validate(deck: dict[str, Any]) -> None:
    assert deck["schemaVersion"] == 1
    body = deck["deck"]
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", body["id"])
    assert body["name"].strip()
    assert body["cards"]
    ids: set[str] = set()
    for card in body["cards"]:
        assert card["id"] not in ids, card["id"]
        ids.add(card["id"])
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", card["id"])
        assert card["question"].strip()
        if card["type"] == "open":
            assert card["answer"].strip()
        elif card["type"] == "closed":
            option_ids = [opt["id"] for opt in card["options"]]
            assert len(option_ids) >= 2
            assert len(option_ids) == len(set(option_ids))
            assert card["correctOptionIds"]
            assert set(card["correctOptionIds"]) <= set(option_ids)
        else:
            raise AssertionError(card["type"])


def main() -> None:
    deck = {
        "schemaVersion": 1,
        "deck": {
            "id": "archi-domande-chiuse-pdf",
            "name": "Architettura - Domande Chiuse PDF",
            "description": "Deck generato dalle domande testuali estraibili dal PDF Domande Chiuse.",
            "subject": SUBJECT,
            "tags": ["architettura", "domande-chiuse", "pdf"],
            "cards": CARDS,
        },
    }
    validate(deck)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(deck, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
