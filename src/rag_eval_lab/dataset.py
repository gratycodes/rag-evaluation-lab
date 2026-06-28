from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RetrievedDocument:
    document_id: str
    text: str


@dataclass(frozen=True)
class EvaluationCase:
    question: str
    expected_document_ids: set[str]
    retrieved_documents: list[RetrievedDocument]
    answer: str
    cited_document_ids: set[str]


def load_dataset(path: str | Path) -> list[EvaluationCase]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    cases: list[EvaluationCase] = []

    for item in raw["cases"]:
        cases.append(
            EvaluationCase(
                question=item["question"],
                expected_document_ids=set(item["expected_document_ids"]),
                retrieved_documents=[
                    RetrievedDocument(document_id=doc["document_id"], text=doc["text"])
                    for doc in item["retrieved_documents"]
                ],
                answer=item["answer"],
                cited_document_ids=set(item.get("cited_document_ids", [])),
            )
        )

    return cases

