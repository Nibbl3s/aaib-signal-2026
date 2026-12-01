"""Build Run 3, step 4 — ONE real API call to measure what prompt v2 costs.

Run:  python3 students/tackbruneel/build/run3/api_call_v2.py
Asks for my Google AI Studio key (hidden input, never saved or printed) and sends prompt v2 + test input
T09 (the same input measured with prompt v1 in Week 6: 949 tokens in / 157 out) to the same model as Week 6.
Saves the raw response, with Google's own usageMetadata, to run3/api/v2-T09.json.
"""
import getpass, json, os, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://generativelanguage.googleapis.com/v1beta"
MODEL = os.environ.get("MODEL", "gemini-3.1-flash-lite")
text = open(os.path.join(HERE, "inputs", "T09.txt")).read()
key = getpass.getpass("Google AI Studio API key (hidden): ").strip().strip('"\'')
body = {"contents": [{"role": "user", "parts": [{"text": text}]}]}
for attempt in range(4):
    req = urllib.request.Request(f"{BASE}/models/{MODEL}:generateContent", method="POST",
                                 data=json.dumps(body).encode(),
                                 headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            resp = json.load(r); secs = round(time.time() - t0, 2); break
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode()[:300]}")
        if e.code not in (429, 500, 503) or attempt == 3: sys.exit(1)
        time.sleep(15 * (attempt + 1))
os.makedirs(os.path.join(HERE, "api"), exist_ok=True)
out = {"requested_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "model": MODEL,
       "prompt": "v2", "input": "T09", "latency_s": secs, "response": resp}
json.dump(out, open(os.path.join(HERE, "api", "v2-T09.json"), "w"), indent=2, ensure_ascii=False)
print("saved api/v2-T09.json; usage:", resp.get("usageMetadata"))
