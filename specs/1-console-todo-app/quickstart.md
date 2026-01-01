# Quickstart Guide: Console Todo App

**Feature**: Phase I In-Memory Python Console Todo App
**Date**: 2026-01-01

## Overview
Quickstart guide for running and using the Phase I in-memory Python console todo application.

## Prerequisites
- Python 3.13+
- UV package manager (optional, for virtual environment management)

## Setup
1. Clone or download the project repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is installed and accessible from command line

## Running the Application
1. Navigate to the project directory containing `main.py`
2. Run the application using Python:
   ```bash
   python main.py
   ```
3. The application will start and display the main menu

## Using the Application
The application provides a menu-driven interface with the following options:

### Adding a Todo
1. Select "Add Todo" from the main menu
2. Enter the title/description for the new todo
3. The todo will be added with a unique ID and marked as incomplete

### Viewing Todos
1. Select "View Todos" from the main menu
2. All todos will be displayed with their ID, title, and completion status

### Updating a Todo
1. Select "Update Todo" from the main menu
2. Enter the ID of the todo you want to update
3. Enter the new title for the todo

### Deleting a Todo
1. Select "Delete Todo" from the main menu
2. Enter the ID of the todo you want to delete
3. Confirm the deletion when prompted

### Marking a Todo as Complete
1. Select "Mark Todo Complete" from the main menu
2. Enter the ID of the todo you want to mark as complete
3. The todo's status will be updated to complete

## Error Handling
- Invalid menu selections will display an error message and return to the main menu
- Invalid todo IDs will display an appropriate error message
- Empty titles will be rejected with an error message

## Limitations
- Todos are stored only in memory and will be lost when the application exits
- No persistence to files or databases
- Single-user application only