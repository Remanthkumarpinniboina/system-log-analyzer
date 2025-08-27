
CREATE DATABASE IF NOT EXISTS logs_db;
USE logs_db;

CREATE TABLE IF NOT EXISTS system_logs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  cpu FLOAT,
  memory FLOAT,
  message VARCHAR(255),
  timestamp DATETIME
);
