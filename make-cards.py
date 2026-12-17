# Draws the banner cards in assets/. Edit the text here and run: python3 make-cards.py
from html import escape

INK, PANEL, LINE, TEXT, MUTED = "#14121f", "#1d1a2e", "#332e4d", "#f4f2fb", "#a9a4c4"
VIOLET, MINT, AMBER = "#a78bfa", "#5eead4", "#fbbf24"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

def text(x, y, s, size=15, fill=TEXT, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>'

def box(x, y, w, h, fill=PANEL, r=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{LINE}"/>'

def save(name, h, parts, label):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" height="{h}" '
           f'font-family="{FONT}" role="img" aria-label="{escape(label)}">' + box(0.5, 0.5, 899, h - 1, INK, 18) + "".join(parts) + "</svg>")
    open(f"assets/{name}.svg", "w").write(svg)

# Header: name, rotating line, small code window
css = ("<style>.r{opacity:0;animation:r 12s infinite}.r1{animation-delay:-1s}.r2{animation-delay:3s}.r3{animation-delay:7s}"
       "@keyframes r{0%{opacity:0;transform:translateY(8px)}4%,30%{opacity:1;transform:none}34%,100%{opacity:0}}"
       "@media (prefers-reduced-motion:reduce){.r{animation:none}.r1{opacity:1}}</style>")
p = [css,
     f'<circle cx="820" cy="30" r="170" fill="{VIOLET}" opacity=".10"/>',
     f'<circle cx="560" cy="290" r="140" fill="{MINT}" opacity=".07"/>',
     text(48, 78, "Hello, I'm", 18, MUTED),
     text(48, 130, "Patan Rajiya", 48, TEXT, 700),
     f'<rect x="48" y="150" width="72" height="4" rx="2" fill="{MINT}"/>',
     text(48, 192, "Web developer", 22, VIOLET, 600)]
for i, line in enumerate(["I build web apps for everyday college problems.",
                          "React on the front, Firebase behind it.",
                          "Simple screens that work well on a phone."]):
    p.append(f'<g class="r r{i + 1}">' + text(48, 228, line, 17, TEXT) + "</g>")
p.append(box(548, 52, 308, 176))
p += [f'<circle cx="{570 + i * 18}" cy="74" r="5" fill="{c}"/>' for i, c in enumerate(["#f87171", AMBER, MINT])]
mono = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="14"'
code = [[("const ", VIOLET), ("developer = {", TEXT)],
        [("  name: ", MUTED), ('"Rajiya"', MINT), (",", MUTED)],
        [("  builds: ", MUTED), ('"web apps"', MINT), (",", MUTED)],
        [("  stack: ", MUTED), ('["React", "Firebase"]', AMBER)],
        [("};", TEXT)]]
for i, parts in enumerate(code):
    spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
    p.append(f'<text x="570" y="{112 + i * 24}" {mono} xml:space="preserve">{spans}</text>')
save("header", 270, p, "Patan Rajiya, web developer")

# About: three facts that can be checked on this profile
p = []
for i, (big, small, c) in enumerate([("3", "apps deployed and live", VIOLET), ("2", "apps with Google sign-in", MINT), ("3", "projects with logic tests", AMBER), ("34", "lab projects in one repo", VIOLET)]):
    x = 24 + i * 216
    p += [box(x, 24, 204, 112), text(x + 102, 78, big, 40, c, 700, "middle"), text(x + 102, 112, small, 14, MUTED, 400, "middle")]
save("about", 160, p, "3 apps deployed, 2 with Google sign-in, 3 with logic tests, 34 lab projects in one repo")

# Stack
rows = [("Frontend", ["JavaScript", "TypeScript", "React", "Angular", "HTML", "CSS"], VIOLET),
        ("Backend", ["Java", "Spring Boot", "MySQL", "Kafka"], MINT),
        ("Cloud", ["Firebase Auth", "Cloud Firestore", "Security rules"], MINT),
        ("Tools", ["Vite", "Maven", "Docker", "Git", "GitHub", "Vercel"], AMBER)]
p = []
for i, (name, items, c) in enumerate(rows):
    y = 24 + i * 60
    p.append(text(36, y + 27, name, 15, c, 700))
    x = 160
    for item in items:
        w = len(item) * 9 + 34
        p += [box(x, y + 2, w, 40, PANEL, 20), text(x + w / 2, y + 27, item, 15, TEXT, 500, "middle")]
        x += w + 12
save("stack", 276, p, "; ".join(f"{n}: {', '.join(i)}" for n, i, _ in rows))

# Divider line between sections
grad = (f'<defs><linearGradient id="g"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/>'
        f'<stop offset=".35" stop-color="{VIOLET}"/><stop offset=".65" stop-color="{MINT}"/>'
        f'<stop offset="1" stop-color="{MINT}" stop-opacity="0"/></linearGradient></defs>')
open("assets/divider.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 12" width="900" height="12">'
    + grad + '<rect y="5" width="900" height="2" fill="url(#g)"/></svg>')

# Closing card
save("footer", 130, [f'<circle cx="120" cy="130" r="110" fill="{VIOLET}" opacity=".10"/>',
     f'<circle cx="790" cy="0" r="100" fill="{MINT}" opacity=".10"/>',
     text(450, 60, "Thanks for visiting", 26, TEXT, 700, "middle"),
     text(450, 92, "Try an app above, and open an issue if something could be better.", 15, MUTED, 400, "middle")],
     "Thanks for visiting")
