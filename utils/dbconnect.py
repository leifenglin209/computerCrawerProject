import pymysql
from config.config import DATABASE

# 此类操作数据库
class DBConnect():
    # 这个类用于连接数据库、插入数据、查询数据
    def __init__(self):  # 这是一个构造方法，用于初始化类的属性
        # 读取配置文件
        self.host = DATABASE['host']
        self.port = DATABASE['port']
        self.user = DATABASE['user']
        self.passwd = DATABASE['password']
        self.db = DATABASE['db']

    # 连接到具体的数据库
    def connectDatabase(self):
        conn = pymysql.connect(host=self.host,
                               port=self.port,
                               user=self.user,
                               passwd=self.passwd,
                               db=self.db,
                               charset='utf8')
        return conn

    # 插入数据
    def insert(self, sql, *params):
        conn = self.connectDatabase()
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
        cur.close()
        conn.close()

    # 查询数据
    def select(self, sql):
        conn = self.connectDatabase()
        cur = conn.cursor()
        try:
            # 执行SQL语句
            cur.execute(sql)
            conn.commit()
            # 获取所有记录列表
            results = cur.fetchall()
            return results
        except:
            print("Error: unable to fetch data")
        cur.close()
        conn.close()
