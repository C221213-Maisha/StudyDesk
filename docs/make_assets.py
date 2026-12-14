# Rebuilds the README artwork in docs/assets. Run with: python docs/make_assets.py
# Plain SVG with CSS keyframes, which GitHub renders inside <img>. No packages needed.
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(os.path.join(OUT, "icons"), exist_ok=True)

SANS = "Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def save(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


# The same mark as the site (main/templatetags/ui.py): an open book on a blue square.
MARK = ('<rect width="32" height="32" rx="8" fill="#1E4FD6"/>'
        '<g class="page"><path d="M8 10.5c2.6-.9 5.3-.6 8 1.1v11c-2.7-1.7-5.4-2-8-1.1z" fill="#fff"/></g>'
        '<path d="M24 10.5c-2.6-.9-5.3-.6-8 1.1v11c2.7-1.7 5.4-2 8-1.1z" fill="#C9D7FF"/>')

# ---------- Logo header ----------
for name, ink, sub in [("light", "#101828", "#475467"), ("dark", "#F0F2F5", "#C3C9D4")]:
    save(f"logo-{name}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="396" height="120" viewBox="0 0 396 120" role="img" aria-label="StudyDesk">
<style>
  .w{{font:700 46px {SANS};letter-spacing:-1.6px;fill:{ink}}}
  .s{{font:500 16px {SANS};fill:{sub}}}
  .page{{animation:turn 4s ease-in-out infinite;transform-origin:16px 16px}}
  @keyframes turn{{0%,70%,100%{{transform:none}}82%{{transform:scaleX(.82)}}}}
  @media (prefers-reduced-motion:reduce){{.page{{animation:none}}}}
</style>
<g transform="translate(18 18) scale(2.6)">{MARK}</g>
<text class="w" x="118" y="66">StudyDesk</text>
<text class="s" x="120" y="94">Your whole semester, in one place.</text>
</svg>''')

# ---------- Animated demo: a day on the dashboard ----------
P = {
    "light": dict(bg="#F6F7F9", card="#FFFFFF", line="#E4E7EC", ink="#101828", ink2="#475467", ink3="#667085",
                  brand="#1E4FD6", brandsoft="#EDF2FF", brandink="#1A3FA8", today="#B54708", todaysoft="#FEF0C7",
                  ok="#067647", oksoft="#DCFAE6", track="#EAECF0", shadow="rgba(16,24,40,.10)", side="#FFFFFF"),
    "dark": dict(bg="#0C111D", card="#161B26", line="#283041", ink="#F0F2F5", ink2="#C3C9D4", ink3="#97A1B2",
                 brand="#8AA8FF", brandsoft="#1B2A4F", brandink="#BCCDFF", today="#FDB022", todaysoft="#3A2A0C",
                 ok="#47CD89", oksoft="#0E3323", track="#283041", shadow="rgba(0,0,0,.5)", side="#161B26"),
}
T = 9


def pct(s):
    return f"{s / T * 100:.2f}%"


def show(a, end=8.3):
    return (f"0%,{pct(a - .01)}{{opacity:0;transform:translateY(8px)}}{pct(a + .35)},{pct(end)}{{opacity:1;transform:none}}"
            f"{pct(end + .4)},100%{{opacity:0;transform:none}}")


def step(a, b):
    return f"0%,{pct(a - .01)}{{opacity:0}}{pct(a)},{pct(b)}{{opacity:1}}{pct(b + .01)},100%{{opacity:0}}"


for name, c in P.items():
    W, H = 880, 420
    nav = ["Dashboard", "Class schedule", "Study files", "Quizzes", "Goals"]
    side = []
    for i, n in enumerate(nav):
        y = 92 + i * 34
        if i == 0:
            side.append(f'<rect x="30" y="{y - 20}" width="170" height="30" rx="6" fill="{c["brandsoft"]}"/>')
        side.append(f'<rect x="42" y="{y - 11}" width="12" height="12" rx="3" fill="none" stroke="{c["brand"] if i == 0 else c["ink3"]}" stroke-width="1.6"/>'
                    f'<text class="nav{" on" if i == 0 else ""}" x="64" y="{y}">{n}</text>')

    classes = [("09:30", "Data Structures", "Room 4B"), ("14:00", "Linear Algebra", "Room 212")]
    rows = []
    for k, (tm, course, room) in enumerate(classes):
        y = 162 + k * 52
        rows.append(f'''<g class="it" style="animation-name:c{k}">
  <text class="time" x="256" y="{y}">{tm}</text>
  <text class="ttl" x="314" y="{y - 4}">{course}</text>
  <text class="meta" x="314" y="{y + 14}">{room}</text>
  {"" if k else f'<line x1="240" y1="{y + 28}" x2="560" y2="{y + 28}" stroke="{c["line"]}"/>'}
</g>''')

    goals = [("OS lab report", "Due tomorrow", "today"), ("Revise binary trees", "Due in 4 days", "brand"), ("Register for courses", "Done", "ok")]
    grow = []
    for k, (g, due, kind) in enumerate(goals):
        y = 186 + k * 52
        col, soft = (c["today"], c["todaysoft"]) if kind == "today" else ((c["brand"], c["brandsoft"]) if kind == "brand" else (c["ok"], c["oksoft"]))
        w = 14 + len(due) * 6.6
        grow.append(f'''<g class="it" style="animation-name:g{k}">
  <rect x="596" y="{y - 13}" width="16" height="16" rx="4" fill="none" stroke="{c["ink3"]}" stroke-width="1.5"/>
  {f'<rect class="tick" x="596" y="{y - 13}" width="16" height="16" rx="4" fill="{c["ok"]}"/><path class="tick" d="M600 {y - 5}l3 3 5-6" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if kind == "ok" else ""}
  <text class="ttl {"strike" if kind == "ok" else ""}" x="622" y="{y}">{g}</text>
  <rect x="622" y="{y + 9}" width="{w:.0f}" height="20" rx="10" fill="{soft}"/>
  <text class="badge" x="{622 + w / 2:.0f}" y="{y + 23}" text-anchor="middle" style="fill:{col}">{due}</text>
</g>''')

    nums = "".join(f'<text class="pnum n" style="animation-name:n{v}" x="836" y="152" text-anchor="end">{v}%</text>'
                   for v, a, b in [(0, 0, 4.2), (25, 4.2, 4.5), (33, 4.5, 8.7)])
    save(f"demo-{name}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="The StudyDesk dashboard filling in: today's classes, upcoming deadlines, and a goal being ticked off">
<style>
  text{{font-family:{SANS}}}
  .nav{{font-size:13px;font-weight:500;fill:{c["ink2"]}}} .nav.on{{fill:{c["brandink"]};font-weight:600}}
  .h1{{font-size:21px;font-weight:700;fill:{c["ink"]};letter-spacing:-.4px}}
  .date{{font-size:13px;fill:{c["ink3"]}}}
  .ph{{font-size:14px;font-weight:600;fill:{c["ink"]}}}
  .time{{font-size:14px;font-weight:600;fill:{c["ink"]}}}
  .ttl{{font-size:13.5px;font-weight:600;fill:{c["ink"]}}}
  .strike{{fill:{c["ink3"]};text-decoration:line-through}}
  .meta{{font-size:12.5px;fill:{c["ink3"]}}}
  .badge{{font-size:11.5px;font-weight:600}}
  .pnum{{font-size:12.5px;fill:{c["ink3"]}}}
  .lab{{font-size:12.5px;font-weight:600;fill:{c["ink"]}}}
  .it,.n{{opacity:0;animation-duration:{T}s;animation-iteration-count:infinite}}
  .it{{animation-timing-function:cubic-bezier(.2,.7,.2,1)}} .n{{animation-timing-function:steps(1,end)}}
  .tick{{opacity:0;animation:tick {T}s steps(1,end) infinite}}
  .bar{{animation:bar {T}s cubic-bezier(.2,.7,.2,1) infinite;transform-origin:604px 0}}
  @keyframes c0{{{show(.5)}}} @keyframes c1{{{show(.9)}}}
  @keyframes g0{{{show(1.6)}}} @keyframes g1{{{show(2.0)}}} @keyframes g2{{{show(2.4)}}}
  @keyframes tick{{0%,{pct(4.2)}{{opacity:0}}{pct(4.21)},{pct(8.7)}{{opacity:1}}{pct(8.71)},100%{{opacity:0}}}}
  @keyframes bar{{0%,{pct(1.2)}{{transform:scaleX(0)}}{pct(2.2)},{pct(4.2)}{{transform:scaleX(.25)}}{pct(4.6)},{pct(8.3)}{{transform:scaleX(.33)}}{pct(8.7)},100%{{transform:scaleX(0)}}}}
  @keyframes n0{{{step(0, 4.2)}}} @keyframes n25{{{step(4.2, 4.5)}}} @keyframes n33{{{step(4.5, 8.7)}}}
  @media (prefers-reduced-motion:reduce){{.it,.tick,.n33{{opacity:1!important;animation:none!important}}.n0,.n25{{display:none}}.bar{{animation:none;transform:scaleX(.33)}}}}
</style>
<defs><filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="{c["shadow"]}"/></filter></defs>
<rect width="{W}" height="{H}" rx="18" fill="{c["bg"]}"/>
<g filter="url(#sh)"><rect x="12" y="12" width="{W - 24}" height="{H - 24}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}"/></g>
<path d="M26 12h188v{H - 24}H26a14 14 0 0 1-14-14V26a14 14 0 0 1 14-14z" fill="{c["side"]}"/>
<line x1="214" y1="12" x2="214" y2="{H - 12}" stroke="{c["line"]}"/>
<g transform="translate(30 30) scale(.8)">{MARK.replace('class="page"', '')}</g>
<text x="62" y="49" style="font-size:16px;font-weight:700;fill:{c["ink"]}">StudyDesk</text>
{chr(10).join(side)}
<text class="h1" x="240" y="62">Good to see you, Ayesha</text>
<text class="date" x="240" y="84">Monday, 14 December</text>
<rect x="240" y="104" width="320" height="{H - 136}" rx="10" fill="{c["card"]}" stroke="{c["line"]}"/>
<text class="ph" x="256" y="128">Today's classes</text>
<line x1="240" y1="140" x2="560" y2="140" stroke="{c["line"]}"/>
{chr(10).join(rows)}
<rect x="580" y="104" width="272" height="{H - 136}" rx="10" fill="{c["card"]}" stroke="{c["line"]}"/>
<text class="ph" x="596" y="128">Coming up</text>
<text class="lab" x="604" y="152" style="font-weight:500;fill:{c["ink2"]}">Goals completed</text>
{nums}
<rect x="604" y="160" width="232" height="6" rx="3" fill="{c["track"]}"/>
<rect class="bar" x="604" y="160" width="232" height="6" rx="3" fill="{c["brand"]}"/>
{chr(10).join(grow)}
</svg>''')

# ---------- Icons (24px, single stroke, a blue that reads on both themes) ----------
BLUE = "#3B6FE6"
ICONS = {
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2" fill="' + BLUE + '"/>',
    "calendar": '<path d="M8 2v4"/><path d="M16 2v4"/><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M3 10h18"/>',
    "folder": '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    "quiz": '<path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/>',
    "goal": '<path d="M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.33 2q2 0 3.67-.8a1 1 0 0 1 1.4.9v10.2a1 1 0 0 1-.4.8A6 6 0 0 1 16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.528"/>',
    "lightbulb": '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "phone": '<rect x="7" y="3.5" width="10" height="17" rx="2.5"/><path d="M11 17.5h2"/>',
    "layers": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
    "rocket": '<path d="M14.5 4.5c3 0 5 2 5 5-1.5 4-5 7-9 8.5l-4-4C8 10 11 6.5 14.5 4.5z"/><circle cx="14.5" cy="9.5" r="1.6"/><path d="M6.5 13.5l-3 1 1.5 3.5M10.5 17.5l-1 3-3.5-1.5"/>',
    "palette": '<path d="M12 3.5a8.5 8.5 0 1 0 0 17c1.2 0 1.8-.8 1.8-1.7 0-1.3-1.3-1.7-1.3-3 0-1 .8-1.8 1.8-1.8h2.2a4 4 0 0 0 4-4c0-3.7-3.8-6.5-8.5-6.5z"/><circle cx="7.8" cy="11" r="1"/><circle cx="10.5" cy="7.3" r="1"/><circle cx="15" cy="7.6" r="1"/>',
    "shield": '<path d="M12 3.5l7 3v5.5c0 4.2-3 7.4-7 8.5-4-1.1-7-4.3-7-8.5V6.5z"/><path d="M9 12l2 2 4-4"/>',
    "code": '<path d="M8.5 7.5 4 12l4.5 4.5M15.5 7.5 20 12l-4.5 4.5M13.5 5.5l-3 13"/>',
    "user": '<circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c1.2-3.6 4-5.5 7.5-5.5s6.3 1.9 7.5 5.5"/>',
    "question": '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
    "repeat": '<path d="M4.5 11V9.5a3 3 0 0 1 3-3h11M15.5 3.5l3 3-3 3"/><path d="M19.5 13v1.5a3 3 0 0 1-3 3h-11M8.5 20.5l-3-3 3-3"/>',
}
for k, body in ICONS.items():
    save(f"icons/{k}.svg",
         f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{BLUE}" '
         f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{body}</svg>\n')


# ---------- Badges (self-made, so the README needs no outside service) ----------
def badge(label, value, color, fname):
    lw = 8 + len(label) * 6.6 + 8
    vw = 8 + len(value) * 6.8 + 8
    w = lw + vw
    save(f"badge-{fname}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="22" viewBox="0 0 {w:.0f} 22" role="img" aria-label="{label}: {value}">
<rect width="{w:.0f}" height="22" rx="6" fill="#1D2433"/><rect x="{lw:.0f}" width="{vw:.0f}" height="22" rx="6" fill="{color}"/><rect x="{lw:.0f}" width="8" height="22" fill="{color}"/>
<g font-family="{SANS}" font-size="11.5" font-weight="600" fill="#fff"><text x="{lw / 2:.1f}" y="15" text-anchor="middle" fill="#D0D5DD">{label}</text><text x="{lw + vw / 2:.1f}" y="15" text-anchor="middle">{value}</text></g>
</svg>''')


badge("built with", "Django 5.1", "#1E4FD6", "django")
badge("python", "3.10 or later", "#1E4FD6", "python")
badge("quizzes by", "Google Gemini", "#3B6FE6", "gemini")
badge("theme", "light | dark", "#475467", "theme")
badge("works on", "phone | desktop", "#475467", "devices")
badge("reminders", "by email", "#B54708", "email")

print("Artwork written to", OUT)
