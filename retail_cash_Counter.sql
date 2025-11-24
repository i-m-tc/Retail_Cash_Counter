create database retail_cash_counter;
use retail_cash_counter;
show tables;
create table employee(
user_id varchar(30) not null primary key,
full_name varchar(50) not null,
mob_no bigint not null unique,
designation varchar(40) not null,
p_word varchar(40) not null
);
show tables;
select * from employee;
truncate employee;
drop table manager;
select * from employee where user_id=(select user_id from employee where designation="manager");
select * from employee where user_id='tanmoy1' and designation='manager';