import json
import os

# --- File Handling ---
FILE_NAME = "tasks.json"

def load_tasks():
    """Load tasks and task ID counter from JSON file."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            return data.get("tasks", []), data.get("task_id_counter", 1)
    return [], 1

def save_tasks(tasks, task_id_counter):
    """Save tasks and task ID counter to JSON file."""
    with open(FILE_NAME, "w") as f:
        json.dump({"tasks": tasks, "task_id_counter": task_id_counter}, f, indent=4)


def task():
    tasks, task_id_counter = load_tasks()  # Load existing tasks
    print("----WELCOME TO THE Task Tracker App----")

    while True:
        try:
            operation = int(input(
                "\nEnter \n1-Add\n2-Update\n3-Delete\n4-View\n5-Search\n6-Filter by Status\n7-Mark as Completed\n8-Exit/Stop\n"
            ))
            
            if operation == 1:  # Add Task
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                deadline = input("Enter task deadline (press Enter to skip): ")

                task_obj = {
                    "id": task_id_counter,
                    "title": title,
                    "description": description,
                    "deadline": deadline if deadline else "No deadline",
                    "status": "Pending"
                }

                tasks.append(task_obj)
                print(f"Task '{title}' has been successfully added with ID {task_id_counter}.")
                task_id_counter += 1

                save_tasks(tasks, task_id_counter)  # Save after adding

            elif operation == 2:  # Update Task
                if not tasks:
                    print("No tasks available.")
                else:
                    task_id = int(input("Enter the Task ID you want to update: "))
                    found = False
                    for t in tasks:
                        if t["id"] == task_id:
                            title = input("Enter new title: ")
                            description = input("Enter new description: ")
                            deadline = input("Enter new deadline (press Enter to skip): ")

                            t.update({
                                "title": title,
                                "description": description,
                                "deadline": deadline if deadline else "No deadline"
                            })
                            print(f"Task ID {task_id} updated successfully.")
                            found = True
                            save_tasks(tasks, task_id_counter)
                            break
                    if not found:
                        print("Task ID not found.")

            elif operation == 3:  # Delete Task
                if not tasks:
                    print("No tasks available.")
                else:
                    task_id = int(input("Enter the Task ID you want to delete: "))
                    found = False
                    for t in tasks:
                        if t["id"] == task_id:
                            tasks.remove(t)
                            print(f"Task ID {task_id} ('{t['title']}') has been deleted.")
                            found = True
                            save_tasks(tasks, task_id_counter)
                            break
                    if not found:
                        print("Task ID not found.")

            elif operation == 4:  # View Tasks
                if not tasks:
                    print("No tasks available.")
                else:
                    print("Your Tasks:")
                    for t in tasks:
                        print(f"ID: {t['id']} | Title: {t['title']}")
                        print(f"   Description: {t['description']}")
                        print(f"   Deadline: {t['deadline']}")
                        print(f"   Status: {t['status']}")

            elif operation == 5:  # Search Tasks
                if not tasks:
                    print("No tasks available.")
                else:
                    keyword = input("Enter keyword to search in title/description: ").lower()
                    found = False
                    for t in tasks:
                        if keyword in t['title'].lower() or keyword in t['description'].lower():
                            print(f"ID: {t['id']} | {t['title']} - {t['description']} (Deadline: {t['deadline']}, Status: {t['status']})")
                            found = True
                    if not found:
                        print("No matching tasks found.")

            elif operation == 6:  # Filter by Status
                if not tasks:
                    print("No tasks available.")
                else:
                    status = input("Enter status to filter (Pending/Completed): ").capitalize()
                    found = False
                    for t in tasks:
                        if t['status'] == status:
                            print(f"ID: {t['id']} | {t['title']} - {t['description']} (Deadline: {t['deadline']}, Status: {t['status']})")
                            found = True
                    if not found:
                        print(f"No {status.lower()} tasks found.")

            elif operation == 7:  # Mark as Completed
                if not tasks:
                    print("No tasks available.")
                else:
                    task_id = int(input("Enter the Task ID you want to mark as completed: "))
                    found = False
                    for t in tasks:
                        if t["id"] == task_id:
                            t['status'] = "Completed"
                            print(f"Task ID {task_id} ('{t['title']}') marked as Completed.")
                            found = True
                            save_tasks(tasks, task_id_counter)
                            break
                    if not found:
                        print("Task ID not found.")

            elif operation == 8:  # Exit Program
                save_tasks(tasks, task_id_counter)  # Save before exit
                print("Closing the program....")
                break

            else:
                print("Invalid Input. Please enter a number from 1 to 8.")

        except ValueError:
            print("Invalid Input. Please enter a valid number.")


task()



