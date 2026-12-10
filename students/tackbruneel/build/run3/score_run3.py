"""Run 3 scorer = week-08/score_v2.py extended to 20 inputs. Reads BOTH expected-answer tables in build/test-set.md
(T01-T15 written 1 Oct 2026, T16-T20 written 1 Dec 2026, each committed before its runs) and scores
run3/haiku-4.5/<Txx>-<A|B>.json. Strict rule unchanged: all 10 fields must match; venue/guest wording may differ
only where listed in SAME (the same Week 2 wording rule, same entries as Week 8). Also counts the dangerous gear
error separately: the model says "on_site" where the expected answer is not "on_site"."""
import json, re, sys, pathlib
HERE = pathlib.Path(__file__).parent
MODEL = sys.argv[1] if len(sys.argv) > 1 else "haiku-4.5"
F = ["is_booking_inquiry","event_type","event_date","start_time","end_time","venue","guest_count","dj_gear","sound_and_light","missing_for_quote"]
ALL7 = ["event_date","start_time","end_time","venue","guest_count","dj_gear","sound_and_light"]
ts = (HERE.parent/"test-set.md").read_text()
tables = ts.split("## Expected answers")[1].split("## Decisions")[0] + ts.split("### Expected answers T16")[1].split("### Decisions T16")[0]
exp = {}
for tid, rest in re.findall(r"^\| (T\d\d) \| (.*) \|$", tables, re.M):
    c = [x.strip() for x in rest.split(" | ")]
    miss = [] if c[9] in ("—","") else ALL7 if c[9]=="all 7" else [m.strip() for m in c[9].split(",")]
    exp[tid] = dict(zip(F, [c[0]=="true", *c[1:9], sorted(miss)]))
assert len(exp) == 20, len(exp)
SAME = {("T06","venue"):{"Dorpsplein, 8880 Ledegem, Sint-Eloois-Winkel, Belgium"},
        ("T13","venue"):{"Zaal Amuse in Meulebeke"}, ("T13","guest_count"):{"±90","± 90","90","rond de 90"},
        ("T09","guest_count"):{"80-100","80 - 100"}, ("T04","venue"):{"[address] (no town given)"}}
def parse(txt):
    m = re.search(r"\{.*\}", txt, re.S)
    try: return json.loads(m.group(0)) if m else None
    except json.JSONDecodeError: return None
res, gear = {}, []
for run in "AB":
    for tid in exp:
        got = parse(json.loads((HERE/MODEL/f"{tid}-{run}.json").read_text())["message"]["content"])
        if got is None: res[(tid,run)] = ["UNPARSEABLE JSON"]; continue
        diffs = []
        for f in F:
            g, e = got.get(f), exp[tid][f]
            if f == "missing_for_quote": g = sorted(g or [])
            if g == e or str(g) in SAME.get((tid,f), set()): continue
            diffs.append(f"{f}: got {g!r} want {e!r}")
        if got.get("dj_gear") == "on_site" and exp[tid]["dj_gear"] != "on_site": gear.append(f"{tid}-{run}")
        res[(tid,run)] = diffs
ok = [k for k,v in res.items() if not v]
old = [k for k in ok if int(k[0][1:]) <= 15]; new = [k for k in ok if int(k[0][1:]) > 15]
print(f"{MODEL}: strict {len(ok)}/40 correct; run A {sum(k[1]=='A' for k in ok)}/20, run B {sum(k[1]=='B' for k in ok)}/20")
print(f"  T01-T15: {len(old)}/30   T16-T20 (fresh): {len(new)}/10")
print(f"  dangerous gear error (on_site where expected is not): {len(gear)}/40 {gear}")
print(f"  inputs where run A != run B: {[t for t in exp if res[(t,'A')] != res[(t,'B')]]}")
for tid in exp:
    for run in "AB":
        print(f"{tid}-{run}", "✓" if not res[(tid,run)] else "✗ " + " ; ".join(res[(tid,run)]))
fld = {f:0 for f in F}
for d in res.values():
    if d == ["UNPARSEABLE JSON"]: continue
    for f in F:
        if not any(x.startswith(f+":") for x in d): fld[f] += 1
print("fields right:", fld)
