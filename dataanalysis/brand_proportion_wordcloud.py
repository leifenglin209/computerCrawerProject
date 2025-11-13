
import pandas as pd

from dataanalysis.visualization_charts import wordcloud_chart
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

data=pd.read_excel("purification_data.xlsx",sheet_name='computer_data')
# 定义一个列表存储元组
brand_data=[]
# 统计不同电脑品牌的商品个数
data_category_statistics=data['shop_brand'].value_counts()
# # 存储类别列表
# category_list=[]
# # 存储数量列表
# count_list=[]
# for category,count in zip(data_category_statistics.index.tolist(),data_category_statistics.tolist()):
#     category_list.append(category)
#     count_list.append(count)
# print({"category_list":category_list,"count_list":count_list})
# bar_chart(category_list,["笔记本电脑品牌"],[count_list],"笔记本电脑商品品牌分布情况","16种电脑品牌所占数量","./charts/brand_proportion_bar.html")


for tuple_data in zip(data_category_statistics.index.tolist(),data_category_statistics.tolist()):
    brand_data.append(tuple_data)
print(brand_data)
wordcloud_chart("笔记本电脑商品品牌分布情况","16种电脑品牌所占数量","电脑品牌分布数量",brand_data,"./charts/brand_proportion_wordcloud.html")