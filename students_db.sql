create database students_db;
use students_db;
create table student(student_id int primary key auto_increment,name varchar(100) not null,course varchar(100),mark int not null);
desc student;