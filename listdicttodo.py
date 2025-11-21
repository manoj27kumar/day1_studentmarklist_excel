task = {
    "id":1,
    "title":"Buy groceries",
    "status":"Incomplete"
}
tasks = []

def show_menu():
    print("\n==== TO-DO LIST MENU ====")
    print("1.add Task")
    print("2.View Task")
    print("3.Udate Task")
    print("4.Delete Task")
    print("5.Mark Task as complete")
    print("6.Exit")
          
def add_task(tasks):
    title = input("Enter taslk title:")
    task_id = len(tasks) + 1
    task = {"id":task_id,"title":title,"status":"Incomplete"}
    tasks.append(task)
    print(f"Task'{title}' added successfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        print("\nYour Tasks:")
        for task in tasks:
            print(f"{task['id']}. {task['title']} - {task['status']}")
def update_task(tasks):
    task_id = int(input("Enter task ID to update: "))
    for task in tasks:
        if task["id"] == task_id:
            new_title = input("Enter new title: ")
            task["title"] = new_title
            print("Task updated successfully!")
            return
    print("Task not found.")
def delete_task(tasks):
    task_id = int(input("Enter task ID to delete: "))
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("Task deleted successfully!")
            return
    print("Task not found.")
def mark_complete(tasks):
    task_id = int(input("Enter task ID to mark complete: "))
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Complete"
            print("Task marked as complete!")
            return
    print("Task not found.")
def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            mark_complete(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
