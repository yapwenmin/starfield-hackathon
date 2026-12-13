"""Usage: python run.py examples/hello/task.json [workspace]
Env: FACTORY_MODEL, FACTORY_BASE_URL, FACTORY_API_KEY (any OpenAI-compatible endpoint)."""
import json
import sys

from factory.bus import LocalBus
from factory.llm import LLM
from factory.runner import run_factory

with open(sys.argv[1], encoding="utf-8") as f:
    task = json.load(f)
ws = sys.argv[2] if len(sys.argv) > 2 else "workspace"
done = run_factory(task, LLM(), LocalBus(), ws)
print("Stages passed:", done, f"({len(done)}/{len(task['stages'])})")
