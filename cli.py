"""
Command-line interface for the Todo application
"""
from services import TodoService
from models import Todo
from typing import Optional

class TodoCLI:
    """
    Command-line interface for the todo application
    """
    def __init__(self):
        from store import TodoStore  # Import here to avoid circular dependency
        self.store = TodoStore()
        self.service = TodoService(self.store)
    
    def display_menu(self):
        """Display the main menu options"""
        print("\nTodo Application")
        print("================")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Todo Complete")
        print("6. Exit")
        print()
    
    def get_user_choice(self) -> str:
        """Get user's menu choice"""
        return input("Choose an option: ").strip()
    
    def add_todo(self):
        """Add a new todo"""
        title = input("Enter todo title: ").strip()
        try:
            todo = self.service.add_todo(title)
            print(f"Todo added with ID: {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def view_todos(self):
        """View all todos"""
        todos = self.service.list_todos()
        if not todos:
            print("No todos found")
        else:
            print("\nYour Todos:")
            for todo in todos:
                status = "COMPLETED" if todo.completed else "PENDING"
                print(f"{todo.id} - [{status}] {todo.title}")
    
    def update_todo(self):
        """Update an existing todo"""
        try:
            todo_id = int(input("Enter todo ID to update: "))
        except ValueError:
            print("Error: Please enter a valid ID number")
            return
        
        # Check if todo exists
        existing_todo = self.service.get_todo_by_id(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found")
            return
        
        new_title = input("Enter new title: ").strip()
        try:
            success = self.service.update_todo(todo_id, new_title)
            if success:
                print(f"Todo {todo_id} updated successfully")
            else:
                print(f"Error: Failed to update todo {todo_id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def delete_todo(self):
        """Delete a todo"""
        try:
            todo_id = int(input("Enter todo ID to delete: "))
        except ValueError:
            print("Error: Please enter a valid ID number")
            return
        
        # Check if todo exists
        existing_todo = self.service.get_todo_by_id(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found")
            return
        
        success = self.service.delete_todo(todo_id)
        if success:
            print(f"Todo {todo_id} deleted successfully")
        else:
            print(f"Error: Failed to delete todo {todo_id}")
    
    def mark_todo_complete(self):
        """Mark a todo as complete"""
        try:
            todo_id = int(input("Enter todo ID to mark complete: "))
        except ValueError:
            print("Error: Please enter a valid ID number")
            return
        
        # Check if todo exists
        existing_todo = self.service.get_todo_by_id(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found")
            return
        
        success = self.service.mark_complete(todo_id)
        if success:
            print(f"Todo {todo_id} marked as complete")
        else:
            print(f"Error: Failed to mark todo {todo_id} as complete")
    
    def run(self):
        """Run the main application loop"""
        print("Welcome to the Todo Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == "1":
                self.add_todo()
            elif choice == "2":
                self.view_todos()
            elif choice == "3":
                self.update_todo()
            elif choice == "4":
                self.delete_todo()
            elif choice == "5":
                self.mark_todo_complete()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Error: Invalid option. Please choose a number from the menu.")