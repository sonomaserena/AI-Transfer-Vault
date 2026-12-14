"""A short listening reel for a person: chosen sounds back to back in one page, with a button to flag odd ones.

    python scripts/build_reel.py --audit audit.json --sample 6 --out preview/reel.html

--audit    a JSON list of {id, verdict, warnings}: every sound flagged weak, no match or with a warning goes in
--ids      sound ids to include
--sample   this many more sounds per pack, chosen at random (fixed seed)
Each sound plays for at most --clip seconds. Needs ffmpeg.
"""
from __future__ import annotations

import argparse
import base64
import json
import random
import subprocess
import tempfile
from pathlib import Path

import numpy as np

from foleykit import CATALOGUE, SR, names, render, save
from foleykit.core import edges
from foleykit.registry import packs

ROOT = Path(__file__).resolve().parent.parent
GAP = 0.35

PAGE = """<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>foleykit 빠른 청취</title>
<style>:root{--bg:#f4f1ea;--ink:#20201d;--dim:#6c6a62;--line:#ddd8cc;--accent:#b4451f}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#171715;--ink:#eeebe2;--dim:#a19e94;--line:#34332e;--accent:#e8835a}}
:root[data-theme=dark]{--bg:#171715;--ink:#eeebe2;--dim:#a19e94;--line:#34332e;--accent:#e8835a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 ui-sans-serif,system-ui,-apple-system,"Apple SD Gothic Neo",sans-serif}
main{max-width:620px;margin:0 auto;padding:48px 16px;display:grid;gap:20px}
h1{font-size:15px;margin:0;color:var(--dim);font-weight:500}#i{color:var(--dim);font-size:14px}
#n{font-size:30px;font-weight:650;margin:0;overflow-wrap:anywhere}#s{margin:0;color:var(--dim)}#w{margin:0;color:var(--accent);font-size:14px}
.b{display:flex;gap:10px;flex-wrap:wrap}button{min-height:48px;padding:0 20px;border-radius:8px;border:1px solid var(--line);background:transparent;color:var(--ink);font:inherit;cursor:pointer}
#p{background:var(--ink);color:var(--bg);border-color:var(--ink)}#f{border-color:var(--accent);color:var(--accent)}
button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
progress{width:100%;height:6px;accent-color:var(--accent)}#l{margin:0;white-space:pre-wrap;font:14px ui-monospace,Menlo,monospace;min-height:1.5em}</style></head><body><main>
<h1>재생을 누르고, 이상한 소리가 나오면 스페이스바를 누르세요.</h1>
<div><div id="i">__SECONDS__초, __COUNT__종</div><p id="n">foleykit</p><p id="s">소리마다 최대 __CLIP__초씩 이어서 재생합니다.</p><p id="w"></p></div>
<progress id="g" max="1" value="0"></progress>
<div class="b"><button id="p" type="button">재생</button><button id="f" type="button">이상해 (스페이스)</button><button id="c" type="button">목록 복사</button></div>
<pre id="l" aria-live="polite"></pre>
<audio id="a" src="data:audio/mpeg;base64,__AUDIO__"></audio></main>
<script>var C=__CUES__,a=document.getElementById('a'),p=document.getElementById('p'),l=document.getElementById('l'),F=[],cur=0;
function u(){var t=a.currentTime,k=0;for(var i=0;i<C.length;i++)if(C[i].t<=t+.02)k=i;cur=k;document.getElementById('n').textContent=C[k].name;document.getElementById('s').textContent=C[k].summary;document.getElementById('w').textContent=C[k].why;document.getElementById('i').textContent=(k+1)+' / '+C.length;document.getElementById('g').value=t/(a.duration||1)}
function m(){var n=C[cur].name;if(F.indexOf(n)<0){F.push(n);l.textContent=F.join('\\n')}}
a.ontimeupdate=u;a.onended=function(){p.textContent='다시 재생';l.textContent=F.length?F.join('\\n'):'표시한 소리 없음'};
p.onclick=function(){if(a.paused){a.play();p.textContent='일시정지'}else{a.pause();p.textContent='재생'}};
document.getElementById('f').onclick=m;document.getElementById('c').onclick=function(){navigator.clipboard&&navigator.clipboard.writeText(F.join('\\n'))};
document.addEventListener('keydown',function(e){if(e.code==='Space'&&e.target.tagName!=='BUTTON'){e.preventDefault();m()}});
</script></body></html>"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit")
    parser.add_argument("--ids", nargs="*", default=[])
    parser.add_argument("--sample", type=int, default=0)
    parser.add_argument("--clip", type=float, default=2.4)
    parser.add_argument("--out", default="preview/reel.html")
    args = parser.parse_args()
    why = {i: "" for i in args.ids}
    if args.audit:
        for row in json.loads(Path(args.audit).read_text(encoding="utf8")):
            reasons = ([f"match: {row['verdict']}"] if row["verdict"] in ("no match", "weak") else []) + row["warnings"]
            if reasons:
                why[row["id"]] = "; ".join(reasons)
    pick = random.Random(7)
    for pack in packs():
        rest = [n for n in names(pack) if n not in why]
        for n in pick.sample(rest, min(args.sample, len(rest))):
            why[n] = ""
    chosen = sorted(why)
    track, cues, at = [], [], 0.0
    for name in chosen:
        audio = render(name)
        audio = edges(audio[: int(args.clip * SR)], 0.002, 0.15 if len(audio) > args.clip * SR else 0.002)
        cues.append({"t": round(at, 3), "name": name, "summary": CATALOGUE[name].summary, "why": why[name]})
        track += [audio, np.zeros((int(GAP * SR), 2), np.float32)]
        at += len(audio) / SR + GAP
    with tempfile.TemporaryDirectory() as folder:
        wav = save(np.concatenate(track), Path(folder) / "reel.wav")
        mp3 = Path(folder) / "reel.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", mp3], check=True)
        data = base64.b64encode(mp3.read_bytes()).decode()
    out = ROOT / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    page = PAGE.replace("__AUDIO__", data).replace("__CUES__", json.dumps(cues, ensure_ascii=False))
    page = page.replace("__COUNT__", str(len(chosen))).replace("__SECONDS__", str(round(at))).replace("__CLIP__", str(args.clip))
    out.write_text(page, encoding="utf8")
    print(f"{out.relative_to(ROOT)}: {len(chosen)} sounds, {at:.0f} s")


if __name__ == "__main__":
    main()
