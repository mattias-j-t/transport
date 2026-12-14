import json, re, collections
def rows(path):
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    return [l.split(";") for l in lines[1:] if l.strip()]

stops = []
prev = {}
for r in rows("stops.txt"):
    r += [""] * (10 - len(r))
    r[0] = r[0].split(":")[-1]
    d = dict(zip(["id","siri","lat","lng","near","name","info","street","area","city"], r))
    for k in ("name","street","area","city"):
        if d[k] == "": d[k] = prev.get(k, "")
    prev = d
    stops.append(d)

stop_id_re = re.compile(r"^[a-z]?\w+-\d$")
serving = collections.defaultdict(set)
cur = {}
for r in rows("routes.txt"):
    if len(r) < 14 or not r[13] or "-" not in r[13]:
        continue
    for i, k in enumerate(["num","auth","city","mode","op"]):
        if r[i]: cur[k] = r[i]
    for sid in r[13].split(","):
        serving[sid].add((cur["mode"], cur["num"], cur["auth"]))

import os
boards = set(json.load(open("boards.json"))) if os.path.exists("boards.json") else set()
out = []
for d in stops:
    if not d["siri"]:
        continue
    lines = sorted(serving.get(d["id"], ()), key=lambda x: (x[0], len(x[1]), x[1]))
    tallinn = any(a == "Tallinna TA" for _, _, a in lines)
    out.append({
        "c": int(d["siri"]), "n": d["name"], "id": d["id"],
        "la": round(int(d["lat"]) / 1e5, 5), "lo": round(int(d["lng"]) / 1e5, 5),
        "s": d["street"] if d["street"] != "0" else "",
        "a": d["area"] if d["area"] != "0" else "",
        "l": [[m, n] for m, n, _ in lines], "t": tallinn, "b": int(d["siri"]) in boards,
    })
print(sum(o["b"] for o in out), "with board data;", len(out), "stops with code;", sum(o["t"] for o in out), "served by Tallinn city lines;",
      sum(1 for o in out if not o["l"]), "with no lines")


updated = open("stops.txt", encoding="utf-8-sig").readline().strip().split(";")[-1].split()[0]
html = open("template.html", encoding="utf-8").read()
html = html.replace("__DATA__", json.dumps(out, ensure_ascii=False, separators=(",", ":"))).replace("__UPDATED__", updated)
open("index.html", "w", encoding="utf-8").write(html)
