# Capitolo 9: registro della riscrittura «Il cinismo di reparto e l'anestesia difensiva»

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

- `0bce015`: importa la riscrittura dell'autore, senza modifiche.
- `303c77a`: correzioni concordate. Lo stesso commit corregge una parola nel cap. 7 («una quarantina»). Il confronto si ottiene con `git diff 0bce015 303c77a -- capitoli/`.

## Interventi

| Punto | Stato | Nota |
|---|---|---|
| A1 Dipendenti nel 2004 (strada a) | applicato | Nel **cap. 7** «quando i dipendenti erano dieci» diventa «una quarantina». Così la storia di Dario (1998, mensa, Qualità Totale nel 1999) è coerente. Corretta anche la voce nel registro della continuità. |
| A2 «Cinque prima di stamattina» | applicato | Aggiunto «Gliene dico tre.» (Dario dà ancora del lei a Sara). |
| A3 Davide | applicato | «ventotto anni, passato a tempo indeterminato a gennaio». |
| A4 Penale di Halden | applicato | «un lotto di serie per Halden: sulla serie la penale da tremila euro al giorno vale ancora». L'addendum del cap. 4 la sospendeva solo sulla pre-serie. |
| A5 «Appena firmato» | applicato | «Marta a gennaio ha firmato». |
| B6 Durata della riunione | applicato | «in meno di un'ora», al posto di «una stanza di quaranta minuti». |
| B7 Orario della riunione | applicato | «alle due e un quarto». |
| B8 Premio | applicato | «1.300 euro in busta paga a maggio, alla certificazione delle consegne del primo trimestre; 1.300 a settembre», allineato alla battuta dell'amministratore. |
| B9 Iscrizioni al sabato | applicato | La riga sulle iscrizioni volontarie è spostata dopo la battuta di Dario («Quel pomeriggio, per la mattina di sabato 7 marzo…»). «Silvano gli posò» diventa «Silvano posò… sulla spalla di Dario», per non lasciare il pronome ambiguo. |
| C10 Dean, Brandes e Dharwadkar | applicato | Scheda `DEA-001` in `progetto/06_REGISTRO_DELLE_FONTI.md` § 23F. |
| C11 Distanziamento | applicato | «una risposta frequente è», al posto di «la risposta più frequente diventa». |
| C12 Formule assolute | applicato | «funziona nel breve periodo e avvelena nel medio… può rendere più probabile»; «quasi mai»; nel «Da ricordare», «nasce spesso». |
| D13 Ritornello del titolo | applicato | Tolto: «Sul palco il rischio era vero: l'azienda poteva bloccarsi davanti a una consegna critica.» |
| D14 Raccordo | applicato | «Le ultime pagine raccolgono il filo del libro…». |
| E15 Continuità | applicato | Vedi il registro della continuità. Il premio è registrato come «1.300 euro in busta paga a maggio 2026», come nel testo. |

## Verifica dei fatti

`python3 strumenti/controllo_fatti.py capitoli/CAPITOLO_09_IL_CINISMO_DI_REPARTO.md 0bce015`: nessun numero o nome sparito.

**Fatti nuovi, scelti dall'autore e dichiarati:**
- Davide passato a tempo indeterminato a gennaio;
- la penale di Halden valida sui lotti di serie;
- «una quarantina» di dipendenti nel 2004 (cap. 7).

## Metriche

| | Gulpease | Frasi oltre 35 parole |
|---|---|---|
| Cap. 9 di novembre | 50,0 | 13,0% |
| Riscrittura importata | 58,6 | 4,3% |
| Dopo le correzioni | **58,7** | **4,3%** |

## Per l'autore

1. **Premio e cassa.** Le cifre 2.600 × 120 persone (circa 312.000 euro) e il pagamento in due tranche sono plausibili, ma conviene farli leggere a chi conosce i contratti integrativi.
2. **Epilogo.** Il raccordo del cap. 9 rimanda a «Epilogo e Toolkit operativo». L'epilogo nel repository è ancora quello del canone precedente: va riallineato ai capitoli 1-9.
