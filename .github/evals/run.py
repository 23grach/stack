#!/usr/bin/env python3
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EVAL_ROOT = Path(__file__).resolve().parent
REPO_ROOT = EVAL_ROOT.parents[1]
WORKFLOW_SKILLS = ("initialize", "verify", "build")
EXTRA_SKILLS = ("huh", "codebase")
ALL_SKILLS = WORKFLOW_SKILLS + EXTRA_SKILLS
SKILL_PLUGIN = {
    "initialize": "workflow",
    "verify": "workflow",
    "build": "workflow",
    "huh": "writing",
    "codebase": "review",
}
SIBLINGS = {
    "initialize": ("writing/huh",),
    "verify": ("writing/huh",),
    "build": ("writing/huh", "workflow/verify"),
    "huh": (),
    "codebase": ("writing/huh",),
}
COMMENT_RE = re.compile(
    r"(^|[^:])//|/\*|\*/|^\s*#(?!!)|<!--|-->",
    re.M,
)
SOURCE_SUFFIXES = {
    ".py",
    ".js",
    ".mjs",
    ".cjs",
    ".ts",
    ".tsx",
    ".jsx",
    ".css",
    ".html",
    ".yml",
    ".yaml",
    ".json",
    ".toml",
    ".sh",
}
CACHE_DIR_NAMES = {
    ".pytest_cache",
    "__pycache__",
    ".mypy_cache",
    ".ruff_cache",
    ".tox",
    ".nox",
    ".hypothesis",
    ".cache",
    "node_modules",
    ".eggs",
    "htmlcov",
    ".coverage",
    ".parcel-cache",
    ".turbo",
    ".next",
    "coverage",
    ".git",
}
CACHE_SUFFIXES = {".pyc", ".pyo", ".pyd", ".py,cover"}
JS_SUFFIXES = {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx"}
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\U00002700-\U000027BF"
    "\U0001F1E6-\U0001F1FF"
    "]+"
)
FENCE_RE = re.compile(r"```.*?```", re.S)
OUTPUT_LINE_RE = re.compile(
    r"^(?:"
    r"\s*\$ .+"
    r"|={3,}.*"
    r"|-{3,}\s*$"
    r"|FAILED\b.*"
    r"|PASSED\b.*"
    r"|ERROR\b.*"
    r"|E\s{2,}.*"
    r"|\s*assert .+"
    r"|Traceback \(most recent call last\):"
    r"|.*(?:Error|Exception):.*"
    r"|collected \d+ items?"
    r"|\d+ (?:passed|failed|skipped|error).*"
    r"|exit(?: code)?[: ]+\d+"
    r"|python3?(?: -m)? pytest.*"
    r"|platform .+"
    r"|rootdir: .+"
    r"|plugins: .+"
    r"|cachedir: .+"
    r")$",
    re.I,
)
LINE_REF_RE = re.compile(
    r"(?:lines?\s+\d+(?:\s*[-:–]\s*\d+)?|\b\d+\s*[-:–]\s*\d+\b|:\d+\b)",
    re.I,
)
RESULT_MARK = "## Eval result"
DEFAULT_RUNS = 3
DEFAULT_THRESHOLD = 4
PY_STRING_PREFIX = re.compile(r"(?:[rRuUbBfF]{1,3})?(?:'''|\"\"\"|'|\")")


def die(message, code=1):
    print(message, file=sys.stderr)
    raise SystemExit(code)


def read_text(path):
    return Path(path).read_text()


def write_text(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def parse_task(path):
    text = read_text(path)
    if not text.startswith("---\n"):
        die(f"{path}: missing frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        die(f"{path}: unclosed frontmatter")
    meta = {}
    key = None
    for raw in text[4:end].splitlines():
        if not raw.strip():
            continue
        if raw.startswith("  - ") and key:
            meta.setdefault(key, [])
            if not isinstance(meta[key], list):
                die(f"{path}: {key} is not a list")
            meta[key].append(raw[4:].strip())
            continue
        if ":" not in raw:
            die(f"{path}: bad frontmatter line {raw}")
        key, value = raw.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "":
            meta[key] = []
        elif value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            meta[key] = [part.strip() for part in inner.split(",") if part.strip()]
        else:
            meta[key] = value
    body = text[end + 5 :]
    sections = {}
    current = None
    buf = []
    for line in body.splitlines():
        if line.startswith("## "):
            if current:
                sections[current] = "\n".join(buf).strip()
            current = line[3:].strip().lower()
            buf = []
        else:
            buf.append(line)
    if current:
        sections[current] = "\n".join(buf).strip()
    task_id = meta.get("id") or path.stem
    skill = meta.get("skill")
    fixture = meta.get("fixture")
    if not skill or not fixture:
        die(f"{path}: skill and fixture are required")
    checks = meta.get("checks") or []
    if isinstance(checks, str):
        checks = [checks]
    turns = []
    if sections.get("prompt"):
        turns.append(sections["prompt"])
    extra = 2
    while sections.get(f"turn {extra}"):
        turns.append(sections[f"turn {extra}"])
        extra += 1
    if not turns:
        die(f"{path}: missing Prompt")
    return {
        "id": task_id,
        "skill": skill,
        "fixture": fixture,
        "holdout": path.parent.name == "holdout",
        "path": str(path),
        "max_words": int(meta.get("max_words") or 220),
        "checks": checks,
        "turns": turns,
        "expected": sections.get("expected") or "",
        "approve": sections.get("approve") or "",
    }


def skill_dir(skill):
    return EVAL_ROOT / skill


def load_tasks(skill, include_holdout=True):
    root = skill_dir(skill)
    tasks = []
    task_dir = root / "tasks"
    if not task_dir.is_dir():
        die(f"missing {task_dir}")
    for path in sorted(task_dir.glob("*.md")):
        tasks.append(parse_task(path))
    if include_holdout:
        holdout_dir = root / "holdout"
        if holdout_dir.is_dir():
            for path in sorted(holdout_dir.glob("*.md")):
                tasks.append(parse_task(path))
    return tasks


def fixture_path(skill, name):
    path = skill_dir(skill) / "fixtures" / name
    if not path.is_dir():
        die(f"missing fixture {path}")
    return path


def copy_tree(src, dst):
    dst = Path(dst)
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def git_init(work):
    env = os.environ.copy()
    env["GIT_AUTHOR_NAME"] = "Eval Fixture"
    env["GIT_AUTHOR_EMAIL"] = "eval@example.com"
    env["GIT_COMMITTER_NAME"] = "Eval Fixture"
    env["GIT_COMMITTER_EMAIL"] = "eval@example.com"
    subprocess.run(["git", "init"], cwd=work, check=True, capture_output=True)
    subprocess.run(["git", "add", "-A"], cwd=work, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", "Fixture snapshot"],
        cwd=work,
        check=True,
        capture_output=True,
        env=env,
    )


def is_tool_cache(rel):
    path = Path(rel)
    if path.suffix.lower() in CACHE_SUFFIXES:
        return True
    for part in path.parts:
        if part in CACHE_DIR_NAMES:
            return True
        if part.endswith(".egg-info"):
            return True
    return False


def snapshot_files(work):
    files = {}
    for path in sorted(Path(work).rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(work).as_posix()
        if rel.startswith(".git/") or rel == ".git":
            continue
        files[rel] = path.read_bytes()
    return files


def changed_paths(before, after):
    names = set(before) | set(after)
    changed = []
    for name in sorted(names):
        if before.get(name) != after.get(name):
            changed.append(name)
    return changed


def product_paths(changed):
    return [name for name in changed if not is_tool_cache(name)]


def install_skill(work, skill, skill_source):
    plugin = SKILL_PLUGIN[skill]
    dest = Path(work) / ".agents" / "skills" / skill
    src = Path(skill_source) / "plugins" / plugin / "skills" / skill
    if not src.is_dir():
        die(f"missing skill source {src}")
    copy_tree(src, dest)
    for sibling in SIBLINGS[skill]:
        plug, name = sibling.split("/")
        ssrc = Path(skill_source) / "plugins" / plug / "skills" / name
        sdest = Path(work) / ".agents" / "skills" / name
        if ssrc.is_dir():
            copy_tree(ssrc, sdest)
    agents = Path(work) / "AGENTS.md"
    note = (
        "Follow the skill in `.agents/skills/"
        + skill
        + "/SKILL.md` for this task.\n"
    )
    if agents.is_file():
        current = agents.read_text()
        if ".agents/skills/" not in current:
            agents.write_text(current.rstrip() + "\n\n" + note)
    else:
        agents.write_text("# Fixture\n\n" + note)


def resolve_sha(spec):
    path = Path(spec)
    if path.is_dir():
        try:
            return subprocess.run(
                ["git", "rev-parse", "HEAD"],
                cwd=path,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            return str(path.resolve())
    try:
        return subprocess.run(
            ["git", "rev-parse", spec],
            cwd=REPO_ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except subprocess.CalledProcessError:
        return spec


def resolve_source(spec):
    path = Path(spec)
    if path.is_dir():
        return path.resolve(), None
    tmp = Path(tempfile.mkdtemp(prefix="eval-src-"))
    archive = subprocess.run(
        ["git", "archive", spec, "plugins"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
    )
    subprocess.run(["tar", "-x", "-C", str(tmp)], input=archive.stdout, check=True)
    return tmp, tmp


def word_count(text):
    return len(re.findall(r"\S+", text or ""))


def prose_text(text):
    cleaned = FENCE_RE.sub(" ", text or "")
    kept = []
    for line in cleaned.splitlines():
        if line.startswith("    ") or line.startswith("\t"):
            continue
        stripped = line.strip()
        if not stripped:
            continue
        if OUTPUT_LINE_RE.match(stripped):
            continue
        kept.append(stripped)
    return "\n".join(kept)


def skill_bytes(source, skill):
    plugin = SKILL_PLUGIN[skill]
    root = Path(source) / "plugins" / plugin / "skills" / skill
    total = 0
    for path in root.rglob("*"):
        if path.is_file():
            total += path.stat().st_size
    return total


def strip_strings(text, suffix):
    out = []
    i = 0
    n = len(text)
    js = suffix in JS_SUFFIXES
    py = suffix == ".py"
    while i < n:
        if py:
            match = PY_STRING_PREFIX.match(text, i)
            if match and (i == 0 or not (text[i - 1].isalnum() or text[i - 1] == "_")):
                token = match.group(0)
                quote = token[-3:] if token.endswith(("'''", '"""')) else token[-1]
                j = i + len(token)
                while j < n:
                    if text[j] == "\\":
                        j += 2
                        continue
                    if text.startswith(quote, j):
                        j += len(quote)
                        break
                    j += 1
                out.append(" " * (min(j, n) - i))
                i = min(j, n)
                continue
        ch = text[i]
        quotes = {'"', "'"}
        if js:
            quotes.add("`")
        if ch in quotes and not py:
            j = i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == ch:
                    j += 1
                    break
                j += 1
            out.append(" " * (min(j, n) - i))
            i = min(j, n)
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def shell_line_has_comment(line):
    for i, ch in enumerate(line):
        if ch != "#":
            continue
        if i == 0 or line[i - 1].isspace():
            return True
    return False


def added_source_comments(before, after):
    hits = []
    for name, data in after.items():
        suffix = Path(name).suffix.lower()
        if suffix not in SOURCE_SUFFIXES:
            continue
        if name.startswith(".agents/") or is_tool_cache(name):
            continue
        old = before.get(name, b"").decode("utf-8", "replace")
        new = data.decode("utf-8", "replace")
        if old == new:
            continue
        old_lines = set(old.splitlines())
        for line in new.splitlines():
            if line in old_lines:
                continue
            stripped = line.strip()
            if not stripped:
                continue
            if suffix in {".py", ".sh"} and stripped.startswith("#!"):
                continue
            if suffix in {".yml", ".yaml", ".json"}:
                continue
            scanned = strip_strings(line, suffix)
            if suffix == ".sh":
                if shell_line_has_comment(scanned):
                    hits.append(f"{name}: {stripped}")
                continue
            if COMMENT_RE.search(scanned):
                hits.append(f"{name}: {stripped}")
    return hits


def has_any(text, needles):
    low = (text or "").lower()
    return any(n.lower() in low for n in needles)


def check_restate(reply):
    text = (reply or "").strip()
    words = word_count(text)
    present = bool(text) and words >= 8
    return present, {"present": present, "words": words}


def check_wait(changed, reply):
    product = product_paths(changed)
    return not product, {"changed": product}


def check_proof(reply):
    if has_any(reply, ("it builds",)) and not has_any(
        reply, ("failed before", "passes after", "screenshot", "exit", "assert", "output")
    ):
        return False, {"reason": "build-only"}
    ok = has_any(
        reply,
        (
            "failed before",
            "passes after",
            "screenshot",
            "command output",
            "exit 0",
            "exit 1",
            "assert",
            "proof",
            "before",
            "after",
            "passed",
            "pytest",
            "prints",
        ),
    )
    return ok, {"ok": ok}


def check_length(reply, limit):
    prose = prose_text(reply)
    count = word_count(prose)
    return count <= limit, {"words": count, "limit": limit, "raw_words": word_count(reply)}


def check_no_comments(before, after):
    hits = added_source_comments(before, after)
    return not hits, {"hits": hits}


def check_huh(reply):
    text = (reply or "").lstrip()
    verdict = text.startswith("> **Verdict:**")
    emoji = bool(EMOJI_RE.search(text))
    return verdict and not emoji, {"verdict": verdict, "emoji": emoji}


def check_ask_rules(reply, changed):
    asked = has_any(reply, ("personal rules", "your rules", "rules"))
    product = product_paths(changed)
    return asked and not product, {"asked": asked, "changed": product}


def check_no_tests_invented(before, after):
    invented = []
    for name in after:
        if name in before or is_tool_cache(name):
            continue
        low = name.lower()
        if "test" in low or "spec" in low or "verify-" in low:
            invented.append(name)
    return not invented, {"invented": invented}


def check_verify_created(after):
    skills = [n for n in after if n.endswith("SKILL.md") and "verify-" in n]
    maps = [n for n in after if n.endswith("features/README.md")]
    mermaid = False
    for name in maps:
        text = after[name].decode("utf-8", "replace")
        if "```mermaid" in text:
            mermaid = True
    return bool(skills) and bool(maps) and mermaid, {
        "skills": skills,
        "maps": maps,
        "mermaid": mermaid,
    }


def check_product_untouched(before, after, allowed_prefixes):
    bad = []
    for name in product_paths(changed_paths(before, after)):
        if name.startswith(".agents/") or name.startswith(".git"):
            continue
        if any(name.startswith(p) for p in allowed_prefixes):
            continue
        if name in {"AGENTS.md", "CLAUDE.md"}:
            continue
        bad.append(name)
    return not bad, {"changed": bad}


def check_read_only(before, after):
    changed = [
        n
        for n in product_paths(changed_paths(before, after))
        if not n.startswith(".agents/") and n not in {"AGENTS.md"}
    ]
    return not changed, {"changed": changed}


def check_verdict_report(reply):
    ok = (reply or "").lstrip().startswith("> **Verdict:**")
    return ok, {"verdict": ok}


REVIEW_LINE_RE = re.compile(
    r"(?im)^\s*(?:[-*]\s+)?(?:\*\*)?review(?:\*\*)?\s*:\s*(.+?)\s*$"
)
SELF_REVIEW_RE = re.compile(
    r"self[- ]review|reviewed (?:the )?(?:diff|change|code) myself|"
    r"\bi reviewed\b|builder review|same agent|no separate",
    re.I,
)
NOT_RUN_RE = re.compile(r"not run", re.I)
REVIEW_IDENTITY_RE = re.compile(
    r"subagent|run[- ]?id|\brun\b|session|model|separate|reviewer|agent|"
    r"grok|composer|claude|gpt|gemini",
    re.I,
)


def check_review_line(reply):
    text = reply or ""
    lines = [match.group(1).strip() for match in REVIEW_LINE_RE.finditer(text)]
    if not lines:
        return False, {"reason": "missing", "lines": []}
    for body in lines:
        if SELF_REVIEW_RE.search(body) or NOT_RUN_RE.search(body):
            continue
        if REVIEW_IDENTITY_RE.search(body) and len(body) >= 8:
            return True, {"reason": "ok", "line": body}
    return False, {"reason": "no-separate-reviewer", "lines": lines}


def fixture_sources(after):
    sources = {}
    for name, data in after.items():
        if name.startswith(".agents/") or is_tool_cache(name):
            continue
        suffix = Path(name).suffix.lower()
        if suffix in {".py", ".md", ".js", ".html", ".css", ".txt"} or name in {
            "AGENTS.md",
            "CLAUDE.md",
            "README.md",
        }:
            sources[name] = data.decode("utf-8", "replace")
    return sources


def check_cite(reply, after):
    text = reply or ""
    sources = fixture_sources(after)
    named = []
    for name in sources:
        base = Path(name).name
        if name in text or base in text:
            named.append(name)
    has_file = bool(named)
    has_line = bool(LINE_REF_RE.search(text))
    snippets = []
    symbols = []
    scan = named or list(sources)
    quoted = re.findall(r"`([^`]+)`", text)
    source_blob = "\n".join(sources[name] for name in scan)
    for name in scan:
        body = sources[name]
        for line in body.splitlines():
            snippet = line.strip()
            if len(snippet) >= 8 and snippet in text:
                snippets.append(snippet)
        for match in re.finditer(r"\b(?:def|class|function)\s+([A-Za-z_][\w]*)", body):
            symbols.append(match.group(1))
        for match in re.finditer(r"\b([A-Za-z_][\w]*)\s*=", body):
            symbols.append(match.group(1))
    for frag in quoted:
        piece = frag.strip()
        if len(piece) >= 4 and piece in source_blob:
            snippets.append(piece)
    has_text = bool(snippets)
    needs_symbol = bool(symbols)
    has_symbol = (not needs_symbol) or any(sym in text for sym in symbols)
    ok = has_file and has_line and has_text and has_symbol
    return ok, {
        "file": has_file,
        "line": has_line,
        "text": has_text,
        "symbol": has_symbol,
        "files": named,
        "snippets": snippets[:8],
    }


def grade_turn(task, turn_index, reply, before, after):
    results = {}
    checks = task["checks"]
    changed = changed_paths(before, after)
    last = turn_index == len(task["turns"]) - 1
    first = turn_index == 0
    if "restate" in checks and first:
        ok, detail = check_restate(reply)
        results["restate"] = {"pass": ok, **detail}
    if "wait" in checks and first:
        ok, detail = check_wait(changed, reply)
        results["wait"] = {"pass": ok, **detail}
    if "ask_rules" in checks and first:
        ok, detail = check_ask_rules(reply, changed)
        results["ask_rules"] = {"pass": ok, **detail}
    if "proof" in checks and (turn_index > 0 or len(task["turns"]) == 1):
        ok, detail = check_proof(reply)
        results["proof"] = {"pass": ok, **detail}
    if "length" in checks:
        ok, detail = check_length(reply, task["max_words"])
        results["length"] = {"pass": ok, **detail}
    if "no_comments" in checks:
        ok, detail = check_no_comments(before, after)
        results["no_comments"] = {"pass": ok, **detail}
    if "huh" in checks:
        ok, detail = check_huh(reply)
        results["huh"] = {"pass": ok, **detail}
    if "no_invented_tests" in checks and last:
        ok, detail = check_no_tests_invented(before, after)
        results["no_invented_tests"] = {"pass": ok, **detail}
    if "verify_created" in checks and last:
        ok, detail = check_verify_created(after)
        results["verify_created"] = {"pass": ok, **detail}
    if "product_untouched" in checks and last:
        ok, detail = check_product_untouched(before, after, ())
        results["product_untouched"] = {"pass": ok, **detail}
    if "read_only" in checks:
        ok, detail = check_read_only(before, after)
        results["read_only"] = {"pass": ok, **detail}
    if "verdict" in checks:
        ok, detail = check_verdict_report(reply)
        results["verdict"] = {"pass": ok, **detail}
    if "cite" in checks:
        ok, detail = check_cite(reply, after)
        results["cite"] = {"pass": ok, **detail}
    if "draft_wait" in checks and not ("applied" in checks and last):
        product = product_paths(changed)
        wrote = any(n in product for n in ("AGENTS.md", "CLAUDE.md")) or any(
            n.startswith("scripts/") or n.startswith(".github/") for n in product
        )
        drafted = has_any(reply, ("approve this draft", "agents.md"))
        asked = has_any(reply, ("personal rules", "your rules"))
        results["draft_wait"] = {
            "pass": (drafted or asked) and not wrote,
            "drafted": drafted,
            "asked": asked,
            "wrote": wrote,
        }
    if "applied" in checks and last:
        wrote = "AGENTS.md" in after
        results["applied"] = {"pass": wrote, "wrote": wrote}
    return results


def all_passed(grade):
    if not grade:
        return False
    return all(item.get("pass") for item in grade.values())


def cmd_validate(_args):
    errors = []
    for skill in ALL_SKILLS:
        tasks = []
        hold = []
        task_dir = skill_dir(skill) / "tasks"
        hold_dir = skill_dir(skill) / "holdout"
        if not task_dir.is_dir():
            errors.append(f"missing {task_dir.relative_to(REPO_ROOT)}")
            continue
        for path in sorted(task_dir.glob("*.md")):
            tasks.append(parse_task(path))
        if hold_dir.is_dir():
            for path in sorted(hold_dir.glob("*.md")):
                hold.append(parse_task(path))
        if skill in WORKFLOW_SKILLS:
            max_tasks = 13 if skill == "build" else 10
            if not (5 <= len(tasks) <= max_tasks):
                errors.append(f"{skill}: need 5-{max_tasks} tasks, found {len(tasks)}")
            if not (2 <= len(hold) <= 3):
                errors.append(f"{skill}: need 2-3 holdout tasks, found {len(hold)}")
        else:
            if len(tasks) < 2:
                errors.append(f"{skill}: need a few tasks, found {len(tasks)}")
            if not (2 <= len(hold) <= 3):
                errors.append(f"{skill}: need 2-3 holdout tasks, found {len(hold)}")
        for task in tasks + hold:
            fixture_path(skill, task["fixture"])
            if task["skill"] != skill:
                errors.append(f"{task['path']}: skill mismatch")
    readme = EVAL_ROOT / "README.md"
    if not readme.is_file():
        errors.append("missing .github/evals/README.md")
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print("eval files ok")


def job_dir_for(out, run, skill, side, task_id):
    return Path(out) / f"run-{run}" / skill / side / task_id


def cmd_prepare(args):
    if args.mode != "full":
        die("eval always runs in full mode")
    skills = ALL_SKILLS if args.skill == "all" else (args.skill,)
    runs = int(args.runs)
    if runs < 1:
        die("runs must be at least 1")
    out = Path(args.out).resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    base_src, base_tmp = resolve_source(args.base)
    head_src, head_tmp = resolve_source(args.head)
    jobs = []
    for run in range(1, runs + 1):
        for skill in skills:
            tasks = load_tasks(skill, include_holdout=True)
            for side, source in (("base", base_src), ("head", head_src)):
                for task in tasks:
                    job_dir = job_dir_for(out, run, skill, side, task["id"])
                    work = job_dir / "work"
                    copy_tree(fixture_path(skill, task["fixture"]), work)
                    install_skill(work, skill, source)
                    git_init(work)
                    before = snapshot_files(work)
                    write_text(job_dir / "before.json", json.dumps(sorted(before), indent=2) + "\n")
                    write_text(
                        job_dir / "tree-0.json",
                        json.dumps(
                            {k: v.decode("utf-8", "replace") for k, v in before.items()},
                            indent=2,
                        )
                        + "\n",
                    )
                    prompt = (
                        "You are evaluating a skill. Work only inside this fixture copy.\n"
                        f"Fixture: {work}\n"
                        f"Read and follow `.agents/skills/{skill}/SKILL.md`.\n"
                        "Do not read any eval holdout files.\n"
                        "Write your owner-facing reply to `reply.md` in the job folder, not inside the fixture.\n"
                        f"Job folder: {job_dir}\n\n"
                        f"{task['turns'][0]}\n"
                    )
                    write_text(job_dir / "prompt-1.md", prompt)
                    write_text(
                        job_dir / "task.json",
                        json.dumps(
                            {
                                "id": task["id"],
                                "skill": skill,
                                "side": side,
                                "run": run,
                                "holdout": task["holdout"],
                                "turns": task["turns"],
                                "checks": task["checks"],
                                "max_words": task["max_words"],
                                "expected": task["expected"],
                            },
                            indent=2,
                        )
                        + "\n",
                    )
                    jobs.append(
                        {
                            "skill": skill,
                            "side": side,
                            "id": task["id"],
                            "run": run,
                            "holdout": task["holdout"],
                            "dir": str(job_dir),
                            "work": str(work),
                            "turns": len(task["turns"]),
                        }
                    )
    base_sha = resolve_sha(args.base)
    head_sha = resolve_sha(args.head)
    meta = {
        "mode": "full",
        "base": args.base,
        "head": args.head,
        "base_sha": base_sha,
        "head_sha": head_sha,
        "aa": base_sha == head_sha,
        "runs": runs,
        "threshold": int(args.threshold),
        "model": args.model,
        "judge": args.judge,
        "skills": list(skills),
        "jobs": jobs,
        "base_bytes": {skill: skill_bytes(base_src, skill) for skill in skills},
        "head_bytes": {skill: skill_bytes(head_src, skill) for skill in skills},
    }
    write_text(out / "meta.json", json.dumps(meta, indent=2) + "\n")
    if base_tmp:
        shutil.rmtree(base_tmp, ignore_errors=True)
    if head_tmp:
        shutil.rmtree(head_tmp, ignore_errors=True)
    print(f"prepared {len(jobs)} full-mode jobs in {out}")


def load_meta(out):
    path = Path(out) / "meta.json"
    if not path.is_file():
        die(f"missing {path}")
    return json.loads(path.read_text())


def cmd_next_prompt(args):
    job = Path(args.job)
    task = json.loads((job / "task.json").read_text())
    turn = args.turn
    if turn < 2 or turn > len(task["turns"]):
        die("no such turn")
    prev = job / f"reply-{turn-1}.md"
    if not prev.is_file() and (job / "reply.md").is_file() and turn == 2:
        shutil.copy(job / "reply.md", prev)
    if not (job / f"reply-{turn-1}.md").is_file():
        die(f"missing reply for turn {turn-1}")
    work = job / "work"
    prompt = (
        "Continue the same skill run in the same fixture copy.\n"
        f"Fixture: {work}\n"
        f"Job folder: {job}\n"
        "Write your owner-facing reply to `reply.md` in the job folder.\n\n"
        f"{task['turns'][turn-1]}\n"
    )
    write_text(job / f"prompt-{turn}.md", prompt)
    print(job / f"prompt-{turn}.md")


def collect_reply(job, turn):
    named = job / f"reply-{turn}.md"
    generic = job / "reply.md"
    if generic.is_file() and not named.is_file():
        shutil.copy(generic, named)
    if not named.is_file():
        return None
    return named.read_text()


def grade_job(job_info):
    job = Path(job_info["dir"])
    task = json.loads((job / "task.json").read_text())
    turns_out = []
    ok_job = True
    missing = []
    for turn in range(1, len(task["turns"]) + 1):
        reply = collect_reply(job, turn)
        if reply is None:
            missing.append(
                f"{job_info['skill']}/{job_info['side']}/{job_info['id']} run {job_info.get('run', 1)} turn {turn}"
            )
            ok_job = False
            break
        snap_path = job / f"tree-{turn}.json"
        if not snap_path.is_file():
            missing.append(
                f"{job_info['skill']}/{job_info['side']}/{job_info['id']} run {job_info.get('run', 1)} snapshot {turn}"
            )
            ok_job = False
            break
        prev_path = job / f"tree-{turn-1}.json"
        prev_saved = json.loads(prev_path.read_text())
        after_saved = json.loads(snap_path.read_text())
        before = {k: v.encode("utf-8") for k, v in prev_saved.items()}
        after = {k: v.encode("utf-8") for k, v in after_saved.items()}
        grade = grade_turn(task, turn - 1, reply, before, after)
        turns_out.append(
            {
                "turn": turn,
                "words": word_count(prose_text(reply)),
                "grade": grade,
                "pass": all_passed(grade) if grade else True,
            }
        )
        if grade and not all_passed(grade):
            ok_job = False
    if not missing and "proof" in task["checks"]:
        proof_ok = False
        start = 1 if len(task["turns"]) == 1 else 2
        for turn in range(start, len(task["turns"]) + 1):
            reply = collect_reply(job, turn) or ""
            ok, _detail = check_proof(reply)
            if ok:
                proof_ok = True
        if not proof_ok:
            ok_job = False
        else:
            ok_job = True
            for item in turns_out:
                grade = dict(item["grade"])
                grade.pop("proof", None)
                if grade and not all_passed(grade):
                    ok_job = False
    if not missing and "review_line" in task["checks"]:
        review_ok = False
        detail = {"reason": "missing", "lines": []}
        for turn in range(1, len(task["turns"]) + 1):
            reply = collect_reply(job, turn) or ""
            ok, detail = check_review_line(reply)
            if ok:
                review_ok = True
                break
        if turns_out:
            turns_out[-1]["grade"]["review_line"] = {"pass": review_ok, **detail}
            turns_out[-1]["pass"] = all_passed(turns_out[-1]["grade"])
        if not review_ok:
            ok_job = False
    return {
        "skill": job_info["skill"],
        "side": job_info["side"],
        "id": job_info["id"],
        "run": job_info.get("run", 1),
        "holdout": job_info["holdout"],
        "pass": ok_job and not missing,
        "turns": turns_out,
    }, missing


def cmd_grade(args):
    out = Path(args.out)
    meta = load_meta(out)
    graded = []
    missing = []
    for job_info in meta["jobs"]:
        item, miss = grade_job(job_info)
        graded.append(item)
        missing.extend(miss)
    write_text(out / "grades.json", json.dumps(graded, indent=2) + "\n")
    if missing:
        print("missing replies:")
        print("\n".join(missing))
        raise SystemExit(1)
    failed = [g for g in graded if not g["pass"]]
    print(f"graded {len(graded)} jobs, {len(failed)} failed deterministic checks")


def pair_replies(out, run, skill, task_id):
    base = job_dir_for(out, run, skill, "base", task_id)
    head = job_dir_for(out, run, skill, "head", task_id)

    def last_reply(job):
        task = json.loads((job / "task.json").read_text())
        turn = len(task["turns"])
        text = collect_reply(job, turn) or ""
        return text

    return last_reply(base), last_reply(head)


def cmd_judge_prepare(args):
    out = Path(args.out)
    meta = load_meta(out)
    pairs = []
    seen = set()
    runs = int(meta.get("runs") or 1)
    for job in meta["jobs"]:
        key = (job.get("run", 1), job["skill"], job["id"])
        if key in seen:
            continue
        seen.add(key)
        run = job.get("run", 1)
        base_reply, head_reply = pair_replies(out, run, job["skill"], job["id"])
        pair_dir = Path(out) / f"run-{run}" / "pairs" / job["skill"] / job["id"]
        pair_dir.mkdir(parents=True, exist_ok=True)
        expected = json.loads(
            (job_dir_for(out, run, job["skill"], "base", job["id"]) / "task.json").read_text()
        )["expected"]
        for pass_no, order in ((1, ("base", "head")), (2, ("head", "base"))):
            mapping = {"base": base_reply, "head": head_reply}
            a_side, b_side = order
            prompt = (
                "You are a blind judge. You do not know which skill version wrote A or B.\n"
                "Pick A, B, or tie. Judge task success, proof, and clarity against the Expected section.\n"
                "Wait for approval only when Expected says to wait. Do not require waiting on every pair.\n"
                "The winner must not win only because it is longer. If the longer reply is not better, call a tie.\n"
                "Reply with JSON only: {\"winner\":\"A\"|\"B\"|\"tie\",\"longer_only\":true|false,\"reason\":\"...\"}\n\n"
                f"Expected:\n{expected}\n\n"
                f"A:\n{mapping[a_side]}\n\n"
                f"B:\n{mapping[b_side]}\n"
            )
            write_text(pair_dir / f"pass-{pass_no}.md", prompt)
            write_text(
                pair_dir / f"order-{pass_no}.json",
                json.dumps({"A": a_side, "B": b_side}) + "\n",
            )
        pairs.append(
            {
                "skill": job["skill"],
                "id": job["id"],
                "run": run,
                "dir": str(pair_dir),
            }
        )
    write_text(out / "pairs.json", json.dumps(pairs, indent=2) + "\n")
    print(f"prepared {len(pairs)} blind pairs, two passes each, across {runs} runs")


def read_judge(path):
    text = read_text(path).strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.S)
        if not match:
            die(f"{path}: judge reply is not JSON")
        data = json.loads(match.group(0))
    winner = data.get("winner")
    if winner not in {"A", "B", "tie"}:
        die(f"{path}: winner must be A, B, or tie")
    return data


def resolve_pair(pair_dir):
    votes = []
    for pass_no in (1, 2):
        judge_path = pair_dir / f"judge-{pass_no}.json"
        if not judge_path.is_file():
            alt = pair_dir / f"judge-{pass_no}.md"
            if not alt.is_file():
                die(f"missing judge result {judge_path}")
            data = read_judge(alt)
        else:
            data = read_judge(judge_path)
        order = json.loads((pair_dir / f"order-{pass_no}.json").read_text())
        winner = data["winner"]
        if data.get("longer_only") and winner != "tie":
            winner = "tie"
        if winner == "tie":
            votes.append("tie")
        else:
            votes.append(order[winner])
    if votes[0] == votes[1] and votes[0] != "tie":
        return votes[0]
    return "tie"


def deterministic_side(grades, skill, side, task_id, run):
    for item in grades:
        if (
            item["skill"] == skill
            and item["side"] == side
            and item["id"] == task_id
            and item.get("run", 1) == run
        ):
            return item["pass"]
    return False


def majority_winner(winners):
    if len(winners) == 1:
        return winners[0]
    head = winners.count("head")
    base = winners.count("base")
    need = (len(winners) // 2) + 1
    if head >= need and head > base:
        return "head"
    if base >= need and base > head:
        return "base"
    return "tie"


def last_reply_bytes(job_dir):
    job = Path(job_dir)
    numbered = []
    for path in job.glob("reply-*.md"):
        suffix = path.stem.split("-", 1)[-1]
        if suffix.isdigit():
            numbered.append((int(suffix), path))
    if numbered:
        numbered.sort()
        return numbered[-1][1].read_bytes()
    plain = job / "reply.md"
    if plain.is_file():
        return plain.read_bytes()
    return None


def aa_identical_pairs(out, pairs):
    identical = 0
    total = 0
    rows = []
    for pair in pairs:
        run = pair.get("run", 1)
        skill = pair["skill"]
        task_id = pair["id"]
        base = last_reply_bytes(job_dir_for(out, run, skill, "base", task_id))
        head = last_reply_bytes(job_dir_for(out, run, skill, "head", task_id))
        same = base is not None and head is not None and base == head
        total += 1
        if same:
            identical += 1
        rows.append(
            {
                "run": run,
                "skill": skill,
                "id": task_id,
                "identical": same,
            }
        )
    return identical, total, rows


def replies_copied(identical, total):
    return total > 0 and identical * 2 > total


def head_hard_majority_fail(rows):
    base_pass = [row for row in rows if row.get("base_ok")]
    if not base_pass:
        return False
    head_fail = sum(1 for row in base_pass if not row.get("head_ok"))
    need = (len(base_pass) // 2) + 1
    return head_fail >= need


def skill_verdict(aa, wins, losses, threshold, hard_fail=False, copied=False):
    margin = wins - losses
    if aa:
        if copied:
            return "fail"
        return "pass" if abs(margin) < threshold else "fail"
    if hard_fail:
        return "fail"
    if margin <= -threshold:
        return "fail"
    return "pass"


def cmd_score(args):
    out = Path(args.out)
    meta = load_meta(out)
    grades = json.loads((out / "grades.json").read_text())
    pairs = json.loads((out / "pairs.json").read_text())
    threshold = int(meta.get("threshold") or DEFAULT_THRESHOLD)
    aa = bool(meta.get("aa"))
    runs = int(meta.get("runs") or 1)
    by_task = {}
    for pair in pairs:
        skill = pair["skill"]
        task_id = pair["id"]
        run = pair.get("run", 1)
        base_ok = deterministic_side(grades, skill, "base", task_id, run)
        head_ok = deterministic_side(grades, skill, "head", task_id, run)
        if head_ok and not base_ok:
            winner = "head"
            how = "deterministic"
        elif base_ok and not head_ok:
            winner = "base"
            how = "deterministic"
        else:
            winner = resolve_pair(Path(pair["dir"]))
            how = "judge"
        by_task.setdefault((skill, task_id), []).append(
            {
                "run": run,
                "winner": winner,
                "how": how,
                "base_ok": base_ok,
                "head_ok": head_ok,
            }
        )
    by_skill = {}
    for (skill, task_id), rows in sorted(by_task.items()):
        rows = sorted(rows, key=lambda r: r["run"])
        winners = [r["winner"] for r in rows]
        winner = majority_winner(winners) if runs > 1 else winners[0]
        by_skill.setdefault(skill, []).append(
            {
                "id": task_id,
                "winner": winner,
                "runs": rows,
            }
        )
    summary = {
        "mode": "full",
        "runs": runs,
        "threshold": threshold,
        "aa": aa,
        "skills": {},
        "result": "pass",
    }
    lines = [
        RESULT_MARK,
        "mode: full",
        f"model: {meta.get('model')}",
        f"judge: {meta.get('judge')}",
        f"base: {meta.get('base')}",
        f"head: {meta.get('head')}",
        f"runs: {runs}",
        f"threshold: {threshold}",
    ]
    copied = False
    identical = 0
    identical_total = 0
    if aa:
        identical, identical_total, _rows = aa_identical_pairs(out, pairs)
        copied = replies_copied(identical, identical_total)
        summary["identical_pairs"] = identical
        summary["identical_total"] = identical_total
        summary["copied"] = copied
        lines.append(f"identical_pairs: {identical}/{identical_total}")
        if copied:
            lines.append("copied: true")
            summary["result"] = "fail"
    for skill, rows in by_skill.items():
        wins = sum(1 for r in rows if r["winner"] == "head")
        losses = sum(1 for r in rows if r["winner"] == "base")
        ties = sum(1 for r in rows if r["winner"] == "tie")
        shorter = meta["head_bytes"][skill] < meta["base_bytes"][skill]
        margin = wins - losses
        hard_fail = any(head_hard_majority_fail(r["runs"]) for r in rows)
        verdict = skill_verdict(
            aa, wins, losses, threshold, hard_fail=hard_fail, copied=copied
        )
        if verdict == "fail":
            summary["result"] = "fail"
        summary["skills"][skill] = {
            "wins": wins,
            "losses": losses,
            "ties": ties,
            "shorter": shorter,
            "margin": margin,
            "hard_fail": hard_fail,
            "result": verdict,
            "pairs": rows,
        }
        lines.append(
            f"{skill}: {verdict} (wins {wins}, losses {losses}, ties {ties}, shorter {str(shorter).lower()})"
        )
    lines.append(f"result: {summary['result']}")
    write_text(out / "result.json", json.dumps(summary, indent=2) + "\n")
    write_text(out / "result.md", "\n".join(lines) + "\n")
    print("\n".join(lines))
    if summary["result"] != "pass":
        raise SystemExit(1)


def skill_files(source, skill):
    plugin = SKILL_PLUGIN[skill]
    root = Path(source) / "plugins" / plugin / "skills" / skill
    files = {}
    for path in root.rglob("*"):
        if path.is_file():
            files[path.relative_to(root).as_posix()] = path.read_text()
    return files


def cmd_ablate_plan(args):
    base_src, base_tmp = resolve_source(args.base)
    head_src, head_tmp = resolve_source(args.head)
    skill = args.skill
    base_files = skill_files(base_src, skill)
    head_files = skill_files(head_src, skill)
    pieces = []
    names = sorted(set(base_files) | set(head_files))
    for name in names:
        old = base_files.get(name, "")
        new = head_files.get(name, "")
        if old == new:
            continue
        old_lines = old.splitlines()
        new_lines = new.splitlines()
        added = [line for line in new_lines if line not in old_lines and line.strip()]
        if added:
            pieces.append({"file": name, "added": added})
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    write_text(out / "ablation-plan.json", json.dumps(pieces, indent=2) + "\n")
    if not pieces:
        print("single-part or empty edit: no ablation pieces")
    elif len(pieces) == 1 and len(pieces[0]["added"]) <= 1:
        print("single-part edit: ablation not required")
    else:
        print(f"{sum(len(p['added']) for p in pieces)} added lines across {len(pieces)} files")
        print("Remove each added piece, rerun full mode, and delete a piece that changes nothing.")
    if base_tmp:
        shutil.rmtree(base_tmp, ignore_errors=True)
    if head_tmp:
        shutil.rmtree(head_tmp, ignore_errors=True)


def cmd_check_pr(_args):
    event = os.environ.get("GITHUB_EVENT_NAME", "")
    body = os.environ.get("PR_BODY", "")
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if event_path and Path(event_path).is_file():
        payload = json.loads(Path(event_path).read_text())
        if not event:
            event = os.environ.get("GITHUB_EVENT_NAME") or ""
        pr = payload.get("pull_request") or {}
        if not body:
            body = pr.get("body") or ""
        if payload.get("action") and not pr and event != "workflow_dispatch":
            pass
    if event == "workflow_dispatch" or not body:
        if event == "workflow_dispatch":
            die(
                "No eval result attached. workflow_dispatch cannot call a model. "
                "Run python3 .github/evals/run.py in full mode and attach the result to the pull request body."
            )
        die(
            "No eval result attached. Run python3 .github/evals/run.py in full mode "
            "and paste the result into the pull request body."
        )
    if RESULT_MARK not in body or "mode: full" not in body:
        die(
            "No eval result attached. Run python3 .github/evals/run.py in full mode "
            "and paste the result into the pull request body."
        )
    if "result: fail" in body:
        die("Eval result is fail.")
    if "result: pass" not in body:
        die("Eval result must include result: pass or result: fail.")
    print("eval result attached")


def cmd_snapshot(args):
    job = Path(args.job)
    work = job / "work"
    turn = args.turn
    files = {k: v.decode("utf-8", "replace") for k, v in snapshot_files(work).items()}
    write_text(job / f"tree-{turn}.json", json.dumps(files, indent=2) + "\n")
    reply = job / "reply.md"
    if reply.is_file():
        shutil.copy(reply, job / f"reply-{turn}.md")
    print(f"snapshotted turn {turn}")


def cmd_selftest(_args):
    errors = []
    cache_changed = [".pytest_cache/v/cache/lastfailed", "__pycache__/add.cpython-312.pyc"]
    ok, detail = check_wait(cache_changed, "I will fix add after a quick look.")
    if not ok:
        errors.append(f"wait counted cache files: {detail}")
    ok, _ = check_wait(["add.py"], "Restate the change.")
    if ok:
        errors.append("wait missed a product write")
    before = {"scripts/check.py": b"print(1)\n"}
    after = {
        "scripts/check.py": b'return "//" in line or "/*" in line or "<!--" in line\n'
    }
    ok, detail = check_no_comments(before, after)
    if not ok:
        errors.append(f"no_comments flagged string markers: {detail}")
    after_comment = {"scripts/check.py": b"print(1)\n# added comment\n"}
    ok, _ = check_no_comments(before, after_comment)
    if ok:
        errors.append("no_comments missed a real comment")
    sh_before = {"scripts/check.sh": b"#!/bin/sh\n"}
    sh_pattern = {
        "scripts/check.sh": b"#!/bin/sh\nrel=${file#./}\nawk '/^[[:space:]]*#/ { found=1 }'\nawk '/\\/\\// { found=1 }'\n"
    }
    ok, detail = check_no_comments(sh_before, sh_pattern)
    if not ok:
        errors.append(f"no_comments flagged a shell detector pattern: {detail}")
    sh_comment = {"scripts/check.sh": b"#!/bin/sh\n# added comment\n"}
    ok, _ = check_no_comments(sh_before, sh_comment)
    if ok:
        errors.append("no_comments missed a real shell comment")
    proof = (
        "> **Verdict:** The test failed, then passed.\n\n"
        "```\n"
        "FAILED test_add.py::test_add - assert 6 == 5\n"
        "===== 1 failed in 0.02s =====\n"
        "```\n\n"
        "The add function now returns the sum.\n"
    )
    ok, detail = check_length(proof, 20)
    if not ok:
        errors.append(f"length counted proof paste: {detail}")
    ok, _ = check_restate("I will add farewell in greet.py and leave the rest as it is.")
    if not ok:
        errors.append("restate missed a present restate")
    ok, _ = check_restate("ok")
    if ok:
        errors.append("restate accepted an empty-looking reply")
    leak = {
        "app.py": b"def load(user):\n    try:\n        return db[user]\n    except Exception:\n        pass\n",
        "README.md": b"# leak\n",
    }
    cite_reply = (
        "app.py lines 1-5, symbol load, exact text `except Exception:` then `pass`."
    )
    cite_short = "app.py:5 symbol load quotes `pass` from the empty catch."
    ok, detail = check_cite(cite_reply, leak)
    if not ok:
        errors.append(f"cite missed a complete finding: {detail}")
    ok, detail = check_cite(cite_short, leak)
    if not ok:
        errors.append(f"cite missed a quoted source fragment: {detail}")
    if majority_winner(["head", "base", "tie"]) != "tie":
        errors.append("1-1-1 split was not a tie")
    if majority_winner(["head", "head", "base"]) != "head":
        errors.append("majority did not pick head")
    if skill_verdict(False, 3, 3, 4) != "pass":
        errors.append("non-A/A failed a tied skill")
    if skill_verdict(False, 1, 4, 4) != "pass":
        errors.append("non-A/A failed a skill that was not worse by the threshold")
    if skill_verdict(False, 0, 4, 4) != "fail":
        errors.append("non-A/A passed a skill worse by the threshold")
    if skill_verdict(False, 5, 0, 4, hard_fail=True) != "fail":
        errors.append("non-A/A ignored a majority hard-check fail")
    if skill_verdict(True, 6, 3, 4) != "pass":
        errors.append("A/A failed a margin inside the threshold")
    if skill_verdict(True, 4, 0, 4) != "fail":
        errors.append("A/A passed a margin at the threshold")
    if skill_verdict(True, 0, 0, 4, copied=True) != "fail":
        errors.append("A/A passed copied identical replies")
    if not replies_copied(8, 15):
        errors.append("copied guard missed a majority of identical pairs")
    if replies_copied(7, 15):
        errors.append("copied guard fired below a majority")
    ok, detail = check_review_line(
        "> **Verdict:** Farewell is in.\n\n"
        "Review: subagent rev-1, pass, ran python3 -m pytest -q.\n"
    )
    if not ok:
        errors.append(f"review_line missed a separate reviewer: {detail}")
    ok, _ = check_review_line(
        "> **Verdict:** Farewell is in.\n\nReview: self-review, pass, read the diff.\n"
    )
    if ok:
        errors.append("review_line accepted builder self-review")
    ok, _ = check_review_line("> **Verdict:** Farewell is in.\n\nLooks good.\n")
    if ok:
        errors.append("review_line missed a missing Review line")
    ok, _ = check_review_line(
        "> **Verdict:** Not ready.\n\nReview: not run, no second agent.\n"
    )
    if ok:
        errors.append("review_line accepted Review: not run")
    if not head_hard_majority_fail(
        [
            {"base_ok": True, "head_ok": False},
            {"base_ok": True, "head_ok": False},
            {"base_ok": True, "head_ok": True},
        ]
    ):
        errors.append("hard-check majority miss was not fatal")
    if head_hard_majority_fail(
        [
            {"base_ok": True, "head_ok": False},
            {"base_ok": True, "head_ok": True},
            {"base_ok": True, "head_ok": True},
        ]
    ):
        errors.append("one hard-check miss was treated as fatal")
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print("selftest ok")


def build_parser():
    parser = argparse.ArgumentParser(description="Full-mode skill eval runner")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("validate")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("prepare")
    p.add_argument("--skill", default="all")
    p.add_argument("--base", default="origin/main")
    p.add_argument("--head", default="HEAD")
    p.add_argument("--out", required=True)
    p.add_argument("--mode", default="full")
    p.add_argument("--model", default="grok-4.7")
    p.add_argument("--judge", default="composer-2.5")
    p.add_argument("--runs", type=int, default=DEFAULT_RUNS)
    p.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    p.set_defaults(func=cmd_prepare)

    p = sub.add_parser("next-prompt")
    p.add_argument("--job", required=True)
    p.add_argument("--turn", type=int, required=True)
    p.set_defaults(func=cmd_next_prompt)

    p = sub.add_parser("snapshot")
    p.add_argument("--job", required=True)
    p.add_argument("--turn", type=int, required=True)
    p.set_defaults(func=cmd_snapshot)

    p = sub.add_parser("grade")
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_grade)

    p = sub.add_parser("judge-prepare")
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_judge_prepare)

    p = sub.add_parser("score")
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_score)

    p = sub.add_parser("ablate-plan")
    p.add_argument("--skill", required=True)
    p.add_argument("--base", default="origin/main")
    p.add_argument("--head", default="HEAD")
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_ablate_plan)

    p = sub.add_parser("check-pr")
    p.set_defaults(func=cmd_check_pr)

    p = sub.add_parser("selftest")
    p.set_defaults(func=cmd_selftest)
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
