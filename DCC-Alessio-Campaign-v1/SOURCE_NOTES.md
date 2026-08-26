# Source notes

## Riferimento
Architettura di riferimento:
`https://github.com/bluebrazelton-dotcom/Dungeon-Crawler-Carl-TTRPGv2`

Sono stati mantenuti i principi generali:
- documenti persistenti separati dai salvataggi;
- Build → Story → Play;
- source-of-truth meccanica unica;
- RNG esterno obbligatorio;
- thread tracker, moments log e voice bible;
- snapshot e handoff;
- pacchetti per piano.

## Scelte di questa implementazione
- Nessuno stato Doug/Casey è stato importato.
- Nessun boss, PNG o segreto del Piano 1 originale è stato importato.
- I file sono Markdown/JSON/Python per essere facili da versionare.
- Il Chaos Engine è una nuova implementazione usando solo Python standard library.
- Le regole sono sintetizzate/normalizzate per la nuova campagna e potranno essere versionate.
