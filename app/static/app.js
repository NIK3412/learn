const API = "/tasks";

document.addEventListener("DOMContentLoaded", () => {
    loadTasks();

    document.getElementById("taskForm").addEventListener("submit", async (e) => {
        e.preventDefault();
        const title = document.getElementById("title").value.trim();
        if (!title) return;

        await createTask({
            title,
            description: document.getElementById("description").value.trim() || null,
            completed: document.getElementById("completed").checked,
        });

        e.target.reset();
        await loadTasks();
    });
});

async function loadTasks() {
    const res = await fetch(API);
    const tasks = await res.json();
    renderTasks(tasks);
}

async function createTask(data) {
    await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
    });
}

async function toggleTask(id, completed) {
    await fetch(`${API}/${id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ completed }),
    });
    await loadTasks();
}

async function deleteTask(id) {
    await fetch(`${API}/${id}`, { method: "DELETE" });
    await loadTasks();
}

function renderTasks(tasks) {
    const list = document.getElementById("taskList");
    list.innerHTML = tasks.map(t => `
        <li class="task-item ${t.completed ? "completed" : ""}">
            <input type="checkbox" ${t.completed ? "checked" : ""} onchange="toggleTask(${t.id}, this.checked)">
            <span class="task-title">${escapeHtml(t.title)}</span>
            ${t.description ? `<small class="task-desc">${escapeHtml(t.description)}</small>` : ""}
            <button class="delete-btn" onclick="deleteTask(${t.id})">✕</button>
        </li>
    `).join("");
}

function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}
