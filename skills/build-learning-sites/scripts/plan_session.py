#!/usr/bin/env python3
"""Plan a coherent session from estimated, indivisible units. Standard library only."""
import argparse
import heapq
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Clé JSON répétée : {key}")
        result[key] = value
    return result


def positive_minutes(value, label):
    try:
        valid = (not isinstance(value, bool) and isinstance(value, (int, float))
                 and math.isfinite(value) and value > 0)
    except OverflowError:
        valid = False
    if not valid:
        raise ValueError(f"{label} : durée positive et finie attendue")
    return Fraction(str(value))


def identifier(value, label):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", value):
        raise ValueError(f"{label} : identifiant stable sans espace attendu")
    return value


def validate_plan(plan):
    """Return units and a stable topological order; reject ambiguous or cyclic input."""
    if not isinstance(plan, dict) or type(plan.get("schemaVersion")) is not int or plan["schemaVersion"] != 1:
        raise ValueError("schemaVersion doit valoir 1")
    if set(plan) - {"schemaVersion", "id", "description", "samplePlan", "units"}:
        raise ValueError("Champ de plan inconnu")
    if "id" in plan:
        identifier(plan["id"], "Plan")
    if "description" in plan and not isinstance(plan["description"], str):
        raise ValueError("description doit être un texte")
    if "samplePlan" in plan and type(plan["samplePlan"]) is not bool:
        raise ValueError("samplePlan doit être un booléen")
    raw = plan.get("units")
    if not isinstance(raw, list) or not raw:
        raise ValueError("units doit contenir au moins une unité")
    units = {}
    for unit in raw:
        if not isinstance(unit, dict) or set(unit) != {"id", "title", "minutes", "requires"}:
            raise ValueError("Chaque unité contient id, title, minutes et requires")
        uid = identifier(unit["id"], "Unité")
        if uid in units:
            raise ValueError(f"Identifiant répété : {uid}")
        if not isinstance(unit["title"], str) or not unit["title"].strip():
            raise ValueError(f"{uid} : titre manquant")
        positive_minutes(unit["minutes"], uid)
        deps = unit["requires"]
        if not isinstance(deps, list):
            raise ValueError(f"{uid} : requires doit être une liste")
        for dep in deps:
            identifier(dep, f"Prérequis de {uid}")
        if len(deps) != len(set(deps)):
            raise ValueError(f"{uid} : prérequis répété")
        units[uid] = unit
    indices = {uid: i for i, uid in enumerate(units)}
    children = {uid: [] for uid in units}
    degrees = {uid: len(unit["requires"]) for uid, unit in units.items()}
    for uid, unit in units.items():
        for dep in unit["requires"]:
            if dep not in units:
                raise ValueError(f"{uid} : prérequis inconnu {dep}")
            children[dep].append(uid)
    ready = [(indices[uid], uid) for uid in units if degrees[uid] == 0]
    heapq.heapify(ready)
    ordered = []
    while ready:
        _, uid = heapq.heappop(ready)
        ordered.append(uid)
        for child in children[uid]:
            degrees[child] -= 1
            if degrees[child] == 0:
                heapq.heappush(ready, (indices[child], child))
    if len(ordered) != len(units):
        raise ValueError("Cycle dans les prérequis")
    return units, ordered


def plan_session(plan, minutes, targets=None, completed=()):
    budget = positive_minutes(minutes, "Budget")
    units, ordered = validate_plan(plan)
    target_ids = list(units) if targets is None else list(targets)
    done = set()
    for label, values in (("Cible", target_ids), ("Unité déclarée terminée", completed)):
        for uid in values:
            identifier(uid, label)
            if uid not in units:
                raise ValueError(f"{label} inconnue : {uid}")
            if label != "Cible":
                done.add(uid)
    needed = set()
    pending = list(target_ids)
    while pending:
        uid = pending.pop()
        if uid in needed or uid in done:
            continue
        needed.add(uid)
        pending.extend(units[uid]["requires"])
    queue = [uid for uid in ordered if uid in needed]
    selected = []
    duration = Fraction(0)
    for uid in queue:
        estimate = positive_minutes(units[uid]["minutes"], uid)
        if duration + estimate > budget:
            break
        selected.append(uid)
        duration += estimate
    remaining = queue[len(selected):]
    next_unit = units[remaining[0]] if remaining else None
    # Copies keep the input plan independent from the returned result.
    return {
        "schemaVersion": 1,
        "status": "nothing-to-plan" if not queue else "planned" if selected else "needs-larger-block",
        "budgetMinutes": minutes,
        "estimatedMinutes": float(duration),
        "selected": [dict(units[uid], requires=list(units[uid]["requires"])) for uid in selected],
        "remainingUnitIds": remaining,
        "nextUnit": {"id": next_unit["id"], "title": next_unit["title"],
                     "estimatedMinutes": next_unit["minutes"]} if next_unit else None,
        "declaredCompletedUnitIds": [uid for uid in ordered if uid in done],
        "note": "Durées estimées, unités indivisibles. Ce plan ne mesure ni ne valide une compétence."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--minutes", type=float, required=True)
    parser.add_argument("--target", action="append", help="Cible ; répétable. Par défaut : toutes les unités.")
    parser.add_argument("--completed", action="append", default=[], help="Unité déclarée terminée ; répétable.")
    parser.add_argument("--output", type=Path, help="Nouveau fichier JSON ; aucun écrasement.")
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        result = plan_session(plan, args.minutes, args.target, args.completed)
        rendered = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8") as handle:
                handle.write(rendered)
        else:
            print(rendered, end="")
    except (OSError, ValueError) as exc:
        print(f"Plan impossible : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
