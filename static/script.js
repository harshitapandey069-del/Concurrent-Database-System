
// ==========================================
// 1. PROCESS STATISTICS
// ==========================================

async function loadStatistics() {
    try {
        const response = await fetch("/api/statistics");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to load statistics");
        }

        let total = 0;
        const counts = {};

        data.forEach(item => {
            counts[item.process_status] = item.total;
            total += item.total;
        });

        document.getElementById("total-processes").textContent = total;
        document.getElementById("running-processes").textContent = counts.RUNNING || 0;
        document.getElementById("completed-processes").textContent = counts.COMPLETED || 0;
        document.getElementById("failed-processes").textContent = counts.FAILED || 0;

    } catch (error) {
        console.error("Statistics Error:", error);
    }
}


// ==========================================
// 2. PROCESS MANAGEMENT
// ==========================================

async function loadProcesses(status = "ALL") {
    try {
        let url = "/api/processes";

        if (status !== "ALL") {
            url = `/api/processes/filter/${encodeURIComponent(status)}`;
        }

        const response = await fetch(url);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to load processes");
        }

        const table = document.getElementById("process-table");
        table.innerHTML = "";

        if (data.length === 0) {
            table.innerHTML = `
                <tr><td colspan="6">No processes found.</td></tr>
            `;
            return;
        }

        data.forEach(process => {
            const row = document.createElement("tr");

            const values = [
                process.process_id,
                process.transaction_id ?? "N/A",
                process.process_status,
                process.arrival_time,
                process.start_time,
                process.completion_time
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "N/A";
                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        console.error("Process Error:", error);
    }
}


// ==========================================
// 3. EXECUTION LOGS
// ==========================================

async function loadLogs() {
    try {
        const response = await fetch("/api/logs");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to load logs");
        }

        const table = document.getElementById("logs-table");
        table.innerHTML = "";

        if (data.length === 0) {
            table.innerHTML = `
                <tr><td colspan="4">No execution logs found.</td></tr>
            `;
            return;
        }

        data.forEach(log => {
            const row = document.createElement("tr");

            [
                log.log_id,
                log.process_id,
                log.message,
                log.log_time
            ].forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "N/A";
                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        console.error("Logs Error:", error);
    }
}


// ==========================================
// 4. TRANSACTION HISTORY
// ==========================================

async function loadTransactions() {
    try {
        const response = await fetch("/api/transactions");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to load transactions");
        }

        const table = document.getElementById("transactions-table");
        table.innerHTML = "";

        if (data.length === 0) {
            table.innerHTML = `
                <tr><td colspan="7">No transactions found.</td></tr>
            `;
            return;
        }

        data.forEach(transaction => {
            const row = document.createElement("tr");

            const values = [
                transaction.transaction_id,
                transaction.account_id,
                transaction.target_account_id ?? "-",
                transaction.amount,
                transaction.transaction_type,
                transaction.status,
                transaction.created_at
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "-";
                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        console.error("Transaction Error:", error);
    }
}


// ==========================================
// 5. PROCESS EXECUTION TIME
// ==========================================

async function loadProcessTiming() {
    try {
        const response = await fetch("/api/process-timing");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to load process timing");
        }

        const table = document.getElementById("timing-table");
        table.innerHTML = "";

        if (data.length === 0) {
            table.innerHTML = `
                <tr><td colspan="4">No execution timing records found.</td></tr>
            `;
            return;
        }

        data.forEach(process => {
            const row = document.createElement("tr");

            const values = [
                process.process_id,
                process.start_time,
                process.completion_time,
                process.execution_time
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "N/A";
                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        console.error("Process Timing Error:", error);
    }
}


// ==========================================
// 6. COMPLETE DASHBOARD
// ==========================================

async function loadDashboard() {
    await Promise.all([
        loadStatistics(),
        loadProcesses(),
        loadLogs(),
        loadTransactions(),
        loadProcessTiming()
    ]);
}


// ==========================================
// 7. PROCESS STATUS FILTER
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    const statusFilter = document.getElementById("status-filter");

    if (statusFilter) {
        statusFilter.addEventListener("change", function () {
            loadProcesses(this.value);
        });
    }

    loadDashboard();

});
