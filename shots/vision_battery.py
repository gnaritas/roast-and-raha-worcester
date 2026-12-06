#!/usr/bin/env python3
"""Vision battery for roast-and-raha-worcester render sweep.
Threaded OpenRouter image completions (google/gemini-3-flash-preview), scale-1 copies,
machine-parseable VERDICT line per shot. Results -> shots/vision-results.json
"""
import base64, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.request

ENV = {}
for line in open(os.path.expanduser("~/.hermes/.env")):
    line = line.strip()
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1)
        ENV[k.strip()] = v.strip().strip('"').strip("'")
KEY = ENV.get("OPENROUTER_API_KEY")
MODEL = "google/gemini-3-flash-preview"
SHOTS = "/Users/rleon/.hermes/projects/websites/sites/roast-and-raha-worcester/shots"

Q = ("This is a full-page {vp} ({w}px) screenshot of a small coffee-shop website "
     "(Roast & Raha, Worcester MA). List every visual or layout defect: misaligned "
     "columns/grids, text overflowing or clipped, uneven margins/spacing, overlapping "
     "elements, stretched or cropped images, broken nav/footer, inconsistent widths, "
     "anything visually off. Be specific — name the section and what exactly is wrong. "
     "Also flag any text oddity (stray emoji, garbled characters) in the page title, "
     "headings, or logo. Note: a blank/white box where a Google Map should be is a "
     "known headless-capture artifact — ignore it. End with exactly one final line: "
     "'VERDICT: CLEAN' or 'VERDICT: DEFECTS: <semicolon-separated list>'.")

def shot_files():
    out = []
    for f in sorted(os.listdir(SHOTS)):
        if f.endswith(".png"):
            vp = "desktop 1280" if f.endswith("_desktop.png") else "mobile 390"
            out.append((f, vp))
    return out

def one(name_vp):
    name, vp = name_vp
    path = os.path.join(SHOTS, name)
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    body = json.dumps({
        "model": MODEL,
        "max_tokens": 1400,
        "reasoning": {"effort": "low"},
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": Q.replace("{vp}", vp.split()[0]).replace("{w}", vp.split()[1])},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}}
        ]}]
    }).encode()
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",
        data=body, headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                d = json.loads(r.read())
            txt = (d["choices"][0]["message"]["content"] or "").strip()
            if not txt:
                return name, {"error": "empty content", "raw": d.get("usage")}
            m = re.search(r"VERDICT:\s*(CLEAN|DEFECTS[^\n]*)", txt)
            verdict = m.group(1) if m else "NO-VERDICT"
            return name, {"verdict": verdict, "text": txt}
        except Exception as e:
            if attempt == 2:
                return name, {"error": str(e)[:200]}
            time.sleep(3 * (attempt + 1))

def main():
    files = shot_files()
    results = {}
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = {ex.submit(one, fv): fv for fv in files}
        for fu in as_completed(futs):
            name, res = fu.result()
            results[name] = res
            v = res.get("verdict") or res.get("error")
            print(f"{name}: {v if not v.startswith('DEFECTS') else v[:160]}")
    json.dump(results, open(os.path.join(SHOTS, "vision-results.json"), "w"), indent=1)
    clean = sum(1 for r in results.values() if r.get("verdict") == "CLEAN")
    bad = {k: (r.get("verdict") or r.get("error")) for k, r in results.items() if r.get("verdict") != "CLEAN"}
    print(f"\nSUMMARY: {clean}/{len(results)} CLEAN")
    if bad:
        print("NON-CLEAN:", json.dumps(bad, indent=1)[:2000])

if __name__ == "__main__":
    main()
