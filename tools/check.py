"""Builds the two files ChatGPT reads and checks the whole kit. Python standard library only.

    python tools/check.py           build chatgpt/post-to-pipeline.md and chatgpt/practice-company.md, then check
    python tools/check.py --check   check only, and fail if a built file is out of date (what CI runs)

Edit the sources (method/, practice/), never the two built files. Exit code 0 means every check passed.
tools/check-names.json holds the names this kit must not carry as hashes, so the kit itself names none of them.
"""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INSTRUCTIONS = "chatgpt/instructions.txt"
KIT_OUT = "chatgpt/post-to-pipeline.md"
PRACTICE_OUT = "chatgpt/practice-company.md"

RULES = "method/rules.md"  # goes first, as it is
METHOD_PAGES = ["method/profile-setup.md", "method/run-a-play.md", "method/read-out.md"]  # then these, in order
METHOD_SECTIONS = [  # every method page has these, in this order
    "## When to use",
    "## What it reads",
    "## Steps",
    "## What you get back",
    "## Checks before anything reaches a buyer",
    "## Hands over to",
]
PROFILE_HEADINGS = [
    "What we sell", "Who we never sell to", "Who buys", "What happens right before they buy",
    "Why they buy, and why they say no", "Competitors and alternatives", "Facts and results copy may use",
    "Our numbers today", "What we can run", "Voice, and do not contact",
]
PROFILE_FILES = ["method/profile-setup.md", "setup/company-profile.md", "practice/profile.md"]
LAUNCH_CARD = [  # the pilot record's launch card, in this order (method/run-a-play.md and every example with a card)
    "Decision and hypothesis", "Owner and dates", "Audience", "Launch gate", "Assets", "The measure",
    "Stop rules", "Where it is tracked",
]
NOT_READY = "Draft only: not launch-ready"

PRACTICE_AS_OF = "2026-02-09"
PRACTICE_PARTS = ["practice/profile.md", "practice/list.md"]  # then every practice/plays/NN-*.md
FICTIONAL = "Practice company: fictional practice data"
PLAY_LABEL = "Practice play: fictional, written by Frontal. Not a real post, person or result."
ILLUSTRATIVE = "Illustrative target output, written by Frontal, not produced by ChatGPT"
NOT_FOR_CHATGPT = re.compile(r"(?i)\bexpected\b|\btarget output\b|\banswer key\b")  # no answer leaks into ChatGPT's files

DASHES = re.compile("[\u2013\u2014]")
FORBIDDEN = [  # (pattern, why), case-insensitive. Names are checked from hashes instead (NAMES_FILE).
    (r"/(users|home)/[^/\s]+/|/private/(tmp|var)\b|~/(desktop|documents|downloads)\b|[a-z]:\\users\\", "a private path"),
    (r"knowledge/(feedback|project)_|client[s]/[a-z0-9-]+/|lead-magnet[s]/", "an internal Frontal path"),
    (r"\bsk-[a-z0-9_-]{20,}|\bgh[pousr]_[a-z0-9]{20,}|github_pat_[a-z0-9_]{20,}|\bxox[abpr]-[a-z0-9-]{10,}"
     r"|-----begin [a-z ]*private key", "something that looks like a key or token"),
]
NAMES_FILE = "tools/check-names.json"
WORDS = re.compile(r"[a-z0-9]+")
_HASHES = {}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
NAMED_FILE = re.compile(r"`([A-Za-z0-9_./-]+\.(?:md|txt|csv|py|yml|yaml|svg|json))`")
TEXT_EXT = {".md", ".txt", ".csv", ".py", ".yml", ".yaml", ".svg", ".json", ".gitignore", ".gitattributes", "LICENSE"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", "private"}


def path(rel):
    return os.path.join(ROOT, *rel.split("/"))


def read(rel):
    with open(path(rel), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def write(rel, text):
    with open(path(rel), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def numbered(folder):
    if not os.path.isdir(path(folder)):
        return []
    return sorted(folder + "/" + n for n in os.listdir(path(folder)) if re.match(r"\d\d-.+\.md$", n))


def split_sections(text):
    """Return {heading line: body} for every '## ' heading, and the headings in order."""
    parts = re.split(r"(?m)^(## .+)$", text)
    order, out = [], {}
    for i in range(1, len(parts), 2):
        head = parts[i].strip()
        order.append(head)
        out[head] = parts[i + 1].strip()
    return out, order


def strip_links(text):
    """Links to repo files mean nothing inside ChatGPT: keep the words, drop the target."""
    return re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]*\)", r"\1", text)


def demote(text):
    """One heading level down, so each page sits under the built file's own title."""
    return re.sub(r"(?m)^(#+) ", lambda m: "#" + m.group(1) + " ", text)


def build_kit(problems):
    parts = [
        "<!-- Built by tools/check.py from the method folder. Edit those files, not this one. -->",
        "# Post to Pipeline: the method",
        "Read this file before any answer. Sections: Frontal's rules, Set up my company profile, "
        "Run this play (with the pilot record), Read out my pilot.",
    ]
    for rel in [RULES] + METHOD_PAGES:
        if not os.path.exists(path(rel)):
            problems.append(f"{rel}: missing")
            continue
        text = read(rel).strip()
        if rel in METHOD_PAGES:
            sections, order = split_sections(text)
            missing = [s for s in METHOD_SECTIONS if s not in sections]
            if missing:
                problems.append(f"{rel}: missing {', '.join(missing)}")
            ranked = [s for s in order if s in METHOD_SECTIONS]
            if ranked != [s for s in METHOD_SECTIONS if s in ranked]:
                problems.append(f"{rel}: sections out of order")
        parts.append(demote(strip_links(text)))
    return "\n\n".join(parts[:3]) + "\n\n---\n\n" + "\n\n---\n\n".join(parts[3:]) + "\n"


def check_dates(rel, text, problems):
    for n, line in enumerate(text.splitlines(), start=1):
        for found in re.findall(r"\b(20\d\d-\d\d-\d\d)\b", line):
            if found > PRACTICE_AS_OF and not re.search(r"(?i)planned|launch|last day|read-out|due|day \d", line):
                problems.append(f"{rel}:{n}: {found} is later than {PRACTICE_AS_OF}, the practice date")


def build_practice(problems):
    parts = [
        "<!-- Built by tools/check.py from the practice folder. Edit those files, not this one. -->",
        "# Practice company: fictional practice data",
        f"> {FICTIONAL}. Not a result, not a benchmark. Every name is generic, every address ends in .example, "
        "every number is made up. Use this file only in the Post to Pipeline Practice project.",
        "**Practice date:** Monday 9 February 2026. In the practice project, use it as today, never the real date.",
    ]
    plays = numbered("practice/plays")
    if not plays:
        problems.append("practice/plays: no practice play")
    for rel in PRACTICE_PARTS + plays:
        if not os.path.exists(path(rel)):
            problems.append(f"{rel}: missing")
            continue
        text = read(rel).strip()
        check_dates(rel, text, problems)
        label = PLAY_LABEL if rel.startswith("practice/plays/") else FICTIONAL
        if label not in text[:500]:
            problems.append(f"{rel}: does not open with '{label}'")
        for n, line in enumerate(text.splitlines(), start=1):
            if NOT_FOR_CHATGPT.search(line):
                problems.append(f"{rel}:{n}: words that would hand ChatGPT the answer ('expected', 'target output')")
        parts.append(demote(strip_links(text)))
    return "\n\n".join(parts) + "\n"


def all_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            full = os.path.join(base, name)
            ext = os.path.splitext(name)[1] or name
            if ext in TEXT_EXT:
                yield os.path.relpath(full, ROOT).replace(os.sep, "/")


def h16(text):
    if text not in _HASHES:
        _HASHES[text] = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
    return _HASHES[text]


def load_names(problems):
    try:
        data = json.loads(read(NAMES_FILE))
        return int(data["maxWords"]), set(data["starts"]), set(data["names"])
    except (OSError, ValueError, KeyError, TypeError):
        problems.append(f"{NAMES_FILE}: missing or not the expected JSON")
        return None


def names_in(line, banned):
    """Yield every run of up to maxWords words in the line whose hash is on the list."""
    max_words, starts, names = banned
    words = WORDS.findall(line.lower())
    for a, first in enumerate(words):
        if h16(first) not in starts:
            continue
        for k in range(1, min(max_words, len(words) - a) + 1):
            phrase = " ".join(words[a:a + k])
            if h16(phrase) in names:
                yield phrase


def check_text(problems):
    names = {rel.rsplit("/", 1)[-1] for rel in all_files()}
    banned = load_names(problems)
    for rel in all_files():
        text = read(rel)
        if banned and rel != NAMES_FILE:  # the names file holds hashes only
            for phrase in names_in(rel, banned):
                problems.append(f"{rel} (its path): a name this kit must not carry ({phrase})")
        for n, line in enumerate(text.splitlines(), start=1):
            if DASHES.search(line):
                problems.append(f"{rel}:{n}: en or em dash")
            for pattern, why in FORBIDDEN:
                if re.search(pattern, line, re.I):
                    problems.append(f"{rel}:{n}: {why}")
            if banned and rel != NAMES_FILE:
                for phrase in names_in(line, banned):
                    problems.append(f"{rel}:{n}: a name this kit must not carry ({phrase})")
        for found in EMAIL.finditer(text):
            if not found.group(0).lower().endswith(".example"):
                problems.append(f"{rel}: an email address outside the practice .example domains ({found.group(0)})")
        if rel.endswith(".md"):
            for name in NAMED_FILE.findall(text):
                if "/" in name:
                    here = os.path.normpath(os.path.join(os.path.dirname(path(rel)), name))
                    if not (os.path.exists(path(name)) or os.path.exists(here)):
                        problems.append(f"{rel}: names {name}, which does not exist")
                elif name not in names:
                    problems.append(f"{rel}: names {name}, which is nowhere in the kit")
            for target in re.findall(r"\]\(([^)\s]+)\)|(?:src|srcset|href)=\"([^\"]+)\"", text):
                link = (target[0] or target[1]).split("#", 1)[0]
                if not link or re.match(r"[a-z]+:", link):
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path(rel)), link))):
                    problems.append(f"{rel}: broken link {link}")


def has_in_order(text, headings):
    """The headings that are missing, or 'out of order' if all are there in another order."""
    spots = [(re.search(r"(?m)^#+ (\d+\. )?" + re.escape(h) + r"\b", text), h) for h in headings]
    missing = [h for found, h in spots if not found]
    if missing:
        return missing
    starts = [found.start() for found, _ in spots]
    return [] if starts == sorted(starts) else ["out of order"]


def check_kit(problems):
    for rel in PROFILE_FILES:
        if os.path.exists(path(rel)):
            text = read(rel)
            for h in PROFILE_HEADINGS:
                if h not in text:
                    problems.append(f"{rel}: profile heading '{h}' missing")
    if os.path.exists(path("method/run-a-play.md")):
        text = read("method/run-a-play.md")
        for issue in has_in_order(text, LAUNCH_CARD):
            problems.append(f"method/run-a-play.md: launch card heading {issue}")
        if NOT_READY not in text:
            problems.append(f"method/run-a-play.md: does not carry '{NOT_READY}'")
    examples = numbered("examples")
    for play in numbered("practice/plays"):
        ex = "examples/" + play.rsplit("/", 1)[-1]
        if ex not in examples:
            problems.append(f"{play}: no target output at {ex}")
    for ex in examples:
        text = read(ex)
        if ILLUSTRATIVE not in text[:500]:
            problems.append(f"{ex}: does not open with '{ILLUSTRATIVE}'")
        if re.search(r"(?m)^## Launch card", text):
            for issue in has_in_order(text, LAUNCH_CARD):
                problems.append(f"{ex}: launch card heading {issue}")
        if not re.search(r"(?m)^## Compare it with ChatGPT's answer", text):
            problems.append(f"{ex}: no 'Compare it with ChatGPT's answer' section")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to a narrower code page
    check_only = "--check" in sys.argv[1:]
    problems = []
    if os.path.exists(path(INSTRUCTIONS)):
        instructions = read(INSTRUCTIONS).strip()
        print(f"instructions: {len(instructions):,} characters (OpenAI states no limit for project instructions; "
              "none is checked here)")
    else:
        problems.append(f"{INSTRUCTIONS}: missing")

    built = {KIT_OUT: build_kit(problems), PRACTICE_OUT: build_practice(problems)}
    for rel, text in built.items():
        on_disk = read(rel) if os.path.exists(path(rel)) else None
        if check_only:
            if on_disk != text:
                problems.append(f"{rel}: out of date; run python tools/check.py and commit the result")
        elif on_disk != text:
            write(rel, text)
        print(f"{rel}: {len(text):,} characters" + ("" if check_only else " (built)"))

    check_text(problems)
    check_kit(problems)
    print(f"practice plays: {len(numbered('practice/plays'))}; target outputs: {len(numbered('examples'))}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        print("\n".join("  " + p for p in problems))
        return 1
    print("every check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
