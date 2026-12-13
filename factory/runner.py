import json
import os
import subprocess

from .agents import Agent, PLANNER, BUILDER, REVIEWER, parse_files


def snapshot(ws):
    files = {}
    for root, _, names in os.walk(ws):
        for n in names:
            p = os.path.join(root, n)
            try:
                with open(p, encoding="utf-8") as f:
                    files[os.path.relpath(p, ws)] = f.read()
            except Exception:
                pass
    return files


def run_tests(cmd, ws):
    p = subprocess.run(cmd, shell=True, cwd=ws, capture_output=True, text=True, timeout=600)
    return p.returncode == 0, (p.stdout + p.stderr)[-4000:]


def run_factory(task, llm, bus, workspace, max_retries=4, builder_llm=None):
    """task = {"stages":[{"name","spec","test_cmd"}]}. Stages run in order; earlier stages are
    re-tested after every build so a new stage can never silently break an old one."""
    os.makedirs(workspace, exist_ok=True)
    planner = Agent("planner", PLANNER, llm, bus)
    builder = Agent("builder", BUILDER, builder_llm or llm, bus)
    reviewer = Agent("reviewer", REVIEWER, llm, bus)
    passed = []
    for st in task["stages"]:
        bus.send("orchestrator", "planner", "stage_start", st["spec"], f"begin stage {st['name']}")
        plan = planner.think(f"Stage spec:\n{st['spec']}\n\nCurrent files:\n{json.dumps(snapshot(workspace))[:6000]}")
        bus.send("planner", "builder", "plan", plan, "plan ready, please implement")
        feedback, ok = "", False
        for attempt in range(1, max_retries + 1):
            out = builder.think(f"Plan:\n{plan}\n\nReviewer feedback:\n{feedback or 'none'}\n\n"
                                f"Current files:\n{json.dumps(snapshot(workspace))[:8000]}")
            for path, content in parse_files(out).items():
                full = os.path.join(workspace, path)
                os.makedirs(os.path.dirname(full) or workspace, exist_ok=True)
                with open(full, "w", encoding="utf-8") as f:
                    f.write(content)
            bus.send("builder", "reviewer", "build", f"attempt {attempt}", "code written, please test")
            ok, log = True, ""
            for prev in passed + [st]:  # regression-check every stage so far
                good, o = run_tests(prev["test_cmd"], workspace)
                if not good:
                    ok, log = False, f"[{prev['name']}]\n{o}"
                    break
            if ok:
                bus.send("reviewer", "orchestrator", "pass", st["name"], "all tests green")
                break
            feedback = reviewer.think(f"Failing output:\n{log}")
            bus.send("reviewer", "builder", "fail", feedback, f"attempt {attempt} failed")
        if not ok:
            bus.send("orchestrator", "orchestrator", "stop", st["name"], "stage failed after retries")
            break
        passed.append(st)
    return [s["name"] for s in passed]
