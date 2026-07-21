# Audit delle fonti — domande aperte ARCHI

## Perimetro e metodo

Questo audit riguarda il pacchetto di fonti noto nella repository: **107 asset in totale**, cioè 9 PDF e 98 immagini sotto raw_assets/Mega. Sono state considerate domande aperte, richieste di spiegazione e esercizi a risposta costruita; quiz a scelta multipla e sole soluzioni non sono stati trasformati in note autonome.

| Stato | Quantità | Metodo |
|---|---:|---|
| PDF | 9 | testo estraibile controllato; il PDF scansito AC1 è stato anche reso in immagini e ispezionato pagina per pagina |
| Immagini | 98 | tutte aperte e ispezionate visivamente |
| Candidati aperti estratti dai PDF | 86 | raggruppati per varianti semanticamente equivalenti |
| Note tematiche finali | 28 | incluse nel ripasso completo |

Le trascrizioni fotografiche poco nitide non sono state corrette in silenzio: la relativa nota porta una segnalazione di lettura incerta.

## PDF controllati

| Fonte | Pagine | Esito |
|---|---:|---|
| raw_assets/Mega/1 - Esami/ARCHI-AC1-2021.pdf | 9 | scansione: rese e controllate tutte le pagine; contiene soprattutto esercizi/quiz |
| raw_assets/Mega/1 - Esami/ARCHI-AC2-2021.pdf | 5 | testo estraibile controllato |
| raw_assets/Mega/1 - Esami/ARCHI-DI-2021_1-EsempioPrimoCompitino.pdf | 9 | testo estraibile controllato |
| raw_assets/Mega/1 - Esami/ARCHI-DI-2021_1-EsempioSecondoCompitino.pdf | 5 | testo estraibile controllato |
| raw_assets/Mega/2 - Raccolta domande/ARCHI-RA-1819_Zetaexe_DomandeRagionamento.pdf | 7 | testo estraibile controllato |
| raw_assets/Mega/2 - Raccolta domande/ARCHI-RA-1920_DomandeQuiz.pdf | 74 | testo estraibile controllato |
| raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-1920_DomandeQuiz.pdf | 75 | testo estraibile controllato |
| raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-1920_Mirra_DomandeQuiz.pdf | 40 | testo estraibile controllato |
| raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf | 11 | testo estraibile controllato |

Il testo PDF è confrontabile anche con 06_exam_training/mega_question_bank/mega_questions_pdf_extracted.md; le note finali riportano la fonte primaria pertinente.

## Immagini controllate

- 27 file in raw_assets/Mega/1 - Esami/[20-21] Foto Esami/, da ARCHI-Q-2021_1.jpeg a ARCHI-Q-2021_27.jpeg: tutti ispezionati. Prompt aperti rilevati nei file 19, 20, 21, 22 e 27; gli altri sono quiz, soluzioni o schermate d'esercizio.
- 8 file in raw_assets/Mega/1 - Esami/[21-22] Foto Esami/, da ARCHI-Q-2122_1.jpg a ARCHI-Q-2122_8.jpg: tutti ispezionati. Contengono le varianti su reti a due livelli, eccezione, Control Unit, catena programmativa, somma esadecimale, interrupt e registro zero.
- 63 file in raw_assets/Mega/1 - Esami/Archi Foto Olcio/, da Olcio 0.jpeg a Olcio 62.jpeg: tutti ispezionati. I prompt aperti sono nei file 16, 17, 18, 22, 32, 34, 35, 46, 47, 48, 51 e 52; gli altri sono prevalentemente quiz o immagini di supporto.

## Tracciabilità dei casi fotografici

| Fonte fotografica | Domanda/variante confluita |
|---|---|
| ARCHI-Q-2021_20, ARCHI-Q-2122_6 | Ripristino dopo interrupt |
| ARCHI-Q-2021_21 | Scritture in cache |
| ARCHI-Q-2021_22, Olcio 52 | Blocchi e organizzazione cache |
| ARCHI-Q-2021_27 | ASCII con simbolo variato |
| ARCHI-Q-2122_1 ... _8 | Reti due livelli, eccezione, Control Unit, catena, somma esadecimale, interrupt, registri MIPS |
| Olcio 16, 17 | Unicode; file oggetto/eseguibile |
| Olcio 18, 34, 35 | Esercizi Assembly aperti |
| Olcio 22, 46, 47, 48 | Estensioni datapath multiciclo |
| Olcio 32 | Catena programmativa e linker |
| Olcio 51 | Datapath multiciclo e singolo ciclo |

## Limiti dichiarati

- Le richieste dipendenti da una figura di datapath rimandano alla figura nella fonte; la nota descrive le modifiche richieste senza inventare dettagli grafici assenti.
- Il prompt della somma esadecimale e quello sulla cache da 4 KB hanno una parte finale poco nitida: le note ne dichiarano il limite.
- Alcuni PDF raccolgono la stessa domanda in più appelli. Le 86 occorrenze sono state consolidate in varianti per evitare duplicati nel ripasso, senza eliminare le formulazioni sostanzialmente diverse.
