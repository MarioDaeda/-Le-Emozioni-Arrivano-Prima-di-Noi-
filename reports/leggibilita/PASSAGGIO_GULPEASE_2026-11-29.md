# Passaggio di leggibilità: prefazione e capitoli 6, 7, 9

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

## Criterio

Si alza il Gulpease solo dove la frase si legge meglio anche ad alta voce. Le regole seguite:

- si lavora su narrazione, teoria, mappe minime ed esercizi; **i dialoghi non si spezzano**, salvo un caso (sotto);
- si spezza solo dove c'è già una pausa naturale (punto e virgola, due punti, inciso, elenco);
- i nomi astratti diventano verbi dove il senso resta identico («la riduzione percentuale del costo» → «quanto calava il costo»; «non valuta la completezza delle informazioni assenti» → «non si chiede che cosa manca»);
- nessun fatto nuovo: cifre, date e nomi restano tutti (controllo con `strumenti/controllo_fatti.py`; spariscono solo «Daniel» e «Naomi», che ora sono all'inizio della frase e lo strumento non li conta);
- non si scrivono in numeri le cifre dette a voce: lo strumento conta le cifre in numeri come parole senza lettere e gonfierebbe il punteggio senza migliorare la lettura.

Prima di intervenire ho misurato il Gulpease sezione per sezione. Le scene erano già sopra 60; i punti si perdevano nella teoria, nelle mappe minime e nell'apertura descrittiva del cap. 6.

## Unica eccezione sui dialoghi

Nel cap. 6 le due battute-saggio di Enrico, piene di cifre, sono divise con tre gesti minimi tra un intervento e l'altro: «Fece scorrere la tabella», «Si fermò sull'ultima riga», «Indicò la colonna accanto». È il caso previsto dalla guida (C9: «Una battuta-saggio si divide in più interventi»). Sono gesti nuovi ma neutri, coerenti con la scena della proiezione, e sono dichiarati qui.

## Altre correzioni fatte nel passaggio

- Cap. 6: «nascono quasi sempre da incentivi disallineati» → «nascono spesso», per coerenza con le altre formule ammorbidite.

## Risultati

| | Prima | Dopo | Frasi oltre 35 parole (dopo) |
|---|---|---|---|
| Prefazione | 59,1 | **61,2** | 0,0% |
| Cap. 6 | 58,2 | **59,4** | 2,7% |
| Cap. 7 | 58,8 | **59,8** | 1,6% |
| Cap. 9 | 58,7 | **59,9** | 2,0% |

## Perché non oltre

Il resto del distacco da 60 nei capitoli 6, 7 e 9 viene da due fonti che non conviene toccare:
- **le cifre in lettere nei dialoghi** (cap. 6: «novantaduemilaseicentocinquanta», «quattordicimiladuecentocinquanta»);
- **il lessico tecnico che regge la trama** (LogiDistretto, ovalizzazione, organigramma, inquadramento, l'amministratore).

Per superare 60 bisognerebbe spezzare le battute o scrivere le cifre in numeri dentro i dialoghi: il numero salirebbe, la lettura no.

L'unica leva rimasta con un guadagno reale è dare un nome all'amministratore delegato (13 occorrenze nel cap. 9, 6 nel cap. 7). È un fatto nuovo, quindi lo decide l'autore.

## Aggiornamento: nome dell'amministratore delegato

L'autore ha scelto **Giorgio Ferrari**.
- **Cap. 7:** nome completo alla prima apparizione («L'amministratore delegato, Giorgio Ferrari»), poi «Ferrari» nella narrazione, nella mappa e nelle battute di Sara. Moretti, appena arrivato, continua a dire «l'amministratore».
- **Cap. 9:** nome completo sulla pedana, poi «Ferrari». «L'amministratore» resta nella mappa minima e nell'elenco dell'accordo, dove serve il ruolo.

| | Prima del nome | Dopo |
|---|---|---|
| Cap. 7 | 59,8 | **59,9** |
| Cap. 9 | 59,9 | **60,1** |

Nota: «Ferrari» somiglia a «Ferretti», l'analista della banca nel cap. 3. I due personaggi non si incrociano.
