# Data Model: Console Todo App

**Feature**: Phase I In-Memory Python Console Todo App
**Date**: 2026-01-01

## Overview
Data model definition for the console-based todo application with in-memory storage.

## Entities

### Todo
Represents a single todo item in the application.

**Fields:**
- `id` (int): Unique identifier for the todo item
  - Auto-generated when todo is created
  - Sequential numbering starting from 1
- `title` (str): Title or description of the todo item
  - Required field
  - Cannot be empty
  - Maximum length: 500 characters
- `completed` (bool): Completion status of the todo item
  - Default value: False
  - True if the todo is completed
  - False if the todo is pending

**Validation Rules:**
- ID must be a positive integer
- Title must not be empty or contain only whitespace
- Title must not exceed 500 characters
- Completed status must be a boolean value

**State Transitions:**
- New todo: `completed = False`
- When marked complete: `completed = True`
- When marked incomplete: `completed = False` (if supported)

## Relationships
- No relationships needed as this is a single entity system

## Data Flow
1. Todo items are created with a unique ID, title, and initial completion status (False)
2. Todo items are stored in an in-memory list
3. Todo items can be retrieved, updated, or deleted from the list
4. Todo items exist only in memory during the application runtime