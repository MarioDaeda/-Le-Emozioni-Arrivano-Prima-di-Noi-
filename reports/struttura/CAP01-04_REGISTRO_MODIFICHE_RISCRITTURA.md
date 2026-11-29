# Prefazione e capitoli 1-4: registro della riscrittura «Il tuo corpo ha ragione, tu no»

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

- `a64df0c`: importa la riscrittura dell'autore, senza modifiche.
- `1af7f60`: applica le correzioni concordate, che seguono la scheda di revisione approvata dall'autore.
- Commit successivo: aggiorna registri, fonti, guida e questo registro.

Il confronto parola per parola si ottiene con `git diff a64df0c 1af7f60 -- capitoli/`.

## Interventi

| Punto | Dove | Stato | Nota |
|---|---|---|---|
| A1 | Cap. 1, «Tornare nella stanza» | applicato | Tolte le battute «Non è il nostro commercialista» e «ho fatto il nome», che dopo il taglio di Zantedeschi non avevano più appoggio. Luca ora dice: «Facciamo revisionare le due voci, solo quelle, a qualcuno che quel piano non l'ha mai aperto». |
| A2 | Cap. 4, riunione | applicato | «piene fino al 22» diventa «fino al 18», come la stampa dell'APS. |
| A3 | Prefazione, Atto I | applicato | La cartellina è «chiusa piano e spinta fuori dal cono di luce», come nel cap. 2. |
| A4 | Cap. 3, catastrofe di Marco | applicato | «Andrea si era sfilato dal contratto di rete», al posto della dichiarazione che la banca chiede solo martedì. |
| A5 | Cap. 2, Davide | applicato | Tolto il turno del sabato, che contraddiceva «prenditi il fine settimana». |
| B1 | Cap. 3, teoria e «Da ricordare» | applicato | Al posto di «non distingue» e «con la stessa intensità»: «può reagire… con un allarme simile». |
| B2 | Fonti | applicato | De Berker e colleghi (2016) schedato come `UNC-001` in `progetto/06_REGISTRO_DELLE_FONTI.md` § 23C. Dati bibliografici verificati su PubMed, lettura integrale ancora da fare. |
| B3 | Cap. 1, Watzlawick; prefazione | applicato | «può collassare». Nella prefazione «E invece no. Spesso…» diventa «A volte, invece,…». |
| B4 | Prefazione, Atto I | applicato | «il marcatore somatico» diventa «la reazione», perché la prefazione non presenta più Damasio. |
| E1 | Titolo come ritornello | applicato | Tolta la frase «Qui il paradosso del titolo si vede meglio che altrove» (cap. 3). Il richiamo esplicito al titolo resta nella prefazione, nel cap. 1 (senza il doppione «due persone», già nella prefazione) e nel cap. 3. Nei capp. 2 e 4 la formula è variata. Le battute di Giulia restano. |
| E2 | Cap. 4, ripetizioni | applicato | «Venti testimoni» e «tre ore e venti» restano nella scena in taverna e nella mappa; tolti dalla teoria e dal resoconto finale. |
| E3 | Cap. 1, regola di Luca | applicato | «Le due firme le abbiamo già; manca un occhio fuori dalla stanza, scritto nella procedura.» |
| E4 | Cap. 3, addendum | applicato | Marco non ha più la bozza pronta: si annota «integrazione tecnica» e scrive l'attestazione la sera stessa. |
| E5 | Cap. 3, logica della perizia | applicato | Nuova battuta di Ferretti, costruita solo con fatti già presenti: la stima di Sacchi resta valida se qualcuno che non è il debitore conferma che il software lavora in produzione; il rischio sul valore lo copre la garanzia. |
| Piccolezze | varie | applicato | Prefazione: «non è un caso / casuale». Cap. 1: «poi rimasti in due». Cap. 3: «uno sviluppatore» al posto di «un perito»; «domenica pomeriggio, rientrato dall'argine». |
| C1 | Cap. 3, stipendi e banca | confermato | Stipendi tutti interi; garanzia consortile senza nome di ente. Vedi «Per l'autore». |
| C2 | Cap. 3, LeDoux | confermato | G1 dichiarata superata in `CAP03_REGISTRO_MODIFICHE.md` e nella guida. |
| C3 | Cap. 2, causa dello scarto | confermato | `grep` su sonda, tastatore e lotto nei capp. 5-9 e nell'epilogo: nessun richiamo. Il «tastatore Renishaw» del cap. 7 è un'altra scena. Resta la versione attuale. |
| C4 | Cap. 1, Elena | respinto | L'affermazione di Elena resta tale e non diventa una domanda. |
| C5 | Nomi nuovi | applicato | Registrati in `progetto/08_REGISTRO_DELLA_CONTINUITÀ.md`. |
| D1 | Silvano 61/43 | confermato | Nuovo canone; il cap. 7 va allineato quando lo si rivede. |
| D2 | Elena | applicato | Cap. 1: «Avvocata, titolare dello Studio Colombo, seguiva i contratti della rete.» La «Nota necessaria» ora nomina anche LogiDistretto e lo Studio Colombo. |
| «Da ricordare» | apparati | confermato | Tre punti. La guida C7, la checklist e il prompt di revisione sono allineati. |

## Verifica dei fatti

`python3 strumenti/controllo_fatti.py <capitolo> a64df0c` su prefazione e capitoli 1-4. L'unico numero sparito è «22» nel cap. 4 (A2, tolto di proposito). Non è sparito nessun nome. Le battute tolte nel cap. 1 (A1) non contenevano né nomi né cifre.

## Metriche (`strumenti/metriche_leggibilita.py`)

| | Canone di novembre | Riscrittura importata | Dopo le correzioni |
|---|---|---|---|
| Prefazione | 48,3 · 16,0% | 59,6 · 2,0% | 59,1 · 3,0% |
| Cap. 1 | 64,3 · 1,6% | 63,9 · 1,4% | 63,8 · 1,4% |
| Cap. 2 | 59,7 · 4,2% | 64,3 · 2,0% | 64,4 · 2,0% |
| Cap. 3 | 58,7 · 4,5% | 60,7 · 4,7% | 60,7 · 4,7% |
| Cap. 4 | 52,9 · 10,5% | 63,0 · 2,6% | 63,1 · 2,6% |

Ogni cella riporta il Gulpease e la quota di frasi oltre 35 parole.

## Per l'autore

1. **Dettagli bancari del cap. 3, da far leggere a un commercialista o a un bancario prima della chiusura:**
   - garanzia consortile all'80%;
   - tasso al 3% sulla sola quota di R&D e 5,85% sul resto;
   - anticipo fatture di 68.000 euro su crediti a 30 giorni (327 euro di interessi);
   - RIBA passive e rischio di insoluto prima dell'accredito;
   - «requisito di conformità documentale» ed esposizione «in caso di ispezione»;
   - attestazione del capofila al posto di un secondo perito.
2. **Cap. 3, articolo 1337 e «costituzione in mora».** Stanno nella diffida che Marco non manda, quindi caratterizzano il panico e non sono affermazioni del libro. Basta confermare che vanno bene.
3. **Bonifica dei capp. 5-9 e dell'epilogo**, da fare capitolo per capitolo:
   - richiami a LeDoux, Kuka, Mediocredito e Hydac;
   - Silvano «quarant'anni di officina» nel cap. 7;
   - Zantedeschi «commercialista» nel cap. 8 ed ex direttore amministrativo di O.M.P. nel cap. 6;
   - «Banca Popolare» e «Fondo Centrale» nel cap. 5;
   - Elena «consulente» nei capp. 4-5 del vecchio canone.
4. **Raccordo cap. 3 → cap. 5.** La riga sul 3% e sul 5,85% prepara l'errore di Enrico nel cap. 5. Se si cambiano i tassi nel cap. 3, vanno cambiati anche lì.
5. **Titolo.** Il repository e il `README.md` si chiamano ancora *Le Emozioni Arrivano Prima di Noi*. Il README ora riporta il nuovo titolo; il nome del repository lo cambia l'autore, se vuole.
