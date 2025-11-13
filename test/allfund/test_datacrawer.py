import time
import unittest
from computerdatacrawer.datacrawer import driver_func,analysis_data,insert_to_db
class TestDataCrawler(unittest.TestCase):
    def test_driver_func(self):
        print("\n====================================测试创建浏览器对象功能开始===============================================")
        driver=None
        try:
            driver=driver_func()
            driver.get("https://www.baidu.com")
            time.sleep(1)
            self.assertIsNotNone(driver,"浏览器对象不应该为None！")
            print("浏览器对象创建成功！")
        except Exception as e:
            print(f"浏览器对象为空：{e.args}")
            time.sleep(0.2)
        finally:
            driver.quit()

    def test_analysis_data(self):
        print("\n====================================测试解析文本数据功能开始===============================================")
        # 测试1，输入page_html为空字符，查看返回结果,返回空列表
        return_results1=analysis_data('')
        print("返回空字符，无内容匹配的情况：\n",return_results1)
        time.sleep(0.2)

        # 测试2，输入文本查看返回有数据的列表
        with open('D:\\pythonfile\\computerCrawerProject\\test\\allfund\\page_html.txt','r',encoding='utf-8') as file:
            page_html=file.read()
        return_results2=analysis_data(page_html)
        print("返回一个html文本，有内容匹配的情况：\n",return_results2)
        time.sleep(0.2)

    def test_insert_to_db(self):
        print("\n====================================测试插入数据到数据库功能开始===============================================")
        # 测试1，插入空列表[]
        print("测试1，插入空列表[]：")
        insert_to_db([],1)

        # 测试2，插入数据库已有列表
        print("\n测试2，插入数据库已有列表：")
        insert_to_db([['899996803681', '【政府补贴20%】华硕无畏Pro16/14 2025 酷睿Ultra5第二代长续航高性能AI商务办公轻薄笔记本电脑新品首发', '英特尔 酷睿 Ultra5 225H', 'Intel Arc Graphics', '16英寸', 4999, '900+人付款', '上海', 'asus华硕官方旗舰店', '//detail.tmall.com/item.htm?id=899996803681&amp;ns=1&amp;detail_redpacket_pop=true&amp;query=笔记本电脑&amp;xxc=ad_ztc&amp;mi_id=yzQYCph1HXGHcl7xCDyb14mjRgL2TA8X0HQUwk7tjmCIrej_0sb1_4HR_5IYj0iJg_2szWCVgcGO6hKuo-157R0I_sFMrryUShCnoWoeCqI&amp;skuId=5934859070210&amp;priceTId=214783cd17538693177178154e1cb7&amp;utparam=%7B%22aplus_abtest%22%3A%228cb3a49890bf059a91670fc28064c6b6%22%7D&amp;spm=a21n57.1.item.1']],1)

        # 测试3，插入不符合数据库字段要求的数据
        print("\n测试3，插入不符合数据库字段要求的数据：")
        insert_to_db([['11111111111111111111111111111111111','','','','','','','','','']],'')
        time.sleep(0.2)
