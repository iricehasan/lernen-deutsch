"""Build words.json for Wortreise from the Goethe A1–B1 list in anki/ (entries + English translations)."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "anki"))
import build_deck as b
d = json.load(open(b.ENTRIES)); tr = b.load_translations()
out = []
for e in d:
    if e.get("regional"): continue
    en = tr.get(e["id"]);
    if not en or en.strip() in ("X", "-", "?"): continue
    a = b.analyse(e["raw"]); w = a["word"]
    if not w or len(w) < 2 or " / " in w or len(w) > 40 or w.endswith("-"): continue
    rec = {"w": w, "l": e["level"], "e": en}
    if a["gender"] and w.startswith(a["gender"]+" "):
        rec["g"] = a["gender"]; rec["n"] = w[len(a["gender"])+1:]
        if a["info"].startswith("Plural: die "): rec["p"] = a["info"][12:]
    m = re.search(r"\b(hat|ist) (sich )?(\S+)$", a["info"])
    both = re.search(r"(hat|ist)\s*/\s*(hat|ist)|hat \S+/ist|ist \S+/hat", e["raw"])
    if m and "," in a["info"] and not both:
        rec["aux"] = m.group(1); rec["pp"] = m.group(3)
    lemma = e["lemma"].lower()[:5]
    exs = [x for x in e["examples"] if 15 < len(x) < 90]
    exs.sort(key=lambda x: (lemma not in x.lower(), len(x)))
    if exs: rec["x"] = exs[0]
    out.append(rec)
json.dump(out, open(os.path.join(HERE, "words.json"), "w"), ensure_ascii=False, separators=(",",":"))
import collections
print(len(out), collections.Counter(r["l"] for r in out), sum("g" in r for r in out), sum("aux" in r for r in out), sum("p" in r for r in out))
print(out[5], out[200], out[1000], sep="\n")
