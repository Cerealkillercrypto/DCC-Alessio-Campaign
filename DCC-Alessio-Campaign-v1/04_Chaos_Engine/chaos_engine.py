#!/usr/bin/env python3
"""DCC Alessio Chaos Engine — standard library only."""
from __future__ import annotations
import argparse, json, random, re, secrets
from pathlib import Path

DICE_RE = re.compile(r"^\s*(\d*)d(\d+)\s*([+-]\s*\d+)?\s*$", re.I)

def rng_with_seed(seed=None):
    if seed is None:
        seed = secrets.randbits(64)
    return random.Random(seed), seed

def load_tables(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def weighted_choice(entries, rng):
    if not entries:
        raise ValueError("Tabella vuota.")
    weights = [max(0, int(e.get("weight", 1))) for e in entries]
    if not any(weights):
        raise ValueError("Tutti i pesi sono zero.")
    return rng.choices(entries, weights=weights, k=1)[0]

def roll_dice(expr, rng):
    m = DICE_RE.match(expr)
    if not m:
        raise ValueError("Formato dadi non valido. Esempio: 2d6+3")
    n = int(m.group(1) or 1)
    sides = int(m.group(2))
    mod = int((m.group(3) or "0").replace(" ", ""))
    if not (1 <= n <= 100 and 2 <= sides <= 10000):
        raise ValueError("Dadi fuori range.")
    rolls = [rng.randint(1, sides) for _ in range(n)]
    return {"expr": expr, "rolls": rolls, "modifier": mod, "total": sum(rolls)+mod}

def event(data, trigger, rng):
    tables = data.get("event_tables", {})
    if trigger not in tables:
        raise KeyError(f"Trigger sconosciuto: {trigger}")
    return weighted_choice(tables[trigger], rng)

def loot(data, rng, zone=None):
    loot_tables = data["loot_tables"]
    tiers = loot_tables["tiers"]
    tier_names = list(tiers)
    tier_weights = {k: int(v.get("weight", 0)) for k,v in tiers.items()}
    if zone:
        z = loot_tables.get("zones", {}).get(zone)
        if z and z.get("tier_override"):
            for k,v in z["tier_override"].items():
                tier_weights[k] = int(v)
    chosen_tier = rng.choices(tier_names, [tier_weights[k] for k in tier_names], k=1)[0]
    items = tiers[chosen_tier].get("items", [])
    item = weighted_choice(items, rng)
    out = {"tier": chosen_tier, "item": item}
    if zone:
        z = loot_tables.get("zones", {}).get(zone, {})
        bonus = z.get("bonus_items", [])
        if bonus:
            # bonus is not automatic: 25% chance per configured zone loot roll
            if rng.random() < 0.25:
                out["bonus_item"] = weighted_choice(bonus, rng)
    return out

def encounter(data, rng):
    block = data["encounter_modifiers"]
    chance = float(block.get("trigger_chance_percent", 50))
    roll = rng.random() * 100
    if roll >= chance:
        return {"triggered": False, "roll_percent": round(roll, 2), "chance_percent": chance}
    choice = weighted_choice(block.get("modifiers", []), rng)
    return {"triggered": True, "roll_percent": round(roll, 2), "chance_percent": chance,
            "modifier": choice}

def clock(data, rng):
    block = data["chaos_clock"]
    low = int(block.get("min_interval_minutes", 20))
    high = int(block.get("max_interval_minutes", 40))
    interval = rng.randint(low, high)
    choice = weighted_choice(block.get("events", []), rng)
    return {"fires_in_minutes": interval, "event": choice}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seed", type=int, default=None)
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("dice"); d.add_argument("expr")
    e = sub.add_parser("event"); e.add_argument("tables"); e.add_argument("trigger")
    l = sub.add_parser("loot"); l.add_argument("tables"); l.add_argument("--zone")
    m = sub.add_parser("encounter"); m.add_argument("tables")
    c = sub.add_parser("clock"); c.add_argument("tables")

    args = p.parse_args()
    rng, seed = rng_with_seed(args.seed)

    if args.cmd == "dice":
        result = roll_dice(args.expr, rng)
    else:
        data = load_tables(args.tables)
        if args.cmd == "event": result = event(data, args.trigger, rng)
        elif args.cmd == "loot": result = loot(data, rng, args.zone)
        elif args.cmd == "encounter": result = encounter(data, rng)
        elif args.cmd == "clock": result = clock(data, rng)

    print(json.dumps({"seed": seed, "result": result}, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
