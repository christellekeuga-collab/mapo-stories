#!/usr/bin/env python3
"""Montage — Rapport d'observation n° 004, « Le prix du silence ».

Mini-série en 4 épisodes courts, publiés le même jour (12h30, 15h, 18h30, 21h).
Format (décision du 5 déc., d'après les statistiques TikTok du 001) :
épisode ≤ 18 s, accroche à l'image dès la première image, voix dès le début.
Chaque épisode : un clip Canva (H3 Max) recadré en 1080x1920, sous-titres,
bandeau « RAPPORT 004 · X/4 », puis :
  - parties 1 à 3 : coupure nette au milieu de la phrase (brouillage, noir, silence), sans texte ;
  - partie 4 : noir et carton final.
"""
import os, subprocess

NUM = "004"
TOTAL = 4
CLASSIF = "LIEN NON ÉTABLI."
HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
WORK = os.path.join(HERE, "work")
os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1080, 1920, 30

# segs : portions du clip conservées (secondes, temps du clip). Sous-titres en temps du clip.
PARTS = [
    dict(n=1, clip="clip1.mp4", segs=[(0.0, 12.15), (13.30, 14.75)], hook="PAROLE INTERROMPUE",
         out=f"observatoire-{NUM}-le-prix-du-silence-1-sur-4.mp4", next=True,
         subs=[(0.00, 1.30, "Anomalie détectée."),
               (1.70, 2.75, "Ils sont réunis."),
               (3.30, 4.30, "Ils s'embrassent."),
               (4.80, 6.10, "Ils échangent des cadeaux."),
               (7.15, 9.15, "Puis l'un d'eux\\Ncommence une phrase :"),
               (10.00, 12.15, "{\\i1}« Il faudrait peut-être\\Nqu'on parle de… »{\\i0}"),
               (13.35, 14.75, "Une voix l'arrête :")]),
    dict(n=2, clip="clip2.mp4", segs=[(0.0, 13.45), (14.35, 15.08)],
         out=f"observatoire-{NUM}-le-prix-du-silence-2-sur-4.mp4", next=True,
         subs=[(0.00, 1.30, "{\\i1}« Pas aujourd'hui.{\\i0}"),
               (1.75, 3.30, "{\\i1}On est là pour passer\\Nun bon moment. »{\\i0}"),
               (3.85, 5.30, "Un regard se détourne."),
               (6.00, 7.90, "Quelqu'un monte le son\\Nde la télévision."),
               (8.60, 10.50, "Certains sujets\\Nsemblent interdits."),
               (11.15, 13.45, "J'ai d'abord cru qu'ils avaient\\Noublié leurs différends."),
               (14.40, 15.08, "Mais…")]),
    dict(n=3, clip="clip3.mp4", segs=[(0.0, 13.35), (14.08, 15.08)],
         out=f"observatoire-{NUM}-le-prix-du-silence-3-sur-4.mp4", next=True,
         subs=[(0.00, 1.50, "… les gestes disaient le contraire."),
               (2.10, 3.60, "Un cadeau tendu sans un regard."),
               (4.45, 6.00, "Un sourire de circonstance."),
               (6.65, 9.85, "Une question sur la météo,\\Npour ne rien demander d'autre."),
               (10.70, 11.80, "Ils partagent une table."),
               (12.40, 13.35, "Pas leurs pensées."),
               (14.10, 15.08, "Et pourtant…")]),
    dict(n=4, clip="clip4.mp4", segs=[(0.0, 15.08)],
         out=f"observatoire-{NUM}-le-prix-du-silence-4-sur-4.mp4", next=None,
         subs=[(0.00, 2.70, "… pourtant, une main s'est posée\\Nsur une épaule."),
               (3.50, 6.40, "Quelqu'un a débarrassé avec l'autre,\\Nsans un mot."),
               (7.15, 8.95, "Le silence n'est pas\\Nl'absence d'amour."),
               (9.65, 10.90, "Mais il a un prix."),
               (11.70, 14.60, "Quelle phrase gardez-vous\\Npour un autre jour ?")]),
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
