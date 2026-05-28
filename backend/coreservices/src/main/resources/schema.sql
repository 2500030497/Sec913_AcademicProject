CREATE TABLE IF NOT EXISTS users (
    id BIGSERIAL PRIMARY KEY,
    fullname VARCHAR(255),
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role INT,
    status INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS tasks (
    id BIGSERIAL PRIMARY KEY,
    task VARCHAR(255) NOT NULL,
    task_desc TEXT,
    status INT DEFAULT 1,
    assigned_to BIGINT,
    due_date VARCHAR(20),
    due_hour INT,
    due_minute INT
);

ALTER TABLE tasks ADD COLUMN IF NOT EXISTS task_desc TEXT;
