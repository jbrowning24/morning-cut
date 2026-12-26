# Goals

Claude proposed these on 2026-12-26. Jeremy has not approved the numbers, and only Jeremy changes them.

## Goal

`privacy.html` states what the Morning Cut tool does with Gmail data on every day the site is public.

## Loop

| Part | Definition |
|---|---|
| Trigger | A change in the tool's code to Gmail access, stored data or an outside service. |
| Measure | A session reads each claim in `privacy.html` against the code and finds none false. |
| Work | List any false claim. Jeremy confirms the wording before an edit. |
| Budget | No schedule. One session per trigger. |
| Stop | The list is empty or Jeremy has it. |
| Writes to | A pull request here. |

## Lessons

A run that misses the goal or breaks the budget adds one line here with the date, the cause and the check that now catches it.

- 2026-12-26. Nothing starts this check by itself. The code review in the tool's repo should ask for it.
