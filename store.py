"""
In-memory storage for the Todo application
"""
from typing import List, Optional
from models import Todo

class TodoStore:
    """
    In-memory store for todos
    """
    def __init__(self):
        self._todos: List[Todo] = []
        self._next_id = 1
    
    def add_todo(self, title: str) -> Todo:
        """Add a new todo to the store"""
        todo = Todo(id=self._next_id, title=title.strip())
        self._todos.append(todo)
        self._next_id += 1
        return todo
    
    def get_all_todos(self) -> List[Todo]:
        """Get all todos from the store"""
        return self._todos.copy()
    
    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """Get a specific todo by its ID"""
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None
    
    def update_todo(self, todo_id: int, new_title: str) -> bool:
        """Update a todo's title by its ID"""
        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.update_title(new_title)
            return True
        return False
    
    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by its ID"""
        todo = self.get_todo_by_id(todo_id)
        if todo:
            self._todos.remove(todo)
            return True
        return False
    
    def mark_complete(self, todo_id: int) -> bool:
        """Mark a todo as complete by its ID"""
        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.mark_complete()
            return True
        return False
    
    def clear_all(self):
        """Clear all todos from the store (useful for testing)"""
        self._todos.clear()
        self._next_id = 1