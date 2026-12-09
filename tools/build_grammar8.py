"""Erzeugt data/grammar8.json: Grammatik-Trainingseinheiten für Klasse 8 (eigene Regeln und Aufgaben, abgeleitet vom Thema).
Aufgabentypen: order (Wörter ordnen), gap (Lücke mit Verbgruppe), choice (Auswahl; für/since und Zeitform).
Die Sätze sind eigenständig formuliert (nicht aus Verlagsmaterial übernommen)."""
import json, pathlib, re

RULES = [
 {"title": "Wofür brauche ich sie?",
  "points": [
   "Eine Handlung hat in der Vergangenheit **angefangen** und läuft **bis jetzt** – oder sie ist gerade erst zu Ende gegangen und man sieht noch die Folgen.",
   "Im Mittelpunkt stehen die **Dauer** („wie lange schon?“) und die **Tätigkeit** selbst („was hast du gemacht?“).",
   "Achtung: Im Deutschen steht dafür oft das Präsens („Ich lerne seit einem Jahr Spanisch“). Im Englischen geht das **nicht**."],
  "examples": [["I've been learning Spanish for a year.", "Ich lerne seit einem Jahr Spanisch."],
               ["You're wet! Have you been swimming?", "Du bist nass! Warst du schwimmen?"]]},
 {"title": "So bildest du sie",
  "points": [
   "Aussage: **have/has + been + Verb-ing**",
   "Verneinung: **haven't/hasn't + been + Verb-ing**",
   "Frage: **Have/Has + Subjekt + been + Verb-ing?**",
   "Mit Fragewort: **How long** have you been waiting? · **What** have they been doing?",
   "Kurzformen: I've / you've / we've / they've been … · he's / she's / it's been … (he**'s** = he **has**)",
   "Schreibweise: write → writing · run → running · practise → practising · lie → lying"],
  "examples": [["She has been waiting for ten minutes.", "Sie wartet schon seit zehn Minuten."],
               ["We haven't been sleeping well.", "Wir schlafen schon länger nicht gut."],
               ["Has he been working all day?", "Arbeitet er schon den ganzen Tag?"]]},
 {"title": "for oder since?",
  "points": [
   "**for** + Zeitspanne (wie lange?): for two hours · for a week · for years · for ages · for a long time",
   "**since** + Zeitpunkt (ab wann?): since five o'clock · since Monday · since 2019 · since the summer",
   "**since** + Satz: since I was ten · since we moved here · since the lesson started",
   "Tipp: Frage dich, ob du eine **Dauer** (for) oder einen **Anfangspunkt** (since) nennst."],
  "examples": [["I've been reading for two hours.", "Ich lese seit zwei Stunden."],
               ["I've been reading since lunch.", "Ich lese seit dem Mittagessen."]]},
 {"title": "Tätigkeit oder Ergebnis?",
  "points": [
   "**Present perfect progressive:** Dauer, Tätigkeit im Verlauf, sichtbare Spuren – „I've been painting all day.“ / „Your hands are dirty. You've been digging.“",
   "**Present perfect simple:** Ergebnis, fertig, Anzahl – „I've painted the fence.“ / „I've written three emails.“",
   "**Zustandsverben** haben keine -ing-Form: be, know, like, love, want, need, understand, belong, have (= besitzen) – „I've known her for years.“ · „We've been here since noon.“"],
  "examples": [["It has been snowing all night.", "Es schneit schon die ganze Nacht."],
               ["It has snowed ten centimetres.", "Es sind zehn Zentimeter Schnee gefallen."]]},
 {"title": "Typische Fehler",
  "points": [
   "✗ I am waiting here since two hours. → ✓ I **have been waiting** here **for** two hours.",
   "✗ I live here since 2020. → ✓ I **have lived / have been living** here **since** 2020.",
   "✗ for Monday → ✓ **since** Monday · ✗ since two hours → ✓ **for** two hours",
   "✗ I have been knowing him. → ✓ I **have known** him. (Zustandsverb)"],
  "examples": []},
]

ORDER = [  # kanonische Sätze (Wörter werden in der App gemischt)
 "My cousin has been learning the violin for two years.",
 "Have you been waiting for the bus since eight?",
 "It has been snowing since Friday night.",
 "The twins haven't been talking to each other since the party.",
 "How long has Grandpa been living in Bremen?",
 "What have you been drawing for the last hour?",
 "I have been saving money since my birthday.",
 "Why has the dog been barking all morning?",
 "She hasn't been feeling well for a few days.",
 "Who has been using my laptop since yesterday?",
 "They have been building the new bridge for months.",
 "Has your team been training every day this week?",
]
GAP = [  # (Satz mit ___ und Hinweis, [Antworten])
 ("Mia ___ (wait) for the bus since seven.", ["has been waiting"]),
 ("We ___ (practise) the song for two weeks.", ["have been practising", "have been practicing"]),
 ("The baby ___ (cry) since midnight.", ["has been crying"]),
 ("I ___ (not / sleep) well since the storm.", ["have not been sleeping"]),
 ("How long ___ (you / play) chess?", ["have you been playing"]),
 ("Where ___ (they / hide) all afternoon?", ["have they been hiding"]),
 ("___ (it / rain) since you left?", ["has it been raining"]),
 ("He ___ (not / listen) to me for ten minutes.", ["has not been listening"]),
 ("My parents ___ (work) in the garden since breakfast.", ["have been working"]),
 ("What ___ (you / do) since the match ended?", ["have you been doing"]),
 ("Our neighbours ___ (build) a tree house for weeks.", ["have been building"]),
 ("Dana ___ (not / answer) my messages since Tuesday.", ["has not been answering"]),
 ("How long ___ (he / practise) the drums?", ["has he been practising", "has he been practicing"]),
 ("The kids ___ (watch) cartoons for two hours.", ["have been watching"]),
 ("I ___ (think) about our trip all week.", ["have been thinking"]),
 ("Your hair is wet. ___ (you / swim)?", ["have you been swimming"]),
 ("My phone ___ (ring) since six o'clock.", ["has been ringing"]),
 ("Tom and Ali ___ (argue) since the match.", ["have been arguing"]),
 ("I ___ (not / eat) meat for a year.", ["have not been eating"]),
 ("How long ___ (your sister / live) in Spain?", ["has your sister been living"]),
]
FORSINCE = [  # (Satz, Lösung)
 ("We've been walking ___ two hours.", "for"), ("She has been ill ___ Monday.", "since"),
 ("It's been dark ___ five o'clock.", "since"), ("They've been friends ___ years.", "for"),
 ("He has been studying Chinese ___ he was twelve.", "since"), ("I haven't seen him ___ a long time.", "for"),
 ("The shop has been closed ___ last summer.", "since"), ("Our team has been training ___ three months.", "for"),
 ("I've been using this app ___ the holidays began.", "since"), ("She has been waiting ___ ages.", "for"),
 ("We've lived here ___ 2018.", "since"), ("Jo has been practising ___ half an hour.", "for"),
 ("They haven't talked ___ the argument.", "since"), ("The band has been playing ___ midnight.", "since"),
]
CHOICE = [  # (Satz, A progressive, B einfach, Lösung 0/1, Erklärung)
 ("Max is exhausted. He ___ football all day.", "has been playing", "has played", 0, "„all day“ betont die Dauer der Tätigkeit → progressive."),
 ("Max ___ three goals today!", "has been scoring", "has scored", 1, "Eine Anzahl/ein Ergebnis → present perfect simple."),
 ("I ___ Lara since primary school.", "have known", "have been knowing", 0, "„know“ ist ein Zustandsverb und hat keine -ing-Form."),
 ("She is out of breath because she ___ .", "has been running", "has run", 0, "Sichtbare Folge einer Tätigkeit, die gerade aufgehört hat → progressive."),
 ("We ___ our room, so you can come in now.", "have been tidying", "have tidied", 1, "Das Zimmer ist fertig – es zählt das Ergebnis."),
 ("How many pages have you ___ today?", "been reading", "read", 1, "„How many“ fragt nach einer Anzahl → simple (have you read)."),
 ("My brother ___ a bike for ages, but he never rides it.", "has had", "has been having", 0, "„have“ im Sinn von besitzen ist ein Zustandsverb."),
 ("The kids ___ in the pool since lunch.", "have swum", "have been swimming", 1, "„since lunch“ nennt den Beginn einer andauernden Tätigkeit → progressive."),
 ("I ___ here for an hour.", "have been", "have been being", 0, "„be“ bleibt ohne -ing."),
 ("The car is clean now. Dad ___ it.", "has been washing", "has washed", 1, "Das Ergebnis (sauber) steht im Vordergrund → simple."),
 ("Ben's hands are dirty. He ___ in the garden.", "has been working", "has worked", 0, "Spuren einer gerade beendeten Tätigkeit → progressive."),
 ("How long have you ___ this song?", "known", "been knowing", 0, "„know“ ist ein Zustandsverb und hat keine -ing-Form."),
 ("They ___ a new house – come and see it!", "have been buying", "have bought", 1, "Es geht um das fertige Ergebnis → simple."),
]

def contr(s):  # nur für Selbsttest
    return re.sub(r"[^a-z ]", "", s.lower().replace("n't", " not").replace("'ve", " have"))
items = []
for i, s in enumerate(ORDER, 1):
    items.append({"id": f"ppp-o{i:02d}", "type": "order", "kind": "order", "answers": [s]})
for i, (q, a) in enumerate(GAP, 1):
    assert q.count("___") == 1
    items.append({"id": f"ppp-g{i:02d}", "type": "gap", "kind": "gap", "q": q, "answers": a})
for i, (q, a) in enumerate(FORSINCE, 1):
    assert q.count("___") == 1 and a in ("for", "since")
    items.append({"id": f"ppp-f{i:02d}", "type": "choice", "kind": "forsince", "q": q, "options": ["for", "since"], "answer": 0 if a == "for" else 1,
                  "why": "Zeitspanne → **for**." if a == "for" else "Zeitpunkt/Anfang → **since**."})
for i, (q, a, b, k, why) in enumerate(CHOICE, 1):
    assert q.count("___") >= 1 and k in (0, 1)
    items.append({"id": f"ppp-c{i:02d}", "type": "choice", "kind": "form", "q": q, "options": [a, b], "answer": k, "why": why})
ids = [x["id"] for x in items]; assert len(ids) == len(set(ids))
out = {"topics": [{"id": "ppp", "title": "Present perfect progressive", "subtitle": "mit for und since", "rules": RULES, "items": items}]}
p = pathlib.Path(__file__).resolve().parent.parent / "data" / "grammar8.json"
p.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
print(len(RULES), "Regelkarten,", len(items), "Aufgaben:", {k: sum(1 for x in items if x["kind"] == k) for k in ("order", "gap", "forsince", "form")})
