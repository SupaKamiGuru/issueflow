# Domain Model

## Overview

IssueFlow uses a small but complete issue-tracking domain model with six entities.

```text
User
Project
Ticket
Comment
Label
TicketStatusHistory
```

## Entity 1: User

Represents a person who can own projects, be assigned to tickets, and write comments.

### Fields

```text
id: UUID or integer
name: string
email: string
created_at: datetime
```

### Relationships

```text
User owns many Projects.
User can be assigned to many Tickets.
User writes many Comments.
```

## Entity 2: Project

Represents a project or product area that contains tickets.

### Fields

```text
id: UUID or integer
name: string
description: string optional
owner_id: User id
created_at: datetime
```

### Relationships

```text
Project belongs to one owner User.
Project contains many Tickets.
```

## Entity 3: Ticket

Represents an issue, bug, feature request, or task.

### Fields

```text
id: UUID or integer
project_id: Project id
title: string
description: string optional
status: TicketStatus
priority: TicketPriority
assignee_id: User id optional
created_at: datetime
updated_at: datetime
```

### Relationships

```text
Ticket belongs to one Project.
Ticket can be assigned to one User.
Ticket has many Comments.
Ticket has many Labels.
Ticket has many TicketStatusHistory entries.
```

## Entity 4: Comment

Represents a discussion entry on a ticket.

### Fields

```text
id: UUID or integer
ticket_id: Ticket id
author_id: User id
body: string
created_at: datetime
```

### Relationships

```text
Comment belongs to one Ticket.
Comment is written by one User.
```

## Entity 5: Label

Represents a classification tag such as bug, feature, documentation, urgent, or backend.

### Fields

```text
id: UUID or integer
name: string
color: string optional
created_at: datetime
```

### Relationships

```text
Label can be attached to many Tickets.
Ticket can have many Labels.
```

This is a many-to-many relationship.

## Entity 6: TicketStatusHistory

Represents an audit trail of ticket status changes.

### Fields

```text
id: UUID or integer
ticket_id: Ticket id
old_status: TicketStatus optional
new_status: TicketStatus
changed_by_id: User id optional
changed_at: datetime
```

### Relationships

```text
TicketStatusHistory belongs to one Ticket.
TicketStatusHistory may reference the User who changed the status.
```

## Enums

### TicketStatus

```text
OPEN
IN_PROGRESS
REVIEW
DONE
CANCELLED
```

### TicketPriority

```text
LOW
MEDIUM
HIGH
CRITICAL
```

## Main Relationships

```text
User 1:n Project
Project 1:n Ticket
User 1:n Ticket as assignee
Ticket 1:n Comment
User 1:n Comment as author
Ticket n:m Label
Ticket 1:n TicketStatusHistory
```

## Business Rules

### Ticket Creation

- A ticket must have a non-empty title.
- A ticket must belong to an existing project.
- A ticket starts in status `OPEN`.
- A ticket has priority `MEDIUM` by default unless another priority is given.
- A ticket creation creates a first `TicketStatusHistory` entry.

### Ticket Status Transition

- Status can move from `OPEN` to `IN_PROGRESS`.
- Status can move from `IN_PROGRESS` to `REVIEW`.
- Status can move from `REVIEW` to `DONE`.
- Status can move from most non-final states to `CANCELLED`.
- A ticket in `DONE` cannot move back to `OPEN`.
- Every status change is recorded in `TicketStatusHistory`.

### Comment Creation

- A comment must have a non-empty body.
- A comment must belong to an existing ticket.
- A comment must have an existing author.

## Minimal Demo Data

Suggested demo data for screenshots and presentation:

```text
User:
- Alice Developer, alice@example.com
- Bob Productowner, bob@example.com

Project:
- AI-assisted Capstone

Labels:
- bug
- feature
- documentation
- urgent

Ticket:
- "Implement ticket status workflow"
- Priority: HIGH
- Status: OPEN
- Assignee: Alice Developer

Comment:
- "Initial workflow implemented and ready for review."
```
