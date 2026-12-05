tasks = []


# Load previously saved tasks from the file
def load_tasks():
    try:
        file = open("tasks.txt", "r")
        for line in file:
            tasks.append(line.strip())
        file.close()
    except FileNotFoundError:
        pass


# Save tasks to the file
def save_tasks():
    file = open("tasks.txt", "w")
    for task in tasks:
        file.write(task + "\n")
    file.close()


# Add a new task
def add_task():
    task = input("Enter a task: ")

    if task.strip() != "":
        tasks.append(task)
        save_tasks()
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")


# Display all tasks
def view_tasks():
    print("\nYOUR TO-DO LIST")

    if len(tasks) == 0:
        print("No tasks available.")
    else:
        for i in range(len(tasks)):
            print(str(i + 1) + ". " + tasks[i])


# Remove a task
def remove_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to remove: "))

        if number >= 1 and number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks()
            print("Removed task:", removed)
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Main program
load_tasks()

while True:
    print("\n===== TO-DO LIST APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        remove_task()

    elif choice == "4":
        print("Thank you for using the To-Do List App!")
        break

    else:
        print("Invalid choice. Please try again.")
