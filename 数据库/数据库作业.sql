-- 练习作业
# 创建数据库，创建表
CREATE DATABASE sqlzy DEFAULT CHARACTER SET utf8;
use sqlzy;
drop table classes;
create table classes (claid int primary key auto_increment, clsname varchar(10));
create table student (sid int primary key auto_increment not null,sanme varchar(10), sgender varchar(5), sbrithday varchar(15), clsid int );
alter table student add constraint pk_cls foreign key (clsid) references classes(claid);
create table teacher (tid int primary key auto_increment not null, tname varchar(10));
create table course (cid int primary key auto_increment not null, cname varchar(10), tid int);
alter table course add constraint pk_tea foreign key (tid) references teacher(tid);
create table score (sid int primary key auto_increment not null, student_id int, course_id int, number varchar(10));
alter table score add constraint student_id foreign key (student_id) references student (sid);
alter table score add constraint coursed_id foreign key (course_id) references course (cid);

-- 6 添加查询数据
insert into student(sanme, sgender, sbrithday, clsid) values ("金毛狮王", "男", "1960-09-06", 1);
insert into student(sanme, sgender, sbrithday, clsid) values ("杨逍", "男", "1970-06-06", 2);
insert into student(sanme, sgender, sbrithday, clsid) values ("灭绝师太", "男", "2003-10-19", 3);

-- 7 修改灭绝师太
update  student set sgender = '女' where sanme = '灭绝师太';
update  student set sbrithday = '1970-02-02' where sanme = '灭绝师太';

-- 8 删除杨逍
delete from student where sanme = '杨逍';

-- 9 查询学生表
select * from student;

-- 10  求每个学生的名字，列别名为“姓名”
select sanme as '名字' from student;

-- 11 名字为张无忌的个人信息
select * from student where sanme = '张无忌';

-- 12 班级为3的所有学生的信息
select * from student where clsid = 3;

-- 13 查询每个学生对应的班级
select sanme,clsid from student;

-- 14 查询每个学生对应的课程和成绩
select st.sanme as name, co.cname, sc.number 
from student as st, course as co, score as sc 
where sc.student_id = st.sid and sc.course_id = co.cid; 

-- 15 查询"1"课程比"2"课程成绩高的学生的信息及课程分数
select
    st.sanme,
    sc1.number as score_1,
    sc2.number as score_2
from
    student st
join
-- 链接课程一
    score sc1 on st.sid = sc1.student_id and sc1.course_id = 1
join
-- 链接课程二
    score sc2 on st.sid = sc2.student_id and sc2.course_id = 2
where
    sc1.number > sc2.number;

-- 16 查询平均成绩大于等于60分的同学的学生编号和学生姓名和平均成绩
SELECT
    st.sid,
    st.sanme,
    (COALESCE(sc1.number, 0) + COALESCE(sc2.number, 0)) / 2 AS average_score
FROM
    student st
JOIN
    -- 链接课程一
    score sc1 on st.sid = sc1.student_id and sc1.course_id = 1
JOIN
    -- 链接课程二
    score sc2 on st.sid = sc2.student_id and sc2.course_id = 2
WHERE
    (COALESCE(sc1.number, 0) + COALESCE(sc2.number, 0)) / 2 >= 60;

-- 17 查询平均成绩小于60分的同学的学生编号和学生姓名和平均成绩
SELECT
    st.sid,
    st.sanme,
    (COALESCE(sc1.number, 0) + COALESCE(sc2.number, 0)) / 2 AS average_score
FROM
    student st
JOIN
    -- 链接课程一
    score sc1 on st.sid = sc1.student_id and sc1.course_id = 1
JOIN
    -- 链接课程二
    score sc2 on st.sid = sc2.student_id and sc2.course_id = 2
WHERE
    (COALESCE(sc1.number, 0) + COALESCE(sc2.number, 0)) / 2 >= 60;

-- 18 查询"张"姓学生的数量
SELECT
    st.sanme,
    COUNT(st.sanme) AS name_count
FROM
    student st
WHERE
    st.sanme LIKE '张%'
GROUP BY    
    st.sanme;

-- 19 查询没学过"admin"老师授课的同学的信息
SELECT
    st.*
FROM
    student st
JOIN
    score sc on st.sid = sc.student_id 
JOIN
    teacher te ON sc.course_id = te.tid
WHERE
    te.tid <> 3;

-- 20 查询学过“1”并且也学过编号“2”课程的同学的学号、姓名；
SELECT
    st.sid,
    st.sanme
FROM
    student st
WHERE EXISTS
    (SELECT * FROM score sc1 WHERE st.sid = sc1.student_id AND sc1.course_id = 1)
AND EXISTS
    (SELECT * FROM score sc2 WHERE st.sid = sc2.student_id AND sc2.course_id = 2);

-- 21 查询“Java”课程比“前端”课程成绩高的所有学生的学号
SELECT
    st.sid
FROM
    student st
JOIN
    score sc1 ON sc1.student_id = st.sid AND sc1.course_id = 1
JOIN
    score sc2 ON sc2.student_id = st.sid AND sc2.course_id = 3
WHERE
    sc1.number > sc2.number;

-- 22 查询有课程成绩小于60分的同学的学号、姓名
SELECT
    st.sid,
    st.sanme
FROM
    student st
JOIN
    score sc ON st.sid = sc.student_id
WHERE
    sc.number < 60;

-- 23 查询所有同学的学号、姓名、选课数、总成绩；
SELECT
    sc.student_id,
    st.sanme,
    COUNT(sc.course_id) AS number_course,
    SUM(sc.number) AS total_number
FROM
    student st
JOIN
    score sc ON st.sid = sc.student_id
GROUP BY
    sc.student_id, st.sanme;

-- 24 查询至少学过学号为“1”同学所学课程中任意一门课的其他同学学号和姓名；
SELECT
    st.sid,
    st.sanme as name
FROM
    student st
JOIN
    score sc ON st.sid = sc.student_id
JOIN
    course co ON sc.course_id = co.tid AND sc.course_id = 1
WHERE
    st.sid <> 1;

-- 25 查询男生、女生的人数；
SELECT
    (SELECT COUNT(st.sgender = '男') FROM student st WHERE st.sgender = '男') AS number_boy,
    (SELECT COUNT(st.sgender = '女') FROM student st WHERE st.sgender = '女') AS number_girl;