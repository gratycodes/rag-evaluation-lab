import json
import subprocess
import sys


def test_module_entrypoint_prints_report():
    result = subprocess.run(
        [sys.executable, "-m", "rag_eval_lab", "evaluate", "examples/sample_dataset.json"],
        capture_output=True,
        text=True,
        check=True,
        env={"PYTHONPATH": "src"},
    )
    report = json.loads(result.stdout)
    assert report["questions"] == 3
