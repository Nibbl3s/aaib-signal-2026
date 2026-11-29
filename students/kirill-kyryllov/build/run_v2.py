"""Week 8 / Build Checkpoint 2: run prompt v1 and prompt v2 on the same test set (test-set-v2.csv),
every claim twice per prompt, through the Gemini API. Records the model version the API reports,
the usage object of every call, and the cost. Price: AI Pricing Reference, snapshot 7 Sep 2026.
The API key is read from the GEMINI_API_KEY environment variable, never stored."""
import csv, json, os, socket, sys, time, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = os.environ.get("GEMINI_API_KEY") or sys.exit("Set GEMINI_API_KEY first")
BASE = "https://generativelanguage.googleapis.com/v1beta"
MODEL = os.environ.get("MODEL", "gemini-3.1-flash-lite")
PRICE_IN, PRICE_OUT, USD_EUR = 0.25, 1.50, 0.92  # gemini-3.1-flash-lite, $ per 1M tokens
LABELS = ["Needs verification", "Safe to trust", "Insufficient context"]

def call(body):
    req = urllib.request.Request(f"{BASE}/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
    for attempt in range(12):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 11:
                print(f"  HTTP {e.code}, waiting 45 s and retrying..."); time.sleep(45); continue
            sys.exit(f"HTTP {e.code}: {e.read().decode()[:400]}")
        except (socket.timeout, TimeoutError, urllib.error.URLError) as e:
            if attempt < 11:
                print(f"  no answer from Google ({e}), waiting 20 s and retrying..."); time.sleep(20); continue
            sys.exit("Google did not answer 12 times in a row. Run the script again later: it resumes where it stopped.")

def template(fname):
    text = (HERE / fname).read_text(encoding="utf-8")
    return text[text.index("You are a fact-risk"):]

def label(reply):
    line = next((l for l in reply.splitlines() if l.lower().startswith("classification")), reply).lower()
    found = [L for L in LABELS if L.lower() in line]
    return found[0] if len(found) == 1 else "Other"

PROMPTS = {"v1": template("prompt.md"), "v2": template("prompt-v2.md")}
with open(HERE / "test-set-v2.csv", encoding="utf-8") as f:
    CLAIMS = list(csv.DictReader(f))
print(f"Model requested: {MODEL} | claims: {len(CLAIMS)} | calls planned: {len(CLAIMS) * 4}")

FIELDS = ["prompt", "claim_no", "source", "run", "expected", "got", "correct", "model_version",
          "input_tokens", "output_tokens", "thinking_tokens", "cost_usd", "reply"]
OUT = HERE / "week-08-results.csv"
rows = []
if OUT.exists():  # resume: keep every row already saved, run only what is missing
    with open(OUT, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["correct"] = r["correct"] == "True"
            for k in ("input_tokens", "output_tokens", "thinking_tokens"): r[k] = int(r[k])
            r["cost_usd"] = float(r["cost_usd"]); rows.append(r)
    print(f"Resuming: {len(rows)} calls already saved in {OUT.name}")
else:
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=FIELDS).writeheader()
done = {(r["prompt"], str(r["claim_no"]), str(r["run"])) for r in rows}
versions = {r["model_version"] for r in rows if not r["model_version"].startswith("not captured")}
for version, tmpl in PROMPTS.items():
    for c in CLAIMS:
        for run in (1, 2):
            if (version, c["id"], str(run)) in done:
                continue
            resp = call({"contents": [{"parts": [{"text": tmpl.replace("{input}", c["claim"])}]}]})
            parts = resp.get("candidates", [{}])[0].get("content", {}).get("parts", [])
            reply = "".join(p.get("text", "") for p in parts).strip()
            u = resp.get("usageMetadata", {})
            tin, tout, tthink = u.get("promptTokenCount", 0), u.get("candidatesTokenCount", 0), u.get("thoughtsTokenCount", 0)
            cost = tin / 1e6 * PRICE_IN + (tout + tthink) / 1e6 * PRICE_OUT
            mv = resp.get("modelVersion", MODEL); versions.add(mv)
            got = label(reply)
            row = dict(prompt=version, claim_no=c["id"], source=c["source"], run=run,
                       expected=c["expected"], got=got, correct=got == c["expected"],
                       model_version=mv, input_tokens=tin, output_tokens=tout,
                       thinking_tokens=tthink, cost_usd=round(cost, 8),
                       reply=reply.replace("\n", " "))
            rows.append(row)
            with open(OUT, "a", newline="", encoding="utf-8") as f:  # saved after every call
                csv.DictWriter(f, fieldnames=FIELDS).writerow(row)
            print(f"{version} #{c['id']:>2} run {run}: {got:<20} in={tin:<4} out={tout:<4} ${cost:.7f}")
            time.sleep(7)  # stay under the free-tier rate limit


print("\n===== SUMMARY =====")
print(f"Model version(s) reported by the API: {', '.join(sorted(versions))} | date: {time.strftime('%Y-%m-%d %H:%M')}")
for version in PROMPTS:
    for group, test in [("all", lambda c: True), ("own (1-15)", lambda c: c["source"] == "own"),
                        ("real AI output", lambda c: c["source"] != "own")]:
        ids = [c["id"] for c in CLAIMS if test(c)]
        by = {i: [r for r in rows if r["prompt"] == version and str(r["claim_no"]) == i] for i in ids}
        ok = sum(all(r["correct"] for r in rs) for rs in by.values())
        f6 = sum(rs[0]["got"] != rs[1]["got"] for rs in by.values())
        danger = sum(any(r["expected"] == "Needs verification" and r["got"] == "Safe to trust" for r in rs) for rs in by.values())
        print(f"{version} | {group:<15} correct on both runs: {ok}/{len(ids)} = {ok/len(ids):.1%} | F6: {f6} | dangerous misses: {danger}")
    vr = [r for r in rows if r["prompt"] == version]
    avg = sum(r["cost_usd"] for r in vr) / len(vr)
    print(f"{version} | avg input tokens {sum(r['input_tokens'] for r in vr)/len(vr):.1f} | "
          f"avg cost per call ${avg:.8f} = EUR {avg*USD_EUR:.8f}")
    wrong = [c["id"] for c in CLAIMS if not all(r["correct"] for r in rows if r["prompt"] == version and str(r["claim_no"]) == c["id"])]
    print(f"{version} | wrong claims: {wrong}")
