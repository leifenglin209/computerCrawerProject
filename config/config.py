#setting file directory
ROOT="D:/pythonfile/computerCrawerProject"

#taobao login info
TAOBAO_LOGIN_INFO={
    'taobao_username':'tb697674707',
    # 'taobao_username':'tb4128540008',
    # 'taobao_username':'tb852730109',
    'taobao_password':'taobao@lfl20250713'
    # 'taobao_username':'tb355503880',
    # 'taobao_password':'Ltw080871540'
}

#database config info
#数据库的配置文件DATABASE
DATABASE={
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password":"root",
    "db":"notebook_computer"
}

#Html page
HTML_PAGE="https://www.taobao.com"
#HTML_PAGE="https://s.taobao.com/search?q=笔记本电脑"

# search shop type
INPUT_SHOP="笔记本电脑"
# INPUT_SHOP="2025新款笔记本电脑"

# find elements
FIND_ELEMENTS={
    # # find login elements
    # # 登录按钮
    # 'login_button':'//*[@id="J_SiteNavLogin"]/div[1]/div[1]/a[1]',
    # # 用户名文本框
    # 'tao_username':'//*[@id="fm-login-id"]',
    # # 密码框
    # 'tao_password':'//*[@id="fm-login-password"]',
    # # 登录按钮
    # 'confirm_button':'//*[@id="login-form"]/div[6]/button',
    #
    # # find select elements
    # # 首页搜索文本框
    # 'input_shop_type':'//*[@id="q"]',
    # # 搜索按钮
    # 'search_button':'//*[@id="J_TSearchForm"]/div[2]/button',
    #
    # # find page elements
    # # 页码输入框
    # 'input_box':'//*[@id="search-content-leftWrap"]/div[3]/div[5]/div/div/span[3]/input',
    # # 翻页确定按钮
    # 'turn_page_confirm_button':'//*[@id="search-content-leftWrap"]/div[3]/div[5]/div/div/button[3]',
    #
    # # find per page shop num
    # 'shop_num':'.doubleCardWrapperAdapt--mEcC7olq',
    #
    # # find current page
    # 'current_page':'//*[@id="sortBarWrap_right"]/div/div/div[8]/div/span/em',
    #
    # # find sales volume element
    # 'sales_volume':'//*[@id="sortBarWrap_filterListWrapper"]/div/div[1]/div/div/div/ul/li[2]/div'

    # find login elements
    # 登录按钮
    'login_button': '//*[@id="J_SiteNavLogin"]/div[1]/div[1]/a[1]',
    # 用户名文本框
    'tao_username': '//*[@id="fm-login-id"]',
    # 密码框
    'tao_password': '//*[@id="fm-login-password"]',
    # 登录按钮
    'confirm_button': '//*[@id="login-form"]/div[6]/button',

    # find select elements
    # 首页搜索文本框
    'input_shop_type': '//*[@id="q"]',
    # 搜索按钮selector
    'search_button': '[class^="btn-search"]',

    # find page elements
    # 页码输入框selector
    'input_box': '[aria-label="请输入跳转到第几页"]',
    # 翻页确定按钮selector
    'turn_page_confirm_button': '[class="next-btn next-medium next-btn-normal next-pagination-jump-go"]',

    # find per page shop num [selector]
    'shop_num': '[data-spm-protocol="i"]',

    # find current page
    'current_page': '//*[@id="sortBarWrap_right"]/div/div/div[8]/div/span/em',

    # find sales volume element
    'sales_volume': '//*[@id="sortBarWrap_filterListWrapper"]/div/div[1]/div/div/div/ul/li[2]/div',

}

# SQL
SQL={
    "insert_data_sql":"insert into computerdatainfo(shop_id,shop_title,shop_cpu,shop_nvidia,shop_size,shop_price,shop_sales,shop_location,store_name,shop_detail) values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);",
    "select_all_data":"select shop_id,shop_title,shop_cpu,shop_nvidia,shop_size,shop_price,shop_sales,shop_location,store_name,shop_detail from computerdatainfo; ",
}
