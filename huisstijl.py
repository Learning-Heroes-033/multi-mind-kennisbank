# Zet pagina's uit de bronrepo (crème/espresso-stijl) om naar de Learning Heroes-huisstijl.
# Gebruik: python3 huisstijl.py index.html roadmap.html roadmap-data.js ...  (veilig om opnieuw te draaien)
import re, sys, pathlib
HEX = {
 # tokens
 "#F4EDE2":"#F9F1FF", "#FBF8F3":"#FFFFFF", "#2A1D17":"#230E47", "#382921":"#3B006C",
 "#4A372C":"#4E008F", "#6B5A4E":"#5E5275", "#E4572E":"#8B00FD", "#C9441F":"#4E008F",
 "#E2D7C7":"#E4D3F8", "#F9D9A8":"#F1E1FF",
 # losse kleuren
 "#1E1410":"#170830", "#9BE3A8":"#24D76C", "#FF9C7A":"#FF6B6B",
 # roadmap neutrale bruintinten -> paarsgrijs
 "#3D2A20":"#2E1458", "#8A7262":"#776A90", "#8C7766":"#7A6D93", "#A8937F":"#A496BF",
 "#BFAA93":"#BFB0D8", "#CDBDA8":"#D0C3E6", "#D9CBB8":"#DDD1EE", "#FBE3D6":"#F1E1FF",
 "#FBE3BD":"#F1E1FF",
}
RGB = {"244,237,226":"249,241,255","42,29,23":"35,14,71","249,217,168":"241,225,255","251,248,243":"255,255,255"}
FONTLINK = re.compile(r'<link href="https://fonts.googleapis.com/css2\?[^"]*" rel="stylesheet">')
NEWLINK = '<link href="https://fonts.googleapis.com/css2?family=Gabarito:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">'
for p in sys.argv[1:]:
    t = pathlib.Path(p).read_text()
    for a,b in HEX.items(): t = re.sub(re.escape(a), b, t, flags=re.I)
    for a,b in RGB.items(): t = re.sub(r"rgba\(\s*"+a.replace(",",r"\s*,\s*")+r"\s*,", f"rgba({b},", t)
    t = FONTLINK.sub(NEWLINK, t)
    t = t.replace('--f-head: "Bricolage Grotesque"', '--f-head: "Gabarito"').replace('--f-body: "DM Sans"', '--f-body: "Gabarito"')
    t = t.replace(".btn-primary { background: var(--esp); color: var(--cream); }",
                  ".btn-primary { background: var(--cta); border-color: var(--cta); color: var(--esp); }")
    t = t.replace(".btn-primary:hover { background: var(--accent); border-color: var(--accent); }",
                  ".btn-primary:hover { background: var(--accent); border-color: var(--accent); color: #FFFFFF; }")
    if "--cta:" not in t:
        t = re.sub(r"(--foam:\s*#F1E1FF;)", r"\1\n  --cta: #24D76C;", t, count=1)
    pathlib.Path(p).write_text(t)
    print(p, "ok")
for p in sys.argv[1:]:
    t = pathlib.Path(p).read_text()
    t = t.replace('.eyebrow::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--accent); }',
                  '.eyebrow::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--cta); }')
    pathlib.Path(p).write_text(t)
