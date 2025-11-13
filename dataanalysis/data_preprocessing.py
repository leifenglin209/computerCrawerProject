import re

import pandas as pd
from utils.dbconnect import DBConnect
from config.config import SQL
import matplotlib.pyplot as plt
# 设置pandas库输出属性
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
# pd.set_option('display.max_colwidth',None)

# 检测缺失值
def check_null(computer_data):
    null_count=computer_data.isnull().sum()
    print("----------------------------检测数据维度：----------------------------\n", computer_data.shape)
    print("----------------------------检测缺失值个数：----------------------------\n",null_count)

# 检测重复值个数
def check_duplicate(computer_data):
    duplicate_count=computer_data.duplicated().sum()
    print("----------------------------检测重复值个数：----------------------------\n",duplicate_count)

# 使用箱线图检测异常值，
def check_exception(computer_data):
    plt.rcParams['font.sans-serif'] = ['SimHei']
    for i in computer_data.columns:
        try:
            plt.boxplot(computer_data[i],tick_labels=[i])
            plt.show()
        except:
            pass

# 删除缺失值
def drop_null(computer_data):
    # axis默认为0，删除含有缺失值的行，axis为1删除列；how默认为any，只要有缺失值就删除，为all，全为缺失值就删除。
    computer_data.dropna(inplace=True)

# 处理离散化数据的["shop_cpu","shop_nvidia","shop_size","shop_sales","shop_location"]5列
def discrete(computer_data,discrete_columns_list):
    for c in discrete_columns_list:
        if c == "shop_size":
            for j, l in zip(computer_data["shop_size"], range(computer_data["shop_size"].size)):
                return_values = re.search(r'英寸+', j)
                if return_values is not None:
                    shop_size = float(re.search(r'[\d.]+', j).group())
                    computer_data.loc[l, c] = shop_size
                else:
                    # axis默认为0，删除行，axis为1删除列
                    computer_data.loc[l, c] =None
        elif c=="shop_nvidia":
            for j, l in zip(computer_data["shop_nvidia"], range(computer_data["shop_nvidia"].size)):
                # 用单词边界划分避免部分匹配
                return_values_nvidia_nvidia = re.search(r'(NVIDIA|英伟达|GeForce|RTX|Quadro|Tesla|H100)', j,flags=re.IGNORECASE)
                return_values_amd_nvidia= re.search(r'(AMD|超微半导体|Radeon|RX|XTX|XT|Instinct MI)', j,flags=re.IGNORECASE)
                return_values_intel_nvidia = re.search(r'(Intel|英特尔|Arc|Xe)', j,flags=re.IGNORECASE)
                return_values_integrated_nvidia = re.search(r'(集成显卡)', j,flags=re.IGNORECASE)
                return_values_core_nvidia = re.search(r'(核芯显卡)', j,flags=re.IGNORECASE)
                if return_values_nvidia_nvidia is not None:
                    computer_data.loc[l, c] = "NVIDIA显卡"
                elif return_values_amd_nvidia is not None:
                    computer_data.loc[l, c] = "AMD显卡"
                elif return_values_intel_nvidia is not None:
                    computer_data.loc[l, c] = "Intel显卡"
                elif return_values_integrated_nvidia is not None:
                    computer_data.loc[l,c]="集成显卡"
                elif return_values_core_nvidia is not None:
                    computer_data.loc[l,c]="核芯显卡"
                else:
                    computer_data.loc[l, c] = "Other显卡"

        elif c=="shop_cpu":
            for j, l in zip(computer_data["shop_cpu"], range(computer_data["shop_cpu"].size)):
                return_values_intel = re.search(r'(Intel|英特尔|i3|i5|i7|i9|酷睿|奔腾|赛扬|至强|Xeon|Pentium|Celeron|Core)', j,flags=re.IGNORECASE)
                return_values_amd = re.search(r'(AMD|超微半导体|R3|R5|R7|R9|锐龙|Ryzen|EPYC|Threadripper|线程撕裂者|霄龙)', j,flags=re.IGNORECASE)
                return_values_apple = re.search(r'(Apple|Silicon|苹果自研芯片|M1|M2|M3)', j, flags=re.IGNORECASE)
                if return_values_intel is not None:
                    computer_data.loc[l, c] = "英特尔"
                elif return_values_amd is not None:
                    computer_data.loc[l, c] = "AMD"
                elif return_values_apple is not None:
                    computer_data.loc[l, c] = "Apple"
                else:
                    computer_data.loc[l, c] = "Other"
        elif c=="shop_sales":
            for j, l in zip(computer_data["shop_sales"], range(computer_data["shop_sales"].size)):
                return_values_sales_volume = re.search(r'\d+', j)
                if return_values_sales_volume is not None:
                    shop_sales = int(return_values_sales_volume.group())
                    computer_data.loc[l, c] = shop_sales
                    if (shop_sales>=0) & (shop_sales<10):
                        computer_data.loc[l, c] = "生意差[0-10)"
                    elif (shop_sales>=10) & (shop_sales<300):
                        computer_data.loc[l,c]="生意一般[10-300)"
                    elif (shop_sales>=300) & (shop_sales<1000):
                        computer_data.loc[l,c]="生意好[300-1000)"
                    elif (shop_sales>=1000) & (shop_sales<5000):
                        computer_data.loc[l,c]="生意火爆[0-5000)"
                else:
                    computer_data.loc[l, c] = "生意火爆[0-5000)"
        elif c=="shop_title":
            for j, l in zip(computer_data["shop_title"], range(computer_data["shop_title"].size)):
                return_values_apple_brand = re.search(r'(Apple|苹果|MacBook|Air)', j,flags=re.IGNORECASE)
                return_values_dell_brand=re.search(r'(Dell|戴尔|Latitude|Alienware|XPS)',j,flags=re.IGNORECASE)
                return_values_hp_brand=re.search(r'(HP|惠普|Pavilion|EliteBook|OMEN)',j,flags=re.IGNORECASE)
                return_values_lenovo_brand=re.search(r'(Lenovo|联想|ThinkPad|Legion|Yoga)',j,flags=re.IGNORECASE)
                return_values_asus_brand=re.search(r'(ASUS|华硕|ROG|ZenBook)',j,flags=re.IGNORECASE)
                return_values_acer_brand=re.search(r'(Acer|宏碁|Swift|Predator)',j,flags=re.IGNORECASE)
                return_values_microsoft_brand=re.search(r'(Microsoft|微软|Surface)',j,flags=re.IGNORECASE)
                return_values_samsung_brand=re.search(r'(三星|Samsung|Gram)',j,flags=re.IGNORECASE)
                return_values_huawei_brand=re.search(r'(Huawei|华为|Honor|荣耀|MateBook|MagicBook)',j,flags=re.IGNORECASE)
                return_values_xiaomi_brand=re.search(r'(Xiaomi|Redmi|小米)',j,flags=re.IGNORECASE)
                return_values_hasee_brand=re.search(r'Hasee|神舟',j,flags=re.IGNORECASE)
                return_values_msi_brand=re.search(r'微星|MSI|冲锋|坦克|绝影|GP|GE|GS',j,flags=re.IGNORECASE)
                return_values_razer_brand=re.search(r'Razer|雷蛇|Blade|灵刃',j,flags=re.IGNORECASE)
                return_values_mechrevo_brand=re.search(r'Mechrevo|机械革命|蛟龙|旷世',j,flags=re.IGNORECASE)
                return_values_thunderobot_brand=re.search(r'ThundeRobot|雷神',j,flags=re.IGNORECASE)
                return_values_colorful_brand=re.search(r'Colorful|七彩虹|将星|隐星|Xenomorph|XS|XENO',j,flags=re.IGNORECASE)
                if return_values_apple_brand is not None:
                    computer_data.loc[l,"shop_brand" ] = "Apple/苹果"
                elif return_values_dell_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Dell/戴尔"
                elif return_values_hp_brand is not None:
                    computer_data.loc[l,"shop_brand"]="HP/惠普"
                elif return_values_lenovo_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Lenovo/联想"
                elif return_values_asus_brand is not None:
                    computer_data.loc[l,"shop_brand"]="ASUS/华硕"
                elif return_values_acer_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Acer/宏碁"
                elif return_values_microsoft_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Microsoft/微软"
                elif return_values_samsung_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Samsung/三星"
                elif return_values_huawei_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Huawei/华为"
                elif return_values_xiaomi_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Xiaomi/小米"
                elif return_values_hasee_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Hasee/神舟"
                elif return_values_msi_brand is not None:
                    computer_data.loc[l,"shop_brand"]="MSI/微星"
                elif return_values_razer_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Razer/雷蛇"
                elif return_values_mechrevo_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Mechrevo/机械革命"
                elif return_values_thunderobot_brand is not None:
                    computer_data.loc[l,"shop_brand"]="ThundeRobot/雷神"
                elif return_values_colorful_brand is not None:
                    computer_data.loc[l,"shop_brand"]="Colorful/七彩虹"
                else:
                    computer_data.loc[l,"shop_brand"]="Other"

# 清洗数据主函数
def purification_main():
    conn = DBConnect()
    conn.connectDatabase()
    sql = SQL["select_all_data"]
    data = conn.select(sql)
    data = pd.DataFrame(data, columns=['shop_id', 'shop_title', 'shop_cpu', 'shop_nvidia', 'shop_size', 'shop_price',
                                       'shop_sales', 'shop_location', 'store_name', 'shop_detail'])
    discrete_columns = ["shop_size", "shop_cpu", "shop_nvidia", "shop_sales", "shop_title"]
    print("----------------------------笔记本电脑前5条数据：----------------------------\n",data.head())
    discrete(data, discrete_columns)
    check_null(data)
    check_duplicate(data)
    check_exception(data)
    drop_null(data)
    check_null(data)
    try:
        with open("purification_data.xlsx", mode="wb+") as file:
            data.to_excel(file, sheet_name='computer_data', index=True)
            print("清洗文件已成功写入purification_data.xlsx")
    except PermissionError:
        print("错误：文件可能正在被其他程序打开，请关闭文件后重试")
    except Exception as e:
        print(f"文件写入失败! 错误详情: {str(e)}")

if __name__ == '__main__':
    purification_main()