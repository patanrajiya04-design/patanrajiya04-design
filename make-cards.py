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

# Header
p = [f'<circle cx="780" cy="60" r="150" fill="{VIOLET}" opacity=".10"/>',
     f'<circle cx="850" cy="200" r="110" fill="{MINT}" opacity=".10"/>',
     text(48, 88, "Patan Rajiya", 46, TEXT, 700),
     f'<rect x="48" y="108" width="72" height="4" rx="2" fill="{MINT}"/>',
     text(48, 150, "Web developer", 22, VIOLET, 600),
     text(48, 186, "I build small, useful web apps for everyday college and hostel problems.", 17, MUTED)]
save("hero", 220, p, "Patan Rajiya, web developer")

# About: three facts that can be checked on this profile
p = []
for i, (big, small, c) in enumerate([("3", "apps deployed and live", VIOLET), ("2", "apps with Google sign-in", MINT), ("3", "projects with logic tests", AMBER)]):
    x = 24 + i * 288
    p += [box(x, 24, 276, 112), text(x + 138, 78, big, 40, c, 700, "middle"), text(x + 138, 112, small, 15, MUTED, 400, "middle")]
save("about", 160, p, "3 apps deployed, 2 with Google sign-in, 3 with logic tests")

# Stack
rows = [("Frontend", ["JavaScript", "React", "HTML", "CSS"], VIOLET),
        ("Backend", ["Firebase Auth", "Cloud Firestore", "Security rules"], MINT),
        ("Tools", ["Vite", "Git", "GitHub", "Vercel"], AMBER)]
p = []
for i, (name, items, c) in enumerate(rows):
    y = 24 + i * 60
    p.append(text(36, y + 27, name, 15, c, 700))
    x = 160
    for item in items:
        w = len(item) * 9 + 34
        p += [box(x, y + 2, w, 40, PANEL, 20), text(x + w / 2, y + 27, item, 15, TEXT, 500, "middle")]
        x += w + 12
save("stack", 216, p, "; ".join(f"{n}: {', '.join(i)}" for n, i, _ in rows))

# Projects
cards = [("Bunkmeter", VIOLET, ["How many classes can", "I skip and still keep", "75% attendance?"], "HTML · CSS · JavaScript"),
         ("Hostelsplit", MINT, ["Shared expenses for a", "group, settled in as", "few payments as possible."], "React · Firebase"),
         ("Seniornotes", AMBER, ["Interview experiences", "and subject tips that", "juniors can search."], "React · Firebase")]
p = []
for i, (name, c, lines, tech) in enumerate(cards):
    x = 24 + i * 288
    p += [box(x, 24, 276, 192), f'<rect x="{x + 22}" y="46" width="36" height="4" rx="2" fill="{c}"/>',
          text(x + 22, 84, name, 22, TEXT, 700)]
    p += [text(x + 22, 116 + j * 22, line, 15, MUTED) for j, line in enumerate(lines)]
    p.append(text(x + 22, 196, tech, 13, c, 600))
save("projects", 240, p, "Bunkmeter, Hostelsplit and Seniornotes")
