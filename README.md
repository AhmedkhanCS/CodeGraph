# CodeGraph

A self-hosted tool that reads a Python repo, maps out how its functions and files connect, finds the right context for a bug, and tests AI-written patches inside a locked-down Docker container.

I’m building this before starting my BS in Computer Science / AI & ML so I actually learn how compilers, graphs, queues, containers, and ML evals fit together in real code—not just on slides.

## What It Actually Does

1. Maps the repo: Parses Python files with `tree-sitter` to track functions, classes, imports, and who calls what.
2. Finds relevant code: Combines keyword search (BM25), embeddings (`pgvector`), and graph neighbors so the model isn't guessing blindly.
3. Tests fixes safely: Applies a proposed patch inside a Docker container (no internet, tight memory/CPU limits, timeout) and runs `pytest`.
4. Shows the work: Tracks agent steps, diffs, and test results in a simple UI.

## How Data Moves

```text
Repo / Webhook ─► API ─► Worker Queue ─► AST Graph + Hybrid Index
                                                │
                         ┌──────────────────────┴──────────────────────┐
                         ▼                                             ▼
                Agent Loop (plan/fix)                         Docker Sandbox (pytest)
                         └──────────────────────┬──────────────────────┘
                                                ▼
                                     UI (graph, trace, diff)

## How to run (Week 1)

Needs Python 3.12 or newer and Git.

    cd backend
    py -3.14 -m venv .venv
    .venv\Scripts\python -m pip install -e ".[dev]"
    .venv\Scripts\codegraph https://github.com/pallets/click
    .venv\Scripts\python -m pytest -q

`codegraph <GitHub link>` downloads a project and lists its Python files.
