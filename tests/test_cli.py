"""
Unit tests for the CLI module
"""
import io
import sys
from contextlib import redirect_stdout
import pytest
from cli import TodoCLI

def test_add_todo():
    """Test adding a todo via CLI"""
    cli = TodoCLI()
    cli.service.add_todo("Test todo")
    
    todos = cli.service.list_todos()
    assert len(todos) == 1
    assert todos[0].title == "Test todo"

def test_view_todos():
    """Test viewing todos via CLI"""
    cli = TodoCLI()
    cli.service.add_todo("Test todo")
    
    # Capture the output of view_todos
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.view_todos()
    
    output = captured_output.getvalue()
    assert "Test todo" in output
    assert "PENDING" in output

def test_view_empty_todos():
    """Test viewing empty todo list via CLI"""
    cli = TodoCLI()
    
    # Capture the output of view_todos
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.view_todos()
    
    output = captured_output.getvalue()
    assert "No todos found" in output

def test_update_todo():
    """Test updating a todo via CLI"""
    cli = TodoCLI()
    added_todo = cli.service.add_todo("Original title")
    
    # Mock user input for the update
    import builtins
    original_input = builtins.input
    
    def mock_input(prompt):
        if "ID" in prompt:
            return str(added_todo.id)
        elif "title" in prompt:
            return "Updated title"
        return ""
    
    builtins.input = mock_input
    try:
        cli.update_todo()
    finally:
        builtins.input = original_input
    
    updated_todo = cli.service.get_todo_by_id(added_todo.id)
    assert updated_todo.title == "Updated title"

def test_delete_todo():
    """Test deleting a todo via CLI"""
    cli = TodoCLI()
    added_todo = cli.service.add_todo("Test todo")
    
    # Mock user input for the delete
    import builtins
    original_input = builtins.input
    
    def mock_input(prompt):
        if "ID" in prompt:
            return str(added_todo.id)
        return ""
    
    builtins.input = mock_input
    try:
        cli.delete_todo()
    finally:
        builtins.input = original_input
    
    todos = cli.service.list_todos()
    assert len(todos) == 0

def test_mark_todo_complete():
    """Test marking a todo as complete via CLI"""
    cli = TodoCLI()
    added_todo = cli.service.add_todo("Test todo")
    
    # Mock user input for marking complete
    import builtins
    original_input = builtins.input
    
    def mock_input(prompt):
        if "ID" in prompt:
            return str(added_todo.id)
        return ""
    
    builtins.input = mock_input
    try:
        cli.mark_todo_complete()
    finally:
        builtins.input = original_input
    
    completed_todo = cli.service.get_todo_by_id(added_todo.id)
    assert completed_todo.completed == True

def test_display_menu():
    """Test that display_menu doesn't raise an exception"""
    cli = TodoCLI()
    
    # Capture the output of display_menu
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.display_menu()
    
    output = captured_output.getvalue()
    assert "Todo Application" in output
    assert "Add Todo" in output
    assert "View Todos" in output
    assert "Exit" in output