# Fase `kdp` — un fascicolo diventa un tascabile in vendita su Amazon

Si parte da un fascicolo finito (`fase-fascicolo.md`) e si arriva a due PDF da caricare su Amazon
KDP: l'**interno** in A5, bianco e nero, e la **copertina intera** (retro, dorso, fronte). Il
caricamento, la copia di prova e la pubblicazione restano all'autore: KDP non ha un modo per farli
da qui, e un libro in vendita è un passo che non si annulla.

Vale tutto quello che vale per i fascicoli (i quattro principi, «sta in piedi da solo»), più una
cosa nuova: **questo è un prodotto in vendita**, e le regole sui diritti cambiano.

## 1. Prima di tutto, i diritti

Lo studio sui diritti del dicembre 2026 dice (non è un parere legale: per una licenza o un dubbio vero si chiede a un avvocato):

- **Liberi**: le regole del SRD 5.2.1 (e 5.1) sotto CC-BY-4.0, con l'attribuzione; la dicitura
  «compatibile con la quinta edizione»; i nomi e i luoghi inventati da noi; il tono picaresco
  all'italiana, che non è di nessuno.
- **Riservati**: tutto Brancalonia. Il marchio, l'ambientazione (Regno di Taglia, i suoi luoghi,
  santi e fazioni), le razze e le classi proprie (morgante, malebranche, marionetta, benandante,
  miracolaro, scaramante e le altre), e le regole proprie: **Malefatte, Taglia, Cricca, Rissa,
  Sbraco, Covo**, il Condottiero come nome del master. Acheron non concede licenze a terzi come
  prassi: una licenza si chiede caso per caso (games@acheron.it). Il Regno di Taglia e Penumbria
  vengono da Ignoranza Eroica, che ne tiene i diritti.

I fascicoli del club usano tutte queste cose, perché sono materiale gratuito dei giocatori. Per
venderli, l'autore ha scelto (18 dicembre 2026) la strada **`5e`**, scritta in `kdp/meta.yaml`
come `strada: 5e`:

- **le meccaniche sono quelle della 5E (SRD)**: ogni regola propria di Brancalonia nel testo
  (Malefatte, Taglia, Rissa, Sbraco, Covo) si sostituisce con una meccanica del SRD che faccia lo
  stesso lavoro al tavolo, o con una conseguenza narrativa, o si toglie dove la scena regge senza;
- **il manuale di Brancalonia si può citare per nome**, come riferimento facoltativo per chi lo
  possiede, in un riquadro a parte: «*Se giocate con Brancalonia*: qui vale la Rissa, *Manuale
  di Ambientazione*, p. 51». Il riquadro dice dove guardare, **non riporta e non riassume le
  regole**, e il libro si gioca per intero anche senza;
- il libro non usa il marchio Brancalonia in copertina né nel titolo, e nel colofone dice che
  non è affiliato né approvato da Acheron Games;
- il mondo è picaresco all'italiana e resta generico: si dice **«il Regno»**, senza altro nome,
  al posto del Regno di Taglia e di Penumbria; i **santi sono inventati da noi** (nome, difetto,
  bestemmia propria) e si registrano in `kdp/differenze.md` perché restino gli stessi in tutti i
  libri; razze e classi proprie del manuale diventano quelle del SRD.

Sulla copertina, al posto del marchio, la dicitura scelta dall'autore:
«*Avventura compatibile con la quinta edizione, per canaglie di 3° e 4° livello in un mondo
picaresco e rocambolesco*» (il livello si adatta al libro).

### Il vocabolario già deciso

Vale per tutti i libri della strada `5e`, perché il Regno resti lo stesso da un libro all'altro
(decisioni dell'autore, 18 dicembre 2026; l'elenco completo per libro sta nei `kdp/differenze.md`):

| nel fascicolo | nel libro |
|---|---|
| Regno di Taglia, Penumbria | il Regno |
| Volturnia | il Meridione |
| Apollonia | la capitale, senza nome (niente città vere come Napoli) |
| Fischia, Sprucida, Versuvio | l'Isola, lo Scoglio; la Montagna senza nome |
| Mar di Zaffiro | il mare |
| Onorata Società, Cupola | la mala, con un nome generico |
| San Nicolone, Santa Zitellona | **Sant'Alicio** (moltiplicò le alici), **Santa Maritella** (fa sposare le nipoti brutte) |
| Condottiero | Master |
| Cricca, Canaglie (regole) | cricca, canaglie, in minuscolo |
| Volgare, Draconiano; draconiano | Comune; antico |
| morgante, miracolaro, Dotata | omone o gigantessa, chierico, «ha un po' di magia nelle mani» |
| gulo / guli, malombra | ghoul, «palla di ghoul», anima dannata, con scheda nostra |
| Ciarpame Magico, Emeriticenza | oggetti magici, livello |

Un santo nuovo si inventa con nome, difetto e miracolo, e si aggiunge qui.

### La scazzottata al posto della Rissa

La Rissa di Brancalonia (batoste, saccagnate, Marmaglia, Trofeo) diventa una **scazzottata** con
le regole normali del combattimento: chi porta a 0 punti ferita un avversario in mischia lo
stende privo di sensi invece di ucciderlo, come dice il regolamento base. Il testo dà:

- una **tabellina** con CA, PF e un attacco a mani nude per ogni tipo di avversario (comparsa:
  CA 10–12, PF 4–11, pugno +2/+3, 1 o 1d4+1; capo: due pugni +4/+5, 1d4+2/+3), ricavata dalle
  caratteristiche del suo blocco statistiche se ce l'ha;
- gli **oggetti di scena** con un effetto del SRD (avvelenato, accecato, trattenuto, 1d4 o 1d8
  danni), ciascuno «una volta sola»;
- una regola per **finire presto** (dopo tre round entra qualcuno, o ci si arrende a metà PF);
- chi sfodera una lama trasforma la scazzottata in un combattimento vero;
- il riquadro «Se giocate con Brancalonia» con Rissa pp. 51–56 e profili a p. 56.

Al posto di Malefatte, Taglia e Sbraco resta la **conseguenza in società** (i birri, le porte che
si chiudono, chi riconosce la faccia), con le pagine (Sbraco p. 42, Malefatte p. 47) nel riquadro.

Le altre due strade restano possibili per libri futuri: **licenza** (si chiede ad Acheron e il
testo resta quasi com'è) e **regole nostre** (meccaniche inventate da noi al posto di quelle
riservate). Finché `strada:` non è scritto in `kdp/meta.yaml`, si impagina solo una **prova**:
niente metadati per la vendita e niente file da caricare.

### Il censimento, prima di toccare il testo

Con le strade `5e` e `regole-nostre`, si parte da un elenco misurato, non da una lettura:

```bash
grep -n -i -E "brancalonia|acheron|regno di taglia|penumbria|malefatt|taglia|cricca|rissa|sbraco|covo|condottiero|gransold|manuale di ambientazione|morgante|malebranche|marionett|benandante|miracolar|scaramant|fandonic|draconian|volgare|dotat|ciarpame|emeritic|equitaglia|regi registri|volturnia|apollonia|zaffiro|fischia|sprucida|versuvio|onorata|cupola|crimini|due scille|nicolone|zitellona|gul[oi]|malombra|corvoragn|beccamort|macaronicon|bestiario" <slug>.md
```

Ogni riga diventa una voce di `kdp/differenze.md` con: dove sta, che cosa c'è, che cosa la
sostituisce, perché. Alcune voci sono parole comuni dell'italiano (una «cricca» di ladri, una
«rissa» all'osteria): restano, purché non siano la regola di Brancalonia con quel nome. Le
sostituzioni di meccanica si **progettano con l'autore**, in modo socratico, una per volta: sono
game design, non correzione di bozze. Una meccanica nuova deve fare lo stesso lavoro al tavolo
(una Malefatta tiene il conto delle canagliate e prima o poi presenta il conto), non solo cambiare
nome. Dove una scena regge senza la meccanica, toglierla è una strada legittima.

I rimandi ai manuali dell'editore con la pagina («*Manuale di Ambientazione*, pp. 51–56») non
possono restare nel testo di gioco: il lettore deve poter giocare con **questo libro e le regole
del SRD**, e basta. Con la strada `5e` si spostano nei riquadri «Se giocate con Brancalonia»,
come rimandi e non come regole.

## 2. Dove vive

```
brancalonia/avventure/<slug>/kdp/
├── meta.yaml          strada, titolo, sottotitolo, autore, carta, firmato (lo scrive l'autore)
├── <slug>-kdp.md      l'edizione in vendita
├── differenze.md      ogni scarto dal fascicolo, col perché
├── retro.txt          la quarta di copertina
├── metadati.md        tutto quello che si scrive nel modulo KDP
├── illustrazioni/     prompt.md + le immagini
├── <slug>-kdp.pdf     interno
└── <slug>-copertina.pdf (+ -guide.png)
```

**Il fascicolo resta la fonte.** L'edizione KDP è un'opera derivata e diversa per regole e nomi,
quindi vive in un file suo; ma ogni correzione di trama o di lingua si fa **prima nel fascicolo** e
poi si porta qui, e `differenze.md` dice esattamente che cosa diverge e perché. Una differenza non
registrata è un errore.

## 3. Che cosa si aggiunge rispetto al fascicolo

- **Autore**: per i tascabili di Brancalonia si firma sempre **Nanoc Orabrabli**, lo pseudonimo
  della collana: in copertina, sul dorso, nel frontespizio, nel colofone e nel campo autore di KDP.
- **Colofone da libro**: titolo, autore, «Prima edizione, <anno>», copyright, ISBN (o «ISBN
  assegnato da KDP»), crediti delle illustrazioni, l'attribuzione del SRD con il testo esatto
  della traduzione italiana (la stessa di `dnd-companion/DATA-SOURCES.md`), e la dicitura
  «compatibile con la quinta edizione», mai il nome di un prodotto Wizards of the Coast.
- **Contesto**: due-quattro pagine per chi non ha mai giocato in questo mondo: tono, luoghi, chi
  comanda, come si muore. Con la strada `regole-nostre` è il posto dove vivono anche le regole
  nostre o del SRD che sostituiscono quelle riservate.
- **Blocchi statistiche** completi nel formato del SRD per ogni PNG che combatte, e scheda breve
  per chi parla soltanto (che cosa vuole, che cosa sa, che CD per convincerlo). I numeri si
  **ricalcolano con uno script** prima della revisione: modificatore = (punteggio − 10) // 2;
  bonus di competenza dal GS; tiro per colpire = modificatore + competenza; CD = 8 + competenza +
  modificatore; PF medi = media dei dadi + COS × numero di dadi; GS confrontato con le tabelle del
  SRD (scarto di più di 1: si segnala). Solo mostri, incantesimi e oggetti del SRD o nostri.
- **Mappe** in SVG dentro `.mappa`, già leggibili in bianco e nero: solo nero, bianco e due grigi
  pieni (20% e 50%), tratto da 0,25 pt in su, testo da 7 pt in su, griglia da 1,5 m per le mappe
  tattiche, numeri richiamati nel testo.
- **Illustrazioni**: tratto a china, alto contrasto, una per parte maggiore più i ritratti dei PNG
  principali. Mai lo stile riconoscibile di un illustratore vivente o dei manuali dell'editore.
  Si scrive il prompt in `illustrazioni/prompt.md` con il contenitore di stile della collana; se
  la sessione ha uno strumento per generare immagini si generano, altrimenti ci si **ferma** e le
  genera l'autore, come per le copertine. Si annota quali sono fatte con un'IA: KDP lo chiede.

## 4. Impaginare

```bash
impaginatore/impagina.sh brancalonia/avventure/<slug>/kdp/<slug>-kdp.md --titolo "…" \
  --tipo avventura --formato kdp-a5
python3 impaginatore/copertina_kdp.py --interno brancalonia/avventure/<slug>/kdp/<slug>-kdp.pdf \
  --fronte <immagine> --titolo "…" --sottotitolo "…" --autore "…" \
  --retro brancalonia/avventure/<slug>/kdp/retro.txt --carta bianca \
  --out brancalonia/avventure/<slug>/kdp/<slug>-copertina.pdf
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/controlla_kdp.py \
  brancalonia/avventure/<slug>/kdp/<slug>-kdp.pdf brancalonia/avventure/<slug>/kdp/<slug>-copertina.pdf
```

Con le strade `5e` e `regole-nostre` non si passa `--tema brancalonia`: il suo piè di pagina nomina
l'editore. In `kdp-a5` il piè di pagina è comunque solo il numero.

Da sapere prima di cominciare:

- Un fascicolo A4 di 20-30 pagine diventa un A5 di 30-65. Sotto le 80 pagine KDP non stampa
  niente sul dorso.
- Il dorso dipende dal numero di pagine: **ogni volta che l'interno cambia, si rifà la copertina**.
  `controlla_kdp.py` se ne accorge.
- Le copertine fatte per l'EPUB e il sito sono troppo piccole: per l'A5 a 300 dpi il fronte vuole
  almeno 1786 × 2556 px. `copertina_kdp.py` lo dice; la soluzione è rigenerare l'immagine più
  grande, non ingrandirla.
- La copertina KDP è sempre a colori, anche con l'interno in bianco e nero.

## 5. Revisione e firma

Dopo ogni modifica a `<slug>-kdp.md`, i **tre revisori** in ordine (`fase-revisione.md`). Il
Redattore controlla anche che `differenze.md` spieghi ogni scarto dal fascicolo e che testo,
blocchi statistiche e mappe dicano le stesse cose; il Correttore di bozze controlla la
terminologia italiana del SRD.

Prima di preparare i file da caricare, l'autore legge l'edizione per intero e scrive `firmato:`
in `kdp/meta.yaml`. **Il modello non scrive mai quel campo.**

## 6. Metadati e consegna

`kdp/metadati.md`: titolo, sottotitolo, autore, descrizione (fino a 4.000 caratteri, senza marchi
altrui), sette parole chiave, categorie, lingua, carta, finitura della copertina, ISBN, risposte
alle domande di KDP sui contenuti generati con IA (testo, immagini), e una nota sul prezzo da
calcolare col calcolatore dei costi di stampa di KDP.

Alla fine si elencano all'autore i due PDF e i metadati, e gli si ricorda che il caricamento,
l'ordine di una **copia di prova** e la pubblicazione li fa lui. Le misure KDP di questa fase sono
di dicembre 2026: se il calcolatore di KDP dice altro, vince KDP, e si correggono `kdp-a5.css`,
`copertina_kdp.py` e `controlla_kdp.py`.
