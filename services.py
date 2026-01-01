"""
Business logic services for the Todo application
"""
from typing import List, Optional
from models import Todo
from store import TodoStore

class TodoService:
    """
    Service layer for todo operations
    """
    def __init__(self, store: TodoStore):
        self.store = store
    
    def add_todo(self, title: str) -> Todo:
        """Add a new todo"""
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty")
        if len(title) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")
        return self.store.add_todo(title)
    
    def list_todos(self) -> List[Todo]:
        """List all todos"""
        return self.store.get_all_todos()
    
    def update_todo(self, todo_id: int, new_title: str) -> bool:
        """Update a todo's title"""
        if not new_title or not new_title.strip():
            raise ValueError("Todo title cannot be empty")
        if len(new_title) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")
        return self.store.update_todo(todo_id, new_title)
    
    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo"""
        return self.store.delete_todo(todo_id)
    
    def mark_complete(self, todo_id: int) -> bool:
        """Mark a todo as complete"""
        return self.store.mark_complete(todo_id)
    
    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """Get a specific todo by ID"""
        return self.store.get_todo_by_id(todo_id)