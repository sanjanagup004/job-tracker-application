const API_BASE = 'http://localhost:8000';

// Load jobs when page loads
document.addEventListener('DOMContentLoaded', loadJobs);

// Handle form submission
document.getElementById('jobForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    await addJob();
    this.reset();
    loadJobs();
});

// Load all jobs
async function loadJobs() {
    const response = await fetch(`${API_BASE}/jobs/`);
    const jobs = await response.json();
    renderJobs(jobs);
}

// Render jobs to HTML
function renderJobs(jobs) {
    const container = document.getElementById('jobsList');

    if (jobs.length === 0) {
        container.innerHTML = '<p class="empty">No job applications yet. Add your first one!</p>';
        return;
    }

    container.innerHTML = jobs.map(job => `
        <div class="job-item">
            <h3>${job.position} at ${job.company_name}</h3>
            <div class="meta">
                <span class="status status-${job.status.toLowerCase()}">${job.status}</span>
                ${job.location ? ` | ${job.location}` : ''}
                | ${new Date(job.application_date).toLocaleDateString()}
            </div>
            ${job.notes ? `<p style="margin-top: 8px; color: #555;">${job.notes}</p>` : ''}
            <button class="delete-btn" onclick="deleteJob(${job.id})">&times;</button>
        </div>
    `).join('');
}

// Add new job
async function addJob() {
    const job = {
        company_name: document.getElementById('companyName').value,
        position: document.getElementById('position').value,
        location: document.getElementById('location').value || null,
        status: document.getElementById('status').value,
        notes: document.getElementById('notes').value || null,
        link: document.getElementById('link').value || null,
        application_date: document.getElementById('applicationDate').value ? new Date(document.getElementById('applicationDate').value).toISOString() : new Date().toISOString()
    };

    await fetch(`${API_BASE}/jobs/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(job)
    });
}

// Delete job
async function deleteJob(id) {
    await fetch(`${API_BASE}/jobs/${id}`, {
        method: 'DELETE'
    });
    loadJobs();
}