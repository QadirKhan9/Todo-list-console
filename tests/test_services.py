"""
Unit tests for the services module
"""
import pytest
from models import Todo
from store import TodoStore
from services import TodoService

def test_add_todo():
    """Test adding a todo via service"""
    store = TodoStore()
    service = TodoService(store)
    
    todo = service.add_todo("Test todo")
    
    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed == False

def test_add_todo_empty_title():
    """Test adding a todo with empty title raises ValueError"""
    store = TodoStore()
    service = TodoService(store)
    
    with pytest.raises(ValueError, match="Todo title cannot be empty"):
        service.add_todo("")

def test_add_todo_long_title():
    """Test adding a todo with title exceeding 500 characters raises ValueError"""
    store = TodoStore()
    service = TodoService(store)
    
    long_title = "x" * 501
    with pytest.raises(ValueError, match="Todo title cannot exceed 500 characters"):
        service.add_todo(long_title)

def test_list_todos():
    """Test listing all todos via service"""
    store = TodoStore()
    service = TodoService(store)
    
    service.add_todo("First todo")
    service.add_todo("Second todo")
    
    todos = service.list_todos()
    assert len(todos) == 2
    assert todos[0].title == "First todo"
    assert todos[1].title == "Second todo"

def test_update_todo():
    """Test updating a todo via service"""
    store = TodoStore()
    service = TodoService(store)
    
    added_todo = service.add_todo("Original title")
    success = service.update_todo(added_todo.id, "Updated title")
    
    assert success == True
    
    updated_todo = service.get_todo_by_id(added_todo.id)
    assert updated_todo.title == "Updated title"

def test_update_todo_empty_title():
    """Test updating a todo with empty title raises ValueError"""
    store = TodoStore()
    service = TodoService(store)
    
    added_todo = service.add_todo("Original title")
    
    with pytest.raises(ValueError, match="Todo title cannot be empty"):
        service.update_todo(added_todo.id, "")

def test_update_todo_long_title():
    """Test updating a todo with title exceeding 500 characters raises ValueError"""
    store = TodoStore()
    service = TodoService(store)
    
    added_todo = service.add_todo("Original title")
    long_title = "x" * 501
    
    with pytest.raises(ValueError, match="Todo title cannot exceed 500 characters"):
        service.update_todo(added_todo.id, long_title)

def test_update_todo_not_found():
    """Test updating a non-existent todo returns False"""
    store = TodoStore()
    service = TodoService(store)
    service.add_todo("Test todo")
    
    success = service.update_todo(999, "Updated title")
    assert success == False

def test_delete_todo():
    """Test deleting a todo via service"""
    store = TodoStore()
    service = TodoService(store)
    
    added_todo = service.add_todo("Test todo")
    success = service.delete_todo(added_todo.id)
    
    assert success == True
    assert len(service.list_todos()) == 0

def test_delete_todo_not_found():
    """Test deleting a non-existent todo returns False"""
    store = TodoStore()
    service = TodoService(store)
    service.add_todo("Test todo")
    
    success = service.delete_todo(999)
    assert success == False

def test_mark_complete():
    """Test marking a todo as complete via service"""
    store = TodoStore()
    service = TodoService(store)
    
    added_todo = service.add_todo("Test todo")
    success = service.mark_complete(added_todo.id)
    
    assert success == True
    
    completed_todo = service.get_todo_by_id(added_todo.id)
    assert completed_todo.completed == True

def test_mark_complete_not_found():
    """Test marking a non-existent todo as complete returns False"""
    store = TodoStore()
    service = TodoService(store)
    service.add_todo("Test todo")
    
    success = service.mark_complete(999)
    assert success == False

def test_get_todo_by_id():
    """Test getting a specific todo by ID via service"""
    store = TodoStore()
    service = TodoService(store)
    
    added_todo = service.add_todo("Test todo")
    retrieved_todo = service.get_todo_by_id(added_todo.id)
    
    assert retrieved_todo is not None
    assert retrieved_todo.id == added_todo.id
    assert retrieved_todo.title == "Test todo"

def test_get_todo_by_id_not_found():
    """Test getting a non-existent todo by ID returns None"""
    store = TodoStore()
    service = TodoService(store)
    service.add_todo("Test todo")
    
    retrieved_todo = service.get_todo_by_id(999)
    assert retrieved_todo is None