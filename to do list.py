tasks = []

while True:

    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    # Add Task
    if choice == "1":

        task = input("Enter task: ")

        tasks.append(task)

        print("Task added!")

    # View Tasks
    elif choice == "2":

        if len(tasks) == 0:
            print("No tasks available.")

        else:
            print("\nTasks:")

            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    # Remove Task
    elif choice == "3":

        if len(tasks) == 0:
            print("No tasks to remove.")

        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

            num = int(input("Enter task number to remove: "))

            if num >= 1 and num <= len(tasks):

                removed = tasks.pop(num - 1)

                print(removed, "removed!")

            else:
                print("Invalid task number.")

    # Exit
    elif choice == "4":

        print("Thank you!")
        break

    else:
        print("Invalid choice.")