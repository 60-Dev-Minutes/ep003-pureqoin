#!/usr/bin/env python3
"""Render the Ep003 benchmark charts (SVG in HTML -> PNG via headless Chrome).

Reads the published result files, so re-run it when a benchmark run finishes:
    python3 assets/make_charts.py [path/to/pureqoin/benchmarks/results]

Writes assets/chart-laptop.{html,png} and assets/chart-oracle.{html,png}
(1600 x 900, plus @2x copies).
"""
import csv, json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[1] / "pureqoin" / "benchmarks" / "results"
LAPTOP_RUN, ORACLE_RUN = "tvk2-20261209", "oci-20261209"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# brand: ground, panel, ink, muted ink, rule; orange ramp light -> dark (validated:
# validate_palette.js "#f39a66,#e2520a,#9e3400" --surface #f7f7f8 passes; the
# lightest step is under 3:1, so every line is direct-labelled in text ink)
BG, PANEL, INK, MUTE, RULE, GRID = "#e9eaec", "#f7f7f8", "#0d0d0e", "#55585e", "#c9cbcf", "#dcdde0"
RAMP = {100: "#f39a66", 500: "#e2520a", 1000: "#9e3400"}

HEAD = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{{title}}</title>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;700&display=swap" rel="stylesheet">
<style>html,body{{{{margin:0;background:{BG}}}}}
svg{{{{display:block;width:1600px;height:900px;font-family:Geist,ui-sans-serif,system-ui,sans-serif}}}}
.kick{{{{font-size:21px;font-weight:500;fill:#c23a00}}}}
.title{{{{font-size:42px;font-weight:700;fill:{INK};letter-spacing:-.02em}}}}
.sub{{{{font-size:20px;fill:{MUTE}}}}}
.ax{{{{font-size:17px;fill:{MUTE}}}}}
.axb{{{{font-size:18px;font-weight:500;fill:{INK}}}}}
.val{{{{font-size:19px;font-weight:500;fill:{INK}}}}}
.big{{{{font-size:24px;font-weight:700;fill:{INK}}}}}
.note{{{{font-size:16px;fill:{MUTE}}}}}
</style></head><body>"""


def fmt_s(ms):
    if ms >= 60_000:
        return f"{ms / 60_000:.0f} min"
    return f"{ms / 1000:.1f} s"


def header(kicker, title, sub):
    return (f'<text x="80" y="78" class="kick">{kicker}</text>'
            f'<text x="80" y="126" class="title">{title}</text>'
            f'<text x="80" y="162" class="sub">{sub}</text>')


def footer(left, right="pureqoin.com"):
    return (f'<line x1="80" y1="826" x2="1520" y2="826" stroke="{RULE}" stroke-width="1.5"/>'
            f'<text x="80" y="860" class="note">{left}</text>'
            f'<text x="1520" y="860" class="axb" text-anchor="end" style="font-size:17px">{right}</text>')


def laptop():
    rows = [r for r in csv.DictReader(open(RES / LAPTOP_RUN / "l1_summary.csv"))]
    v4 = [r for r in rows if r["validators"] == "4"]
    clean = [r for r in v4 if float(r["loss_pct"]) == 0]
    lossy = {int(float(r["rate"])): float(r["p95_ms"]) for r in v4 if float(r["loss_pct"]) > 0}
    series = {}
    for r in clean:
        series.setdefault(int(float(r["rate"])), []).append((int(r["rtt_ms"]), float(r["p95_ms"]), r["stable"] == "True"))
    for v in series.values():
        v.sort()

    X0, X1, Y0, Y1 = 200, 1240, 690, 260          # plot box (Y0 = 0 s baseline)
    YMAX = 3000
    sx = lambda ms: X0 + (X1 - X0) * ms / 150
    sy = lambda v: Y0 - (Y0 - Y1) * v / YMAX
    out = [f'<rect x="80" y="196" width="1440" height="610" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="1.5"/>']
    for s in range(0, 4):                         # recessive grid
        y = sy(s * 1000)
        out.append(f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="{GRID if s else RULE}" stroke-width="{1 if s else 1.5}"/>')
        out.append(f'<text x="{X0 - 18}" y="{y + 6}" class="ax" text-anchor="end">{s} s</text>')
    ticks = {0: "no delay", 20: "nearby cities", 80: "across a continent", 150: "between continents"}
    for ms, lab in ticks.items():
        x = sx(ms)
        out.append(f'<line x1="{x}" y1="{Y0}" x2="{x}" y2="{Y0 + 8}" stroke="{RULE}" stroke-width="1.5"/>')
        anchor = "start" if ms == 0 else "middle"
        out.append(f'<text x="{x}" y="{Y0 + 32}" class="axb" text-anchor="{anchor}">{ms} ms</text>'
                   f'<text x="{x}" y="{Y0 + 54}" class="ax" text-anchor="{anchor}">{lab}</text>')
    out.append(f'<text x="{X0 - 18}" y="{Y1 - 24}" class="ax" text-anchor="start" dx="-96">p95 to final</text>')
    # lines (lightest first so the darkest sits on top), 2px surface ring on markers
    ends = []
    for rate in sorted(series):
        pts = series[rate]
        c = RAMP[rate]
        d = "M" + " L".join(f"{sx(a):.1f} {sy(b):.1f}" for a, b, _ in pts)
        out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>')
        for a, b, _ in pts:
            out.append(f'<circle cx="{sx(a):.1f}" cy="{sy(b):.1f}" r="7" fill="{c}" stroke="{PANEL}" stroke-width="2.5"/>')
        ends.append((rate, pts[-1][1], pts[0][1]))
    # direct labels at the right end, nudged apart if closer than 30 px
    ys = {}
    for rate, last, _ in sorted(ends, key=lambda e: -e[1]):
        y = sy(last) + 7
        prev = [v for v in ys.values() if abs(v - y) < 30]
        if prev:
            y = max(prev) + 30
        ys[rate] = y
    for rate, last, first in ends:
        out.append(f'<text x="{X1 + 22}" y="{ys[rate]}" class="val">{rate:,} / s · {fmt_s(last)}</text>')
    r1000 = series[1000][0]
    out.append(f'<text x="{sx(0) + 14}" y="{sy(r1000[1]) - 16}" class="val">{fmt_s(r1000[1])}</text>')
    out.append(f'<text x="{X1 + 22}" y="{Y1 + 6}" class="ax">offered payments</text>'
               f'<text x="{X1 + 22}" y="{Y1 + 28}" class="ax">per second · p95 at 150 ms</text>')
    unstable = all(not s for _, _, s in series[1000])
    note = ("All payments admitted and finalized in every run. "
            + ("At 1,000 / s the backlog grows slowly (marked not stable). " if unstable else "")
            + (f"With 1 % packet loss at 20 ms: {', '.join(fmt_s(lossy[k]) for k in sorted(lossy))}." if lossy else ""))
    out.append(f'<text x="{X1 + 22}" y="{Y0 - 70}" class="note">SEPA Instant must</text>'
               f'<text x="{X1 + 22}" y="{Y0 - 48}" class="note">finish within 10 s.</text>')
    svg = ('<svg viewBox="0 0 1600 900" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Laptop benchmark: p95 time to final by added network delay for 100, 500 and 1,000 payments per second">'
           + header("Laptop benchmark · 4 validators", "Final in under 3 seconds, even between continents",
                    "95 % of payments were final within this time · simulated network delay · 10-minute runs at each rate")
           + "".join(out)
           + f'<text x="200" y="786" class="note">{note}</text>'
           + footer(f"One laptop (Apple M4 Max), four validator processes, network delay simulated. Run {LAPTOP_RUN}.")
           + "</svg>")
    return svg


def oracle():
    base = RES / ORACLE_RUN
    cells = {}
    for rtt_dir in sorted(base.glob("v4-rtt*")):
        rtt = int(rtt_dir.name.split("rtt")[1])
        for rd in rtt_dir.glob("rate*"):
            f = rd / "summary.json"
            if f.exists():
                d = json.load(open(f))
                cells[(rtt, int(rd.name[4:]))] = d
    rates = sorted({r for (t, r) in cells if t == 0})
    X0, X1, Y0, Y1 = 200, 1180, 700, 250
    YMAX = max(rates) if rates else 500
    sy = lambda v: Y0 - (Y0 - Y1) * v / YMAX
    gw = (X1 - X0) / max(len(rates), 1)
    bw = min(88, gw / 3)
    out = [f'<rect x="80" y="196" width="1440" height="610" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="1.5"/>']
    for v in range(0, YMAX + 1, 100):
        y = sy(v)
        out.append(f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="{GRID if v else RULE}" stroke-width="{1 if v else 1.5}"/>')
        out.append(f'<text x="{X0 - 18}" y="{y + 6}" class="ax" text-anchor="end">{v}</text>')
    out.append(f'<text x="{X0 - 18}" y="{Y1 - 24}" class="ax" text-anchor="start" dx="-96">payments / s</text>')
    for i, rate in enumerate(rates):
        d = cells[(0, rate)]
        fin = d["tps"]["finalized_in_window"]
        p95 = d["latency_ms_offer_to_final"]["p95"]
        cx = X0 + gw * (i + .5)
        xo, xf = cx - bw - 1, cx + 1                # 2px surface gap between the pair
        r = 4
        # offered: outline only; finalized: solid ink. rounded data-end, square at baseline
        def bar(x, v, fill, stroke):
            top = sy(v)
            h = Y0 - top
            return (f'<path d="M{x} {Y0} V{top + r} Q{x} {top} {x + r} {top} H{x + bw - r} Q{x + bw} {top} {x + bw} {top + r} V{Y0} Z" '
                    f'fill="{fill}" stroke="{stroke}" stroke-width="{2 if stroke != "none" else 0}"/>' if h > r else
                    f'<rect x="{x}" y="{top}" width="{bw}" height="{max(h, 2)}" fill="{fill if fill != "none" else stroke}"/>')
        out.append(bar(xo, rate, "none", MUTE))
        out.append(bar(xf, fin, INK, "none"))
        out.append(f'<text x="{xf + bw / 2}" y="{sy(fin) - 12}" class="val" text-anchor="middle">{fin:.0f}</text>')
        out.append(f'<text x="{cx}" y="{Y0 + 32}" class="axb" text-anchor="middle">{rate} offered</text>'
                   f'<text x="{cx}" y="{Y0 + 56}" class="ax" text-anchor="middle">p95 {fmt_s(p95)}</text>')
    # legend (two series)
    lx = X1 - 300
    out.append(f'<rect x="{lx}" y="214" width="22" height="16" rx="3" fill="none" stroke="{MUTE}" stroke-width="2"/>'
               f'<text x="{lx + 32}" y="228" class="ax">offered</text>'
               f'<rect x="{lx + 130}" y="214" width="22" height="16" rx="3" fill="{INK}"/>'
               f'<text x="{lx + 162}" y="228" class="ax">finalized</text>')
    # side panel: what happened + other delays measured so far
    px = 1230
    side = [f'<text x="{px}" y="262" class="big">Keeps up at 100 / s</text>',
            f'<text x="{px}" y="292" class="ax">Above that, 1-core servers drop</text>',
            f'<text x="{px}" y="316" class="ax">network messages and finality</text>',
            f'<text x="{px}" y="340" class="ax">falls behind instead of levelling off.</text>',
            f'<text x="{px}" y="364" class="ax">No node crashed or restarted.</text>',
            f'<text x="{px}" y="420" class="axb">With added delay, 100 / s</text>']
    y = 450
    for (rtt, rate), d in sorted(cells.items()):
        if rtt == 0 or rate != 100:
            continue
        side.append(f'<text x="{px}" y="{y}" class="ax">{rtt} ms: {d["tps"]["finalized_in_window"]:.0f} / s, p95 {fmt_s(d["latency_ms_offer_to_final"]["p95"])}</text>')
        y += 26
    pending = [t for t in (20, 80, 150) if (t, 100) not in cells]
    if pending:
        side.append(f'<text x="{px}" y="{y}" class="ax">{", ".join(map(str, pending))} ms: running</text>')
    out += side
    svg = ('<svg viewBox="0 0 1600 900" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Oracle free servers: offered versus finalized payments per second at 100, 200, 300 and 500 offered">'
           + header("Four free cloud servers · 1 core each", "Real network: keeps up at 100 payments a second",
                    "Finalized payments per second vs offered, no added delay · 5-minute runs")
           + "".join(out)
           + footer(f"Oracle Cloud Always Free, VM.Standard.A1.Flex 1 OCPU / 6 GB, one region, one validator per server. Run {ORACLE_RUN}.")
           + "</svg>")
    return svg


def render(name, svg, title):
    html = HERE / f"{name}.html"
    html.write_text(HEAD.format(title=title) + svg + "</body></html>")
    two = HERE / f"{name}@2x.png"
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=1600,900",
                    "--force-device-scale-factor=2", "--virtual-time-budget=5000",
                    f"--screenshot={two}", f"file://{html}"], check=True, capture_output=True)
    subprocess.run(["sips", "-Z", "1600", str(two), "--out", str(HERE / f"{name}.png")], check=True, capture_output=True)
    print("wrote", HERE / f"{name}.png")


if __name__ == "__main__":
    render("chart-laptop", laptop(), "PureQoin laptop benchmark")
    render("chart-oracle", oracle(), "PureQoin on four free cloud servers")
