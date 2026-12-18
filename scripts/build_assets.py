#!/usr/bin/env python3
"""Build the static panels. Edit the content below, then run:

    python3 scripts/build_assets.py
"""
import math

from nexus import (BLACK, CYAN, DESKTOP, DIM, GRAPHITE, LILAC, LINE, MOBILE, PINK, VIOLET, WHITE,
                   box, cursor, icon, lettering, margin, save, section, text, top, trace, wrap)

# ------------------------------------------------------------------ content
WHOAMI = ["Full Stack Developer", "Software Engineering", "Data Engineering", "Software Architecture Enthusiast",
          "Technology & Innovation"]
MISSION = ("Building scalable, secure and maintainable software solutions through clean "
           "architecture, modern technologies and engineering excellence.")
STATUS = ["SYSTEM ONLINE", "ALWAYS LEARNING", "READY TO BUILD"]

# (title, accent, [(technology, icon or None)], [practices])
MODULES = [
    ("BACKEND ENGINEERING", CYAN,
     [("C#", "csharp"), (".NET", "dotnet"), ("ASP.NET Core", "dotnet"),
      ("Entity Framework Core", "dotnet"), ("JWT", "jsonwebtokens")],
     ["REST APIs", "Clean Architecture", "Domain-Driven Design", "SOLID", "Design Patterns",
      "Authentication & Authorization", "Middleware", "System Integration"]),
    ("FRONTEND ENGINEERING", LILAC,
     [("React", "react"), ("React Native", "react"), ("TypeScript", "typescript"),
      ("JavaScript", "javascript"), ("Vite", "vite"), ("Material UI", "mui"),
      ("HTML5", "html5"), ("CSS3", "css3")],
     ["Responsive Applications", "Component-Based Architecture"]),
    ("DATA ENGINEERING", LILAC,
     [("Python", "python"), ("Apache Kafka", "apachekafka"), ("BigQuery", "googlebigquery"),
      ("Dataform", None), ("SQL Server", "microsoftsqlserver"),
      ("PostgreSQL", "postgresql"), ("MongoDB", "mongodb")],
     ["Data Ingestion", "Kafka Topic Consumption", "Database Modeling", "SQL Optimization", "Relational & NoSQL Databases",
      "Data Processing"]),
    ("DEVOPS & INFRASTRUCTURE", CYAN,
     [("Git", "git"), ("GitHub", "github"), ("Docker", "docker"), ("Docker Compose", "docker"),
      ("GitHub Actions", "githubactions")],
     ["CI/CD", "Containerization", "Deployment Automation", "Branch Management",
      "Pull Requests"]),
    ("QUALITY ENGINEERING", CYAN,
     [("xUnit", None)],
     ["Unit Testing", "Automated Testing", "Code Review", "Refactoring", "Clean Code",
      "Software Quality"]),
]

MINDSET = [
    ("DESIGN", CYAN, 312, ["Clean Architecture", "Domain-Driven Design", "SOLID Principles",
                           "Design Patterns", "Object-Oriented Programming"]),
    ("VERIFY", LILAC, 268, ["Automated Testing", "Continuous Integration"]),
    ("SUSTAIN", WHITE, 190, ["Scalability", "Security", "Maintainability"]),
]

OPERATIONS = [
    ("ACTIVE", CYAN, "Data ingestion from Kafka topics with Python"),
    ("ACTIVE", CYAN, "Dataform pipelines on BigQuery"),
    ("ACTIVE", CYAN, "Application development with .NET and React"),
    ("ACTIVE", CYAN, "APIs and system integrations"),
    ("EVOLVING", LILAC, "Software architecture"),
    ("EVOLVING", LILAC, "Software quality and engineering practices"),
    ("EXPLORING", PINK, "Automation and data analysis"),
    ("EXPLORING", PINK, "Intelligent systems"),
]


# ------------------------------------------------------------------- panels
def nexus_core(cx, cy, r):
    """The NEXUS: one core, five engineering disciplines wired to it."""
    def hexagon(radius):
        pts = [(cx + radius * math.cos(math.radians(a)), cy + radius * math.sin(math.radians(a)))
               for a in range(-90, 270, 60)]
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"

    s = r * .87
    nodes = [("UI", f"M{cx - s:.0f} {cy - r / 2:.0f}L{cx - s - 20:.0f} {cy - r / 2 - 20:.0f}V{cy - r - 22:.0f}", "middle", 0, -13),
             ("API", f"M{cx + s:.0f} {cy - r / 2:.0f}L{cx + s + 20:.0f} {cy - r / 2 - 20:.0f}V{cy - r - 22:.0f}", "middle", 0, -13),
             ("DATA", f"M{cx - s:.0f} {cy + r / 2:.0f}L{cx - s - 20:.0f} {cy + r / 2 + 20:.0f}V{cy + r + 22:.0f}", "middle", 0, 24),
             ("OPS", f"M{cx + s:.0f} {cy + r / 2:.0f}L{cx + s + 20:.0f} {cy + r / 2 + 20:.0f}V{cy + r + 22:.0f}", "middle", 0, 24),
             ("QA", f"M{cx} {cy + r:.0f}V{cy + r + 22:.0f}", "middle", 0, 24)]
    out = ""
    for i, (name, d, anchor, dx, dy) in enumerate(nodes):
        last = d.rsplit("V", 1)
        ny = float(last[1])
        nx = float(last[0].replace("M", " ").replace("L", " ").split()[-2])
        out += trace(d, CYAN if i % 2 == 0 else LILAC, i * .6, 3)
        out += f'<circle cx="{nx}" cy="{ny}" r="4" fill="{BLACK}" stroke="{CYAN if i % 2 == 0 else LILAC}" stroke-width="2"/>'
        out += text(nx + dx, ny + dy, name, 14, DIM, True, anchor)
    out += f'<path class="spin" style="transform-origin:{cx}px {cy}px" d="{hexagon(r * 1.0)}" fill="none" stroke="{VIOLET}" stroke-width="1.5" stroke-dasharray="26 10"/>'
    out += f'<path d="{hexagon(r * .78)}" fill="{GRAPHITE}" stroke="{CYAN}" stroke-width="2"/>'
    mark, w = lettering("A", 0, 0, r * .0052, WHITE)
    out += lettering("A", cx - w / 2, cy - 60 * r * .0052, r * .0052, WHITE)[0]
    return out


def header(W):
    wide = W == DESKTOP
    m = 40 if wide else 24
    scale = .5 if wide else .338
    H = 314 if wide else 560
    css = (".draw{stroke-dasharray:101;animation:draw 1.1s ease-out backwards}"
           "@keyframes draw{from{stroke-dashoffset:101}to{stroke-dashoffset:0}}"
           ".spin{animation:spin 40s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
           ".boot{animation:boot 1.8s ease-in-out backwards}@keyframes boot{from{transform:scaleX(0)}}"
           ".late{animation:late .6s 1.5s backwards}@keyframes late{from{opacity:0}}")
    b = '<defs><pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r=".9" fill="#263349"/></pattern>'
    b += f'<radialGradient id="glow"><stop stop-color="{VIOLET}" stop-opacity=".28"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient></defs>'
    b += f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" fill="url(#grid)"/>'
    cx, cy, r = (735, 160, 56) if wide else (220, 372, 60)
    b += f'<circle cx="{cx}" cy="{cy}" r="{150 if wide else 140}" fill="url(#glow)"/>'
    # status
    label = "NEXUS // CONNECTED"
    sx = W - m - len(label) * 9
    sy = 38 if wide else 46
    b += f'<g class="late"><circle class="led" cx="{sx - 16:.0f}" cy="{sy - 5}" r="5" fill="{CYAN}"/>' + text(sx, sy, label, 15, CYAN, True) + '</g>'
    ty = 98 if wide else 128
    b += text(m, ty - 34, "HELLO, WORLD", 18, DIM) + cursor(m + 12 * 10.8 + 3, ty - 34, 17)
    one, w1 = lettering("ATTICO", m, ty, scale, WHITE, "draw")
    two, w2 = lettering(".SYS", m + w1 + 19 * scale, ty, scale, CYAN, "draw")
    b += one + two
    if wide:
        b += text(m, 200, "SOFTWARE ENGINEER | FULL STACK DEVELOPER", 20, WHITE)
        b += text(m, 234, "ENGINEERING THE FUTURE.", 20, LILAC, True)
        by = 280
    else:
        b += text(m, 210, "SOFTWARE ENGINEER | FULL STACK DEVELOPER", 16, WHITE)
        b += text(m, 242, "ENGINEERING THE FUTURE.", 17, LILAC, True)
        by = 520
    b += nexus_core(cx, cy, r)
    # boot line
    end = W - m
    b += f'<path d="M{m} {by}H{end}" stroke="{LINE}" stroke-width="3"/>'
    b += f'<path class="boot" style="transform-origin:{m}px 0" d="M{m} {by}H{end}" stroke="{CYAN}" stroke-width="3"/>'
    b += "".join(f'<path d="M{m + (end - m) * i / 8:.0f} {by + 7}v5" stroke="{LINE}" stroke-width="1.5"/>' for i in range(9))
    save("header", W, H, "ATTICO.SYS, NEXUS connected. Hello, world. Software Engineer and Full Stack "
         "Developer. Engineering the future.", b, css)


def profile(W):
    wide = W == DESKTOP
    m = margin(W)
    b = section(W, "01", "SYSTEM PROFILE")
    inner, body, y = W - 2 * m, "", top(W)
    pad = 22
    x = m + pad
    body += "".join(f'<circle cx="{x + 5 + i * 18}" cy="{y + 19}" r="4.5" fill="none" stroke="{c}" stroke-width="1.5"/>' for i, c in enumerate((DIM, DIM, CYAN)))
    if wide:
        sx = W - m - pad
        for i, s in reversed(list(enumerate(STATUS))):
            sx -= len(s) * 8.4
            body += text(sx, y + 24, s, 14, WHITE, True)
            body += f'<rect class="led" style="animation-delay:{i}s" x="{sx - 17:.0f}" y="{y + 15}" width="9" height="9" fill="{CYAN}"/>'
            sx -= 42
    else:
        body += text(W - m - pad, y + 24, "attico.sys", 14, DIM, anchor="end")
    body += f'<path d="M{m} {y + 38}H{W - m}" stroke="{LINE}"/>'
    ty = y + (66 if wide else 72)
    step = 26 if wide else 30

    def prompt(cmd, px, py):
        return text(px, py, "root@attico:~$", 17, CYAN) + text(px + 15 * 10.2, py, cmd, 17, WHITE, True)

    right = m + inner * .54
    body += prompt("whoami", x, ty)
    for i, s in enumerate(WHOAMI):
        body += f'<rect x="{x}" y="{ty + 21 + i * step:.0f}" width="6" height="6" fill="{LILAC}"/>' + text(x + 18, ty + 30 + i * step, s, 17, WHITE)
    left_end = ty + 30 + (len(WHOAMI) - 1) * step
    mx, my = (right, ty) if wide else (x, left_end + 44)
    body += prompt("mission", mx, my)
    lines = wrap(MISSION, int((W - m - pad - mx) / 10.2))
    for i, s in enumerate(lines):
        body += text(mx, my + 30 + i * 27, s, 17, WHITE)
    y2 = max(left_end, my + 30 + (len(lines) - 1) * 27) + 24
    if wide:
        body += f'<path d="M{right - 26:.0f} {y + 56}V{y2 - 4:.0f}" stroke="{LINE}"/>'
    b += box(m, y, inner, y2 - y) + body
    # status cells
    cy = y2 + 14
    if wide:
        H = y2
    else:
        b += box(m, cy, inner, 112, 8)
        for i, s in enumerate(STATUS):
            b += f'<rect class="led" style="animation-delay:{i}s" x="{x}" y="{cy + 18 + i * 32:.0f}" width="10" height="10" fill="{CYAN}"/>' + text(x + 24, cy + 28 + i * 32, s, 16, WHITE, True)
        H = cy + 112
    save("profile", W, H + (20 if wide else 28), "01 System profile. " + ", ".join(WHOAMI) + ". Mission: " + MISSION, b)


def module(x, y, w, data, height=None, compact=False):
    """Return (svg, height) of one technology module."""
    title, accent, tech, practices = data
    pad, fs, ps = (14, 14, 13) if compact else (18, 16, 15)
    chip, gap, ico = (30, 6, 15) if compact else (38, 8, 18)
    lead = 20 if compact else 25
    out = text(x + pad, y + (26 if compact else 32), title, 15 if compact else 17, accent, True)
    px, py = x + pad, y + (38 if compact else 50)
    for name, ic in tech:
        cw = ico + (25 if compact else 28) + len(name) * fs * .6
        if px + cw > x + w - pad + 1:
            px, py = x + pad, py + chip + gap
        out += box(px, py, cw, chip, 6, BLACK)
        ix, iy = px + 9, py + (chip - ico) / 2
        if ic:
            out += icon(ic, ix, iy, ico, accent)
        else:  # no official icon available: neutral check mark
            out += f'<path d="M{ix + 1:.1f} {iy + ico / 2:.1f}l{ico * .3:.1f} {ico * .3:.1f}l{ico * .5:.1f} -{ico * .62:.1f}" fill="none" stroke="{accent}" stroke-width="2.2"/>'
        out += text(ix + ico + 7, py + chip / 2 + fs * .34, name, fs)
        px += cw + gap
    py += chip + (21 if compact else 28)
    px = x + pad
    for i, s in enumerate(practices):
        pw = len(s) * ps * .6
        if px > x + pad and px + pw > x + w - pad + 1:
            px, py = x + pad, py + lead
        elif px > x + pad:
            out += f'<circle cx="{px - (9 if compact else 13):.1f}" cy="{py - 4.5:.1f}" r="2" fill="{accent}"/>'
        out += text(px, py, s, ps, "#B6C2D2")
        px += pw + (18 if compact else 26)
    h = py + (15 if compact else 20) - y
    return box(x, y, w, height or h) + out, h


def core(W):
    m = margin(W)
    b = section(W, "02", "CORE ENGINEERING")
    y = top(W)
    if W == DESKTOP:
        gap, inner = 14, W - 2 * m
        third = (inner - 2 * gap) / 3
        back, front, data, ops, quality = MODULES
        half = (inner - gap) / 2
        for row, w in (((back, front, data), third), ((ops, quality), half)):
            h = max(module(0, 0, w, d, compact=True)[1] for d in row)
            for i, d in enumerate(row):
                b += module(m + i * (w + gap), y, w, d, h, True)[0]
                if i:
                    b += trace(f"M{m + i * (w + gap) - gap:.0f} {y + 21:.0f}h{gap}", CYAN, i * .8, 2.4)
            y += h + gap
        y -= gap
    else:
        for i, data in enumerate(MODULES):
            svg, h = module(m, y, W - 2 * m, data)
            b += svg
            y += h
            if i < len(MODULES) - 1:
                b += trace(f"M{W / 2:.0f} {y:.0f}V{y + 18:.0f}", CYAN, i * .7, 3)
                y += 18
    save("core", W, y + (20 if W == DESKTOP else 28), "02 Core engineering. " + ". ".join(
        f"{t}: " + ", ".join([n for n, _ in tech] + pr) for t, _, tech, pr in MODULES) + ".", b)


def mindset(W):
    wide = W == DESKTOP
    m = margin(W)
    b = section(W, "03", "ENGINEERING MINDSET")
    x, y, n = m, top(W), 0
    step = 25 if wide else 34
    first = 56 if wide else 68
    tallest = first + (max(len(i) for *_, i in MINDSET) - 1) * step + 18
    for k, (title, color, w, items) in enumerate(MINDSET):
        w = w if wide else W - 2 * m
        h = tallest if wide else 62 + len(items) * step
        b += box(x, y, w, h) + text(x + 18, y + (28 if wide else 33), title, 17, color, True)
        for i, s in enumerate(items):
            iy = y + first + i * step
            b += f'<rect class="led" style="animation-delay:{n * .3:.1f}s" x="{x + 18}" y="{iy - 10}" width="9" height="9" fill="{color}"/>' + text(x + 38, iy, s, 16)
            n += 1
        if wide:
            if k < 2:
                b += trace(f"M{x + w} {y + 22}H{x + w + 27}", CYAN, k * 1.2, 2.4) + f'<path d="M{x + w + 19} {y + 17}l6 5l-6 5" fill="none" stroke="{CYAN}" stroke-width="2"/>'
            x += w + 27
        else:
            y += h
            if k < 2:
                b += trace(f"M{W // 2} {y}V{y + 20}", CYAN, k * 1.2, 2.4) + f'<path d="M{W // 2 - 5} {y + 12}l5 6l5 -6" fill="none" stroke="{CYAN}" stroke-width="2"/>'
                y += 20
    save("mindset", W, y + tallest + 20 if wide else y + 28, "03 Engineering mindset. " + ". ".join(
        f"{t}: " + ", ".join(i) for t, _, _, i in MINDSET) + ".", b)


def operations(W):
    m = margin(W)
    b = section(W, "04", "CURRENT OPERATIONS")
    y = top(W)
    if W == DESKTOP:  # one column per state
        groups = {}
        for state, color, s in OPERATIONS:
            groups.setdefault((state, color), []).append(s)
        gap, x, cols = 14, m, []
        widths = [410, 200, 186]
        for ((state, color), items), w in zip(groups.items(), widths):
            lines = [(k == 0, t) for s in items for k, t in enumerate(wrap(s, int((w - 46) / 8.4)))]
            cols.append((state, color, w, lines))
        h = 56 + (max(len(c[3]) for c in cols) - 1) * 24 + 18
        for c, (state, color, w, lines) in enumerate(cols):
            b += box(x, y, w, h) + text(x + 16, y + 28, state, 16, color, True)
            for i, (first, t) in enumerate(lines):
                ly = y + 56 + i * 24
                if first:
                    b += f'<rect class="led" style="animation-delay:{i * .5 + c}s" x="{x + 16}" y="{ly - 9}" width="8" height="8" fill="{color}"/>'
                b += text(x + 34, ly, t, 14)
            x += w + gap
        y += h
    else:
        for i, (state, color, s) in enumerate(OPERATIONS):
            lines = wrap(s, 38)
            h = 46 + len(lines) * 24
            b += box(m, y, W - 2 * m, h, 9)
            b += f'<rect class="led" style="animation-delay:{i * .5}s" x="{m + 18}" y="{y + 20}" width="10" height="10" fill="{color}"/>' + text(m + 40, y + 31, state, 15, color, True)
            for j, t in enumerate(lines):
                b += text(m + 40, y + 57 + j * 24, t, 16)
            y += h + 8
    save("operations", W, y + 20, "04 Current operations. " + ". ".join(f"{a}: {s}" for a, _, s in OPERATIONS) + ".", b)


def connect(W):
    wide = W == DESKTOP
    m = margin(W)
    b = section(W, "06", "ESTABLISH CONNECTION")
    size = 20 if wide else 17
    lines = ["Have an idea?", "Let's build something extraordinary."]
    for i, s in enumerate(lines):
        b += text(m, (82 if wide else 106) + i * (28 if wide else 32), s, size, WHITE, i == 0)
    bw = 236
    bx, by = (W - m - bw, 62) if wide else (m, 166)
    b += box(bx, by, bw, 54, 12, GRAPHITE, CYAN, 'stroke-width="1.5"') + icon("github", bx + 18, by + 16, 22, WHITE)
    b += text(bx + 52, by + 33, "atticoth", 18, WHITE, True) + f'<path d="M{bx + bw - 44} {by + 27}h22m-8 -8l8 8l-8 8" fill="none" stroke="{CYAN}" stroke-width="2"/>'
    save("connect", W, 136 if wide else 248, "06 Establish connection. Have an idea? Let's build something "
         "extraordinary. GitHub: atticoth.", b)


def footer(W):
    wide = W == DESKTOP
    scale = .3 if wide else .165
    parts = [("ATTICO", WHITE), (".SYS", CYAN), (" // ", VIOLET), ("NEXUS", WHITE)]
    widths = [lettering(t, 0, 0, scale, c)[1] + 19 * scale for t, c in parts]
    x = (W - sum(widths)) / 2
    H = 152 if wide else 172
    b = ""
    for (t, c), w in zip(parts, widths):
        b += lettering(t, x, 30 if wide else 42, scale, c)[0]
        x += w
    b += text(W / 2, 92 if wide else 98, "ENGINEERING THE FUTURE.", 18 if wide else 16, LILAC, True, "middle")
    b += text(W / 2, 115 if wide else 124, "CODE // ARCHITECTURE // INNOVATION.", 16 if wide else 15, DIM, False, "middle")
    c = W / 2
    b += f'<path d="M{c - W * .4:.0f} {H - (18 if wide else 24)}H{c + W * .4:.0f}" stroke="{LINE}" stroke-width="1.5"/>'
    b += f'<path class="off" style="transform-origin:{c:.0f}px 0" d="M{c - W * .4:.0f} {H - (18 if wide else 24)}H{c + W * .4:.0f}" stroke="{CYAN}" stroke-width="2"/>'
    save("footer", W, H, "ATTICO.SYS // NEXUS. Engineering the future. Code, architecture, innovation.", b,
         ".off{animation:off 7s ease-in-out infinite}@keyframes off{0%,15%{transform:scaleX(1)}60%,75%{transform:scaleX(.04)}100%{transform:scaleX(1)}}")


if __name__ == "__main__":
    for width in (DESKTOP, MOBILE):
        for panel in (header, profile, core, mindset, operations, connect, footer):
            panel(width)
    print("Static panels written to assets/")
