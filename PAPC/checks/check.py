"""Check an AI profile against the PAPC profile format (reference/checks.md).

Usage: python check.py [profile folder]
Without a folder, the script uses the environment variable AI_PROFILE, then the current folder.
It only reads files. Exit code 0: no problems. Exit code 1: problems. Exit code 2: not a profile.
"""
import os
import re
import sys
from pathlib import Path

ROW = re.compile(r"^\| `([^`]+)` \| [^|]+ \| ([^|]+) \|$", re.M)
HEADING = re.compile(r"^## Level (\d):", re.M)
INLINE = re.compile(r"^\s*(?:\d+\.|-) (?:\*\*)?Level (\d)\b", re.M)
BULLET = re.compile(r"^\s*- (.+)$", re.M)
SECRET = re.compile(
    r"(password|passwd|api[_ -]?key|secret|token)\s*[:=]\s*\S{6,}"  # a value given for a secret
    r"|\bsk-[A-Za-z0-9_-]{16,}"  # API keys in the common sk- form
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|\b\d{6}-\d{2}-\d{4}\b|\b\d{3}-\d{2}-\d{4}\b",  # national ID number forms (for example MyKad, SSN)
    re.I,
)
ENTRY = {"AGENTS.md", "README.md"}
MIN_RULE = 30  # shorter bullets are list items, not rules


def read(path):
    return path.read_text(encoding="utf-8")


def levels(text):
    return set(HEADING.findall(text)) | set(INLINE.findall(text))


def rules(text):
    """Bullets outside code blocks, as normalized text."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return {" ".join(b.split()).lower() for b in BULLET.findall(text) if len(b.strip()) >= MIN_RULE}


def covered(rel, listed):
    """A file is covered by its own row, or by a row of a folder that holds it (for example `tools/SDK/`)."""
    parts = rel.split("/")
    return any("/".join(parts[:i]) in listed for i in range(1, len(parts) + 1))


def find_profile(arg):
    for candidate in (arg, os.environ.get("AI_PROFILE"), os.getcwd()):
        if candidate and (Path(candidate) / "README.md").is_file():
            return Path(candidate)
    return None


def check(root):
    """Return a list of (check number, message)."""
    problems = []
    readme = read(root / "README.md")
    rows = ROW.findall(readme)
    listed = {name.rstrip("/") for name, _ in rows}
    owner_of = {}

    for name, cell in rows:
        path = root / name
        if not path.exists():
            problems.append((1, f"`{name}` is in the table, but the file does not exist"))
            continue
        listed_levels = [] if cell.strip() == "-" else [x.strip() for x in cell.split(",")]
        want = set(listed_levels)
        if listed_levels != sorted(listed_levels, reverse=True):
            problems.append((2, f"`{name}`: the levels in the table are not highest first ({cell.strip()})"))
        if path.is_dir() and not want:
            continue  # a folder with "-" holds projects with rules of their own
        files = [path] if path.is_file() else sorted(path.rglob("*.md"))
        found = set().union(*(levels(read(f)) for f in files)) if files else set()
        if found != want:
            problems.append((2, f"`{name}`: the table says {fmt(want)}, the file has {fmt(found)}"))
        for f in files:
            order = HEADING.findall(read(f))
            if order != sorted(order, reverse=True):
                problems.append((3, f"`{f.relative_to(root).as_posix()}`: the levels are not highest first ({', '.join(order)})"))
            if f.is_file():
                for rule in rules(read(f)):
                    owner_of.setdefault(rule, set()).add(f.relative_to(root).as_posix())

    for item in sorted(root.iterdir()):
        if item.name.startswith(".") or item.name in ENTRY or item.name.endswith(".removed"):
            continue
        if item.is_file() and item.suffix == ".md" and item.name not in listed:
            problems.append((1, f"`{item.name}` has no row in the table"))
        if item.is_dir() and item.name not in listed:
            inner = [f.relative_to(root).as_posix() for f in sorted(item.rglob("*.md"))]
            if not any(n.startswith(item.name + "/") for n in listed):
                problems.append((1, f"`{item.name}/` has no row in the table"))
            else:
                problems += [(1, f"`{n}` has no row in the table") for n in inner if not covered(n, listed)]

    for rule, files in sorted(owner_of.items()):
        if len(files) > 1:
            problems.append((4, f"the same rule is in {', '.join(sorted(files))}: {rule[:70]}"))

    for f in sorted(root.rglob("*.md")):
        rel = f.relative_to(root)
        if rel.parts[0] in listed and (root / rel.parts[0]).is_dir() and dict(rows).get(rel.parts[0] + "/", "").strip() == "-":
            continue  # private project folders are not profile rules
        if SECRET.search(read(f)):
            problems.append((5, f"`{rel.as_posix()}` holds something that looks like a password, a key or an ID number"))

    for ref in sorted(set(re.findall(r"`([\w./ -]+\.md)`", readme))):
        if "<" not in ref and not (root / ref).exists():
            problems.append((6, f"README.md names `{ref}`, which does not exist"))
    return problems


def fmt(levels_set):
    return ", ".join(sorted(levels_set, reverse=True)) or "-"


def main():
    root = find_profile(sys.argv[1] if len(sys.argv) > 1 else None)
    if root is None:
        print("No profile found: give a folder with a README.md, or set AI_PROFILE.")
        return 2
    if not ROW.search(read(root / "README.md")):
        print(f"{root} is not a profile: its README.md has no \"Which file owns what\" table.")
        return 2
    problems = check(root)
    print(f"Profile: {root}")
    for number, message in problems:
        print(f"check {number}: {message}")
    print(f"{len(problems)} problem(s)" if problems else "No problems.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
