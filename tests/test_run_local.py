"""The Grasshopper CFD payload carries target=local when RunLocal is set.

Rhino is not installed on this machine. This checks the same field
CreateVWTCase and CreateSimpleCase write into the task body.
"""

from __future__ import annotations

from pathlib import Path


def test_cfd_tasks_send_target() -> None:
    text = Path("ComputeCS/tasks/CFDTasks.cs").read_text(encoding="utf-8")
    assert text.count('{"target", solution.RunLocal ? "local" : "aws"}') == 2


def test_solution_component_has_run_local_input() -> None:
    text = Path("ComputeGH/CFD/GHSolution.cs").read_text(encoding="utf-8")
    assert "RunLocal" in text
    assert "runLocal" in text
