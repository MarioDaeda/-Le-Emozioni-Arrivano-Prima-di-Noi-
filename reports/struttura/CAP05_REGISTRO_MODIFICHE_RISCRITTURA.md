# Capitolo 5: registro della riscrittura «La solitudine dell'accentratore e la trappola della prima delega»

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

- `71f1c6e`: importa la riscrittura dell'autore, senza modifiche.
- Commit successivo: correzioni concordate.
- `b851636`: allinea l'epilogo e il cap. 8 a questo capitolo.

## Interventi

| Punto | Stato | Nota |
|---|---|---|
| A1 Nome della banca | applicato | «due funzionari della banca», come nel cap. 3. |
| A2 Provvedimento | applicato | «Sta nel provvedimento della banca sul fido ponte di fine novembre»: è quello di NexSys del cap. 3. |
| A3 Asimmetria | applicato | La spiegazione resta qui, ammorbidita («tendiamo a vedere il gesto»). Il cap. 8 ora dice «che abbiamo visto con Andrea ed Enrico nel Capitolo 5». |
| A4 r. 13 | applicato | Tolta la ripetizione del cap. 1 (45 anni, 2010, 32 persone, il tavolo di formica). Resta «Dormiva poco da novembre». |
| A5 Raccordo | applicato | «il conflitto si sposta tra due uffici». |
| B6 Sensoristica | applicato | «Marco che fermava gli ordini di sensoristica». |
| B7 r. 121 | confermato | La frase resta: descrive il segnale e non parla del libro. |
| B8 Stretta di mano | applicato | «"Lunedì alle otto." Si alzò e uscì.» |
| B9 Frase lunga | applicato | Spezzata la r. 219. |

## Verifica dei fatti

`python3 strumenti/controllo_fatti.py capitoli/CAPITOLO_05_LA_TRAPPOLA_DELLA_DELEGA.md 71f1c6e`. Spariscono solo «2010», con la riga 13 tolta di proposito (il dato resta nel cap. 1), e «Banca Popolare del Distretto».

## Metriche

| | Gulpease | Frasi oltre 35 parole |
|---|---|---|
| Cap. 5 di novembre | 51,8 | 11,9% |
| Riscrittura importata | 67,6 | 0,7% |
| Dopo le correzioni | **67,9** | **0,4%** |

## Per l'autore

Nessun punto aperto oltre al passaggio di consegne di Enrico, lasciato aperto di proposito. Il cap. 6 lo risolve: a gennaio Enrico è ancora in Omnia.
