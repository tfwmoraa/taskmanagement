from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)

        task = {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        }

        tasks.append(task)
        print("Task added successfully!")

    except ValueError as e:
        print(e)


def mark_task_as_complete(index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")


def view_pending_tasks():
    pending_tasks = [task for task in tasks if not task["completed"]]

    if len(pending_tasks) == 0:
        print("No working currently")
    else:
        for task in pending_tasks:
            print(task)


def calculate_progress():
    if len(tasks) == 0:
        return 0

    completed_tasks = len(
        [task for task in tasks if task["completed"]]
    )

    return (completed_tasks / len(tasks)) * 100