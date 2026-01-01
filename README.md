# Console Todo Application

A simple, in-memory console-based todo application implemented in Python.

## Overview

This is a Phase I implementation of a todo application that stores all data in memory. It provides basic todo functionality through a command-line interface.

## Features

- Add new todo items
- View all todo items
- Update existing todo items
- Delete todo items
- Mark todo items as complete

## Requirements

- Python 3.13+

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Run the application with Python:

```bash
python main.py
```

## Usage

The application provides a menu-driven interface:

1. **Add Todo**: Add a new todo item with a title
2. **View Todos**: Display all todos with their ID, title, and completion status
3. **Update Todo**: Update the title of an existing todo by its ID
4. **Delete Todo**: Remove a todo by its ID
5. **Mark Todo Complete**: Mark a todo as complete by its ID
6. **Exit**: Quit the application

## Architecture

The application follows a clean architecture with separation of concerns:

- `models.py`: Data models (Todo class)
- `store.py`: In-memory storage implementation
- `services.py`: Business logic layer
- `cli.py`: Command-line interface
- `main.py`: Application entry point

## Testing

To run the tests:

```bash
python -m pytest tests/
```

## License

This project is part of the AI-Native Todo Application series, developed under the agentic development workflow.