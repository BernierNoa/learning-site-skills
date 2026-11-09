#!/usr/bin/env python3
"""Verify session dependency, budget and non-destructive output behavior."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from plan_session import plan_session, unique_object

SKILL = Path(__file__).resolve().parents[1]
EXAMPLE = SKILL / "assets/session-plan.example.json"


class SessionPlannerTests(unittest.TestCase):
    def setUp(self):
        self.plan = {"schemaVersion": 1, "units": [
            {"id": "check", "title": "Vérifier", "minutes": 4, "requires": ["essai"]},
            {"id": "autre", "title": "Autre notion", "minutes": 1, "requires": []},
            {"id": "essai", "title": "Essayer", "minutes": 3, "requires": ["idee"]},
            {"id": "idee", "title": "Comprendre", "minutes": 2, "requires": []}
        ]}

    def selected(self, result):
        return [unit["id"] for unit in result["selected"]]

    def test_target_includes_prerequisites_in_dependency_order(self):
        result = plan_session(self.plan, 9, ["check"])
        self.assertEqual(self.selected(result), ["idee", "essai", "check"])
        self.assertEqual(result["estimatedMinutes"], 9)
        self.assertFalse(result["remainingUnitIds"])
        self.assertIsNone(result["nextUnit"])

    def test_exact_budget_preserves_resume_and_indivisible_units(self):
        result = plan_session(self.plan, 5, ["check"])
        self.assertEqual(self.selected(result), ["idee", "essai"])
        self.assertEqual(result["remainingUnitIds"], ["check"])
        self.assertEqual(result["nextUnit"]["estimatedMinutes"], 4)

    def test_too_short_budget_does_not_skip_to_dependents(self):
        self.plan["units"][3]["minutes"] = 8
        result = plan_session(self.plan, 5, ["check"])
        self.assertEqual(result["status"], "needs-larger-block")
        self.assertEqual(self.selected(result), [])
        self.assertEqual(result["nextUnit"]["id"], "idee")
        self.assertEqual(result["nextUnit"]["estimatedMinutes"], 8)

    def test_completed_units_are_skipped_without_claiming_mastery(self):
        result = plan_session(self.plan, 7, ["check"], ["idee"])
        self.assertEqual(self.selected(result), ["essai", "check"])
        self.assertEqual(result["declaredCompletedUnitIds"], ["idee"])
        self.assertEqual(plan_session(self.plan, 2, ["check"], ["check"])["status"], "nothing-to-plan")

    def test_default_targets_include_all_units(self):
        result = plan_session(self.plan, 10)
        self.assertEqual(set(self.selected(result)), {"idee", "essai", "check", "autre"})

    def test_decimal_budget_does_not_drop_an_exact_fit(self):
        self.plan["units"][3]["minutes"] = .1
        self.plan["units"][2]["minutes"] = .2
        self.assertEqual(self.selected(plan_session(self.plan, .3, ["essai"])), ["idee", "essai"])

    def test_invalid_durations_and_budgets_fail(self):
        for value in [0, -1, True, "10", None, float("nan"), float("inf"), 10 ** 400]:
            with self.subTest(value=str(value)):
                with self.assertRaises(ValueError):
                    plan_session(self.plan, value)
                plan = copy.deepcopy(self.plan)
                plan["units"][0]["minutes"] = value
                with self.assertRaises(ValueError):
                    plan_session(plan, 10)

    def test_missing_repeated_and_cyclic_dependencies_fail(self):
        for requires in [["absent"], ["check"], ["essai", "essai"]]:
            plan = copy.deepcopy(self.plan)
            plan["units"][0]["requires"] = requires
            with self.subTest(requires=requires), self.assertRaises(ValueError):
                plan_session(plan, 10)

    def test_duplicate_ids_and_unknown_inputs_fail(self):
        plan = copy.deepcopy(self.plan)
        plan["units"].append(copy.deepcopy(plan["units"][0]))
        with self.assertRaises(ValueError):
            plan_session(plan, 10)
        for targets, completed in [(["absent"], []), (["check"], ["absent"])]:
            with self.assertRaises(ValueError):
                plan_session(self.plan, 10, targets, completed)
        with self.assertRaises(ValueError):
            json.loads('{"minutes": 2, "minutes": 3}', object_pairs_hook=unique_object)

    def test_malformed_input_fails_cleanly(self):
        for value in [None, [], {}, {"schemaVersion": True, "units": []},
                      {"schemaVersion": 1, "units": [None]}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                plan_session(value, 10)

    def test_input_and_output_do_not_share_mutable_units(self):
        before = copy.deepcopy(self.plan)
        result = plan_session(self.plan, 9, ["check"])
        result["selected"][0]["requires"].append("fake")
        self.assertEqual(self.plan, before)

    def test_large_plan_has_no_recursive_depth_limit(self):
        units = [{"id": f"u{i}", "title": f"Unité {i}", "minutes": 1,
                  "requires": [f"u{i-1}"] if i else []} for i in range(1500)]
        result = plan_session({"schemaVersion": 1, "units": units}, 10, ["u1499"])
        self.assertEqual(self.selected(result), [f"u{i}" for i in range(10)])
        self.assertEqual(len(result["remainingUnitIds"]), 1490)

    def test_example_gives_coherent_ten_minute_session(self):
        plan = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        result = plan_session(plan, 10)
        self.assertEqual(self.selected(result), ["moyenne-idee", "moyenne-labo", "moyenne-pratique"])
        self.assertEqual(result["nextUnit"]["id"], "moyenne-check")

    def test_cli_is_read_only_unless_output_requested_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "plan.json"
            path.write_text(json.dumps(self.plan), encoding="utf-8")
            original = path.read_bytes()
            command = [sys.executable, str(SKILL / "scripts/plan_session.py"), str(path),
                       "--minutes", "5", "--target", "check"]
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(self.selected(json.loads(run.stdout)), ["idee", "essai"])
            self.assertEqual(list(Path(folder).iterdir()), [path])
            output = Path(folder) / "session.json"
            run = subprocess.run(command + ["--output", str(output)], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            previous = output.read_bytes()
            run = subprocess.run(command + ["--output", str(output)], capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertEqual(output.read_bytes(), previous)
            self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
