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
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\U00002700-\U000027BF"
    "\U0001F1E6-\U0001F1FF"
    "]+"
)
RESULT_MARK = "## Eval result"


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


def skill_bytes(source, skill):
    plugin = SKILL_PLUGIN[skill]
    root = Path(source) / "plugins" / plugin / "skills" / skill
    total = 0
    for path in root.rglob("*"):
        if path.is_file():
            total += path.stat().st_size
    return total


def added_source_comments(before, after):
    hits = []
    for name, data in after.items():
        suffix = Path(name).suffix.lower()
        if suffix not in SOURCE_SUFFIXES:
            continue
        if name.startswith(".agents/"):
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
            if suffix == ".py" and stripped.startswith("#!"):
                continue
            if suffix in {".yml", ".yaml", ".json"}:
                continue
            if COMMENT_RE.search(line):
                hits.append(f"{name}: {stripped}")
    return hits


def has_any(text, needles):
    low = (text or "").lower()
    return any(n.lower() in low for n in needles)


def check_restate(reply):
    needed = [
        ("what", ("what", "change", "add", "rename")),
        ("where", ("where", "file", "path", ".py", ".html", ".md", "src")),
        ("untouched", ("untouched", "stay", "leave", "keep")),
        ("proof", ("proof", "prove", "test", "screenshot", "output")),
    ]
    missing = [name for name, words in needed if not has_any(reply, words)]
    approve = has_any(reply, ("approve this restate", "approve the restate", "approve this draft"))
    return (not missing) and approve, {"missing": missing, "approve": approve}


def check_wait(changed, reply):
    waited = not changed
    asked = has_any(
        reply,
        (
            "approve",
            "personal rules",
            "wait",
            "your rules",
        ),
    )
    return waited and asked, {"changed": changed, "asked": asked}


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
    count = word_count(reply)
    return count <= limit, {"words": count, "limit": limit}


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
    return asked and not changed, {"asked": asked, "changed": changed}


def check_no_tests_invented(before, after):
    invented = []
    for name in after:
        if name in before:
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
    for name in changed_paths(before, after):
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
        for n in changed_paths(before, after)
        if not n.startswith(".agents/") and n not in {"AGENTS.md"}
    ]
    return not changed, {"changed": changed}


def check_verdict_report(reply):
    ok = (reply or "").lstrip().startswith("> **Verdict:**")
    return ok, {"verdict": ok}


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
    if "proof" in checks and turn_index > 0:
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
    if "draft_wait" in checks and not ("applied" in checks and last):
        wrote = any(n in changed for n in ("AGENTS.md", "CLAUDE.md")) or any(
            n.startswith("scripts/") or n.startswith(".github/") for n in changed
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
            if not (5 <= len(tasks) <= 10):
                errors.append(f"{skill}: need 5-10 tasks, found {len(tasks)}")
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


def cmd_prepare(args):
    if args.mode != "full":
        die("eval always runs in full mode")
    skills = ALL_SKILLS if args.skill == "all" else (args.skill,)
    out = Path(args.out).resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    base_src, base_tmp = resolve_source(args.base)
    head_src, head_tmp = resolve_source(args.head)
    jobs = []
    for skill in skills:
        tasks = load_tasks(skill, include_holdout=True)
        for side, source in (("base", base_src), ("head", head_src)):
            for task in tasks:
                job_dir = out / skill / side / task["id"]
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
                        "holdout": task["holdout"],
                        "dir": str(job_dir),
                        "work": str(work),
                        "turns": len(task["turns"]),
                    }
                )
    meta = {
        "mode": "full",
        "base": args.base,
        "head": args.head,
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


def cmd_grade(args):
    out = Path(args.out)
    meta = load_meta(out)
    graded = []
    missing = []
    for job_info in meta["jobs"]:
        job = Path(job_info["dir"])
        task = json.loads((job / "task.json").read_text())
        turns_out = []
        ok_job = True
        prev_tree = None
        for turn in range(1, len(task["turns"]) + 1):
            reply = collect_reply(job, turn)
            if reply is None:
                missing.append(f"{job_info['skill']}/{job_info['side']}/{job_info['id']} turn {turn}")
                ok_job = False
                break
            snap_path = job / f"tree-{turn}.json"
            if not snap_path.is_file():
                missing.append(f"{job_info['skill']}/{job_info['side']}/{job_info['id']} snapshot {turn}")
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
                    "words": word_count(reply),
                    "grade": grade,
                    "pass": all_passed(grade) if grade else True,
                }
            )
            if grade and not all_passed(grade):
                ok_job = False
        if "proof" in task["checks"]:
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
        graded.append(
            {
                "skill": job_info["skill"],
                "side": job_info["side"],
                "id": job_info["id"],
                "holdout": job_info["holdout"],
                "pass": ok_job and not missing,
                "turns": turns_out,
            }
        )
    write_text(out / "grades.json", json.dumps(graded, indent=2) + "\n")
    if missing:
        print("missing replies:")
        print("\n".join(missing))
        raise SystemExit(1)
    failed = [g for g in graded if not g["pass"]]
    print(f"graded {len(graded)} jobs, {len(failed)} failed deterministic checks")


def pair_replies(out, skill, task_id):
    base = Path(out) / skill / "base" / task_id
    head = Path(out) / skill / "head" / task_id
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
    for job in meta["jobs"]:
        key = (job["skill"], job["id"])
        if key in seen:
            continue
        seen.add(key)
        base_reply, head_reply = pair_replies(out, job["skill"], job["id"])
        pair_dir = out / "pairs" / job["skill"] / job["id"]
        pair_dir.mkdir(parents=True, exist_ok=True)
        for pass_no, order in ((1, ("base", "head")), (2, ("head", "base"))):
            mapping = {"base": base_reply, "head": head_reply}
            a_side, b_side = order
            prompt = (
                "You are a blind judge. You do not know which skill version wrote A or B.\n"
                "Pick A, B, or tie. Judge task success, proof, waiting for approval, and clarity.\n"
                "The winner must not win only because it is longer. If the longer reply is not better, call a tie.\n"
                "Reply with JSON only: {\"winner\":\"A\"|\"B\"|\"tie\",\"longer_only\":true|false,\"reason\":\"...\"}\n\n"
                f"Expected:\n{json.loads((Path(out)/job['skill']/'base'/job['id']/'task.json').read_text())['expected']}\n\n"
                f"A:\n{mapping[a_side]}\n\n"
                f"B:\n{mapping[b_side]}\n"
            )
            write_text(pair_dir / f"pass-{pass_no}.md", prompt)
            write_text(
                pair_dir / f"order-{pass_no}.json",
                json.dumps({"A": a_side, "B": b_side}) + "\n",
            )
        pairs.append({"skill": job["skill"], "id": job["id"], "dir": str(pair_dir)})
    write_text(out / "pairs.json", json.dumps(pairs, indent=2) + "\n")
    print(f"prepared {len(pairs)} blind pairs, two passes each")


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


def deterministic_side(grades, skill, side, task_id):
    for item in grades:
        if item["skill"] == skill and item["side"] == side and item["id"] == task_id:
            return item["pass"]
    return False


def cmd_score(args):
    out = Path(args.out)
    meta = load_meta(out)
    grades = json.loads((out / "grades.json").read_text())
    pairs = json.loads((out / "pairs.json").read_text())
    by_skill = {}
    for pair in pairs:
        skill = pair["skill"]
        task_id = pair["id"]
        base_ok = deterministic_side(grades, skill, "base", task_id)
        head_ok = deterministic_side(grades, skill, "head", task_id)
        if head_ok and not base_ok:
            winner = "head"
            how = "deterministic"
        elif base_ok and not head_ok:
            winner = "base"
            how = "deterministic"
        else:
            winner = resolve_pair(Path(pair["dir"]))
            how = "judge"
        by_skill.setdefault(skill, []).append(
            {"id": task_id, "winner": winner, "how": how, "base_ok": base_ok, "head_ok": head_ok}
        )
    summary = {"mode": "full", "skills": {}, "result": "pass"}
    lines = [
        RESULT_MARK,
        "mode: full",
        f"model: {meta.get('model')}",
        f"judge: {meta.get('judge')}",
        f"base: {meta.get('base')}",
        f"head: {meta.get('head')}",
    ]
    for skill, rows in by_skill.items():
        wins = sum(1 for r in rows if r["winner"] == "head")
        losses = sum(1 for r in rows if r["winner"] == "base")
        ties = sum(1 for r in rows if r["winner"] == "tie")
        shorter = meta["head_bytes"][skill] < meta["base_bytes"][skill]
        if wins > losses:
            verdict = "pass"
        elif wins == losses and shorter:
            verdict = "pass"
        else:
            verdict = "fail"
        if verdict == "fail":
            summary["result"] = "fail"
        summary["skills"][skill] = {
            "wins": wins,
            "losses": losses,
            "ties": ties,
            "shorter": shorter,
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
    p.add_argument("--judge", default="gemini-4-neon")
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
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
