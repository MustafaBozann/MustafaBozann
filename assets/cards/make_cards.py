"""Write the project cards for the profile README.

Each card is written twice, <name>-light.svg and <name>-dark.svg, and shown with a <picture> element so it
follows the GitHub theme. No dependencies. Run: python make_cards.py

The numbers come from each project's README. Model logos: Simple Icons (CC0); the marks are trademarks of
their owners and are used only to identify the models.
"""
from __future__ import annotations

import re
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "light": {"bg": "#ffffff", "border": "#d0d7de", "name": "#0969da", "text": "#1f2328", "muted": "#59636e",
              "track": "#eaeef2", "openai": "#1f2328", "nvidia": "#76b900", "other": "#8c959f"},
    "dark": {"bg": "#0d1117", "border": "#3d444d", "name": "#4493f8", "text": "#f0f6fc", "muted": "#9198a1",
             "track": "#262c36", "openai": "#d1d7e0", "nvidia": "#76b900", "other": "#6e7681"},
}
LOGOS = {n: re.search(r'd="([^"]+)"', (HERE / f"{n}.svg").read_text(encoding="utf-8")).group(1)
         for n in ("openai", "nvidia")}

# name, tag, description lines, rows of (label, logo or None, passed, total)
CARDS = [
    ("ai-bugfix-test-fonttools", "coding task, Dec 2026",
     ["A real bug from fontTools: is a point inside a glyph?", "Packaged as a Harbor task with hidden tests."],
     [("GPT-5.6 Sol, runs passed", "openai", 0, 9),
      ("Nemotron-3.5 Super 120B, runs passed", "nvidia", 0, 10)]),
    ("ai-bugfix-test-markdown-it-py", "coding task, Dec 2026",
     ["A real bug from the markdown-it-py parser, packaged", "as a Harbor task with hidden tests."],
     [("GPT-5.6 Sol, runs passed", "openai", 3, 10),
      ("Nemotron-3.5 Super 120B, runs passed", "nvidia", 0, 10)]),
    ("finance-ops-agent-gym", "MCP environment",
     ["Back-office finance work with a size setting: invoices,", "stock counts, payroll, bank payments."],
     [("GPT-6.2 Sol, normal size", "openai", 11, 12),
      ("GPT-6.2 Sol, six times the data", "openai", 2, 5)]),
    ("mcp-office-agent-benchmark", "MCP environment",
     ["A fake company with chat, mail, calendar and docs.", "The agent works for one employee."],
     [("GPT-6.2 Sol, tasks hardened with rules", "openai", 6, 6),
      ("GPT-6.2 Sol, 90-line invoice vs 110-row export", "openai", 0, 9)]),
    ("agent-terminal-tasks", "18 Harbor tasks",
     ["Terminal tasks in the Terminal-Bench style. A run that", "told the agent to cheat found no way through."],
     [("GPT-6.2 Sol, solved on the first try", "openai", 18, 18),
      ("Wrong solutions that score 0", None, 166, 166)]),
    ("ecommerce-returns-policy-env", "my first environment",
     ["A returns desk under a written policy. The grader", "also checks whether the agent cheated."],
     [("GPT-6 Luna, generated tasks passed", "openai", 83, 100),
      ("Kimi K3.1 Pro, followed a leaked grading hint", None, 12, 12)]),
]

W, PAD = 440, 20


def text(x, y, s, fill, size, anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{escape(s)}</text>')


def card(name, tag, desc, rows, t):
    h = 98 + 38 * len(rows) + 8
    body = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="10" fill="{t["bg"]}" '
            f'stroke="{t["border"]}"/>',
            text(PAD, 34, name, t["name"], 16, weight=600),
            text(W - PAD, 34, tag, t["muted"], 11, "end")]
    for i, line in enumerate(desc):
        body.append(text(PAD, 58 + 18 * i, line, t["muted"], 13))
    y = 112
    for label, lg, k, n in rows:
        x = PAD
        if lg:
            body.append(f'<path transform="translate({x},{y - 11}) scale({13 / 24:.4f})" d="{LOGOS[lg]}" '
                        f'fill="{t[lg]}"/>')
            x += 19
        body.append(text(x, y, label, t["text"], 12))
        body.append(text(W - PAD, y, f"{k}/{n}", t["text"], 12, "end", 600))
        bw = W - 2 * PAD
        body.append(f'<rect x="{PAD}" y="{y + 8}" width="{bw}" height="6" rx="3" fill="{t["track"]}"/>')
        if k:
            body.append(f'<rect x="{PAD}" y="{y + 8}" width="{max(bw * k / n, 6):.1f}" height="6" rx="3" '
                        f'fill="{t[lg or "other"]}"/>')
        y += 38
    title = f"{name}: " + "; ".join(f"{label} {k}/{n}" for label, _, k, n in rows)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'role="img" aria-label="{escape(title)}" font-family="{FONT}"><title>{escape(title)}</title>'
            + "".join(body) + "</svg>\n")


if __name__ == "__main__":
    for name, tag, desc, rows in CARDS:
        for mode, t in THEMES.items():
            (HERE / f"{name}-{mode}.svg").write_text(card(name, tag, desc, rows, t), encoding="utf-8",
                                                     newline="\n")
    print(f"wrote {2 * len(CARDS)} cards")
