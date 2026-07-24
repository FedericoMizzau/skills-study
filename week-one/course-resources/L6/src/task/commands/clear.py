from typing import Annotated

import typer

from task import display
from task.constants import EXIT_INVALID_INPUT
from task.storage import delete_task, load_tasks

app = typer.Typer()


@app.command()
def clear(
    task_id: Annotated[int, typer.Argument(help="task ID to delete")],
    force: Annotated[
        bool, typer.Option("--force", "-f", help="skip confirmation prompt")
    ] = False,
) -> None:
    """Delete a task permanently from the list."""
    tasks = load_tasks()

    # Validate task ID (1-indexed)
    if task_id < 1:
        display.error("Task ID must be positive")
        raise typer.Exit(EXIT_INVALID_INPUT)

    if task_id > len(tasks):
        display.error(f"Task {task_id} not found")
        raise typer.Exit(EXIT_INVALID_INPUT)

    task = tasks[task_id - 1]

    if not force:
        confirm = typer.confirm(f"Delete '{task.title}'?", default=False)
        if not confirm:
            display.info("Cancelled")
            raise typer.Abort()

    delete_task(task_id)
    display.success(f"Deleted '{task.title}'")

    remaining_tasks = load_tasks()
    if remaining_tasks:
        display.info("\nTasks remaining:")
        display.table(remaining_tasks)
    else:
        display.info("No tasks remaining")
