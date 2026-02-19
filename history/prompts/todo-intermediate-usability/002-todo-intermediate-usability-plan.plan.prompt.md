
id: 002
title: "todo-intermediate-usability-plan"
stage: plan
date_iso: 2026-02-16
surface: agent
model: gpt-4o
feature: todo-intermediate-usability
branch: 003-todo-intermediate-usability
user: RB TECH
command: sp.plan
labels:
  - plan
  - todo
  - usability
  - implementation
links:
  spec: specs/003-todo-intermediate-usability/spec.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs_history/004-todo-intermediate-plan.md
  - specs/003-todo-intermediate-usability/plan.md
tests_yaml:
  - Validation gates defined for all 6 phases
  - 25 acceptance criteria from spec referenced
prompt_text: |
  /sp.plan You are an extremely disciplined technical planning engineer in the Spec-Kit Plus / SpecifyKit Plus agentic workflow.

  Your ONLY output is ONE file:

  specs_history/004-todo-intermediate-plan.md

  This plan MUST cover EXCLUSIVELY the implementation of the intermediate usability features defined in the latest specification:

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

  MANDATORY SECTIONS — exact order, no extras, no renaming:

  # Implementation Plan – Intermediate Usability Features

  ## 1. Reference Documents
  - Constitution: [latest intermediate version]
  - Detailed Spec: 003-todo-intermediate-usability-spec.md (or most recent)
  - Previous plan (if any): [reference if exists]

  ## 2. Architectural Decisions for Intermediate Features
  - Task model extension: add fields priority:str, tags:List[str], due_date:Optional[str|date]
  - Storage: still single in-memory list of Task objects / dicts
  - New helper modules (if needed): suggest names and 1-sentence purpose
    (example: filters.py, sorters.py, search.py — or integrate into existing cli/storage)
  - Display strategy: enhanced print formatting using str.format() or f-strings + padding
  - Input strategy: extend existing add/update prompts + new menu options / subcommands

  ## 3. Phased Implementation Order
  Numbered phases — logical build sequence for these features only.
  Each phase must have:
  - Phase name & number
  - Goal (what becomes possible after this phase)
  - Main changes / new functions / modifications
  - Dependencies (which prior phase or basic CRUD it needs)
  - Rough complexity (low / medium)

  Suggested minimal phasing (adapt names but keep ~4–6 phases):
  Phase 1: Extend Task model + basic priority & tags input
  Phase 2: Update list view to show priority, tags, due date
  Phase 3: Implement sort functionality + sort menu/selector
  Phase 4: Implement keyword search
  Phase 5: Implement multi-criteria filters (status + priority + tag + due)
  Phase 6: Integrate sort + filter + search into main loop + polish display

  ## 4. Dependencies Between Phases
  Bullet list showing clear order, e.g.:
  - Phase 2 depends on Phase 1 (needs extended Task model to display new fields)
  - Phase 3 depends on Phase 2 (needs visible list to verify sorting)
  - Phase 5 depends on Phase 4 (search often combined with filter)

  ## 5. Risk Mitigation Strategies
  For each relevant risk:
  - Risk description
  - Likelihood (low/medium)
  - Prevention / mitigation during implementation
  - How to detect / verify after generation

  Cover at minimum:
  - Wrong priority/tag normalization → inconsistent filtering/search
  - Bad filter combinations → empty or wrong result sets
  - Sort instability (e.g. unstable sort when keys equal)
  - Overly complex menu → user confusion
  - Performance on large lists (200+ tasks) — but since in-memory, keep simple
  - Qwen hallucinating persistence or external libs

  ## 6. Rollback & Contingency
  - Per-phase commits: commit after each phase success
  - If generated code breaks existing basic features → revert to pre-intermediate commit
  - If feature behaves incorrectly → regenerate only the failing task
  - Fallback: disable intermediate menu options temporarily if critical bug

  ## 7. Validation Gates (after each phase)
  Short checklist what to manually test / observe:
  - After Phase 1: can add task with priority & tags → visible in raw print
  - After Phase 2: list view shows new fields aligned
  - After Phase 3: sort changes order correctly
  - After Phase 4: search returns expected matches
  - After Phase 5: filters narrow list correctly (AND logic)
  - Final: combined sort + filter + search works smoothly

  ## 8. Success Definition
  When all phases complete:
  - User can assign priority/tags, see them in list
  - Can search by keyword in title/desc/tags
  - Can filter by any combination of status/priority/tag/due
  - Can sort in all defined modes
  - List display remains readable and informative
  - No regression in basic CRUD behavior

  ## 9. Plan Metadata
  - Plan ID: 004
  - Scope: intermediate usability only
  - Version: 1.0
  - Next workflow step: break into atomic tasks (/sp.tasks)

  Output ONLY the Markdown content of the plan file.
  Start directly with # Implementation Plan – Intermediate Usability Features
  No explanations, no prefix text, no code blocks around output — pure Markdown only.
response_text: |
  Successfully created the Implementation Plan for Intermediate Usability Features covering:
  - 6 phased implementation approach
  - Architectural decisions for task model extensions
  - Risk mitigation strategies
  - Validation gates for each phase
  - Rollback and contingency procedures
outcome: |
  Plan created successfully with all required sections. Ready for task breakdown phase.
evaluation: |
  The plan is ready for the next phase (/sp.tasks) to break down into atomic implementation tasks.
---

# Implementation Plan – Intermediate Usability Features

## 1. Reference Documents
- Constitution: 2.1 (intermediate focused)
- Detailed Spec: 003-todo-intermediate-usability-spec.md
- Previous plan: 001-todo-phase1-plan.md (Phase I CRUD foundation)

## 2. Architectural Decisions for Intermediate Features

### Task Model Extension
- Add fields to existing Task dataclass:
  - `priority: str` — one of "high", "medium", "low" (default: "medium")
  - `tags: list[str]` — zero or more lowercase tag strings
  - `due_date: Optional[date]` — datetime.date object or None

### Storage
- Still single in-memory list of Task objects (dataclass instances)
- No persistence changes — data lost on exit (Phase I constraint preserved)

### New Helper Modules
- `priority.py` — Priority enum/validation, visual indicator formatting
- `tags.py` — Tag parsing, normalization, validation utilities
- `filters.py` — Multi-criteria filter logic (status, priority, tag, due date)
- `sorters.py` — Sort implementations for all modes with precedence rules
- `search.py` — Keyword search across title, description, tags

### Display Strategy
- Enhanced print formatting using f-strings with column padding
- Fixed-width columns for alignment: ID, Priority, Status, Title, Tags, Due, Description
- Truncation for long titles/descriptions (40-60 chars for description preview)
- Overdue marker: "(OVERDUE)" text indicator for past-due incomplete tasks

### Input Strategy
- Extend existing add/update prompts:
  - Priority: menu selection (1=high, 2=medium, 3=low) or h/m/l shortcut
  - Tags: comma/space-separated input, parsed and normalized
  - Due date: YYYY-MM-DD string parsed with datetime.strptime
- New menu options:
  - Search: dedicated search input prompt
  - Filter: sub-menu for setting filter criteria
  - Sort: sub-menu for selecting sort mode

## 3. Phased Implementation Order

### Phase 1: Extend Task Model + Priority & Tags Input
- **Goal**: Tasks can store priority and tags; users can add tasks with these fields
- **Main Changes**:
  - Update Task dataclass in `models.py` with priority, tags, due_date fields
  - Add priority validation (must be high/medium/low)
  - Add tag parsing utility (split by comma/space, strip, lowercase)
  - Modify add_task() to prompt for priority (required) and tags (optional)
  - Modify update_task() to allow updating priority and tags
- **Dependencies**: Phase I CRUD (add_task, update_task functions)
- **Complexity**: Low

### Phase 2: Update List View to Show New Fields
- **Goal**: Enhanced list view displays priority indicators, tags, due dates
- **Main Changes**:
  - Create `views.py` module with format_task_list() function
  - Implement column alignment using str.ljust()/rjust() or f-string width specifiers
  - Priority indicators: [!!!] high, [!!] medium, [!] low
  - Tags display: comma-separated or #tag format
  - Due date display: YYYY-MM-DD or "(none)", with "(OVERDUE)" marker
  - Description truncation to 40-60 characters
- **Dependencies**: Phase 1 (extended Task model with new fields)
- **Complexity**: Low

### Phase 3: Implement Sort Functionality
- **Goal**: Users can sort task list by priority, due date, title, or ID
- **Main Changes**:
  - Create `sorters.py` module with sort functions:
    - `sort_by_priority()` — high→medium→low, secondary by due date
    - `sort_by_due_date()` — overdue first, then earliest first
    - `sort_by_title()` — alphabetical A-Z
    - `sort_by_id()` — creation order ascending
  - Add sort mode state variable (current sort selection)
  - Add sort menu to main loop (option to change sort mode)
  - Apply sort before displaying task list
- **Dependencies**: Phase 2 (list view must display new fields to verify sorting)
- **Complexity**: Medium

### Phase 4: Implement Keyword Search
- **Goal**: Users can search tasks by keyword across title, description, tags
- **Main Changes**:
  - Create `search.py` module with `search_tasks()` function
  - Search logic: case-insensitive substring match in title+description+tags
  - Special handling: query starting with # searches tags only
  - Empty query returns all tasks
  - Add search input prompt to main loop
  - Display search results using existing list view (maintains current sort)
- **Dependencies**: Phase 2 (uses existing list view for results display)
- **Complexity**: Low

### Phase 5: Implement Multi-Criteria Filters
- **Goal**: Users can filter by status, priority, tag, and due date simultaneously
- **Main Changes**:
  - Create `filters.py` module with `filter_tasks()` function
  - Filter state object/dict to hold current filter settings
  - Filter functions:
    - `filter_by_status()` — all/pending/completed
    - `filter_by_priority()` — all/high/medium/low
    - `filter_by_tag()` — exact tag match (normalized)
    - `filter_by_due_date()` — today/this week/overdue/no due date
  - AND logic: apply all active filters sequentially
  - Add filter sub-menu to set/clear individual filters
  - Display active filters in UI header/footer
- **Dependencies**: Phase 4 (search often combined with filter; similar state management)
- **Complexity**: Medium

### Phase 6: Integrate Sort + Filter + Search + Polish
- **Goal**: All intermediate features work together seamlessly in main loop
- **Main Changes**:
  - Update main loop to support:
    - Search command (s or search)
    - Filter sub-menu (f or filter)
    - Sort sub-menu (o or sort)
    - Reset filters option
  - Ensure filter → sort → display pipeline works correctly
  - Ensure search results respect current sort order
  - Polish display formatting (column widths, truncation, alignment)
  - Add help text for new menu options
  - Final testing and edge case handling
- **Dependencies**: Phases 3, 4, 5 (all features must be implemented)
- **Complexity**: Medium

## 4. Dependencies Between Phases

- **Phase 2** depends on **Phase 1** — needs extended Task model to display new fields
- **Phase 3** depends on **Phase 2** — needs visible list to verify sorting visually
- **Phase 4** depends on **Phase 2** — uses existing list view for search results
- **Phase 5** depends on **Phase 4** — search and filter often used together; similar state management
- **Phase 6** depends on **Phases 3, 4, 5** — integrates all features into cohesive workflow

## 5. Risk Mitigation Strategies

### Risk: Wrong Priority/Tag Normalization
- **Likelihood**: Medium
- **Prevention**: Centralize normalization in utility functions (priority.py, tags.py); use lowercase consistently; validate on input
- **Detection**: Test filtering/search with mixed-case input; verify consistent results

### Risk: Bad Filter Combinations → Empty/Wrong Results
- **Likelihood**: Medium
- **Prevention**: Implement AND logic clearly; test each filter independently before combining; show active filters to user
- **Detection**: Test all filter combinations; verify empty result shows "no tasks found" message

### Risk: Sort Instability (Unstable Sort When Keys Equal)
- **Likelihood**: Low
- **Prevention**: Use Python's stable sort; implement secondary sort keys (e.g., within same priority → sort by due date or title)
- **Detection**: Test with multiple tasks having same priority/due date; verify consistent ordering

### Risk: Overly Complex Menu → User Confusion
- **Likelihood**: Medium
- **Prevention**: Keep menu flat; use clear labels (s=search, f=filter, o=sort); add help text; limit sub-menu depth
- **Detection**: Review menu structure; test with fresh user; count menu options per level

### Risk: Performance on Large Lists (200+ Tasks)
- **Likelihood**: Low
- **Prevention**: In-memory operations are fast; avoid unnecessary copies; use list comprehensions
- **Detection**: Test with 200+ tasks; measure response time for search/filter/sort

### Risk: Qwen Hallucinating Persistence or External Libs
- **Likelihood**: Medium
- **Prevention**: Explicit constraint in all prompts; constitution check; reject any file I/O or pip dependencies
- **Detection**: Review generated code for imports (only stdlib); verify no open()/json()/pickle calls

## 6. Rollback & Contingency

### Per-Phase Commits
- Commit after each phase passes validation gates
- Commit message format: "feat: Phase N — [phase goal]"

### Regression Handling
- If generated code breaks Phase I CRUD → revert to pre-intermediate commit
- Regenerate only the failing task/file with explicit constraint to preserve existing functionality

### Feature Toggle
- If critical bug in intermediate features → temporarily disable new menu options
- Comment out search/filter/sort menu entries until fix deployed

### Fallback Strategy
- Keep Phase I functionality fully operational at all times
- Intermediate features are additive — never modify Phase I core logic without tests

## 7. Validation Gates (After Each Phase)

### After Phase 1
- [ ] Can add task with priority (required) and tags (optional)
- [ ] Can update task priority and tags
- [ ] Priority validates to high/medium/low only
- [ ] Tags are normalized (lowercase, stripped)
- [ ] Raw print shows new fields (even if unformatted)

### After Phase 2
- [ ] List view shows priority indicators [!!!], [!!], [!]
- [ ] Tags displayed compactly (comma-separated or #tag format)
- [ ] Due date shown when present, "(none)" when absent
- [ ] Overdue tasks marked with "(OVERDUE)"
- [ ] Description truncated to 40-60 chars
- [ ] Columns aligned and readable

### After Phase 3
- [ ] Sort by priority orders high→medium→low correctly
- [ ] Sort by due date shows overdue first, then earliest
- [ ] Sort by title is alphabetical A-Z
- [ ] Sort by ID shows creation order
- [ ] Sort selection persists until changed
- [ ] Current sort mode displayed to user

### After Phase 4
- [ ] Search finds tasks by keyword in title
- [ ] Search finds tasks by keyword in description
- [ ] Search finds tasks by keyword in tags
- [ ] #tag syntax searches tags only
- [ ] Empty query shows all tasks
- [ ] Search results maintain current sort order

### After Phase 5
- [ ] Filter by status (all/pending/completed) works
- [ ] Filter by priority (all/high/medium/low) works
- [ ] Filter by tag (exact match) works
- [ ] Filter by due date (today/week/overdue/none) works
- [ ] Multiple filters combine with AND logic
- [ ] Active filters displayed to user
- [ ] Filters can be cleared/reset

### Final (After Phase 6)
- [ ] Search + Filter + Sort work together correctly
- [ ] Main loop menu is clear and navigable
- [ ] No regression in Phase I CRUD operations
- [ ] All 25 acceptance criteria from spec pass

## 8. Success Definition

When all phases complete:
- User can assign priority (high/medium/low) to tasks during creation and update
- User can add multiple tags to tasks
- User can see priority indicators, tags, and due dates in a well-formatted list view
- User can search tasks by keyword across title, description, and tags
- User can filter tasks by any combination of status, priority, tag, and due date
- User can sort tasks by priority, due date, title, or creation order
- List display remains readable with aligned columns and appropriate truncation
- No regression in basic Phase I CRUD behavior (add/view/update/delete/mark-complete)

## 9. Plan Metadata
- Plan ID: 004
- Scope: Intermediate usability features only (priorities, tags, search, filter, sort)
- Version: 1.0
- Next workflow step: Break into atomic tasks using `/sp.tasks` command
