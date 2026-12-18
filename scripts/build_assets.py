#!/usr/bin/env python3
"""Build the static panels. Edit the content below, then run:

    python3 scripts/build_assets.py
"""
import math

from nexus import (BLACK, CYAN, DESKTOP, DIM, GRAPHITE, LILAC, LINE, MOBILE, PINK, VIOLET, WHITE,
                   box, cursor, icon, lettering, margin, save, section, text, trace, wrap)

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
    H = 392 if wide else 560
    css = (".draw{stroke-dasharray:101;animation:draw 1.1s ease-out backwards}"
           "@keyframes draw{from{stroke-dashoffset:101}to{stroke-dashoffset:0}}"
           ".spin{animation:spin 40s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
           ".boot{animation:boot 1.8s ease-in-out backwards}@keyframes boot{from{transform:scaleX(0)}}"
           ".late{animation:late .6s 1.5s backwards}@keyframes late{from{opacity:0}}")
    b = '<defs><pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r=".9" fill="#263349"/></pattern>'
    b += f'<radialGradient id="glow"><stop stop-color="{VIOLET}" stop-opacity=".28"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient></defs>'
    b += f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" fill="url(#grid)"/>'
    cx, cy, r = (735, 196, 66) if wide else (220, 372, 60)
    b += f'<circle cx="{cx}" cy="{cy}" r="{150 if wide else 140}" fill="url(#glow)"/>'
    # status
    label = "NEXUS // CONNECTED"
    sx = W - m - len(label) * 9
    sy = 46
    b += f'<g class="late"><circle class="led" cx="{sx - 16:.0f}" cy="{sy - 5}" r="5" fill="{CYAN}"/>' + text(sx, sy, label, 15, CYAN, True) + '</g>'
    ty = 136 if wide else 128
    b += text(m, ty - 34, "HELLO, WORLD", 18, DIM) + cursor(m + 12 * 10.8 + 3, ty - 34, 17)
    one, w1 = lettering("ATTICO", m, ty, scale, WHITE, "draw")
    two, w2 = lettering(".SYS", m + w1 + 19 * scale, ty, scale, CYAN, "draw")
    b += one + two
    if wide:
        b += text(m, 250, "SOFTWARE ENGINEER | FULL STACK DEVELOPER", 20, WHITE)
        b += text(m, 290, "ENGINEERING THE FUTURE.", 20, LILAC, True)
        by = 344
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
    inner, body, y = W - 2 * m, "", 84
    pad = 22
    x = m + pad
    body += "".join(f'<circle cx="{x + 5 + i * 18}" cy="{y + 19}" r="4.5" fill="none" stroke="{c}" stroke-width="1.5"/>' for i, c in enumerate((DIM, DIM, CYAN)))
    body += text(W - m - pad, y + 24, "attico.sys", 14, DIM, anchor="end")
    body += f'<path d="M{m} {y + 38}H{W - m}" stroke="{LINE}"/>'
    ty = y + 72

    def prompt(cmd, px, py):
        return text(px, py, "root@attico:~$", 17, CYAN) + text(px + 15 * 10.2, py, cmd, 17, WHITE, True)

    right = m + inner * .54
    body += prompt("whoami", x, ty)
    for i, s in enumerate(WHOAMI):
        body += f'<rect x="{x}" y="{ty + 21 + i * 30:.0f}" width="6" height="6" fill="{LILAC}"/>' + text(x + 18, ty + 30 + i * 30, s, 17, WHITE)
    left_end = ty + 30 + (len(WHOAMI) - 1) * 30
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
        cw = (inner - 28) / 3
        for i, s in enumerate(STATUS):
            cx = m + i * (cw + 14)
            b += box(cx, cy, cw, 46, 8) + f'<rect class="led" style="animation-delay:{i}s" x="{cx + 18:.0f}" y="{cy + 18:.0f}" width="10" height="10" fill="{CYAN}"/>' + text(cx + 42, cy + 29, s, 16, WHITE, True)
        H = cy + 46
    else:
        b += box(m, cy, inner, 112, 8)
        for i, s in enumerate(STATUS):
            b += f'<rect class="led" style="animation-delay:{i}s" x="{x}" y="{cy + 18 + i * 32:.0f}" width="10" height="10" fill="{CYAN}"/>' + text(x + 24, cy + 28 + i * 32, s, 16, WHITE, True)
        H = cy + 112
    save("profile", W, H + 28, "01 System profile. " + ", ".join(WHOAMI) + ". Mission: " + MISSION, b)


def module(x, y, w, data, height=None):
    """Return (svg, height) of one technology module."""
    title, accent, tech, practices = data
    pad = 18
    out = text(x + pad, y + 32, title, 17, accent, True)
    px, py = x + pad, y + 50
    for name, ic in tech:
        cw = 46 + len(name) * 9.6
        if px + cw > x + w - pad + 1:
            px, py = x + pad, py + 46
        out += box(px, py, cw, 38, 7, BLACK)
        if ic:
            out += icon(ic, px + 11, py + 10, 18, accent)
        else:  # no official icon available: neutral check mark
            out += f'<path d="M{px + 12:.1f} {py + 19:.1f}l6 6l10 -12" fill="none" stroke="{accent}" stroke-width="2.5"/>'
        out += text(px + 36, py + 24.5, name, 16)
        px += cw + 8
    py += 38 + 28
    px = x + pad
    for i, s in enumerate(practices):
        pw = len(s) * 9
        if px > x + pad and px + pw > x + w - pad + 1:
            px, py = x + pad, py + 25
        elif px > x + pad:
            out += f'<circle cx="{px - 13:.1f}" cy="{py - 5:.1f}" r="2" fill="{accent}"/>'
        out += text(px, py, s, 15, "#B6C2D2")
        px += pw + 26
    h = py + 20 - y
    return box(x, y, w, height or h) + out, h


def core(W):
    m = margin(W)
    b = section(W, "02", "CORE ENGINEERING")
    y = 84
    if W == DESKTOP:
        gap = 28
        w = (W - 2 * m - gap) / 2
        gx = W / 2
        rows = []
        for a, c in ((MODULES[0], MODULES[1]), (MODULES[2], MODULES[3])):
            h = max(module(0, 0, w, a)[1], module(0, 0, w, c)[1])
            rows.append((y, h))
            b += module(m, y, w, a, h)[0] + module(m + w + gap, y, w, c, h)[0]
            y += h + gap
        svg, h = module(m, y, W - 2 * m, MODULES[4])
        b += svg
        # data bus between the modules
        bus = f"M{gx:.0f} 84V{y:.0f}"
        b += trace(bus, CYAN, 0, 5)
        for ry, rh in rows:
            b += f'<path d="M{gx - 14:.0f} {ry + 27:.0f}H{gx + 14:.0f}" stroke="{LINE}" stroke-width="1.5"/><circle cx="{gx:.0f}" cy="{ry + 27:.0f}" r="4" fill="{BLACK}" stroke="{CYAN}" stroke-width="2"/>'
        y += h
    else:
        for i, data in enumerate(MODULES):
            svg, h = module(m, y, W - 2 * m, data)
            b += svg
            y += h
            if i < len(MODULES) - 1:
                b += trace(f"M{W / 2:.0f} {y:.0f}V{y + 18:.0f}", CYAN, i * .7, 3)
                y += 18
    save("core", W, y + 28, "02 Core engineering. " + ". ".join(
        f"{t}: " + ", ".join([n for n, _ in tech] + pr) for t, _, tech, pr in MODULES) + ".", b)


def mindset(W):
    wide = W == DESKTOP
    m = margin(W)
    b = section(W, "03", "ENGINEERING MINDSET")
    x, y, n = m, 84, 0
    tallest = 62 + max(len(i) for *_, i in MINDSET) * 34
    for k, (title, color, w, items) in enumerate(MINDSET):
        w = w if wide else W - 2 * m
        h = tallest if wide else 62 + len(items) * 34
        b += box(x, y, w, h) + text(x + 18, y + 33, title, 17, color, True)
        for i, s in enumerate(items):
            iy = y + 68 + i * 34
            b += f'<rect class="led" style="animation-delay:{n * .3:.1f}s" x="{x + 18}" y="{iy - 10}" width="9" height="9" fill="{color}"/>' + text(x + 38, iy, s, 16)
            n += 1
        if wide:
            if k < 2:
                b += trace(f"M{x + w} {y + 27}H{x + w + 27}", CYAN, k * 1.2, 2.4) + f'<path d="M{x + w + 19} {y + 22}l6 5l-6 5" fill="none" stroke="{CYAN}" stroke-width="2"/>'
            x += w + 27
        else:
            y += h
            if k < 2:
                b += trace(f"M{W // 2} {y}V{y + 20}", CYAN, k * 1.2, 2.4) + f'<path d="M{W // 2 - 5} {y + 12}l5 6l5 -6" fill="none" stroke="{CYAN}" stroke-width="2"/>'
                y += 20
    save("mindset", W, (y + tallest if wide else y) + 28, "03 Engineering mindset. " + ". ".join(
        f"{t}: " + ", ".join(i) for t, _, _, i in MINDSET) + ".", b)


def operations(W):
    wide = W == DESKTOP
    m = margin(W)
    b = section(W, "04", "CURRENT OPERATIONS")
    y = 84
    for i, (state, color, s) in enumerate(OPERATIONS):
        lines = [s] if wide else wrap(s, 38)
        h = 50 if wide else 46 + len(lines) * 24
        b += box(m, y, W - 2 * m, h, 9)
        b += f'<rect class="led" style="animation-delay:{i * .5}s" x="{m + 18}" y="{y + 20}" width="10" height="10" fill="{color}"/>' + text(m + 40, y + 31, state, 15, color, True)
        if wide:
            tx = m + 150
            b += text(tx, y + 31, s, 17)
            start = tx + len(s) * 10.2 + 22
            b += trace(f"M{start:.0f} {y + 25}H{W - m - 26}", color, i * .7, 5) + f'<circle cx="{W - m - 22}" cy="{y + 25}" r="4" fill="{BLACK}" stroke="{color}" stroke-width="2"/>'
        else:
            for j, t in enumerate(lines):
                b += text(m + 40, y + 57 + j * 24, t, 16)
        y += h + 8
    save("operations", W, y + 20, "04 Current operations. " + ". ".join(f"{a}: {s}" for a, _, s in OPERATIONS) + ".", b)


def connect(W):
    wide = W == DESKTOP
    m = margin(W)
    b = section(W, "06", "ESTABLISH CONNECTION")
    size = 22 if wide else 17
    lines = ["Have an idea?", "Let's build something extraordinary."]
    for i, s in enumerate(lines):
        b += text(m, 106 + i * 32, s, size, WHITE, i == 0)
    bw = 236
    bx, by = (W - m - bw, 92) if wide else (m, 166)
    b += box(bx, by, bw, 54, 12, GRAPHITE, CYAN, 'stroke-width="1.5"') + icon("github", bx + 18, by + 16, 22, WHITE)
    b += text(bx + 52, by + 33, "atticoth", 18, WHITE, True) + f'<path d="M{bx + bw - 44} {by + 27}h22m-8 -8l8 8l-8 8" fill="none" stroke="{CYAN}" stroke-width="2"/>'
    save("connect", W, 174 if wide else 248, "06 Establish connection. Have an idea? Let's build something "
         "extraordinary. GitHub: atticoth.", b)


def footer(W):
    wide = W == DESKTOP
    scale = .3 if wide else .165
    parts = [("ATTICO", WHITE), (".SYS", CYAN), (" // ", VIOLET), ("NEXUS", WHITE)]
    widths = [lettering(t, 0, 0, scale, c)[1] + 19 * scale for t, c in parts]
    x = (W - sum(widths)) / 2
    H = 190 if wide else 172
    b = ""
    for (t, c), w in zip(parts, widths):
        b += lettering(t, x, 42, scale, c)[0]
        x += w
    b += text(W / 2, 112 if wide else 98, "ENGINEERING THE FUTURE.", 18 if wide else 16, LILAC, True, "middle")
    b += text(W / 2, 140 if wide else 124, "CODE // ARCHITECTURE // INNOVATION.", 16 if wide else 15, DIM, False, "middle")
    c = W / 2
    b += f'<path d="M{c - W * .4:.0f} {H - 24}H{c + W * .4:.0f}" stroke="{LINE}" stroke-width="1.5"/>'
    b += f'<path class="off" style="transform-origin:{c:.0f}px 0" d="M{c - W * .4:.0f} {H - 24}H{c + W * .4:.0f}" stroke="{CYAN}" stroke-width="2"/>'
    save("footer", W, H, "ATTICO.SYS // NEXUS. Engineering the future. Code, architecture, innovation.", b,
         ".off{animation:off 7s ease-in-out infinite}@keyframes off{0%,15%{transform:scaleX(1)}60%,75%{transform:scaleX(.04)}100%{transform:scaleX(1)}}")


if __name__ == "__main__":
    for width in (DESKTOP, MOBILE):
        for panel in (header, profile, core, mindset, operations, connect, footer):
            panel(width)
    print("Static panels written to assets/")
