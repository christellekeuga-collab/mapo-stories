#!/usr/bin/env python3
"""Montage — Rapport d'observation n° 004 : Le temps qui manque.

Mini-série en 3 épisodes courts, publiés le même jour (12h, 18h, 21h).
Chaque épisode : un clip Canva (H3 Max) recadré en 1080x1920, sous-titres,
bandeau « RAPPORT 004 · PARTIE X/3 », puis :
  - parties 1 et 2 : brouillage + écran « TRANSMISSION INTERROMPUE » et l'heure de la suite ;
  - partie 3 : noir, carton final et annonce de la prochaine anomalie.
"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
WORK = os.path.join(HERE, "work")
os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1080, 1920, 30

# segs : portions du clip conservées (secondes, temps du clip). Sous-titres en temps du clip.
PARTS = [
    dict(n=1, clip="clip1.mp4", segs=[(1.2, 13.4)],
         out="rapport-004-partie-1-sur-3.mp4", next="PARTIE 2 · 18H00",
         subs=[(1.64, 2.75, "Anomalie détectée."),
               (3.12, 6.00, "En décembre, les humains répètent\\Ntous la même phrase."),
               (6.40, 7.70, "« Je n'ai pas le temps. »"),
               (8.72, 11.00, "Alors j'ai mesuré\\Noù passait leur temps."),
               (11.55, 13.40, "Le résultat…")]),
    # partie 2 : on retire 2,2 s de silence pendant que l'Observateur se retourne
    dict(n=2, clip="clip2.mp4", segs=[(0.0, 9.7), (11.9, 14.9)],
         out="rapport-004-partie-2-sur-3.mp4", next="PARTIE 3 · 21H00",
         subs=[(0.00, 1.70, "Ils courent entre les magasins."),
               (1.96, 3.20, "Ils annulent un café."),
               (3.56, 4.70, "Ils reportent un appel."),
               (5.02, 7.50, "Puis, le soir,\\Nils font défiler des écrans."),
               (7.86, 8.50, "Une heure."),
               (8.64, 9.70, "Deux heures."),
               (12.20, 14.90, "Ce qui leur manque vraiment,\\Nc'est…")]),
    dict(n=3, clip="clip3.mp4", segs=[(0.0, 15.08)],
         out="rapport-004-partie-3-sur-3.mp4", next=None,
         subs=[(0.00, 1.20, "Ils ont du temps."),
               (1.60, 3.50, "Ils n'osent pas le donner\\Nà ce qui compte."),
               (3.88, 5.45, "Vous, en ce moment…"),
               (5.90, 7.70, "vous êtes en train\\Nde faire défiler."),
               (8.00, 11.80, "Combien de secondes faudrait-il\\Npour appeler quelqu'un qui vous attend ?")]),
]

CUT = 3.0     # écran « transmission interrompue »
GLITCH = 0.4  # brouillage avant la coupure
BLACK = 1.0   # noir avant le carton final
CARD = 3.2    # carton final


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

    # 1) clip : coupes, recadrage, brouillage aux raccords et en fin (parties 1 et 2)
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
        aud = (f"anoisesrc=d=0.22:c=white:a=0.25,highpass=f=900[nz];"
               f"sine=f=1200:d=0.12,volume=0.30,apad=pad_dur=0.10[b1];sine=f=600:d=0.30,volume=0.28[b2];"
               f"[b1][b2]concat=v=0:a=1,adelay=350|350[bp];"
               f"[nz][bp]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo,apad=whole_dur={tdur}")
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
    ev.append(f"Dialogue: 1,{ts(0)},{ts(dur)},Hud,,0,0,0,,{{\\fad(150,150)}}{RED}●{BLUE}  RAPPORT 004 · PARTIE {n}/3")
    for s, e, txt in p["subs"]:
        a, b = to_out(s), min(to_out(e), dur)
        if b > a:
            ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{{\\fad(60,100)}}{txt}")
    t0 = dur
    if p["next"]:
        ev.append(f"Dialogue: 0,{ts(t0 + 0.15)},{ts(t0 + CUT)},Big,,0,0,0,,"
                  f"{{\\fad(80,0)\\pos({W // 2},{H // 2 - 50})}}{RED}●{{\\c&HFFFFFF&}} TRANSMISSION INTERROMPUE")
        ev.append(f"Dialogue: 0,{ts(t0 + 0.7)},{ts(t0 + CUT)},Small,,0,0,0,,"
                  f"{{\\fad(120,0)\\pos({W // 2},{H // 2 + 40})}}SUITE : {p['next']}")
    else:
        c = t0 + BLACK
        ev.append(f"Dialogue: 0,{ts(c)},{ts(c + CARD)},Big,,0,0,0,,{{\\fad(120,0)\\pos({W // 2},{H // 2 - 70})}}"
                  "RAPPORT D'OBSERVATION N° 004")
        ev.append(f"Dialogue: 0,{ts(c + 0.35)},{ts(c + CARD)},Small,,0,0,0,,{{\\fad(120,0)\\pos({W // 2},{H // 2 + 10})}}"
                  "FIN DE TRANSMISSION.")
        ev.append(f"Dialogue: 0,{ts(c + 1.3)},{ts(c + CARD)},Small,,0,0,0,,{{\\fad(100,0)\\pos({W // 2},{H // 2 + 170})}}"
                  f"{RED}●{BLUE}  PROCHAINE ANOMALIE DÉTECTÉE.")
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


for p in PARTS:
    build(p)
