import re
import sys

from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

from config.config import TAOBAO_LOGIN_INFO,HTML_PAGE,INPUT_SHOP,SQL,FIND_ELEMENTS,ROOT
import random
import time
from utils.dbconnect import DBConnect

#记录数据插入失败的条数
data_insert_fail=0
# 记录爬取数据的总条数
shop_sum=0


def driver_func():
    #保持浏览器打开状态
    chrome_options=Options()
    # 基础反检测
    chrome_options.add_experimental_option("detach", True)
    # 添加完整请求头（关键！）
    chrome_options.add_argument("--lang=zh-CN")
    chrome_options.add_argument("--sec-ch-ua-platform=Windows")
    chrome_options.add_argument("--sec-ch-ua=\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"")
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.0.0 Safari/537.36")

    # 用于禁用Chrome浏览器检测自动化工具（如Selenium） 的参数，它的核心作用是让Selenium控制的浏览器更像普通用户的操作，避免被网站识别为爬虫或自动化脚本。
    # 禁用Blink 引擎的自动化控制特性，避免被检测为自动化工具
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    # 禁用自动化特征明显的参数
    # 禁用内置的 PPAPI Flash 插件
    chrome_options.add_argument("--disable-bundled-ppapi-flash")
    #禁用所有浏览器扩展
    chrome_options.add_argument("--disable-extensions")
    #禁用 Chrome 的默认应用程序
    chrome_options.add_argument("--disable-default-apps")
    #1.创建浏览器
    chrome_driver=webdriver.Chrome(service=Service(f"{ROOT}/computerdatacrawer/chromedriver.exe"),options=chrome_options)
    #更改浏览器属性，使其绕过检测
    chrome_driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {"source":"""Object.defineProperty(navigator,'webdriver',{get:()=>false})"""})
    return chrome_driver

#3.登录淘宝
def login_taobao(driver_wait):
    try:
        time.sleep(random.uniform(2,3))
        #点击登录按钮
        login_button=driver_wait.until(ec.element_to_be_clickable((By.XPATH,FIND_ELEMENTS['login_button'])))
        login_button.click()
        # 输入淘宝账号
        tao_username=driver_wait.until(ec.element_to_be_clickable((By.XPATH,FIND_ELEMENTS['tao_username'])))
        tao_username.send_keys(TAOBAO_LOGIN_INFO["taobao_username"])
        time.sleep(random.uniform(4,5))
        # 输入淘宝密码
        tao_password=driver_wait.until(ec.element_to_be_clickable((By.XPATH,FIND_ELEMENTS['tao_password'])))
        tao_password.send_keys(TAOBAO_LOGIN_INFO['taobao_password'])
        time.sleep(random.uniform(4,5))
        # 点击确定按钮
        confirm_button=driver_wait.until(ec.element_to_be_clickable((By.XPATH,FIND_ELEMENTS['confirm_button'])))
        confirm_button.click()
        time.sleep(random.uniform(4,5))
    except TimeoutException:
        print(f"login_taobao->淘宝首页加载失败或登录按钮被弹窗遮挡或HTML网页样式已改变，请检测登录功能相关代码并重新运行程序！")
        sys.exit()

#在淘宝首页搜索要查看的商品
def input_shop(driver_wait):
    try:
        # 在搜索框输入要爬取的哪一类型的商品数据
        input_shop_type=driver_wait.until(ec.element_to_be_clickable((By.XPATH,FIND_ELEMENTS['input_shop_type'])))
        input_shop_type.send_keys(INPUT_SHOP)
        # 等待3-5s
        time.sleep(random.uniform(4,5))
        # 定位到搜索按钮
        search_button=driver_wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR,FIND_ELEMENTS['search_button'])))
        search_button.click()
        # 等待3-5s
        time.sleep(random.uniform(4,5))
    except TimeoutException:
        print(f"input_shop->淘宝首页加载失败或有弹窗遮挡搜索框和搜索按钮或HTML网页属性样式已改变，请从新运行程序！")
        sys.exit()

# 分段滚动到元素位置,先定位到浏览器窗口
def scroll_down(chrome_driver):
    time.sleep(random.uniform(5, 7))
    for i in range(5):
        chrome_driver.execute_script(f"window.scrollBy(0, {735 + i * random.uniform(15,25)});")
        time.sleep(random.uniform(3,5))
        # uniform产生随机浮点数
    time.sleep(random.uniform(6, 8))

#翻页功能，通过输入页数和点击确定按钮翻页
def page_turn(driver_wait,page_count):
    try:
        time.sleep(random.uniform(4,5))
        # 等待输入框可见
        input_box = driver_wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, FIND_ELEMENTS['input_box'])))
        input_box.send_keys(page_count)
        # 等待3-5s
        time.sleep(random.uniform(4,5))
        # 点击确定按钮
        confirm_button=driver_wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR,FIND_ELEMENTS['turn_page_confirm_button'])))
        confirm_button.click()
        print(f"-------已翻至第 {page_count} 页--------")
        time.sleep(random.uniform(4,5))
    except TimeoutException:
        print(f"page_turn->翻页至第 {page_count} 页未完成，时间超过 180s， 页面未加载成功或HTML网页属性样式已改变！终止程序，下次采取数据从 {page_count} 页开始。")
        sys.exit()

# 预编译正则表达式，并将其封装到列表当中——方式2
def re_complies():
    # 定义列表编译好的正则表达式存入列表当中
    re_comp=re.compile(r'doubleCardWrapperAdapt--.*?href="(?P<shop_detail>.*?)"'
                       r'.*?id="item_id_(?P<shop_id>.*?)"'
                       r'.*?descWrapper--.*?title="(?P<shop_title>.*?)"'
                       r'.*?class="structuredWrapper--.*?class="abstractWrapper--.*?class="text--.*?">(?P<shop_cpu>.*?)</span>'
                       r'.*?class="text--.*?">(?P<shop_nvidia>.*?)</span>'
                       r'.*?class="text--.*?">(?P<shop_size>.*?)</span>'
                       r'.*?class="priceInt--.*?">(?P<shop_price>.*?)</div>'
                       r'.*?class="realSales--.*?">(?P<shop_sales>.*?)</span>'
                       r'.*?class="procity--.*?"><span>(?P<shop_location>.*?)</span>'
                       r'.*?class="shopTextWrapper--.*?class="shopNameText--.*?">(?P<store_name>.*?)</span>',re.S)
    return re_comp

# 获取预编译的正则表达式
re_complies=re_complies()

# 解析数据
def analysis_data(html_text):
    # 定义一个列表用于存储提取的数据
    store_data_list = []
    # 提取商品详情链接#商品标题# 提取价格# 笔记本电脑销量# CPU品牌# 显卡类型# 地点# 电脑大小# 店铺名称
    results=re_complies.finditer(html_text)
    for result in results:
        shop_detail=result.group("shop_detail")
        shop_id=result.group("shop_id")
        shop_title=result.group("shop_title")
        shop_cpu=result.group("shop_cpu")
        shop_nvidia=result.group("shop_nvidia")
        shop_size=result.group("shop_size")
        try:
            shop_price=int(result.group("shop_price"))
        except:
            print(f"analysis_data->{shop_title}的价格{result.group("shop_price")}类型转换异常")
            continue
        shop_sales=result.group("shop_sales")
        shop_location=result.group("shop_location")
        store_name=result.group("store_name")
        # 将提取到的数据添加到列表store_data_list中
        store_data_list.append([shop_id,shop_title,shop_cpu,shop_nvidia,shop_size,shop_price,shop_sales,shop_location,store_name,shop_detail])
    return store_data_list

def insert_to_db(data_list,page_count):
    global shop_sum,data_insert_fail
    # 记录每页爬取数据的条数，每一页从0开始
    page_shop_num = 0
    if len(data_list)!=0:
        for list_element in range(len(data_list)):
            sql=SQL['insert_data_sql']
            params=tuple(data_list[list_element])
            try:
                dbcon.insert(sql,*params)
                page_shop_num+=1
                shop_sum+=1
                print("----- 插入:", page_shop_num, "条------")
            except:
                data_insert_fail+=1
                print(f"insert_to_db->商品id [{data_list[list_element][0]}] 重复或某一字段不符合数据表要求，未插入！")
        print("----- 共插入:", shop_sum, "条------")
    else:
        print(f"insert_to_db->第 {page_count} 页未采集到数据，可能是页面未加载或反爬虫机制，建议立即终止函数")
        return


# 统计每一页有多少个商品
def page_shop_count(chrome_driver,page_count):
    try:
        shop_list=chrome_driver.find_elements(By.CSS_SELECTOR,FIND_ELEMENTS['shop_num'])
        shop_count=len(shop_list)
        print(f"本页将解析{shop_count}个商品")
        return shop_count
    except NoSuchElementException:
        print(f"page_shop_count->第{page_count}页页面未加载完成或class值已改变！")
        sys.exit()

# 查询当前页码
def current_page_count(driver_wait):
    try:
        current_page=driver_wait.until(ec.element_to_be_clickable((By.XPATH,FIND_ELEMENTS['current_page']))).text
        return int(current_page)
    except TimeoutException:
        print(f"current_page_count->超时（TimeoutException）异常，页面未加载完成未找到对应页码或HTML网页属性样式已改变。")
        sys.exit()

# 跳转标签页功能，传入浏览器对象和所想跳转的标签页位置的数字进行跳转
def select_handle(chrome_driver,html_num):
    handles = chrome_driver.window_handles
    chrome_driver.switch_to.window(handles[html_num])

# 点击详情页的销量使商品安装固定顺序排序
def click_sales_volume(driver_wait,page_interval):
    try:
        click_sales=driver_wait.until(ec.element_to_be_clickable((By.XPATH,FIND_ELEMENTS['sales_volume'])))
        click_sales.click()
        print(f"商品已按照销量排序，开始爬取{page_interval[0]}-{page_interval[1]}页（不包含{page_interval[1]}）数据！")
    except TimeoutException:
        print(f"第 1 页未加载完成元素不可见或HTML网页属性样式已改变。超时异常！")

# 在控制台输入要爬取数据的页数
def console_input_page():
    # 定义一个空列表记录输入的页码
    record_page=[]
    try:
        start_page=int(input("请输入爬取数据的起始页码：  \t\t"))
        record_page.append(start_page)
        end_page=int(input("请输入爬取数据的结束页码：  \t\t"))
        record_page.append(end_page)
        return record_page
    except ValueError:
        print("起始页码或结束页码输入不合法，请重新输入！")
        sys.exit()

# 采集数据主函数
if __name__=='__main__':
    # 输入页码
    input_page=console_input_page()
    # 连接mysql数据库
    dbcon = DBConnect()
    dbcon.connectDatabase()
    # 获取创建的浏览器对象
    driver = driver_func()
    # 打开淘宝首页
    driver.get(HTML_PAGE)
    driver.maximize_window()
    # 等待元素出现等待指定时间，若为等待到就会捕获TimeoutException异常---显示等待
    wait = WebDriverWait(driver, 180)
    time.sleep(random.uniform(3,5))
    login_taobao(wait)
    input_shop(wait)
    # 暂停4-5s
    time.sleep(random.uniform(1, 2))
    select_handle(driver, 1)
    time.sleep(random.uniform(3, 5))
    # 点击销量按照固定顺序展示商品
    click_sales_volume(wait,input_page)
    time.sleep(random.uniform(3, 5))
    scroll_down(driver)
    # 爬取1-100页的商品数据
    for page in range(input_page[0],input_page[1]):#0在前1在后记得改正
        page_turn(wait, page)
        scroll_down(driver)
        current_page1=current_page_count(wait)
        if page==current_page1:
            # 解析网页
            page_html=driver.page_source
            #print(page_html)
            # 获取每页商品的个数
            shop_count1 = page_shop_count(driver, page)
            return_data_list=analysis_data(page_html)
            insert_to_db(return_data_list,page)
            time.sleep(random.uniform(3,5))
        elif page!=current_page1:
            print(f"main->已经爬取到了第 {page} 页，从第 {page+1} 页开始未爬取，翻页不成功，停止爬取，下次可从第 {page+1} 页开始爬取数据。")
            print(f"本次共爬取数据 {shop_sum + data_insert_fail} 条，成功插入的数据有 {shop_sum} 条，未插入的数据有 {data_insert_fail} 条。")
            sys.exit()
    print(f"本次共爬取数据 {shop_sum+data_insert_fail} 条，成功插入的数据有 {shop_sum} 条，未插入的数据有 {data_insert_fail} 条。")
    time.sleep(random.uniform(3, 5))
    driver.quit()
