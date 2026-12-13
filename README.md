# Starfield Dark Factory

A test-driven multi-agent software factory. A planner, builder and reviewer hand work to each other stage by stage. Every handoff is logged to `logs/handoffs.jsonl`, and every earlier stage is re-tested after each build so a new stage cannot break an old one.

## Run

```
python selftest.py                      # offline check of the loop
set FACTORY_MODEL=<model>               # any OpenAI-compatible endpoint
set FACTORY_BASE_URL=http://localhost:11434/v1
set FACTORY_API_KEY=<key>
python run.py examples/hello/task.json
```

A task is `{"stages": [{"name", "spec", "test_cmd"}]}`. `test_cmd` is run inside the workspace and must exit 0 to pass.

## Status

- Planner / builder / reviewer loop with retries: working (offline self-test passes)
- BAND transport: `factory/bus.py` `BandBus` is a stub, to be wired once the BAND connection details are known
