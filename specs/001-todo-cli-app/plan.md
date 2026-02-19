# Todo App Phase I – Technical Implementation Plan
## 1. Reference Documents
- Constitution: constitution.md (version 1.0)
- Detailed Spec: 001-todo-phase1-detailed-spec.md
- Original Project Description: Todo In-Memory Python Console App with 5 basic features

## 2. Chosen Technology & Architecture Decisions
- Python version: exactly Python 3.13+ as required
- Package/dependency manager: UV (for virtual env, dependency resolution, project init — but expect zero runtime dependencies)
- Runtime dependencies: Python standard library ONLY (use typing, dataclasses, enum if helpful; no third-party libs)
- High-level architecture:
  - In-memory storage: single global list of task dictionaries or dataclass instances
  - Data model: task = {"id": int, "title": str, "description": str, "complete": bool} OR dataclass Task
  - User interface: simple REPL-style command-line loop using built-in input() and print()
  - File structure inside /src: list exactly 3–5 suggested files with 1-sentence purpose each (e.g. main.py → entrypoint and main loop, models.py → Task definition if using classes, cli.py → input handling and display logic)

## 3. Phased Implementation Approach
Phase 1: Project Setup & Data Model
- Goals: Set up project structure, define task data model, implement in-memory storage
- Key deliverables: /src/todo.py (data model and storage), /src/__init__.py, basic project structure
- Estimated complexity: low

Phase 2: Core Task Operations (Add + View first — foundational read/write)
- Goals: Implement adding tasks with validation and viewing all tasks with proper formatting
- Key deliverables: /src/cli.py (CLI functions), enhanced /src/todo.py with add_task() and view_tasks() functions
- Estimated complexity: medium

Phase 3: Mutation Operations (Update + Delete)
- Goals: Implement updating and deleting tasks with proper validation and error handling
- Key deliverables: Enhanced /src/todo.py with update_task() and delete_task() functions
- Estimated complexity: medium

Phase 4: Status Management (Mark Complete)
- Goals: Implement toggling task completion status with validation
- Key deliverables: Enhanced /src/todo.py with mark_complete() function
- Estimated complexity: low

Phase 5: CLI Menu Loop & Polish (input validation, error messages, clean exit)
- Goals: Implement main menu loop, error handling, input validation, and clean user experience
- Key deliverables: /src/main.py (main entry point with menu loop), enhanced /src/cli.py with error handling
- Estimated complexity: medium

## 4. Dependencies Between Phases
- Phase 2 depends on Phase 1 (needs data model and storage)
- Phase 3 depends on Phase 2 (needs Add + View to test mutations)
- Phase 4 depends on Phase 1 (needs data model with complete field)
- Phase 5 depends on all previous (needs full CRUD to make menu meaningful)

## 5. Risk Mitigation Strategies
- Qwen hallucinates extra features or persistence
  - Likelihood: medium
  - Mitigation actions during implementation: Strictly reference the constitution and spec during each implementation task
  - Detection method: Code review to ensure no persistence mechanisms are introduced

- Invalid user input crashes the app
  - Likelihood: high
  - Mitigation actions during implementation: Implement comprehensive input validation and exception handling in each function
  - Detection method: Manual testing with invalid inputs during each phase

- ID management bugs (duplicate IDs, non-existent delete/update)
  - Likelihood: medium
  - Mitigation actions during implementation: Implement robust ID generation and validation checks in all functions that use IDs
  - Detection method: Code review of ID assignment and validation logic

- Poor console readability (misaligned output)
  - Likelihood: medium
  - Mitigation actions during implementation: Use consistent formatting functions for displaying tasks and menus
  - Detection method: Visual inspection of output during manual testing

- Infinite loop or bad exit handling
  - Likelihood: low
  - Mitigation actions during implementation: Implement clear exit conditions in the main loop
  - Detection method: Test exit functionality during each phase

- Over-engineering (too many classes/files for simple app)
  - Likelihood: medium
  - Mitigation actions during implementation: Stick to the suggested file structure and simple data models
  - Detection method: Regular review against the minimal viable implementation principle

## 6. Rollback & Contingency Strategy
- How to rollback: git revert / reset to previous commit after each phase
- If Qwen-generated code fails badly: regenerate only the failing task, never manual edit
- Fallback if plan proves unworkable mid-phase: return to constitution/spec and regenerate plan with narrower scope
- Validation gate: after each phase, run the app manually and verify the features added so far work as per acceptance criteria in spec

## 7. Success Criteria for This Plan
- When all phases are implemented via Qwen /implement steps, the app must fully satisfy the 5 demo points in deliverables:
  - Adding tasks with title and description
  - Listing all tasks with status indicators
  - Updating task details
  - Deleting tasks by ID
  - Marking tasks as complete/incomplete
- Judges will evaluate: traceability from constitution → spec → this plan → tasks → generated code → running demo

## 8. Plan Metadata
- Plan ID: 002
- Version: 1.0
- References: constitution v1.0, spec 001
- Phase: I
- Next workflow step: Break this plan into small, atomic tasks (/tasks or /sp.tasks)