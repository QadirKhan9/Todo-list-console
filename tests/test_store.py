"""
Unit tests for the store module
"""
import pytest
from models import Todo
from store import TodoStore

def test_add_todo():
    """Test adding a todo to the store"""
    store = TodoStore()
    todo = store.add_todo("Test todo")
    
    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed == False
    assert len(store.get_all_todos()) == 1

def test_get_all_todos():
    """Test getting all todos from the store"""
    store = TodoStore()
    store.add_todo("First todo")
    store.add_todo("Second todo")
    
    todos = store.get_all_todos()
    assert len(todos) == 2
    assert todos[0].title == "First todo"
    assert todos[1].title == "Second todo"

def test_get_todo_by_id():
    """Test getting a specific todo by ID"""
    store = TodoStore()
    added_todo = store.add_todo("Test todo")
    
    retrieved_todo = store.get_todo_by_id(added_todo.id)
    assert retrieved_todo is not None
    assert retrieved_todo.id == added_todo.id
    assert retrieved_todo.title == "Test todo"

def test_get_todo_by_id_not_found():
    """Test getting a todo with non-existent ID returns None"""
    store = TodoStore()
    store.add_todo("Test todo")
    
    retrieved_todo = store.get_todo_by_id(999)
    assert retrieved_todo is None

def test_update_todo():
    """Test updating a todo's title"""
    store = TodoStore()
    added_todo = store.add_todo("Original title")
    
    success = store.update_todo(added_todo.id, "Updated title")
    assert success == True
    
    updated_todo = store.get_todo_by_id(added_todo.id)
    assert updated_todo.title == "Updated title"

def test_update_todo_not_found():
    """Test updating a non-existent todo returns False"""
    store = TodoStore()
    store.add_todo("Test todo")
    
    success = store.update_todo(999, "Updated title")
    assert success == False

def test_delete_todo():
    """Test deleting a todo"""
    store = TodoStore()
    added_todo = store.add_todo("Test todo")
    
    success = store.delete_todo(added_todo.id)
    assert success == True
    assert len(store.get_all_todos()) == 0

def test_delete_todo_not_found():
    """Test deleting a non-existent todo returns False"""
    store = TodoStore()
    store.add_todo("Test todo")
    
    success = store.delete_todo(999)
    assert success == False

def test_mark_complete():
    """Test marking a todo as complete"""
    store = TodoStore()
    added_todo = store.add_todo("Test todo")
    
    success = store.mark_complete(added_todo.id)
    assert success == True
    
    completed_todo = store.get_todo_by_id(added_todo.id)
    assert completed_todo.completed == True

def test_mark_complete_not_found():
    """Test marking a non-existent todo as complete returns False"""
    store = TodoStore()
    store.add_todo("Test todo")
    
    success = store.mark_complete(999)
    assert success == False

def test_id_generation():
    """Test that IDs are generated sequentially"""
    store = TodoStore()
    first_todo = store.add_todo("First todo")
    second_todo = store.add_todo("Second todo")
    
    assert first_todo.id == 1
    assert second_todo.id == 2

def test_clear_all():
    """Test clearing all todos from the store"""
    store = TodoStore()
    store.add_todo("First todo")
    store.add_todo("Second todo")
    
    assert len(store.get_all_todos()) == 2
    
    store.clear_all()
    
    assert len(store.get_all_todos()) == 0
    # Verify that ID generation starts over after clearing
    new_todo = store.add_todo("New todo")
    assert new_todo.id == 1