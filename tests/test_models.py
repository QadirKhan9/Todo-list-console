"""
Unit tests for the models module
"""
import pytest
from models import Todo

def test_todo_creation():
    """Test creating a valid todo"""
    todo = Todo(id=1, title="Test todo", completed=False)
    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed == False

def test_todo_creation_defaults():
    """Test creating a todo with default completion status"""
    todo = Todo(id=1, title="Test todo")
    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed == False

def test_todo_creation_empty_title():
    """Test creating a todo with empty title raises ValueError"""
    with pytest.raises(ValueError, match="Todo title cannot be empty"):
        Todo(id=1, title="")

def test_todo_creation_whitespace_title():
    """Test creating a todo with whitespace-only title raises ValueError"""
    with pytest.raises(ValueError, match="Todo title cannot be empty"):
        Todo(id=1, title="   ")

def test_todo_creation_long_title():
    """Test creating a todo with title exceeding 500 characters raises ValueError"""
    long_title = "x" * 501
    with pytest.raises(ValueError, match="Todo title cannot exceed 500 characters"):
        Todo(id=1, title=long_title)

def test_todo_update_title():
    """Test updating a todo's title"""
    todo = Todo(id=1, title="Original title")
    todo.update_title("New title")
    assert todo.title == "New title"

def test_todo_update_title_empty():
    """Test updating a todo's title with empty string raises ValueError"""
    todo = Todo(id=1, title="Original title")
    with pytest.raises(ValueError, match="Todo title cannot be empty"):
        todo.update_title("")

def test_todo_update_title_whitespace():
    """Test updating a todo's title with whitespace-only raises ValueError"""
    todo = Todo(id=1, title="Original title")
    with pytest.raises(ValueError, match="Todo title cannot be empty"):
        todo.update_title("   ")

def test_todo_update_title_long():
    """Test updating a todo's title with title exceeding 500 characters raises ValueError"""
    todo = Todo(id=1, title="Original title")
    long_title = "x" * 501
    with pytest.raises(ValueError, match="Todo title cannot exceed 500 characters"):
        todo.update_title(long_title)

def test_todo_mark_complete():
    """Test marking a todo as complete"""
    todo = Todo(id=1, title="Test todo", completed=False)
    todo.mark_complete()
    assert todo.completed == True

def test_todo_mark_incomplete():
    """Test marking a todo as incomplete"""
    todo = Todo(id=1, title="Test todo", completed=True)
    todo.mark_incomplete()
    assert todo.completed == False