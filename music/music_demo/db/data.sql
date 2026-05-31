#增加用户信息

use music_db;

insert into t_user values (0, 'tory', '990126');

#获取用户播放列表
select m.id
from t_play_list p
    left join t_music m on p.m_id = m.id
where p.u_id = 1;

#根据名称获取信息
select path from t_music  where title = '稻香';

#获取音乐播放列表
select m.path from t_play_list p left join t_music m on p.m_id = m.id where u_id = 1 and m.title = '稻香';

#获取id
select m.id from t_play_list p left join t_music m on p.m_id = m.id where u_id = 1 and m.title = ;

#
