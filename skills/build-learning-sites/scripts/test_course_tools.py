#!/usr/bin/env python3
"""Behavioral regression tests for the bundled course tools; no third-party packages."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from validate_course import unique_object, validate_course

SKILL = Path(__file__).resolve().parents[1]
SAMPLE = SKILL / "assets" / "starter" / "course.json"


class CourseToolsTests(unittest.TestCase):
    def setUp(self):
        self.course = json.loads(SAMPLE.read_text(encoding="utf-8"))

    def valid(self):
        return validate_course(self.course, allow_sample=True)

    def test_complete_sample_is_valid_when_explicit(self):
        result = self.valid()
        self.assertTrue(result["valid"], result["errors"])
        self.assertEqual(result["questionCount"], 13)

    def test_demo_is_not_silently_shipped_as_real_course(self):
        self.assertFalse(validate_course(self.course)["valid"])
        self.course["sampleCourse"] = False
        self.assertTrue(validate_course(self.course)["valid"])

    def test_prerequisite_cycles_and_missing_nodes_fail(self):
        self.course["modules"][0]["prerequisites"] = ["proportion"]
        self.assertTrue(any("cycle" in e for e in self.valid()["errors"]))
        self.course["modules"][0]["prerequisites"] = ["absent"]
        self.assertTrue(any("inconnu" in e for e in self.valid()["errors"]))

    def test_unknown_objective_is_not_assessed(self):
        self.course["modules"][0]["quiz"][0]["objectiveId"] = "inconnu"
        self.assertFalse(self.valid()["valid"])

    def test_unassessed_objective_is_detected(self):
        self.course["modules"][0]["objectives"].append({"id": "transferer", "text": "Transférer au projet."})
        self.assertTrue(any("non évalués" in e for e in self.valid()["errors"]))

    def test_choice_answer_must_reference_an_option(self):
        self.course["modules"][0]["quiz"][-1]["answer"] = 99
        self.assertTrue(any("hors bornes" in e for e in self.valid()["errors"]))

    def text_question(self, **extra):
        q = copy.deepcopy(self.course["modules"][0]["quiz"][0])
        for key in ("options", "tolerance", "unit"):
            q.pop(key, None)
        q.update(kind="text", answer="3", code="<?php\n$a = 1 + 2;\necho $a;", **extra)
        self.course["modules"][0]["quiz"][0] = q
        return q

    def test_text_question_with_code_is_valid(self):
        self.text_question(alternatives=["trois"], caseSensitive=False)
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])

    def test_text_question_rejects_numeric_or_choice_fields(self):
        self.text_question(options=["a", "b"])
        self.assertTrue(any("incompatible" in e for e in self.valid()["errors"]))

    def test_alternatives_are_reserved_to_text_questions(self):
        self.course["modules"][0]["quiz"][0]["alternatives"] = ["x"]
        self.assertTrue(any("réservé aux réponses texte" in e for e in self.valid()["errors"]))

    def trace_activity(self):
        self.course["modules"][0]["activity"] = {
            "type": "trace", "instruction": "Avance ligne par ligne.", "takeaway": "Une variable change à chaque affectation.",
            "code": "$a = 1;\n$a = $a + 2;\necho $a;",
            "steps": [
                {"line": 1, "vars": {"$a": "1"}, "note": "On crée $a."},
                {"line": 2, "vars": {"$a": "3"}, "note": "On ajoute 2."},
                {"line": 3, "vars": {"$a": "3"}, "note": "On affiche.", "output": "3"},
            ],
        }
        return self.course["modules"][0]["activity"]

    def test_trace_activity_is_valid(self):
        self.trace_activity()
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])

    def test_trace_line_must_exist_in_code(self):
        self.trace_activity()["steps"][1]["line"] = 9
        self.assertTrue(any("numéro de ligne" in e for e in self.valid()["errors"]))

    def test_academy_shell_fields_are_valid_and_optional(self):
        self.course.update(eyebrow="PHP · CONTRÔLE", startChoice=True, badges=True, sidebar=True,
                           start={"basics": {"title": "Je connais", "text": "Niveau 2."}},
                           project={"question": "Réussir le contrôle ?", "text": "Un fil rouge.", "href": "https://example.org/x"})
        self.course["modules"][0].update(duration="15–20 min", tagline="Une idée", group="Bases", hook="Une accroche.")
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])

    def test_academy_shell_rejects_unsafe_or_malformed_values(self):
        self.course.update(sidebar="oui", project={"text": "x", "href": "javascript:alert(1)"})
        errors = " ".join(self.valid()["errors"])
        self.assertIn("booléen attendu", errors)
        self.assertIn("URL https", errors)
        self.assertIn("question ou title", errors)

    def test_trace_needs_two_steps_and_text_values(self):
        activity = self.trace_activity()
        activity["steps"][0]["vars"]["$a"] = 1
        self.assertTrue(any("sous forme de texte" in e for e in self.valid()["errors"]))
        activity["steps"] = activity["steps"][:1]
        self.assertTrue(any("au moins 2" in e for e in self.valid()["errors"]))

    def test_bool_and_non_finite_are_not_numeric_answers(self):
        for value in [True, float("nan"), float("inf")]:
            with self.subTest(value=value):
                self.course["modules"][0]["quiz"][0]["answer"] = value
                self.assertFalse(self.valid()["valid"])

    def test_negative_tolerance_is_rejected(self):
        self.course["modules"][0]["quiz"][0]["tolerance"] = -.1
        self.assertFalse(self.valid()["valid"])

    def test_duplicate_question_ids_across_banks_are_rejected(self):
        self.course["modules"][0]["quiz"][0]["id"] = self.course["modules"][0]["practice"][0]["id"]
        self.assertTrue(any("déjà utilisé" in e for e in self.valid()["errors"]))

    def test_small_notion_can_use_a_single_level(self):
        self.course["modules"][0]["practice"] = self.course["modules"][0]["practice"][:1]
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])

    def test_malformed_collections_report_errors_not_crashes(self):
        for field in ["practice", "quiz", "lessons", "objectives"]:
            with self.subTest(field=field):
                course = copy.deepcopy(self.course)
                course["modules"][0][field] = [None, 42, {"id": []}]
                self.assertFalse(validate_course(course, True)["valid"])

    def test_duplicate_json_keys_are_not_silently_overwritten(self):
        with self.assertRaises(ValueError):
            json.loads('{"answer": 1, "answer": 2}', object_pairs_hook=unique_object)

    def test_generic_scenarios_require_real_content(self):
        activity = self.course["modules"][0]["activity"]
        activity["type"] = "scenarios"
        self.assertFalse(self.valid()["valid"])
        activity["scenarios"] = [
            {"label": "Sans filtre", "output": "Trois lignes.", "explanation": "Toutes les lignes sont conservées."},
            {"label": "Avec filtre", "output": "Une ligne.", "explanation": "Une seule ligne satisfait la condition."},
        ]
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])

    def test_initializer_refuses_to_overwrite_and_preserves_sample_flag(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "course"
            command = [sys.executable, str(SKILL / "scripts/init_course.py"), "--destination", str(dest), "--title", "Un autre parcours"]
            first = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            course = json.loads((dest / "course.json").read_text())
            self.assertEqual(course["title"], "Un autre parcours")
            self.assertTrue(course["sampleCourse"])
            (dest / "sentinel.txt").write_text("keep", encoding="utf-8")
            original = (dest / "course.json").read_bytes()
            second = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(second.returncode, 0)
            self.assertEqual((dest / "sentinel.txt").read_text(), "keep")
            self.assertEqual((dest / "course.json").read_bytes(), original)


class SourceAndScalingTests(unittest.TestCase):
    def test_many_modules_do_not_need_a_fixed_count(self):
        seed = json.loads(SAMPLE.read_text())["modules"][0]
        course = json.loads(SAMPLE.read_text())
        course["modules"] = []
        for index in range(12):
            m = copy.deepcopy(seed)
            m["id"] = f"module-{index}"
            m["prerequisites"] = [f"module-{index-1}"] if index else []
            for bank in ["practice", "quiz"]:
                for q in m[bank]:
                    q["id"] = f"m{index}-" + q["id"]
            course["modules"].append(m)
        self.assertTrue(validate_course(course, True)["valid"])

    def test_source_references_must_exist_and_fit_page_count(self):
        course = json.loads(SAMPLE.read_text())
        lesson = course["modules"][0]["lessons"][0]
        course["sources"] = [{"id": "pdf-one", "title": "Cours fourni", "pageCount": 20}]
        lesson["sourceRefs"] = [{"sourceId": "pdf-one", "fromPage": 10, "toPage": 12}]
        self.assertTrue(validate_course(course, True)["valid"])
        lesson["sourceRefs"][0]["toPage"] = 99
        self.assertFalse(validate_course(course, True)["valid"])
        lesson["sourceRefs"][0] = {"sourceId": "absent", "section": "Introduction"}
        self.assertFalse(validate_course(course, True)["valid"])

    def test_text_inventory_does_not_claim_reading_or_fabricate_pages(self):
        from inventory_sources import inspect_source
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "note.md"
            path.write_text("Une explication à examiner.", encoding="utf-8")
            texts = Path(folder) / "texts"
            texts.mkdir()
            item = inspect_source(path, texts)
            self.assertEqual(item["reviewStatus"], "not-reviewed")
            self.assertIsNone(item["pageCount"])
            self.assertEqual(item["extractionStatus"], "extracted-not-reviewed")
            self.assertEqual(item["reviewedRanges"], [])

    def test_batch_inventory_deduplicates_content_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "inputs"
            source.mkdir()
            for i in range(10):
                (source / f"source-{i}.md").write_text("Texte " + str(i if i < 9 else 0), encoding="utf-8")
            out = Path(folder) / "manifest.json"
            command = [sys.executable, str(SKILL / "scripts/inventory_sources.py"), "--output", str(out), str(source)]
            first = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            manifest = json.loads(out.read_text())
            self.assertEqual(manifest["sourceCount"], 10)
            self.assertEqual(manifest["uniqueContentCount"], 9)
            original = out.read_bytes()
            second = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(second.returncode, 0)
            self.assertEqual(out.read_bytes(), original)

    def test_missing_pdf_tools_is_explicit(self):
        from inventory_sources import inspect_source
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            pdf = Path(folder) / "source.pdf"
            pdf.write_bytes(b"%PDF-1.4 test fixture")
            texts = Path(folder) / "texts"
            texts.mkdir()
            with patch("inventory_sources.shutil.which", return_value=None):
                item = inspect_source(pdf, texts)
            self.assertEqual(item["extractionStatus"], "tool-unavailable")
            self.assertEqual(item["reviewStatus"], "not-reviewed")


class RemediationAndTransferTests(unittest.TestCase):
    def setUp(self):
        self.course = json.loads(SAMPLE.read_text(encoding="utf-8"))

    def valid(self):
        return validate_course(self.course, allow_sample=True)

    def test_lesson_cannot_claim_an_unknown_objective(self):
        self.course["modules"][0]["lessons"][0]["objectiveIds"] = ["absent"]
        self.assertFalse(self.valid()["valid"])

    def test_remediation_must_target_a_lesson_in_the_same_module(self):
        self.course["modules"][0]["quiz"][0]["reviewLessonId"] = "cent"
        self.assertTrue(any("remédiation inconnue" in e for e in self.valid()["errors"]))

    def test_transfer_requires_observable_nonempty_criteria(self):
        for criteria in [[], None, [""], [42]]:
            with self.subTest(criteria=criteria):
                self.course["modules"][0]["transferTask"]["criteria"] = criteria
                self.assertFalse(self.valid()["valid"])

    def test_transfer_requires_an_explained_example(self):
        del self.course["modules"][0]["transferTask"]["exampleAnswer"]
        self.assertFalse(self.valid()["valid"])

    def test_transfer_duplicate_criteria_are_rejected(self):
        self.course["modules"][0]["transferTask"]["criteria"] = ["Je justifie.", "Je justifie."]
        self.assertFalse(self.valid()["valid"])

    def test_transfer_revision_is_a_positive_integer(self):
        for revision in [0, True, "1"]:
            with self.subTest(revision=revision):
                self.course["modules"][0]["transferTask"]["revision"] = revision
                self.assertFalse(self.valid()["valid"])

    def test_existing_courses_can_omit_all_new_optional_features(self):
        for m in self.course["modules"]:
            m.pop("transferTask", None)
            for lesson in m["lessons"]:
                lesson.pop("objectiveIds", None)
            for bank in ["practice", "quiz"]:
                for q in m[bank]:
                    q.pop("reviewLessonId", None)
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])

    def figure(self, **over):
        fig = {"src": "images/ballon.jpg", "alt": "Un ballon sur une pelouse", "origin": "external", "credit": "Auteur", "license": "CC BY-SA"}
        fig.update(over)
        self.course["modules"][0]["lessons"][0]["figure"] = fig
        return self.valid()

    def test_local_figure_with_credit_is_valid(self):
        self.assertTrue(self.figure()["valid"])

    def test_remote_or_escaping_figure_paths_are_rejected(self):
        for src in ("https://example.org/a.jpg", "/etc/a.png", "../a.png", "images/a.exe"):
            self.assertFalse(self.figure(src=src)["valid"], src)

    def test_figure_needs_alt_and_external_needs_credit(self):
        self.assertFalse(self.figure(alt="")["valid"])
        self.assertFalse(self.figure(credit="")["valid"])

    def test_figure_links_must_be_https(self):
        self.assertFalse(self.figure(creditUrl="http://example.org")["valid"])
        self.assertFalse(self.figure(creditUrl="javascript:alert(1)")["valid"])

    def test_gate_and_assessment_timing_options(self):
        self.course["moduleGate"] = {"mode": "required"}
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])
        self.course["moduleGate"] = {"mode": "bloque"}
        self.assertFalse(self.valid()["valid"])
        self.course["moduleGate"] = {"mode": "required"}
        self.course["assessments"] = "never"
        self.assertFalse(self.valid()["valid"])

    def test_never_allows_empty_quiz_but_requires_practice_coverage(self):
        self.course["assessments"] = "never"
        for m in self.course["modules"]:
            m["quiz"] = []
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])
        first = self.course["modules"][0]
        dropped = first["practice"][0]["objectiveId"]
        first["practice"] = [q for q in first["practice"] if q["objectiveId"] != dropped]
        self.assertFalse(self.valid()["valid"])

    def end_course(self):
        self.course["assessments"] = "end"
        first, final = self.course["modules"]
        first["quiz"] = []
        final["quiz"][0]["assesses"] = [
            {"moduleId": first["id"], "objectiveId": o["id"]} for o in first["objectives"]]
        return first, final

    def test_end_assessment_covers_previous_objectives(self):
        first, final = self.end_course()
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])
        del final["quiz"][0]["assesses"]
        self.assertTrue(any("absents du bilan" in e for e in self.valid()["errors"]))

    def test_end_assessment_requires_last_quiz_and_all_prerequisites(self):
        first, final = self.end_course()
        final["prerequisites"] = []
        self.assertTrue(any("tous les modules" in e for e in self.valid()["errors"]))
        final["prerequisites"] = [first["id"]]
        final["quiz"] = []
        self.assertFalse(self.valid()["valid"])

    def test_end_assessment_rejects_earlier_quiz(self):
        self.end_course()
        self.course["modules"][0]["quiz"] = json.loads(SAMPLE.read_text())["modules"][0]["quiz"]
        self.assertTrue(any("seul le dernier" in e for e in self.valid()["errors"]))

    def test_assessed_objectives_must_exist_and_not_repeat(self):
        _, final = self.end_course()
        refs = final["quiz"][0]["assesses"]
        refs.append(copy.deepcopy(refs[0]))
        self.assertTrue(any("dupliqué" in e for e in self.valid()["errors"]))
        refs[-1]["objectiveId"] = "inconnu"
        self.assertTrue(any("évalué inconnu" in e for e in self.valid()["errors"]))

    def test_assesses_is_only_for_final_quiz(self):
        first, final = self.end_course()
        first["practice"][0]["assesses"] = copy.deepcopy(final["quiz"][0]["assesses"])
        self.assertTrue(any("réservé aux questions" in e for e in self.valid()["errors"]))

    def test_pass_count_is_an_explicit_valid_answer_count(self):
        first = self.course["modules"][0]
        first["passCount"] = 2
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])
        for invalid in (True, 0, 1.5, len(first["quiz"])+1):
            first["passCount"] = invalid
            self.assertFalse(self.valid()["valid"], invalid)
        first["passCount"] = 1
        first["quiz"] = []
        self.course["assessments"] = "never"
        self.assertFalse(self.valid()["valid"])

    def test_persistence_modes_and_endpoint(self):
        self.course["persistence"] = {"mode": "browser"}
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])
        self.course["persistence"] = {"mode": "server", "endpoint": "/academy/api/progress"}
        self.assertTrue(self.valid()["valid"], self.valid()["errors"])
        for endpoint in ("https://example.org/api", "//example.org/api", "/../api", "/api/./progress", "/api/%2e/progress", "/api?x=1", "/api#x", "/api\\progress", None):
            self.course["persistence"]["endpoint"] = endpoint
            self.assertFalse(self.valid()["valid"], endpoint)
        self.course["persistence"] = {"mode": "browser", "endpoint": "/api"}
        self.assertFalse(self.valid()["valid"])


if __name__ == "__main__":
    unittest.main()
