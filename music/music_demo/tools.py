import pymysql


class DBUtil:

    config = {'host': 'localhost', 'port':3306,
              'user': 'root', 'password': 'root',
              'database': 'music_db', 'charset': 'utf8'}

    def __init__(self):

        #获取链接、游标
        self.con = pymysql.connect(**DBUtil.config)
        self.cur = self.con.cursor()

    def close(self):
        '''
        关闭链接与游标
        '''
        if self.cur:
            self.cur.close()
        if self.con:
            self.con.close()


    def execute_dml(self, sql, *args):
        '''
        DML语句
        '''
        try:
            #执行sql
            self.cur.execute(sql, *args)
            #提交事务
            self.con.commit()
        except pymysql.Error as e:
            print(e)
            if self.con:
                self.con.rollback()


    def execute_dml_back_id(self, sql, *args):
        '''
        DML语句
        '''
        try:
            #执行sql
            self.cur.execute(sql, *args)
            #获取添加的id
            id = self.con.insert_id()
            #提交事务
            self.con.commit()
            #返回id
            return id
        except pymysql.Error as e:
            print(e)
            if self.con:
                self.con.rollback()


    def query_one_dql(self, sql, *args):
        '''
        获取一条数据
        '''
        try:
            #执行sql
            self.cur.execute(sql, *args)
            #提交事务
            rs = self.cur.fetchone()
            return rs
        except pymysql.Error as e:
            if self.con:
                self.con.rollback()

    def query_many_dql(self, sql, *args):
        '''
        获取多条数据
        '''
        try:
            #执行sql
            self.cur.execute(sql, *args)
            #获取数据
            rs = self.cur.fetchmany(*args)
            return rs
        except pymysql.Error as e:
            if self.con:
                self.con.rollback()


    def query_all_dql(self, sql, *args):
        '''
        获取所有数据
        '''
        try:
            #执行sql
            self.cur.execute(sql, *args)
            #获取数据
            rs = self.cur.fetchall()
            return rs
        except pymysql.Error as e:
            if self.con:
                self.con.rollback()
