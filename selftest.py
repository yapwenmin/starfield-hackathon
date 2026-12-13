"""Offline self-test of the loop with scripted agents: stage 1 fails once, then passes."""
import json
import shutil
import tempfile

from factory.bus import LocalBus
from factory.llm import ScriptedLLM
from factory.runner import run_factory

good1 = "### FILE: calc.py\n```\ndef add(a,b):\n    return a+b\n```"
bad1 = "### FILE: calc.py\n```\ndef add(a,b):\n    return a-b\n```"
good2 = "### FILE: calc.py\n```\ndef add(a,b):\n    return a+b\ndef mul(a,b):\n    return a*b\n```"
# call order: planner, builder, reviewer, builder, then planner, builder for stage 2
llm = ScriptedLLM(["plan1", bad1, "use + not -", good1, "plan2", good2])
d = tempfile.mkdtemp()
with open("examples/hello/task.json", encoding="utf-8") as f:
    task = json.load(f)
done = run_factory(task, llm, LocalBus(d + "/h.jsonl"), d + "/ws")
assert done == ["add", "mul"], done
print("SELFTEST OK")
shutil.rmtree(d, ignore_errors=True)
