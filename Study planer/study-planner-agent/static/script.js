document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const topicsContainer = document.getElementById('topicsContainer');
    const assignmentsContainer = document.getElementById('assignmentsContainer');
    const materialsContainer = document.getElementById('materialsContainer');
    const topicCount = document.getElementById('topicCount');
    const deadlineCount = document.getElementById('deadlineCount');
    const runBtn = document.getElementById('runAgentBtn');
    const btnText = runBtn.querySelector('.btn-text');
    const loader = runBtn.querySelector('.loader');
    // Form Elements
    const showAddTopicBtn = document.getElementById('showAddTopicBtn');
    const addTopicForm = document.getElementById('addTopicForm');
    const cancelTopicBtn = document.getElementById('cancelTopicBtn');
    const subjectInput = document.getElementById('subjectInput');
    const topicInput = document.getElementById('topicInput');
    const priorityInput = document.getElementById('priorityInput');
    const notesInput = document.getElementById('notesInput');

    // Fetch initial dashboard data
    fetchDashboardData();
    fetchExistingPdfs();

    // Setup event listeners
    runBtn.addEventListener('click', generateReports);
    
    showAddTopicBtn.addEventListener('click', () => {
        showAddTopicBtn.classList.add('hidden');
        addTopicForm.classList.remove('hidden');
    });
    
    cancelTopicBtn.addEventListener('click', () => {
        showAddTopicBtn.classList.remove('hidden');
        addTopicForm.classList.add('hidden');
        addTopicForm.reset();
    });
    
    addTopicForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const newTopic = {
            subject: subjectInput.value,
            topic: topicInput.value,
            priority: priorityInput.value,
            notes: notesInput.value
        };
        
        try {
            const res = await fetch('/api/topics', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(newTopic)
            });
            if (res.ok) {
                addTopicForm.reset();
                showAddTopicBtn.classList.remove('hidden');
                addTopicForm.classList.add('hidden');
                fetchDashboardData();
            } else {
                alert('Failed to add topic');
            }
        } catch(err) {
            console.error('Error adding topic:', err);
        }
    });

    async function fetchExistingPdfs() {
        try {
            const res = await fetch('/api/pdfs');
            const data = await res.json();
            if (data.pdfs && data.pdfs.length > 0) {
                renderMaterials(data.pdfs, []);
            }
        } catch(err) {
            console.error('Error fetching existing PDFs:', err);
        }
    }

    async function fetchDashboardData() {
        try {
            const response = await fetch('/api/dashboard');
            const data = await response.json();
            
            renderTopics(data.topics);
            renderAssignments(data.assignments);
        } catch (error) {
            console.error('Error fetching dashboard data:', error);
            topicsContainer.innerHTML = '<p class="empty-state text-error">Failed to load data.</p>';
            assignmentsContainer.innerHTML = '<p class="empty-state text-error">Failed to load data.</p>';
        }
    }

    function renderTopics(topics) {
        topicCount.textContent = topics.length;
        
        if (topics.length === 0) {
            topicsContainer.innerHTML = '<p class="empty-state">No topics planned for today.</p>';
            return;
        }

        topicsContainer.innerHTML = topics.map(topic => `
            <div class="list-item">
                <div class="item-title">${topic.subject} - ${topic.topic}</div>
                ${topic.notes ? `<div class="item-subtitle">${topic.notes}</div>` : ''}
                <div class="item-meta">
                    <span class="badge ${topic.priority === 'high' ? 'warning' : ''}">${topic.priority || 'normal'} priority</span>
                </div>
            </div>
        `).join('');
    }

    function renderAssignments(assignments) {
        const { overdue, upcoming, all } = assignments;
        
        const totalAlerts = overdue.length + upcoming.length;
        deadlineCount.textContent = totalAlerts;
        if (totalAlerts === 0) {
            deadlineCount.classList.remove('warning');
            deadlineCount.classList.add('success');
        } else {
            deadlineCount.classList.remove('success');
            deadlineCount.classList.add('warning');
        }

        const itemsToShow = [...overdue, ...upcoming];
        
        if (itemsToShow.length === 0) {
            assignmentsContainer.innerHTML = '<p class="empty-state">No upcoming deadlines! 🎉</p>';
            return;
        }

        assignmentsContainer.innerHTML = itemsToShow.map(assignment => {
            const isOverdue = assignment.hours_remaining < 0;
            const badgeClass = isOverdue ? 'warning' : '';
            const statusText = isOverdue ? 'OVERDUE' : `${Math.round(assignment.hours_remaining)}h remaining`;
            
            return `
            <div class="list-item" style="border-left: 4px solid ${isOverdue ? '#ef4444' : '#f59e0b'}">
                <div class="item-title">${assignment.subject}: ${assignment.title}</div>
                <div class="item-subtitle">Due: ${assignment.deadline}</div>
                <div class="item-meta">
                    <span class="badge ${badgeClass}">${statusText}</span>
                    <span class="badge">Status: ${assignment.status}</span>
                </div>
            </div>
            `;
        }).join('');
    }

    async function generateReports() {
        // Update UI state
        runBtn.disabled = true;
        btnText.textContent = 'Researching & Compiling...';
        loader.classList.remove('hidden');
        materialsContainer.innerHTML = '<div class="loading-state">Querying AI and generating PDFs...</div>';

        try {
            const response = await fetch('/api/run', { method: 'POST' });
            const data = await response.json();
            
            if (data.success) {
                renderMaterials(data.pdfs, data.researched);
            } else {
                materialsContainer.innerHTML = `<p class="empty-state text-error">Error: ${data.error}</p>`;
            }
        } catch (error) {
            console.error('Error generating reports:', error);
            materialsContainer.innerHTML = '<p class="empty-state text-error">Failed to generate reports.</p>';
        } finally {
            // Restore UI state
            runBtn.disabled = false;
            btnText.textContent = 'Generate Reports';
            loader.classList.add('hidden');
        }
    }

    function renderMaterials(pdfs, researched) {
        if (!pdfs || pdfs.length === 0) {
            materialsContainer.innerHTML = '<p class="empty-state">No materials were generated.</p>';
            return;
        }

        materialsContainer.innerHTML = pdfs.map(pdf => {
            const filename = pdf.split(/[\\/]/).pop();
            return `
            <div class="material-item">
                <div class="material-icon">
                    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                        <polyline points="14 2 14 8 20 8"></polyline>
                        <line x1="16" y1="13" x2="8" y2="13"></line>
                        <line x1="16" y1="17" x2="8" y2="17"></line>
                        <polyline points="10 9 9 9 8 9"></polyline>
                    </svg>
                </div>
                <div class="material-info">
                    <div class="material-title">${filename}</div>
                    <div class="item-subtitle">Successfully generated PDF</div>
                </div>
                <a href="/pdfs/${filename}" target="_blank" class="badge success" style="text-decoration: none; display: inline-block;">View PDF</a>
            </div>
            `;
        }).join('');
    }
});
