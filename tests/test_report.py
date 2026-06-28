from rag_eval_lab.dataset import load_dataset
from rag_eval_lab.report import build_report


def test_build_report_from_sample_dataset():
    cases = load_dataset("examples/sample_dataset.json")
    report = build_report(cases)

    assert report.questions == 3
    assert report.recall_at_3 > 0
    assert report.mean_reciprocal_rank > 0

