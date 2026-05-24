# Codex Prompt 002 — Domain Model and Services

Use this after Prompt 001 has passed.

```text
You are working in the IssueFlow repository.

Read first:
- AGENTS.md
- docs/domain-model.md
- docs/architecture.md
- docs/testing-strategy.md

Task:
Implement the IssueFlow domain model and core application services.

Implement:
- User
- Project
- Ticket
- Comment
- Label
- TicketStatusHistory
- TicketStatus enum
- TicketPriority enum
- CreateTicketService
- ChangeTicketStatusService
- AddCommentService
- repository port interfaces needed by the services
- in-memory fake repositories for unit tests if useful

Business rules:
- Ticket title must not be empty.
- Ticket starts as OPEN.
- Ticket creation creates initial status history.
- DONE tickets cannot move back to OPEN.
- Every status change creates status history.
- Comment body must not be empty.
- Comment must reference a ticket and author.

Tests:
Add unit tests for:
- test_create_ticket_requires_title
- test_create_ticket_starts_as_open
- test_done_ticket_cannot_return_to_open
- test_change_ticket_status_creates_history
- test_add_comment_requires_body

Constraints:
- Keep domain independent from FastAPI and SQLAlchemy.
- Keep services independent from FastAPI routes.
- Do not implement API routes yet except existing health.
- Do not commit changes.
- Run pytest and report results.
```
