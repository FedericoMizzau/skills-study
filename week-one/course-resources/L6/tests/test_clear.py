"""Tests for the clear command."""

from task.commands import app
from task.storage import load_tasks


class TestClear:
    """Test suite for clear command."""

    def test_deletes_task_with_force(self, runner, sample_data):
        """Test deleting a task with --force skips confirmation."""
        result = runner.invoke(app, ["clear", "1", "--force"])

        assert result.exit_code == 0
        assert "Deleted 'First task'" in result.output

        tasks = load_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Second task"

    def test_deletes_task_with_short_force_flag(self, runner, sample_data):
        """Test deleting a task with -f short flag."""
        result = runner.invoke(app, ["clear", "1", "-f"])

        assert result.exit_code == 0
        assert "Deleted 'First task'" in result.output

    def test_force_skips_confirmation_prompt(self, runner, sample_data):
        """Test that --force does not display a confirmation prompt."""
        result = runner.invoke(app, ["clear", "1", "--force"])

        assert "Delete 'First task'?" not in result.output

    def test_deletes_task_after_confirming_yes(self, runner, sample_data):
        """Test deleting a task after confirming with 'y'."""
        result = runner.invoke(app, ["clear", "1"], input="y\n")

        assert result.exit_code == 0
        assert "Deleted 'First task'" in result.output

        tasks = load_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Second task"

    def test_declining_confirmation_cancels_deletion(self, runner, sample_data):
        """Test declining the confirmation prompt with 'n' aborts deletion."""
        result = runner.invoke(app, ["clear", "1"], input="n\n")

        assert result.exit_code != 0
        assert "Cancelled" in result.output

        # Task should not have been deleted
        tasks = load_tasks()
        assert len(tasks) == 2
        assert tasks[0].title == "First task"

    def test_default_confirmation_is_no(self, runner, sample_data):
        """Test that pressing enter (empty input) defaults to 'no' ([y/N])."""
        result = runner.invoke(app, ["clear", "1"], input="\n")

        assert result.exit_code != 0
        assert "Cancelled" in result.output

        tasks = load_tasks()
        assert len(tasks) == 2

    def test_not_found_task_id(self, runner, sample_data):
        """Test that deleting a nonexistent task ID shows an error."""
        result = runner.invoke(app, ["clear", "999", "--force"])

        assert result.exit_code == 2
        assert "Task 999 not found" in result.output

        # No task should have been removed
        tasks = load_tasks()
        assert len(tasks) == 2

    def test_task_id_zero_is_invalid(self, runner, sample_data):
        """Test that task ID 0 is rejected as invalid."""
        result = runner.invoke(app, ["clear", "0", "--force"])

        assert result.exit_code == 2
        assert "Task ID must be positive" in result.output

        tasks = load_tasks()
        assert len(tasks) == 2

    def test_task_id_negative_is_invalid(self, runner, sample_data):
        """Test that a negative task ID is rejected as invalid."""
        result = runner.invoke(app, ["clear", "--force", "--", "-1"])

        assert result.exit_code == 2
        assert "Task ID must be positive" in result.output

    def test_clear_from_empty_list(self, runner, temp_storage):
        """Test deleting from an empty task list shows not-found error."""
        result = runner.invoke(app, ["clear", "1", "--force"])

        assert result.exit_code == 2
        assert "Task 1 not found" in result.output

    def test_persistence_task_removed_from_storage(self, runner, sample_data, temp_storage):
        """Test that the deleted task is actually removed from the JSON file."""
        import json

        runner.invoke(app, ["clear", "1", "--force"])

        raw = json.loads(temp_storage.read_text())
        titles = [t["title"] for t in raw["tasks"]]
        assert "First task" not in titles
        assert "Second task" in titles

    def test_remaining_tasks_reindex_after_delete(self, runner, temp_storage):
        """Test that remaining tasks reindex sequentially after a deletion."""
        runner.invoke(app, ["add", "Task A"])
        runner.invoke(app, ["add", "Task B"])
        runner.invoke(app, ["add", "Task C"])

        # Delete the first task; Task B and Task C should shift to IDs 1 and 2
        result = runner.invoke(app, ["clear", "1", "--force"])
        assert result.exit_code == 0

        tasks = load_tasks()
        assert len(tasks) == 2
        assert tasks[0].title == "Task B"
        assert tasks[1].title == "Task C"

        # Deleting by the new ID 1 should now remove Task B
        result = runner.invoke(app, ["clear", "1", "--force"])
        assert result.exit_code == 0
        assert "Deleted 'Task B'" in result.output

        tasks = load_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Task C"

    def test_deleting_last_remaining_task_shows_no_tasks_message(self, runner, temp_storage):
        """Test that deleting the only remaining task shows 'No tasks remaining'."""
        runner.invoke(app, ["add", "Only task"])

        result = runner.invoke(app, ["clear", "1", "--force"])

        assert result.exit_code == 0
        assert "No tasks remaining" in result.output

        tasks = load_tasks()
        assert len(tasks) == 0

    def test_deleting_shows_remaining_tasks_when_present(self, runner, sample_data):
        """Test that remaining tasks table is shown when tasks remain."""
        result = runner.invoke(app, ["clear", "1", "--force"])

        assert result.exit_code == 0
        assert "Tasks remaining:" in result.output
        assert "Second task" in result.output

    def test_deleting_one_task_does_not_affect_others(self, runner, temp_storage):
        """Test that deleting one task leaves other tasks' data untouched."""
        runner.invoke(app, ["add", "Task 1", "-p", "high"])
        runner.invoke(app, ["add", "Task 2", "-p", "medium"])
        runner.invoke(app, ["add", "Task 3", "-p", "low"])

        runner.invoke(app, ["done", "2"])

        result = runner.invoke(app, ["clear", "1", "--force"])
        assert result.exit_code == 0

        tasks = load_tasks()
        assert len(tasks) == 2
        assert tasks[0].title == "Task 2"
        assert tasks[0].priority.value == "medium"
        assert tasks[0].done is True
        assert tasks[1].title == "Task 3"
        assert tasks[1].priority.value == "low"
        assert tasks[1].done is False
