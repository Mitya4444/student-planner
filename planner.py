def add_task(tasks, title, deadline):
    if not title.strip():
        raise ValueError("Название задачи не может быть пустым")
    tasks.append({"title": title, "deadline": deadline, "done": False})


def complete_task(tasks, index):
    tasks[index]["done"] = True
