#!/usr/bin/env python3
"""Montage final — Rapport d'observation n° 002 : L'obligation d'être heureux.

Assemble les 7 clips Canva (H3 Max), recadre en 1080x1920, ajoute
sous-titres, éléments graphiques (SIGNAL DÉTECTÉ, ANALYSE EN COURS),
noir final, carton de fin et signaux électroniques.
"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
WORK = os.path.join(HERE, "work")
OUT = os.path.join(HERE, "rapport-002-obligation-d-etre-heureux.mp4")
os.makedirs(WORK, exist_ok=True)

W, H, FPS = 1080, 1920, 30

# (fichier, durée conservée en secondes) — on coupe les fins silencieuses
CUTS = [("clip1.mp4", 12.5), ("clip2.mp4", 13.0), ("clip3.mp4", 14.0),
        ("clip4.mp4", 13.5), ("clip5.mp4", 12.5), ("clip6.mp4", 14.0),
        ("clip7.mp4", 15.08)]
BLACK = 1.5   # silence, écran noir
CARD = 2.5    # carton final

# Sous-titres : (clip, début, fin, texte) — minutage relevé sur la voix
SUBS = [
    (1, 0.00, 2.00, "Nouvelle anomalie détectée."),
    (1, 2.82, 5.68, "Pendant les fêtes,\\Nles visages changent."),
    (1, 6.36, 7.90, "Les sourires se multiplient."),
    (1, 8.60, 9.60, "Partout."),
    (1, 10.04, 11.2, "En même temps."),
    (2, 0.00, 1.90, "J'ai observé leurs écrans."),
    (2, 2.56, 4.40, "Des tables parfaites."),
    (2, 4.58, 6.10, "Des familles parfaites."),
    (2, 6.20, 7.40, "Des sourires parfaits."),
    (2, 7.68, 10.20, "Ils se photographient.\\NIls publient."),
    (2, 10.34, 12.2, "Puis ils vérifient qui a regardé."),
    (3, 0.00, 3.96, "J'en ai conclu que cette période\\Nrendait les humains heureux."),
    (3, 4.60, 8.70, "Alors j'ai regardé ce qui se passait\\Njuste après la photo."),
    (4, 0.00, 2.70, "Le sourire disparaît\\Ndès que l'écran s'éteint."),
    (4, 4.08, 6.50, "Certains sont seuls\\Nderrière leur photo de groupe."),
    (4, 7.10, 11.1, "D'autres cachent un deuil,\\Nune fatigue, une dispute."),
    (5, 0.00, 3.10, "Pendant les fêtes,\\Nla tristesse semble interdite."),
    (5, 3.40, 5.70, "J'avais donc mal interprété\\Nleurs sourires."),
    (5, 6.42, 8.40, "Leur bonheur\\Nn'est pas toujours ressenti."),
    (5, 9.14, 11.0, "Il est parfois exigé."),
    (6, 0.00, 3.40, "Et pourtant,\\Nj'ai vu des moments vrais."),
    (6, 3.76, 5.90, "Rarement photographiés."),
    (6, 8.00, 9.80, "Mais une question demeure."),
    (6, 10.86, 13.2, "Pour qui sourient-ils ?"),
    (7, 0.00, 2.50, "Si personne ne pouvait\\Nvoir vos fêtes…"),
    (7, 3.14, 5.90, "Si aucune photo ne restait…"),
    (7, 7.94, 11.4, "Vous autoriseriez-vous\\Nà ne pas être heureux ?"),
]

# Éléments graphiques d'interface : (clip, début, fin, texte)
HUD = [
    (1, 0.15, 3.0, "SIGNAL DÉTECTÉ"),
    (2, 0.20, 3.0, "ANALYSE EN COURS"),
    (3, 0.20, 4.6, "HYPOTHÈSE EN COURS"),
    (5, 3.40, 8.0, "RÉVISION DE L'HYPOTHÈSE"),
]


def run(cmd):
    print("+", " ".join(cmd[:6]), "…")
    subprocess.run(cmd, check=True)


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


# 1) Normaliser chaque clip : coupe, recadrage 1080x1920, 30 i/s, audio 48 kHz
offsets, t = [], 0.0
parts = []
for i, (name, dur) in enumerate(CUTS, 1):
    offsets.append(t)
    out = os.path.join(WORK, f"p{i}.mp4")
    afade_out = max(dur - 0.08, 0)
    run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(CLIPS, name), "-t", str(dur),
         "-vf", f"scale=-2:{H}:flags=lanczos,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p",
         "-af", f"aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={afade_out}:d=0.08",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "aac", "-b:a", "256k", out])
    parts.append(out)
    t += dur
end_of_film = t

# 2) Noir silencieux + carton final avec signal de fin de transmission
black = os.path.join(WORK, "p8.mp4")
run(["ffmpeg", "-v", "error", "-y",
     "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={BLACK}",
     "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={BLACK}",
     "-shortest", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", black])
card = os.path.join(WORK, "p9.mp4")
beep = ("sine=f=1320:d=0.09,volume=0.35,apad=pad_dur=0.06[a];"
        "sine=f=1760:d=0.14,volume=0.30[b];[a][b]concat=v=0:a=1,"
        "aformat=channel_layouts=stereo,apad=whole_dur=%s" % CARD)
run(["ffmpeg", "-v", "error", "-y",
     "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={CARD}",
     "-filter_complex", beep, "-t", str(CARD),
     "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", card])
parts += [black, card]

# 3) Concaténation (réencodée pour des raccords propres)
joined = os.path.join(WORK, "joined.mp4")
inputs = []
for p in parts:
    inputs += ["-i", p]
n = len(parts)
chain = "".join(f"[{k}:v][{k}:a]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain,
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "15",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", joined])

# 4) Fichier ASS : sous-titres, interface, carton final
card_start = end_of_film + BLACK
total = card_start + CARD
ass = [
    "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}",
    "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
    "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
    "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    # Sous-titres blancs, zone centrale basse
    "Style: Sub,Inter SemiBold,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,3.2,1.5,2,90,90,520,1",
    # Interface : monospace, bleu acier, en haut
    "Style: Hud,JetBrains Mono Medium,38,&H00F2D9B8,&H00F2D9B8,&H00000000,&H00000000,0,0,0,0,100,100,9,0,1,1.6,0,8,60,60,190,1",
    # Carton final
    "Style: Card,JetBrains Mono Medium,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,60,60,0,1",
    "Style: CardSmall,JetBrains Mono Light,36,&H00D9C9B0,&H00D9C9B0,&H00000000,&H00000000,0,0,0,0,100,100,8,0,1,0,0,5,60,60,0,1",
    "", "[Events]",
    "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
for c, s, e, txt in SUBS:
    o = offsets[c - 1]
    ass.append(f"Dialogue: 0,{ts(o + s)},{ts(o + e)},Sub,,0,0,0,,{{\\fad(80,120)}}{txt}")
for c, s, e, txt in HUD:
    o = offsets[c - 1]
    # point clignotant + libellé
    ass.append(f"Dialogue: 1,{ts(o + s)},{ts(o + e)},Hud,,0,0,0,,{{\\fad(60,200)}}"
               f"{{\\c&H3C3CFF&}}●{{\\c&HF2D9B8&}}  {txt}")
ass.append(f"Dialogue: 0,{ts(card_start)},{ts(total)},Card,,0,0,0,,{{\\fad(120,0)\\pos({W//2},{H//2 - 40})}}RAPPORT D'OBSERVATION N° 002")
ass.append(f"Dialogue: 0,{ts(card_start + 0.35)},{ts(total)},CardSmall,,0,0,0,,{{\\fad(120,0)\\pos({W//2},{H//2 + 40})}}FIN DE TRANSMISSION.")
ass_path = os.path.join(WORK, "overlay.ass")
with open(ass_path, "w", encoding="utf-8") as f:
    f.write("\n".join(ass) + "\n")

# 5) Signal de détection à l'ouverture, mixé sous la bande son ; incrustation finale
detect = ("sine=f=880:d=0.07,volume=0.25,apad=pad_dur=0.05[a];sine=f=880:d=0.07,volume=0.25[b];"
          "[a][b]concat=v=0:a=1,adelay=150|150,aformat=channel_layouts=stereo[sig];"
          "[0:a][sig]amix=inputs=2:duration=first:normalize=0,"
          "loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
run(["ffmpeg", "-v", "error", "-y", "-i", joined,
     "-filter_complex", f"[0:v]ass={ass_path}[vout];" + detect,
     "-map", "[vout]", "-map", "[aout]",
     "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-profile:v", "high", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", OUT])
print(f"OK -> {OUT}  ({total:.1f} s)")
