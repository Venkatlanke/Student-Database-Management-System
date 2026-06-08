CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students (
    student_id INT PRIMARY KEY,
    name VARCHAR(100),
    branch VARCHAR(50),
    year INT,
    cgpa DECIMAL(3,2)
);

SHOW TABLES;

DESC students;