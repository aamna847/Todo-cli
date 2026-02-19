
id: 003
title: "todo-intermediate-usability-tasks"
stage: tasks
date_iso: 2026-02-16
surface: agent
model: gpt-4o
feature: todo-intermediate-usability
branch: 003-todo-intermediate-usability
user: RB TECH
command: sp.tasks
labels:
  - tasks
  - todo
  - usability
  - implementation
  - planning
links:
  spec: specs/003-todo-intermediate-usability/spec.md
  plan: specs_history/004-todo-intermediate-plan.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs/003-todo-intermediate-usability/tasks.md
tests_yaml:
  - null
prompt_text: |
  /sp.tasks You are an expert task generation engineer in the Spec-Kit Plus / SpecifyKit Plus agentic workflow.

  Your ONLY output is ONE file:

  specs/003-todo-intermediate-usability/tasks.md

  This task list MUST cover EXCLUSIVELY the implementation of the intermediate usability features defined in the latest specification:

  - Priorities & Tags/Categories
  - Search & Filter
  - Sort Tasks

  You MUST NOT:
  - repeat or re-plan the basic Phase I CRUD (add/view/update/delete/mark)
  - mention persistence, file saving, database, JSON
  - suggest external libraries (no rich, no tabulate, no colorama, no questionary)
  - add new unrelated features (reminders, recurring, assignees, comments)
  - write code snippets or pseudocode
  - plan UI themes, colors, or complex TUI unless trivial stdlib print formatting

  Task Generation Rules:
  - Tasks MUST be organized by user story to enable independent implementation and testing
  - Tests are OPTIONAL - only include them if explicitly requested in the feature specification
  - Every task MUST follow this format: - [ ] [TaskID] [P?] [Story?] Description with file path
  - Format Components: Checkbox, Task ID, [P] marker (if parallelizable), [Story] label (for user story phases), Description with file path

  MANDATORY SECTIONS — exact order:

  # Tasks: Todo Intermediate Usability Features

  ## Format: `[ID] [P?] [Story] Description`
  ## Path Conventions

  ## Phase 1: Setup (Shared Infrastructure)
  ## Phase 2: Foundational (Blocking Prerequisites)
  ## Phase 3+: One phase per user story (in priority order from spec.md)
  ## Final Phase: Polish & Cross-Cutting Concerns

  ## Dependencies & Execution Order
  ## Parallel Example
  ## Implementation Strategy
  ## Notes
  ## Task Summary

  User Stories derived from spec.md:
  - US1 (P1): Priority & Tags Input - Users can assign priority and tags to tasks
  - US2 (P2): Enhanced List View - Users can see priority, tags, due dates in formatted list
  - US3 (P2): Sort Functionality - Users can sort by priority, due date, title, or ID
  - US4 (P3): Keyword Search - Users can search across title, description, tags
  - US5 (P3): Multi-Criteria Filters - Users can filter by status, priority, tag, due date

  Output ONLY the Markdown content of the tasks file.
  Start directly with # Tasks: Todo Intermediate Usability Features
  No explanations, no prefix text, no code blocks around output — pure Markdown only.
response_text: |
  Successfully created the tasks.md file with 58 tasks organized into:
  - Phase 1: Setup (2 tasks)
  - Phase 2: Foundational (5 tasks)
  - Phase 3: User Story 1 - Priority & Tags Input (5 tasks)
  - Phase 4: User Story 2 - Enhanced List View (7 tasks)
  - Phase 5: User Story 3 - Sort Functionality (9 tasks)
  - Phase 6: User Story 4 - Keyword Search (6 tasks)
  - Phase 7: User Story 5 - Multi-Criteria Filters (10 tasks)
  - Phase 8: Integration & Polish (9 tasks)
  - Phase N: Cross-Cutting Concerns (5 tasks)
outcome: |
  Tasks file created successfully with all required sections and proper formatting.
  Each task includes Task ID, optional [P] marker, optional [Story] label, and file path.
evaluation: |
  The tasks file is ready for the next phase (/sp.implement) to begin implementation.
---

# Tasks: Todo Intermediate Usability Features

**Input**: Design documents from `/specs/003-todo-intermediate-usability/`
**Prerequisites**: plan.md (required), spec.md (required)

**Tests**: Tests are OPTIONAL - only include them if explicitly requested in the feature specification. This task list does NOT include test tasks as tests were not requested in the spec.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure based on existing `src/todo.py`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Verify project structure exists with src/ directory
- [ ] T002 [P] Confirm Python 3.11+ is available and uv is installed

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T003 [P] Create src/models/priority.py with Priority enum (high, medium, low) and validation function
- [ ] T004 [P] Create src/models/tags.py with tag parsing and normalization utilities
- [ ] T005 Extend Task dataclass in src/todo.py with priority (str), tags (list[str]), due_date (Optional[date]) fields
- [ ] T006 Update add_task() in src/todo.py to accept priority (required, default "medium") and tags (optional) parameters
- [ ] T007 Update update_task() in src/todo.py to accept priority and tags as optional update parameters

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Priority & Tags Input (Priority: P1) 🎯 MVP

**Goal**: Users can assign priority (high/medium/low) and multiple tags to tasks during creation and update

**Independent Test**: Can add a task with priority and tags, update them, and verify they are stored correctly

### Implementation for User Story 1

- [ ] T008 [P] [US1] Add priority validation in add_task() to enforce high/medium/low values only in src/todo.py
- [ ] T009 [P] [US1] Add tag normalization in add_task() (strip whitespace, lowercase, split by comma/space) in src/todo.py
- [ ] T010 [US1] Update update_task() to validate priority values when updating in src/todo.py
- [ ] T011 [US1] Update update_task() to normalize tags when updating in src/todo.py
- [ ] T012 [US1] Add logging for priority and tags operations in src/todo.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Enhanced List View (Priority: P2)

**Goal**: Users can see priority indicators, tags, and due dates in a well-formatted, aligned list view

**Independent Test**: List view displays all tasks with priority indicators [!!!], [!!], [!], tags, and due dates in aligned columns

### Implementation for User Story 2

- [ ] T013 [P] [US2] Create src/views.py module with format_task_list() function
- [ ] T014 [P] [US2] Implement get_priority_indicator() in src/views.py returning [!!!], [!!], [!] based on priority
- [ ] T015 [P] [US2] Implement format_tags() in src/views.py for compact tag display (comma-separated or #tag format)
- [ ] T016 [P] [US2] Implement format_due_date() in src/views.py showing YYYY-MM-DD, (none), or (OVERDUE) marker
- [ ] T017 [US2] Implement column alignment in format_task_list() using f-string width specifiers in src/views.py
- [ ] T018 [US2] Add description truncation (40-60 chars) in format_task_list() in src/views.py
- [ ] T019 [US2] Integrate format_task_list() into main display loop in src/main.py (or wherever view_tasks is called)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Sort Functionality (Priority: P2)

**Goal**: Users can sort task list by priority, due date, title, or ID

**Independent Test**: Can select a sort mode and verify tasks are ordered correctly

### Implementation for User Story 3

- [ ] T020 [P] [US3] Create src/sorters.py module with sort functions
- [ ] T021 [P] [US3] Implement sort_by_priority() in src/sorters.py (high→medium→low, secondary by due date)
- [ ] T022 [P] [US3] Implement sort_by_due_date() in src/sorters.py (overdue first, then earliest first)
- [ ] T023 [P] [US3] Implement sort_by_title() in src/sorters.py (alphabetical A-Z)
- [ ] T024 [P] [US3] Implement sort_by_id() in src/sorters.py (creation order ascending)
- [ ] T025 [US3] Add sort_mode state variable in src/main.py (or appropriate state location)
- [ ] T026 [US3] Create sort menu/selector in src/main.py with options for each sort mode
- [ ] T027 [US3] Apply selected sort before displaying task list in src/main.py
- [ ] T028 [US3] Display current sort mode in UI header/footer in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Keyword Search (Priority: P3)

**Goal**: Users can search tasks by keyword across title, description, and tags

**Independent Test**: Can enter a search query and see matching tasks (or "no results" message)

### Implementation for User Story 4

- [ ] T029 [P] [US4] Create src/search.py module with search_tasks() function
- [ ] T030 [P] [US4] Implement case-insensitive substring search across title+description+tags in src/search.py
- [ ] T031 [P] [US4] Add special handling for #tag syntax (search tags only) in src/search.py
- [ ] T032 [US4] Handle empty query (return all tasks) in src/search.py
- [ ] T033 [US4] Add search input prompt in src/main.py
- [ ] T034 [US4] Display search results using format_task_list() (maintains current sort) in src/main.py

**Checkpoint**: At this point, User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Multi-Criteria Filters (Priority: P3)

**Goal**: Users can filter by status, priority, tag, and due date simultaneously with AND logic

**Independent Test**: Can set multiple filters and verify only matching tasks are shown

### Implementation for User Story 5

- [ ] T035 [P] [US5] Create src/filters.py module with filter_tasks() function
- [ ] T036 [P] [US5] Create FilterState dataclass/dict to hold current filter settings in src/filters.py
- [ ] T037 [P] [US5] Implement filter_by_status() in src/filters.py (all/pending/completed)
- [ ] T038 [P] [US5] Implement filter_by_priority() in src/filters.py (all/high/medium/low)
- [ ] T039 [P] [US5] Implement filter_by_tag() in src/filters.py (exact tag match, normalized)
- [ ] T040 [P] [US5] Implement filter_by_due_date() in src/filters.py (today/this week/overdue/no due date)
- [ ] T041 [US5] Implement AND logic to apply all active filters sequentially in src/filters.py
- [ ] T042 [US5] Create filter sub-menu in src/main.py to set/clear individual filters
- [ ] T043 [US5] Display active filters in UI header/footer in src/main.py
- [ ] T044 [US5] Add reset filters option in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Integration & Polish (Priority: P1)

**Purpose**: All intermediate features work together seamlessly; polish display and UX

- [ ] T045 Update main loop in src/main.py to support search command (s or search)
- [ ] T046 Update main loop in src/main.py to support filter sub-menu (f or filter)
- [ ] T047 Update main loop in src/main.py to support sort sub-menu (o or sort)
- [ ] T048 Ensure filter → sort → display pipeline works correctly in src/main.py
- [ ] T049 Ensure search results respect current sort order in src/main.py
- [ ] T050 Polish display formatting (column widths, truncation, alignment) in src/views.py
- [ ] T051 Add help text for new menu options in src/main.py
- [ ] T052 Handle edge cases (empty list, no search results, no filter matches) in src/main.py
- [ ] T053 Verify no regression in Phase I CRUD operations (add/view/update/delete/mark-complete)

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T054 [P] Update README.md with new intermediate features documentation
- [ ] T055 Code cleanup and refactoring (remove duplicates, improve naming)
- [ ] T056 Performance optimization for large lists (200+ tasks)
- [ ] T057 Security hardening (input validation, error messages)
- [ ] T058 Run validation gates from plan.md for all phases

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Integration & Polish (Phase 8)**: Depends on all user stories being complete
- **Cross-Cutting (Phase N)**: Depends on all desired features being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after User Story 1 - Needs extended Task model to display fields
- **User Story 3 (P3)**: Can start after User Story 2 - Needs visible list to verify sorting
- **User Story 4 (P4)**: Can start after User Story 2 - Uses existing list view for results
- **User Story 5 (P5)**: Can start after User Story 4 - Search and filter often used together

### Within Each User Story

- Models/utilities before services
- Services before UI integration
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- **Phase 1**: T001 and T002 can run in parallel
- **Phase 2**: T003, T004 can run in parallel (different files)
- **Phase 3 (US1)**: T008, T009 can run in parallel (different validation functions)
- **Phase 4 (US2)**: T013, T014, T015, T016 can run in parallel (different helper functions)
- **Phase 5 (US3)**: T020, T021, T022, T023, T024 can run in parallel (different sort functions)
- **Phase 6 (US4)**: T029, T030, T031 can run in parallel (different search logic)
- **Phase 7 (US5)**: T035, T036, T037, T038, T039, T040 can run in parallel (different filter functions)

---

## Parallel Example: User Story 2 (Enhanced List View)

```bash
# Launch all helper function implementations together:
Task: "Create src/views.py module with format_task_list() function"
Task: "Implement get_priority_indicator() in src/views.py"
Task: "Implement format_tags() in src/views.py"
Task: "Implement format_due_date() in src/views.py"

# Then integrate:
Task: "Implement column alignment in format_task_list() in src/views.py"
Task: "Add description truncation in format_task_list() in src/views.py"
Task: "Integrate format_task_list() into main display loop in src/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Priority & Tags Input)
4. **STOP and VALIDATE**: Test User Story 1 independently - can add/update tasks with priority and tags
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo (enhanced display)
4. Add User Story 3 → Test independently → Deploy/Demo (sorting)
5. Add User Story 4 → Test independently → Deploy/Demo (search)
6. Add User Story 5 → Test independently → Deploy/Demo (filtering)
7. Complete Phase 8: Integration & Polish
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Priority & Tags)
   - Developer B: User Story 2 (Enhanced List View) - after US1 complete
   - Developer C: User Story 3 (Sort) - after US2 complete
3. Then continue with US4 and US5 in parallel
4. Stories complete and integrate in Phase 8

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- **IMPORTANT**: All code must use Python stdlib only - no external libraries
- **IMPORTANT**: In-memory constraint preserved - no file I/O, JSON, pickle, or database

---

## Task Summary

| Phase | Description | Task Count |
|-------|-------------|------------|
| Phase 1 | Setup | 2 |
| Phase 2 | Foundational | 5 |
| Phase 3 | User Story 1 (Priority & Tags) | 5 |
| Phase 4 | User Story 2 (Enhanced List View) | 7 |
| Phase 5 | User Story 3 (Sort) | 9 |
| Phase 6 | User Story 4 (Search) | 6 |
| Phase 7 | User Story 5 (Filter) | 10 |
| Phase 8 | Integration & Polish | 9 |
| Phase N | Cross-Cutting | 5 |
| **Total** | | **58** |

**MVP Scope**: Phases 1-3 (12 tasks) - Priority & Tags input only
**Full Feature**: All phases (58 tasks) - Complete intermediate usability
