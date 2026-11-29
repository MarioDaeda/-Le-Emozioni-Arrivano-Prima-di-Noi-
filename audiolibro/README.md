# Audiolibro

Il libro letto ad alta voce su Google Colab, con due notebook:

| Notebook | Modello | GPU | Quando usarlo |
|---|---|---|---|
| `Audiolibro_FishDrama3.ipynb` | Fish Audio Drama 3 (ottobre 2026), costruito per i testi lunghi | **G4** (96 GB); A100 80 GB non provata | **La versione di qualità.** Licenza Fish Audio Community: uso commerciale libero sotto i 500.000 dollari di ricavi annui, con la dicitura «Built with Fish Audio». |
| `Audiolibro_Qwen3TTS.ipynb` | Qwen3-TTS 1.7B | L4 o A100 | Alternativa più leggera, licenza Apache 2.0. |

Il notebook Drama 3 genera un paragrafo per volta: il modello lo divide da solo in pezzi di circa 300 byte e passa a ogni pezzo il primo e l'ultimo già letti, così voce e intonazione restano coerenti.

## File

| File | A che cosa serve |
|---|---|
| `prepara_testo.py` | Trasforma i capitoli in testo da leggere ad alta voce e scrive `copione.json` e `testo/`. |
| `lessico.tsv` | Come vanno lette sigle, codici e nomi di file (O.M.P., RSU, VR-2026-8891-CONF…). Si modifica a mano. |
| `copione.json` | Il testo diviso in capitoli, paragrafi e blocchi: è il file che il notebook legge. |
| `testo/` | Lo stesso copione in testo semplice, per rileggerlo prima di generare l'audio. |
| `Audiolibro_FishDrama3.ipynb`, `Audiolibro_Qwen3TTS.ipynb` | I notebook per Colab. |

## Procedura

1. Se hai cambiato i capitoli, rigenera il copione:
   ```bash
   python3 audiolibro/prepara_testo.py
   ```
   Lo script si ferma con un errore se nel testo restano cifre o simboli che la voce non saprebbe leggere.
2. Copia `copione.json` nella cartella `Audiolibro_IlTuoCorpo` del tuo Google Drive.
3. Apri `Audiolibro_FishDrama3.ipynb` in Colab, scegli la GPU G4 ed esegui le celle in ordine.

## Che cosa fa il notebook

- **Voce:** propone alcune voci candidate e tu scegli, oppure usa una tua registrazione di 15-30 secondi. La voce scelta resta su Drive, quindi il narratore è lo stesso in tutti i capitoli.
- **Lettura:** genera il testo e salva ogni pezzo su Drive appena è pronto. Se Colab si disconnette, riparte da dove era arrivato.
- **Controllo:** Whisper large-v3 riascolta ogni blocco. Se la trascrizione si discosta dal testo o la durata è anomala, il pezzo viene rigenerato fino a tre volte. I pezzi che restano dubbi finiscono in `controllo.csv`.
- **Montaggio:** pause tra frasi, paragrafi e titoli; volume a -19 LUFS con picco a -3 dB, nella fascia richiesta dagli audiolibri; un MP3 per capitolo e un M4B con i capitoli.

## Pronuncia

Se una parola viene letta male:
- aggiungi una riga in `lessico.tsv`;
- rigenera il copione;
- nel notebook cancella i pezzi interessati con `rifai([...])`;
- riesegui la cella 6.
