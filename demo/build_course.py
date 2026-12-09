#!/usr/bin/env python3
"""Génère course.json de la démo « Python, ligne par ligne » et vérifie chaque extrait de code en l'exécutant."""
import contextlib
import io
import json
import sys

OUT = sys.argv[1]


def run(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    return buf.getvalue().strip("\n")


def check(code, expected):
    got = run(code)
    assert got == expected, f"code:\n{code}\nattendu {expected!r}, obtenu {got!r}"


def q(id_, obj, diff, kind, prompt, hints, explanation, review, **kw):
    d = {"id": id_, "revision": 1, "objectiveId": obj, "difficulty": diff, "kind": kind, "prompt": prompt}
    d.update(kw)
    d["hints"] = hints
    d["explanation"] = explanation
    d["reviewLessonId"] = review
    return d


# ---------------------------------------------------------------- Module 1
M1_TRACE = "domicile = 2\nexterieur = 1\ntotal = domicile + exterieur\ndomicile = domicile + 2\nprint(total, domicile)"
check(M1_TRACE, "3 4")
m1_p3 = "a = 5\nb = a\na = 9\nprint(b)"
check(m1_p3, "5")
m1_p1 = "buts = 1\nbuts = buts + 2\nbuts = buts + 2"
ns = {}
exec(m1_p1, ns)
assert ns["buts"] == 5
m1_p2 = 'points = 3\nprint("Points :", points)'
check(m1_p2, "Points : 3")
m1_q1 = "tirs = 10\ntirs = tirs - 3"
ns = {}
exec(m1_q1, ns)
assert ns["tirs"] == 7
m1_q2 = "x = 2\ny = x + 1\nx = 10\nprint(y)"
check(m1_q2, "3")
m1_q3 = 'cartons = 0\ncartons = cartons + 1\ncartons = cartons + 1\nprint("Cartons :", cartons)'
check(m1_q3, "Cartons : 2")

module1 = {
    "id": "variables",
    "revision": 1,
    "title": "Une variable, c’est le tableau d’affichage",
    "objective": "Suivre la valeur d’une variable ligne après ligne et prévoir ce qu’un petit script affiche.",
    "hook": "Le tableau du stade affiche 2. Après un but, il affiche 3. Que devient le 2 ?",
    "duration": "15–20 min",
    "tagline": "Ranger une valeur, la remplacer, ne pas la confondre avec une formule.",
    "group": "Les bases",
    "prerequisites": [],
    "passCount": 2,
    "objectives": [
        {"id": "suivre", "text": "Suivre la valeur d’une variable ligne après ligne."},
        {"id": "prevoir", "text": "Prévoir ce qu’affiche un petit script."},
    ],
    "lessons": [
        {
            "id": "valeur",
            "title": "Une variable garde la dernière valeur reçue.",
            "explanation": "Imagine le tableau d’affichage d’un stade. Quand une équipe marque, on n’ajoute pas un second chiffre : on remplace l’ancien. Une variable fonctionne pareil. Le signe = ne veut pas dire « égale » comme en mathématiques : il veut dire « range cette valeur dans cette variable ». À droite du signe, Python calcule d’abord ; à gauche, il range le résultat.",
            "example": {
                "context": "Un tableau d’affichage fictif, ligne par ligne.",
                "steps": [
                    "buts = 2 : le tableau affiche 2.",
                    "buts = buts + 1 : Python lit l’ancienne valeur (2), calcule 2 + 1 = 3, puis range 3 dans buts.",
                    "L’ancienne valeur 2 a disparu : la variable ne garde que la dernière.",
                ],
                "result": "buts vaut maintenant 3.",
            },
            "objectiveIds": ["suivre"],
        },
        {
            "id": "pas-formule",
            "title": "Une variable n’est pas une formule qui se met à jour.",
            "explanation": "Quand on écrit total = domicile + exterieur, Python calcule la somme à cet instant précis et range le résultat. Si domicile change plus tard, total ne bouge pas : c’est comme un score recopié sur la feuille de match, qui ne se corrige pas tout seul. Quant à print, il affiche une valeur à l’écran mais ne modifie aucune variable.",
            "example": {
                "context": "domicile vaut 2, exterieur vaut 1, puis domicile change.",
                "steps": [
                    "total = domicile + exterieur : 2 + 1 = 3, rangé dans total.",
                    "domicile = domicile + 2 : domicile passe à 4.",
                    "total n’a pas été recalculé : il vaut toujours 3.",
                ],
                "result": "print(total, domicile) affiche 3 4.",
            },
            "objectiveIds": ["suivre", "prevoir"],
        },
    ],
    "vocabulary": [
        {"term": "Variable", "definition": "Un nom qui désigne une valeur rangée en mémoire, remplaçable à tout moment."},
        {"term": "Affectation", "definition": "Ranger une valeur dans une variable avec le signe =. Ce n’est pas une égalité mathématique."},
    ],
    "activity": {
        "type": "trace",
        "instruction": "Avance pas à pas. Avant chaque ligne, prévois la valeur de total et de domicile, puis vérifie dans le tableau.",
        "takeaway": "total a été calculé une seule fois : modifier domicile ensuite ne le change pas.",
        "code": M1_TRACE,
        "steps": [
            {"line": 1, "vars": {"domicile": "2"}, "note": "domicile reçoit 2."},
            {"line": 2, "vars": {"domicile": "2", "exterieur": "1"}, "note": "exterieur reçoit 1."},
            {"line": 3, "vars": {"domicile": "2", "exterieur": "1", "total": "3"}, "note": "Python calcule 2 + 1 = 3 maintenant et le range dans total."},
            {"line": 4, "vars": {"domicile": "4", "exterieur": "1", "total": "3"}, "note": "domicile passe à 4. total ne change pas : il garde 3."},
            {"line": 5, "vars": {"domicile": "4", "exterieur": "1", "total": "3"}, "note": "print affiche les valeurs actuelles de total puis de domicile.", "output": "3 4"},
        ],
    },
    "practice": [
        q("var-practice-one", "suivre", 1, "number", "Quelle est la valeur de buts à la fin de ce script ?",
          ["Suis la variable ligne par ligne.", "Elle vaut 1, puis on ajoute 2, puis encore 2.", "1 + 2 = 3, puis 3 + 2 = 5."],
          "Chaque ligne remplace la valeur précédente : 1, puis 3, puis 5.", "valeur",
          answer=5, tolerance=0.001, unit="buts", code=m1_p1),
        q("var-practice-two", "prevoir", 2, "text", "Qu’affiche ce script ?",
          ["print affiche le texte puis la valeur de la variable.", "points vaut 3 au moment du print.", "L’affichage est : Points : 3."],
          "print met un espace entre les deux éléments : le texte, puis la valeur de points.", "valeur",
          answer="Points : 3", code=m1_p2),
        q("var-practice-three", "suivre", 3, "choice", "Qu’affiche ce script ?",
          ["Regarde quand b reçoit sa valeur.", "b reçoit la valeur de a à la ligne 2, pas pour toujours.", "À la ligne 2, a vaut 5 : b garde 5."],
          "b a reçu la valeur de a (5) à la ligne 2. Changer a ensuite ne modifie pas b, qui garde 5.", "pas-formule",
          options=["5", "9", "14"], answer=0, code=m1_p3),
    ],
    "quiz": [
        q("var-quiz-one", "suivre", 1, "number", "Quelle est la valeur de tirs à la fin ?",
          ["Pars de la première valeur.", "On retire 3 à 10.", "10 − 3 = 7."],
          "tirs vaut 10, puis on y retire 3 : il reste 7.", "valeur",
          answer=7, tolerance=0.001, unit="tirs", code=m1_q1),
        q("var-quiz-two", "prevoir", 2, "text", "Qu’affiche ce script ?",
          ["y a été calculé à la ligne 2.", "À ce moment-là, x valait 2.", "y = 2 + 1 = 3 et ne change plus."],
          "y a été calculé quand x valait 2. Mettre x à 10 ensuite ne recalcule pas y : il affiche 3.", "pas-formule",
          answer="3", code=m1_q2),
        q("var-quiz-three", "prevoir", 3, "choice", "Qu’affiche ce script ?",
          ["Compte combien de fois cartons augmente.", "Il part de 0 et on ajoute 1 deux fois.", "0 + 1 + 1 = 2."],
          "Deux lignes ajoutent 1 chacune : cartons vaut 2, donc le script affiche Cartons : 2.", "valeur",
          options=["Cartons : 0", "Cartons : 1", "Cartons : 2"], answer=2, code=m1_q3),
    ],
}

# ---------------------------------------------------------------- Module 2
M2_TRACE = 'jaunes = 1\nfaute = True\nif faute:\n    jaunes = jaunes + 1\nif jaunes >= 2:\n    print("Rouge")\nelse:\n    print("Jaune")'
check(M2_TRACE, "Rouge")
m2_p2 = 'tirs = 7\ncadres = 3\nif cadres * 2 > tirs:\n    print("Precis")\nelse:\n    print("Brouillon")'
check(m2_p2, "Brouillon")
m2_p3 = 'note = 15\nif note >= 10:\n    print("Passable")\nelif note >= 14:\n    print("Bien")'
check(m2_p3, "Passable")
m2_q2 = 'minute = 91\nif minute <= 90:\n    print("Reglementaire")\nelse:\n    print("Additionnel")'
check(m2_q2, "Additionnel")
m2_q3 = 'buts = 3\nif buts > 0:\n    print("A")\nif buts > 2:\n    print("B")\nelse:\n    print("C")'
check(m2_q3, "A\nB")
assert (7 > 5) is True

module2 = {
    "id": "conditions",
    "revision": 1,
    "title": "if : c’est l’arbitre qui décide",
    "objective": "Dire si une condition est vraie ou fausse et déterminer quelle branche d’un if s’exécute.",
    "hook": "Un joueur a déjà un carton jaune et commet une faute. L’arbitre sort un carton rouge… mais à quelle ligne le programme décide-t-il ?",
    "duration": "20 min",
    "tagline": "Vrai ou faux, et un seul chemin parmi plusieurs.",
    "group": "Les bases",
    "prerequisites": ["variables"],
    "passCount": 2,
    "objectives": [
        {"id": "tester", "text": "Dire si une condition est vraie ou fausse pour des valeurs données."},
        {"id": "choisir", "text": "Déterminer quelle branche d’un if, elif ou else s’exécute."},
    ],
    "lessons": [
        {
            "id": "question",
            "title": "Une condition est une question à réponse oui ou non.",
            "explanation": "L’arbitre se demande : « ce joueur a-t-il déjà deux jaunes ? ». En Python, une condition comme jaunes >= 2 est soit vraie (True), soit fausse (False). Attention à un piège classique : un seul = range une valeur, deux == comparent. Dans un if, on compare toujours avec ==, >=, <, et ainsi de suite.",
            "example": {
                "context": "Valeurs fictives : jaunes vaut 2.",
                "steps": [
                    "jaunes >= 2 se lit 2 >= 2, ce qui est vrai.",
                    "jaunes == 1 se lit 2 == 1, ce qui est faux.",
                    "jaunes = 1 (un seul =) ne compare rien : il range 1 dans jaunes.",
                ],
                "result": "Une condition donne toujours vrai ou faux ; = range, == compare.",
            },
            "objectiveIds": ["tester"],
        },
        {
            "id": "branches",
            "title": "Seule la première branche vraie s’exécute.",
            "explanation": "Avec if, elif et else, Python lit de haut en bas, exécute le premier bloc dont la condition est vraie, puis saute tout le reste, même si une condition plus bas serait vraie aussi. Deux if séparés sont différents : chacun est évalué pour lui-même. Le bloc exécuté est celui qui est décalé vers la droite (l’indentation).",
            "example": {
                "context": "Note fictive : note vaut 15, avec un if puis un elif.",
                "steps": [
                    "if note >= 10 : 15 >= 10 est vrai, donc ce bloc s’exécute.",
                    "Python saute l’elif, même si 15 >= 14 serait vrai.",
                    "Seul « Passable » est affiché.",
                ],
                "result": "L’ordre des branches compte : on place les cas les plus précis en premier.",
            },
            "objectiveIds": ["choisir"],
        },
    ],
    "vocabulary": [
        {"term": "Condition", "definition": "Une expression qui vaut vrai (True) ou faux (False), comme jaunes >= 2."},
        {"term": "Branche", "definition": "Le bloc indenté qui s’exécute quand sa condition est vraie."},
    ],
    "activity": {
        "type": "trace",
        "instruction": "Avance pas à pas. À la ligne 5, devine quelle branche va s’exécuter avant de cliquer.",
        "takeaway": "Une seule des deux branches s’exécute ; l’autre est ignorée.",
        "code": M2_TRACE,
        "steps": [
            {"line": 1, "vars": {"jaunes": "1"}, "note": "jaunes reçoit 1."},
            {"line": 2, "vars": {"jaunes": "1", "faute": "True"}, "note": "faute reçoit True : il y a faute."},
            {"line": 3, "vars": {"jaunes": "1", "faute": "True"}, "note": "if faute : la condition est vraie, on entre dans le bloc décalé."},
            {"line": 4, "vars": {"jaunes": "2", "faute": "True"}, "note": "jaunes passe de 1 à 2."},
            {"line": 5, "vars": {"jaunes": "2", "faute": "True"}, "note": "jaunes >= 2 se lit 2 >= 2 : vrai. On exécute le premier bloc et on saute le else."},
            {"line": 6, "vars": {"jaunes": "2", "faute": "True"}, "note": "Le script affiche Rouge. La ligne 8 ne sera jamais lue.", "output": "Rouge"},
        ],
    },
    "practice": [
        q("cond-practice-one", "tester", 1, "choice", "Pour jaunes = 2, laquelle de ces conditions est vraie ?",
          ["Remplace jaunes par 2 dans chaque condition.", "Teste-les une par une : 2 == 1 ? 2 >= 2 ? 2 < 0 ?", "Seule 2 >= 2 est vraie."],
          "2 >= 2 est vrai ; 2 == 1 et 2 < 0 sont faux.", "question",
          options=["jaunes == 1", "jaunes >= 2", "jaunes < 0"], answer=1),
        q("cond-practice-two", "choisir", 2, "text", "Qu’affiche ce script ?",
          ["Calcule d’abord cadres * 2.", "3 * 2 = 6. Est-ce que 6 > 7 ?", "6 > 7 est faux : c’est le else qui s’exécute."],
          "6 n’est pas supérieur à 7, donc la condition est fausse et le script exécute le else.", "branches",
          answer="Brouillon", code=m2_p2),
        q("cond-practice-three", "choisir", 3, "choice", "Qu’affiche ce script ?",
          ["Regarde dans quel ordre Python lit les branches.", "15 >= 10 est vrai dès la première condition.", "Dès qu’une branche est exécutée, l’elif est ignoré : seul Passable s’affiche."],
          "Python s’arrête à la première condition vraie : le elif n’est jamais évalué.", "branches",
          options=["Passable", "Bien", "Passable puis Bien"], answer=0, code=m2_p3),
        q("cond-practice-error", "tester", 3, "choice", "Ce script plante avec une erreur de syntaxe. Quelle est la cause ?",
          ["Regarde la ligne du if.", "Que fait un seul = ?", "Un seul = range une valeur ; pour comparer, il faut ==."],
          "Dans une condition, il faut comparer avec == : un seul = est une affectation, interdite à cet endroit.", "question",
          options=["Il faut == pour comparer", "Il manque un print", "jaunes doit être entre guillemets"], answer=0,
          code='jaunes = 2\nif jaunes = 2:\n    print("Rouge")'),
    ],
    "quiz": [
        q("cond-quiz-one", "tester", 1, "text", "Pour x = 7, que vaut l’expression x > 5 ? Réponds True ou False.",
          ["Remplace x par 7.", "7 > 5 : est-ce vrai ?", "7 est bien plus grand que 5 : True."],
          "7 > 5 est vrai : l’expression vaut True.", "question",
          answer="True", alternatives=["vrai"], caseSensitive=False, code="x = 7"),
        q("cond-quiz-two", "choisir", 2, "text", "Qu’affiche ce script ?",
          ["Regarde la valeur de minute.", "91 <= 90 est-il vrai ?", "Faux : c’est le else qui s’exécute."],
          "91 est supérieur à 90 : la condition est fausse et le else s’exécute.", "branches",
          answer="Additionnel", code=m2_q2),
        q("cond-quiz-three", "choisir", 3, "choice", "Qu’affiche ce script ?",
          ["Combien de if indépendants vois-tu ?", "Le premier if est évalué seul, puis le second avec son else.", "A s’affiche, puis 3 > 2 est vrai donc B s’affiche : deux lignes."],
          "Les deux if sont indépendants : A s’affiche (3 > 0), puis B (3 > 2). Le else appartient au second if et n’est pas lu.", "branches",
          options=["A", "A puis B, sur deux lignes", "A, B puis C"], answer=1, code=m2_q3),
    ],
}

# ---------------------------------------------------------------- Module 3
M3_TRACE = "total = 0\nfor buts in [1, 3, 2]:\n    total = total + buts\nprint(total)"
check(M3_TRACE, "6")
m3_p1 = "for x in [5, 6, 7, 8]:\n    print(x)"
assert len(run(m3_p1).split("\n")) == 4
m3_p2 = "total = 0\nfor buts in [2, 0, 1]:\n    total = total + buts\nprint(total)"
check(m3_p2, "3")
m3_p3 = "for buts in [1, 3, 2]:\n    total = 0\n    total = total + buts\nprint(total)"
check(m3_p3, "2")
m3_q1 = 'for m in ["A", "B", "C"]:\n    print(m)'
assert len(run(m3_q1).split("\n")) == 3
m3_q2 = "total = 0\nfor tirs in [4, 5]:\n    total = total + tirs\nprint(total)"
check(m3_q2, "9")
m3_q3 = "compteur = 0\nfor m in [1, 3, 2, 4]:\n    if m > 2:\n        compteur = compteur + 1\nprint(compteur)"
check(m3_q3, "2")
assert list(range(3)) == [0, 1, 2]
assert sum([0, 2, 1, 3, 1]) / 5 == 1.4

module3 = {
    "id": "boucles",
    "revision": 1,
    "title": "for : relire chaque match sans tout recopier",
    "objective": "Dire combien de fois une boucle s’exécute et calculer un total avec une variable accumulatrice.",
    "hook": "Un entraîneur veut le total de buts sur 50 matchs. Va-t-il écrire 50 lignes ?",
    "duration": "20–25 min",
    "tagline": "Répéter un bloc pour chaque élément, et garder un total qui grandit.",
    "group": "Aller plus loin",
    "prerequisites": ["conditions"],
    "passCount": 2,
    "objectives": [
        {"id": "parcourir", "text": "Dire combien de fois une boucle s’exécute et quelle valeur prend la variable de boucle."},
        {"id": "accumuler", "text": "Calculer un total avec une variable accumulatrice."},
    ],
    "lessons": [
        {
            "id": "repeter",
            "title": "for répète le même bloc pour chaque élément.",
            "explanation": "L’entraîneur relit chaque match de sa liste, un à la fois. En Python, for buts in [1, 3, 2] : le bloc décalé s’exécute une fois par élément, et à chaque tour la variable buts prend la valeur de l’élément suivant. Trois éléments, trois tours. Ce qui n’est pas décalé, comme un print placé après, ne s’exécute qu’une fois, à la fin.",
            "example": {
                "context": "La liste fictive [1, 3, 2] : les buts de trois matchs.",
                "steps": [
                    "Tour 1 : buts vaut 1.",
                    "Tour 2 : buts vaut 3.",
                    "Tour 3 : buts vaut 2, puis la liste est épuisée et la boucle s’arrête.",
                ],
                "result": "Le bloc s’exécute 3 fois, une par élément de la liste.",
            },
            "objectiveIds": ["parcourir"],
        },
        {
            "id": "accumulateur",
            "title": "Un total se prépare avant la boucle.",
            "explanation": "Pour additionner, on crée une variable à 0 avant la boucle, puis on y ajoute chaque élément : total = total + buts. C’est un accumulateur, comme un compteur de buts qui grandit match après match. Piège fréquent : si on écrit total = 0 à l’intérieur de la boucle, on efface le travail à chaque tour et il ne reste que le dernier élément.",
            "example": {
                "context": "La liste [1, 3, 2], avec total = 0 écrit avant la boucle.",
                "steps": [
                    "Après le tour 1 : total = 0 + 1 = 1.",
                    "Après le tour 2 : total = 1 + 3 = 4.",
                    "Après le tour 3 : total = 4 + 2 = 6.",
                ],
                "result": "Le total des buts vaut 6.",
            },
            "objectiveIds": ["accumuler"],
        },
    ],
    "vocabulary": [
        {"term": "Boucle", "definition": "Un bloc de code répété, ici une fois par élément d’une liste (for)."},
        {"term": "Accumulateur", "definition": "Une variable initialisée avant la boucle et mise à jour à chaque tour pour construire un total."},
    ],
    "activity": {
        "type": "trace",
        "instruction": "Avance pas à pas et regarde buts changer à chaque tour. Prévois la valeur de total avant de cliquer.",
        "takeaway": "La ligne 3 s’exécute trois fois ; le print de la ligne 4 s’exécute une seule fois, après la boucle.",
        "code": M3_TRACE,
        "steps": [
            {"line": 1, "vars": {"total": "0"}, "note": "L’accumulateur total démarre à 0, avant la boucle."},
            {"line": 2, "vars": {"total": "0", "buts": "1"}, "note": "Tour 1 : buts reçoit le premier élément, 1."},
            {"line": 3, "vars": {"total": "1", "buts": "1"}, "note": "total = 0 + 1 = 1."},
            {"line": 2, "vars": {"total": "1", "buts": "3"}, "note": "Tour 2 : buts reçoit l’élément suivant, 3."},
            {"line": 3, "vars": {"total": "4", "buts": "3"}, "note": "total = 1 + 3 = 4."},
            {"line": 2, "vars": {"total": "4", "buts": "2"}, "note": "Tour 3 : buts reçoit le dernier élément, 2."},
            {"line": 3, "vars": {"total": "6", "buts": "2"}, "note": "total = 4 + 2 = 6."},
            {"line": 4, "vars": {"total": "6", "buts": "2"}, "note": "La boucle est finie : print s’exécute une seule fois.", "output": "6"},
        ],
    },
    "practice": [
        q("loop-practice-one", "parcourir", 1, "number", "Combien de lignes ce script affiche-t-il ?",
          ["Compte les éléments de la liste.", "Un tour de boucle par élément, un print par tour.", "4 éléments, donc 4 lignes."],
          "Le print est dans la boucle : il s’exécute à chaque tour, soit 4 fois.", "repeter",
          answer=4, tolerance=0.001, unit="lignes", code=m3_p1),
        q("loop-practice-range", "parcourir", 2, "choice", "Quelles valeurs la variable i prend-elle dans for i in range(3) ?",
          ["range(3) produit trois valeurs.", "Elles commencent à 0, pas à 1.", "0, 1 et 2 : on s’arrête avant 3."],
          "range(3) donne 0, 1 et 2 : trois valeurs, en partant de 0.", "repeter",
          options=["1, 2, 3", "0, 1, 2", "0, 1, 2, 3"], answer=1),
        q("loop-practice-two", "accumuler", 2, "text", "Qu’affiche ce script ?",
          ["total démarre à 0 et grandit à chaque tour.", "0 + 2 = 2, puis 2 + 0 = 2, puis 2 + 1.", "Le total final est 3."],
          "On additionne 2, 0 et 1 : le total vaut 3.", "accumulateur",
          answer="3", code=m3_p2),
        q("loop-practice-error", "accumuler", 3, "choice", "Ce script devrait afficher 6 pour [1, 3, 2], mais il affiche 2. Pourquoi ?",
          ["Regarde où est écrit total = 0.", "Que devient le total à chaque nouveau tour ?", "total = 0 est dans la boucle : il est remis à zéro à chaque tour."],
          "Remettre total à 0 dans la boucle efface le cumul : au dernier tour, il ne reste que 0 + 2 = 2.", "accumulateur",
          options=["total = 0 est dans la boucle : il est remis à zéro à chaque tour", "Le print devrait être dans la boucle", "La liste est trop courte"], answer=0, code=m3_p3),
    ],
    "quiz": [
        q("loop-quiz-one", "parcourir", 1, "number", "Combien de tours de boucle ce script effectue-t-il ?",
          ["Compte les éléments de la liste.", "Trois lettres dans la liste.", "Un tour par lettre : 3."],
          "La liste a trois éléments : le bloc s’exécute trois fois.", "repeter",
          answer=3, tolerance=0.001, unit="tours", code=m3_q1),
        q("loop-quiz-two", "accumuler", 2, "text", "Qu’affiche ce script ?",
          ["total part de 0.", "0 + 4 = 4, puis 4 + 5.", "4 + 5 = 9."],
          "Le total cumule 4 puis 5 : il vaut 9.", "accumulateur",
          answer="9", code=m3_q2),
        q("loop-quiz-three", "accumuler", 3, "number", "Que vaut compteur à la fin du script ?",
          ["Que compte exactement compteur ?", "Il augmente de 1 seulement quand m > 2.", "Seuls 3 et 4 dépassent 2 : compteur vaut 2."],
          "compteur ne grandit que pour les valeurs supérieures à 2 : 3 et 4, donc 2.", "accumulateur",
          answer=2, tolerance=0.001, unit="matchs", code=m3_q3),
    ],
    "transferTask": {
        "id": "moyenne-avec-boucle",
        "revision": 1,
        "prompt": "Un entraîneur a la liste des buts de 5 matchs : [0, 2, 1, 3, 1]. Explique, en français ou en Python, comment calculer la moyenne de buts par match avec une boucle.",
        "criteria": [
            "Je prépare un total à 0 avant la boucle.",
            "J’ajoute chaque élément au total à l’intérieur de la boucle.",
            "Je divise le total par le nombre de matchs après la boucle.",
        ],
        "exampleAnswer": "total = 0, puis for buts in [0, 2, 1, 3, 1] : total = total + buts. Après la boucle, le total vaut 7. On divise par 5 matchs : 7 / 5 = 1,4 but par match. La division se fait après la boucle, une seule fois.",
    },
}

course = {
    "schemaVersion": 1,
    "id": "python-ligne-par-ligne",
    "revision": 1,
    "title": "Python, ligne par ligne",
    "description": "Apprendre à lire un petit programme et à prévoir ce qu’il affiche : variables, conditions et boucles, avec des exemples de football.",
    "language": "fr",
    "sampleCourse": False,
    "passRatio": 0.66,
    "eyebrow": "INITIATION À LA PROGRAMMATION",
    "sidebar": True,
    "sidebarTitle": "Le parcours",
    "startChoice": True,
    "start": {
        "steps": {"title": "Je pars de zéro", "text": "On lit chaque ligne lentement, avec des exercices de départ très courts."},
        "basics": {"title": "J’ai quelques bases", "text": "Les exercices démarrent au niveau intermédiaire ; tu peux revenir au niveau 1 à tout moment."},
    },
    "badges": True,
    "project": {
        "question": "Saurai-je lire un programme et prédire ce qu’il affiche avant de l’exécuter ?",
        "text": "Chaque module ajoute un outil pour décrypter un mini-programme de statistiques de match : d’abord les variables, ensuite les décisions, enfin les répétitions.",
    },
    "modules": [module1, module2, module3],
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(course, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("course.json écrit :", OUT)
