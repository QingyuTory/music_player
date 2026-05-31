from zipfile import Path

import pygame
from tools import DBUtil

class MusicService:
    '''
    music service初始化

    '''

    def __init__(self):
        self.user = None

    def login(self, username:str, password:str) -> bool:
        '''
        登录
        :param username:用户名
        :param password:密码
        :return：登录成功True；登录失败False
        '''

        #编写sql
        sql = ('select id, name from t_user '
               'where name = %s and password = %s')     #其中where 后面的关键词与表头名一致

        #创建工具类
        db = DBUtil()
        user = db.query_one_dql(sql, (username, password))

        #判断user的值
        if user:
            #记录用户信息
            self.user = user
            return True
        else:
            print('login failed')
            return False

    def add_music(self, files:tuple[str]):
        '''
        增加音乐
        :param： files:   #音乐路径，默认字符串
        :return: 空置
        '''
        # 编写sql
        insert_music_sql = 'insert into t_music (title, path) values(%s,%s);'
        #遍历数据
        for f in files:
            print(f)
            #依据路径获取名称
            title = f[f.rfind('/')+1:f.rfind('-')]
            #创建工具
            db = DBUtil()
            #执行sql
            music_id = db.execute_dml_back_id(insert_music_sql,(title, f))
            #编写用户和音乐的关系
            insert_into_t_play_list_sql = 'insert into t_play_list (u_id,m_id) values (%s,%s);'
            #执行sql
            db.execute_dml(insert_into_t_play_list_sql, (self.user[0], music_id))

    def find_user_music(self) -> tuple[str]:
        #编写sql
        find_user_music_sql = ('select m.title '                        #查询内容
                               'from t_play_list p '                    #原始列表
                               'left join t_music m on p.m_id = m.id '  #关联列表和关联关系
                               'where p.u_id = %s;')
        #创建工具
        db = DBUtil()
        #执行sql
        m_list = db.query_all_dql(find_user_music_sql, (self.user[0]))
        #返回查询结果
        return m_list

    def play_music(self, music_name:str):
        '''
        播放音乐
        :param music_name:
        :return:
        '''
        #获取音乐路径
        play_music_sql = ('select m.path '
                          'from t_play_list p '
                          'left join t_music m on p.m_id = m.id '
                          'where u_id = %s and m.title = %s;')
        #执行sql
        db = DBUtil()
        path = db.query_one_dql(play_music_sql, (self.user[0], music_name))
        path_str = str(path)
        Path = path_str[path_str.find('(')+2:path_str.rfind(')')-2]
        #调用播放器
        # 初始化-加载音乐的混合器
        pygame.mixer.init()
        # 初始化—加载音乐
        pygame.mixer.music.load(Path)
        # 初始化-播放音乐
        pygame.mixer.music.play()

    def delete_music(self, music_name:str):
        #编写sql,查询id
        quey_sql = '''select m.id 
                      from t_play_list p left join t_music m on p.m_id = m.id 
                      where u_id = %s and m.title = %s;'''
        #执行sql
        get_id = DBUtil().query_one_dql(quey_sql, (self.user[0], music_name))
        #编写删除sql，删除音乐列表
        delete_music_sql = 'delete from t_music where m_id = %s'
        # 编写删除sql，删除播放列表
        delete_play_list_sql = 'delete from t_play_list where m_id = %s and u_id = %s'
        #执行sql
        db = DBUtil()
        # 执行sql，删除播放列表
        #db.execute_dml(delete_play_list_sql, (get_id[0], self.user[0]))
        # 执行sql，删除音乐列表
        db.execute_dml(delete_music_sql, (get_id[0]))



# if __name__ == '__main__':
#     ser = MusicService()
#     ser.login('tory','990126')

    '''
    可能出现的错误
    1. ModuleNotFoundError: No module named 'pymysql'
    解决方案: pip install pymysql
    2. AttributeError: 'DBUtil' object has no attribute 'query_one'. Did you mean: 'query_one'?
    解决方案: 拼写错误，一般意思就是我们函数名写的不对，修改正确即可
    3.TypeError: not enough arguments for format string
    解决方案：参数输入不对，检查调用函数的参数个数及其占位符
    '''





