"""Keep PR scoring independent from write and OIDC permissions."""

from pathlib import Path

import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "freshness.yml"


def test_scoring_is_read_only_and_no_pr_job_receives_the_semantic_key():
    workflow = yaml.safe_load(WORKFLOW.read_text())
    jobs = workflow["jobs"]
    assert workflow["permissions"] == {}
    assert jobs["freshness"]["permissions"] == {"contents": "read"}
    for name, job in jobs.items():
        if name != "claude-semantic-check":
            assert "id-token" not in job["permissions"]
            assert "secrets." not in str(job["steps"])

    semantic = jobs["claude-semantic-check"]
    assert "github.event_name != 'pull_request'" in semantic["if"]
    assert "github.ref == 'refs/heads/main'" in semantic["if"]
    assert "needs.freshness.outputs.gray_count > 0" in semantic["if"]
    assert semantic["permissions"] == {"contents": "read", "id-token": "write"}


def test_comments_use_only_the_trusted_base_formatter_and_downloaded_data():
    comment = yaml.safe_load(WORKFLOW.read_text())["jobs"]["pr-comment"]
    assert comment["permissions"] == {"contents": "read", "pull-requests": "write"}
    assert "github.base_ref == 'main'" in comment["if"]
    assert "github.event.pull_request.head.repo.full_name == github.repository" in comment["if"]
    checkout = [
        step for step in comment["steps"] if step.get("uses", "").startswith("actions/checkout@")
    ]
    assert len(checkout) == 1
    assert checkout[0]["with"]["ref"] == "${{ github.event.pull_request.base.sha }}"
    assert checkout[0]["with"]["persist-credentials"] is False
    scripts = [step["run"] for step in comment["steps"] if "run" in step]
    assert len(scripts) == 1
    assert "python -I .github/scripts/format_pr_comment.py" in scripts[0]
