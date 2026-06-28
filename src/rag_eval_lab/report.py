from __future__ import annotations

from dataclasses import asdict, dataclass

from .dataset import EvaluationCase
from .metrics import has_citation_coverage, is_grounded, recall_at_k, reciprocal_rank


@dataclass(frozen=True)
class EvaluationReport:
    questions: int
    recall_at_3: float
    mean_reciprocal_rank: float
    citation_coverage: float
    grounded_answer_rate: float

    def to_dict(self) -> dict[str, float | int]:
        return asdict(self)


def build_report(cases: list[EvaluationCase]) -> EvaluationReport:
    if not cases:
        return EvaluationReport(0, 0.0, 0.0, 0.0, 0.0)

    count = len(cases)
    return EvaluationReport(
        questions=count,
        recall_at_3=round(sum(recall_at_k(case, 3) for case in cases) / count, 4),
        mean_reciprocal_rank=round(sum(reciprocal_rank(case) for case in cases) / count, 4),
        citation_coverage=round(sum(has_citation_coverage(case) for case in cases) / count, 4),
        grounded_answer_rate=round(sum(is_grounded(case) for case in cases) / count, 4),
    )

