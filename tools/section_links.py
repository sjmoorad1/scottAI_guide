"""Regenerate SECTION_LINKS.md from index.html headings.

Run after any change to sections, steps, topics or tabs:
    ../venv/bin/python tools/section_links.py      (needs beautifulsoup4)
"""
import copy
import datetime
import pathlib

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://sjmoorad1.github.io/scottAI_guide/"


def _text(h, os_name):
    """Visible heading text as one OS view shows it."""
    h = copy.copy(h)
    for span in h.select(".os-text[data-mac][data-windows]"):
        span.replace_with(span[f"data-{os_name}"])
    other = "windows" if os_name == "mac" else "mac"
    for span in h.select(f".os-specific.{other}"):
        span.decompose()
    return " ".join(h.get_text("", strip=False).split())


def heading_text(h, el=None):
    """Heading text; where the views differ, 'Mac text (Mac) / Windows text (Windows): shared rest'."""
    m, w = _text(h, "mac"), _text(h, "windows")
    if m == w:
        text = m
    else:
        (mp, _, mr), (wp, _, wr) = m.partition(":"), w.partition(":")
        text = f"{mp} (Mac) / {wp} (Windows):{mr}" if mr == wr and mr else f"{m} (Mac) / {w} (Windows)"
    classes = (el or h).get("class") or []
    if "os-specific" in classes:
        text += " (Mac only)" if "mac" in classes else " (Windows only)" if "windows" in classes else ""
    return text


def main():
    soup = BeautifulSoup((ROOT / "index.html").read_text(encoding="utf-8"), "html.parser")
    out = [
        "# Agentic AI Setup Guide - Section Links",
        "",
        f"Base URL: `{BASE}`",
        "",
        f"Generated {datetime.date.today()} by tools/section_links.py from index.html headings. "
        "Links work in both the Mac and Windows views; step numbers differ where Windows skips a step.",
        "",
        "## Main Sections",
        "",
    ]
    sections = soup.select("section[id]")
    for s in sections:
        h2 = s.find("h2")
        out += [f"**{heading_text(h2) if h2 else s['id']}**", f"{BASE}#{s['id']}", ""]
    for s in sections:
        h2 = s.find("h2")
        items = []
        for el in s.select("[id]"):
            if (el is s or el.name in ("span", "input", "button", "svg", "use") or el["id"].endswith("-status")
                    or "tab-content" in (el.get("class") or [])):  # tabs are named in Reference Tabs below
                continue
            h = el if el.name in ("h3", "h4") else el.find(["h3", "h4"])
            if not h:
                continue
            items.append((heading_text(h, el), el["id"]))
        if items:
            out += ["---", "", f"## {heading_text(h2) if h2 else s['id']}", ""]
            for title, anchor in items:
                out += [f"**{title}**", f"{BASE}#{anchor}", ""]
    tabs = soup.select("[data-tab]")
    if tabs:
        out += ["---", "", "## Reference Tabs", ""]
        seen = set()
        for b in tabs:
            tid = f"tab-{b['data-tab']}"
            if tid in seen or not soup.find(id=tid):
                continue
            seen.add(tid)
            out += [f"**{b.get_text(' ', strip=True)}**", f"{BASE}#{tid}", ""]
    (ROOT / "SECTION_LINKS.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"SECTION_LINKS.md: {sum(1 for line in out if line.startswith(BASE))} links")


if __name__ == "__main__":
    main()
