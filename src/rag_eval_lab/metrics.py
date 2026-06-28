from __future__ import annotations

from .dataset import EvaluationCase


def recall_at_k(case: EvaluationCase, k: int) -> float:
    retrieved = {doc.document_id for doc in case.retrieved_documents[:k]}
    if not case.expected_document_ids:
        return 1.0
    return len(case.expected_document_ids & retrieved) / len(case.expected_document_ids)


def reciprocal_rank(case: EvaluationCase) -> float:
    for index, doc in enumerate(case.retrieved_documents, start=1):
        if doc.document_id in case.expected_document_ids:
            return 1 / index
    return 0.0


def has_citation_coverage(case: EvaluationCase) -> bool:
    return bool(case.expected_document_ids & case.cited_document_ids)


def is_grounded(case: EvaluationCase) -> bool:
    cited_text = " ".join(
        doc.text.lower()
        for doc in case.retrieved_documents
        if doc.document_id in case.cited_document_ids
    )
    answer_terms = {
        term.strip(".,:;!?()[]").lower()
        for term in case.answer.split()
        if len(term.strip(".,:;!?()[]")) >= 6
    }
    if not answer_terms:
        return False
    matched_terms = {term for term in answer_terms if term in cited_text}
    return len(matched_terms) / len(answer_terms) >= 0.35

