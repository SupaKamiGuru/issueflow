const state = {
  userId: localStorage.getItem("issueflow.userId") || "",
  projectId: localStorage.getItem("issueflow.projectId") || "",
  ticketId: localStorage.getItem("issueflow.ticketId") || "",
};

const elements = {};

const elementIds = [
  "message",
  "user-form",
  "project-form",
  "ticket-form",
  "status-form",
  "comment-form",
  "tickets-list",
  "ticket-detail",
  "ticket-comments",
  "user-id",
  "project-id",
  "project-owner-id",
  "ticket-project-id",
  "ticket-assignee-id",
  "ticket-created-by-id",
  "status-ticket-id",
  "comment-ticket-id",
  "user-name",
  "user-email",
  "project-name",
  "project-description",
  "ticket-title",
  "ticket-description",
  "ticket-priority",
  "ticket-status",
  "status-changed-by-id",
  "comment-author-id",
  "comment-body",
  "refresh-tickets",
];

function getElement(id) {
  return document.getElementById(id);
}

function cacheElements() {
  for (const id of elementIds) {
    elements[id] = getElement(id);
  }
}

function setValue(id, value) {
  const element = elements[id];
  if (element && "value" in element) {
    element.value = value;
  }
}

function getValue(id, fallback = "") {
  const element = elements[id];
  if (element && "value" in element) {
    return element.value;
  }
  return fallback;
}

function setText(id, value) {
  const element = elements[id];
  if (element) {
    element.textContent = value;
  }
}

function setHTML(id, value) {
  const element = elements[id];
  if (element) {
    element.innerHTML = value;
  }
}

function onClick(id, handler) {
  const element = elements[id];
  if (element) {
    element.addEventListener("click", handler);
  }
}

function onSubmit(id, handler) {
  const element = elements[id];
  if (!element) {
    return;
  }

  element.addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
      await handler();
    } catch (error) {
      showMessage(error.message, "error");
    }
  });
}

function showMessage(message, kind = "success") {
  const element = elements.message;
  if (!element) {
    return;
  }

  element.hidden = false;
  element.textContent = message;
  element.dataset.kind = kind;
}

function hideMessage() {
  const element = elements.message;
  if (!element) {
    return;
  }

  element.hidden = true;
  element.textContent = "";
}

function syncIdsIntoForms() {
  setValue("user-id", state.userId);
  setValue("project-id", state.projectId);
  setValue("project-owner-id", state.userId);
  setValue("ticket-project-id", state.projectId);
  setValue("ticket-assignee-id", state.userId);
  setValue("ticket-created-by-id", state.userId);
  setValue("status-ticket-id", state.ticketId);
  setValue("comment-ticket-id", state.ticketId);
}

function saveState() {
  localStorage.setItem("issueflow.userId", state.userId);
  localStorage.setItem("issueflow.projectId", state.projectId);
  localStorage.setItem("issueflow.ticketId", state.ticketId);
  syncIdsIntoForms();
}

function fillTicketTargets(ticketId) {
  state.ticketId = ticketId;
  setValue("status-ticket-id", ticketId);
  setValue("comment-ticket-id", ticketId);

  const detail = elements["ticket-detail"];
  if (detail) {
    detail.dataset.ticketId = ticketId;
  }

  const comments = elements["ticket-comments"];
  if (comments) {
    comments.dataset.ticketId = ticketId;
  }

  saveState();
}

async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    ...options,
  });

  const contentType = response.headers.get("content-type") || "";
  const body = contentType.includes("application/json")
    ? await response.json()
    : await response.text();

  if (!response.ok) {
    const detail =
      typeof body === "string" ? body : body?.detail || JSON.stringify(body);
    throw new Error(`HTTP ${response.status}: ${detail}`);
  }

  return body;
}

function renderTickets(tickets) {
  const list = elements["tickets-list"];
  if (!list) {
    return;
  }

  list.innerHTML = "";

  if (tickets.length === 0) {
    list.innerHTML = '<li class="empty">No tickets found yet.</li>';
    return;
  }

  for (const ticket of tickets) {
    const item = document.createElement("li");
    item.className = "ticket-item";

    const button = document.createElement("button");
    button.type = "button";
    button.dataset.ticketId = ticket.id;

    const title = document.createElement("strong");
    title.textContent = ticket.title;

    const meta = document.createElement("div");
    meta.className = "ticket-meta";

    const idLine = document.createElement("small");
    idLine.textContent = `ID: ${ticket.id}`;

    const projectLine = document.createElement("small");
    projectLine.textContent = `Project: ${ticket.project_id}`;

    const statusLine = document.createElement("span");
    statusLine.textContent = `Status: ${ticket.status}`;

    const priorityLine = document.createElement("span");
    priorityLine.textContent = `Priority: ${ticket.priority}`;

    meta.append(title, idLine, projectLine, statusLine, priorityLine);
    button.appendChild(meta);
    button.addEventListener("click", () => selectTicket(ticket.id));
    item.appendChild(button);
    list.appendChild(item);
  }
}

function renderTicketDetail(ticket, comments) {
  if (!ticket) {
    setHTML(
      "ticket-detail",
      '<p class="empty">Select a ticket to view details.</p>',
    );
    setHTML("ticket-comments", '<p class="empty">No ticket selected.</p>');
    return;
  }

  setHTML(
    "ticket-detail",
    `
      <div class="detail-grid">
        <div><strong>Ticket</strong><div>${ticket.title}</div></div>
        <div><strong>ID</strong><div>${ticket.id}</div></div>
        <div><strong>Status</strong><div>${ticket.status}</div></div>
        <div><strong>Priority</strong><div>${ticket.priority}</div></div>
        <div><strong>Project</strong><div>${ticket.project_id}</div></div>
        <div><strong>Assignee</strong><div>${ticket.assignee_id || "Unassigned"}</div></div>
        <div><strong>Updated</strong><div>${ticket.updated_at}</div></div>
      </div>
    `,
  );

  if (comments.length === 0) {
    setHTML("ticket-comments", '<p class="empty">No comments yet.</p>');
    return;
  }

  setHTML(
    "ticket-comments",
    comments
      .map(
        (comment) => `
          <article class="comment-card">
            <header>${comment.author_id} · ${comment.created_at}</header>
            <p>${comment.body}</p>
          </article>
        `,
      )
      .join(""),
  );
}

async function loadTickets() {
  const tickets = await api("/tickets");
  renderTickets(tickets);

  if (state.ticketId) {
    const selected = tickets.find((ticket) => ticket.id === state.ticketId);
    if (selected) {
      await loadTicketDetail(selected.id);
    }
  }
}

async function loadTicketDetail(ticketId) {
  const ticket = await api(`/tickets/${ticketId}`);
  const comments = await api(`/tickets/${ticketId}/comments`);

  fillTicketTargets(ticketId);
  renderTicketDetail(ticket, comments);
  showMessage(`Loaded ticket ${ticket.title}.`);
}

async function selectTicket(ticketId) {
  fillTicketTargets(ticketId);

  try {
    await loadTicketDetail(ticketId);
  } catch (error) {
    showMessage(error.message, "error");
  }
}

async function initUserForm() {
  onSubmit("user-form", async () => {
    const payload = {
      name: getValue("user-name").trim(),
      email: getValue("user-email").trim(),
    };

    const user = await api("/users", {
      method: "POST",
      body: JSON.stringify(payload),
    });

    state.userId = user.id;
    saveState();
    showMessage(`Created user ${user.name}.`);
    await loadTickets();
  });
}

async function initProjectForm() {
  onSubmit("project-form", async () => {
    const payload = {
      name: getValue("project-name").trim(),
      description: getValue("project-description").trim() || null,
      owner_id: getValue("project-owner-id").trim(),
    };

    const project = await api("/projects", {
      method: "POST",
      body: JSON.stringify(payload),
    });

    state.projectId = project.id;
    saveState();
    showMessage(`Created project ${project.name}.`);
    await loadTickets();
  });
}

async function initTicketForm() {
  onSubmit("ticket-form", async () => {
    const payload = {
      project_id: getValue("ticket-project-id").trim(),
      title: getValue("ticket-title").trim(),
      description: getValue("ticket-description").trim() || null,
      priority: getValue("ticket-priority") || "MEDIUM",
      assignee_id: getValue("ticket-assignee-id").trim() || null,
      created_by_id: getValue("ticket-created-by-id").trim() || null,
    };

    const ticket = await api("/tickets", {
      method: "POST",
      body: JSON.stringify(payload),
    });

    fillTicketTargets(ticket.id);
    showMessage(`Created ticket ${ticket.title}.`);
    await loadTickets();
    await selectTicket(ticket.id);
  });
}

async function initStatusForm() {
  onSubmit("status-form", async () => {
    const ticketId = getValue("status-ticket-id").trim();
    const payload = {
      new_status: getValue("ticket-status") || "OPEN",
      changed_by_id: getValue("status-changed-by-id").trim() || null,
    };

    const ticket = await api(`/tickets/${ticketId}/status`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    });

    fillTicketTargets(ticket.id);
    showMessage(`Updated ticket to ${ticket.status}.`);
    await loadTickets();
    await selectTicket(ticket.id);
  });
}

async function initCommentForm() {
  onSubmit("comment-form", async () => {
    const ticketId = getValue("comment-ticket-id").trim();
    const payload = {
      author_id: getValue("comment-author-id").trim(),
      body: getValue("comment-body").trim(),
    };

    await api(`/tickets/${ticketId}/comments`, {
      method: "POST",
      body: JSON.stringify(payload),
    });

    showMessage("Added comment.");
    await selectTicket(ticketId);
  });
}

function wireRefreshButtons() {
  onClick("refresh-tickets", async () => {
    try {
      await loadTickets();
      showMessage("Tickets refreshed.");
    } catch (error) {
      showMessage(error.message, "error");
    }
  });
}

async function bootstrap() {
  cacheElements();
  hideMessage();
  syncIdsIntoForms();
  await initUserForm();
  await initProjectForm();
  await initTicketForm();
  await initStatusForm();
  await initCommentForm();
  wireRefreshButtons();
  await loadTickets();
}

function start() {
  bootstrap().catch((error) => showMessage(error.message, "error"));
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", start, { once: true });
} else {
  start();
}

