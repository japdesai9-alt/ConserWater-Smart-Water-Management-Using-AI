CREATE DATABASE conserwater;

USE conserwater;

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    temperature FLOAT,
    humidity FLOAT,
    soil_moisture FLOAT,
    water_required FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
