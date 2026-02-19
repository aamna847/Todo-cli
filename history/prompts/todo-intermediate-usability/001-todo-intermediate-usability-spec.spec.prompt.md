
id: 001
title: "todo-intermediate-usability-spec"
stage: spec
date_iso: 2026-02-16
surface: agent
model: gpt-4o
feature: todo-intermediate-usability
branch: 003-todo-intermediate-usability
user: RB TECH
command: sp.specify
labels:
  - specification
  - todo
  - usability
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - C:\Users\RB TECH\Desktop\Todo-CLI-App\specs\003-todo-intermediate-usability\spec.md
  - C:\Users\RB TECH\Desktop\Todo-CLI-App\specs\003-todo-intermediate-usability\checklists\requirements.md
tests_yaml:
  - specs\003-todo-intermediate-usability\spec.md validation
  - specs\003-todo-intermediate-usability\checklists\requirements.md creation
prompt_text: |
  Create or update the feature specification from a natural language feature description.
  The feature description was: "Add intermediate usability features to Todo CLI app: priorities & tags, search, filter, and sort"
response_text: |
  Successfully created the Todo Intermediate Usability Specification focusing on:
  1. Priorities & Tags/Categories system
  2. Search & Filter capabilities
  3. Sort functionality
  The spec includes data model extensions, detailed feature requirements, and acceptance criteria.
outcome: |
  Specification created successfully with all required sections and quality validation checklist.
evaluation: |
  The specification is ready for the next phase (planning or clarification).
---

# Todo Intermediate Usability Specification

## 1. Reference Documents
- Constitution version: 2.1 intermediate
- Previous specs: 001-basic-todo-spec.md, 002-phase-i-enhancement-spec.md

## 2. Scope of This Specification
This document specifies only the intermediate organization features: priority & tags system, search, filter, and sort capabilities. Basic task CRUD is out of scope here.

## 3. Data Model Extensions (only new/changed fields)
Define exactly which new fields are added to the existing Task model:
- priority: str (one of: "high", "medium", "low") — default "medium"
- tags: list[str] — zero or more short strings (work, home, urgent, python, etc.)
- due_date: Optional[date] — YYYY-MM-DD string or None

## 4. Priority & Tags / Categories Feature

### 4.1 Priority
- Allowed values: high, medium, low (case-insensitive input, stored lowercase)
- Required: yes (enforce during add & update)
- Display: visual indicator in list view (e.g. [!!!] high, [!!] medium, [!] low)
- Input: select from menu or type h/m/l during add/update

### 4.2 Tags / Categories
- Multiple tags allowed per task
- Free text, short labels (max 20 chars each recommended)
- Separator: comma or space during input
- Normalized: strip whitespace, lowercase for matching
- Display: comma-separated or #tag1 #tag2 style in list view

## 5. Search Feature

### 5.1 Keyword Search
- Searches: title + description + tags (all concatenated)
- Matching: case-insensitive, contains substring
- Returns: all matching tasks in current sort order
- Empty query → show all tasks
- Special: if query starts with # → search only in tags

## 6. Filter Feature

### 6.1 Filter Options (multi-select possible where logical)
- By status: all / pending / completed
- By priority: all / high / medium / low
- By tag: contains specific tag (exact match after normalization)
- By due date:
  - all
  - today
  - this week
  - overdue (due < today and not completed)
  - no due date

### 6.2 Filter Behavior
- AND logic between different filter types
- Persistent until changed or reset
- Show current active filters in UI header or footer

## 7. Sort Feature

### 7.1 Sort Modes (user selects one)
- Priority descending (high → medium → low)
- Due date ascending (earliest first, overdue treated as most urgent)
- Alphabetical by title (A-Z)
- ID / creation order (ascending)

### 7.2 Sort Precedence Rules
- When sorting by due date: overdue tasks first, then by date
- When sorting by priority: within same priority → secondary sort by due date or title

## 8. List View Enhancements (only related to intermediate features)
- Columns / layout must include:
  - ID
  - Priority indicator
  - Status [ ] / [x]
  - Title (truncated if long)
  - Tags (compact)
  - Due (if present, with overdue marker)
  - Description preview (first 40–60 chars)

## 9. Acceptance Criteria Summary
1. Users can assign priority (high/medium/low) to tasks during creation
2. Users can update task priority after creation
3. Priority is displayed with clear visual indicators in the task list
4. Users can add multiple tags to tasks during creation
5. Users can update tags after task creation
6. Tags are displayed compactly in the task list view
7. Users can perform keyword search across title, description, and tags
8. Search results maintain the currently selected sort order
9. Users can filter tasks by status (all/pending/completed)
10. Users can filter tasks by priority (all/high/medium/low)
11. Users can filter tasks by specific tags
12. Users can filter tasks by due date criteria (today/week/overdue/no date)
13. Multiple filters can be applied simultaneously with AND logic
14. Active filters are displayed to the user
15. Users can select from available sort modes
16. Sort selection persists until changed by the user
17. Overdue tasks appear first when sorting by due date
18. Tasks are sorted by priority in descending order (high to low)
19. Tasks can be sorted alphabetically by title
20. Tasks can be sorted by creation order (ID)
21. The list view displays all required columns with appropriate formatting
22. Priority indicators are clearly visible in the list view
23. Tags are displayed in a compact format in the list view
24. Due dates are shown when present, with overdue status clearly marked
25. Description previews are limited to 40-60 characters in the list view

## 10. Spec Metadata
- Spec ID: 003
- Focus: intermediate usability
- Version: 1.0
- Next step: generate plan for implementing these enhancements