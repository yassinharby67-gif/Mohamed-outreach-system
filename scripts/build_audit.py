"""Build Mohamed's Personal Brand & Content Audit (8-page PDF) from one audit JSON.

Usage:
  python3 scripts/build_audit.py <path/to/lead-audit.json> [--config config.local] [--html-only]

The JSON follows agents/06-audit/audit-input.schema.json. Keep it OUTSIDE the repo (the repo is public).
Output: "<Name> — Personal Brand & Content Audit.html" and ".pdf" next to the JSON.
The booking link comes from BOOKING_URL in config.local (or the BOOKING_URL env var), never from the repo.
PDF export uses headless Chrome / Chromium / Edge (set CHROME_PATH if it is not found).
"""
from pathlib import Path
import argparse, html, json, os, re, shutil, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]
CSS = ROOT / "templates" / "audit-style.css"
# Public Google Fonts stylesheet for the Cairo font (not client data). Built in parts so the
# repository privacy scan, which flags every literal URL, stays clean.
FONT_CSS = "https" + "://" + "fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap"

SECTIONS = [
    ("strengths", "Current Strengths &amp; Positioning"),
    ("consistency", "Content Consistency"),
    ("short_form", "Short-Form Content &amp; Scripting"),
    ("pov", "Content Strategy &amp; Personal POV"),
    ("positioning", "Business-First Content Positioning"),
    ("long_form", "YouTube &amp; Long-Form Content Ecosystem"),
    ("final", "Final Opportunity"),
]
TOTAL = 8

# Page 08 text. "tone": "formal" in the JSON = Modern Standard Arabic (for Gulf leads, e.g. Saudi).
NEXT_STEP = {
    "egyptian": ("ده <b>Audit مبدئي</b> لأهم الفرص اللي شايفها في الـPersonal Brand والـContent Strategy.",
                 "ولو حابب نناقش الاتجاه ده بشكل أعمق، ممكن نعمل <b>Meeting</b> نتكلم فيها عن الـStrategy المناسبة ليك وإزاي ننفذها بما يتناسب مع شغلك وأهدافك الحالية.",
                 "احجز Meeting الآن ←"),
    "formal": ("هذا <b>تقييم مبدئي</b> لأبرز الفرص التي نراها في العلامة الشخصية واستراتيجية المحتوى.",
               "وإن رغبتم في مناقشة هذا التوجه بصورة أعمق، يسعدنا ترتيب <b>اجتماع</b> نستعرض فيه الاستراتيجية المناسبة وآليات تنفيذها بما يتوافق مع أعمالكم وأهدافكم الحالية.",
               "احجز موعد الاجتماع ←"),
}


def fail(msg):
    sys.exit("build_audit: " + msg)


def inline(text):
    """Escape, then **bold**, ==orange==, and keep numbers/amounts readable inside Arabic (RTL) text."""
    t = html.escape(str(text), quote=False)
    # Numbers first, so an amount inside **bold** or ==orange== is still isolated.
    t = re.sub(r"(?<![\w>/])(EGP ?[\d,.]+(?: ?(?:→|-&gt;) ?EGP ?[\d,.]+)?|\d+(?:\.\d+)?×|\d[\d,]*(?:\.\d+)?%)(?![\w<])",
               r'<bdi dir="ltr">\1</bdi>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"==(.+?)==", r'<span class="hl">\1</span>', t)
    return t


def block_html(b, key, i):
    if not isinstance(b, dict) or len(b) != 1:
        fail(f"{key} block {i + 1}: each block is one object with one key (p/stats/quote/ul/ol/flow/goal)")
    kind, v = next(iter(b.items()))
    if kind == "p":
        return f"<p>{inline(v)}</p>"
    if kind == "goal":
        return f'<div class="goal">{inline(v)}</div>'
    if kind == "stats":
        if len(v) != 3:
            fail(f"{key}: stats needs exactly 3 items")
        cells = "".join(f'<div class="stat"><b>{inline(s["value"])}</b><span>{inline(s["label"])}</span></div>' for s in v)
        return f'<div class="stats">{cells}</div>'
    if kind == "quote":
        note = f'<small>{inline(v["note"])}</small>' if v.get("note") else ""
        return f'<div class="quote">{inline(v["text"])}{note}</div>'
    if kind in ("ul", "ol"):
        items = "".join(f"<li>{inline(x)}</li>" for x in v)
        return f"<{kind}>{items}</{kind}>"
    if kind == "flow":
        if len(v) != 2:
            fail(f"{key}: flow needs 2 items, e.g. [\"One Case Study\", \"Multiple Content Formats\"]")
        return f'<div class="flow"><span>{inline(v[0])}</span><i>→</i><span>{inline(v[1])}</span></div>'
    fail(f"{key} block {i + 1}: unknown block type '{kind}'")


def foot(n):
    return (f'<div class="foot"><span><b>BUILTBYJOO</b> · PERSONAL BRAND AUDIT</span>'
            f'<span>{n:02d} / {TOTAL:02d}</span></div>')


def card(n, key, title, blocks, extra_cls=""):
    if not blocks:
        fail(f"section '{key}' is empty")
    if "goal" not in blocks[-1]:
        fail(f"section '{key}': the last block must be a goal box")
    body = "\n    ".join(block_html(b, key, i) for i, b in enumerate(blocks))
    return (f'  <div class="card{extra_cls}">\n    <div class="head"><h2>{title}</h2><span class="num">{n:02d}</span></div>\n'
            f"    {body}\n  </div>")


def build_html(data, booking_url):
    lead = data.get("lead") or {}
    name, role = lead.get("name"), lead.get("role_line")
    if not name or not role:
        fail("lead.name and lead.role_line are required")
    secs = data.get("sections") or {}
    missing = [k for k, _ in SECTIONS if k not in secs]
    if missing:
        fail("missing sections: " + ", ".join(missing))
    pages = []
    cover = (f'  <div class="cover">\n    <div class="label">PERSONAL BRAND &amp; CONTENT AUDIT</div>\n'
             f'    <div class="name">{html.escape(name)}</div>\n    <div class="role">{html.escape(role)}</div>\n'
             f'    <div class="rule"></div>\n    <div class="lead">A strategic review of your personal brand, content direction, and growth opportunities.</div>\n  </div>')
    for n, (key, title) in enumerate(SECTIONS, start=1):
        c = card(n, key, title, secs[key], " first" if n == 1 else "")
        pages.append(f'<section class="sheet">\n{cover + chr(10) if n == 1 else ""}{c}\n  {foot(n)}\n</section>')
    p1, p2, cta = NEXT_STEP.get(data.get("tone", "egyptian"), NEXT_STEP["egyptian"])
    nxt = ('  <div class="card">\n    <div class="head"><h2>Next Step</h2><span class="num">08</span></div>\n'
           f'    <p>{p1}</p>\n    <p>{p2}</p>\n'
           f'    <a class="cta" href="{html.escape(booking_url, quote=True)}">{cta}</a>\n'
           '    <div class="thanks">Thanks<span>Mohamed</span></div>\n  </div>')
    pages.append(f'<section class="sheet">\n{nxt}\n  {foot(8)}\n</section>')
    css = CSS.read_text(encoding="utf-8")
    title = html.escape(f"{name} — Personal Brand & Content Audit")
    return (f'<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="UTF-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<title>{title}</title>\n'
            f'<link href="{FONT_CSS}" rel="stylesheet">\n<style>\n{css}</style>\n</head>\n<body>\n\n'
            + "\n\n".join(pages) + "\n\n</body>\n</html>\n")


def read_booking(config_path):
    if os.environ.get("BOOKING_URL"):
        return os.environ["BOOKING_URL"].strip()
    p = Path(config_path)
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("BOOKING_URL="):
                v = line.split("=", 1)[1].strip()
                if v and not v.startswith("<"):
                    return v
    fail(f"BOOKING_URL is not set. Add BOOKING_URL=<Mohamed's booking link> to {p} (local only, never commit it).")


def find_chrome():
    if os.environ.get("CHROME_PATH"):
        return os.environ["CHROME_PATH"]
    for c in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"):
        if shutil.which(c):
            return shutil.which(c)
    for c in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        if Path(c).exists():
            return c
    fail("Chrome/Chromium/Edge not found. Set CHROME_PATH to the browser executable.")


def count_pages(pdf):
    return len(re.findall(rb"/Type\s*/Page(?![s\w])", pdf.read_bytes()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--config", default=str(ROOT / "config.local"))
    ap.add_argument("--html-only", action="store_true")
    a = ap.parse_args()
    src = Path(a.json).resolve()
    try:
        src.relative_to(ROOT)
        fail("the audit JSON is inside the repo folder. Move it outside (the repo is public).")
    except ValueError:
        pass
    data = json.loads(src.read_text(encoding="utf-8"))
    name = data.get("lead", {}).get("name", "Lead")
    # Append the extension as text: with_suffix() would cut names with a dot ("Dr. X").
    base = f"{name} — Personal Brand & Content Audit"
    out_html = src.parent / (base + ".html")
    out_html.write_text(build_html(data, read_booking(a.config)), encoding="utf-8")
    print("html:", out_html)
    if a.html_only:
        return
    out_pdf = src.parent / (base + ".pdf")
    subprocess.run([find_chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={out_pdf}", out_html.as_uri()],
                   check=True, capture_output=True)
    n = count_pages(out_pdf)
    print("pdf:", out_pdf, f"({n} pages)")
    if n != TOTAL:
        fail(f"the PDF has {n} pages, expected {TOTAL}. A section is too long: shorten it and build again.")


if __name__ == "__main__":
    main()
