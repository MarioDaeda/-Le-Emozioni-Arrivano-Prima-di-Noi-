# Epilogo e toolkit: registro della riscrittura

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

- `1cc9814`: importa la riscrittura dell'autore, senza modifiche.
- Commit successivo: correzioni concordate. Il confronto si ottiene con `git diff 1cc9814 -- capitoli/EPILOGO_E_TOOLKIT_OPERATIVO.md`.

## Interventi

| Punto | Stato | Nota |
|---|---|---|
| A1 Capitolo 5 | **chiuso** (commit `b851636`): scheda 5 con cinque voci e la domanda «Questo vincolo non te l'avevo messo per iscritto: eccolo. Lo correggi tu e mi dici che cosa ti serve per la prossima volta?»; riga 5 della mappa con la domanda cardine testuale; riga 5 della tabella con la battuta «In processo» testuale. Nota originale: | La scheda 5 e la riga 5 della mappa sinottica restano come nella riscrittura dell'autore fino alla revisione di `CAPITOLO_05_RIVISTO.md`. Da controllare allora: domanda cardine testuale, concetti e autori, segnale nel corpo, nome dello strumento, **numero di voci della scheda dei vincoli** (l'epilogo ne indica quattro, la bozza del cap. 5 ne avrebbe cinque), riga 5 della tabella delle nove frasi. |
| B2 Domande cardine nella mappa | applicato | Prese testualmente dalla sezione «La domanda» (cap. 1: «La prima domanda») dei capitoli 1-4 e 6-9, secondo il criterio C6. |
| B3 Domande delle schede | applicato | Tutte generalizzate, senza riferimenti a bilico, perizia, Comitato o macchine di O.M.P. La scheda 5 resta in attesa (A1). |
| B4 Tabella delle frasi | applicato | Il titolo diventa «Le nove frasi che chiudono la stanza». Ogni riga ha la frase «D'istinto» e la battuta «In processo» testuali del capitolo; la colonna «Che cosa rompe» è nuova, ricavata dalle mappe minime. Sono tolte le frasi che non compaiono nel libro («Pensavo fosse ovvio», «Vieni con la soluzione…», «Non è niente di personale», «Se non ti sta bene…», «Ne parliamo lunedì»), più «Qui siamo una famiglia», «È una promozione morale» e «I numeri non mentono», che non sono le frasi «D'istinto» dei capitoli. La riga 5, prima provvisoria, è stata allineata al cap. 5 rivisto. |
| B5 NexSys | applicato | Tolto «Solutions». |
| C6 Formule assolute | applicato | «spesso non è ancora accertata»; «può aiutare a frenare»; «può reagire con un allarme simile» (scheda 3); «rischia di trasformare» (scheda 8). |
| C7 Sequenza dei tre minuti | applicato | Aggiunto «circa» alle soglie e la riga «I tempi sono indicativi: contano l'ordine dei passi e la pausa, non il cronometro». La sequenza usa solo elementi già presenti nel libro: il respiro di Marco nella Sala Verde, la telecamera, «plausibile non significa ancora accertato», il punto cieco del cap. 8, gli incentivi del cap. 6. |
| D8 ADR 0003 | applicato | Nota «Aggiornamento del 29 novembre 2026» in coda all'ADR: Io · L'altro · Il processo, la sequenza dei tre minuti, tolti 4-7-8, «shutdown vagale» e Porges. Il testo originale resta. |
| D9 Frasi lunghe | applicato | Spezzate le frasi alle r. 9 (Modello B), 181 (il tagliente) e 183 (l'elenco degli attriti, ora in frasi brevi). |

## Verifica

- I segnali corporei della mappa corrispondono ai capitoli rivisti.
- Gli autori della mappa sono tutti schedati in `progetto/06_REGISTRO_DELLE_FONTI.md`. Watzlawick è schedato in `progetto/10_FONTI_CAPITOLO_1.md` § 8.4.
- Non resta nessun residuo del vecchio canone. Ho cercato LeDoux, Porges, Mediocredito, Kuka, Hydac, «4-7-8», Rust e «Ra 1.4»: nessuna occorrenza.

## Metriche

| | Gulpease | Frasi oltre 35 parole | Parole |
|---|---|---|---|
| Epilogo di novembre | 41,7 | 31,5% | 7.540 |
| Riscrittura importata | 51,7 | 7,0% | 2.906 |
| Dopo le correzioni | **52,6** | **5,0%** | 3.089 |

Le parole salgono perché la mappa e la tabella ora riportano domande e battute testuali, più lunghe delle parafrasi. Le tabelle abbassano il Gulpease: la sola prosa è intorno a 54.

## Per l'autore

1. **Capitolo 5.** Allineamento fatto (`b851636`).
2. **Colonna «Che cosa rompe».** È l'unico testo nuovo della tabella. Va riletta per controllare che ogni riga corrisponda alla conseguenza della mappa minima del capitolo.
