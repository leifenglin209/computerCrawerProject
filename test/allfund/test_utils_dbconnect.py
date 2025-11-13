import time
import unittest

from utils.dbconnect import DBConnect


class TestDBConnect(unittest.TestCase):
    def test_dbconnect(self):
        conn =None
        try:
            print("\n====================================测试数据库连接功能开始===============================================")
            # 连接数据库
            dbcon=DBConnect()
            conn=dbcon.connectDatabase()
            # 查看数据库对象是否为空
            self.assertIsNotNone(conn,"查看数据库对象是不应该为None！")

            # 执行简单查询验证连接
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            result = cursor.fetchone()

            # 验证查询结果
            self.assertEqual(result[0], 1, "简单查询应返回 1")
            print("数据库连接成功！")
            time.sleep(0.2)

        except Exception as e:
            print(f"数据库连接失败：{e.args}")
            time.sleep(0.2)

        finally:
            # 确保关闭连接
            if conn is not None:
                conn.close()

# if __name__ == '__main__':
#     unittest.main()
