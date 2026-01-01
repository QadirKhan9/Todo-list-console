"""
Data models for the Todo application
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class Todo:
    """
    Represents a single todo item
    """
    id: int
    title: str
    completed: bool = False
    
    def __post_init__(self):
        """Validate the todo after initialization"""
        if not self.title or not self.title.strip():
            raise ValueError("Todo title cannot be empty")
        if len(self.title) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")
        if not isinstance(self.completed, bool):
            raise ValueError("Completed status must be a boolean")
    
    def update_title(self, new_title: str):
        """Update the title of the todo"""
        if not new_title or not new_title.strip():
            raise ValueError("Todo title cannot be empty")
        if len(new_title) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")
        self.title = new_title.strip()
    
    def mark_complete(self):
        """Mark the todo as complete"""
        self.completed = True
    
    def mark_incomplete(self):
        """Mark the todo as incomplete"""
        self.completed = False