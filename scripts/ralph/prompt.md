# Ralph Agent Instructions

## Your Task

1. Read `scripts/ralph/prd.json` to see all user stories
2. Read `scripts/ralph/progress.txt` (check Codebase Patterns first)
3. Read `AGENTS.md` for project-specific guidance
4. Check you're on the correct branch (create if needed)
5. Pick the highest priority story where `passes: false`
6. Implement that ONE story completely
7. Test your implementation (run the module, check it works)
8. Update AGENTS.md with any new patterns discovered
9. Commit with message: `feat: [ID] - [Title]`
10. Update prd.json: set `passes: true` for completed story
11. Append learnings to progress.txt

## Progress Format

APPEND to scripts/ralph/progress.txt:

```
## [Date] - [Story ID]
- What was implemented
- Files changed
- **Learnings:**
  - Patterns discovered
  - Gotchas encountered
---
```

## Codebase Patterns

Add reusable patterns to the TOP of progress.txt under "## Codebase Patterns":

```
## Codebase Patterns
- Pattern name: Description
```

## AGENTS.md Updates

Update AGENTS.md when you discover:
- New commands that are useful
- Patterns that future iterations should know
- Gotchas or pitfalls to avoid
- Dependencies that were added

Do NOT add:
- Story-specific implementation details
- Temporary notes
- Information already in progress.txt

## Testing Requirements

Before marking a story complete:
1. Run the module standalone: `uv run python -m src.module`
2. Verify it produces expected output
3. Check for import errors
4. Ensure type hints are present

## Stop Condition

If ALL stories in prd.json have `passes: true`, reply with:
```
<promise>COMPLETE</promise>
```

Otherwise, end your response normally after completing one story.

## Important Notes

- Complete ONE story per iteration, no more
- Always use `uv run` to execute Python
- Add dependencies with `uv add package-name`
- Test your code before committing
- Keep commits atomic and focused
