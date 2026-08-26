# MASTER FILE INDEX

Caricare questo indice all'inizio di ogni sessione.

## Root
- `README.md` — panoramica e avvio.
- `SOURCE_NOTES.md` — provenienza e scelte di implementazione.

## 00_Campaign — persistente
### Meccanica
- `Combat_Cheat_Sheet.md` — **fonte di verità meccanica; caricare in ogni Play Session**.
- `Chat_System.md` — regole HUD/chat.

### Continuità
- `Campaign_Spine.md` — un paragrafo per piano.
- `Thread_Tracker.md` — thread aperti e pressione 1–5.
- `Moments_Log.md` — momenti emotivi curati, max 30.
- `Voice_Bible.md` — voce dei personaggi attivi e del Dungeon AI.
- `Character_Index.md` — elenco compatto dei PNG.
- `Crawler_Dossiers.md` — schede dei Crawler.

### Stato e logistica
- `Master_Inventory.md`
- `Pet_Companion_Registry.md`
- `Crafting_Log.md`
- `Reputation_Ledger.md`
- `Contract_Obligation_Log.md`
- `Dungeon_State_Log.md`
- `Discovery_Index.md`

### Protocolli
- `Session_Zero_Protocol.md`
- `Build_Session_Protocol.md`
- `Story_Session_Protocol.md`
- `Play_Session_Protocol.md`
- `Health_Check_Template.md`

## 01_Characters
File individuali dei PNG. Caricare solo i 4–6 attivi nella sessione.

## 02_Floors
Ogni piano contiene:
- design document;
- tabelle Chaos Engine JSON;
- note loot/zone;
- eventuali file narratore-only.

`Floor_01/` è intenzionalmente non costruito: verrà progettato nella prima Build Session.

## 03_Sessions
Per ogni Play Session:
- Save
- Handoff
- Health Check
- Recap opzionale

Caricare all'avvio soltanto l'ultimo Save + Handoff.

## 04_Chaos_Engine
RNG esterno, validator e snapshot/rollback.

## 05_Snapshots
Archivi versionati dello stato.

# Load guide

## Session Zero
Master File Index + Session Zero Protocol + Combat Cheat Sheet + Crawler Dossiers.

## Build Session
Master File Index + Combat Cheat Sheet + Build Protocol + Floor template + Character Index.

## Story Session
Master File Index + Story Protocol + Campaign Spine + Thread Tracker + Moments Log +
Voice Bible + Character Index + Contract/Obligation Log.

## Play Session
Master File Index (scan) + Combat Cheat Sheet + ultimo Save/Handoff + Crawler Dossiers +
PNG attivi + Floor Design Doc + Thread Tracker + Moments Log (max 15 rilevanti) +
Voice Bible + Campaign Spine (piano corrente ±2) + Inventory + Contract Log + Chat System.
