my_tasks = []

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter task: ")
        my_tasks.append(task)
        print("Task added!")

    elif choice == "2":
        if len(my_tasks) == 0:
            print("No tasks yet!")
        else:
            print("\nYour tasks:")
            for i, task in enumerate(my_tasks, 1):
                print(f"{i}. {task}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option, try again.")