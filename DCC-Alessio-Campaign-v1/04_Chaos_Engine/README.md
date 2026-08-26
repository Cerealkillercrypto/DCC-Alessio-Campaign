# Chaos Engine

Nuova implementazione minimalista e riproducibile con Python standard library.

## Comandi
```bash
python chaos_engine.py dice 2d6+3
python chaos_engine.py event ../02_Floors/Floor_01/floor_01_tables.json linger
python chaos_engine.py loot ../02_Floors/Floor_01/floor_01_tables.json
python chaos_engine.py encounter ../02_Floors/Floor_01/floor_01_tables.json
python chaos_engine.py clock ../02_Floors/Floor_01/floor_01_tables.json
```

Ogni estrazione stampa anche un `seed`, utile per audit/ripetibilità.

## Hard rule
Un risultato valido va integrato. Si rerolla soltanto per conflitto con regole stabilite,
non per comodità narrativa.
