"""Render README SVG cards from data/contributions.json.  STATIC=1 -> final frame only."""
import datetime as dt
import json
import os
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cards"
STATIC = os.getenv("STATIC") == "1"

INK, MUTED, PAPER, LINE = "#efe7d8", "#9a917f", "#111013", "#2a2622"
BLUE, RED, YELLOW = "#c8102e", "#c8102e", "#c9a227"
GOLD, CARD = "#c9a227", "#18161a"
SERIF = "'Yu Mincho','Hiragino Mincho ProN','Noto Serif CJK JP','MS Mincho',serif"
SANS = "-apple-system,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono','Cascadia Code',Consolas,monospace"
W = 840

BASE_CSS = f"""
text{{font-family:{SANS};fill:{INK}}}
.mono{{font-family:{MONO}}}
.jp{{font-family:{SERIF}}}
@keyframes slash{{0%{{stroke-dashoffset:900;opacity:1}}60%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:.0}}}}
@keyframes petal{{0%{{transform:translate(0,-20px) rotate(0)}}100%{{transform:translate(-120px,320px) rotate(540deg)}}}}
.muted{{fill:{MUTED}}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.2)}}to{{opacity:1;transform:none}}}}
@keyframes grow{{from{{transform:scaleY(0)}}to{{transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes pulse{{0%{{r:4;opacity:1}}100%{{r:12;opacity:0}}}}
@keyframes swing{{0%{{opacity:0;transform:translateY(60px) rotate(-6deg)}}70%{{opacity:1;transform:translateY(-6px) rotate(1deg)}}100%{{transform:none}}}}
.a{{animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.8,.2,1)}}
.fb{{transform-box:fill-box;transform-origin:center}}
.bar{{transform-box:fill-box;transform-origin:bottom}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""
if STATIC:
    BASE_CSS += "*{animation:none!important}"


def svg(h, body, extra_css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f"<style>{BASE_CSS}{extra_css}</style>"
            f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="14" fill="{PAPER}" stroke="{LINE}"/>'
            f"{body}</svg>")


def anim(name, dur, delay):
    return f'style="animation:{name} {dur}s cubic-bezier(.2,.8,.2,1) {delay:.2f}s both"'


def load_days():
    cal = json.loads((ROOT / "data/contributions.json").read_text("utf-8"))
    cal = cal["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [[(dt.date.fromisoformat(d["date"]), d["contributionCount"]) for d in w["contributionDays"]]
             for w in cal["weeks"]]
    return cal["totalContributions"], weeks


def stats(weeks):
    days = [d for w in weeks for d in w]
    active = sum(1 for _, c in days if c)
    best_streak = cur = 0
    for _, c in days:
        cur = cur + 1 if c else 0
        best_streak = max(best_streak, cur)
    busiest = max(days, key=lambda x: x[1])
    months = Counter()
    for d, c in days:
        months[(d.year, d.month)] += c
    return active, best_streak, busiest, months


def hero():
    chips = ["Python", "FastAPI", "Django", "React", "TypeScript", "PostgreSQL", "Redis", "Docker", "LLM"]
    x, chip_svg = 40, []
    for i, c in enumerate(chips):
        w = 16 + len(c) * 8
        chip_svg.append(f'<g {anim("rise", .5, 1.4 + i * .06)}><rect x="{x}" y="196" width="{w}" height="28" rx="4" '
                        f'fill="{CARD}" stroke="{LINE}"/><text x="{x + w / 2}" y="215" font-size="13" text-anchor="middle" '
                        f'class="mono">{c}</text></g>')
        x += w + 8
    petals = "".join(
        f'<path d="M0 0c4-6 12-6 12 0s-8 10-12 0z" fill="#e8a0ae" opacity=".75" class="a" '
        f'style="animation:petal {7 + i % 4}s {i * 1.3:.1f}s linear infinite" transform="translate({430 + i * 55} -10)"/>'
        for i in range(7)) if not STATIC else ""
    body = f"""
<defs><linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="{INK}"/><stop offset=".45" stop-color="{INK}"/>
<stop offset=".5" stop-color="{GOLD}"/><stop offset=".55" stop-color="{INK}"/><stop offset="1" stop-color="{INK}"/>
{'' if STATIC else '<animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;1 0" keyTimes="0;.35;1" dur="5s" begin="2s" repeatCount="indefinite"/>'}
</linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="{RED}" stop-opacity=".9"/><stop offset="1" stop-color="{RED}" stop-opacity=".75"/></radialGradient></defs>
<circle cx="690" cy="140" r="96" fill="url(#sun)" {anim("fade", 1.2, 0)}/>
<g fill="#0b0a0c" {anim("rise", 1, .5)}>
<path d="M664 74 Q690 40 716 74 Q702 60 690 62 Q678 60 664 74Z" fill="{GOLD}"/>
<path d="M674 92 Q674 70 690 68 Q706 70 706 92 L712 98 L668 98Z"/>
<circle cx="690" cy="104" r="11"/>
<path d="M650 124 Q690 108 730 124 L742 150 L722 156 L716 140 L664 140 L658 156 L638 150Z"/>
<path d="M666 138 L714 138 L716 176 L664 176Z"/>
<path d="M662 172 L718 172 L738 236 L642 236Z"/>
<path d="M670 176 L676 236 L670 236Z" fill="#2a2326"/>
<path d="M710 176 L704 236 L710 236Z" fill="#2a2326"/>
<path d="M718 150 L724 146 L728 152 L722 156Z"/>
<g transform="rotate(-38 724 150)"><rect x="722" y="58" width="4" height="92" rx="1" fill="#d9d4cc"/><rect x="719" y="148" width="10" height="3" fill="{GOLD}"/><rect x="721.5" y="151" width="5" height="18" fill="#0b0a0c"/></g>
<path d="M668 160 L644 214 L650 216 L674 166Z"/>
</g>
<g>{petals}</g>
<line x1="610" y1="236" x2="800" y2="40" stroke="{INK}" stroke-width="2.5" stroke-dasharray="900" opacity="0" class="a" style="animation:slash .9s 1s both"/>
<text x="40" y="56" font-size="14" class="mono muted" {anim("fade", .6, 0)}>~/tastanbai $ whoami</text>
<text x="40" y="108" font-size="46" font-weight="700" {anim("rise", .7, .15)}>Tastanbek</text>
<g {anim("rise", .7, .3)}><text x="40" y="158" font-size="46" font-weight="700" fill="url(#shine)">Baidullayev</text></g>
<text x="330" y="158" font-size="15" class="muted" {anim("rise", .6, .5)}>Fullstack · Python / FastAPI / React</text>
{''.join(chip_svg)}
<g {anim("fade", .6, 2)}>
<circle cx="46" cy="258" r="4" fill="{RED}" class="a" style="animation:pulse 1.6s 2.4s infinite"/>
<circle cx="46" cy="258" r="4" fill="{RED}"/>
<text x="60" y="263" font-size="14" class="muted">Path: Scano — media &amp; social monitoring · ERP &amp; automation · Astana, KZ</text></g>"""
    return svg(290, body)


def graph(weeks):
    cell, gap, x0, y0 = 12, 3, 32, 46
    mx = max(c for w in weeks for _, c in w) or 1
    shades = ["#221f22", "#5a1420", "#8a1426", "#b3122b", "#e0213f"]
    rects = []
    for wi, w in enumerate(weeks):
        for d, c in w:
            lvl = 0 if c == 0 else min(4, 1 + int(3 * c / mx + .5))
            rects.append(f'<rect class="a fb" style="animation:pop .35s {.2 + wi * .022:.3f}s both" x="{x0 + wi * (cell + gap)}" '
                         f'y="{y0 + d.weekday() * (cell + gap)}" width="{cell}" height="{cell}" rx="3" fill="{shades[lvl]}"/>')
    total = sum(c for w in weeks for _, c in w)
    body = (f'<text x="32" y="30" font-size="15" font-weight="600">{total} contributions in the last year</text>'
            f'<text x="808" y="30" font-size="13" text-anchor="end" class="muted mono">github.com/Tastanbai</text>' + "".join(rects))
    return svg(y0 + 7 * (cell + gap) + 22, body)


def months_card(months, active, best_streak, busiest):
    keys = sorted(months)[-12:]
    names = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    mx = max(months[k] for k in keys) or 1
    best = max(keys, key=lambda k: months[k])
    bw, gap, x0, base, hmax = 34, 16, 32, 210, 140
    bars = []
    for i, k in enumerate(keys):
        h = max(3, hmax * months[k] / mx)
        x = x0 + i * (bw + gap)
        col = RED if k == best else "#3a332c"
        bars.append(f'<rect class="a bar" style="animation:grow .7s {.2 + i * .07:.2f}s both" x="{x}" y="{base - h:.1f}" '
                    f'width="{bw}" height="{h:.1f}" rx="5" fill="{col}"/>'
                    f'<text x="{x + bw / 2}" y="{base + 20}" font-size="12" text-anchor="middle" class="muted">{names[k[1] - 1]}</text>')
        if k == best:
            bars.append(f'<text x="{x + bw / 2}" y="{base - h - 8:.1f}" font-size="13" font-weight="700" fill="{BLUE}" '
                        f'text-anchor="middle" style="fill:{BLUE};animation:pop .4s 1.2s both" class="a fb">{months[k]}</text>')
    sx = 650
    stat = lambda y, v, label, d: (f'<g {anim("rise", .5, d)}><text x="{sx}" y="{y}" font-size="30" font-weight="700">{v}</text>'
                                   f'<text x="{sx}" y="{y + 20}" font-size="13" class="muted">{label}</text></g>')
    body = (f'<text x="32" y="34" font-size="15" font-weight="600">Monthly activity</text>' + "".join(bars)
            + f'<line x1="626" y1="56" x2="626" y2="228" stroke="{LINE}"/>'
            + stat(86, best_streak, "day best streak", 1.0)
            + stat(146, active, "active days", 1.15)
            + stat(206, busiest[1], f"best day · {busiest[0]:%b %d, %Y}", 1.3))
    return svg(250, body)


TILES = [
    ("build", RED, "BUILD", "Scano", "Media & social monitoring: FastAPI, React, scrapers for 10+ platforms, LLM analyst"),
    ("automate", GOLD, "AUTOMATE", "ERP · 1C", "ERP, timesheets with 1C export, safety testing, school systems for 10k+ users"),
    ("ai", "#e8a0ae", "AI", "LLM", "Claude / OpenAI API, Whisper, assistants; daily work with Claude Code"),
]


def tile(i, key, col, tag, title, text):
    tw, th = 270, 220
    words, lines, line = text.split(), [], ""
    for w_ in words:
        if len(line) + len(w_) > 28:
            lines.append(line)
            line = w_
        else:
            line = (line + " " + w_).strip()
    lines.append(line)
    tspans = "".join(f'<tspan x="22" dy="{0 if j == 0 else 19}">{escape(l)}</tspan>' for j, l in enumerate(lines))
    d = .2 + i * .18
    body = f"""<g class="a" style="animation:swing .9s {d:.2f}s both;transform-origin:50% 100%">
<rect x="1" y="1" width="{tw - 2}" height="{th - 2}" rx="16" fill="{PAPER}" stroke="{LINE}"/>
<rect x="16" y="1" width="{tw - 32}" height="4" rx="2" fill="{col}"/>
<circle cx="{tw - 30}" cy="34" r="6" fill="{col}"/>
<circle cx="{tw - 30}" cy="34" r="6" fill="none" stroke="{col}" class="a" style="animation:pulse 2s {d + 1:.2f}s infinite"/>
<text x="22" y="40" font-size="13" font-weight="700" class="mono jp" fill="{col}" style="fill:{col}">{tag}</text>
<text x="22" y="86" font-size="30" font-weight="700">{escape(title)}</text>
<text x="22" y="120" font-size="14" class="muted">{tspans}</text></g>"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{tw}" height="{th}" viewBox="0 0 {tw} {th}">'
            f"<style>{BASE_CSS}</style>{body}</svg>")


def main():
    OUT.mkdir(exist_ok=True)
    total, weeks = load_days()
    active, best_streak, busiest, months = stats(weeks)
    files = {"hero.svg": hero(), "graph.svg": graph(weeks),
             "months.svg": months_card(months, active, best_streak, busiest)}
    for i, t in enumerate(TILES):
        files[f"tile-{t[0]}.svg"] = tile(i, *t)
    for name, content in files.items():
        (OUT / name).write_text(content, "utf-8")
    print(f"rendered {len(files)} cards, total={total}, active={active}, streak={best_streak}")


if __name__ == "__main__":
    main()
