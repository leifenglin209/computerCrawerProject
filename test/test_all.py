import unittest

from test.allfund.test_datacrawer import TestDataCrawler
from test.allfund.test_utils_dbconnect import TestDBConnect


class TestSuite(unittest.TestSuite):
    def suite(self):
        # 创建测试用例对象
        suite =unittest.TestSuite()
        # 添加测试用例到测试套件
        suite.addTest(TestDBConnect())
        suite.addTest(TestDataCrawler())
        # 运行测试套件
        self.run(suite)


if __name__ == '__main__':
    unittest.main()