# RAG Evaluation Lab

RAG Evaluation Lab is an AI engineering showcase for measuring retrieval-augmented generation quality. It focuses on evaluation design, dataset structure, retrieval metrics, answer faithfulness checks, and repeatable experiments.

This repository complements product AI projects by showing how to evaluate whether a RAG system is actually useful, grounded, and improving over time.

## What This Shows

- Practical AI/ML evaluation workflow for RAG systems
- Retrieval metrics such as recall@k and mean reciprocal rank
- Answer quality checks for citation coverage and groundedness
- Dataset-first experiment design
- CLI-based repeatable evaluations for CI
- Clear separation between examples, metrics, reports, and adapters

## Why This Matters

Building an AI feature is not enough. Senior AI/product engineers need to answer:

- Did retrieval find the right evidence?
- Did the generated answer use that evidence?
- Are regressions visible before deployment?
- Which documents, queries, or domains are failing?
- Can we compare model or embedding changes objectively?

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
python -m rag_eval_lab evaluate examples/sample_dataset.json
pytest
```

On macOS or Linux, activate with:

```bash
source .venv/bin/activate
```

## Example Output

```json
{
  "questions": 3,
  "recall_at_3": 0.67,
  "mean_reciprocal_rank": 0.5,
  "citation_coverage": 0.67,
  "grounded_answer_rate": 0.67
}
```

## Repository Layout

```text
src/rag_eval_lab/
  cli.py          command-line evaluation entrypoint
  dataset.py      dataset schema and loading
  metrics.py      retrieval and answer quality metrics
  report.py       report aggregation
examples/
  sample_dataset.json
docs/
  evaluation-strategy.md
tests/
```

## Roadmap

- [x] Dataset schema
- [x] Retrieval metrics
- [x] Citation and groundedness checks
- [x] CLI evaluation command
- [x] Unit tests
- [ ] HTML report generation
- [ ] LLM-as-judge adapter with strict prompt templates
- [ ] Experiment comparison command
- [ ] GitHub Actions report artifact upload

