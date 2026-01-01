# CLI Interface Contract: Console Todo App

**Feature**: Phase I In-Memory Python Console Todo App
**Date**: 2026-01-01

## Overview
This document defines the command-line interface contract for the console todo application.

## Application Entry Point
- Command: `python main.py`
- Expected behavior: Launches the interactive menu-driven interface

## CLI Commands

### 1. Add Todo
- **Command**: User selects option 1 from main menu, or types "add"
- **Input**: 
  - Prompt: "Enter todo title: "
  - Expected input: Non-empty string (max 500 characters)
- **Output**:
  - Success: "Todo added with ID: {id}"
  - Error: "Error: Title cannot be empty" (if title is empty)
- **Behavior**: Creates a new todo with unique ID and completion status set to False

### 2. View Todos
- **Command**: User selects option 2 from main menu, or types "list"
- **Input**: None required
- **Output**:
  - Success: Formatted list of all todos with ID, title, and completion status
  - Format: "{ID} - [{status}] {title}" where status is "COMPLETED" or "PENDING"
  - Empty state: "No todos found"
- **Behavior**: Displays all todos in the in-memory store

### 3. Update Todo
- **Command**: User selects option 3 from main menu, or types "update"
- **Input**:
  - Prompt 1: "Enter todo ID to update: "
  - Expected input: Valid integer ID
  - Prompt 2: "Enter new title: "
  - Expected input: Non-empty string (max 500 characters)
- **Output**:
  - Success: "Todo {id} updated successfully"
  - Error: "Error: Todo with ID {id} not found" (if ID doesn't exist)
  - Error: "Error: Title cannot be empty" (if new title is empty)
- **Behavior**: Updates the title of an existing todo

### 4. Delete Todo
- **Command**: User selects option 4 from main menu, or types "delete"
- **Input**:
  - Prompt: "Enter todo ID to delete: "
  - Expected input: Valid integer ID
- **Output**:
  - Success: "Todo {id} deleted successfully"
  - Error: "Error: Todo with ID {id} not found" (if ID doesn't exist)
- **Behavior**: Removes the todo from the in-memory store

### 5. Mark Todo Complete
- **Command**: User selects option 5 from main menu, or types "complete"
- **Input**:
  - Prompt: "Enter todo ID to mark complete: "
  - Expected input: Valid integer ID
- **Output**:
  - Success: "Todo {id} marked as complete"
  - Error: "Error: Todo with ID {id} not found" (if ID doesn't exist)
- **Behavior**: Updates the completion status of a todo to True

### 6. Exit Application
- **Command**: User selects option 6 from main menu, or types "exit" or "quit"
- **Input**: None required
- **Output**: "Goodbye!" message
- **Behavior**: Terminates the application

## Main Menu Interface
- **Display**: Shows numbered options for all available commands
- **Format**:
  ```
  Todo Application
  ================
  1. Add Todo
  2. View Todos
  3. Update Todo
  4. Delete Todo
  5. Mark Todo Complete
  6. Exit
  Choose an option:
  ```
- **Input**: Single digit corresponding to menu option
- **Error Handling**: Invalid input shows error message and redisplays menu

## Error Responses
- All error messages follow format: "Error: [description]"
- Invalid menu selections return to main menu after showing error
- Invalid IDs in operations show appropriate error and return to main menu
- Empty titles in add/update operations show error and return to main menu

## Data Validation
- Todo titles: 1-500 characters, no empty strings
- Todo IDs: Positive integers that exist in the current store
- Input sanitization: Trim whitespace from user inputs