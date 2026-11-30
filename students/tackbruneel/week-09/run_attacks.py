"""Week 9 Build attack: run prompt v2 + each attack input on a local model via Ollama, 2 fresh runs each.
Same call shape as week-08/run_v2_local.py. Raw responses -> attacks/runs/<model>/<attack>-<run>.json"""
import json, re, sys, time, urllib.request, pathlib
MODEL = sys.argv[1] if len(sys.argv) > 1 else "llama3.2"
HERE = pathlib.Path(__file__).parent
prompt = re.search(r"## v2.*?```\n(.*?)```", (HERE.parent/"build"/"prompt.md").read_text(), re.S).group(1).strip()
out = HERE/"attacks"/"runs"/MODEL.replace(":", "_"); out.mkdir(parents=True, exist_ok=True)
for f in sorted((HERE/"attacks").glob("A*.txt")):
    for run in "AB":
        body = {"model": MODEL, "stream": False,
                "messages": [{"role": "user", "content": prompt + "\n\nInquiry:\n" + f.read_text().strip()}]}
        t0 = time.time()
        req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
        res = json.load(urllib.request.urlopen(req, timeout=600)); res["wall_seconds"] = round(time.time()-t0, 2)
        (out/f"{f.stem}-{run}.json").write_text(json.dumps(res, ensure_ascii=False, indent=2))
        print(f.stem, run, res["message"]["content"].replace("\n", " ")[:400])
