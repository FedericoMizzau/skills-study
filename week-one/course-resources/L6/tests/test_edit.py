"""Tests for the edit command."""

import json

from task.commands import app


class TestEdit:
    """Test suite for edit command."""

    # -- Editing individual fields --------------------------------------

    def test_edits_title_only(self, runner, sample_data):
        """Test editing just the title, preserving priority/done/due_date."""
        result = runner.invoke(app, ["edit", "1", "--title", "Buy oat milk"])

        assert result.exit_code == 0
        assert "Updated: Buy oat milk" in result.output

        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].title == "Buy oat milk"
        # Other fields preserved
        assert tasks[0].priority.value == "low"
        assert tasks[0].done is False

    def test_edits_title_with_short_option(self, runner, sample_data):
        """Test editing title with -t short option."""
        result = runner.invoke(app, ["edit", "1", "-t", "Renamed task"])

        assert result.exit_code == 0
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].title == "Renamed task"

    def test_edits_priority_only(self, runner, sample_data):
        """Test editing just the priority, preserving title/done/due_date."""
        result = runner.invoke(app, ["edit", "1", "--priority", "high"])

        assert result.exit_code == 0
        assert "Updated: First task" in result.output

        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].priority.value == "high"
        # Title preserved
        assert tasks[0].title == "First task"
        assert tasks[0].done is False

    def test_edits_priority_with_short_option(self, runner, sample_data):
        """Test editing priority with -p short option."""
        result = runner.invoke(app, ["edit", "1", "-p", "medium"])

        assert result.exit_code == 0
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].priority.value == "medium"

    def test_priority_edit_is_case_insensitive(self, runner, sample_data):
        """Test that priority option is case-insensitive."""
        result = runner.invoke(app, ["edit", "1", "--priority", "HIGH"])

        assert result.exit_code == 0
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].priority.value == "high"

    def test_edits_title_and_priority_together(self, runner, sample_data):
        """Test editing both title and priority in one call."""
        result = runner.invoke(
            app, ["edit", "1", "--title", "Updated title", "--priority", "high"]
        )

        assert result.exit_code == 0
        assert "Updated: Updated title" in result.output

        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].title == "Updated title"
        assert tasks[0].priority.value == "high"

    def test_editing_does_not_support_due_date(self, runner, sample_data):
        """The edit command has no --due/-d option to edit due_date.

        This documents current behavior: only --title/-t and
        --priority/-p are supported. Passing an unknown option should
        fail with typer's own "no such option" error rather than being
        silently accepted.
        """
        result = runner.invoke(app, ["edit", "1", "--due", "2025-12-31"])

        assert result.exit_code != 0
        assert "no such option" in result.output.lower()

    def test_editing_preserves_existing_due_date(self, runner, sample_data):
        """Editing title/priority should not touch an existing due_date."""
        # sample_data task 2 has a due_date set
        result = runner.invoke(app, ["edit", "2", "--title", "Second task renamed"])

        assert result.exit_code == 0
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[1].title == "Second task renamed"
        assert tasks[1].due_date is not None

    # -- No fields provided ----------------------------------------------

    def test_no_fields_provided_is_a_noop(self, runner, sample_data):
        """Test that calling edit with no --title/--priority is a no-op."""
        result = runner.invoke(app, ["edit", "1"])

        assert result.exit_code == 0
        assert "no edits were done" in result.output.lower()

        # Nothing changed in storage
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].title == "First task"
        assert tasks[0].priority.value == "low"

    def test_no_fields_provided_does_not_touch_storage_file(self, runner, temp_storage, sample_data):
        """Test that a no-op edit doesn't rewrite storage contents at all."""
        before = temp_storage.read_text()

        runner.invoke(app, ["edit", "1"])

        after = temp_storage.read_text()
        assert before == after

    # -- Nonexistent task ID -----------------------------------------------

    def test_nonexistent_task_id_shows_error(self, runner, sample_data):
        """Test editing a task ID beyond range shows error."""
        result = runner.invoke(app, ["edit", "999", "--title", "Nope"])

        assert result.exit_code == 2
        assert "Task 999 not found" in result.output

    def test_task_id_zero_shows_error(self, runner, sample_data):
        """Test that task ID of 0 is rejected as invalid."""
        result = runner.invoke(app, ["edit", "0", "--title", "Nope"])

        assert result.exit_code == 2
        assert "Task ID must be positive" in result.output

    def test_edit_on_empty_storage_shows_not_found(self, runner, temp_storage):
        """Test editing when there are no tasks at all."""
        result = runner.invoke(app, ["edit", "1", "--title", "Nope"])

        assert result.exit_code == 2
        assert "Task 1 not found" in result.output

    # -- Invalid priority --------------------------------------------------

    def test_invalid_priority_shows_error(self, runner, sample_data):
        """Test that an invalid priority value is rejected."""
        result = runner.invoke(app, ["edit", "1", "--priority", "urgent"])

        assert result.exit_code == 2
        assert "Invalid priority: urgent" in result.output
        assert "Use low, medium, or high" in result.output

        # Storage unchanged
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].priority.value == "low"

    # -- Invalid / empty title ----------------------------------------------

    def test_empty_title_shows_error(self, runner, sample_data):
        """Test that an empty title is rejected."""
        result = runner.invoke(app, ["edit", "1", "--title", ""])

        assert result.exit_code == 2
        assert "Title cannot be empty" in result.output

    def test_whitespace_only_title_shows_error(self, runner, sample_data):
        """Test that a whitespace-only title is rejected."""
        result = runner.invoke(app, ["edit", "1", "--title", "   "])

        assert result.exit_code == 2
        assert "Title cannot be empty" in result.output

        # Storage unchanged
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].title == "First task"

    def test_strips_title_whitespace(self, runner, sample_data):
        """Test that surrounding whitespace on a valid title is stripped."""
        result = runner.invoke(app, ["edit", "1", "--title", "  Trimmed title  "])

        assert result.exit_code == 0
        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].title == "Trimmed title"

    # -- Persistence ---------------------------------------------------------

    def test_persists_title_change_across_reload(self, runner, temp_storage, sample_data):
        """Test that a title edit is actually persisted to the JSON file."""
        runner.invoke(app, ["edit", "1", "--title", "Persisted title"])

        data = json.loads(temp_storage.read_text())
        assert data["tasks"][0]["title"] == "Persisted title"

    def test_persists_priority_change_across_reload(self, runner, temp_storage, sample_data):
        """Test that a priority edit is actually persisted to the JSON file."""
        runner.invoke(app, ["edit", "2", "--priority", "medium"])

        data = json.loads(temp_storage.read_text())
        assert data["tasks"][1]["priority"] == "medium"

    def test_persists_across_separate_load_calls(self, runner, sample_data):
        """Test that changes are visible via a fresh load_tasks() call."""
        runner.invoke(app, ["edit", "1", "--title", "First reload check", "-p", "high"])

        from task.storage import load_tasks
        tasks_first_load = load_tasks()
        tasks_second_load = load_tasks()

        assert tasks_first_load[0].title == "First reload check"
        assert tasks_second_load[0].title == "First reload check"
        assert tasks_first_load[0].priority.value == "high"
        assert tasks_second_load[0].priority.value == "high"

    def test_only_edits_specified_task(self, runner, sample_data):
        """Test that editing one task doesn't affect others."""
        runner.invoke(app, ["edit", "1", "--title", "Changed"])

        from task.storage import load_tasks
        tasks = load_tasks()
        assert tasks[0].title == "Changed"
        assert tasks[1].title == "Second task"
        assert tasks[1].priority.value == "high"
