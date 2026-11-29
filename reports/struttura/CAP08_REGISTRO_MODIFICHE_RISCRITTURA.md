# Capitolo 8: registro della riscrittura «Il gelo tra pari: la deriva tra soci fondatori»

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

- `9fef57e`: importa la riscrittura dell'autore, senza modifiche.
- `47dea07`: correzioni concordate. Il confronto si ottiene con `git diff 9fef57e 47dea07 -- capitoli/CAPITOLO_08_IL_GELO_TRA_PARI.md`.

## Interventi

| Punto | Stato | Nota |
|---|---|---|
| A1 Parole della risposta | applicato | «quattordici» diventa «quindici»: la risposta di Luca conta quindici parole. |
| A2 «oggi» nella mail | applicato | Diventa «ieri alle 17:15», perché la mail parte alle 00:18 di martedì. |
| A3 Nome della moglie | applicato | **Silvia** al posto di Claudia, per non confonderla con Claudia Bignami. |
| A4 Quando chiama | applicato | Silvia chiama Elena «oggi pomeriggio», cioè martedì, e racconta di aver preso Luca in ufficio lunedì. |
| A5 Dove resta Andrea | applicato | «nell'ufficio vuoto». |
| B6 Firma digitale | applicato | «Il portale regionale accettava la firma digitale disgiunta di uno dei due amministratori: Andrea firmò con la propria, da legale rappresentante, senza la seconda firma che la procedura interna di Omnia chiedeva per gli atti verso la rete.» Anche Andrea, quindi, scavalca una regola: la rottura è simmetrica. |
| B7 Emicrania con aura (strada a) | applicato | **Biglietto (Atto I):** «ho un'emicrania forte e vedo sfocato… Passa a prendermi Silvia prima di andare da Mattia al basket». **Rivelazione (Atto IV):** emicrania con aura, nessuna cifra di pressione, il medico dice di non guidare, Luca chiama Silvia, «Sul biglietto ho scritto il minimo». **Altre parti allineate:** la domanda di Elena («vedeva sfocato») e la mappa. Restano le letture di Andrea («Era al basket del figlio», «un allenamento di basket e un mal di testa»), perché sono la sua distorsione. |
| B8 Patti parasociali | per l'autore | Vedi sotto. |
| C9 Michotte | applicato | «Daniel Kahneman, che riprende Michotte, ne ricava un'idea utile: la stessa immediatezza vale per le intenzioni.» Non è stato aggiunto Heider e Simmel, per la regola che vieta nuovi riferimenti; è segnalato nella scheda `MIC-001`. |
| C10 Asimmetria tra attore e osservatore | applicato | «può intervenire una tendenza vicina a quella incontrata nel Capitolo 4… pesa di più»; «tendi a spiegarla»; nel «Da ricordare», «tendiamo a giudicare». |
| C11 Formule assolute | applicato | «è spinto a risponderti… attraverso un legale»; «rischia di trasformare». |
| D12 Ritornello del titolo | confermato | Resta in questo capitolo (r. 95) e viene tolto dal cap. 9. |
| E13 Continuità | applicato | Vedi `progetto/08_REGISTRO_DELLA_CONTINUITÀ.md`. |

## Verifica dei fatti

`python3 strumenti/controllo_fatti.py capitoli/CAPITOLO_08_IL_GELO_TRA_PARI.md 9fef57e`:
- **«23:59»:** due occorrenze diventano una. È stata tolta quella della mappa, perché il biglietto non nomina l'orario.
- **«Claudia»:** sostituita da Silvia.
- **«Daniel»:** compare solo all'inizio della frase, per questo lo strumento non lo conta più. Kahneman resta citato.

**Fatti nuovi, scelti dall'autore e dichiarati:**
- l'emicrania con aura;
- Silvia che guida;
- la firma disgiunta accettata dal portale.

## Metriche

| | Gulpease | Frasi oltre 35 parole |
|---|---|---|
| Cap. 8 di novembre | 51,1 | 14,9% |
| Riscrittura importata | 60,2 | 4,4% |
| Dopo le correzioni | **60,2** | **4,4%** |

## Per l'autore

1. **Patti parasociali.** Il diritto di veto operativo sui nuovi carichi e la clausola di valutazione per uscire dallo stallo al 50% vanno fatti leggere a un avvocato societario.
2. **Emicrania con aura.** Va controllato con un medico che il consiglio «non guidare e stare al buio» sia realistico per questo quadro.
3. **Michotte.** L'editore dell'edizione francese del 1946 va confermato: le fonti indicano Louvain, Études de Psychologie, oppure Paris, Vrin.
