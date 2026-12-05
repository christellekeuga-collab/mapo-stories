#!/usr/bin/env python3
"""Montage — « Le temps qui manque », publié comme Rapport d'observation n° 003
(fabriqué sous le n° 004 ; le 003 « Valeurs à géométrie variable » n'est pas publié).

Mini-série en 3 épisodes courts, publiés le même jour.
Format (décision du 5 déc., d'après les statistiques TikTok du 001) :
épisode ≤ 18 s, accroche à l'image dès la première image, voix dès le début.
Chaque épisode : un clip Canva (H3 Max) recadré en 1080x1920, sous-titres,
bandeau « RAPPORT 003 · X/3 », puis :
  - parties 1 et 2 : coupure nette au milieu de la phrase (brouillage, noir, silence), sans texte ;
  - partie 3 : noir et carton final.
"""
import os, subprocess

NUM = "003"  # numéro public
HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
WORK = os.path.join(HERE, "work")
os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1080, 1920, 30

# segs : portions du clip conservées (secondes, temps du clip). Sous-titres en temps du clip.
PARTS = [
    dict(n=1, clip="clip1.mp4", segs=[(1.5, 13.4)], hook="ANOMALIE DÉTECTÉE",
         out=f"observatoire-{NUM}-le-temps-qui-manque-1-sur-3.mp4", next=True,
         subs=[               (3.12, 6.00, "En décembre, les humains répètent\\Ntous la même phrase."),
               (6.40, 7.70, "« Je n'ai pas le temps. »"),
               (8.72, 11.00, "Alors j'ai mesuré\\Noù passait leur temps."),
               (11.55, 13.40, "Le résultat…")]),
    # partie 2 : reprend « Le résultat… » ; on retire 0,7 s de silence avant la dernière phrase
    dict(n=2, clip="clip2.mp4", segs=[(0.0, 10.8), (11.5, 14.3)],
         out=f"observatoire-{NUM}-le-temps-qui-manque-2-sur-3.mp4", next=True,
         subs=[(0.00, 0.85, "Résultat :"),
               (0.92, 2.25, "ils courent entre les magasins."),
               (2.40, 3.70, "Ils annulent un café."),
               (4.12, 5.30, "Ils reportent un appel."),
               (5.56, 8.40, "Puis, le soir,\\Nils font défiler des écrans."),
               (8.86, 9.60, "Une heure."),
               (9.84, 10.80, "Deux heures."),
               (11.60, 14.30, "Ce qui leur manque vraiment,\\Nc'est…")]),
    # partie 3 : finit la phrase coupée à la fin de la partie 2
    dict(n=3, clip="clip3.mp4", segs=[(0.0, 15.08)],
         out=f"observatoire-{NUM}-le-temps-qui-manque-3-sur-3.mp4", next=None,
         subs=[(0.00, 0.90, "… le courage."),
               (1.18, 4.00, "Le courage de donner leur temps\\Nà ce qui compte."),
               (4.38, 5.90, "Vous, en ce moment…"),
               (6.20, 7.90, "vous êtes en train\\Nde faire défiler."),
               (8.76, 12.90, "Combien de secondes faudrait-il\\Npour appeler quelqu'un qui vous attend ?")]),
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
    ev.append(f"Dialogue: 1,{ts(0)},{ts(dur)},Hud,,0,0,0,,{{\\fad(150,150)}}{RED}●{BLUE}  RAPPORT {NUM} · {n}/3")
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
                  "FIN DE TRANSMISSION.")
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
