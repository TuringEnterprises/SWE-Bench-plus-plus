from swebench.harness import run_evaluation
from swebench.harness.constants import LOG_TEST_BEFORE_OUTPUT, LOG_TEST_OUTPUT


def test_rewrite_reports_selects_only_instances_with_post_patch_logs(tmp_path, monkeypatch):
    dataset = [{"instance_id": key} for key in ("after", "before", "missing")]
    predictions = {
        key: {"instance_id": key, "model_name_or_path": "org/model"}
        for key in ("after", "before", "missing")
    }
    monkeypatch.setattr(run_evaluation, "load_swebench_dataset", lambda name, split: dataset)
    monkeypatch.setattr(run_evaluation, "RUN_EVALUATION_LOG_DIR", tmp_path)
    run_dir = tmp_path / "run" / "org__model"
    for key, filename in (("after", LOG_TEST_OUTPUT), ("before", LOG_TEST_BEFORE_OUTPUT)):
        log_dir = run_dir / key
        log_dir.mkdir(parents=True)
        (log_dir / filename).write_text("test output")

    selected = run_evaluation.get_dataset_from_preds(
        "dataset", "test", None, predictions, "run", rewrite_reports=True
    )

    assert selected == [{"instance_id": "after"}]
