# Prompt per la revisione critica del libro con più modelli

Da usare con modelli diversi (Claude, GPT, Gemini, Mistral, Qwen…), allegando `lettura/IL_TUO_CORPO_HA_RAGIONE_TU_NO_LIBRO_COMPLETO.pdf` (o il `.docx`, o il `.md`).

**Come usarlo**
- Il prompt è uguale per tutti: le risposte hanno lo stesso formato e si possono confrontare e unire.
- Se un modello non riesce a leggere tutto il libro insieme, usa la **variante per capitolo** (in fondo) e mandagli un capitolo alla volta.
- Per unire le revisioni c'è il **prompt di sintesi**, alla fine.

---

## Prompt principale (copia da qui)

Sei un editor senior di saggistica italiana, con esperienza di psicologia delle emozioni e di piccola e media impresa manifatturiera. Ti allego il manoscritto completo di un libro: *Il tuo corpo ha ragione, tu no. Perché in azienda reagiamo prima di pensare — e come fermarsi in tempo*. Ti chiedo una **revisione critica severa e verificabile**, non un giudizio di cortesia.

### Il libro
- **Genere:** saggistica narrativa sulle emozioni nel lavoro.
- **Lettore:** manager e imprenditori di PMI. Persone colte ma non specialiste, che leggono la sera, stanche.
- **Struttura dei capitoli:** ogni capitolo ha cinque atti:
  1. una scena in cui scatta la reazione;
  2. un confronto con una persona vicina («la telecamera»);
  3. la spiegazione scientifica e la «mappa minima» (fatto → significato attribuito → emozione → impulso → comportamento → conseguenza);
  4. il ritorno nella stanza, con un accordo sobrio e parziale;
  5. gli strumenti: «Mettilo in pratica», «Da ricordare», raccordo al capitolo dopo.
- **Tesi:** il segnale del corpo è reale; la causa che gli attribuisci va verificata.
- **Ambientazione:** quattro aziende inventate di una filiera veronese (Omnia, O.M.P. Precision, NexSys, LogiDistretto) e uno studio legale (Studio Colombo). L'azione va da novembre 2025 a marzo 2026.

### Che cosa devi cercare (in ordine di importanza)
1. **Errori di continuità.** Date e giorni della settimana, età, cifre che non tornano tra capitoli, nomi, ruoli, oggetti, chi sa che cosa e quando. Esempio: un personaggio che sa una cosa che nessuno gli ha detto.
2. **Plausibilità.** Ci sono cose che un imprenditore, un capofficina, un bancario, un avvocato o un medico riconoscerebbero come false o ingenue: procedure, tempi, cifre, comportamenti professionali?
3. **Scienza.** Ci sono affermazioni più forti di quanto la fonte sostenga, modelli presentati come fatti accertati, o autori citati in modo impreciso? Gli autori citati sono: Lazarus, Lazarus e Folkman, Damasio, Barrett, Kahneman, Watzlawick, Tamir, Vervliet, de Berker, Rousseau, Eisenberger e Lieberman, Slovic, Michotte, Dean, Brandes e Dharwadkar. **Non inventare riferimenti bibliografici.** Se non sei sicuro di che cosa dica una fonte, scrivilo.
4. **Personaggi.** Il narratore entra nella testa degli altri, o dà per certe le intenzioni dei personaggi? C'è qualcuno che fa da «coach» o da mentore perfetto? Ci sono trasformazioni troppo rapide, finali consolatori, accordi troppo facili?
5. **Struttura.** Ci sono ripetizioni tra capitoli (stessi concetti spiegati due volte, stesse formule, stessi gesti)? Sezioni deboli o inutili? Esercizi che non corrispondono alla scena? Domande cardine che non sono le stesse fra teoria, scena ed esercizio?
6. **Voce e frase.** Ci sono passaggi dove la voce cambia, frasi che si inceppano ad alta voce, gergo non necessario, un «tu» al lettore che accusa invece di invitare?
7. **Efficacia per il lettore.** Il libro mantiene la promessa del titolo? Gli strumenti si possono davvero usare il lunedì mattina? Che cosa manca a un manager per applicarli?

### Regole
- **Cita sempre il testo esatto** (al massimo 25 parole), con capitolo e sezione. Niente rilievi senza citazione.
- **Non riscrivere il libro.** Per ogni problema proponi l'intervento minimo: togliere, spostare, riformulare una frase. Non aggiungere fatti, scene, personaggi o fonti nuovi; se pensi che servano, segnalalo come domanda all'autore.
- **Separa i fatti dalle opinioni.** Un errore di calendario è un fatto; «questa scena è debole» è un'opinione e va motivata.
- **Non segnalare i punti già noti** elencati qui sotto, a meno che tu non trovi un problema nuovo legato a loro.
- **Sii onesto sui tuoi limiti.** Se non hai potuto leggere una parte, o non sei sicuro di un dato tecnico, scrivilo.
- **Niente complimenti generici.** I punti di forza vanno indicati solo se precisi e utili a capire che cosa non va toccato.

### Decisioni già prese (non rimetterle in discussione)
- Il titolo e la sua tesi; i Modelli A e B; la mappa minima; i cinque atti.
- «Da ricordare» con tre punti per capitolo.
- Le cifre dette dai personaggi sono scritte in lettere.
- Le aziende, le persone e le cifre sono inventate; il libro non ha note a piè di pagina.
- Il Gulpease dei capitoli sta intorno a 60. Non proporre di spezzare i dialoghi solo per alzarlo.

### Punti già noti (non segnalarli di nuovo)
- I dettagli bancari del cap. 3 (garanzia consortile, tassi del 3% e del 5,85%, anticipo fatture) sono in verifica con un commercialista.
- I patti parasociali del cap. 8 sono in verifica con un avvocato; l'emicrania con aura del cap. 8 con un medico.
- La tabella a sei colonne della mappa sinottica (epilogo) verrà reimpaginata.
- «Ferrari» (amministratore delegato di O.M.P.) e «Ferretti» (analista della banca, cap. 3) si somigliano: scelta consapevole.
- I nomi dei fornitori «Trafilerie Venete» e «Ferrometalli Sebina» (cap. 6) sono in verifica per possibili omonimie.

### Formato della risposta (rispettalo esattamente)

**1. Giudizio complessivo**: al massimo 150 parole. Il libro mantiene la promessa? Qual è il suo problema principale?

**2. Rilievi**: una tabella con queste colonne, in ordine di gravità.

| ID | Gravità | Categoria | Dove | Citazione | Problema | Intervento minimo proposto | Fatto o opinione |
|---|---|---|---|---|---|---|---|

- **ID:** R01, R02…
- **Gravità:** ALTA (errore di fatto, continuità o scienza, oppure problema che il lettore noterebbe), MEDIA (indebolisce il capitolo), BASSA (rifinitura).
- **Categoria:** continuità, plausibilità, scienza, personaggi, struttura, voce, efficacia.
- **Dove:** capitolo e sezione, per esempio «Cap. 4 — Tre sedie e un foglio di carta da pacchi».
- Al massimo **40 rilievi**: scegli i più importanti.

**3. Domande per l'autore**: decisioni che non puoi prendere tu, al massimo 10.

**4. Che cosa non toccare**: da 3 a 5 elementi che funzionano e che un'altra revisione potrebbe rovinare.

**5. Limiti di questa revisione**: che cosa non hai potuto verificare o leggere.

---

## Variante per capitolo

Se il modello non regge l'intero libro, usa il prompt principale con queste modifiche:

1. Sostituisci la prima frase con: «Ti allego **un capitolo** di un libro (indicare il capitolo). Per la continuità, ecco un riassunto dei fatti dei capitoli precedenti:», e incolla la sezione del capitolo dal file `progetto/08_REGISTRO_DELLA_CONTINUITÀ.md` (le voci «Decisioni dell'autore: riscrittura del capitolo N»).
2. Nel formato della risposta: al massimo 15 rilievi; giudizio complessivo di 80 parole al massimo.

---

## Prompt di sintesi (per unire le revisioni)

Ti allego N revisioni critiche dello stesso libro, fatte da modelli diversi con lo stesso formato. Uniscile in un solo elenco.

1. **Raggruppa** i rilievi che parlano dello stesso problema, anche se citano frasi diverse. Per ogni gruppo indica quanti modelli lo hanno segnalato e quali (per esempio «3 su 5: A, B, D»).
2. **Verifica le citazioni**: segna come «citazione non trovata» ogni rilievo la cui citazione non compare nel testo che ti allego. Probabilmente il modello l'ha inventata, e il rilievo va scartato.
3. **Ordina** per gravità e poi per numero di modelli concordi.
4. **Separa** in tre liste:
   - **Da correggere**: errori di fatto, continuità o scienza confermati.
   - **Da valutare**: opinioni condivise da almeno due modelli.
   - **Isolati**: opinioni di un solo modello. Tienile, ma in fondo.
5. **Segnala i contrasti**: dove due modelli propongono interventi opposti sullo stesso passo, mostrali uno accanto all'altro senza scegliere.
6. Non aggiungere rilievi tuoi. Se ne noti uno importante, mettilo in una sezione separata «Osservazioni del sintetizzatore».

Formato: le stesse colonne della tabella dei rilievi, con in più «Modelli» e «Citazione verificata (sì/no)».
