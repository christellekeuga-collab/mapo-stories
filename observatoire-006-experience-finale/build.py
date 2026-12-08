#!/usr/bin/env python3
"""Montage — Rapport d'observation n° 006, « L'expérience finale ».

Six épisodes de 15 s (clips Canva H3 Max, recadrés en 1080x1920), publiés en film complet.
Chaque épisode : sous-titres (texte exact des dialogues), bandeau « RAPPORT 006 · X/6 ».
Parties 1 à 5 : coupure nette (brouillage, noir, silence). Partie 6 : noir et carton final.
Les textes des étiquettes sont incrustés ici, jamais générés dans l'image.
"""
import os, subprocess

NUM = "006"
TOTAL = 6
CLASSIF = "L'EXPÉRIENCE FINALE\\NDOSSIER : TOUJOURS OUVERT."
HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
WORK = os.path.join(HERE, "work")
os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1080, 1920, 30

# segs : portions du clip conservées (secondes, temps du clip). Sous-titres en temps du clip.
PARTS = [
    dict(n=1, clip="clip1.mp4", segs=[(0.0, 14.5)], hook="L'EXPÉRIENCE FINALE",
         out=f"observatoire-{NUM}-experience-finale-1-sur-6.mp4", next=True,
         subs=[(0.00, 2.60, "Une écharpe, nouée à un banc."),
               (4.10, 6.60, "Aucun nom. Aucun témoin."),
               (8.60, 10.95, "J'ai voulu savoir ce que fait\\Nun humain"),
               (10.98, 13.80, "quand aucun regard ne peut\\Nle récompenser.")]),
    dict(n=2, clip="clip2.mp4", segs=[(0.0, 14.5)],
         out=f"observatoire-{NUM}-experience-finale-2-sur-6.mp4", next=True,
         tags=[(0.40, 3.90, "« Pour vous,\\Nsi vous avez froid. »")],
         subs=[(0.00, 2.40, "Le message ne demandait\\Nrien en retour."),
               (4.80, 6.20, "Elle a hésité."),
               (7.90, 10.00, "Comme si recevoir demandait\\Nune permission."),
               (11.30, 14.40, "Elle a souri.\\NPour personne.")]),
    dict(n=3, clip="clip3.mp4", segs=[(0.0, 14.5)],
         out=f"observatoire-{NUM}-experience-finale-3-sur-6.mp4", next=True,
         blur=[(0, 4.0, 141, 401, 235, 408)],
         subs=[(0.00, 2.40, "Le lendemain,\\Nje l'ai retrouvée."),
               (3.90, 5.80, "Elle n'a jamais su\\Nqui l'avait aidée."),
               (8.30, 10.40, "Elle a pourtant\\Ntransmis le geste."),
               (12.60, 14.20, "Sans attendre de réponse.")]),
    dict(n=4, clip="clip4.mp4", segs=[(0.0, 14.5)],
         out=f"observatoire-{NUM}-experience-finale-4-sur-6.mp4", next=True,
         subs=[(0.00, 3.40, "Mes rapports cherchaient ce que\\Nles humains attendent en échange."),
               (5.00, 7.20, "Cette expérience ne se mesure pas."),
               (9.90, 13.00, "Certains gestes n'ont pas besoin\\Nd'être vus pour exister.")]),
    dict(n=5, clip="clip5.mp4", segs=[(0.0, 14.5)],
         out=f"observatoire-{NUM}-experience-finale-5-sur-6.mp4", next=True,
         subs=[(0.00, 4.00, "J'ai commencé cette étude\\Nen pensant observer les humains."),
               (5.50, 8.20, "Mais vous avez regardé\\Nchacun de mes rapports."),
               (9.70, 14.50, "Vous avez comparé, jugé, reconnu.")]),
    dict(n=6, clip="clip6.mp4", segs=[(0.0, 14.2)],
         out=f"observatoire-{NUM}-experience-finale-6-sur-6.mp4", next=None,
         subs=[(0.00, 3.30, "Je pensais être extérieur\\Nà cette expérience."),
               (6.40, 9.10, "Je commence à douter\\Nde cette hypothèse.")]),
]

CUT = 0.5     # coupure nette : noir et silence, sans texte
GLITCH = 0.4  # brouillage avant la coupure
BLACK = 0.4   # noir avant le carton final
CARD = 1.8    # carton final


def run(cmd):
    print("+", " ".join(cmd[:6]), "…")
    subprocess.run(cmd, check=True)


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


STYLES = [
    "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}",
    "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
    "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
    "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: Sub,Inter SemiBold,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,3.2,1.5,2,90,90,520,1",
    "Style: Hud,JetBrains Mono Medium,36,&H00F2D9B8,&H00F2D9B8,&H00000000,&H00000000,0,0,0,0,100,100,8,0,1,1.6,0,8,60,60,190,1",
    "Style: Big,JetBrains Mono Medium,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,60,60,0,1",
    "Style: Hook,JetBrains Mono Medium,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H50000000,0,0,0,0,100,100,6,0,3,18,0,5,60,60,0,1",
    "Style: Small,JetBrains Mono Light,38,&H00D9C9B0,&H00D9C9B0,&H00000000,&H00000000,0,0,0,0,100,100,8,0,1,0,0,5,60,60,0,1",
    "", "[Events]",
    "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
RED, BLUE = "{\\c&H3C3CFF&}", "{\\c&HF2D9B8&}"


def build(p):
    n, segs = p["n"], p["segs"]
    dur = sum(b - a for a, b in segs)

    def to_out(t):  # temps du clip -> temps de l'épisode
        acc = 0.0
        for a, b in segs:
            if t < a:
                return acc
            if t <= b:
                return acc + t - a
            acc += b - a
        return acc

    # 1) clip : coupes, recadrage, brouillage aux raccords et en fin (parties 1 à 3)
    src = os.path.join(CLIPS, p["clip"])
    fc = []
    for k, (a, b) in enumerate(segs):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{k}];"
                  f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.05:.2f}:d=0.05[a{k}]")
    fc.append("".join(f"[v{k}][a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[cv][ca]")
    glitches = [(to_out(b) - 0.08, to_out(b) + 0.10) for a, b in segs[:-1]]
    if p["next"]:
        glitches.append((dur - GLITCH, dur + 1))
    vf = f"scale=-2:{H}:flags=lanczos,crop={W}:{H},fps={FPS},setsar=1"
    for b0, b1, x, y, w, h in p.get("blur", []):  # masque logos ou enseignes reconnaissables
        vf += f",delogo=x={x}:y={y}:w={w}:h={h}:enable='between(t,{b0},{b1})'"
    for g0, g1 in glitches:
        g = f"enable='between(t,{g0:.2f},{g1:.2f})'"
        vf += f",noise=alls=80:allf=t+u:{g},rgbashift=rh=18:bh=-18:gv=6:{g},eq=contrast=1.4:{g}"
    fc.append(f"[cv]{vf},format=yuv420p[vo];[ca]aresample=48000,aformat=channel_layouts=stereo[ao]")
    clip = os.path.join(WORK, f"p{n}_clip.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(fc),
         "-map", "[vo]", "-map", "[ao]",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "aac", "-b:a", "256k", clip])

    # 2) fin : écran de coupure (parties 1-2) ou noir + carton (partie 3)
    tail = os.path.join(WORK, f"p{n}_tail.mp4")
    if p["next"]:
        tdur = CUT
        aud = f"anullsrc=r=48000:cl=stereo,atrim=0:{tdur}"
    else:
        tdur = BLACK + CARD
        aud = (f"sine=f=1320:d=0.09,volume=0.35,apad=pad_dur=0.06[a];sine=f=1760:d=0.14,volume=0.30[b];"
               f"[a][b]concat=v=0:a=1,adelay={int(BLACK * 1000)}|{int(BLACK * 1000)},"
               f"aformat=channel_layouts=stereo,apad=whole_dur={tdur}")
    run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={tdur}",
         "-filter_complex", aud, "-t", str(tdur),
         "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", tail])

    joined = os.path.join(WORK, f"p{n}_joined.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-i", tail, "-filter_complex",
         "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "256k", "-ar", "48000", joined])

    # 3) incrustations
    ev = list(STYLES)
    ev.append(f"Dialogue: 1,{ts(0)},{ts(dur)},Hud,,0,0,0,,{{\\fad(150,150)}}{RED}●{BLUE}  RAPPORT {NUM} · {n}/{TOTAL}")
    if p.get("hook"):  # accroche visible dès la première image
        ev.append(f"Dialogue: 2,{ts(0)},{ts(1.6)},Hook,,0,0,0,,{{\\fad(0,200)\\pos({W // 2},{int(H * 0.30)})}}{RED}●{{\\c&HFFFFFF&}} {p['hook']}")
    for s, e, txt in p["subs"]:
        a, b = to_out(s), min(to_out(e), dur)
        if b > a:
            ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{{\\fad(60,100)}}{txt}")
    for s, e, txt in p.get("tags", []):
        a, b = to_out(s), min(to_out(e), dur)
        if b > a:
            ev.append(f"Dialogue: 3,{ts(a)},{ts(b)},Big,,0,0,0,,{{\\fad(150,150)\\pos({W // 2},{int(H * 0.46)})\\bord6\\fs52}}{txt}")
    t0 = dur
    if not p["next"]:
        c = t0 + BLACK
        ev.append(f"Dialogue: 0,{ts(c)},{ts(c + CARD)},Big,,0,0,0,,{{\\fad(120,0)\\pos({W // 2},{H // 2 - 70})}}"
                  f"RAPPORT D'OBSERVATION N° {NUM}")
        ev.append(f"Dialogue: 0,{ts(c + 0.25)},{ts(c + CARD)},Small,,0,0,0,,{{\\fad(120,0)\\pos({W // 2},{H // 2 + 10})}}"
                  + CLASSIF)
    ass = os.path.join(WORK, f"p{n}.ass")
    open(ass, "w", encoding="utf-8").write("\n".join(ev) + "\n")

    # 4) passe finale : signal de détection au départ, normalisation sonore
    sig = ("sine=f=880:d=0.07,volume=0.25,apad=pad_dur=0.05[s1];sine=f=880:d=0.07,volume=0.25[s2];"
           "[s1][s2]concat=v=0:a=1,adelay=120|120,aformat=channel_layouts=stereo[sig];"
           "[0:a][sig]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    out = os.path.join(HERE, p["out"])
    run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-filter_complex", f"[0:v]ass={ass}[vout];" + sig,
         "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "slow", "-crf", "20",
         "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-movflags", "+faststart", out])
    print(f"OK -> {out}  ({dur + tdur:.1f} s)")


import sys
for p in PARTS:
    if len(sys.argv) < 2 or str(p["n"]) in sys.argv[1:]:
        build(p)
