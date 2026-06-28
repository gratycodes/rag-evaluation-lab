# Evaluation Strategy

## Evaluation Layers

RAG quality should be measured at multiple layers:

- Retrieval: did the system find the right documents?
- Ranking: did the best evidence appear early?
- Citation: did the answer cite relevant evidence?
- Groundedness: does the answer align with cited context?
- Regression: did a model, prompt, chunking, or embedding change make quality worse?

## Dataset Design

Each evaluation case includes:

- user question
- expected source document IDs
- retrieved documents
- generated answer
- cited document IDs

This keeps the harness model-agnostic. The same dataset can evaluate different retrievers, embedding models, prompts, and answer generators.

## Production Extensions

- Add domain labels to each case, such as onboarding, compliance, billing, or support.
- Track score changes over time in CI.
- Add manually reviewed golden answers for high-value workflows.
- Use LLM-as-judge only as a secondary signal, not the only quality measure.

