#!/usr/bin/env python3
"""Assemble les épisodes d'un rapport en UN film continu (publication quotidienne à 19h30).

Usage : python3 outils/film.py <dossier_du_rapport> <nom_de_sortie.mp4>
Réutilise PARTS, STYLES et les réglages du build.py du dossier : mêmes coupes, mêmes
sous-titres. Entre deux épisodes, un bref brouillage remplace la coupure au noir ;
le film se termine par le noir et le carton final.
"""
import os, sys, subprocess

d = os.path.abspath(sys.argv[1]); out_name = sys.argv[2]
src = open(os.path.join(d, "build.py"), encoding="utf-8").read()
src = src[:src.rindex("\nfor p in PARTS")] if "\nimport sys\nfor p in PARTS" not in src else src[:src.rindex("\nimport sys\nfor p in PARTS")]
ns = {"__file__": os.path.join(d, "build.py")}
exec(src, ns)
PARTS, W, H, FPS, WORK, CLIPS = ns["PARTS"], ns["W"], ns["H"], ns["FPS"], ns["WORK"], ns["CLIPS"]
NUM, ts, STYLES, RED, BLUE = ns["NUM"], ns["ts"], ns["STYLES"], ns["RED"], ns["BLUE"]
BLACK, CARD = ns["BLACK"], ns["CARD"]
CLASSIF = ns.get("CLASSIF", "FIN DE TRANSMISSION.")
run = ns["run"]
GL = 0.25  # brouillage de transition entre épisodes

pieces, subs, tags, t0 = [], [], [], 0.0
for i, p in enumerate(PARTS):
    segs = p["segs"]; dur = sum(b - a for a, b in segs)
    def to_out(t, segs=segs):
        acc = 0.0
        for a, b in segs:
            if t < a: return acc
            if t <= b: return acc + t - a
            acc += b - a
        return acc
    fc = []
    for k, (a, b) in enumerate(segs):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{k}];"
                  f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.05:.2f}:d=0.05[a{k}]")
    fc.append("".join(f"[v{k}][a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[cv][ca]")
    gl = [(to_out(b) - 0.08, to_out(b) + 0.10) for a, b in segs[:-1]]
    if i < len(PARTS) - 1:
        gl.append((dur - GL, dur + 1))
    vf = f"scale=-2:{H}:flags=lanczos,crop={W}:{H},fps={FPS},setsar=1"
    for b0, b1, x, y, w, h in p.get("blur", []):
        vf += f",delogo=x={x}:y={y}:w={w}:h={h}:enable='between(t,{b0},{b1})'"
    for g0, g1 in gl:
        g = f"enable='between(t,{g0:.2f},{g1:.2f})'"
        vf += f",noise=alls=80:allf=t+u:{g},rgbashift=rh=18:bh=-18:gv=6:{g},eq=contrast=1.4:{g}"
    fc.append(f"[cv]{vf},format=yuv420p[vo];[ca]aresample=48000,aformat=channel_layouts=stereo[ao]")
    f = os.path.join(WORK, f"film_p{p['n']}.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(CLIPS, p["clip"]), "-filter_complex", ";".join(fc),
         "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", "-crf", "16", "-c:a", "aac", "-b:a", "256k", f])
    pieces.append(f)
    for s, e, txt in p["subs"]:
        a, b = to_out(s), min(to_out(e), dur)
        if b > a: subs.append((t0 + a, t0 + b, txt))
    for s, e, txt in p.get("tags", []):  # étiquettes incrustées (montage)
        a, b = to_out(s), min(to_out(e), dur)
        if b > a: tags.append((t0 + a, t0 + b, txt))
    t0 += dur

# noir + carton final
tdur = BLACK + CARD
tail = os.path.join(WORK, "film_tail.mp4")
aud = (f"sine=f=1320:d=0.09,volume=0.35,apad=pad_dur=0.06[a];sine=f=1760:d=0.14,volume=0.30[b];"
       f"[a][b]concat=v=0:a=1,adelay={int(BLACK * 1000)}|{int(BLACK * 1000)},aformat=channel_layouts=stereo,apad=whole_dur={tdur}")
run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={tdur}",
     "-filter_complex", aud, "-t", str(tdur), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", tail])
pieces.append(tail)
joined = os.path.join(WORK, "film_joined.mp4")
inp = sum([["-i", x] for x in pieces], [])
run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex",
     "".join(f"[{k}:v][{k}:a]" for k in range(len(pieces))) + f"concat=n={len(pieces)}:v=1:a=1[v][a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", joined])

ev = list(STYLES)
ev.append(f"Dialogue: 1,{ts(0)},{ts(t0)},Hud,,0,0,0,,{{\\fad(150,150)}}{RED}●{BLUE}  RAPPORT {NUM}")
hook = PARTS[0].get("hook")
if hook:
    ev.append(f"Dialogue: 2,{ts(0)},{ts(1.6)},Hook,,0,0,0,,{{\\fad(0,200)\\pos({W // 2},{int(H * 0.30)})}}{RED}●{{\\c&HFFFFFF&}} {hook}")
for a, b, txt in tags:
    ev.append(f"Dialogue: 3,{ts(a)},{ts(b)},Big,,0,0,0,,{{\\fad(150,150)\\pos({W // 2},{int(H * 0.46)})\\bord6\\fs52}}{txt}")
for a, b, txt in subs:
    ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{{\\fad(60,100)}}{txt}")
c = t0 + BLACK
ev.append(f"Dialogue: 0,{ts(c)},{ts(c + CARD)},Big,,0,0,0,,{{\\fad(120,0)\\pos({W // 2},{H // 2 - 70})}}RAPPORT D'OBSERVATION N° {NUM}")
ev.append(f"Dialogue: 0,{ts(c + 0.25)},{ts(c + CARD)},Small,,0,0,0,,{{\\fad(120,0)\\pos({W // 2},{H // 2 + 10})}}{CLASSIF}")
ass = os.path.join(WORK, "film.ass")
open(ass, "w", encoding="utf-8").write("\n".join(ev) + "\n")
sig = ("sine=f=880:d=0.07,volume=0.25,apad=pad_dur=0.05[s1];sine=f=880:d=0.07,volume=0.25[s2];"
       "[s1][s2]concat=v=0:a=1,adelay=120|120,aformat=channel_layouts=stereo[sig];"
       "[0:a][sig]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
out = os.path.join(d, out_name)
run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-filter_complex", f"[0:v]ass={ass}[vout];" + sig,
     "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-profile:v", "high",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", out])
print(f"OK -> {out} ({t0 + tdur:.1f} s)")
