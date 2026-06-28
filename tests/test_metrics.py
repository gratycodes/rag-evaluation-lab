from rag_eval_lab.dataset import EvaluationCase, RetrievedDocument
from rag_eval_lab.metrics import has_citation_coverage, is_grounded, recall_at_k, reciprocal_rank


def test_recall_at_k_finds_expected_document():
    case = EvaluationCase(
        question="How are jobs retried?",
        expected_document_ids={"runbook"},
        retrieved_documents=[
            RetrievedDocument("overview", "Architecture overview"),
            RetrievedDocument("runbook", "Jobs use exponential backoff"),
        ],
        answer="Jobs use exponential backoff.",
        cited_document_ids={"runbook"},
    )

    assert recall_at_k(case, 1) == 0.0
    assert recall_at_k(case, 2) == 1.0
    assert reciprocal_rank(case) == 0.5


def test_groundedness_uses_cited_context():
    case = EvaluationCase(
        question="How are jobs retried?",
        expected_document_ids={"runbook"},
        retrieved_documents=[
            RetrievedDocument("runbook", "Indexing jobs use exponential backoff after provider failures."),
        ],
        answer="Indexing jobs use exponential backoff after provider failures.",
        cited_document_ids={"runbook"},
    )

    assert has_citation_coverage(case)
    assert is_grounded(case)

