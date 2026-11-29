# Audiolibro

Il libro letto con Qwen3-TTS (modello aperto, licenza Apache 2.0) su Google Colab.

## File

| File | A che cosa serve |
|---|---|
| `prepara_testo.py` | Trasforma i capitoli in testo da leggere ad alta voce e scrive `copione.json` e `testo/`. |
| `lessico.tsv` | Come vanno lette sigle, codici e nomi di file (O.M.P., RSU, VR-2026-8891-CONF…). Si modifica a mano. |
| `copione.json` | Il testo diviso in capitoli, paragrafi e blocchi: è il file che il notebook legge. |
| `testo/` | Lo stesso copione in testo semplice, per rileggerlo prima di generare l'audio. |
| `Audiolibro_Qwen3TTS.ipynb` | Il notebook per Colab. |

## Procedura

1. Se hai cambiato i capitoli, rigenera il copione:
   ```bash
   python3 audiolibro/prepara_testo.py
   ```
   Lo script si ferma con un errore se nel testo restano cifre o simboli che la voce non saprebbe leggere.
2. Copia `copione.json` nella cartella `Audiolibro_IlTuoCorpo` del tuo Google Drive.
3. Apri `Audiolibro_Qwen3TTS.ipynb` in Colab, scegli una GPU A100 (o L4) ed esegui le celle in ordine.

## Che cosa fa il notebook

- **Voce:** crea tre voci da una descrizione e tu scegli, oppure clona una tua registrazione di 10-20 secondi. La voce scelta resta su Drive, quindi il narratore è lo stesso in tutti i capitoli.
- **Lettura:** genera i blocchi a lotti e salva ognuno su Drive appena è pronto. Se Colab si disconnette, riparte da dove era arrivato.
- **Controllo:** Whisper large-v3 riascolta ogni blocco. Se la trascrizione si discosta dal testo o la durata è anomala, il blocco viene rigenerato fino a tre volte. I blocchi che restano dubbi finiscono in `controllo.csv`.
- **Montaggio:** pause tra frasi, paragrafi e titoli; volume a -19 LUFS con picco a -3 dB, nella fascia richiesta dagli audiolibri; un MP3 per capitolo e un M4B con i capitoli.

## Pronuncia

Se una parola viene letta male:
- aggiungi una riga in `lessico.tsv`;
- rigenera il copione;
- nel notebook cancella i blocchi interessati con `rifai([...])`;
- riesegui la cella 6.
