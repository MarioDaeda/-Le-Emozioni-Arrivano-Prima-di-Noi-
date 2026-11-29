# Capitolo 6: registro della riscrittura «La guerra dei territori e i dati come armi»

29 novembre 2026. Ramo `claude/festive-cannon-e19rdh`.

- `d0900c9`: importa la riscrittura dell'autore, senza modifiche. Il nome del file resta `CAPITOLO_06_LA_GUERRA_DEI_FOGLI_EXCEL.md`.
- Commit successivo: le correzioni concordate, qui sotto. Il confronto si ottiene con `git diff d0900c9 -- capitoli/CAPITOLO_06_LA_GUERRA_DEI_FOGLI_EXCEL.md`.

## Interventi

| Punto | Stato | Nota |
|---|---|---|
| A1 Presenti | applicato | «sei persone» diventa «cinque», e «noi quattro» diventa «noi cinque»: Luca, Sara, Enrico, Valerio e Claudio. |
| A2 Portatile e tablet | applicato | Luca ha il tablet, Enrico il portatile. La chiavetta va al portatile di Enrico, «Ingegnere» è detto a Enrico, e Luca abbassa lo schermo del portatile di Enrico. |
| A3 Punti operativi | applicato | Diventano «quattro»: stop e reso, verifica congiunta, lotto prova, scheda unica. |
| A4 e A5 Torni, Rheinau, Halden | applicato | «barre in acciaio destinate ai torni e ai centri di Silvano, per i lotti meccanici da barra di Rheinau Automation». Halden è tolta, perché nel cap. 4 compra titanio. Così non c'è sovrapposizione con le boccole in ergal del cap. 2. |
| B6 Materiale conforme ma inadatto (strada a) | applicato | Tabella di Claudio: «certificato di origine regolare, ovalizzazione oltre la tolleranza di macchina O.M.P.». Alla cena Valerio dice: «conforme a quello che ho ordinato… era scritto nell'offerta». Il giorno dopo «non ho niente da contestare»: reso o cambio, più una verifica con Silvano sui lotti recuperabili con una sgrossatura, a carico del bilancio di filiera. La mappa corregge la lettura di Claudio in «di proposito materiale inadatto». |
| B7 Paolo e il premio di Claudio | applicato | «e scommetto che quell'altro lo pagano sulle baie libere». |
| B8 L'errore di Valerio (r. 133) | applicato | Il file di Claudio era davvero preparato: l'errore di Valerio è averlo trattato come prova di malafede invece di guardare che cosa misurava. |
| C9 Watzlawick | applicato | «tende a bloccarsi». |
| C10 Slovic | applicato | Schedato come `SLO-001` in `progetto/06_REGISTRO_DELLE_FONTI.md` § 23D. |
| C11 h7 | applicato | «barre calibrate in tolleranza stretta»; «barre che entrano nei torni di Silvano senza riprese». |
| C12 Gergo | applicato | Tolti 42CrMo4, «seconde trafile», «tondo grezzo» e «trilaterali» (che diventano «carrelli» e «carrelli elevatori»). L'unico perno tecnico è «tre decimi di ovalizzazione». |
| D13 Cifre ripetute | applicato | Le cifre restano nella tabella, nella battuta di Valerio sullo sconto, nell'intervento di Claudio, nella mappa e in quello di Enrico. Escono dalla teoria e da «In processo». A cena resta solo il saldo. |
| D14 Ritornello del titolo | applicato | Tolta la frase «Qui torna il principio che attraversa questi capitoli». |
| D15 Segnali corporei | applicato | Tolte le «mani raffreddarsi di colpo»; restano gola e battito. |
| D16 Finale | applicato | Al posto della stretta di mano: Valerio annota *6:30 — baie*; «almeno per quel giovedì i numeri stavano sullo stesso schermo». |
| D17 Piccolezze | applicato | WYSIATI ha la stessa traduzione nel titolo della sezione e nel testo. Tolto il `---` prima del raccordo. Luca è «socio e responsabile operativo». Il blocco dei dati di Valerio viene ritirato nell'Atto IV. |
| Frasi lunghe | applicato | Spezzate le frasi alle r. 11, 78, 143, 173 e 199, più altre dieci con una pausa naturale. I dialoghi non sono stati spezzati. |

## Verifica dei fatti

`python3 strumenti/controllo_fatti.py capitoli/CAPITOLO_06_LA_GUERRA_DEI_FOGLI_EXCEL.md d0900c9`. Sono spariti solo elementi tolti di proposito:
- «11,4%» dalla teoria (la cifra resta nella battuta di Valerio, «undici virgola quattro per cento»);
- «42», cioè 42CrMo4;
- «7», cioè h7;
- Halden Hydraulik.

Le diminuzioni di 142, 320, 7.980, 78.400, 84 e 92.650 corrispondono alle ripetizioni tolte (D13).

**Fatto nuovo, ricavato dalla scelta B6 e dichiarato:** nella battuta di Valerio, la tolleranza larga della Sebina «era scritta nell'offerta».

## Metriche (`strumenti/metriche_leggibilita.py`)

| | Gulpease | Frasi oltre 35 parole |
|---|---|---|
| Cap. 6 di novembre | 48,9 | 15,1% |
| Riscrittura importata | 56,5 | 7,0% |
| Dopo le correzioni | **58,2** | **2,8%** |

L'obiettivo di 60 non è raggiunto. Il resto del distacco non dipende dalle frasi lunghe: viene dalle cifre scritte in lettere nei dialoghi (per esempio «novantaduemilaseicentocinquanta») e dal lessico della sezione teorica. Per salire ancora bisognerebbe spezzare i dialoghi o mettere le cifre in numeri dentro le battute. Non l'ho fatto: la guida dice che le metriche sono un controllo, non un obiettivo.

## Per l'autore

1. **Omonimie dei fornitori**, ricerca web del 29 novembre 2026:
   - **«Trafilerie Venete»: esiste una «Trafilerie Venete S.a.s.»** a Santa Lucia di Piave (TV), registrata con un codice ATECO immobiliare. Esiste anche il gruppo reale **Acciaierie Venete**, che nel 2025 ha comprato le Trafilerie San Paolo. Il rischio di confusione è concreto: consiglio un nome neutro e non geografico.
   - **«Ferrometalli Sebina»: non risulta nessuna azienda con questo nome.** Esistono però aziende reali con «Sebin-» nel nome (Pressofusioni Sebine, Sebina Strutture Prefabbricate), e il nome richiama il Sebino. Il rischio è basso, ma un nome non geografico lo azzera.
   - In entrambi i casi serve una verifica sul Registro Imprese prima della stampa.
2. **Verifica tecnica con un tecnico vero:**
   - che tre decimi di ovalizzazione impediscano davvero l'ingresso nelle pinze dei torni;
   - che una «passata di sgrossatura» sia il modo realistico per recuperare quelle barre;
   - che il 99,8% di conformità sia plausibile per barre calibrate.
3. **Slovic e de Berker** hanno i dati bibliografici verificati ma non sono stati letti per intero. Vanno consultati prima della chiusura.
4. **Nome del file.** Il capitolo si chiama ormai «La guerra dei territori e i dati come armi», ma il file è ancora `…_FOGLI_EXCEL.md`. Se vuoi lo rinomino; va poi aggiornato `assemble_book.ps1`.
