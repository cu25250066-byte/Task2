tasks = []
def show_menu():
    print("\n TO-DO LIST MENU")
    print("1. Add Tasks")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")
while True:
    show_menu()
    choice = input("Enter your choice(1-5): ")

    if choice == "1":
        task_name = input("Enter task: ")
        tasks.append({"task": task_name,"done": False})
        print("Task added successfully!")
        
    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            print("\n Your Tasks: ")
            for i, task in enumerate(tasks):
                status = "Done" if task["done"]else "Not Done"
                print(f"{i+1}.{task['task']}-{status}")
    elif choice == "3":
        if not tasks:
            print("No tasks to mark.")
        else:
            task_num = int(input("Enter a number to mark complete: ")) - 1
            if 0<=task_num<len(tasks):
                tasks[task_num] ["done"] = True
                print("Task marked as completed!")
            else:
                print("Invalid task number.")
    elif choice == "4":
        if not tasks:
            print("No task to delete")
        else:
            task_num = int(input("Enter a task number to delete: ")) - 1
            if 0<=task_num<len(tasks):
                deleted = tasks.pop(task_num)
                print(f"Task {deleted['task']} deleted.")
            else:
                print("Invalid Task Number.")
    elif choice == "5":
        print("Existing TO_DO List. Good Bye!")
        break
    else:
        print("Invalid Choice. Please Try Again.")