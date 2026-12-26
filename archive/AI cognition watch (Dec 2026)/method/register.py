#!/usr/bin/env python3
"""Register of the AI cognition watch. Run from the vault root.

  register.py validate            check the data file and the note links
  register.py check TEXT...       is this DOI / arXiv id / PMID / URL / title known? (register + wiki/sources)
  register.py add FILE.json       add or update records (a list of objects); merges on identifier
  register.py render              rewrite the readable register note from the data file

wiki/watch/register.json is the source of truth. The .md register is generated from it.
"""
import difflib, glob, json, os, re, sys

DATA = "wiki/watch/register.json"
NOTE = "wiki/watch/AI cognition watch register.md"
FIELDS = ["id", "alt_ids", "title", "url", "published", "theme", "priority", "finding",
          "origin", "verified", "chatgpt_history", "chatgpt_alerted", "claude_found",
          "claude_alerted", "note"]
PRIORITIES = {"Must-read", "Interesting", "Archive", "Historical"}


def ids_in(text):
    s = text.lower()
    out = {"doi:" + m.rstrip(".,;)") for m in re.findall(r"10\.\d{4,9}/[^\s\"'<>\]|]+", s)}
    out |= {"arxiv:" + m for m in re.findall(r"(?:arxiv\.org/(?:abs|pdf|html)/|arxiv[:.]\s*)(\d{4}\.\d{4,5})", s)}
    out |= {"pmid:" + m for m in re.findall(r"(?:pubmed\.ncbi\.nlm\.nih\.gov/|pmid:\s*)(\d+)", s)}
    out |= {"pii:" + m for m in re.findall(r"/pii/(s\w+)", s)}
    # a DOI for an arXiv paper is the arXiv paper; PsyArXiv versions are one paper
    out = {("arxiv:" + i.split("arxiv.")[1]) if i.startswith("doi:10.48550/arxiv.") else i for i in out}
    return {re.sub(r"_v\d+$", "", i) if i.startswith("doi:10.31234/") else i for i in out}


def norm(title):
    title = re.sub(r"^[^—]{0,60} — ", "", title)
    title = re.sub(r"\([^)]*\d{4}[^)]*\)\s*$", "", title)
    return re.sub(r"\W+", " ", title.lower()).strip()


def keys(rec):
    found = ids_in(" ".join([rec["id"], rec.get("url") or "", *rec.get("alt_ids", [])]))
    return found | {rec["id"].lower()}


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def save(data):
    tmp = DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(tmp, DATA)


def notes():
    for path in glob.glob("wiki/sources/*.md"):
        text = open(path, encoding="utf-8").read()
        front = text.split("\n---", 1)[0]
        m = re.search(r'^title:\s*"?(.*?)"?\s*$', front, re.M)
        yield os.path.basename(path)[:-3], ids_in(front), norm(m.group(1)) if m else ""


def similar(a, b):
    if min(len(a), len(b)) < 12:
        return False
    return a in b or b in a or difflib.SequenceMatcher(None, a, b).ratio() > 0.85


def check(text):
    wanted, title = ids_in(text), norm(text)
    hits = []
    for r in load()["records"]:
        if wanted & keys(r) or text.lower() == r["id"].lower() or (not wanted and similar(title, norm(r["title"]))):
            hits.append(f"register: {r['id']} | {r['title']} | chatgpt_alerted={r['chatgpt_alerted']} "
                        f"claude_alerted={r['claude_alerted']} | note={r['note']}")
    for name, nids, ntitle in notes():
        if wanted & nids or (not wanted and similar(title, ntitle)):
            hits.append(f"vault note: {name}")
    return hits


def add(path):
    data = load()
    new = updated = 0
    for rec in json.load(open(path, encoding="utf-8")):
        unknown = set(rec) - set(FIELDS)
        if unknown or not rec.get("id"):
            sys.exit(f"bad record {rec.get('id')}: unknown fields {unknown or 'or no id'}")
        probe = {"alt_ids": [], "url": "", **rec}
        matches = [r for r in data["records"] if keys(r) & keys(probe)]
        if len(matches) > 1:
            sys.exit(f"{rec['id']} matches several records: {[m['id'] for m in matches]}")
        if matches:
            old = matches[0]
            alt = set(old["alt_ids"]) | set(rec.get("alt_ids", []))
            if rec["id"] != old["id"]:
                alt.add(rec["id"])
            old.update({k: v for k, v in rec.items() if k not in ("id", "alt_ids", "origin")})
            old["alt_ids"] = sorted(alt)
            updated += 1
        else:
            base = dict.fromkeys(FIELDS)
            base.update(alt_ids=[], origin="claude", chatgpt_alerted=False, verified=False)
            base.update(rec)
            data["records"].append(base)
            new += 1
    problems = problems_in(data)
    if problems:
        sys.exit("nothing saved:\n" + "\n".join(problems))
    save(data)
    render()
    print(f"{new} new, {updated} updated, {len(data['records'])} in total")


def problems_in(data):
    out, seen = [], {}
    for r in data["records"]:
        if set(r) != set(FIELDS):
            out.append(f"{r.get('id')}: wrong fields {set(r) ^ set(FIELDS)}")
            continue
        if not r["title"] or not r["url"]:
            out.append(f"{r['id']}: title or url missing")
        if r["priority"] not in PRIORITIES:
            out.append(f"{r['id']}: priority {r['priority']}")
        for k in keys(r):
            if k in seen:
                out.append(f"{k} is in both {seen[k]} and {r['id']}")
            seen[k] = r["id"]
        if r["note"] and not os.path.exists(f"wiki/sources/{r['note']}.md"):
            out.append(f"{r['id']}: note not found: {r['note']}")
    return out


def cell(text):
    return re.sub(r"\s+", " ", str(text or "")).replace("|", "\\|").strip()


def row(r):
    link = f"[{cell(r['title']).replace('[', '(').replace(']', ')')}]({r['url']})"
    note = f"[[{r['note']}]]" if r["note"] else ""
    seen = []
    if r["chatgpt_history"]:
        seen.append("ChatGPT: " + r["chatgpt_history"])
    if r["claude_found"]:
        seen.append(f"Claude: found {r['claude_found']}" + (f", reported {r['claude_alerted']}" if r["claude_alerted"] else ""))
    checked = r["verified"] if r["verified"] else "no"
    return "| " + " | ".join([link, cell(r["published"]), cell(r["theme"]), r["priority"],
                              cell(r["finding"]), note, checked, cell("; ".join(seen))]) + " |"


def render():
    recs = load()["records"]
    head = ("| Paper | Published | Theme | Priority | Finding and limits | Vault note | Checked | Found and reported |\n"
            "|---|---|---|---|---|---|---|---|\n")
    old = open(NOTE, encoding="utf-8").read()
    start, end = "<!-- register:start -->", "<!-- register:end -->"
    before, rest = old.split(start)
    after = rest.split(end)[1]
    parts = [f"{len(recs)} papers, {sum(bool(r['note']) for r in recs)} with a note in the vault."]
    for title, group in [
        ("Found by Claude", [r for r in recs if r["origin"] == "claude"]),
        ("From ChatGPT, no note in the vault yet", [r for r in recs if r["origin"] != "claude" and not r["note"]]),
        ("From ChatGPT, already in the vault", [r for r in recs if r["origin"] != "claude" and r["note"]]),
    ]:
        body = head + "\n".join(row(r) for r in group) if group else "None yet."
        parts.append(f"## {title} ({len(group)})\n\n{body}")
    with open(NOTE, "w", encoding="utf-8") as f:
        f.write(before + start + "\n" + "\n\n".join(parts) + "\n" + end + after)


def main():
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if cmd == "validate":
        problems = problems_in(load())
        print("\n".join(problems) or f"ok: {len(load()['records'])} records")
        sys.exit(bool(problems))
    elif cmd == "check" and args:
        for a in args:
            print(a, "->", "; ".join(check(a)) or "not known")
    elif cmd == "add" and len(args) == 1:
        add(args[0])
    elif cmd == "render":
        render()
    else:
        sys.exit(__doc__)


main()
