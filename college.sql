CREATE DATABASE MASTERS

USE MASTERS;
           CREATE TABLE students (
                id INT IDENTITY(1,1) PRIMARY KEY,
                roll_no NVARCHAR(50) UNIQUE NOT NULL,
                name NVARCHAR(100) NOT NULL,
                department NVARCHAR(100) NOT NULL,
                year INT
            );

INSERT INTO students(roll_no,name,department,year) 
VALUES(123,'shamini','cse',2);

select * from students

drop table student