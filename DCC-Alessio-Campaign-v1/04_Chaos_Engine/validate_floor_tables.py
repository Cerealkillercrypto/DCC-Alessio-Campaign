#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path

TRIGGERS = ["enter_area","rest","kill_enemy","linger","open_loot"]

def validate(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    errors, warnings = [], []
    for key in ["_meta","event_tables","chaos_clock","loot_tables","encounter_modifiers"]:
        if key not in data: errors.append(f"manca key top-level: {key}")

    events = data.get("event_tables", {})
    for t in TRIGGERS:
        rows = events.get(t)
        if rows is None: errors.append(f"manca trigger: {t}"); continue
        if len(rows) < 12: warnings.append(f"{t}: solo {len(rows)} eventi; target 12–20")
        for i,row in enumerate(rows):
            for k in ["id","weight","result","tags"]:
                if k not in row: errors.append(f"{t}[{i}] manca {k}")

    clock = data.get("chaos_clock", {})
    ce = clock.get("events", [])
    if len(ce) < 20: warnings.append(f"chaos_clock: {len(ce)} eventi; target 20–30")

    loot = data.get("loot_tables", {}).get("tiers", {})
    for tier in ["common","uncommon","rare","legendary","chaos"]:
        if tier not in loot: errors.append(f"loot tier mancante: {tier}")
        elif not loot[tier].get("items"): warnings.append(f"loot tier vuoto: {tier}")

    enc = data.get("encounter_modifiers", {})
    chance = enc.get("trigger_chance_percent", 50)
    if not (0 <= chance <= 100): errors.append("trigger_chance_percent fuori 0–100")
    mods = enc.get("modifiers", [])
    if len(mods) < 10: warnings.append(f"encounter modifiers: {len(mods)}; target 10–15")

    status = data.get("_meta", {}).get("status", "")
    if status == "SEALED" and warnings:
        errors.append("piano SEALED ma validator ha warning: completare prima di sigillare")

    return errors, warnings

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("path"); a=ap.parse_args()
    try: errors,warnings=validate(a.path)
    except Exception as exc:
        print(f"ERROR: {exc}"); return 2
    for x in warnings: print("WARNING:", x)
    for x in errors: print("ERROR:", x)
    if errors:
        print(f"\nINVALID — {len(errors)} errori, {len(warnings)} warning")
        return 1
    print(f"\nVALID — {len(warnings)} warning")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
