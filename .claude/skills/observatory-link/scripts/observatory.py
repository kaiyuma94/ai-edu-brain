#!/usr/bin/env python3
"""Link between the AI Cognition Observatory (full database) and this vault. Run from the vault root.

  observatory.py new                    papers without a decision, papers that changed, new comparisons
  observatory.py show ID...             the full observatory record of a paper
  observatory.py note ID "NOTE NAME"    this paper has this note in wiki/sources/
  observatory.py skip ID "REASON"       no note: the paper stays in the overview only
  observatory.py seen                   mark all listed changes and comparisons as handled
  observatory.py render                 rewrite the overview note
  observatory.py validate               check decisions, note links and double notes

The observatory is only read. It is expected next to the vault (../ai-cognition-observatory);
set OBSERVATORY to use another folder.
"""
import datetime, glob, hashlib, json, os, re, sys

OBSERVATORY = os.environ.get("OBSERVATORY", "../ai-cognition-observatory")
STATE = "wiki/watch/observatory-link.json"
NOTE = "wiki/watch/AI Cognition Observatory papers.md"
START, END = "<!-- observatory:start -->", "<!-- observatory:end -->"
CONCEPTS = {"offloading": ["Cognitive offloading", "Offloading regulation"],
            "reliance": ["Cognitive surrender", "Automation bias"],
            "learning": ["Performance–learning dissociation"],
            "reasoning": ["Critical evaluation of AI output"],
            "effort": ["Cognitive effort allocation", "Cognitive load theory"],
            "metacognition": ["Metacognitive calibration", "Metacognitive laziness"],
            "skills": ["Deskilling, never-skilling and mis-skilling"],
            "collaboration": ["Human-AI collaboration patterns"]}
READ = {"primary-full-text": "full text", "primary-abstract": "abstract only"}
TIERS = ["Must-read", "Interesting", "Archive", "Historical"]


def ids_in(text):
    """Every DOI, arXiv id, PMID and publisher id in a text, in one normal form."""
    s = text.lower()
    out = {"doi:" + m.rstrip(".,;)") for m in re.findall(r"10\.\d{4,9}/[^\s\"'<>\]|]+", s)}
    out |= {"arxiv:" + m for m in re.findall(r"(?:arxiv\.org/(?:abs|pdf|html)/|arxiv[:.]\s*)(\d{4}\.\d{4,5})", s)}
    out |= {"pmid:" + m for m in re.findall(r"(?:pubmed\.ncbi\.nlm\.nih\.gov/|pmid:\s*)(\d+)", s)}
    out |= {"pii:" + m for m in re.findall(r"/pii/(s\w+)", s)}
    # an arXiv DOI is the arXiv paper; versions of a preprint are one paper
    out = {"arxiv:" + i.split("arxiv.")[1] if i.startswith("doi:10.48550/arxiv.") else i for i in out}
    return {re.sub(r"[_/]v\d+$", "", i) if i.startswith(("doi:10.31234/", "doi:10.21203/")) else i for i in out}


def keys(paper):
    return ids_in(f"{paper['id']} {paper['url']}") | {paper["id"].lower()}


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(path, text):
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(path + ".tmp", path)


def save(state):
    write(STATE, json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True) + "\n")


def register():
    return read_json(f"{OBSERVATORY}/data/register.json")


def fingerprint(p):
    e = p["evidence"]
    parts = [p["summary"], p["tier"], p["verification"], e["publicationStatus"], e["outcomes"], e["limitations"]]
    return hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()[:12]


def matches(papers, state):
    """Observatory id -> set of vault notes, by identifier or by a recorded decision."""
    by_id = {}
    for path in glob.glob("wiki/sources/*.md"):
        with open(path, encoding="utf-8") as f:
            front = f.read().split("\n---", 1)[0]
        for i in ids_in(front):
            by_id.setdefault(i, set()).add(os.path.basename(path)[:-3])
    out = {}
    for p in papers:
        found = set().union(*(by_id.get(k, set()) for k in keys(p)))
        decided = state["papers"].get(p["id"], {}).get("note")
        out[p["id"]] = {decided} if decided else found
    return out


def new(reg, state):
    linked = matches(reg["papers"], state)
    fresh = [p for p in reg["papers"] if p["id"] not in state["papers"]]
    changed = [p for p in reg["papers"] if p["id"] in state["papers"]
               and state["papers"][p["id"]]["seen"] != fingerprint(p)]
    for label, group in (("NO DECISION YET", fresh), ("CHANGED IN THE OBSERVATORY", changed)):
        print(f"\n{label} ({len(group)})")
        for p in group:
            e = p["evidence"]
            print(f"- {p['id']} | {p['tier']} | {READ.get(p['verification'], 'not checked')} | {e['design']}, "
                  f"{e['population']}, n={e['sampleSize']}, {e['publicationStatus']}"
                  f"{' | note: ' + ', '.join(sorted(linked[p['id']])) if linked[p['id']] else ''}\n"
                  f"  {p['title']}\n  {p['summary']}")
    both = [r for r in reg["relationships"] if r["id"] not in state["comparisons"]
            and r["from"]["paperId"] != r["to"]["paperId"]
            and linked.get(r["from"]["paperId"]) and linked.get(r["to"]["paperId"])]
    print(f"\nNEW COMPARISONS BETWEEN PAPERS WITH A VAULT NOTE ({len(both)})")
    for r in both:
        a, b = (", ".join(sorted(linked[r[k]["paperId"]])) for k in ("from", "to"))
        print(f"- {r['id']}: [[{a}]] {r['relationship']} [[{b}]]\n  {r['rationale']} ({r['comparability']})")


def decide(reg, state, pid, **decision):
    paper = next((p for p in reg["papers"] if p["id"] == pid), None)
    if not paper:
        sys.exit(f"{pid} is not in the observatory")
    note = decision.get("note")
    if note and not os.path.exists(f"wiki/sources/{note}.md"):
        sys.exit(f"note not found: {note}")
    state["papers"][pid] = {**decision, "decided": datetime.date.today().isoformat(), "seen": fingerprint(paper)}
    save(state)


def seen(reg, state):
    linked = matches(reg["papers"], state)
    for p in reg["papers"]:
        if p["id"] in state["papers"]:
            state["papers"][p["id"]]["seen"] = fingerprint(p)
    # a comparison stays open until both papers have a note
    done = {r["id"] for r in reg["relationships"]
            if linked.get(r["from"]["paperId"]) and linked.get(r["to"]["paperId"])}
    state["comparisons"] = sorted(set(state["comparisons"]) | done)
    save(state)


def problems(reg, state):
    out = []
    known = {p["id"] for p in reg["papers"]}
    linked = matches(reg["papers"], state)
    for pid, d in state["papers"].items():
        if pid not in known:
            out.append(f"{pid}: has a decision but is no longer in the observatory")
        elif d.get("note") and not os.path.exists(f"wiki/sources/{d['note']}.md"):
            out.append(f"{pid}: note not found: {d['note']}")
        elif d.get("skip") and linked[pid]:
            out.append(f"{pid}: marked as skipped but has a note: {sorted(linked[pid])}")
    out += [f"{pid}: more than one note: {sorted(n)}" for pid, n in linked.items() if len(n) > 1]
    out += [f"{r['id']}: note not found: {r['note']}" for r in state["vault_only"]
            if r["note"] and not os.path.exists(f"wiki/sources/{r['note']}.md")]
    return out


def cell(text):
    return re.sub(r"\s+", " ", str(text or "")).replace("|", "\\|").strip()


def link(title, url):
    title = re.sub(r"\s*\([^()]*(?:19|20)\d\d[^()]*\)\s*$", "", title)
    return f"[{cell(title).replace('[', '(').replace(']', ')')}]({url.replace('(', '%28').replace(')', '%29')})"


def row(p, notes):
    e = p["evidence"]
    study = [] if e["design"] == "unknown" else [e["design"].replace("-unspecified", "")]
    if e["sampleSize"]:
        study.append(f"n = {e['sampleSize']}")
    if e["publicationStatus"] in ("preprint", "working-paper"):
        study.append(e["publicationStatus"].replace("-", " "))
    return "| " + " | ".join([
        link(p["title"], p["url"]), str(p["year"]), cell(", ".join(study)), cell(p["summary"]),
        READ.get(p["verification"], "**not checked**"), p["tier"],
        ", ".join(f"[[{n}]]" for n in sorted(notes))]) + " |"


def render(reg, state):
    papers, linked = reg["papers"], matches(reg["papers"], state)
    outside = [r for r in state["vault_only"]
               if not any(keys({"id": r["id"], "url": r["url"]}) & keys(p) for p in papers)]
    head = "| Paper | Year | Study | Finding | Read | Priority | Vault note |\n|---|---|---|---|---|---|---|\n"
    unchecked = sum(p["verification"] not in READ for p in papers)
    parts = [f"**{len(papers)} papers, {sum(bool(n) for n in linked.values())} with a note in the vault.** "
             f"Observatory data of {reg['updated']}. Not checked at the source: {unchecked}."]
    for t in reg["taxonomy"]:
        group = sorted((p for p in papers if p["primaryTopic"] == t["id"]),
                       key=lambda p: (TIERS.index(p["tier"]), -p["year"], p["title"].lower()))
        related = " · ".join(f"[[{c}]]" for c in CONCEPTS.get(t["id"], []))
        body = head + "\n".join(row(p, linked[p["id"]]) for p in group) if group else "None yet."
        parts.append(f"## {t['label']} ({len(group)})\n\n{t['definition']} Concepts: {related}\n\n{body}")
    if outside:
        body = "\n".join("| " + " | ".join([link(r["title"], r["url"]), cell(r["finding"]),
                         f"[[{r['note']}]]" if r["note"] else ""]) + " |" for r in outside)
        parts.append(f"## In the vault, not in the observatory ({len(outside)})\n\n"
                     "Found by the vault's own search on 25 December 2026. A paper leaves this list by itself "
                     f"once the observatory has it.\n\n| Paper | Finding | Vault note |\n|---|---|---|\n{body}")
    with open(NOTE, encoding="utf-8") as f:
        old = f.read()
    before, rest = old.split(START)
    text = before + START + "\n" + "\n\n".join(parts) + "\n" + END + rest.split(END)[1]
    if text == old:
        print("overview already up to date")
        return
    text = re.sub(r"^updated: .*$", f"updated: {datetime.date.today()}", text, count=1, flags=re.M)
    write(NOTE, text)
    print(f"overview written: {len(papers)} papers")


def main():
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if cmd not in ("new", "show", "note", "skip", "seen", "render", "validate"):
        sys.exit(__doc__)
    reg, state = register(), read_json(STATE)
    if cmd == "new":
        new(reg, state)
    elif cmd == "show":
        print(json.dumps([p for p in reg["papers"] if p["id"] in args], ensure_ascii=False, indent=1))
    elif cmd in ("note", "skip") and len(args) == 2:
        decide(reg, state, args[0], **{cmd: args[1]})
    elif cmd == "seen":
        seen(reg, state)
    elif cmd == "render":
        render(reg, state)
    elif cmd == "validate":
        found = problems(reg, state)
        print("\n".join(found) or "ok")
        sys.exit(bool(found))
    else:
        sys.exit(__doc__)


main()
