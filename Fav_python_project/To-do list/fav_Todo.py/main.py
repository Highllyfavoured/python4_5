import file
while True:
    print("A to-do list")
    print("Please select an operation")
    print("1. Add a task")
    print("2. Remove a task")
    print("3. View the task")
    print("4. Edit task")
    print("0. Exist the to-do list")

    choice = input("Please enter option 0-3")
    if choice == '0':
        print("Thank you! You have come to the end of the To-do list")
        break
    elif choice == '1':
        task = input("Please enter your task")
        file.add_task(task)
        print("Task added successfuly:", task)

    elif choice == '2':
        task = input("Please enter task to be removed")
        file.remove_task(task)
        print("Task removed successfuly:", task)

    elif choice == '3':
        file.view_tasks()
        if file.tasks :
         for idx, task in enumerate(file.tasks, 1): 
            print(f'file.{idx}. {task}')
        else:
         print("No tasks in your list!")
    elif choice == '4':
       file.edit_task(file.index, new_task)
    #    if 0 <= index < len(file.tasks):
    #     file.tasks[index] = new_task
       new_task = input("please enter a new task")
       index = input("enter the number you want to edit")
       print("Task has been successfully edited")

    