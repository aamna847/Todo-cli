
id: 1
title: amend-constitution-intermediate-usability
stage: constitution
date: 2026-02-16
surface: agent
model: Qwen
feature: none
branch: main
user: RB TECH
command: /sp.constitution
labels: [constitution,spec,agentic]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

```text
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
handoffs: 
  - label: Build Specification
    agent: sp.specify
    prompt: Implement the feature specification based on the updated constitution. I want to build...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.

/sp.constitution You are an extremely disciplined, zero-hallucination constitution writer using Spec-Kit Plus / SpecifyKit Plus / sp framework.

Your ONLY job is to generate ONE file: .specify/memory/constitution.md (or equivalent constitution location)

Rules you MUST follow 100%:

1. Preserve ALL original Phase I basic features exactly — do NOT remove or weaken them
2. Make intermediate-level organization & usability features the MAIN focus and most detailed part
3. Do NOT add persistence (still in-memory only), GUI, web, mobile, reminders, recurring, authentication, sharing, export, import, colors (unless trivial stdlib), external libs
4. Output ONLY valid Markdown — start directly with # Todo App Constitution – Intermediate Usability Level
5. End exactly with the Spec Signature — nothing after it

MANDATORY SECTIONS (exact order, create all):

# Todo App Constitution – Intermediate Usability Level

## Overview
One tight paragraph:
This is an enhanced in-memory command-line Todo application that starts from basic Phase I functionality and adds powerful organization and usability features (priorities, tags/categories, rich search/filter/sort) to make daily task management feel significantly more productive and practical. Built entirely via agentic spec-driven development using QWEN + Spec-Kit Plus — no manual coding allowed. Full prompt history, iterations and traceability will be evaluated.

## Objectives
- Deliver a polished console Todo app with strong organization capabilities on top of basic CRUD
- Keep Phase I foundation mandatory and fully functional
- Prioritize usability: fast finding, filtering, sorting, categorizing tasks
- Maintain strict in-memory constraint (data lost on exit) — persistence is out-of-scope
- Showcase clean, traceable, reproducible agentic workflow

## Core Principles
1. Agentic & Spec-Driven Only: All code generated by QWEN from written specs — zero manual edits
2. Full Traceability: Every spec, plan, task iteration saved in specs_history/
3. In-Memory Constraint: No files, no JSON, no pickle, no database — intentional Phase I limitation
4. Standard Library Exclusive: Python stdlib only at runtime (dataclasses, typing, enum, datetime allowed)
5. Clean & Readable Code: PEP 8, docstrings, type hints, small focused functions, consistent naming
6. Strong Input Validation: Never crash — friendly errors for every bad input
7. Usability First: Console output must be clear, aligned, scannable (use padding, simple separators)
8. Modular Structure: Separate concerns (models, storage logic, cli rendering, input handling)
9. Iterative Development: Small, atomic tasks — full history preserved

## Requirements

### Phase I – Foundation Features (MUST remain fully implemented)
- Add Task – Create new todo items with title and description
- View Task List – Display all tasks with status indicators
- Update Task – Modify existing task details (title & description)
- Delete Task – Remove tasks from the list by ID
- Mark as Complete – Toggle task completion status

### Intermediate Usability & Organization Features (HEAVILY UPGRADED – core focus)
- Priority Levels: every task MUST have one of: high, medium, low (default: medium)
  - Shown with clear visual indicator in list view (e.g. !!! HIGH, !! MED, ! LOW)
  - Required when adding or updating
- Tags / Categories: free-text tags (multiple allowed, comma or space separated)
  - Examples: work, home, urgent, python, personal, shopping
  - Displayed compactly in list view
  - Used for filtering and searching
- Due Date: optional YYYY-MM-DD format
  - Shown in list view if present
  - Simple overdue highlighting possible (e.g. (OVERDUE) in red-like text if today < due)
- Rich Search: full-text keyword search across title + description + tags
  - Case-insensitive, partial matches
  - Returns matching tasks with context (why it matched)
- Advanced Filter: multiple simultaneous filters
  - By status: all / pending / completed
  - By priority: high / medium / low / any
  - By tag: exact tag match (or contains tag)
  - By due date: today / this week / overdue / no due date
- Powerful Sort: multiple sort options (user chooses one at a time)
  - Priority (high → low)
  - Due date (soonest first, then overdue first)
  - Alphabetical by title
  - Creation order (ID)
- Enhanced List View: 
  - Always shows: ID | Priority | Status | Title | Tags | Due | Description (truncated)
  - Aligned columns using simple string formatting
  - Optional condensed mode for long lists

### Non-Functional Requirements
- REPL-style numbered menu with clear options
- Sub-menus for filter/sort/search when needed
- Auto-increment IDs starting from 1
- Graceful exit ('q', 'exit', or menu option)
- Consistent, friendly prompts and error messages

## Technology & Constraints
- Python 3.13+
- UV for project setup (no runtime third-party dependencies)
- QWEN + Spec-Kit Plus for entire development process
- Standard library only (datetime for due dates)

## Deliverables
- GitHub repo with:
  - constitution.md
  - specs_history/ folder (all specs, plans, tasks)
  - /src/ folder with clean Python code
  - README.md (uv install/run instructions, usage examples)
  - QWEN.md / AGENTS.md (prompt patterns, workflow explanation)
- Fully working console app demonstrating BOTH Phase I basics AND all intermediate features

## Architecture Guidelines
- Data model: dataclass Task with fields: id, title, description, priority, tags (list[str]), due_date (date | None), complete (bool)
- Storage: single in-memory list of Task objects
- Modules suggestion: main.py, models.py, storage.py, cli.py, views.py
- Keep logic simple — avoid over-abstraction

## Specification & Iteration Rules
- All specs reference this constitution
- Incremental numbered files in specs_history/
- Commit after every major workflow step

## Appendix – Original Phase I + Intermediate Additions
[Original Phase I text pasted here – copy from your first message]

Intermediate additions emphasized:
- Priority (high/medium/low) with indicators
- Multi-tags / categories
- Optional due dates
- Keyword search across fields
- Multi-criteria filter (status + priority + tag + due)
- Multiple sort modes
- Enhanced readable list view

## Spec Signature
This constitution is complete, literal, and binding for the Todo App – Intermediate Usability Level.
Phase I foundation preserved. Intermediate features significantly upgraded for daily usability.
Generated on [CURRENT DATE] via QWEN + Spec-Kit Plus.
Constitution version: 2.1 (intermediate focused)

Output ONLY the Markdown content — begin directly with the # heading.
No explanations, no intro text, no closing remarks.
```

## Response snapshot

```text
# Todo App Constitution – Intermediate Usability Level

## Overview
This is an enhanced in-memory command-line Todo application that starts from basic Phase I functionality and adds powerful organization and usability features (priorities, tags/categories, rich search/filter/sort) to make daily task management feel significantly more productive and practical. Built entirely via agentic spec-driven development using QWEN + Spec-Kit Plus — no manual coding allowed. Full prompt history, iterations and traceability will be evaluated.

## Objectives
- Deliver a polished console Todo app with strong organization capabilities on top of basic CRUD
- Keep Phase I foundation mandatory and fully functional
- Prioritize usability: fast finding, filtering, sorting, categorizing tasks
- Maintain strict in-memory constraint (data lost on exit) — persistence is out-of-scope
- Showcase clean, traceable, reproducible agentic workflow

## Core Principles
1. Agentic & Spec-Driven Only: All code generated by QWEN from written specs — zero manual edits
2. Full Traceability: Every spec, plan, task iteration saved in specs_history/
3. In-Memory Constraint: No files, no JSON, no pickle, no database — intentional Phase I limitation
4. Standard Library Exclusive: Python stdlib only at runtime (dataclasses, typing, enum, datetime allowed)
5. Clean & Readable Code: PEP 8, docstrings, type hints, small focused functions, consistent naming
6. Strong Input Validation: Never crash — friendly errors for every bad input
7. Usability First: Console output must be clear, aligned, scannable (use padding, simple separators)
8. Modular Structure: Separate concerns (models, storage logic, cli rendering, input handling)
9. Iterative Development: Small, atomic tasks — full history preserved

## Requirements

### Phase I – Foundation Features (MUST remain fully implemented)
- Add Task – Create new todo items with title and description
- View Task List – Display all tasks with status indicators
- Update Task – Modify existing task details (title & description)
- Delete Task – Remove tasks from the list by ID
- Mark as Complete – Toggle task completion status

### Intermediate Usability & Organization Features (HEAVILY UPGRADED – core focus)
- Priority Levels: every task MUST have one of: high, medium, low (default: medium)
  - Shown with clear visual indicator in list view (e.g. !!! HIGH, !! MED, ! LOW)
  - Required when adding or updating
- Tags / Categories: free-text tags (multiple allowed, comma or space separated)
  - Examples: work, home, urgent, python, personal, shopping
  - Displayed compactly in list view
  - Used for filtering and searching
- Due Date: optional YYYY-MM-DD format
  - Shown in list view if present
  - Simple overdue highlighting possible (e.g. (OVERDUE) in red-like text if today < due)
- Rich Search: full-text keyword search across title + description + tags
  - Case-insensitive, partial matches
  - Returns matching tasks with context (why it matched)
- Advanced Filter: multiple simultaneous filters
  - By status: all / pending / completed
  - By priority: high / medium / low / any
  - By tag: exact tag match (or contains tag)
  - By due date: today / this week / overdue / no due date
- Powerful Sort: multiple sort options (user chooses one at a time)
  - Priority (high → low)
  - Due date (soonest first, then overdue first)
  - Alphabetical by title
  - Creation order (ID)
- Enhanced List View: 
  - Always shows: ID | Priority | Status | Title | Tags | Due | Description (truncated)
  - Aligned columns using simple string formatting
  - Optional condensed mode for long lists

### Non-Functional Requirements
- REPL-style numbered menu with clear options
- Sub-menus for filter/sort/search when needed
- Auto-increment IDs starting from 1
- Graceful exit ('q', 'exit', or menu option)
- Consistent, friendly prompts and error messages

## Technology & Constraints
- Python 3.13+
- UV for project setup (no runtime third-party dependencies)
- QWEN + Spec-Kit Plus for entire development process
- Standard library only (datetime for due dates)

## Deliverables
- GitHub repo with:
  - constitution.md
  - specs_history/ folder (all specs, plans, tasks)
  - /src/ folder with clean Python code
  - README.md (uv install/run instructions, usage examples)
  - QWEN.md / AGENTS.md (prompt patterns, workflow explanation)
- Fully working console app demonstrating BOTH Phase I basics AND all intermediate features

## Architecture Guidelines
- Data model: dataclass Task with fields: id, title, description, priority, tags (list[str]), due_date (date | None), complete (bool)
- Storage: single in-memory list of Task objects
- Modules suggestion: main.py, models.py, storage.py, cli.py, views.py
- Keep logic simple — avoid over-abstraction

## Specification & Iteration Rules
- All specs reference this constitution
- Incremental numbered files in specs_history/
- Commit after every major workflow step

## Appendix – Original Phase I + Intermediate Additions
The original Phase I requirements focused on a basic in-memory todo application with core CRUD operations. This enhanced version adds intermediate features to improve usability and organization:

- Priorities & Tags/Categories
- Search & Filter
- Sort Tasks

These additions maintain the core constraint of in-memory storage while significantly improving the user experience and task management capabilities.

Intermediate additions emphasized:
- Priority (high/medium/low) with indicators
- Multi-tags / categories
- Optional due dates
- Keyword search across fields
- Multi-criteria filter (status + priority + tag + due)
- Multiple sort modes
- Enhanced readable list view

## Spec Signature
This constitution is complete, literal, and binding for the Todo App – Intermediate Usability Level.
Phase I foundation preserved. Intermediate features significantly upgraded for daily usability.
Generated on 2026-02-16 via QWEN + Spec-Kit Plus.
Constitution version: 2.1 (intermediate focused)
```

## Outcome

- ✅ Impact: Updated constitution to focus on intermediate usability features while preserving Phase I foundation
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: Build specification based on updated constitution
- 🧠 Reflection: Successfully created a comprehensive constitution that balances the original Phase I requirements with enhanced usability features like priorities, tags, search, filter, and sort capabilities.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement the feature specification based on the updated constitution