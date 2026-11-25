from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    priority: str
    completed: bool = False

tasks: list[Task] = []
next_task_id = 1

def create_task(title, description, priority):
    global next_task_id

    task = Task(
        id=next_task_id,
        title=title,
        description=description,
        priority=priority
    )

    tasks.append(task)
    next_task_id += 1

    return task

def get_tasks():
    return tasks

def get_task_by_id(task_id):
    for task in tasks:
        if task.id == task_id:
            return task
    return None

def complete_task(task_id):
    task = get_task_by_id(task_id)

    if task is None:
        return None

    task.completed = True
    return task

def delete_task(task_id):
    task = get_task_by_id(task_id)

    if task is None:
        return None

    tasks.remove(task)
    return task

def update_task(task_id, title=None, description=None, priority=None):
    task = get_task_by_id(task_id)

    if task is None:
        return None

    if title is not None:
        task.title = title

    if description is not None:
        task.description = description

    if priority is not None:
        task.priority = priority

    return task


if __name__ == "__main__":
    create_task("Learn Python", "Study functions", "High")
    create_task("Learn Git", "Practice commits", "Medium")

    print(get_tasks())
    print(get_task_by_id(2))
    print(get_task_by_id(5))

    print(complete_task(2))
    print(get_task_by_id(2))

    print(delete_task(1))
    print(get_tasks())
    print(delete_task(10))

    print(update_task(2, title="Learn Advanced Python"))
    print(get_task_by_id(2))