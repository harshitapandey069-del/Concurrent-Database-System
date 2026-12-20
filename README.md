
# Concurrent Database System with Process Management

## 1. Project Overview

The Concurrent Database System with Process Management is a Python-based application that combines Database Management System (DBMS) concepts with Operating System (OS) process management concepts.

The system manages banking transactions, maintains process execution records, demonstrates CPU scheduling algorithms, handles thread synchronization, and monitors process execution through a web-based dashboard.

## 2. Objectives

- To manage database transactions securely.
- To demonstrate concurrent process execution.
- To implement different CPU scheduling algorithms.
- To maintain process execution logs.
- To demonstrate deadlock detection.
- To implement thread synchronization.
- To monitor process status and execution time.

## 3. Technologies Used

- Python
- MySQL
- Flask
- HTML
- CSS
- JavaScript
- Multiprocessing
- Multithreading

## 4. Project Modules

### Database Management Module

- Database connectivity
- Deposit operations
- Withdrawal operations
- Fund transfers
- Transaction history
- Transaction status management

### Operating System Module

- Process creation and management
- FCFS Scheduling
- Round Robin Scheduling
- Priority Scheduling
- Shortest Job First (SJF)
- Shortest Remaining Time First (SRTF)
- Deadlock Detection
- Thread Synchronization
- Concurrent Execution
- Process Monitoring
- Process Error Handling
- Execution Time Calculation

### Web Dashboard Module

- Process statistics
- Process status monitoring
- Process status filtering
- Transaction history
- Execution logs
- Process execution time monitoring

## 5. Project Structure

```text
Concurrent_DB_System/
│
├── database/
│   ├── schema.sql
│   └── sample_data.sql
│
├── dbms_module/
│   ├── database.py
│   └── transactions.py
│
├── os_module/
│   ├── concurrent_execution.py
│   ├── deadlock_detection.py
│   ├── execution_logs.py
│   ├── process_database.py
│   ├── process_error_handler.py
│   ├── process_filter.py
│   ├── process_manager.py
│   ├── process_monitor.py
│   ├── process_priority.py
│   ├── process_statistics.py
│   ├── process_summary.py
│   ├── process_timing.py
│   ├── scheduled_execution.py
│   ├── scheduler.py
│   ├── sjf_scheduler.py
│   ├── srtf_scheduler.py
│   └── thread_synchronization.py
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   ├── dashboard.html
│   └── index.html
│
├── app.py
└── config.py
```

## 6. Database Tables

The project uses the following MySQL tables:

1. accounts
2. transactions
3. processes
4. execution_logs

## 7. Installation and Execution

### Step 1: Clone or Download the Project

Open the project folder in VS Code.

### Step 2: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install flask mysql-connector-python
```

### Step 5: Configure Database

Update the MySQL credentials in `config.py`.

### Step 6: Create Database

Execute the SQL files inside the database folder using MySQL Workbench.

### Step 7: Run Application

```bash
python app.py
```

### Step 8: Open Dashboard

Visit:

http://127.0.0.1:5000/dashboard

## 8. Expected Output

The application provides:

- A web-based dashboard.
- Live database-backed process statistics.
- Process execution records.
- Transaction history.
- Execution logs.
- Process status filtering.
- Execution time monitoring.

## 9. Future Scope

- User authentication and authorization.
- Advanced scheduling visualization.
- Real-time dashboard updates.
- Improved deadlock handling.
- Performance analytics.
- Cloud database integration.

## 10. Conclusion

This project demonstrates the integration of Database Management System and Operating System concepts using Python and MySQL.

It provides practical implementation of transaction management, process scheduling, synchronization, concurrent execution, and process monitoring through a web-based interface.
