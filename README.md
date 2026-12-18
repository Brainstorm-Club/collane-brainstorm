# collane-brainstorm — plugin `brainstormclub`

**Manuale online:** <https://brainstorm-club.github.io/collane-brainstorm/>

Plugin per Claude Code che impacchetta il modo in cui al **Brainstorm Club** si trasformano i log
di una campagna in un libro confezionato: **log → racconto → tre revisori → firma dell'autore →
copertina → EPUB → sito**. Un comando per ogni campagna, più gli script che fanno i controlli che prima si facevano a
occhio (e che ogni tanto saltavano).

Tutti i comandi hanno il prefisso comune **`/brainstormclub:`** (il nome del plugin): `/brainstormclub:korvaal stato`, `/brainstormclub:personaggi dnd-jr censisci`.

## Il patto: chi pensa, chi verifica, chi firma

Il plugin fa scrivere prosa a un modello. Il rischio non è che scriva male: è che scriva
abbastanza bene da essere firmata senza essere stata pensata. Per questo è costruito sul
**Triangolo del Pensare-Con** (*Pensare con LLM — the right way*, cap. 2):

| vertice | che cosa chiede | come lo fa rispettare il plugin |
|---|---|---|
| **Intento** | sapere che cosa si cerca prima del primo prompt | ogni comando apre con una riga d'intento da confermare: esplorare o chiudere, bozza o definitivo, criterio di riuscita |
| **Avversario** | costruire la verifica prima di leggere l'output | «Verifiche» scritte nella bibbia prima della stesura; script che misurano; tre passate che consegnano referti, non assoluzioni; il revisore di stile argomenta il contrario; soglie di rinuncia |
| **Editore** | la firma resta dell'autore | `firmato: "Nome Cognome, data"` nel `meta.yaml`, che il modello non scrive mai: senza, `controlla_volume.py` blocca il build |

La pressione non è uguale per tutto — un prompt di copertina si delega, un racconto definitivo si
pensa insieme, il canone e il sito sono dell'autore — e le soglie di rinuncia sono scritte prima.
Tutto in [`references/patto.md`](skills/collane-brainstorm/references/patto.md).

> **I volumi costruiti prima del patto non hanno `firmato:`.** Al prossimo rebuild l'autore li
> rilegge e li firma; `stato.py` li segnala come «non firmato» intanto.

## I comandi

| comando | collana | gioco |
|---|---|---|
| `/brainstormclub:collane` | tutte | panoramica e prossima mossa |
| `/brainstormclub:brancalonia` | Regno di Taglia | Brancalonia (Acheron Games) |
| `/brainstormclub:korvaal` | Il ciclo di Korvaal | Rogue Trader (W40K) |
| `/brainstormclub:dark-heresy` | ACTA HERETICA | Dark Heresy (Settore Calixis) |
| `/brainstormclub:dnd-jr` | Tiro Salvezza | D&D 5e nel Vecchio Mondo di Warhammer |
| `/brainstormclub:apocalisse` | Terre Desolate | Apocalisse (Acheron) |
| `/brainstormclub:heroes` | Dossier Scavengers | Heroes Unlimited (Palladium) |
| `/brainstormclub:personaggi` | una a scelta | l'anagrafe dei personaggi: evoluzione nei libri e ritratti |
| `/brainstormclub:collana` | una a scelta | la stessa pipeline per qualunque collana, comprese quelle create in locale |
| `/brainstormclub:nuova-collana` | — | progetta una collana nuova (gioco, voce, confezione, tono, copertine) e ne crea lo scheletro |

Ogni comando prende una **fase**:

```
/brainstormclub:korvaal stato
/brainstormclub:heroes log
/brainstormclub:apocalisse racconto
/brainstormclub:dnd-jr revisione
/brainstormclub:brancalonia copertina
/brainstormclub:dark-heresy epub miniera
/brainstormclub:korvaal sito origini
/brainstormclub:brancalonia fascicolo
/brainstormclub:brancalonia kdp voce-nella-stalla
```

| fase | che cosa fa |
|---|---|
| `stato` | dove si è fermata la pipeline, volume per volume |
| `log` | legge i log: eventi cardine, registro morti, materiale non usato, discrepanze |
| `racconto` | co-design socratico → outline → bibbia → stesura a blocchi |
| `revisione` | le tre passate: Redattore → Correttore di bozze → Revisore di stile |
| `personaggi` | l'anagrafe della collana: chi compare dove, come cambia, stato e morte, prompt del ritratto (comando `/brainstormclub:personaggi`) |
| `copertina` | scrive il prompt, poi **si ferma**; e controlla l'immagine quando arriva |
| `epub` | pre-build (firma compresa), build, verifica dell'uscita |
| `sito` | porta un volume finito sulle pagine di lettura (il caricamento FTP resta a mano) |
| `fascicolo` | avventure, bestiari e manuali da tavolo, impaginati in PDF |
| `kdp` | un fascicolo diventa un tascabile A5 in bianco e nero da vendere su Amazon KDP |

## Che cosa c'è dentro

```
plugin-collane/
├── commands/          un comando per collana + /brainstormclub:collane + /brainstormclub:personaggi
├── skills/collane-brainstorm/
│   ├── SKILL.md       il registro delle collane, le fasi, le regole ferme
│   └── references/    una reference per fase (personaggi compresa) + patto.md + giochi.md + regole-ferme.md
├── agents/            lettore-log · redattore · correttore-bozze · revisore-stile · anagrafe
├── templates/collana/ il modello di una collana nuova
├── docs/index.html  come è fatto questo plugin, e come se ne costruisce uno
└── scripts/
    ├── collane.json            registro delle collane (percorsi, slug, alias dei nomi file)
    ├── stato.py                panoramica della pipeline
    ├── controlla_volume.py     pre-build: firma, note orfane, manifest, prefissi, meta, spie di bozza
    ├── controlla_copertina.py  formato, 2:3, risoluzione, peso, tetto di 3 MB dell'EPUB
    ├── controlla_kdp.py        tascabile KDP: formato A5, pagine, dorso, font incorporati, dpi
    ├── personaggi.py           anagrafe: ordine della storia, apparizioni, morti, ritratti scaduti, indice, prompt
    ├── log_nuovi.py            log senza racconto o cambiati dopo
    ├── sentinella_sito.py      sito locale contro dominio: EPUB, sitemap, pagine interne
    └── nuova_collana.py        scheletro di una collana nuova da una scheda
```

Gli script si lanciano dalla radice `brainstorm/` e non modificano niente — tranne `personaggi.py nuovo` (crea uno scheletro, mai sopra una scheda esistente) e `personaggi.py indice` (rigenera `INDICE.md`):

```bash
python3 scripts/stato.py .
python3 scripts/stato.py . korvaal
python3 scripts/controlla_volume.py heroes taglie-di-londra
python3 scripts/controlla_volume.py brancalonia 5-teste --capitoli
python3 scripts/controlla_copertina.py apocalisse appestato
python3 scripts/personaggi.py . heroes stato
python3 scripts/personaggi.py . heroes nuovo "Darko"
python3 scripts/personaggi.py . heroes prompt darko
```

## Gli agenti

Cinque mestieri delegabili, tutti in sola lettura, che tornano come referto invece che come testo
riscritto:

| agente | quando |
|---|---|
| `anagrafe` | proporre o verificare le schede dei personaggi: aspetto con le fonti, evoluzione nell'ordine della storia, soggetto del ritratto |
| `lettore-log` | leggere i log senza riversarli in sessione: eventi cardine, registro morti, materiale mai usato, discrepanze |
| `redattore` | prima passata: coerenza, semine, orizzonte di conoscenza, canone, morti onorate |
| `correttore-bozze` | seconda passata: lingua, false friend, grafie canoniche, note orfane (lancia lo script) |
| `revisore-stile` | terza passata: tenuta della voce, tono, note, tagli |

Sullo stesso racconto vanno **in sequenza**; in parallelo si lanciano su racconti diversi.

## L'anagrafe dei personaggi

`/brainstormclub:personaggi <collana>` tiene una scheda per personaggio in `<progetto>/assets/personaggi/`:
chi è, com'è fatto (ogni tratto con la sua fonte `file:riga`), e una tabella d'evoluzione con una
riga per ogni racconto in cui compare, **nell'ordine della storia** — i prequel vengono prima, e la
cicatrice presa nel quinto libro non c'è nel primo.

`personaggi.py stato` confronta le schede con i testi: trova i racconti in cui un personaggio
compare ma la scheda non ne parla, i morti che ricompaiono dopo `morto_in`, i personaggi assenti
dal canone, e i **ritratti scaduti** — quando l'aspetto è cambiato dopo il racconto per cui il
prompt era stato scritto.

Il ritratto funziona come le copertine: `_stile.md` è il contenitore comune della collana (stile,
luce, *Avoid*, con il segnaposto `{SOGGETTO}`), la scheda porta solo il soggetto.
`personaggi.py prompt <scheda>` li compone. L'immagine la genera l'utente.

## Creare una collana nuova

`/brainstormclub:nuova-collana` porta l'autore attraverso dieci domande, una alla volta: gioco e log,
modello di voce (narratore unico, polifonia, cornice più deposizioni), chi racconta, forma delle note,
confezione, tono e tesi, apertura dei volumi, stile di copertine e ritratti, nomi e slug, lunghezza.
Le sei collane del club sono i modelli da cui partire e da cui distinguersi.

Le risposte diventano una **scheda** JSON che l'autore approva; poi

```bash
python3 scripts/nuova_collana.py . scheda.json --prova
python3 scripts/nuova_collana.py . scheda.json
```

crea la cartella con `CLAUDE.md`, brief, canone vuoto, colofone, CSS, stile dei ritratti, modello di
volume e `build_epub.sh` (che non costruisce senza copertina), e registra la collana in
`collane.local.json` della radice. Il registro del plugin resta generico: chi aggiorna il plugin non
perde le proprie collane. Da lì si lavora con `/brainstormclub:collana <chiave> <fase>`.

## Le attività pianificate

Tre attività locali, nella sezione *Scheduled* dell'app desktop, **lanciate a mano** (nessuna cadenza
fissata; se ne vuoi una, la imposti dall'app):

| attività | che cosa fa | dove scrive |
|---|---|---|
| **Bollettino delle collane** | `stato.py` + `log_nuovi.py` su tutte le collane; le tre cose da fare per prime | `brainstorm/bollettini/AAAA-MM-GG-collane.md` |
| **Sentinella del sito** | `sentinella_sito.py`: EPUB del sito contro quelli costruiti, URL della sitemap sul dominio, pagine interne che devono dare 404; la lista dei file da caricare via FTP | `brainstorm/bollettini/AAAA-MM-GG-sito.md` |
| **Lettore dei log nuovi** | per ogni log nuovo o cambiato senza referto, una bozza di referto di lettura | `<collana>/assets/referti/referto-log-<n>-bozza.md` |

I bollettini sono **sempre privati**: la cartella è esclusa da git e non vanno da nessun'altra parte.
Nessuna attività tocca libri, canone, schede, firme, copertine o FTP: preparano il tavolo, decide
l'autore. Girano solo con l'app aperta.

`log_nuovi.py` considera «coperto» un log citato per nome nelle bibbie, nel canone o nel CLAUDE.md
della collana; chi non cita i log per nome li dichiara in `log/COPERTURA.txt`
(`<file>  <racconto|escluso>  [nota]`).

## Il manuale

[`docs/index.html`](docs/index.html) — «Dal tavolo al libro», scritto per i master che vorrebbero
fare qualcosa di simile. Ogni capitolo ha una parte descrittiva per chi non è del mestiere (che cosa
sono prompt, skill, plugin, agenti, comandi e script; il percorso di un libro; chi decide che cosa) e
un riquadro tecnico comprimibile con file, comandi ed esempi. Usa il design system del club e si apre
in un browser.

## Installare

Dal repository GitHub:

```bash
claude plugin marketplace add Brainstorm-Club/collane-brainstorm
```

```bash
claude plugin install brainstormclub@brainstorm-club
```

Da una copia locale (si aggiorna da sola quando modifichi i file):

```bash
claude plugin marketplace add ./collane-brainstorm
```

In alternativa, senza plugin: copiare `skills/collane-brainstorm/` in `~/.claude/skills/`,
`agents/*.md` in `~/.claude/agents/` e `commands/*.md` in `~/.claude/commands/`. In quel caso
`${CLAUDE_PLUGIN_ROOT}` non è definito e i percorsi degli script vanno scritti per esteso.

## Usarlo fuori dal Brainstorm Club

Il plugin è scritto per le sei collane del club, ma la struttura è riusabile: le collane stanno
tutte in `scripts/collane.json` e nella tabella di `SKILL.md`. Per adattarlo a un altro tavolo si
riscrive il registro, `references/giochi.md` e i comandi; gli script, le fasi e gli agenti restano.
Il [manuale](docs/index.html) spiega perché è fatto così.

## Che cosa dà per scontato

- la radice `brainstorm/` con dentro le cartelle delle campagne, `sito/` e `impaginatore/`;
- `pandoc` ≥ 3.1 per i build EPUB, `python3`, e per i fascicoli `node` + Microsoft Edge;
- il `CLAUDE.md` di ogni campagna, che resta **l'autorità** su voce, tono e confezione: la skill
  dice come si lavora, quei file dicono che cosa è vero in quella collana.

## Le regole che il plugin difende

1. Niente copertina senza la firma dell'autore, niente EPUB senza copertina.
2. Se un personaggio muore nel log, muore nel racconto.
3. Il racconto è fonte unica: i volumi lo compongono, non lo copiano.
4. Niente note orfane.
5. `front.md` e `timeline.md` entrano nell'EPUB: prosa finita, mai bozza.
6. Il sito si carica via FTP a mano: una build non è una pubblicazione.
7. Quello che resta fuori diventa una issue, non una riga in chat.

La versione lunga, col perché di ognuna, sta in
`skills/collane-brainstorm/references/regole-ferme.md`.
