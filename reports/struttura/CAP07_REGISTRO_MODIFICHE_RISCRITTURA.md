# Capitolo 7: registro della riscrittura «La ferita della riconoscenza negata»

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

- `8b3eb67`: importa la riscrittura dell'autore, senza modifiche.
- Commit successivo: correzioni concordate. Il confronto si ottiene con `git diff 8b3eb67 -- capitoli/CAPITOLO_07_LA_RICONOSCENZA_NEGATA.md`.

## Interventi

| Punto | Stato | Nota |
|---|---|---|
| A1 Indennità da tutor (strada a) | applicato | Marta: «A novembre la richiesta per l'indennità da tutor l'hai portata su per iscritto, e la risposta scritta è arrivata: rinviata al nuovo organigramma. L'organigramma è uscito venerdì, e per me dentro non c'era niente.» Sara ha mantenuto la promessa del cap. 2; il rinvio è della direzione. |
| A2 Dimissioni di novembre | applicato | «Le dimissioni di novembre le avevo lasciate in sospeso. Stavolta non resto in sospeso.» |
| A3 Chi convoca | applicato | Domenica sera Marta scrive a Sara: *Domani alle 8:15, dieci minuti, prima del turno. Con l'ingegnere, se c'è.* Sara non apre più con «Grazie di essere salita» ma con «Ho letto il tuo messaggio… Ho chiesto a Gianluca di esserci, come volevi». |
| A4 Taccuino | applicato | Lunedì «il taccuino nero era nella tasca». |
| A5 Isola 4 | applicato | «sull'isola 3 o sulla 4»; «il mandrino era in riscaldamento». |
| A6 Macchine ferme per il brindisi | applicato | «girava solo il turno ridotto: le isole 3 e 4 lavoravano da sole, in automatico». |
| B7 Eisenberger e Lieberman | applicato | «suggerisce… si può sentire nel corpo»; «Arriva nel corpo» diventa «Può arrivare anche nel corpo»; nel «Da ricordare», «può far male nel corpo… si possono sentire fisicamente». Nello spezzare la frase lunga, «alcune delle stesse aree» è diventato «alcune delle aree», che è più prudente. |
| B8 Fonti | applicato | `ROU-001` (Rousseau 1989) ed `EIS-001` (Eisenberger, Lieberman e Williams 2003, con la critica di Woo e colleghi 2014) in `progetto/06_REGISTRO_DELLE_FONTI.md` § 23E. |
| B9 «L'organismo spegne…» | applicato | «La spinta all'attacco si spegne e resta quella a uscire.» |
| C10 Ritornello del titolo | applicato | Tolto «che riporta al filo di tutto il libro». |
| C11 Segnali corporei | applicato | Restano il freddo allo sterno, filo del capitolo, e le ginocchia. Tolti il peso lungo le spalle, il battito e «di colpo». |
| C12 Moretti firma solo il punto 1 | applicato | Firma l'istruzione di fermo macchina; appoggia per iscritto ore di formazione e budget di taratura, che vanno all'amministratore con livello e indennità. La proposta di Sara include ora il budget di taratura. |
| C13 Finale | applicato | «Quella mattina, almeno, Marta aveva smesso di aspettare…». |
| C14 Domanda | applicato | **«Sto ancora aspettando il conto di una promessa che nessuno ha firmato, o sto trattando il valore reale del mio lavoro?»** (formulazione dell'autore) |
| C15 Piccolezze | applicato | «Firmarono»; «contando sulle dita»; «un geometra della sede»; il custode apre il cancello. |
| Frasi lunghe | applicato | Spezzate le frasi narrative e teoriche alle r. 11, 93, 97, 99, 103, 179, 191 e 199. Non sono stati toccati i dialoghi, compreso il discorso dell'amministratore (r. 27). |

## Verifica dei fatti

`python3 strumenti/controllo_fatti.py capitoli/CAPITOLO_07_LA_RICONOSCENZA_NEGATA.md 8b3eb67`: nessun numero o nome diminuito.

**Fatti nuovi, costruiti con elementi già presenti nel libro e dichiarati:**
- il messaggio di Marta della domenica sera;
- la risposta scritta della direzione, «rinviata al nuovo organigramma»;
- il custode;
- il turno ridotto con le isole 3 e 4 in automatico.

## Metriche

| | Gulpease | Frasi oltre 35 parole |
|---|---|---|
| Cap. 7 di novembre | 50,5 | 11,0% |
| Riscrittura importata | 57,5 | 6,2% |
| Dopo le correzioni | **58,8** | **2,5%** |

## Per l'autore

1. **Insula.** Lo studio del 2003 riporta soprattutto la corteccia cingolata anteriore dorsale. L'insula compare nelle rassegne successive: va verificato, oppure si lascia solo «la corteccia cingolata anteriore».
2. **Cap. 9.** Il rinvio dell'indennità è ora uno schema che si ripete (promessa a voce, poi rinvio scritto). Se il cap. 9 parla di cinismo di reparto, può appoggiarsi qui.
3. **Esito del 30 gennaio.** Il capitolo lo lascia aperto. Il cap. 8 o il cap. 9 dovranno dire, anche solo in una riga, se l'addendum è arrivato.
