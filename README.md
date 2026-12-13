# inspect-robots-playground

Learning playground for [inspect-robots](https://github.com/robocurve/inspect-robots), a framework for testing robot AI policies against embodiments (simulated or real).

## Setup

Requires Python 3.11–3.13 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
source .venv/bin/activate
```

## Run a test

CubePick is a mock arm and world — no hardware needed.

```bash
# CLI
inspect-robots run --task cubepick-reach --policy scripted --embodiment cubepick

# Python (same thing)
python run_cubepick.py
```

`inspect-robots list` shows all registered tasks, policies, embodiments, scorers, graders, and sinks.

## Inspecting runs

Each run writes a log to `logs/`:

```bash
inspect-robots inspect logs/<log>.json   # score a log
inspect-robots view logs/                # browsable index of all logs
inspect-robots analyze logs/             # run analyzers
```

Add `--no-rerun` to `run` to skip the live Rerun viewer.
