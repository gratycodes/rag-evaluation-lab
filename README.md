# rag-evaluation-lab

A small, dependency-free Python harness for scoring retrieval-augmented generation (RAG) output. You give it a JSON file of questions, the documents your retriever returned, the generated answer, and the documents the answer cited. It prints retrieval and answer metrics as JSON.

## Why

When you change a chunking strategy, an embedding model, or a prompt, you need a quick, repeatable number that tells you whether retrieval and citations got better or worse. This harness is model-agnostic: it scores logged outputs, so it works with any retriever or LLM and can run in CI without API keys.

## What it measures

| Metric | How it is computed |
| --- | --- |
| `recall_at_3` | Share of expected document IDs found in the top 3 retrieved documents, averaged over cases |
| `mean_reciprocal_rank` | 1 / rank of the first expected document (0 if none), averaged |
| `citation_coverage` | Share of cases where the answer cites at least one expected document |
| `grounded_answer_rate` | Share of cases where at least 35% of the answer's longer words (6+ characters) appear in the cited documents' text |

## Run it

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

python -m rag_eval_lab evaluate examples/sample_dataset.json
# or, after install: rag-eval evaluate examples/sample_dataset.json
pytest
```

Output for the bundled sample dataset:

```json
{
  "questions": 3,
  "recall_at_3": 0.6667,
  "mean_reciprocal_rank": 0.5,
  "citation_coverage": 0.6667,
  "grounded_answer_rate": 0.6667
}
```

## Dataset format

```json
{
  "cases": [
    {
      "question": "What retry policy should indexing jobs use?",
      "expected_document_ids": ["runbook-indexing"],
      "retrieved_documents": [{ "document_id": "runbook-indexing", "text": "..." }],
      "answer": "Indexing jobs use exponential backoff ...",
      "cited_document_ids": ["runbook-indexing"]
    }
  ]
}
```

See `examples/sample_dataset.json` and `docs/evaluation-strategy.md`.

## Layout

```text
src/rag_eval_lab/
  dataset.py   JSON loading into typed dataclasses
  metrics.py   recall@k, reciprocal rank, citation coverage, groundedness
  report.py    aggregates per-case metrics into one report
  cli.py       `evaluate` command
tests/         unit tests for metrics, report and CLI
```

## Stack

Python 3.11+, standard library only, pytest, GitHub Actions.

## Limitations

- Groundedness is a lexical word-overlap heuristic, not semantic entailment. It can be fooled by paraphrase or by copying text without meaning.
- `k` is fixed at 3 in the report.
- It scores outputs you already have; it does not run a retriever or an LLM.
- No per-case breakdown, run comparison, or LLM-as-judge yet.

## License

MIT
