// File upload handling and DOM manipulation

const fileInput = document.getElementById('fileInput');
const fileName = document.getElementById('fileName');
const uploadForm = document.getElementById('uploadForm');
const uploadStatus = document.getElementById('uploadStatus');
const uploadProgress = document.getElementById('uploadProgress');
const progressFill = document.getElementById('progressFill');
const refreshBtn = document.getElementById('refreshBtn');
const clearBtn = document.getElementById('clearBtn');
const tableBody = document.getElementById('tableBody');
const tableContainer = document.getElementById('tableContainer');
const recordCount = document.getElementById('recordCount');

// ===== File Input Handling =====
if (fileInput) {
    fileInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            fileName.textContent = file.name;
        }
    });
}

// ===== Drag and Drop =====
const fileLabel = document.querySelector('.file-label');
if (fileLabel) {
    fileLabel.addEventListener('dragover', (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileLabel.style.borderColor = 'var(--secondary-color)';
        fileLabel.style.backgroundColor = 'rgba(59, 130, 246, 0.1)';
    });

    fileLabel.addEventListener('dragleave', (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileLabel.style.borderColor = 'var(--border-color)';
        fileLabel.style.backgroundColor = 'var(--light-bg)';
    });

    fileLabel.addEventListener('drop', (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileLabel.style.borderColor = 'var(--border-color)';
        fileLabel.style.backgroundColor = 'var(--light-bg)';

        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInput.files = files;
            fileName.textContent = files[0].name;
            
            // Trigger change event
            const event = new Event('change', { bubbles: true });
            fileInput.dispatchEvent(event);
        }
    });
}

// ===== Upload Form Submission =====
if (uploadForm) {
    uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const file = fileInput.files[0];
        if (!file) {
            showStatus('Please select a file', 'error');
            return;
        }

        // Validate file type
        const validExtensions = ['csv', 'xlsx', 'xls'];
        const fileExtension = file.name.split('.').pop().toLowerCase();
        if (!validExtensions.includes(fileExtension)) {
            showStatus('Invalid file type. Please upload CSV or Excel file.', 'error');
            return;
        }

        // Validate file size (16MB)
        const maxSize = 16 * 1024 * 1024;
        if (file.size > maxSize) {
            showStatus('File size exceeds 16MB limit.', 'error');
            return;
        }

        const formData = new FormData(uploadForm);

        try {
            showStatus('Uploading...', 'info');
            uploadProgress.classList.remove('hidden');
            progressFill.style.width = '0%';

            // Simulate progress
            let progress = 0;
            const progressInterval = setInterval(() => {
                if (progress < 90) {
                    progress += Math.random() * 30;
                    progressFill.style.width = Math.min(progress, 90) + '%';
                }
            }, 100);

            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            clearInterval(progressInterval);
            progressFill.style.width = '100%';

            const data = await response.json();

            if (data.success) {
                showStatus(`✅ ${data.message} (${data.inserted} records inserted)`, 'success');
                fileInput.value = '';
                fileName.textContent = 'Choose file or drag here...';
                
                // Update table
                if (data.data) {
                    updateTable(data.data, data.columns);
                    updateRecordCount(data.total_records);
                }
            } else {
                showStatus(`❌ ${data.message}`, 'error');
            }

            // Hide progress bar after 2 seconds
            setTimeout(() => {
                uploadProgress.classList.add('hidden');
            }, 2000);
        } catch (error) {
            showStatus(`❌ Error: ${error.message}`, 'error');
            uploadProgress.classList.add('hidden');
        }
    });
}

// ===== Refresh Button =====
if (refreshBtn) {
    refreshBtn.addEventListener('click', async () => {
        try {
            refreshBtn.disabled = true;
            refreshBtn.textContent = '⏳ Refreshing...';
            
            const response = await fetch(`/get_data/${tableName}`);
            const data = await response.json();

            if (data.success) {
                updateTable(data.data, data.columns);
                updateRecordCount(data.total_records);
                showStatus('✅ Data refreshed', 'success');
            } else {
                showStatus(`❌ ${data.message}`, 'error');
            }
        } catch (error) {
            showStatus(`❌ Error: ${error.message}`, 'error');
        } finally {
            refreshBtn.disabled = false;
            refreshBtn.textContent = '🔄 Refresh';
        }
    });
}

// ===== Clear Table Button =====
if (clearBtn) {
    clearBtn.addEventListener('click', async () => {
        if (!confirm(`Are you sure you want to delete all records from ${networkName} table? This action cannot be undone.`)) {
            return;
        }

        try {
            clearBtn.disabled = true;
            clearBtn.textContent = '⏳ Clearing...';

            const response = await fetch(`/clear_table/${tableName}`, {
                method: 'POST'
            });

            const data = await response.json();

            if (data.success) {
                showStatus(`✅ ${data.message}`, 'success');
                tableContainer.innerHTML = `<div class="empty-state"><p>📭 No records yet. Upload a file to get started!</p></div>`;
                updateRecordCount(0);
            } else {
                showStatus(`❌ ${data.message}`, 'error');
            }
        } catch (error) {
            showStatus(`❌ Error: ${error.message}`, 'error');
        } finally {
            clearBtn.disabled = false;
            clearBtn.textContent = '🗑️ Clear All';
        }
    });
}

// ===== Helper Functions =====

/**
 * Display upload status message
 */
function showStatus(message, type) {
    uploadStatus.textContent = message;
    uploadStatus.className = `upload-status ${type}`;
    uploadStatus.classList.remove('hidden');

    // Auto-hide after 5 seconds
    if (type !== 'info') {
        setTimeout(() => {
            uploadStatus.classList.add('hidden');
        }, 5000);
    }
}

/**
 * Update table with new data
 */
function updateTable(data, columns) {
    console.log('updateTable called with', data.length, 'records and', columns.length, 'columns');
    
    if (!tableContainer) {
        console.error('tableContainer not found!');
        return;
    }

    if (!data || data.length === 0) {
        tableContainer.innerHTML = `<div class="empty-state"><p>📭 No records yet. Upload a file to get started!</p></div>`;
        return;
    }

    // Always create a fresh table
    const table = document.createElement('table');
    table.className = 'data-table';
    
    // Create header
    const thead = document.createElement('thead');
    const headerRow = document.createElement('tr');
    columns.forEach(col => {
        const th = document.createElement('th');
        th.textContent = col;
        headerRow.appendChild(th);
    });
    thead.appendChild(headerRow);
    table.appendChild(thead);

    // Create body with data
    const tbody = document.createElement('tbody');
    tbody.id = 'tableBody';
    
    data.forEach((row, index) => {
        const tr = document.createElement('tr');
        columns.forEach(col => {
            const td = document.createElement('td');
            const value = row[col];
            td.textContent = value !== null && value !== undefined ? value : '-';
            tr.appendChild(td);
        });
        tbody.appendChild(tr);
    });
    
    table.appendChild(tbody);

    // Replace container content
    tableContainer.innerHTML = '';
    tableContainer.appendChild(table);
    
    console.log('Table updated with', data.length, 'rows');
}

/**
 * Update record count display
 */
function updateRecordCount(count) {
    if (recordCount) {
        recordCount.textContent = count;
    }
}

// ===== Auto-refresh every 30 seconds =====
if (refreshBtn) {
    setInterval(() => {
        // Uncomment the line below to enable auto-refresh
        // refreshBtn.click();
    }, 30000);
}

// ===== Format timestamp display =====
function formatTimestamp(timestamp) {
    if (!timestamp) return '-';
    const date = new Date(timestamp);
    return date.toLocaleString();
}

// ===== Initialize on page load =====
document.addEventListener('DOMContentLoaded', () => {
    console.log('CDR Management System loaded');
    console.log('Current network:', tableName);
});
