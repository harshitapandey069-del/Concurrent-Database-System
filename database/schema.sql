USE concurrent_db_system;

CREATE TABLE accounts (
    account_id INT PRIMARY KEY AUTO_INCREMENT,
    holder_name VARCHAR(100) NOT NULL,
    balance DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    CHECK (balance >= 0)
);

CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    account_id INT NOT NULL,
    target_account_id INT,
    amount DECIMAL(12,2) NOT NULL,
    transaction_type ENUM('DEPOSIT', 'WITHDRAW', 'TRANSFER') NOT NULL,
    status ENUM('PENDING', 'SUCCESS', 'FAILED') DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (account_id) REFERENCES accounts(account_id),
    FOREIGN KEY (target_account_id) REFERENCES accounts(account_id),
    CHECK (amount > 0)
);

CREATE TABLE processes (
    process_id INT PRIMARY KEY AUTO_INCREMENT,
    transaction_id INT NOT NULL,
    process_status ENUM(
        'READY',
        'RUNNING',
        'WAITING',
        'COMPLETED',
        'FAILED'
    ) DEFAULT 'READY',
    arrival_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    start_time TIMESTAMP NULL,
    completion_time TIMESTAMP NULL,

    FOREIGN KEY (transaction_id)
    REFERENCES transactions(transaction_id)
);

CREATE TABLE execution_logs (
    log_id INT PRIMARY KEY AUTO_INCREMENT,
    process_id INT NOT NULL,
    message VARCHAR(255) NOT NULL,
    log_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (process_id)
    REFERENCES processes(process_id)
);