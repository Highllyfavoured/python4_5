tasks = []
index =[]

def add_task(task):
    tasks.append(task)
    return task

def remove_task(task):
    if task in tasks:
     tasks.remove(task)
    return task

def view_tasks():
    if tasks:
        for idx, task in enumerate(tasks, 1):  # Start numbering from 1
            return (f'{idx}. {task}')
    else:
        return "No tasks in your list!"
    
def edit_task(index, new_task):
    if 0 <= index < len(tasks):
        tasks[index] = new_task
        return "Task has been successfully edited"
