from app.database import get_connection


def convert_task(task):
    if task is None:
        return None

    task_dict = dict(task)
    task_dict["completed"] = bool(task_dict["completed"])

    return task_dict


def create_task(title, description, priority):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, description, priority)
            VALUES (?, ?, ?)
            """,
            (title, description, priority),
        )

        task_id = cursor.lastrowid

        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

        return convert_task(task)


def get_tasks():
    with get_connection() as connection:
        tasks = connection.execute(
            "SELECT * FROM tasks"
        ).fetchall()

        result = [convert_task(task) for task in tasks]

        return result


def get_task_by_id(task_id):
    with get_connection() as connection:
        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

        return convert_task(task)


def complete_task(task_id):
    task = get_task_by_id(task_id)

    if task is None:
        return None

    with get_connection() as connection:
        connection.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,),
        )

    return get_task_by_id(task_id)


def delete_task(task_id):
    task = get_task_by_id(task_id)

    if task is None:
        return None

    with get_connection() as connection:
        connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,),
        )

    return task


def update_task(task_id, title=None, description=None, priority=None):
    task = get_task_by_id(task_id)

    if task is None:
        return None

    updates = []
    values = []

    if title is not None:
        updates.append("title = ?")
        values.append(title)

    if description is not None:
        updates.append("description = ?")
        values.append(description)

    if priority is not None:
        updates.append("priority = ?")
        values.append(priority)

    if updates:
        values.append(task_id)

        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"

        with get_connection() as connection:
            connection.execute(query, values)

    return get_task_by_id(task_id)
