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

import itertools, random
def expand(t):  # "{a|b}" -> alle Varianten
    m = re.search(r"\{([^{}]+)\}", t)
    if not m: return [t]
    return [v for o in m.group(1).split("|") for v in expand(t[:m.start()] + o + t[m.end():])]

TRANSLATE = [  # (deutscher Satz, Hinweis, Lösungsvarianten mit {a|b})
 ("Ich warte seit zwanzig Minuten auf den Bus.", "wait · bus", ["I have been waiting for the bus for {twenty|20} minutes"]),
 ("Es regnet schon seit dem Morgen.", "rain", ["It has been raining since {the|this|} morning"]),
 ("Wie lange wohnst du schon in Köln?", "live · you", ["How long have you {been living|lived} in Cologne"]),
 ("Sie spielt seit ihrem zehnten Geburtstag Schach.", "play · chess", ["She has {been playing|played} chess since her tenth birthday"]),
 ("Wir sind schon seit Stunden unterwegs.", "travel", ["We have been {travelling|traveling} for hours", "We have been on the road for hours"]),
 ("Seit wann kennst du ihn?", "know · him", ["How long have you known him", "Since when have you known him"]),
 ("Meine Schwester telefoniert schon seit einer Stunde.", "talk · phone", ["My sister has been {talking on the phone|on the phone|phoning} for an hour"]),
 ("Er repariert seit dem Frühstück sein Fahrrad.", "repair · bike", ["He has been {repairing|fixing} his {bike|bicycle} since breakfast"]),
 ("Ich habe seit gestern Kopfschmerzen.", "have · headache", ["I have had a headache since yesterday"]),
 ("Wir sind seit 2019 Freunde.", "friends", ["We have been friends since 2019"]),
 ("Wie lange schläft das Baby schon?", "sleep · baby", ["How long has the baby {been sleeping|slept}"]),
 ("Die Kinder spielen seit dem Mittag draußen.", "play · outside", ["The {children|kids} have been playing outside since {lunch|lunchtime|noon|midday}"]),
 ("Ich lese seit gestern dieses Buch.", "read", ["I have been reading this book since yesterday"]),
 ("Was habt ihr seit dem Frühstück gemacht?", "do", ["What have you been doing since breakfast"]),
]
TRANSLATE_WHY = {5: "„kennen“ ist ein Zustandsverb: have known, nicht „been knowing“.", 8: "„haben“ im Sinn von besitzen/empfinden ist ein Zustandsverb: have had."}
for i, (de, hint, ans) in enumerate(TRANSLATE, 1):
    answers = [v for a in ans for v in expand(a)]
    it = {"id": f"ppp-t{i:02d}", "type": "translate", "kind": "translate", "q": de, "hint": hint, "answers": answers}
    if i - 1 in TRANSLATE_WHY: it["why"] = TRANSLATE_WHY[i - 1]
    items.append(it)

ERRORS = [  # (falscher Satz, richtig, [falsche Alternativen], Erklärung)
 ("I am waiting here since two hours.", "I have been waiting here for two hours.", ["I have been waiting here since two hours.", "I am waiting here for two hours."], "Dauer (two hours) → **for**; und kein Präsens, sondern have been waiting."),
 ("She is living in Berlin since 2020.", "She has been living in Berlin since 2020.", ["She has been living in Berlin for 2020.", "She lives in Berlin since 2020."], "Zeitpunkt (2020) → **since**; mit „has been living“."),
 ("We have been knowing each other for years.", "We have known each other for years.", ["We know each other for years.", "We have been known each other for years."], "„know“ ist ein Zustandsverb – ohne -ing: have known."),
 ("He has been wait for me since noon.", "He has been waiting for me since noon.", ["He have been waiting for me since noon.", "He has been waited for me since noon."], "Nach „been“ steht die -ing-Form: waiting."),
 ("They haven't been talk to each other for days.", "They haven't been talking to each other for days.", ["They hasn't been talking to each other for days.", "They haven't being talking to each other for days."], "have/has + been + Verb-ing – auch in der Verneinung."),
 ("How long you have been learning English?", "How long have you been learning English?", ["How long you been learning English?", "How long do you have been learning English?"], "In der Frage kommt have **vor** das Subjekt: Have you been …?"),
 ("I have been having a bike for ages.", "I have had a bike for ages.", ["I have been having a bike since ages.", "I am having a bike for ages."], "„have“ (= besitzen) ist ein Zustandsverb: have had."),
 ("We have been waiting for eight o'clock.", "We have been waiting since eight o'clock.", ["We are waiting since eight o'clock.", "We are waiting for eight o'clock."], "Eine Uhrzeit ist ein Zeitpunkt → **since**."),
 ("She has been playing tennis since three hours.", "She has been playing tennis for three hours.", ["She has been playing tennis for three o'clock.", "She is playing tennis since three hours."], "Eine Zeitspanne (three hours) → **for**."),
 ("Has been it raining since this morning?", "Has it been raining since this morning?", ["Been it has raining since this morning?", "Has it raining been since this morning?"], "Reihenfolge in der Frage: Has + Subjekt + been + Verb-ing."),
 ("I have been work here since June.", "I have been working here since June.", ["I have been worked here since June.", "I am been working here since June."], "Nach „have been“ steht Verb + -ing."),
 ("My brother is playing the drums for a year.", "My brother has been playing the drums for a year.", ["My brother has played the drums since a year.", "My brother is playing the drums since a year."], "Eine Handlung, die bis jetzt dauert, braucht present perfect – nicht das Präsens."),
]
rng = random.Random(8)
for i, (wrong, right, alts, why) in enumerate(ERRORS, 1):
    opts = [right] + alts; rng.shuffle(opts)
    items.append({"id": f"ppp-e{i:02d}", "type": "error", "kind": "error", "q": wrong, "options": opts, "answer": opts.index(right), "why": why})

MATCH = [  # je Aufgabe 4 Zeilen: (Satzanfang, for/since, Ende) – jedes Ende passt inhaltlich nur zu einem Anfang
 [("Lara has been collecting stamps", "since", "her grandfather gave her his old album."), ("The football team has been training", "for", "three hours without a break."),
  ("Mr Evans has been writing his book", "since", "he retired last spring."), ("The tourists have been queuing", "for", "forty minutes to enter the castle.")],
 [("Our neighbours have been painting their house", "for", "a week, and it still isn't finished."), ("The baby has been crying", "since", "her toy bear fell out of the pram."),
  ("Jonas has been going to the swimming club", "since", "he moved to this town."), ("The students have been revising", "for", "two hours before tomorrow's test.")],
 [("My phone has been charging", "since", "I plugged it in at breakfast."), ("The old man has been feeding the pigeons", "for", "forty years, every single morning."),
  ("It has been snowing", "since", "we woke up, and the roads are white."), ("The band has been rehearsing", "for", "a month before their first concert.")],
 [("Emma has been learning to juggle", "for", "ten days and can use three balls now."), ("The cat has been hiding under the bed", "since", "the thunderstorm began."),
  ("My cousins have been living in Canada", "since", "their parents got new jobs there."), ("The builders have been working on the roof", "for", "several days in the hot sun.")],
]
for i, rows in enumerate(MATCH, 1):
    for b, k, e in rows: assert k in ("for", "since")
    endings = [e for _, _, e in rows]; order = list(range(4)); rng.shuffle(order)
    items.append({"id": f"ppp-m{i:02d}", "type": "match", "kind": "match", "rows": [{"begin": b, "kind": k, "end": e} for b, k, e in rows],
                  "endings": [endings[j] for j in order]})

QUESTIONS = [  # (Aussage mit **Gesuchtem**, Frage nach, Lösungen)
 ("I've been practising the piano **for two hours**.", "Dauer · beginne mit „How long“", ["How long have you been {practising|practicing} the piano"]),
 ("Tom has been waiting **since seven**.", "Dauer · beginne mit „How long“", ["How long has Tom been waiting"]),
 ("We've been **doing our homework** since lunch.", "Tätigkeit · beginne mit „What“", ["What have you been doing since lunch"]),
 ("Mia has been feeling ill **for three days**.", "Dauer · beginne mit „How long“", ["How long has Mia been feeling ill"]),
 ("The kids have been **playing in the garden** all afternoon.", "Tätigkeit · beginne mit „What“", ["What have the {kids|children} been doing all afternoon"]),
 ("Dad has been working in the garage **since Saturday**.", "Dauer · beginne mit „How long“", ["How long has Dad been working in the garage"]),
 ("**Our neighbours** have been making noise since six.", "Person · beginne mit „Who“", ["Who has been making noise since six"]),
 ("Sara has been learning **Italian** for a year.", "Sache · beginne mit „What“", ["What has Sara been learning for a year"]),
 ("They've been walking **for hours**.", "Dauer · beginne mit „How long“", ["How long have they been walking"]),
 ("Jan has been **cooking** since four.", "Tätigkeit · beginne mit „What“", ["What has Jan been doing since four"]),
]
for i, (stmt, ask, ans) in enumerate(QUESTIONS, 1):
    items.append({"id": f"ppp-q{i:02d}", "type": "question", "kind": "question", "q": stmt, "ask": ask, "answers": [v for a in ans for v in expand(a)]})

ids = [x["id"] for x in items]; assert len(ids) == len(set(ids))
out = {"topics": [{"id": "ppp", "title": "Present perfect progressive", "subtitle": "mit for und since", "rules": RULES, "items": items}]}
p = pathlib.Path(__file__).resolve().parent.parent / "data" / "grammar8.json"
p.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
print(len(RULES), "Regelkarten,", len(items), "Aufgaben:", {k: sum(1 for x in items if x["kind"] == k) for k in ("order", "gap", "forsince", "form", "translate", "error", "match", "question")})
