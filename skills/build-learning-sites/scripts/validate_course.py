#!/usr/bin/env python3
"""Validate a Learning Site Skills course using only the Python standard library."""
import argparse
import json
import math
import re
from pathlib import Path

ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|lorem ipsum)\b", re.I)


def validate_course(course, allow_sample=False):
    errors = []
    warnings = []
    question_ids = set()

    def fail(path, message):
        errors.append(f"{path}: {message}")

    def obj(value, path):
        if not isinstance(value, dict):
            fail(path, "objet JSON attendu")
            return {}
        return value

    def array(value, path, minimum=0):
        if not isinstance(value, list):
            fail(path, "liste attendue")
            return []
        if len(value) < minimum:
            fail(path, f"au moins {minimum} élément(s) requis")
        return value

    def text(value, path):
        if not isinstance(value, str) or not value.strip():
            fail(path, "texte non vide requis")
            return False
        if PLACEHOLDER.search(value):
            fail(path, "contenu provisoire détecté")
        return True

    def ident(value, path):
        if not isinstance(value, str) or not ID.fullmatch(value):
            fail(path, "identifiant stable en minuscules et tirets requis")
            return None
        return value

    def revision(value, path):
        if type(value) is not int or value < 1:
            fail(path, "entier de révision >= 1 requis")

    def finite(value):
        return type(value) in (int, float) and math.isfinite(value)

    def fields(value, allowed, path):
        for key in value.keys() - allowed:
            fail(f"{path}.{key}", "champ non pris en charge par le starter")

    c = obj(course, "course")
    fields(c, {"schemaVersion", "id", "revision", "title", "description", "language", "sampleCourse", "passRatio", "modules", "sources", "advanceAfter", "moduleGate", "assessments", "persistence", "eyebrow", "startChoice", "start", "badges", "sidebar", "sidebarTitle", "project"}, "course")
    if type(c.get("schemaVersion")) is not int or c["schemaVersion"] != 1:
        fail("course.schemaVersion", "version 1 requise")
    ident(c.get("id"), "course.id")
    revision(c.get("revision"), "course.revision")
    for key in ("title", "description", "language"):
        text(c.get(key), f"course.{key}")
    if type(c.get("sampleCourse")) is not bool:
        fail("course.sampleCourse", "booléen explicite requis")
    elif c["sampleCourse"] and not allow_sample:
        fail("course.sampleCourse", "cours de démonstration : remplacer le contenu, ou valider explicitement avec --allow-sample")
    if not finite(c.get("passRatio")) or not 0 < c["passRatio"] <= 1:
        fail("course.passRatio", "nombre fini dans ]0, 1] requis")
    if "advanceAfter" in c and (type(c["advanceAfter"]) is not int or not 1 <= c["advanceAfter"] <= 10):
        fail("course.advanceAfter", "entier entre 1 et 10 requis")
    assessments = c.get("assessments", "each-module")
    if assessments not in ("each-module", "end", "never"):
        fail("course.assessments", "each-module, end ou never")
        assessments = "each-module"
    gate_mode = "none"
    if "moduleGate" in c:
        gate = obj(c["moduleGate"], "course.moduleGate")
        fields(gate, {"mode"}, "course.moduleGate")
        gate_mode = gate.get("mode")
        if gate_mode not in ("none", "recommended", "required"):
            fail("course.moduleGate.mode", "none, recommended ou required")
            gate_mode = "none"
        if gate_mode != "none" and assessments != "each-module":
            fail("course.moduleGate", "une vérification de passage exige assessments = each-module")
    for key in ("startChoice", "badges", "sidebar"):
        if key in c and type(c[key]) is not bool:
            fail(f"course.{key}", "booléen attendu")
    for key in ("eyebrow", "sidebarTitle"):
        if key in c:
            text(c[key], f"course.{key}")
    if "start" in c:
        start = obj(c["start"], "course.start")
        fields(start, {"steps", "basics"}, "course.start")
        for key, raw_o in start.items():
            option = obj(raw_o, f"course.start.{key}")
            fields(option, {"title", "text"}, f"course.start.{key}")
            for sub in ("title", "text"):
                text(option.get(sub), f"course.start.{key}.{sub}")
    if "project" in c:
        project = obj(c["project"], "course.project")
        fields(project, {"title", "question", "text", "href", "linkLabel"}, "course.project")
        text(project.get("text"), "course.project.text")
        if not (isinstance(project.get("question"), str) and project["question"].strip()) and not (isinstance(project.get("title"), str) and project["title"].strip()):
            fail("course.project", "question ou title requis")
        for key in ("title", "question", "linkLabel"):
            if key in project:
                text(project[key], f"course.project.{key}")
        if "href" in project and (not isinstance(project["href"], str) or not project["href"].startswith("https://")):
            fail("course.project.href", "URL https explicite requise")
    if "persistence" in c:
        persistence = obj(c["persistence"], "course.persistence")
        fields(persistence, {"mode", "endpoint"}, "course.persistence")
        if persistence.get("mode") not in ("browser", "server"):
            fail("course.persistence.mode", "browser ou server requis")
        if persistence.get("mode") == "server":
            endpoint = persistence.get("endpoint")
            if (not isinstance(endpoint, str) or not re.fullmatch(r"/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+/?", endpoint)):
                fail("course.persistence.endpoint", "chemin absolu de même origine, sans paramètres ni segments ambigus requis")
        elif "endpoint" in persistence:
            fail("course.persistence.endpoint", "réservé au mode server")
    sources = {}
    for si, raw_s in enumerate(array(c.get("sources", []), "course.sources")):
        sp = f"course.sources[{si}]"
        source = obj(raw_s, sp)
        fields(source, {"id", "title", "url", "pageCount"}, sp)
        sid = ident(source.get("id"), f"{sp}.id")
        if sid in sources:
            fail(f"{sp}.id", "source dupliquée")
        if sid:
            sources[sid] = source
        text(source.get("title"), f"{sp}.title")
        if "url" in source and (not isinstance(source["url"], str) or not re.match(r"^https?://[^\s]+$", source["url"])):
            fail(f"{sp}.url", "URL http(s) explicite requise")
        if "pageCount" in source and (type(source["pageCount"]) is not int or source["pageCount"] < 1):
            fail(f"{sp}.pageCount", "nombre de pages positif requis, ou omettre si inconnu")
    module_list = array(c.get("modules"), "course.modules", 1)
    objective_refs = {(m.get("id"), o.get("id")) for m in module_list if isinstance(m, dict)
                      for o in (m.get("objectives") if isinstance(m.get("objectives"), list) else [])
                      if isinstance(o, dict) and isinstance(m.get("id"), str) and isinstance(o.get("id"), str)}
    final_coverage = set()
    module_ids = set()
    graph = {}
    for mi, raw in enumerate(module_list):
        path = f"course.modules[{mi}]"
        m = obj(raw, path)
        fields(m, {"id", "revision", "title", "objective", "prerequisites", "objectives", "lessons", "vocabulary", "activity", "practice", "quiz", "transferTask", "passCount", "duration", "tagline", "group", "hook"}, path)
        if "passCount" in m:
            quiz_size = len(m["quiz"]) if isinstance(m.get("quiz"), list) else 0
            if type(m["passCount"]) is not int or not 1 <= m["passCount"] <= quiz_size:
                fail(f"{path}.passCount", "entier de bonnes réponses entre 1 et la taille du quiz requis")
        mid = ident(m.get("id"), f"{path}.id")
        if mid in module_ids:
            fail(f"{path}.id", "module dupliqué")
        if mid:
            module_ids.add(mid)
        revision(m.get("revision"), f"{path}.revision")
        for key in ("title", "objective"):
            text(m.get(key), f"{path}.{key}")
        prereqs = array(m.get("prerequisites"), f"{path}.prerequisites")
        valid_prereqs = []
        for pi, value in enumerate(prereqs):
            if ident(value, f"{path}.prerequisites[{pi}]"):
                valid_prereqs.append(value)
        if len(valid_prereqs) != len(set(valid_prereqs)):
            fail(f"{path}.prerequisites", "doublon de prérequis")
        if mid:
            graph[mid] = valid_prereqs
        objectives = set()
        for oi, raw_o in enumerate(array(m.get("objectives"), f"{path}.objectives", 1)):
            op = f"{path}.objectives[{oi}]"
            o = obj(raw_o, op)
            fields(o, {"id", "text"}, op)
            oid = ident(o.get("id"), f"{op}.id")
            if oid in objectives:
                fail(f"{op}.id", "objectif dupliqué dans ce module")
            if oid:
                objectives.add(oid)
            text(o.get("text"), f"{op}.text")
        lessons = set()
        for li, raw_l in enumerate(array(m.get("lessons"), f"{path}.lessons", 1)):
            lp = f"{path}.lessons[{li}]"
            lesson = obj(raw_l, lp)
            fields(lesson, {"id", "title", "explanation", "example", "sourceRefs", "objectiveIds", "figure"}, lp)
            lid = ident(lesson.get("id"), f"{lp}.id")
            if lid in lessons:
                fail(f"{lp}.id", "leçon dupliquée")
            if lid:
                lessons.add(lid)
            for key in ("title", "explanation"):
                text(lesson.get(key), f"{lp}.{key}")
            for oi, oid in enumerate(array(lesson.get("objectiveIds", []), f"{lp}.objectiveIds")):
                if not isinstance(oid, str) or oid not in objectives:
                    fail(f"{lp}.objectiveIds[{oi}]", "objectif inconnu dans ce module")
            for ri, raw_ref in enumerate(array(lesson.get("sourceRefs", []), f"{lp}.sourceRefs")):
                rp = f"{lp}.sourceRefs[{ri}]"
                ref = obj(raw_ref, rp)
                fields(ref, {"sourceId", "fromPage", "toPage", "section"}, rp)
                sid = ref.get("sourceId")
                if not isinstance(sid, str) or sid not in sources:
                    fail(f"{rp}.sourceId", "source inconnue")
                if "fromPage" not in ref and "section" not in ref:
                    fail(rp, "indiquer une page ou une section vérifiable")
                if "section" in ref:
                    text(ref["section"], f"{rp}.section")
                start, end = ref.get("fromPage"), ref.get("toPage", ref.get("fromPage"))
                if "fromPage" in ref and (type(start) is not int or start < 1 or type(end) is not int or end < start):
                    fail(rp, "plage de pages invalide")
                elif "fromPage" in ref and isinstance(sid, str) and sid in sources:
                    count = sources[sid].get("pageCount")
                    if type(count) is int and end > count:
                        fail(rp, "plage au-delà des pages de la source")
                elif "toPage" in ref:
                    fail(rp, "toPage exige fromPage")
            if "figure" in lesson:
                fp = f"{lp}.figure"
                fig = obj(lesson["figure"], fp)
                fields(fig, {"src", "alt", "caption", "origin", "credit", "creditUrl", "license", "licenseUrl"}, fp)
                src = fig.get("src")
                if not isinstance(src, str) or not re.fullmatch(r"(?!/)(?!.*\.\.)[\w./-]+\.(png|jpe?g|webp|gif|svg)", src, re.I):
                    fail(f"{fp}.src", "chemin relatif local vers une image png, jpg, webp, gif ou svg requis (pas d'URL distante)")
                text(fig.get("alt"), f"{fp}.alt")
                if "caption" in fig:
                    text(fig["caption"], f"{fp}.caption")
                origin = fig.get("origin", "external")
                if origin not in ("original", "external"):
                    fail(f"{fp}.origin", "original ou external")
                elif origin == "external":
                    text(fig.get("credit"), f"{fp}.credit")
                    text(fig.get("license"), f"{fp}.license")
                for key in ("creditUrl", "licenseUrl"):
                    if key in fig and (not isinstance(fig[key], str) or not fig[key].startswith("https://")):
                        fail(f"{fp}.{key}", "lien https requis")
            ex = obj(lesson.get("example"), f"{lp}.example")
            fields(ex, {"context", "steps", "result"}, f"{lp}.example")
            for key in ("context", "result"):
                text(ex.get(key), f"{lp}.example.{key}")
            for si, step in enumerate(array(ex.get("steps"), f"{lp}.example.steps", 1)):
                text(step, f"{lp}.example.steps[{si}]")
        for vi, raw_v in enumerate(array(m.get("vocabulary"), f"{path}.vocabulary", 1)):
            vp = f"{path}.vocabulary[{vi}]"
            v = obj(raw_v, vp)
            fields(v, {"term", "definition"}, vp)
            text(v.get("term"), f"{vp}.term")
            text(v.get("definition"), f"{vp}.definition")
        for key in ("duration", "tagline", "group", "hook"):
            if key in m:
                text(m[key], f"{path}.{key}")
        act = obj(m.get("activity"), f"{path}.activity")
        fields(act, {"type", "instruction", "takeaway", "scenarios", "code", "steps"}, f"{path}.activity")
        if act.get("type") not in ("mean", "proportion", "scenarios", "trace"):
            fail(f"{path}.activity.type", "interaction non implémentée dans le starter (mean, proportion, scenarios ou trace)")
        if act.get("type") == "scenarios":
            for si, raw_s in enumerate(array(act.get("scenarios"), f"{path}.activity.scenarios", 2)):
                sp = f"{path}.activity.scenarios[{si}]"
                scenario = obj(raw_s, sp)
                fields(scenario, {"label", "output", "explanation"}, sp)
                for key in ("label", "output", "explanation"):
                    text(scenario.get(key), f"{sp}.{key}")
        elif "scenarios" in act:
            fail(f"{path}.activity.scenarios", "réservé au type scenarios")
        if act.get("type") == "trace":
            code = act.get("code")
            if text(code, f"{path}.activity.code"):
                line_count = len(code.split("\n"))
                for si, raw_s in enumerate(array(act.get("steps"), f"{path}.activity.steps", 2)):
                    sp = f"{path}.activity.steps[{si}]"
                    step = obj(raw_s, sp)
                    fields(step, {"line", "vars", "note", "output"}, sp)
                    if type(step.get("line")) is not int or not 1 <= step["line"] <= line_count:
                        fail(f"{sp}.line", "numéro de ligne entier dans le code requis")
                    variables = obj(step.get("vars"), f"{sp}.vars")
                    for name, value in variables.items():
                        if not isinstance(value, str):
                            fail(f"{sp}.vars.{name}", "valeur affichée sous forme de texte requise")
                    text(step.get("note"), f"{sp}.note")
                    if "output" in step and not isinstance(step["output"], str):
                        fail(f"{sp}.output", "texte attendu")
        elif "code" in act or "steps" in act:
            fail(f"{path}.activity", "code et steps réservés au type trace")
        for key in ("instruction", "takeaway"):
            text(act.get(key), f"{path}.activity.{key}")
        covered = set()
        practiced = set()
        levels = set()
        for bank in ("practice", "quiz"):
            for qi, raw_q in enumerate(array(m.get(bank), f"{path}.{bank}", 0 if bank == "quiz" and assessments != "each-module" else 1)):
                qp = f"{path}.{bank}[{qi}]"
                q = obj(raw_q, qp)
                fields(q, {"id", "revision", "objectiveId", "difficulty", "kind", "prompt", "answer", "tolerance", "unit", "options", "hints", "explanation", "reviewLessonId", "assesses", "code", "alternatives", "caseSensitive"}, qp)
                if "assesses" in q:
                    if assessments != "end" or bank != "quiz" or mi != len(module_list) - 1:
                        fail(f"{qp}.assesses", "réservé aux questions du bilan final en mode end")
                    seen_refs = set()
                    for ri, raw_ref in enumerate(array(q["assesses"], f"{qp}.assesses", 1)):
                        rp = f"{qp}.assesses[{ri}]"
                        ref = obj(raw_ref, rp)
                        fields(ref, {"moduleId", "objectiveId"}, rp)
                        target_mid = ident(ref.get("moduleId"), f"{rp}.moduleId")
                        target_oid = ident(ref.get("objectiveId"), f"{rp}.objectiveId")
                        pair = (target_mid, target_oid)
                        if pair in seen_refs:
                            fail(rp, "objectif évalué dupliqué dans cette question")
                        seen_refs.add(pair)
                        if pair not in objective_refs:
                            fail(rp, "module ou objectif évalué inconnu")
                        else:
                            final_coverage.add(pair)
                if "reviewLessonId" in q and (not isinstance(q["reviewLessonId"], str) or q["reviewLessonId"] not in lessons):
                    fail(f"{qp}.reviewLessonId", "leçon de remédiation inconnue dans ce module")
                qid = ident(q.get("id"), f"{qp}.id")
                if qid in question_ids:
                    fail(f"{qp}.id", "identifiant de question déjà utilisé")
                if qid:
                    question_ids.add(qid)
                revision(q.get("revision"), f"{qp}.revision")
                objective_id = q.get("objectiveId")
                if not isinstance(objective_id, str) or objective_id not in objectives:
                    fail(f"{qp}.objectiveId", "objectif inconnu dans ce module")
                elif bank == "quiz":
                    covered.add(objective_id)
                else:
                    practiced.add(objective_id)
                difficulty = q.get("difficulty")
                if type(difficulty) is not int or difficulty not in (1, 2, 3):
                    fail(f"{qp}.difficulty", "difficulté entière 1, 2 ou 3 requise")
                elif bank == "practice":
                    levels.add(difficulty)
                for key in ("prompt", "explanation"):
                    text(q.get(key), f"{qp}.{key}")
                hints = array(q.get("hints"), f"{qp}.hints", 2)
                for hi, hint in enumerate(hints):
                    text(hint, f"{qp}.hints[{hi}]")
                if len(hints) > 1 and len({h for h in hints if isinstance(h, str)}) != len(hints):
                    fail(f"{qp}.hints", "indices dupliqués")
                if q.get("kind") == "number":
                    if not finite(q.get("answer")):
                        fail(f"{qp}.answer", "réponse numérique finie requise")
                    if not finite(q.get("tolerance")) or q["tolerance"] < 0:
                        fail(f"{qp}.tolerance", "tolérance finie >= 0 requise")
                    text(q.get("unit"), f"{qp}.unit")
                    if "options" in q:
                        fail(f"{qp}.options", "options incompatibles avec une question numérique")
                elif q.get("kind") == "choice":
                    options = array(q.get("options"), f"{qp}.options", 2)
                    for oi, option in enumerate(options):
                        text(option, f"{qp}.options[{oi}]")
                    if len({o for o in options if isinstance(o, str)}) != len(options):
                        fail(f"{qp}.options", "choix dupliqués")
                    if type(q.get("answer")) is not int or not 0 <= q["answer"] < len(options):
                        fail(f"{qp}.answer", "index de bonne réponse hors bornes")
                    for key in ("unit", "tolerance"):
                        if key in q:
                            fail(f"{qp}.{key}", "champ numérique incompatible avec un choix")
                elif q.get("kind") == "text":
                    text(q.get("answer"), f"{qp}.answer")
                    if "alternatives" in q:
                        for ai, alt in enumerate(array(q["alternatives"], f"{qp}.alternatives", 1)):
                            text(alt, f"{qp}.alternatives[{ai}]")
                    if "caseSensitive" in q and type(q["caseSensitive"]) is not bool:
                        fail(f"{qp}.caseSensitive", "booléen attendu")
                    for key in ("options", "tolerance"):
                        if key in q:
                            fail(f"{qp}.{key}", "champ incompatible avec une réponse texte")
                else:
                    fail(f"{qp}.kind", "number, choice ou text requis")
                if "code" in q:
                    text(q["code"], f"{qp}.code")
                if q.get("kind") != "text":
                    for key in ("alternatives", "caseSensitive"):
                        if key in q:
                            fail(f"{qp}.{key}", "réservé aux réponses texte")
        if "transferTask" in m:
            tp = f"{path}.transferTask"
            task = obj(m["transferTask"], tp)
            fields(task, {"id", "revision", "prompt", "criteria", "exampleAnswer"}, tp)
            ident(task.get("id"), f"{tp}.id")
            revision(task.get("revision"), f"{tp}.revision")
            text(task.get("prompt"), f"{tp}.prompt")
            text(task.get("exampleAnswer"), f"{tp}.exampleAnswer")
            criteria = array(task.get("criteria"), f"{tp}.criteria", 1)
            for ci, criterion in enumerate(criteria):
                text(criterion, f"{tp}.criteria[{ci}]")
            if len({x for x in criteria if isinstance(x, str)}) != len(criteria):
                fail(f"{tp}.criteria", "critères d’auto-évaluation dupliqués")
        if assessments == "never" and m.get("quiz"):
            fail(f"{path}.quiz", "assessments = never : aucun quiz attendu")
        if m.get("quiz") or assessments == "each-module":
            if objectives - covered:
                fail(f"{path}.quiz", "objectifs non évalués : " + ", ".join(sorted(objectives - covered)))
        elif objectives - practiced:
            fail(f"{path}.practice", "objectifs sans exercice : " + ", ".join(sorted(objectives - practiced)))

    if assessments == "end":
        final = module_list[-1] if module_list and isinstance(module_list[-1], dict) else {}
        if not final.get("quiz"):
            fail("course.assessments", "end : le dernier module doit porter le bilan final avec quiz")
        if any(isinstance(m, dict) and m.get("quiz") for m in module_list[:-1]):
            fail("course.assessments", "end : seul le dernier module porte un quiz")
        previous_ids = {m["id"] for m in module_list[:-1] if isinstance(m, dict) and isinstance(m.get("id"), str)}
        if not previous_ids.issubset(set(graph.get(final.get("id") if isinstance(final.get("id"), str) else None, []))):
            fail("course.assessments", "le bilan final doit déclarer tous les modules précédents comme prérequis")
        required = {(mid, oid) for mid, oid in objective_refs if mid in previous_ids}
        if required - final_coverage:
            fail("course.assessments", "objectifs absents du bilan final : " + ", ".join(f"{mid}/{oid}" for mid, oid in sorted(required - final_coverage)))
    for mid, prereqs in graph.items():
        for parent in prereqs:
            if parent not in module_ids:
                fail(f"module[{mid}].prerequisites", f"module inconnu : {parent}")
    visiting, visited = set(), set()

    def walk(mid):
        if mid in visiting:
            fail("course.modules", f"cycle de prérequis impliquant {mid}")
            return
        if mid in visited:
            return
        visiting.add(mid)
        for parent in graph.get(mid, []):
            walk(parent)
        visiting.remove(mid)
        visited.add(mid)

    for mid in graph:
        walk(mid)
    return {"valid": not errors, "errors": errors, "warnings": warnings, "moduleCount": len(module_list), "questionCount": len(question_ids)}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"clé JSON dupliquée : {key}")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", type=Path)
    parser.add_argument("--allow-sample", action="store_true")
    parser.add_argument("--json", action="store_true", help="sortie structurée")
    args = parser.parse_args()
    try:
        data = json.loads(args.course.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        result = validate_course(data, args.allow_sample)
    except (OSError, ValueError) as exc:
        result = {"valid": False, "errors": [str(exc)], "warnings": []}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif result["valid"]:
        print(f"Cours valide : {result['moduleCount']} module(s), {result['questionCount']} question(s).")
    else:
        print("Cours invalide :")
        for error in result["errors"]:
            print(f"- {error}")
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
