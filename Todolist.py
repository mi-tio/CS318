import sys

def add_task(tasks, task_description):
    """Add a new task to the list."""
    tasks.append(task_description)
    print(f"Added: {task_description}")

def list_tasks(tasks):
    """Display all tasks in a numbered list."""
    if not tasks:
        print("No tasks in the list.")
        return
    
    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def remove_task(tasks, task_number_str):
    """Remove a task by its number."""
    if not tasks:
        print("No tasks to remove.")
        return

    try:
        task_number = int(task_number_str)
        index = task_number - 1
        
        if 0 <= index < len(tasks):
            removed_task = tasks.pop(index)
            print(f"Removed: {removed_task}")
        else:
            print(f"Invalid task number. Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Please enter a valid number.")

def show_help():
    """Display available commands."""
    print("\n📝 Available Commands:")
    print("  add <task>     - Add a new task")
    print("  list           - Show all tasks")
    print("  remove <num>   - Remove a task by its number")
    print("  help           - Show this help message")
    print("  exit           - Exit the program")

def main():
    """Main function to run the task manager program."""
    tasks = []
    
    print("✅ Welcome to the Task Manager!")
    show_help()
    
    while True:
        command = input("\n> ").strip()
        
        if not command:
            continue
            
        parts = command.split(' ', 1)
        cmd = parts[0].lower()
        
        if cmd == 'exit':
            print("Goodbye! 👋")
            break
        elif cmd == 'add':
            if len(parts) > 1:
                task_description = parts[1].strip()
                if task_description:
                    add_task(tasks, task_description)
                else:
                    print("Please specify a task to add.")
            else:
                print("Please specify a task to add. Example: add Read Chapter 5")
        elif cmd == 'list':
            list_tasks(tasks)
        elif cmd == 'remove':
            if len(parts) > 1:
                remove_task(tasks, parts[1])
            else:
                print("Please specify a task number to remove. Example: remove 2")
        elif cmd == 'help':
            show_help()
        else:
            print(f"Unknown command: '{cmd}'")
            print("Type 'help' to see available commands.")

if __name__ == "__main__":
    main()