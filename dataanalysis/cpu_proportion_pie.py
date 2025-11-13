
import pandas as pd

from dataanalysis.visualization_charts import pie_chart
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

data=pd.read_excel("purification_data.xlsx",sheet_name='computer_data')
# 统计不同电脑品牌的商品个数
data_category_statistics=data['shop_cpu'].value_counts()
# 存储类别列表
data_list=[]
for category,count in zip(data_category_statistics.index.tolist(),data_category_statistics.tolist()):
    data_list.append([category,float(f"{count/data.shape[0]*100:.2f}")])
print(data_list)
pie_chart(data_list,"笔记本电脑CPU分布情况","三种cpu的分布比例","./charts/cpu_proportion_pie.html")