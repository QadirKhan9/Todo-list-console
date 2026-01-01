---

description: "Task list template for feature implementation"
---

# Tasks: Console Todo App

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- **Multi-phase application**: `console/`, `backend/`, `frontend/`, `ai/`, `k8s/`, `cloud/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure with main.py, models.py, store.py, services.py, cli.py
- [x] T002 [P] Initialize Python project with proper imports and basic structure
- [x] T003 [P] Set up basic testing framework with pytest configuration

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Todo data model in models.py based on data-model.md specifications
- [x] T005 Create in-memory store implementation in store.py with ID generation
- [x] T006 Create base TodoService in services.py with method stubs
- [x] T007 Create CLI interface structure in cli.py with menu display
- [x] T008 Implement error handling utilities for validation
- [x] T009 Create main.py entry point with basic application flow

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their list

**Independent Test**: The application allows users to add new todo items via the command line interface. Each added todo has a unique identifier, title/description, and initial completion status of incomplete. The feature can be tested by running the application, adding a todo, and verifying it appears in the list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for Todo creation with valid title in tests/test_models.py
- [x] T011 [P] [US1] Integration test for adding todo via service in tests/test_services.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Implement Todo model with id, title, completed fields in models.py
- [x] T013 [P] [US1] Implement add_todo method in TodoService in services.py
- [x] T014 [US1] Implement add todo functionality in CLI interface in cli.py
- [x] T015 [US1] Connect add todo CLI command to service layer in main.py
- [x] T016 [US1] Add validation for empty titles in add todo functionality
- [x] T017 [US1] Add logging for add todo operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Enable users to view all their todo items with ID, title, and completion status

**Independent Test**: The application displays all todo items with their ID, title, and completion status. The feature can be tested by adding several todos and then viewing the complete list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T018 [P] [US2] Unit test for retrieving all todos in tests/test_store.py
- [x] T019 [P] [US2] Integration test for viewing todos via service in tests/test_services.py

### Implementation for User Story 2

- [x] T020 [P] [US2] Implement list_todos method in TodoService in services.py
- [x] T021 [US2] Implement view todos functionality in CLI interface in cli.py
- [x] T022 [US2] Connect view todos CLI command to service layer in main.py
- [x] T023 [US2] Format output to show ID, title, and completion status

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 5 - Mark Todo Complete (Priority: P1)

**Goal**: Enable users to mark todo items as complete by specifying their ID

**Independent Test**: The application allows users to mark a todo as complete by specifying its ID. The feature can be tested by marking a todo as complete and verifying the status change when viewing the todo list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US5] Unit test for marking todo as complete in tests/test_models.py
- [x] T025 [P] [US5] Integration test for marking todo complete via service in tests/test_services.py

### Implementation for User Story 5

- [x] T026 [P] [US5] Implement mark_complete method in TodoService in services.py
- [x] T027 [US5] Implement mark complete functionality in CLI interface in cli.py
- [x] T028 [US5] Connect mark complete CLI command to service layer in main.py
- [x] T029 [US5] Add validation for valid todo IDs in mark complete functionality

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 3 - Update Todo (Priority: P2)

**Goal**: Enable users to update existing todo items by specifying their ID

**Independent Test**: The application allows users to update the title/description of an existing todo by specifying its ID. The feature can be tested by updating a todo's title and verifying the change is reflected when viewing the todo list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T030 [P] [US3] Unit test for updating todo title in tests/test_models.py
- [x] T031 [P] [US3] Integration test for updating todo via service in tests/test_services.py

### Implementation for User Story 3

- [x] T032 [P] [US3] Implement update_todo method in TodoService in services.py
- [x] T033 [US3] Implement update todo functionality in CLI interface in cli.py
- [x] T034 [US3] Connect update todo CLI command to service layer in main.py
- [x] T035 [US3] Add validation for valid todo IDs and non-empty titles in update functionality

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 4 - Delete Todo (Priority: P2)

**Goal**: Enable users to delete todo items by specifying their ID

**Independent Test**: The application allows users to delete a todo by specifying its ID. The feature can be tested by deleting a todo and verifying it no longer appears when viewing the todo list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T036 [P] [US4] Unit test for deleting todo in tests/test_store.py
- [x] T037 [P] [US4] Integration test for deleting todo via service in tests/test_services.py

### Implementation for User Story 4

- [x] T038 [P] [US4] Implement delete_todo method in TodoService in services.py
- [x] T039 [US4] Implement delete todo functionality in CLI interface in cli.py
- [x] T040 [US4] Connect delete todo CLI command to service layer in main.py
- [x] T041 [US4] Add validation for valid todo IDs in delete functionality

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T042 [P] Documentation updates in README.md
- [x] T043 Code cleanup and refactoring
- [x] T044 Performance optimization across all stories
- [x] T045 [P] Additional unit tests (if requested) in tests/unit/
- [x] T046 Security hardening
- [x] T047 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Todo creation with valid title in tests/test_models.py"
Task: "Integration test for adding todo via service in tests/test_services.py"

# Launch all models for User Story 1 together:
Task: "Implement Todo model with id, title, completed fields in models.py"
Task: "Implement add_todo method in TodoService in services.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 5 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 4 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 5
   - Developer D: User Story 3
   - Developer E: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- Constitution compliance: Each task should align with the AI-Native Todo Application Constitution