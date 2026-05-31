create database if not exists music_db
    default character set utf8mb4
    default collate utf8mb4_general_ci;

use music_db;

#创建用户表
create table t_user(
    id int primary key  auto_increment,
    name varchar(32) unique,
    password varchar(32));

#创建歌曲表
create table t_music(
    id int primary key auto_increment,
    title varchar(32),
    signer varchar(32),
    path varchar(512)   #播放路径
);

#创建播放列表
create table t_play_list(
    id int primary key auto_increment,
    u_id int not null,   #谁的播放列表,关联用户表
    m_id int not null,   #关联音乐列表
    #添加外键，不同表之间的相互联系
    foreign key (u_id) references t_user (id),
    foreign key (m_id) references t_music (id),
    unique key (u_id, m_id)
);