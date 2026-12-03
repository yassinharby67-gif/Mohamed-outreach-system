"""Check an Agent 07 content-ideas JSON against its audit JSON, then write a Markdown copy for Yassin.

Usage:
  python3 scripts/check_content_ideas.py <path/to/lead-content-ideas.json> --audit <path/to/lead-audit.json> [--no-md]

Both files stay OUTSIDE the repo (the repo is public).
Output: "<Name> — Content Ideas.md" next to the ideas JSON.
Exit code 1 with a list of problems if a rule is broken.
"""
from pathlib import Path
import argparse, json, re, sys

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ("strengths", "consistency", "short_form", "pov", "positioning", "long_form", "final")
FORMATS = ("Reel", "Carousel", "YouTube", "Story", "Post")
ANGLES = ("proof", "process", "pov", "objection", "story")
IDEA_KEYS = ("title", "hook", "format", "angle", "source_section", "source_quote", "uses_material", "serves_solution", "cta")
# Words the lead must never see: AI/tools, and plan-level detail that belongs in the meeting.
BANNED = [r"\bAI\b", r"ChatGPT", r"الذكاء الاصطناعي", r"Content Calendar", r"كالندر"]
LONG_DASHES = ("—", "–")


def section_text(blocks):
    """All text of one audit section, joined, with bold/orange markers removed."""
    out = []

    def walk(v):
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
    walk(blocks)
    return re.sub(r"\*\*|==", "", " ".join(out))


def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"\*\*|==", "", t)).strip()


def check(ideas, audit):
    errs = []
    for k in ("lead", "breakdown_analysis", "ideas", "followup", "uncertainties"):
        if k not in ideas:
            errs.append(f"missing '{k}'")
    if errs:
        return errs
    if norm(ideas["lead"].get("name", "")) != norm(audit.get("lead", {}).get("name", "")):
        errs.append("lead.name does not match the audit's lead.name (wrong audit file?)")
    if ideas.get("tone", "egyptian") != audit.get("tone", "egyptian"):
        errs.append("tone differs from the audit")
    ba = ideas["breakdown_analysis"]
    for k in ("core_strength", "main_gap", "one_solution", "tomorrow_step", "raw_material", "proof_numbers"):
        if not ba.get(k):
            errs.append(f"breakdown_analysis.{k} is empty (write 'غير متاح في الـAudit' if it is not there)")
    secs = {k: section_text(v) for k, v in audit.get("sections", {}).items()}
    all_audit = norm(" ".join(secs.values()) + " " + audit.get("handoff_summary", ""))
    for n in ba.get("proof_numbers", []):
        for num in re.findall(r"\d[\d,.]*", n):
            if num not in all_audit:
                errs.append(f"proof number '{num}' is not in the audit")
    lst = ideas["ideas"]
    if len(lst) != 5:
        errs.append(f"need exactly 5 ideas, found {len(lst)}")
    angles = set()
    for i, idea in enumerate(lst, 1):
        miss = [k for k in IDEA_KEYS if not str(idea.get(k, "")).strip()]
        if miss:
            errs.append(f"idea {i}: missing {', '.join(miss)}")
            continue
        if idea["format"] not in FORMATS:
            errs.append(f"idea {i}: format must be one of {FORMATS}")
        if idea["angle"] not in ANGLES:
            errs.append(f"idea {i}: angle must be one of {ANGLES}")
        angles.add(idea["angle"])
        sec = idea["source_section"]
        if sec not in SECTIONS:
            errs.append(f"idea {i}: source_section must be one of {SECTIONS}")
        elif norm(idea["source_quote"]) not in norm(secs.get(sec, "")):
            errs.append(f"idea {i}: source_quote is not copied word for word from section '{sec}'")
        for num in re.findall(r"\d[\d,.]*[KkM]?", idea["hook"] + " " + idea["uses_material"]):
            base = num.rstrip("KkM")
            if len(base.replace(",", "").replace(".", "")) >= 2 and base not in all_audit:
                errs.append(f"idea {i}: number '{num}' is not in the audit")
    if len(lst) == 5 and len(angles) < 3:
        errs.append("use at least 3 different angles across the 5 ideas")
    hooks = [norm(x.get("hook", "")) for x in lst]
    if len(set(hooks)) != len(hooks):
        errs.append("two ideas have the same hook")
    fu = ideas["followup"]
    if fu.get("status") != "DRAFT":
        errs.append("followup.status must be DRAFT")
    used = fu.get("ideas_used", [])
    if fu.get("send_decision") == "نبعت":
        if not 1 <= len(used) <= 2:
            errs.append("followup must use 1 or 2 ideas")
        if not fu.get("message", "").strip():
            errs.append("followup.message is empty")
        if re.search(r"https?://|calendly|wa\.me", fu.get("message", ""), re.I):
            errs.append("followup has a link; no booking link in the follow-up")
        if re.search(r"مكالم|ميتنج|\bcall\b|\bmeeting\b|زووم|zoom", fu.get("message", ""), re.I):
            errs.append("followup asks for a call or meeting; the lead asks for the call himself (rule from 3 Dec)")
        if fu.get("message", "").count("؟") + fu.get("message", "").count("?") > 1:
            errs.append("followup has more than one question; ask one short question only")
        lines = [x for x in fu.get("message", "").splitlines() if x.strip()]
        if len(lines) > 12:
            errs.append(f"followup is {len(lines)} lines; keep it 6 to 10")
    for u in used:
        if not isinstance(u, int) or not 1 <= u <= len(lst):
            errs.append(f"followup.ideas_used has a bad idea number: {u}")
    lead_text = json.dumps([lst, fu.get("message", "")], ensure_ascii=False)
    for pat in BANNED:
        if re.search(pat, lead_text, re.I):
            errs.append(f"text the lead sees contains a banned word: {pat}")
    for d in LONG_DASHES:
        if d in lead_text:
            errs.append("text the lead sees contains a long dash")
            break
    return errs


def to_md(ideas):
    ba, fu = ideas["breakdown_analysis"], ideas["followup"]
    L = [f"# {ideas['lead']['name']} — Content Ideas", "",
         f"المصدر: `{ideas.get('audit_file', '')}`", "", "## تحليل الـBreakdown", "",
         f"- **القوة:** {ba['core_strength']}", f"- **الفجوة:** {ba['main_gap']}",
         f"- **الحل الواحد:** {ba['one_solution']}", f"- **خطوة بكرة:** {ba['tomorrow_step']}",
         "- **الخامات:** " + "؛ ".join(f"{m['item']} ({m['source_section']})" for m in ba["raw_material"]),
         "- **الأرقام:** " + "؛ ".join(ba["proof_numbers"]), "", "## الأفكار", ""]
    for i, x in enumerate(ideas["ideas"], 1):
        mark = " ← في الـFollow-up" if i in fu.get("ideas_used", []) else ""
        L += [f"### {i}. {x['title']} ({x['format']} · {x['angle']}){mark}", "",
              f"- **Hook:** {x['hook']}", f"- **من شغله:** {x['uses_material']}",
              f"- **بتخدم الحل إزاي:** {x['serves_solution']}", f"- **CTA:** {x['cta']}",
              f"- **من الـAudit ({x['source_section']}):** \"{x['source_quote']}\"", ""]
    L += [f"## مسودة الـFollow-up ({fu['status']} · {fu['send_decision']})", ""]
    if fu.get("continues_from"):
        L += [f"بتكمل من: {fu['continues_from']}", ""]
    L += ["```", fu.get("message", ""), "```", ""]
    if ideas["uncertainties"]:
        L += ["## محتاج تأكيد", ""] + [f"- {u}" for u in ideas["uncertainties"]] + [""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ideas")
    ap.add_argument("--audit", required=True)
    ap.add_argument("--no-md", action="store_true")
    a = ap.parse_args()
    src = Path(a.ideas).resolve()
    if ROOT in src.parents and "examples" not in src.parts:
        sys.exit("check_content_ideas: the ideas JSON is inside the repo. Move it outside (the repo is public).")
    ideas = json.loads(src.read_text(encoding="utf-8"))
    audit = json.loads(Path(a.audit).read_text(encoding="utf-8"))
    errs = check(ideas, audit)
    if errs:
        print("Problems:")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print("content ideas: OK (5 ideas, sources match the audit)")
    if not a.no_md:
        out = src.parent / f"{ideas['lead']['name']} — Content Ideas.md"
        out.write_text(to_md(ideas), encoding="utf-8")
        print("md:", out)


if __name__ == "__main__":
    main()
