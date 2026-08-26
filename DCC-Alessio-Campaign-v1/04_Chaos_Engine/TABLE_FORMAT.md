# FLOOR TABLE FORMAT

Ogni file `floor_XX_tables.json` contiene:

- `_meta`
- `event_tables`
- `chaos_clock`
- `loot_tables`
- `encounter_modifiers`

## Event tables
Trigger obbligatori:
`enter_area`, `rest`, `kill_enemy`, `linger`, `open_loot`.

Entry:
```json
{"id": 1, "weight": 3, "result": "...", "tags": ["hazard"]}
```

Build target consigliato: 12–20 risultati per trigger, con una quota reale di risultati
scomodi e una quota di risultati assurdi/divertenti.

## Chaos clock
```json
{
  "min_interval_minutes": 20,
  "max_interval_minutes": 40,
  "events": [
    {"id": 1, "weight": 2, "result": "...", "tags": [], "one_shot": true}
  ]
}
```

## Loot
Tiers ponderati; gli item possono avere `weight` opzionale:
```json
{
  "id": 1,
  "name": "Oggetto",
  "description": "Effetto",
  "tags": ["mechanical"],
  "value": 50,
  "weight": 1
}
```

## Encounter modifiers
```json
{
  "trigger_chance_percent": 50,
  "modifiers": [
    {"id": 1, "weight": 2, "result": "...", "tags": ["hazard"]}
  ]
}
```
